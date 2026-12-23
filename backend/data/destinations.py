"""
destinations.py - Curated sample dataset for TripMate AI.

Contains rich, realistic Indian and international destination profiles used by
all five specialized agents when running in sample-engine mode (or as fallback
when the Gemini API key is not configured).
"""

from typing import Dict, List, Any

POPULAR_DESTINATIONS: List[Dict[str, Any]] = [
    {
        "slug": "jaipur",
        "name": "Jaipur",
        "state_country": "Rajasthan, India",
        "tagline": "The Royal Pink City of Palaces, Forts & Vibrant Bazaars",
        "description": (
            "Explore grand Rajput forts, mirror-lined palaces, colorful bazaars, "
            "and iconic Rajasthani hospitality in the heart of Rajasthan."
        ),
        "image": "assets/images/jaipur.jpg",
        "rating": 4.8,
        "recommended_days": 3,
        "avg_budget_per_person_per_day": 3200,
        "best_season": "October – March",
        "preferences": ["Historical", "Shopping", "Spiritual", "Relaxation"],
        "attractions": [
            {
                "name": "Amber Fort",
                "type": "Historical",
                "duration": "3 hrs",
                "entry_fee": 100,
                "highlight": "Hilltop sandstone fortress overlooking Maota Lake with Sheesh Mahal.",
            },
            {
                "name": "Hawa Mahal",
                "type": "Historical",
                "duration": "1.5 hrs",
                "entry_fee": 50,
                "highlight": "Iconic 953-window Palace of Winds glowing at sunrise.",
            },
            {
                "name": "City Palace",
                "type": "Historical",
                "duration": "2 hrs",
                "entry_fee": 200,
                "highlight": "Royal courtyards, Peacock Gate, and heritage museums.",
            },
            {
                "name": "Jantar Mantar",
                "type": "Historical",
                "duration": "1.5 hrs",
                "entry_fee": 50,
                "highlight": "UNESCO astronomical observatory with the world's largest stone sundial.",
            },
            {
                "name": "Johari & Bapu Bazaar",
                "type": "Shopping",
                "duration": "2.5 hrs",
                "entry_fee": 0,
                "highlight": "Traditional jewelry, bandhani fabrics, jutti footwear, and handicrafts.",
            },
            {
                "name": "Nahargarh Fort Sunset Point",
                "type": "Relaxation",
                "duration": "2 hrs",
                "entry_fee": 50,
                "highlight": "Panoramic golden-hour views over the illuminated Pink City.",
            },
            {
                "name": "Birla Mandir",
                "type": "Spiritual",
                "duration": "1 hr",
                "entry_fee": 0,
                "highlight": "Serene white marble temple lit beautifully during evening aarti.",
            },
            {
                "name": "Jal Mahal Viewpoint",
                "type": "Nature",
                "duration": "45 mins",
                "entry_fee": 0,
                "highlight": "Picturesque palace floating calmly in Man Sagar Lake.",
            },
        ],
        "hotels": [
            {
                "name": "Zostel Jaipur Heritage",
                "tier": "Budget",
                "price_per_night": 1400,
                "rating": 4.4,
                "area": "MI Road",
                "amenities": ["Free Wi-Fi", "Rooftop Cafe", "City Tours", "AC Rooms"],
            },
            {
                "name": "Hotel Pearl Palace",
                "tier": "Mid-Range",
                "price_per_night": 3200,
                "rating": 4.6,
                "area": "Bani Park",
                "amenities": ["Peacock Rooftop Restaurant", "Free Wi-Fi", "Airport Pickup", "Heritage Decor"],
            },
            {
                "name": "Alsisar Haveli Heritage Hotel",
                "tier": "Comfort",
                "price_per_night": 6800,
                "rating": 4.8,
                "area": "Sansar Chandra Road",
                "amenities": ["Swimming Pool", "Royal Courtyard", "Breakfast Included", "Spa"],
            },
            {
                "name": "Taj Rambagh Palace",
                "tier": "Luxury",
                "price_per_night": 18500,
                "rating": 4.9,
                "area": "Bhawani Singh Road",
                "amenities": ["Palace Gardens", "Fine Dining", "Heated Pool", "Jiva Spa"],
            },
        ],
        "local_food": [
            {"dish": "Dal Baati Churma", "place": "Laxmi Mishthan Bhandar (LMB)", "avg_cost": 350, "type": "Veg"},
            {"dish": "Pyaaz Kachori & Masala Chai", "place": "Rawat Mishthan Bhandar", "avg_cost": 140, "type": "Veg"},
            {"dish": "Ghewar & Malai Rabri", "place": "Johari Bazaar Sweet Shops", "avg_cost": 180, "type": "Dessert"},
            {"dish": "Rajasthani Royal Thali", "place": "Chokhi Dhani / Spice Court", "avg_cost": 650, "type": "Veg / Non-Veg"},
        ],
        "transport_base_cost": {"Flight": 5500, "Train": 1400, "Bus": 900, "Car": 2400, "Bike": 1800},
        "tips": [
            "Start Amber Fort early (before 9 AM) to beat the heat and crowds.",
            "Buy a composite monument ticket to save money across 5 heritage sites.",
            "Negotiate politely when shopping at Bapu and Johari Bazaars.",
        ],
    },
    {
        "slug": "goa",
        "name": "Goa",
        "state_country": "Goa, India",
        "tagline": "Sun-Kissed Beaches, Portuguese Charm & Coastal Vibes",
        "description": (
            "Unwind along golden Arabian Sea beaches, try thrilling water sports, "
            "explore historic churches, and enjoy lively seaside cafes."
        ),
        "image": "assets/images/goa.jpg",
        "rating": 4.7,
        "recommended_days": 4,
        "avg_budget_per_person_per_day": 3800,
        "best_season": "November – February",
        "preferences": ["Relaxation", "Adventure", "Shopping", "Nature"],
        "attractions": [
            {
                "name": "Baga & Calangute Beaches",
                "type": "Adventure",
                "duration": "3 hrs",
                "entry_fee": 0,
                "highlight": "Parasailing, jet-skiing, banana boat rides, and buzzing beach shacks.",
            },
            {
                "name": "Aguada Fort & Lighthouse",
                "type": "Historical",
                "duration": "1.5 hrs",
                "entry_fee": 0,
                "highlight": "17th-century Portuguese sea fort overlooking the Arabian Sea.",
            },
            {
                "name": "Basilica of Bom Jesus",
                "type": "Spiritual",
                "duration": "1 hr",
                "entry_fee": 0,
                "highlight": "UNESCO baroque church in Old Goa with tranquil heritage architecture.",
            },
            {
                "name": "Dudhsagar Waterfalls",
                "type": "Nature",
                "duration": "4 hrs",
                "entry_fee": 500,
                "highlight": "Spectacular four-tiered milky waterfall framed by lush forest.",
            },
            {
                "name": "Palolem Beach Sunset",
                "type": "Relaxation",
                "duration": "3 hrs",
                "entry_fee": 0,
                "highlight": "Calm crescent bay perfect for kayaking and sunset lounging.",
            },
            {
                "name": "Anjuna Flea Market",
                "type": "Shopping",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Bohemian resort wear, handmade jewelry, spices, and souvenirs.",
            },
            {
                "name": "Fontainhas Latin Quarter",
                "type": "Historical",
                "duration": "1.5 hrs",
                "entry_fee": 0,
                "highlight": "Pastel-painted Portuguese lanes ideal for walking tours and bakeries.",
            },
            {
                "name": "Chapora Fort",
                "type": "Relaxation",
                "duration": "1.5 hrs",
                "entry_fee": 0,
                "highlight": "Cliffside sunset fort with sweeping views of Vagator Beach.",
            },
        ],
        "hotels": [
            {
                "name": "The Hosteller Goa Anjuna",
                "tier": "Budget",
                "price_per_night": 1600,
                "rating": 4.4,
                "area": "Anjuna",
                "amenities": ["Pool", "Free Wi-Fi", "Scooter Rental Desk", "AC Rooms"],
            },
            {
                "name": "Bloom Hotel Calangute",
                "tier": "Mid-Range",
                "price_per_night": 3800,
                "rating": 4.6,
                "area": "Calangute",
                "amenities": ["Swimming Pool", "Breakfast", "Walk to Beach", "Free Wi-Fi"],
            },
            {
                "name": "Lemon Tree Amarante Beach Resort",
                "tier": "Comfort",
                "price_per_night": 7400,
                "rating": 4.7,
                "area": "Candolim",
                "amenities": ["Resort Pool", "Spa", "Private Walkway", "Fine Dining"],
            },
            {
                "name": "Taj Exotica Resort & Spa",
                "tier": "Luxury",
                "price_per_night": 19500,
                "rating": 4.9,
                "area": "Benaulim, South Goa",
                "amenities": ["Private Beach", "Luxury Villas", "Golf Course", "Jiva Spa"],
            },
        ],
        "local_food": [
            {"dish": "Goan Fish Curry & Steamed Rice", "place": "Vinayak Family Restaurant", "avg_cost": 420, "type": "Seafood"},
            {"dish": "Bebinca Layered Dessert", "place": "Confeitaria 31 de Janeiro", "avg_cost": 200, "type": "Dessert"},
            {"dish": "Prawn Balchão & Poi Bread", "place": "Martin's Corner", "avg_cost": 650, "type": "Seafood"},
            {"dish": "Veg Xacuti & Coconut Curry", "place": "Gunpowder, Assagao", "avg_cost": 520, "type": "Veg"},
        ],
        "transport_base_cost": {"Flight": 6200, "Train": 1800, "Bus": 1400, "Car": 3200, "Bike": 2400},
        "tips": [
            "Rent a scooter (~₹400/day) for the most flexible coastal exploration.",
            "Mix North Goa for nightlife & water sports with South Goa for peaceful beaches.",
            "Carry reef-safe sunscreen and book water sports directly at licensed counters.",
        ],
    },
    {
        "slug": "manali",
        "name": "Manali",
        "state_country": "Himachal Pradesh, India",
        "tagline": "Snow-Capped Himalayan Peaks, Pine Valleys & Thrilling Adventures",
        "description": (
            "Escape to crisp mountain air, roaring glacial rivers, apple orchards, "
            "cozy Old Manali cafes, and unforgettable alpine passes."
        ),
        "image": "assets/images/ladakh.jpg",
        "featured": False,
        "rating": 4.8,
        "recommended_days": 4,
        "avg_budget_per_person_per_day": 3100,
        "best_season": "March – June & Dec – Feb",
        "preferences": ["Adventure", "Nature", "Relaxation", "Shopping"],
        "attractions": [
            {
                "name": "Solang Valley",
                "type": "Adventure",
                "duration": "3.5 hrs",
                "entry_fee": 200,
                "highlight": "Paragliding, cable car rides, skiing (winter), and snow views.",
            },
            {
                "name": "Hadimba Devi Temple",
                "type": "Spiritual",
                "duration": "1 hr",
                "entry_fee": 0,
                "highlight": "Ancient pagoda-style wooden temple set among towering cedar deodars.",
            },
            {
                "name": "Atal Tunnel & Sissu Waterfall",
                "type": "Nature",
                "duration": "4 hrs",
                "entry_fee": 0,
                "highlight": "Engineering marvel opening into dramatic Lahaul mountain landscapes.",
            },
            {
                "name": "Old Manali & Riverside Cafes",
                "type": "Relaxation",
                "duration": "2.5 hrs",
                "entry_fee": 0,
                "highlight": "Laid-back mountain cafes, live music, and serene Beas river walks.",
            },
            {
                "name": "Mall Road",
                "type": "Shopping",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Warm Kullu shawls, woollens, Tibetan handicrafts, and hot momos.",
            },
            {
                "name": "Jogini Waterfalls Trek",
                "type": "Adventure",
                "duration": "3 hrs",
                "entry_fee": 0,
                "highlight": "Scenic moderate forest hike leading to a sparkling mountain cascade.",
            },
            {
                "name": "Vashisht Hot Springs",
                "type": "Relaxation",
                "duration": "1.5 hrs",
                "entry_fee": 0,
                "highlight": "Natural geothermal sulphur springs nestled above the valley.",
            },
            {
                "name": "Naggar Castle",
                "type": "Historical",
                "duration": "1.5 hrs",
                "entry_fee": 50,
                "highlight": "15th-century stone-and-timber castle with sweeping valley views.",
            },
        ],
        "hotels": [
            {
                "name": "Zostel Old Manali",
                "tier": "Budget",
                "price_per_night": 1350,
                "rating": 4.5,
                "area": "Old Manali",
                "amenities": ["Mountain Balcony", "Bonfire", "Free Wi-Fi", "Cafe"],
            },
            {
                "name": "Snow Valley Resorts",
                "tier": "Mid-Range",
                "price_per_night": 3400,
                "rating": 4.6,
                "area": "Log Huts Area",
                "amenities": ["Valley View", "Breakfast", "Heated Rooms", "Garden"],
            },
            {
                "name": "Larisa Resort Manali",
                "tier": "Comfort",
                "price_per_night": 7200,
                "rating": 4.8,
                "area": "Haripur",
                "amenities": ["Apple Orchard", "Outdoor Heated Pool", "Spa", "Bonfire"],
            },
            {
                "name": "The Himalayan Resort & Spa",
                "tier": "Luxury",
                "price_per_night": 15800,
                "rating": 4.9,
                "area": "Hadimba Road",
                "amenities": ["Castle Architecture", "Fine Dining", "Heated Pool", "Spa"],
            },
        ],
        "local_food": [
            {"dish": "Himachali Siddu with Ghee", "place": "Mall Road Traditional Stalls", "avg_cost": 160, "type": "Veg"},
            {"dish": "Fresh Himalayan Trout", "place": "Johnson's Cafe", "avg_cost": 580, "type": "Non-Veg"},
            {"dish": "Wood-Fired Pizza & Hot Chocolate", "place": "Cafe 1947, Old Manali", "avg_cost": 450, "type": "Veg / Non-Veg"},
            {"dish": "Tibetan Thukpa & Momos", "place": "Chopsticks Restaurant", "avg_cost": 280, "type": "Veg / Non-Veg"},
        ],
        "transport_base_cost": {"Flight": 7200, "Train": 1900, "Bus": 1500, "Car": 3500, "Bike": 2600},
        "tips": [
            "Layer warm clothing even in summer—evenings drop quickly near Solang Valley.",
            "Leave early (6:30 AM) for Atal Tunnel & Sissu to avoid traffic.",
            "Keep cash handy for small roadside cafes and local mountain taxis.",
        ],
    },
    {
        "slug": "kerala",
        "name": "Kerala",
        "state_country": "Kerala, India",
        "tagline": "Tranquil Backwaters, Misty Tea Hills & God's Own Country",
        "description": (
            "Drift along palm-fringed Alleppey houseboats, wander emerald tea "
            "plantations in Munnar, and rejuvenate with authentic Ayurvedic calm."
        ),
        "image": "assets/images/kerala.jpg",
        "rating": 4.9,
        "recommended_days": 5,
        "avg_budget_per_person_per_day": 3600,
        "best_season": "September – March",
        "preferences": ["Nature", "Relaxation", "Spiritual", "Historical"],
        "attractions": [
            {
                "name": "Alleppey Backwater Houseboat",
                "type": "Relaxation",
                "duration": "5 hrs",
                "entry_fee": 1200,
                "highlight": "Iconic slow cruise through serene coconut-lined lagoons and canals.",
            },
            {
                "name": "Munnar Tea Gardens & Museum",
                "type": "Nature",
                "duration": "3 hrs",
                "entry_fee": 125,
                "highlight": "Rolling velvet-green tea hills and fragrant tasting sessions.",
            },
            {
                "name": "Eravikulam National Park",
                "type": "Nature",
                "duration": "2.5 hrs",
                "entry_fee": 200,
                "highlight": "Misty shola grasslands and home of the endangered Nilgiri Tahr.",
            },
            {
                "name": "Fort Kochi & Chinese Fishing Nets",
                "type": "Historical",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Art cafes, colonial lanes, and sunset fishing nets along the harbor.",
            },
            {
                "name": "Mattupetty Dam & Echo Point",
                "type": "Relaxation",
                "duration": "2 hrs",
                "entry_fee": 30,
                "highlight": "Calm emerald reservoir ideal for boating surrounded by hills.",
            },
            {
                "name": "Padmanabhaswamy Temple Heritage",
                "type": "Spiritual",
                "duration": "1.5 hrs",
                "entry_fee": 0,
                "highlight": "Grand Dravidian temple architecture rich in spiritual heritage.",
            },
            {
                "name": "Jew Town & Spice Market",
                "type": "Shopping",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Aromatic cardamom, black pepper, antiques, and handloom crafts.",
            },
            {
                "name": "Periyar Wildlife Boating",
                "type": "Adventure",
                "duration": "2.5 hrs",
                "entry_fee": 450,
                "highlight": "Spot elephants and birds along tranquil mist-covered lake banks.",
            },
        ],
        "hotels": [
            {
                "name": "Artiste Backwater Homestay",
                "tier": "Budget",
                "price_per_night": 1700,
                "rating": 4.5,
                "area": "Alleppey",
                "amenities": ["Canal View", "Homemade Breakfast", "Free Wi-Fi", "Canoe Rides"],
            },
            {
                "name": "Tea Valley Resort Munnar",
                "tier": "Mid-Range",
                "price_per_night": 4200,
                "rating": 4.6,
                "area": "Munnar",
                "amenities": ["Tea Estate Views", "Breakfast", "Campfire", "Guided Walk"],
            },
            {
                "name": "Punnamada Resort",
                "tier": "Comfort",
                "price_per_night": 8200,
                "rating": 4.8,
                "area": "Alleppey Lake",
                "amenities": ["Waterfront Cottages", "Ayurveda Spa", "Infinity Pool", "Dining"],
            },
            {
                "name": "Kumarakom Lake Resort",
                "tier": "Luxury",
                "price_per_night": 21000,
                "rating": 4.9,
                "area": "Kumarakom",
                "amenities": ["Meandering Pool", "Heritage Villas", "Private Cruise", "Ayurveda"],
            },
        ],
        "local_food": [
            {"dish": "Traditional Kerala Sadya", "place": "Dhe Puttu / Local Banana-Leaf Mess", "avg_cost": 320, "type": "Veg"},
            {"dish": "Appam with Vegetable / Chicken Stew", "place": "Kashi Art Cafe, Fort Kochi", "avg_cost": 380, "type": "Veg / Non-Veg"},
            {"dish": "Karimeen Pollichathu", "place": "Alleppey Houseboat Kitchen", "avg_cost": 520, "type": "Seafood"},
            {"dish": "Malabar Parotta & Roast", "place": "Paragon Restaurant", "avg_cost": 400, "type": "Veg / Non-Veg"},
        ],
        "transport_base_cost": {"Flight": 6800, "Train": 2100, "Bus": 1600, "Car": 3400, "Bike": 2500},
        "tips": [
            "Pair 2 nights in Munnar hills with 1 night on an Alleppey houseboat.",
            "Carry a light rain jacket—short tropical showers make the hills extra lush.",
            "Book Eravikulam National Park slots online during peak holiday weekends.",
        ],
    },
    {
        "slug": "varanasi",
        "name": "Varanasi",
        "state_country": "Uttar Pradesh, India",
        "tagline": "Timeless Ghats, Sacred Aarti & India's Spiritual Heartbeat",
        "description": (
            "Witness glowing Ganga Aarti at Dashashwamedh Ghat, drift at sunrise "
            "past ancient temples, and taste legendary Banarasi street food."
        ),
        "image": "assets/images/jaipur.jpg",
        "featured": False,
        "rating": 4.7,
        "recommended_days": 3,
        "avg_budget_per_person_per_day": 2500,
        "best_season": "October – March",
        "preferences": ["Spiritual", "Historical", "Shopping"],
        "attractions": [
            {
                "name": "Dashashwamedh Ghat Evening Aarti",
                "type": "Spiritual",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Spellbinding synchronized fire ceremony along the sacred Ganges.",
            },
            {
                "name": "Sunrise Boat Ride on the Ganga",
                "type": "Relaxation",
                "duration": "2 hrs",
                "entry_fee": 350,
                "highlight": "Peaceful golden sunrise drifting past 80+ iconic stone ghats.",
            },
            {
                "name": "Kashi Vishwanath Corridor",
                "type": "Spiritual",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Revered sacred temple newly connected directly to the riverfront.",
            },
            {
                "name": "Sarnath Buddhist Heritage Site",
                "type": "Historical",
                "duration": "2.5 hrs",
                "entry_fee": 50,
                "highlight": "Peaceful Dhamek Stupa and museum where Buddha gave his first sermon.",
            },
            {
                "name": "Assi Ghat Morning Subah-e-Banaras",
                "type": "Spiritual",
                "duration": "1.5 hrs",
                "entry_fee": 0,
                "highlight": "Dawn classical music, yoga, and glowing earthen lamps by the river.",
            },
            {
                "name": "Thatheri & Godowlia Bazaar",
                "type": "Shopping",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Authentic Banarasi silk sarees, brassware, and wooden toys.",
            },
            {
                "name": "Ramnagar Fort & Museum",
                "type": "Historical",
                "duration": "1.5 hrs",
                "entry_fee": 50,
                "highlight": "18th-century sandstone fort perched on the eastern bank of the river.",
            },
        ],
        "hotels": [
            {
                "name": "Stops Hostel Varanasi",
                "tier": "Budget",
                "price_per_night": 1100,
                "rating": 4.4,
                "area": "Godowlia",
                "amenities": ["Free Wi-Fi", "Ghat Walks", "Common Lounge", "AC Rooms"],
            },
            {
                "name": "BrijRama Palace Ghat View",
                "tier": "Luxury",
                "price_per_night": 16500,
                "rating": 4.9,
                "area": "Darbhanga Ghat",
                "amenities": ["Heritage Palace", "Boat Transfers", "Riverfront Dining", "Butler Service"],
            },
            {
                "name": "Hotel Alka Riverfront",
                "tier": "Mid-Range",
                "price_per_night": 2900,
                "rating": 4.5,
                "area": "Meer Ghat",
                "amenities": ["Terrace River View", "Breakfast", "Free Wi-Fi", "Airport Cab"],
            },
            {
                "name": "Taj Ganges Varanasi",
                "tier": "Comfort",
                "price_per_night": 6900,
                "rating": 4.8,
                "area": "Nadesar",
                "amenities": ["Lush Lawns", "Swimming Pool", "Spa", "Fine Dining"],
            },
        ],
        "local_food": [
            {"dish": "Kachori Sabzi & Jalebi", "place": "Ram Bhandar, Thatheri Bazaar", "avg_cost": 120, "type": "Veg"},
            {"dish": "Malaiyyo (Seasonal Saffron Foam)", "place": "Chowk Old City", "avg_cost": 90, "type": "Dessert"},
            {"dish": "Tamatar Chaat & Kulhad Lassi", "place": "Kashi Chat Bhandar", "avg_cost": 150, "type": "Veg"},
            {"dish": "Banarasi Sweet Paan", "place": "Keshav Tambul Bhandar", "avg_cost": 60, "type": "Veg"},
        ],
        "transport_base_cost": {"Flight": 5200, "Train": 1350, "Bus": 950, "Car": 2600, "Bike": 1900},
        "tips": [
            "Arrive at Dashashwamedh Ghat 45 minutes early for front-row evening aarti views.",
            "Wear comfortable slip-on footwear for temple visits and narrow old-city lanes.",
            "Morning boat rides offer the calmest lighting and best photographs.",
        ],
    },
    {
        "slug": "ladakh",
        "name": "Leh-Ladakh",
        "state_country": "Ladakh, India",
        "tagline": "Sapphire High-Altitude Lakes, Monasteries & Epic Mountain Passes",
        "description": (
            "Journey across breathtaking Himalayan deserts, crystal-blue Pangong Lake, "
            "whitewashed cliffside monasteries, and dramatic star-filled skies."
        ),
        "image": "assets/images/ladakh.jpg",
        "rating": 4.9,
        "recommended_days": 6,
        "avg_budget_per_person_per_day": 4400,
        "best_season": "May – September",
        "preferences": ["Adventure", "Nature", "Spiritual"],
        "attractions": [
            {
                "name": "Pangong Tso Lake",
                "type": "Nature",
                "duration": "4 hrs",
                "entry_fee": 0,
                "highlight": "World-famous color-changing alpine lake stretching across dramatic peaks.",
            },
            {
                "name": "Nubra Valley & Hunder Sand Dunes",
                "type": "Adventure",
                "duration": "4 hrs",
                "entry_fee": 0,
                "highlight": "High-altitude cold desert with double-humped Bactrian camels.",
            },
            {
                "name": "Khardung La Pass",
                "type": "Adventure",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Iconic mountain pass draped in prayer flags and sweeping snow views.",
            },
            {
                "name": "Shanti Stupa",
                "type": "Spiritual",
                "duration": "1.5 hrs",
                "entry_fee": 0,
                "highlight": "Radiant white peace dome with panoramic views of Leh town at sunset.",
            },
            {
                "name": "Thiksey Monastery",
                "type": "Spiritual",
                "duration": "2 hrs",
                "entry_fee": 50,
                "highlight": "Stunning 12-story hillside Tibetan monastery with Maitreya Buddha statue.",
            },
            {
                "name": "Magnetic Hill & Sangam Point",
                "type": "Nature",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Scenic confluence of the turquoise Zanskar and Indus rivers.",
            },
            {
                "name": "Main Leh Market",
                "type": "Shopping",
                "duration": "1.5 hrs",
                "entry_fee": 0,
                "highlight": "Pashmina shawls, singing bowls, dried apricots, and Tibetan souvenirs.",
            },
        ],
        "hotels": [
            {
                "name": "Zostel Leh",
                "tier": "Budget",
                "price_per_night": 1800,
                "rating": 4.5,
                "area": "Upper Karzoo",
                "amenities": ["Oxygen Support", "Mountain View", "Cafe", "Tour Desk"],
            },
            {
                "name": "The Driftwood Ladakh",
                "tier": "Mid-Range",
                "price_per_night": 4800,
                "rating": 4.7,
                "area": "Shey Valley",
                "amenities": ["Garden Views", "Breakfast & Dinner", "Hot Water", "Heated Rooms"],
            },
            {
                "name": "Grand Dragon Ladakh",
                "tier": "Comfort",
                "price_per_night": 9500,
                "rating": 4.8,
                "area": "Old Road, Leh",
                "amenities": ["Central Heating", "Luxury Dining", "Mountain Suites", "Oxygenated Rooms"],
            },
            {
                "name": "The Ultimate Travelling Camp",
                "tier": "Luxury",
                "price_per_night": 22000,
                "rating": 4.9,
                "area": "Thiksey",
                "amenities": ["Luxury Glamping", "Private Guide", "All Meals", "Monastery Views"],
            },
        ],
        "local_food": [
            {"dish": "Ladakhi Thukpa & Tingmo", "place": "The Tibetan Kitchen", "avg_cost": 320, "type": "Veg / Non-Veg"},
            {"dish": "Skyu Traditional Stew", "place": "Alchi Kitchen", "avg_cost": 380, "type": "Veg"},
            {"dish": "Fresh Apricot Jam & Butter Tea", "place": "Leh Organic Bakery", "avg_cost": 180, "type": "Veg"},
            {"dish": "Wood-Fired Yak Cheese Pizza", "place": "Gesmo Restaurant", "avg_cost": 460, "type": "Veg"},
        ],
        "transport_base_cost": {"Flight": 9800, "Train": 3200, "Bus": 2800, "Car": 5400, "Bike": 4200},
        "tips": [
            "Spend Day 1 resting and hydrating in Leh to acclimatize safely to altitude.",
            "Obtain Inner Line Permits online before heading to Pangong or Nubra Valley.",
            "Postpaid SIM cards work much better than prepaid SIMs across Ladakh.",
        ],
    },
    {
        "slug": "bali",
        "name": "Bali",
        "state_country": "Indonesia",
        "tagline": "Emerald Rice Terraces, Serene Temples & Tropical Island Bliss",
        "description": (
            "Discover lush Ubud jungles, cliffside ocean temples, tranquil beach clubs, "
            "and warm Balinese culture perfect for a dream international getaway."
        ),
        "image": "assets/images/bali.jpg",
        "rating": 4.9,
        "recommended_days": 5,
        "avg_budget_per_person_per_day": 5800,
        "best_season": "April – October",
        "preferences": ["Relaxation", "Nature", "Adventure", "Spiritual", "Shopping"],
        "attractions": [
            {
                "name": "Tegallalang Rice Terrace",
                "type": "Nature",
                "duration": "2.5 hrs",
                "entry_fee": 250,
                "highlight": "Iconic emerald layered rice fields framed by tropical palm swings.",
            },
            {
                "name": "Uluwatu Cliff Temple & Kecak Dance",
                "type": "Spiritual",
                "duration": "2.5 hrs",
                "entry_fee": 800,
                "highlight": "Dramatic oceanfront temple hosting hypnotic sunset fire dance shows.",
            },
            {
                "name": "Sacred Monkey Forest Sanctuary",
                "type": "Nature",
                "duration": "2 hrs",
                "entry_fee": 500,
                "highlight": "Moss-covered rainforest temples in the peaceful heart of Ubud.",
            },
            {
                "name": "Nusa Penida Island Tour",
                "type": "Adventure",
                "duration": "6 hrs",
                "entry_fee": 2400,
                "highlight": "Turquoise cliffs of Kelingking Beach and crystal-clear snorkeling bays.",
            },
            {
                "name": "Ubud Art Market",
                "type": "Shopping",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Woven rattan bags, handmade batik, silver jewelry, and woodwork.",
            },
            {
                "name": "Tanah Lot Sea Temple",
                "type": "Historical",
                "duration": "1.5 hrs",
                "entry_fee": 400,
                "highlight": "Picturesque volcanic rock shrine surrounded by rolling surf.",
            },
            {
                "name": "Seminyak Beach & Sunset Lounge",
                "type": "Relaxation",
                "duration": "3 hrs",
                "entry_fee": 0,
                "highlight": "Golden sands, artisan coffee roasters, and laid-back ocean sunsets.",
            },
        ],
        "hotels": [
            {
                "name": "Puri Garden Hotel & Hostel",
                "tier": "Budget",
                "price_per_night": 2800,
                "rating": 4.6,
                "area": "Ubud",
                "amenities": ["Pool", "Free Yoga", "Breakfast", "Wi-Fi"],
            },
            {
                "name": "Alaya Resort Ubud",
                "tier": "Mid-Range",
                "price_per_night": 6500,
                "rating": 4.8,
                "area": "Ubud",
                "amenities": ["Rice Field Views", "Spa", "Infinity Pool", "Breakfast"],
            },
            {
                "name": "The Anvaya Beach Resort",
                "tier": "Comfort",
                "price_per_night": 11500,
                "rating": 4.8,
                "area": "Kuta / Seminyak",
                "amenities": ["Beachfront", "Multiple Pools", "Fine Dining", "Spa"],
            },
            {
                "name": "Four Seasons Resort Sayan",
                "tier": "Luxury",
                "price_per_night": 29000,
                "rating": 4.9,
                "area": "Sayan, Ubud",
                "amenities": ["Riverfront Villas", "Private Pool", "Wellness Sanctuary", "Butler"],
            },
        ],
        "local_food": [
            {"dish": "Nasi Goreng & Satay Skewers", "place": "Warung Biah Biah, Ubud", "avg_cost": 350, "type": "Veg / Non-Veg"},
            {"dish": "Smoothie Bowl & Balinese Coffee", "place": "Kynd Community, Seminyak", "avg_cost": 480, "type": "Veg"},
            {"dish": "Gado-Gado Peanut Salad", "place": "Clear Cafe Ubud", "avg_cost": 420, "type": "Veg"},
            {"dish": "Fresh Grilled Seafood Platter", "place": "Jimbaran Bay Beach Cafes", "avg_cost": 1200, "type": "Seafood"},
        ],
        "transport_base_cost": {"Flight": 22000, "Train": 18000, "Bus": 17000, "Car": 24000, "Bike": 20000},
        "tips": [
            "Stay 2 nights in Ubud for culture/nature and 3 nights in Seminyak/Uluwatu for beaches.",
            "Indian citizens get Visa on Arrival (~₹2,800) with a valid passport.",
            "Dress modestly with a sarong when entering Balinese temples.",
        ],
    },
]

