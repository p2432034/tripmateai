"""
Recommendation Agent – TripMate AI

Responsibility:
    Acts as the orchestrator of the multi-agent system.
    Runs the four specialist agents (Destination, Hotel, Itinerary, Budget),
    combines their outputs into one personalized travel plan, and optionally
    enriches the welcome summary via Gemini API when configured.
"""

import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from services.gemini_service import GeminiService
from .destination_agent import DestinationAgent
from .hotel_agent import HotelAgent
from .itinerary_agent import ItineraryAgent
from .budget_agent import BudgetAgent


class RecommendationAgent:
    """Combines all specialist agent results into one personalized travel plan."""

    name = "Recommendation Agent"
    role = "Combines all agent results into a personalized travel plan"

    def __init__(self, data_file: Path, gemini_service: GeminiService) -> None:
        self.destination_agent = DestinationAgent(data_file)
        self.hotel_agent = HotelAgent()
        self.itinerary_agent = ItineraryAgent()
        self.budget_agent = BudgetAgent()
        self.gemini_service = gemini_service

    def get_agent_catalog(self) -> list[dict[str, str]]:
        """Return metadata about the five AI agents for display on the website."""
        return [
            {
                "id": "destination",
                "name": self.destination_agent.name,
                "role": self.destination_agent.role,
                "module": "backend/agents/destination_agent.py",
                "description": (
                    "Understands your destination search and interest tags (Adventure, Nature, "
                    "Historical, Spiritual, Shopping, Relaxation) to match the best destination "
                    "profile and top attractions."
                ),
            },
            {
                "id": "itinerary",
                "name": self.itinerary_agent.name,
                "role": self.itinerary_agent.role,
                "module": "backend/agents/itinerary_agent.py",
                "description": (
                    "Builds a balanced day-by-day schedule organized into Morning, Afternoon, "
                    "and Evening sessions with places to visit, timings, and estimated daily costs."
                ),
            },
            {
                "id": "budget",
                "name": self.budget_agent.name,
                "role": self.budget_agent.role,
                "module": "backend/agents/budget_agent.py",
                "description": (
                    "Calculates realistic expenses in Indian Rupees (₹) across Transportation, "
                    "Accommodation, Food, Sightseeing, and Other costs, then offers saving tips."
                ),
            },
            {
                "id": "hotel",
                "name": self.hotel_agent.name,
                "role": self.hotel_agent.role,
                "module": "backend/agents/hotel_agent.py",
                "description": (
                    "Matches group size, trip nights, and target stay budget to recommend "
                    "Budget Saver, Popular Choice, and Luxury hotels with total stay estimates."
                ),
            },
            {
                "id": "recommendation",
                "name": self.name,
                "role": self.role,
                "module": "backend/agents/recommendation_agent.py",
                "description": (
                    "Orchestrates all four specialist agents, merges their findings into one "
                    "unified travel plan, and connects smoothly to Gemini API when enabled."
                ),
            },
        ]

    def generate_plan(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Run the full 5-agent workflow and return a structured JSON travel plan."""
        starting_location = (payload.get("starting_location") or "Mumbai").strip()
        destination_input = (payload.get("destination") or "").strip()
        travellers = max(1, min(30, int(payload.get("travellers") or 2)))
        budget = max(1000.0, float(payload.get("budget") or 25000))
        travel_mode = (payload.get("travel_mode") or "Train").strip()

        raw_prefs = payload.get("preferences") or []
        if isinstance(raw_prefs, str):
            preferences = [p.strip() for p in raw_prefs.split(",") if p.strip()]
        else:
            preferences = [str(p).strip() for p in raw_prefs if str(p).strip()]

        dep_date, ret_date, days, nights = self._normalize_dates(
            payload.get("departure_date"),
            payload.get("return_date"),
        )

        trace: list[dict[str, Any]] = []

        # Step 1: Destination Agent
        t0 = time.perf_counter()
        destination = self.destination_agent.resolve_destination(destination_input, preferences)
        trace.append({
            "agent": self.destination_agent.name,
            "status": "completed",
            "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
            "summary": (
                f"Matched {destination['name']} ({destination['state']}) with "
                f"{destination['match_score']}% preference fit."
            ),
        })

        # Step 2: Hotel Agent
        t0 = time.perf_counter()
        hotel_plan = self.hotel_agent.recommend(
            destination=destination,
            nights=nights,
            travellers=travellers,
            total_budget=budget,
        )
        top_hotel = hotel_plan.get("selected_hotel")
        trace.append({
            "agent": self.hotel_agent.name,
            "status": "completed",
            "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
            "summary": (
                f"Selected {top_hotel['name']} ({hotel_plan['rooms_needed']} room(s), "
                f"₹{top_hotel['estimated_stay_total']:,.0f} total)."
                if top_hotel
                else "Prepared accommodation guidelines."
            ),
        })

        # Step 3: Itinerary Agent
        t0 = time.perf_counter()
        itinerary = self.itinerary_agent.build_itinerary(
            destination=destination,
            departure_date=dep_date,
            days=days,
            travellers=travellers,
            preferences=preferences,
        )
        trace.append({
            "agent": self.itinerary_agent.name,
            "status": "completed",
            "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
            "summary": f"Built a {days}-day morning/afternoon/evening schedule with {len(itinerary) * 3} curated slots.",
        })

        # Step 4: Budget Agent
        t0 = time.perf_counter()
        budget_plan = self.budget_agent.estimate(
            destination=destination,
            hotel_plan=hotel_plan,
            itinerary=itinerary,
            starting_location=starting_location,
            travel_mode=travel_mode,
            travellers=travellers,
            days=days,
            nights=nights,
            user_budget=budget,
        )
        trace.append({
            "agent": self.budget_agent.name,
            "status": "completed",
            "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
            "summary": (
                f"Estimated ₹{budget_plan['estimated_total']:,.0f} total "
                f"(₹{budget_plan['per_person']:,.0f}/person) — {budget_plan['status_label']}."
            ),
        })

        # Step 5: Recommendation Agent (synthesizes + optional Gemini enhancement)
        t0 = time.perf_counter()
        fallback_summary = (
            f"Your {days}-day {destination['name']} journey from {starting_location} is ready "
            f"for {travellers} traveller(s) via {travel_mode}. "
            f"TripMate AI estimates ₹{budget_plan['estimated_total']:,.0f} total "
            f"({budget_plan['status_label'].lower()} against your ₹{budget:,.0f} plan)."
        )

        gemini_summary = self.gemini_service.enhance_summary({
            "origin": starting_location,
            "destination": destination["name"],
            "days": days,
            "travellers": travellers,
            "travel_mode": travel_mode,
            "preferences": preferences,
            "budget_inr": round(budget),
            "estimated_total_inr": budget_plan["estimated_total"],
            "top_hotel": top_hotel["name"] if top_hotel else None,
        })

        summary_text = gemini_summary or fallback_summary
        ai_mode = "gemini" if gemini_summary else "sample"

        trace.append({
            "agent": self.name,
            "status": "completed",
            "duration_ms": round((time.perf_counter() - t0) * 1000, 1),
            "summary": (
                "Merged all specialist outputs and enhanced summary using Gemini API."
                if ai_mode == "gemini"
                else "Merged all 4 specialist agent outputs into one personalized plan (sample-data mode)."
            ),
        })

        # Filter & sort attractions for recommendations panel
        prefs_lower = {p.lower() for p in preferences}
        attractions = sorted(
            destination.get("attractions", []),
            key=lambda a: (0 if a.get("category", "").lower() in prefs_lower else 1, a.get("entry_fee", 0)),
        )

        return {
            "meta": {
                "generated_at": datetime.now().isoformat(timespec="seconds"),
                "ai_mode": ai_mode,
                "gemini_ready": True,
                "match_score": destination["match_score"],
            },
            "trip": {
                "starting_location": starting_location,
                "destination": destination["name"],
                "destination_id": destination["id"],
                "state": destination["state"],
                "image": destination["image"],
                "departure_date": dep_date,
                "return_date": ret_date,
                "days": days,
                "nights": nights,
                "travellers": travellers,
                "budget": round(budget),
                "travel_mode": travel_mode,
                "preferences": preferences,
                "best_time": destination.get("best_time", "October to March"),
                "is_custom": destination.get("is_custom", False),
            },
            "summary": summary_text,
            "recommendations": {
                "tagline": destination["tagline"],
                "description": destination["description"],
                "attractions": attractions,
                "best_places": destination.get("best_places", []),
                "hotels": hotel_plan["options"],
                "selected_hotel": top_hotel,
                "local_food": destination.get("local_food", []),
                "packing_tips": destination.get("packing_tips", []),
            },
            "itinerary": itinerary,
            "budget": budget_plan,
            "hotel_plan": hotel_plan,
            "agent_trace": trace,
        }

    @staticmethod
    def _normalize_dates(dep_raw: Any, ret_raw: Any) -> tuple[str, str, int, int]:
        today = datetime.now()
        default_dep = today + timedelta(days=7)

        try:
            dep_dt = datetime.strptime(str(dep_raw), "%Y-%m-%d")
        except (ValueError, TypeError):
            dep_dt = default_dep

        try:
            ret_dt = datetime.strptime(str(ret_raw), "%Y-%m-%d")
        except (ValueError, TypeError):
            ret_dt = dep_dt + timedelta(days=3)

        if ret_dt < dep_dt:
            dep_dt, ret_dt = ret_dt, dep_dt

        days = (ret_dt - dep_dt).days + 1
        days = max(1, min(14, days))
        ret_dt = dep_dt + timedelta(days=days - 1)
        nights = max(1, days - 1) if days > 1 else 1

        return (
            dep_dt.strftime("%Y-%m-%d"),
            ret_dt.strftime("%Y-%m-%d"),
            days,
            nights,
        )
