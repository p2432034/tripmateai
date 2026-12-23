"""
TripMate AI – Flask Backend Server

Runs the Multi-Agent Travel Planning API and also serves the frontend folder
so you can run the entire website with a single command:
    python app.py
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from config import DESTINATIONS_FILE, FLASK_DEBUG, FRONTEND_DIR, PORT
from services.gemini_service import GeminiService
from agents.recommendation_agent import RecommendationAgent

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
CORS(app)

# Initialize shared AI service & multi-agent orchestrator
gemini_service = GeminiService()
orchestrator = RecommendationAgent(
    data_file=DESTINATIONS_FILE,
    gemini_service=gemini_service,
)


# ---------------------------------------------------------------------------
# API Routes
# ---------------------------------------------------------------------------

@app.route("/api/health", methods=["GET"])
def health_check():
    """Verify the backend is running and report whether Gemini API is active."""
    return jsonify({
        "status": "ok",
        "service": "TripMate AI Multi-Agent Backend",
        "ai_mode": gemini_service.get_mode(),
        "gemini_configured": gemini_service.is_configured(),
        "destinations_count": len(orchestrator.destination_agent.destinations),
    })


@app.route("/api/destinations", methods=["GET"])
def list_destinations():
    """Return popular destinations, optionally filtered by ?q= and ?category=."""
    query = request.args.get("q", "")
    category = request.args.get("category", "")
    results = orchestrator.destination_agent.search(query=query, category=category)
    return jsonify({
        "count": len(results),
        "destinations": results,
    })


@app.route("/api/destinations/<dest_id>", methods=["GET"])
def get_destination(dest_id: str):
    """Return full sample details for one destination."""
    dest = orchestrator.destination_agent.get_by_id(dest_id)
    if not dest:
        return jsonify({"error": f"Destination '{dest_id}' not found."}), 404
    return jsonify(dest)


@app.route("/api/agents", methods=["GET"])
def list_agents():
    """Return architecture metadata for all five AI agents."""
    return jsonify({
        "agents": orchestrator.get_agent_catalog(),
        "ai_mode": gemini_service.get_mode(),
    })


@app.route("/api/plan", methods=["POST"])
def create_trip_plan():
    """
    Generate a personalized multi-agent travel plan.

    Expected JSON body:
    {
      "starting_location": "Mumbai",
      "destination": "Goa",
      "departure_date": "2027-01-15",
      "return_date": "2027-01-18",
      "travellers": 2,
      "budget": 30000,
      "preferences": ["Relaxation", "Nature"],
      "travel_mode": "Flight"
    }
    """
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Invalid JSON request body."}), 400

    # Basic beginner-friendly validation
    try:
        travellers = int(payload.get("travellers", 2))
        if travellers < 1 or travellers > 30:
            return jsonify({"error": "Number of travellers must be between 1 and 30."}), 400
    except (ValueError, TypeError):
        return jsonify({"error": "Number of travellers must be a valid whole number."}), 400

    try:
        budget = float(payload.get("budget", 25000))
        if budget < 1000:
            return jsonify({"error": "Please enter a total budget of at least ₹1,000."}), 400
    except (ValueError, TypeError):
        return jsonify({"error": "Total budget must be a valid number in INR."}), 400

    plan = orchestrator.generate_plan(payload)
    return jsonify(plan), 200


# ---------------------------------------------------------------------------
# Frontend Static Routes
# ---------------------------------------------------------------------------

@app.route("/")
def serve_index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/<path:filename>")
def serve_frontend(filename: str):
    target = FRONTEND_DIR / filename
    if target.is_file():
        return send_from_directory(FRONTEND_DIR, filename)
    return send_from_directory(FRONTEND_DIR, "index.html")


if __name__ == "__main__":
    print("=" * 60)
    print("TripMate AI – Multi-Agent Travel Planning Server")
    print(f"Open in browser : http://localhost:{PORT}")
    print(f"AI Mode         : {gemini_service.get_mode().upper()} "
          f"({'live Gemini API' if gemini_service.is_configured() else 'sample data fallback'})")
    print("=" * 60)
    app.run(host="127.0.0.1", port=PORT, debug=FLASK_DEBUG)