DESTINATION_MAP: Dict[str, Dict[str, Any]] = {d["slug"]: d for d in POPULAR_DESTINATIONS}


def find_destination(query: str) -> Dict[str, Any] | None:
    """Case-insensitive lookup by slug, name, or partial match."""
    if not query:
        return None
    normalized = query.strip().lower()
    if normalized in DESTINATION_MAP:
        return DESTINATION_MAP[normalized]
    for dest in POPULAR_DESTINATIONS:
        if normalized in dest["name"].lower() or normalized in dest["state_country"].lower() or dest["slug"] in normalized:
            return dest
    return None


def build_dynamic_destination(name: str, preferences: List[str]) -> Dict[str, Any]:
    """
    Generate a sensible structured destination template when a user types a
    city outside the curated sample list (e.g., Ooty, Shimla, Darjeeling, Paris).
    """
    clean_name = name.strip().title() or "Dream Destination"
    primary_prefs = preferences if preferences else ["Nature", "Historical", "Relaxation"]
    slug = clean_name.lower().replace(" ", "-")

    return {
        "slug": slug,
        "name": clean_name,
        "state_country": "Custom Destination",
        "tagline": f"Personalized Multi-Agent Travel Experience in {clean_name}",
        "description": (
            f"A thoughtfully crafted getaway to {clean_name} highlighting top local sights, "
            f"signature cuisine, comfortable stays, and balanced daily pacing."
        ),
        "image": "assets/images/hero-travel.jpg",
        "rating": 4.6,
        "recommended_days": 4,
        "avg_budget_per_person_per_day": 3400,
        "best_season": "Year-round (check local weather before departure)",
        "preferences": primary_prefs,
        "attractions": [
            {
                "name": f"{clean_name} Old Town & Heritage Quarter",
                "type": "Historical",
                "duration": "2.5 hrs",
                "entry_fee": 100,
                "highlight": f"Discover historic architecture, viewpoints, and local stories in {clean_name}.",
            },
            {
                "name": f"{clean_name} Scenic Viewpoint & Nature Park",
                "type": "Nature",
                "duration": "2.5 hrs",
                "entry_fee": 150,
                "highlight": "Lush greenery, crisp air, and panoramic photo stops.",
            },
            {
                "name": f"Central Artisan Market, {clean_name}",
                "type": "Shopping",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Browse handmade souvenirs, local textiles, spices, and street treats.",
            },
            {
                "name": f"{clean_name} Signature Temple / Cultural Center",
                "type": "Spiritual",
                "duration": "1.5 hrs",
                "entry_fee": 50,
                "highlight": "Quiet cultural sanctuary celebrating local traditions and calm.",
            },
            {
                "name": f"{clean_name} Adventure & Outdoor Trail",
                "type": "Adventure",
                "duration": "3 hrs",
                "entry_fee": 400,
                "highlight": "Guided scenic trail, cycling loop, or local outdoor activity.",
            },
            {
                "name": f"{clean_name} Waterfront / Sunset Promenade",
                "type": "Relaxation",
                "duration": "2 hrs",
                "entry_fee": 0,
                "highlight": "Golden-hour stroll followed by coffee at a top-rated local cafe.",
            },
        ],
        "hotels": [
            {
                "name": f"{clean_name} Urban Hostel & Stay",
                "tier": "Budget",
                "price_per_night": 1500,
                "rating": 4.3,
                "area": "City Center",
                "amenities": ["Free Wi-Fi", "AC Rooms", "Travel Desk", "Cafe"],
            },
            {
                "name": f"Comfort Inn {clean_name}",
                "tier": "Mid-Range",
                "price_per_night": 3600,
                "rating": 4.5,
                "area": "Prime District",
                "amenities": ["Breakfast Included", "Free Wi-Fi", "Room Service", "Parking"],
            },
            {
                "name": f"The Horizon Retreat {clean_name}",
                "tier": "Comfort",
                "price_per_night": 7200,
                "rating": 4.7,
                "area": "Scenic Zone",
                "amenities": ["Swimming Pool", "Spa", "Restaurant", "Airport Transfer"],
            },
            {
                "name": f"Grand Royal Sanctuary {clean_name}",
                "tier": "Luxury",
                "price_per_night": 16500,
                "rating": 4.9,
                "area": "Heritage Enclave",
                "amenities": ["Luxury Suites", "Fine Dining", "Heated Pool", "Concierge"],
            },
        ],
        "local_food": [
            {"dish": f"Traditional {clean_name} Thali / Platter", "place": "Top-Rated Local Kitchen", "avg_cost": 360, "type": "Veg / Non-Veg"},
            {"dish": "Famous Evening Street Snacks", "place": "Main Bazaar Food Lane", "avg_cost": 160, "type": "Veg"},
            {"dish": "Artisan Coffee & Local Dessert", "place": "Heritage Corner Cafe", "avg_cost": 260, "type": "Dessert"},
            {"dish": "Chef's Regional Dinner Special", "place": "City Rooftop Bistro", "avg_cost": 580, "type": "Veg / Non-Veg"},
        ],
        "transport_base_cost": {"Flight": 6500, "Train": 1700, "Bus": 1200, "Car": 3000, "Bike": 2200},
        "tips": [
            f"Note: {clean_name} is a custom destination generated with smart estimates—connect Gemini API in backend/.env for hyper-local live AI insights.",
            "Book accommodation near the main city center to cut down daily cab fares.",
            "Start sightseeing before 9:30 AM for peaceful experiences and better lighting.",
        ],
    }
