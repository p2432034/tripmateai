"""
Destination Agent – TripMate AI

Responsibility:
    Loads curated destination data, matches user searches/preferences,
    and builds a structured destination profile even if the user types
    a custom city that is not yet in our sample dataset.
"""

import json
from pathlib import Path
from typing import Any, Optional


class DestinationAgent:
    """Finds and ranks travel destinations based on user queries and preferences."""

    name = "Destination Agent"
    role = "Finds suitable destinations based on user preferences"

    def __init__(self, data_file: Path) -> None:
        self.data_file = data_file
        self.destinations: list[dict[str, Any]] = self._load_destinations()

    def _load_destinations(self) -> list[dict[str, Any]]:
        with open(self.data_file, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        return data.get("destinations", [])

    def get_all(self) -> list[dict[str, Any]]:
        """Return lightweight summary cards for the frontend."""
        return [self._to_card(d) for d in self.destinations]

    def get_by_id(self, dest_id: str) -> Optional[dict[str, Any]]:
        target = (dest_id or "").strip().lower()
        for dest in self.destinations:
            if dest["id"].lower() == target:
                return dest
        return None

    def search(self, query: str = "", category: str = "") -> list[dict[str, Any]]:
        """Filter popular destinations by keyword and/or travel preference category."""
        q = (query or "").strip().lower()
        cat = (category or "").strip().lower()
        results: list[dict[str, Any]] = []

        for dest in self.destinations:
            haystack = " ".join([
                dest["name"],
                dest["state"],
                dest["tagline"],
                dest["description"],
                " ".join(dest.get("categories", [])),
                " ".join(dest.get("aliases", [])),
            ]).lower()

            matches_query = not q or q in haystack
            matches_cat = (
                not cat
                or cat == "all"
                or any(c.lower() == cat for c in dest.get("categories", []))
            )

            if matches_query and matches_cat:
                results.append(self._to_card(dest))

        return results

    def resolve_destination(
        self,
        query: str,
        preferences: list[str],
    ) -> dict[str, Any]:
        """
        Match a user-entered destination against sample data, or rank the best
        matching destination if left blank, or create a smart custom profile.
        """
        clean_query = (query or "").strip()

        if clean_query:
            q_lower = clean_query.lower()

            # 1. Exact id or name match
            for dest in self.destinations:
                if q_lower == dest["id"].lower() or q_lower == dest["name"].lower():
                    return {**dest, "is_custom": False, "match_score": 100}

            # 2. Alias / partial substring match
            for dest in self.destinations:
                aliases = [a.lower() for a in dest.get("aliases", [])]
                if (
                    q_lower in dest["name"].lower()
                    or dest["name"].lower() in q_lower
                    or q_lower in dest["state"].lower()
                    or any(q_lower in alias or alias in q_lower for alias in aliases)
                ):
                    return {**dest, "is_custom": False, "match_score": 92}

            # 3. Custom destination fallback so any city works in the prototype
            return self._build_custom_destination(clean_query, preferences)

        # No destination supplied: pick the best match for the user's preferences
        best = self._recommend_by_preferences(preferences)
        return {**best, "is_custom": False, "match_score": self._score_preferences(best, preferences)}

    def _score_preferences(self, dest: dict[str, Any], preferences: list[str]) -> int:
        if not preferences:
            return 90
        dest_cats = [c.lower() for c in dest.get("categories", [])]
        chosen = {p.lower() for p in preferences}
        overlap = len(set(dest_cats) & chosen)
        # Reward destinations where the user's chosen preference is a PRIMARY category
        primary_bonus = sum(max(0, 4 - dest_cats.index(p)) for p in chosen if p in dest_cats)
        return min(99, 60 + round((overlap / max(1, len(chosen))) * 29) + min(10, primary_bonus * 2))

    def _recommend_by_preferences(self, preferences: list[str]) -> dict[str, Any]:
        if not preferences:
            return self.destinations[0]
        return max(
            self.destinations,
            key=lambda d: (self._score_preferences(d, preferences), d.get("rating", 4.5)),
        )

    def _build_custom_destination(
        self,
        city_name: str,
        preferences: list[str],
    ) -> dict[str, Any]:
        """Generate a clean sample profile for custom destinations."""
        display_name = city_name.title()
        prefs = preferences if preferences else ["Nature", "Historical", "Relaxation"]
        slug = "".join(ch if ch.isalnum() else "-" for ch in display_name.lower()).strip("-")

        return {
            "id": slug or "custom-trip",
            "name": display_name,
            "state": "Custom Destination",
            "tagline": f"Personalized {', '.join(prefs[:2]).lower()} escape to {display_name}",
            "description": (
                f"A custom TripMate AI sample itinerary for {display_name}. "
                "Add a Gemini API key in backend/.env to generate ultra-specific live local insights."
            ),
            "image": "https://images.unsplash.com/photo-1756740257559-dd77ac128997?auto=format&fit=crop&w=1000&q=80",
            "best_time": "October to March",
            "ideal_days": 4,
            "rating": 4.6,
            "categories": prefs,
            "avg_daily_cost_per_person": 1600,
            "transport_estimates": {
                "Flight": 5500,
                "Train": 1600,
                "Bus": 1100,
                "Car": 2400,
            },
            "best_places": [
                f"{display_name} Heritage Quarter",
                f"Central Botanical Garden & Lake",
                f"{display_name} Local Bazaar & Craft Street",
                f"Sunrise Viewpoint Ridge",
                f"Cultural Museum & Art Gallery",
            ],
            "attractions": [
                {
                    "name": f"{display_name} Old Town & Landmark Walk",
                    "category": "Historical",
                    "description": f"Guided morning stroll through the historic core and iconic monuments of {display_name}.",
                    "entry_fee": 150,
                    "duration": "2.5 hrs",
                    "time_slot": "morning",
                    "area": "City Center",
                },
                {
                    "name": "Scenic Lakefront & Gardens",
                    "category": "Nature",
                    "description": "Unwind among lush gardens, shaded promenades, and calm waterside views.",
                    "entry_fee": 100,
                    "duration": "2 hrs",
                    "time_slot": "afternoon",
                    "area": "Park District",
                },
                {
                    "name": "Sunset Panorama Point",
                    "category": "Relaxation",
                    "description": "Capture sweeping golden-hour views over the skyline with light refreshments.",
                    "entry_fee": 50,
                    "duration": "1.5 hrs",
                    "time_slot": "evening",
                    "area": "West Ridge",
                },
                {
                    "name": "Evening Bazaar & Souvenir Trail",
                    "category": "Shopping",
                    "description": "Browse handmade textiles, local spices, and artisan crafts from neighborhood shops.",
                    "entry_fee": 0,
                    "duration": "2 hrs",
                    "time_slot": "evening",
                    "area": "Market Square",
                },
                {
                    "name": "Sacred Temple & Meditation Courtyard",
                    "category": "Spiritual",
                    "description": "Peaceful visit to a revered spiritual complex during calm morning hours.",
                    "entry_fee": 0,
                    "duration": "1.5 hrs",
                    "time_slot": "morning",
                    "area": "Heritage Enclave",
                },
                {
                    "name": "Outdoor Adventure Trail & Cycling",
                    "category": "Adventure",
                    "description": "Easy-to-moderate nature trail with optional cycling or guided outdoor activity.",
                    "entry_fee": 600,
                    "duration": "3 hrs",
                    "time_slot": "morning",
                    "area": "Outskirts",
                },
            ],
            "hotels": [
                {
                    "name": f"Cozy Corner Inn {display_name}",
                    "tier": "Budget",
                    "price_per_night": 1800,
                    "rating": 4.2,
                    "area": "Near Station",
                    "amenities": ["Free Wi-Fi", "Breakfast", "AC Rooms"],
                    "description": "Clean, friendly budget stay with easy access to public transit.",
                },
                {
                    "name": f"Blue Horizon Residency {display_name}",
                    "tier": "Mid-Range",
                    "price_per_night": 3800,
                    "rating": 4.6,
                    "area": "City Center",
                    "amenities": ["Free Wi-Fi", "Breakfast", "Pool", "Airport Shuttle"],
                    "description": "Well-rated boutique hotel blending comfort, location, and modern rooms.",
                },
                {
                    "name": f"The Grand Crest Resort {display_name}",
                    "tier": "Luxury",
                    "price_per_night": 7900,
                    "rating": 4.8,
                    "area": "Scenic Viewpoint",
                    "amenities": ["Spa", "Infinity Pool", "Fine Dining", "Concierge"],
                    "description": "Upscale sanctuary offering panoramic views and curated local experiences.",
                },
            ],
            "local_food": [
                {
                    "name": f"Traditional {display_name} Thali",
                    "type": "Vegetarian",
                    "description": "Wholesome platter featuring regional curries, seasonal veggies, breads, and dessert.",
                    "price_range": "₹250 – ₹450",
                    "where_to_try": "Heritage Family Kitchens",
                },
                {
                    "name": "Artisan Street Chaat & Snacks",
                    "type": "Vegetarian",
                    "description": "Crispy, tangy evening street-food classics loved by locals and travellers.",
                    "price_range": "₹80 – ₹180",
                    "where_to_try": "Market Square Stalls",
                },
                {
                    "name": "Spiced Filter Coffee & Masala Chai",
                    "type": "Beverage",
                    "description": "Aromatic freshly brewed tea or coffee served hot at sunrise cafes.",
                    "price_range": "₹40 – ₹120",
                    "where_to_try": "Old Town Cafes",
                },
                {
                    "name": "Regional Festive Sweet Box",
                    "type": "Dessert",
                    "description": "Signature local mithai perfect for dessert or taking home as a souvenir.",
                    "price_range": "₹180 – ₹400",
                    "where_to_try": "Bazaar Sweet House",
                },
            ],
            "packing_tips": [
                "Comfortable walking shoes for sightseeing.",
                "Light cotton layers plus a light jacket for evenings.",
                "Reusable water bottle, sunscreen, and sunglasses.",
                "Valid photo ID and digital copies of bookings.",
            ],
            "is_custom": True,
            "match_score": 82,
        }

    def _to_card(self, dest: dict[str, Any]) -> dict[str, Any]:
        """Return compact card data for listings and search."""
        return {
            "id": dest["id"],
            "name": dest["name"],
            "state": dest["state"],
            "tagline": dest["tagline"],
            "image": dest["image"],
            "best_time": dest["best_time"],
            "ideal_days": dest["ideal_days"],
            "rating": dest["rating"],
            "categories": dest.get("categories", []),
            "starting_price": dest.get("starting_price", dest["avg_daily_cost_per_person"] * 3),
        }
