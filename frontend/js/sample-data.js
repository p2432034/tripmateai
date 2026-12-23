/**
 * sample-data.js - Frontend sample destination data for TripMate AI.
 *
 * Used strictly as a friendly fallback if the Flask backend is not yet started
 * (for example, when previewing index.html directly in a browser).
 * When Flask is running, live JSON data from /api/* is always used first!
 */

window.TRIPMATE_SAMPLE_DESTINATIONS = [
  {
    slug: "jaipur",
    name: "Jaipur",
    state_country: "Rajasthan, India",
    tagline: "The Royal Pink City of Palaces, Forts & Vibrant Bazaars",
    description:
      "Explore grand Rajput forts, mirror-lined palaces, colorful bazaars, and iconic Rajasthani hospitality in the heart of Rajasthan.",
    image: "assets/images/jaipur.jpg",
    rating: 4.8,
    recommended_days: 3,
    avg_budget_per_person_per_day: 3200,
    best_season: "October – March",
    preferences: ["Historical", "Shopping", "Spiritual", "Relaxation"],
    featured: true,
  },
  {
    slug: "goa",
    name: "Goa",
    state_country: "Goa, India",
    tagline: "Sun-Kissed Beaches, Portuguese Charm & Coastal Vibes",
    description:
      "Unwind along golden Arabian Sea beaches, try thrilling water sports, explore historic churches, and enjoy lively seaside cafes.",
    image: "assets/images/goa.jpg",
    rating: 4.7,
    recommended_days: 4,
    avg_budget_per_person_per_day: 3800,
    best_season: "November – February",
    preferences: ["Relaxation", "Adventure", "Shopping", "Nature"],
    featured: true,
  },
  {
    slug: "kerala",
    name: "Kerala",
    state_country: "Kerala, India",
    tagline: "Tranquil Backwaters, Misty Tea Hills & God's Own Country",
    description:
      "Drift along palm-fringed Alleppey houseboats, wander emerald tea plantations in Munnar, and rejuvenate with authentic Ayurvedic calm.",
    image: "assets/images/kerala.jpg",
    rating: 4.9,
    recommended_days: 5,
    avg_budget_per_person_per_day: 3600,
    best_season: "September – March",
    preferences: ["Nature", "Relaxation", "Spiritual", "Historical"],
    featured: true,
  },
  {
    slug: "ladakh",
    name: "Leh-Ladakh",
    state_country: "Ladakh, India",
    tagline: "Sapphire High-Altitude Lakes, Monasteries & Epic Mountain Passes",
    description:
      "Journey across breathtaking Himalayan deserts, crystal-blue Pangong Lake, whitewashed cliffside monasteries, and dramatic star-filled skies.",
    image: "assets/images/ladakh.jpg",
    rating: 4.9,
    recommended_days: 6,
    avg_budget_per_person_per_day: 4400,
    best_season: "May – September",
    preferences: ["Adventure", "Nature", "Spiritual"],
    featured: true,
  },
  {
    slug: "bali",
    name: "Bali",
    state_country: "Indonesia",
    tagline: "Emerald Rice Terraces, Serene Temples & Tropical Island Bliss",
    description:
      "Discover lush Ubud jungles, cliffside ocean temples, tranquil beach clubs, and warm Balinese culture perfect for a dream international getaway.",
    image: "assets/images/bali.jpg",
    rating: 4.9,
    recommended_days: 5,
    avg_budget_per_person_per_day: 5800,
    best_season: "April – October",
    preferences: ["Relaxation", "Nature", "Adventure", "Spiritual", "Shopping"],
    featured: true,
  },
];

/**
 * Lightweight client-side fallback planner used ONLY if Flask backend is unreachable.
 */
