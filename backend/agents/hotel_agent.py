"""
Hotel Agent – TripMate AI

Responsibility:
    Recommends suitable accommodation options matched to group size,
    number of nights, and available accommodation budget.
"""

import math
from typing import Any


class HotelAgent:
    """Evaluates and recommends hotels suited to the traveller's budget."""

    name = "Hotel Agent"
    role = "Recommends suitable accommodation"

    def recommend(
        self,
        destination: dict[str, Any],
        nights: int,
        travellers: int,
        total_budget: float,
    ) -> dict[str, Any]:
        rooms_needed = max(1, math.ceil(travellers / 2))
        nights = max(1, nights)

        # Target roughly 35% of total budget for accommodation
        target_stay_budget = total_budget * 0.35
        target_nightly_per_room = target_stay_budget / (nights * rooms_needed)

        hotels = destination.get("hotels", [])
        enriched: list[dict[str, Any]] = []

        for hotel in hotels:
            nightly = float(hotel["price_per_night"])
            stay_total = round(nightly * nights * rooms_needed)
            diff_ratio = abs(nightly - target_nightly_per_room) / max(1.0, target_nightly_per_room)
            is_best_fit = nightly <= target_nightly_per_room * 1.15

            if hotel["tier"] == "Budget":
                badge = "Budget Saver"
            elif hotel["tier"] == "Mid-Range":
                badge = "Popular Choice"
            else:
                badge = "Luxury Stay"

            enriched.append({
                **hotel,
                "rooms_needed": rooms_needed,
                "nights": nights,
                "estimated_stay_total": stay_total,
                "within_target": is_best_fit,
                "badge": badge,
                "_fit_score": (0 if is_best_fit else 1, diff_ratio),
            })

        # Select primary recommended hotel (best fit within budget, otherwise lowest price)
        if enriched:
            selected = min(enriched, key=lambda h: h["_fit_score"])
            selected_name = selected["name"]
            for h in enriched:
                h["recommended"] = h["name"] == selected_name
                if h["recommended"]:
                    h["badge"] = "AI Top Pick"
                h.pop("_fit_score", None)
        else:
            selected = None

        return {
            "rooms_needed": rooms_needed,
            "nights": nights,
            "target_nightly_per_room": round(target_nightly_per_room),
            "selected_hotel": next((h for h in enriched if h.get("recommended")), None),
            "options": enriched,
        }
