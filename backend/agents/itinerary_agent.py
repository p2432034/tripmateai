"""
Itinerary Agent – TripMate AI

Responsibility:
    Creates a balanced day-wise schedule with Morning, Afternoon, and Evening
    activities, places to visit, and estimated daily costs.
"""

from datetime import datetime, timedelta
from typing import Any


class ItineraryAgent:
    """Generates day-by-day travel itineraries tailored to user preferences."""

    name = "Itinerary Agent"
    role = "Creates day-wise travel schedules"

    def build_itinerary(
        self,
        destination: dict[str, Any],
        departure_date: str,
        days: int,
        travellers: int,
        preferences: list[str],
    ) -> list[dict[str, Any]]:
        days = max(1, min(14, days))
        start_dt = self._parse_date(departure_date)
        prefs_lower = {p.lower() for p in preferences}

        # Rank attractions so user's preferred categories appear first
        raw_attractions = list(destination.get("attractions", []))
        raw_attractions.sort(
            key=lambda a: (
                0 if a.get("category", "").lower() in prefs_lower else 1,
                0 if a.get("entry_fee", 0) <= 500 else 1,
            )
        )

        # Partition by preferred time slot for realistic pacing
        morning_pool = [a for a in raw_attractions if a.get("time_slot") == "morning"] or raw_attractions
        afternoon_pool = [a for a in raw_attractions if a.get("time_slot") == "afternoon"] or raw_attractions
        evening_pool = [a for a in raw_attractions if a.get("time_slot") == "evening"] or raw_attractions

        food_list = destination.get("local_food", [])
        used_names: set[str] = set()
        itinerary: list[dict[str, Any]] = []

        day_themes = [
            f"Arrival & {destination['name']} Highlights",
            "Iconic Sightseeing & Local Flavours",
            "Hidden Gems & Scenic Trails",
            "Culture, Markets & Sunset Views",
            "Relaxed Exploration & Leisure",
            "Offbeat Experiences & Heritage",
            "Farewell Morning & Souvenir Hunt",
        ]

        for day_idx in range(days):
            current_date = start_dt + timedelta(days=day_idx)
            date_label = current_date.strftime("%a, %d %b %Y")

            if day_idx == 0:
                title = f"Day 1 · Arrival & First Impressions of {destination['name']}"
            elif day_idx == days - 1 and days > 1:
                title = f"Day {day_idx + 1} · Leisure Morning & Departure"
            else:
                theme = day_themes[day_idx % len(day_themes)]
                title = f"Day {day_idx + 1} · {theme}"

            m_act = self._pick_activity(morning_pool, raw_attractions, used_names, day_idx, "morning", destination)
            a_act = self._pick_activity(afternoon_pool, raw_attractions, used_names, day_idx, "afternoon", destination)
            e_act = self._pick_activity(evening_pool, raw_attractions, used_names, day_idx, "evening", destination)

            # Attach realistic local meal suggestions to afternoon & evening
            meal_hint = food_list[day_idx % len(food_list)]["name"] if food_list else "local specialty lunch"
            a_act["meal_note"] = f"Try {meal_hint} nearby."

            if day_idx == 0:
                m_act["title"] = f"Arrive & Check In · {m_act['title']}"
            if day_idx == days - 1 and days > 1:
                e_act["title"] = f"Souvenir Stop & Departure Prep"
                e_act["description"] = (
                    f"Pick up local keepsakes, enjoy a relaxed final chai or snack, "
                    f"and head to the station/airport for your journey home from {destination['name']}."
                )

            daily_cost_per_person = (
                m_act["estimated_cost"]
                + a_act["estimated_cost"]
                + e_act["estimated_cost"]
            )
            # Include modest local transit + snacks estimate per day
            local_misc_per_person = 300
            daily_total_group = round((daily_cost_per_person + local_misc_per_person) * travellers)

            places = []
            for act in (m_act, a_act, e_act):
                if act["place"] not in places:
                    places.append(act["place"])

            itinerary.append({
                "day": day_idx + 1,
                "date": current_date.strftime("%Y-%m-%d"),
                "date_label": date_label,
                "title": title,
                "morning": m_act,
                "afternoon": a_act,
                "evening": e_act,
                "places_to_visit": places,
                "estimated_cost_per_person": round(daily_cost_per_person + local_misc_per_person),
                "estimated_total_cost": daily_total_group,
                "currency": "INR",
            })

        return itinerary

    def _pick_activity(
        self,
        pool: list[dict[str, Any]],
        fallback_pool: list[dict[str, Any]],
        used_names: set[str],
        day_idx: int,
        slot: str,
        destination: dict[str, Any],
    ) -> dict[str, Any]:
        candidate = None
        for item in pool:
            if item["name"] not in used_names:
                candidate = item
                break
        if candidate is None:
            for item in fallback_pool:
                if item["name"] not in used_names:
                    candidate = item
                    break

        if candidate is not None:
            used_names.add(candidate["name"])
            return {
                "title": candidate["name"],
                "place": candidate.get("area", destination["name"]),
                "category": candidate.get("category", "Sightseeing"),
                "description": candidate["description"],
                "duration": candidate.get("duration", "2 hrs"),
                "estimated_cost": round(float(candidate.get("entry_fee", 0))),
                "time": self._slot_time(slot),
            }

        # Graceful relaxed repeat activity for longer trips (6–14 days)
        relaxed_templates = {
            "morning": (
                f"Slow Morning Walk in {destination['name']}",
                "Enjoy a scenic morning stroll, photography session, and local cafe breakfast.",
                200,
            ),
            "afternoon": (
                "Local Cafe Hopping & Cultural Workshop",
                "Relax at top-rated neighborhood cafes or explore a regional art/craft studio.",
                450,
            ),
            "evening": (
                "Golden Hour Lounge & Night Market",
                "Unwind at a scenic viewpoint and sample evening street delicacies.",
                350,
            ),
        }
        title, desc, cost = relaxed_templates.get(slot, relaxed_templates["afternoon"])
        return {
            "title": title,
            "place": destination["name"],
            "category": "Relaxation",
            "description": desc,
            "duration": "2 hrs",
            "estimated_cost": cost,
            "time": self._slot_time(slot),
        }

    @staticmethod
    def _slot_time(slot: str) -> str:
        return {
            "morning": "09:00 AM",
            "afternoon": "01:30 PM",
            "evening": "05:30 PM",
        }.get(slot, "10:00 AM")

    @staticmethod
    def _parse_date(date_str: str) -> datetime:
        try:
            return datetime.strptime(date_str, "%Y-%m-%d")
        except (ValueError, TypeError):
            return datetime.now() + timedelta(days=7)