window.buildLocalFallbackPlan = function (payload) {
  const destInput = (payload.destination || "").trim();
  const dest =
    window.TRIPMATE_SAMPLE_DESTINATIONS.find(
      (d) =>
        destInput &&
        (d.slug === destInput.toLowerCase() ||
          d.name.toLowerCase().includes(destInput.toLowerCase()))
    ) ||
    window.TRIPMATE_SAMPLE_DESTINATIONS[0];

  const isCustom =
    destInput &&
    !window.TRIPMATE_SAMPLE_DESTINATIONS.some((d) =>
      d.name.toLowerCase().includes(destInput.toLowerCase())
    );
  const destName = isCustom ? destInput : dest.name;

  const travellers = Math.max(1, parseInt(payload.travellers || 2, 10));
  const budget = Math.max(2000, parseFloat(payload.budget || 35000));
  const travelMode = payload.travel_mode || "Train";
  const prefs =
    payload.preferences && payload.preferences.length
      ? payload.preferences
      : ["Nature", "Relaxation"];

  let days = 3;
  if (payload.departure_date && payload.return_date) {
    const start = new Date(payload.departure_date);
    const end = new Date(payload.return_date);
    days = Math.max(1, Math.min(14, Math.round((end - start) / 86400000) + 1));
  }
  const nights = Math.max(1, days - 1);
  const rooms = Math.max(1, Math.ceil(travellers / 2));

  const transport = Math.round(
    (travelMode === "Flight" ? 5800 : travelMode === "Bus" ? 1100 : 1700) *
      travellers
  );
  const hotelNight = budget / (rooms * nights) > 5000 ? 3900 : 2100;
  const accommodation = Math.round(hotelNight * rooms * nights);
  const food = Math.round(750 * travellers * days);
  const sightseeing = Math.round(500 * travellers * days);
  const other = Math.round((transport + accommodation + food + sightseeing) * 0.11);
  const estimated = transport + accommodation + food + sightseeing + other;
  const remaining = Math.round(budget - estimated);

  const itineraryDays = [];
  for (let i = 1; i <= days; i++) {
    itineraryDays.push({
      day: i,
      date: `Day ${i}`,
      theme:
        i === 1
          ? `Arrival & First Taste of ${destName}`
          : i === days
          ? "Local Souvenirs & Return Journey"
          : `Sightseeing & ${prefs[0]} Discovery`,
      places_to_visit: [
        `${destName} Heritage Quarter`,
        `${destName} Scenic Viewpoint`,
        `${destName} Local Market`,
      ],
      morning: {
        time: "09:00 AM – 12:00 PM",
        title: `Morning Exploration in ${destName}`,
        place: `${destName} Main Attraction`,
        description: "Start early to enjoy crisp weather, iconic sights, and great photo stops.",
        estimated_cost: 450 * travellers,
      },
      afternoon: {
        time: "01:30 PM – 04:30 PM",
        title: "Regional Lunch & Cultural Sightseeing",
        place: `${destName} Old Town`,
        description: "Taste authentic local dishes followed by relaxed sightseeing.",
        estimated_cost: 550 * travellers,
      },
      evening: {
        time: "05:30 PM – 08:30 PM",
        title: "Sunset Point & Local Bazaar Stroll",
        place: `${destName} Sunset Promenade`,
        description: "Catch golden hour views, browse handicrafts, and enjoy dinner.",
        estimated_cost: 500 * travellers,
      },
      estimated_cost: 1500 * travellers,
    });
  }

  return {
    plan_id: "TM-OFFLINE",
    generated_at: new Date().toLocaleString(),
    engine: {
      mode: "browser_fallback",
      label: "Offline Preview Mode (Start Flask for full Python agents)",
    },
    trip_summary: {
      origin: payload.origin || "Bengaluru",
      destination_name: destName,
      destination_slug: dest.slug,
      state_country: isCustom ? "Custom Destination" : dest.state_country,
      image: isCustom ? "assets/images/hero-travel.jpg" : dest.image,
      tagline: dest.tagline,
      description: dest.description,
      departure_date: payload.departure_date || "Flexible",
      return_date: payload.return_date || "Flexible",
      days,
      nights,
      travellers,
      travel_mode: travelMode,
      preferences: prefs,
      budget_inr: Math.round(budget),
      match_score: 91,
      best_season: dest.best_season,
      is_custom_destination: isCustom,
      ai_summary: `Your ${days}-day ${destName} trip via ${travelMode} is estimated at ₹${estimated.toLocaleString("en-IN")} for ${travellers} traveller(s). Start the Python Flask backend for live multi-agent scoring and curated attractions.`,
    },
    recommendations: {
      reasons: [
        `Matches your interest in ${prefs.join(", ")}.`,
        `Balanced ${days}-day schedule sized for ${travellers} traveller(s).`,
        "Running in browser preview mode — start backend/app.py for full curated data.",
      ],
      attractions: [
        { name: `${destName} Heritage Landmark`, type: prefs[0], duration: "2.5 hrs", entry_fee: 100, highlight: "Top-rated historic & cultural viewpoint." },
        { name: `${destName} Scenic Nature Trail`, type: "Nature", duration: "2 hrs", entry_fee: 50, highlight: "Peaceful landscapes ideal for morning walks." },
        { name: `${destName} Artisan Bazaar`, type: "Shopping", duration: "2 hrs", entry_fee: 0, highlight: "Handicrafts, textiles, and local souvenirs." },
      ],
      best_places: [
        `${destName} Heritage Landmark`,
        `${destName} Scenic Nature Trail`,
        `${destName} Artisan Bazaar`,
      ],
      hotels: [
        { name: `${destName} Comfort Suites`, tier: "Mid-Range", price_per_night: hotelNight, rating: 4.6, area: "City Center", amenities: ["Free Wi-Fi", "Breakfast", "AC Rooms"], rooms_needed: rooms, nights, estimated_total_cost: accommodation, is_recommended: true },
        { name: `${destName} Backpacker Stay`, tier: "Budget", price_per_night: 1400, rating: 4.3, area: "Central Market", amenities: ["Free Wi-Fi", "Tour Desk"], rooms_needed: rooms, nights, estimated_total_cost: 1400 * rooms * nights, is_recommended: false },
      ],
      recommended_hotel: { name: `${destName} Comfort Suites`, tier: "Mid-Range", price_per_night: hotelNight, rating: 4.6, area: "City Center", estimated_total_cost: accommodation },
      local_food: [
        { dish: `Signature ${destName} Thali`, place: "Top Local Restaurant", avg_cost: 350, type: "Veg / Non-Veg" },
        { dish: "Evening Street Snacks & Chai", place: "Main Bazaar", avg_cost: 150, type: "Veg" },
      ],
      tips: [
        "Start backend/app.py to unlock all 5 Python Flask agents and curated destination databases.",
        "Book transport early to save up to 20% on round-trip fares.",
      ],
      alternatives: [],
    },
    itinerary: { agent: "Itinerary Agent (Preview)", total_days: days, days: itineraryDays },
    budget: {
      agent: "Budget Agent (Preview)",
      currency: "INR",
      user_budget: Math.round(budget),
      estimated_total: estimated,
      per_person_cost: Math.round(estimated / travellers),
      remaining_or_over: remaining,
      status: remaining >= 0 ? "Comfortable" : "Tight",
      status_message:
        remaining >= 0
          ? `Estimated costs are ₹${Math.abs(remaining).toLocaleString("en-IN")} under your budget.`
          : `Estimated costs exceed your budget by ₹${Math.abs(remaining).toLocaleString("en-IN")}.`,
      categories: [
        { key: "transportation", label: "Transportation", amount: transport, percentage: Math.round((transport / estimated) * 100), note: `Round-trip ${travelMode}`, color: "#2563EB" },
        { key: "accommodation", label: "Accommodation", amount: accommodation, percentage: Math.round((accommodation / estimated) * 100), note: `${rooms} room(s) × ${nights} night(s)`, color: "#6366F1" },
        { key: "food", label: "Food & Dining", amount: food, percentage: Math.round((food / estimated) * 100), note: "Local meals & cafes", color: "#8B5CF6" },
        { key: "sightseeing", label: "Sightseeing & Activities", amount: sightseeing, percentage: Math.round((sightseeing / estimated) * 100), note: "Entry tickets & experiences", color: "#38BDF8" },
        { key: "other", label: "Other Expenses", amount: other, percentage: Math.round((other / estimated) * 100), note: "Local transit & buffer", color: "#A78BFA" },
      ],
      saving_tips: [
        "Switch to Train or Bus for lower round-trip travel expenses.",
        "Share local cabs and stay near central transit hubs.",
      ],
    },
    agent_logs: [
      { agent: "Destination Agent", status: "preview", duration_ms: 1.0, summary: `Selected ${destName} (browser preview).` },
      { agent: "Hotel Agent", status: "preview", duration_ms: 0.8, summary: `Allocated ${rooms} room(s) for ${nights} night(s).` },
      { agent: "Budget Agent", status: "preview", duration_ms: 0.7, summary: `Estimated total ₹${estimated.toLocaleString("en-IN")}.` },
      { agent: "Itinerary Agent", status: "preview", duration_ms: 0.9, summary: `Built ${days}-day sample schedule.` },
      { agent: "Recommendation Agent", status: "preview", duration_ms: 3.4, summary: "Compiled offline preview plan." },
    ],
  };
};
