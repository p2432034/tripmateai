"""
Budget Agent – TripMate AI

Responsibility:
    Estimates realistic Indian Rupee (INR) expenses across:
      1. Transportation
      2. Accommodation
      3. Food
      4. Sightseeing
      5. Other expenses (shopping, tips, emergency buffer)
    Compares the total against the user's budget and provides savings tips.
"""

from typing import Any


class BudgetAgent:
    """Computes and analyzes trip cost breakdowns in Indian Rupees (INR)."""

    name = "Budget Agent"
    role = "Estimates and manages travel expenses"

    # Multipliers for starting city rough distance adjustment (illustrative sample logic)
    _ORIGIN_FACTORS = {
        "mumbai": 1.0,
        "delhi": 1.05,
        "new delhi": 1.05,
        "bengaluru": 1.0,
        "bangalore": 1.0,
        "hyderabad": 0.95,
        "chennai": 1.0,
        "kolkata": 1.05,
        "pune": 0.92,
        "ahmedabad": 0.95,
        "jaipur": 0.98,
    }

    def estimate(
        self,
        destination: dict[str, Any],
        hotel_plan: dict[str, Any],
        itinerary: list[dict[str, Any]],
        starting_location: str,
        travel_mode: str,
        travellers: int,
        days: int,
        nights: int,
        user_budget: float,
    ) -> dict[str, Any]:
        travellers = max(1, travellers)
        days = max(1, days)
        nights = max(1, nights)
        user_budget = max(1000.0, float(user_budget))

        # 1. Transportation (round-trip estimate per person * travellers)
        mode_map = destination.get("transport_estimates", {})
        base_round_trip = float(mode_map.get(travel_mode, mode_map.get("Train", 1800)))
        origin_key = (starting_location or "").strip().lower()
        origin_factor = self._ORIGIN_FACTORS.get(origin_key, 1.0)
        # Car/Road trips share fuel cost per vehicle rather than purely scaling linearly per person
        if travel_mode.lower() in ("car", "road trip", "car / road trip"):
            vehicles = max(1, (travellers + 3) // 4)
            transportation = round(base_round_trip * vehicles * origin_factor * 1.6)
        else:
            transportation = round(base_round_trip * travellers * origin_factor)

        # 2. Accommodation (from Hotel Agent's recommended option)
        selected_hotel = hotel_plan.get("selected_hotel")
        if selected_hotel:
            accommodation = round(float(selected_hotel["estimated_stay_total"]))
        else:
            accommodation = round(2500 * nights * max(1, (travellers + 1) // 2))

        # 3. Food (tier-aware daily meal estimate in INR)
        daily_food_base = 650
        if selected_hotel:
            if selected_hotel["tier"] == "Budget":
                daily_food_base = 480
            elif selected_hotel["tier"] == "Luxury":
                daily_food_base = 1200
        food = round(daily_food_base * travellers * days)

        # 4. Sightseeing (sum of activity fees + local transit from itinerary)
        sightseeing = round(sum(day.get("estimated_total_cost", 0) for day in itinerary))

        # 5. Other expenses (shopping, tips, contingencies ~ 10% of core subtotal)
        subtotal = transportation + accommodation + food + sightseeing
        other = round(subtotal * 0.10)

        estimated_total = subtotal + other
        difference = round(user_budget - estimated_total)
        per_person = round(estimated_total / travellers)
        per_day = round(estimated_total / days)

        if difference >= 0:
            status = "within_budget"
            status_label = "Within Budget"
            status_message = (
                f"Great news! Your estimated trip is ₹{difference:,.0f} under your target budget."
            )
        elif abs(difference) <= user_budget * 0.15:
            status = "slightly_over"
            status_label = "Slightly Over Budget"
            status_message = (
                f"You're ₹{abs(difference):,.0f} above budget — easy to balance with a minor tweak."
            )
        else:
            status = "over_budget"
            status_label = "Over Budget"
            status_message = (
                f"This plan exceeds your target by ₹{abs(difference):,.0f}. "
                "Consider a budget stay or Train/Bus travel to save significantly."
            )

        categories = [
            {
                "key": "transportation",
                "label": "Transportation",
                "amount": transportation,
                "percent": round((transportation / max(1, estimated_total)) * 100),
                "color": "#3b82f6",
                "note": f"Round-trip {travel_mode} from {starting_location or 'your city'} for {travellers} traveller(s).",
            },
            {
                "key": "accommodation",
                "label": "Accommodation",
                "amount": accommodation,
                "percent": round((accommodation / max(1, estimated_total)) * 100),
                "color": "#6366f1",
                "note": (
                    f"{hotel_plan.get('rooms_needed', 1)} room(s) × {nights} night(s)"
                    + (f" at {selected_hotel['name']}." if selected_hotel else ".")
                ),
            },
            {
                "key": "food",
                "label": "Food & Dining",
                "amount": food,
                "percent": round((food / max(1, estimated_total)) * 100),
                "color": "#8b5cf6",
                "note": f"Approx. ₹{daily_food_base}/person/day for local meals, snacks & beverages.",
            },
            {
                "key": "sightseeing",
                "label": "Sightseeing & Activities",
                "amount": sightseeing,
                "percent": round((sightseeing / max(1, estimated_total)) * 100),
                "color": "#a78bfa",
                "note": f"Entry fees, experiences & local transit across {days} day(s).",
            },
            {
                "key": "other",
                "label": "Other Expenses",
                "amount": other,
                "percent": round((other / max(1, estimated_total)) * 100),
                "color": "#60a5fa",
                "note": "10% buffer for souvenirs, shopping, tips & unexpected costs.",
            },
        ]

        tips = self._generate_tips(
            travel_mode=travel_mode,
            status=status,
            hotel_plan=hotel_plan,
            travellers=travellers,
        )

        return {
            "currency": "INR",
            "symbol": "₹",
            "user_budget": round(user_budget),
            "estimated_total": estimated_total,
            "difference": difference,
            "per_person": per_person,
            "per_day": per_day,
            "status": status,
            "status_label": status_label,
            "status_message": status_message,
            "utilization_percent": min(200, round((estimated_total / user_budget) * 100)),
            "breakdown": {
                "transportation": transportation,
                "accommodation": accommodation,
                "food": food,
                "sightseeing": sightseeing,
                "other": other,
            },
            "categories": categories,
            "saving_tips": tips,
        }

    @staticmethod
    def _generate_tips(
        travel_mode: str,
        status: str,
        hotel_plan: dict[str, Any],
        travellers: int,
    ) -> list[str]:
        tips: list[str] = []
        if status != "within_budget":
            if travel_mode == "Flight":
                tips.append("Switching from Flight to Train or booking 4–6 weeks early can cut transport costs by 35–55%.")
            tips.append("Choosing a Budget Saver stay instead of Mid-Range/Luxury frees up ₹2,000+ per night.")
        else:
            tips.append("Your plan leaves breathing room — ideal for a signature local experience or souvenir shopping.")

        if travellers >= 3:
            tips.append("Split local cabs and shared meals across your group to reduce per-person sightseeing costs.")
        if hotel_plan.get("rooms_needed", 1) > 1:
            tips.append("Look for family rooms or homestays that accommodate 3–4 guests under one booking.")
        tips.append("Book popular monuments and intercity tickets online in advance to avoid peak-season surcharges.")
        return tips[:4]
