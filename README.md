# TripMate AI – Intelligent Multi-Agent Travel Planning & Recommendation System

TripMate AI is a modern, responsive, beginner-friendly travel planning website built with **HTML, CSS, JavaScript**, and a **Python Flask** multi-agent backend. It helps travellers plan personalized trips across India (or any custom city) based on their **starting location, destination, dates, number of travellers, budget in Indian Rupees (₹), travel preferences, and travel mode**.

---

## Key Features

- **Home Page (`index.html`)**: Hero section (`"Your Journey, Your Way"`), destination search bar, quick-pick chips, category filter pills, and popular destination cards.
- **Trip Planner (`planner.html`)**: Interactive form with validation, traveller stepper, INR budget presets, preference chips (Adventure, Nature, Historical, Spiritual, Shopping, Relaxation), travel mode selector (Flight, Train, Bus, Car), and live 5-agent progress tracker.
- **AI Travel Recommendations (`recommendations.html`)**: Recommended tourist attractions, best places to visit, hotels matched to your budget & room count, local food suggestions, packing tips, and the multi-agent execution trace.
- **Day-Wise Itinerary (`itinerary.html`)**: Structured Morning, Afternoon, and Evening schedule with places to visit, timings, meal ideas, daily costs, day tabs, **Copy Summary**, and **Print / Save PDF**.
- **Budget Breakdown (`budget.html`)**: Interactive SVG Donut Chart and category progress bars for **Transportation, Accommodation, Food, Sightseeing, and Other Expenses** in ₹ INR, plus savings tips.
- **About & Architecture (`about.html`)**: Visual multi-agent diagram, live backend health status, tech stack, and future Gemini API upgrade guide.

---

## Multi-Agent Architecture

Each of the five AI agents lives in its own Python module inside `backend/agents/`:

1. **`destination_agent.py`** — *Destination Agent*: Matches destination searches & preferences, or builds a custom destination profile for any city.
2. **`hotel_agent.py`** — *Hotel Agent*: Calculates rooms needed and recommends Budget Saver, Popular Choice, and Luxury stays.
3. **`itinerary_agent.py`** — *Itinerary Agent*: Creates balanced day-wise Morning, Afternoon, and Evening travel schedules.
4. **`budget_agent.py`** — *Budget Agent*: Estimates expenses in Indian Rupees (₹) across 5 categories and generates saving tips.
5. **`recommendation_agent.py`** — *Recommendation Agent*: Orchestrates the four specialist agents, merges everything into one JSON response, and optionally calls Gemini API when configured.

---

## Project Folder Structure

```text
tripmate-ai/
├── frontend/
│   ├── index.html              # Home page
│   ├── planner.html            # Trip planner form
│   ├── recommendations.html    # AI travel recommendations
│   ├── itinerary.html          # Day-wise itinerary
│   ├── budget.html             # Budget breakdown & SVG charts
│   ├── about.html              # Project overview & multi-agent architecture
│   ├── css/
│   │   └── styles.css          # Blue, white & light-purple responsive theme
│   └── js/
│       ├── config.js           # Backend API base URL config (no API keys!)
│       ├── api.js              # Fetch helper for Flask JSON endpoints
│       ├── main.js             # Shared navbar, footer, state & toast helpers
│       ├── home.js             # Popular destinations & search
│       ├── planner.js          # Form validation & agent runner
│       ├── recommendations.js  # Attractions, hotels, food & trace renderer
│       ├── itinerary.js        # Day-wise schedule, copy & print
│       └── budget.js           # INR KPIs, donut chart & expense bars
├── backend/
│   ├── app.py                  # Flask server (serves API + frontend)
│   ├── config.py               # Safe environment variable loader
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example            # Template for future Gemini API key
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── destination_agent.py
│   │   ├── hotel_agent.py
│   │   ├── itinerary_agent.py
│   │   ├── budget_agent.py
│   │   └── recommendation_agent.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── gemini_service.py   # Optional Gemini API wrapper with fallback
│   └── data/
│       └── destinations.json   # Rich sample data for 8 Indian destinations
├── .gitignore
└── README.md
```

---

## How to Install & Run (Beginner Guide)

### 1. Open a terminal inside the project folder
```bash
cd tripmate-ai/backend
```

### 2. Create and activate a virtual environment (recommended)
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 4. Start the Flask backend (serves the frontend too!)
```bash
python app.py
```

### 5. Open the website in your browser
Visit **[http://localhost:5000](http://localhost:5000)**

> Tip: You can also open `frontend/index.html` using VS Code Live Server while `python backend/app.py` is running — `config.js` automatically connects to `http://127.0.0.1:5000/api`.

---

## Optional: Connecting the Gemini API Later

By default, TripMate AI runs in **Sample Data Mode** so everything works immediately with no API key required. When you are ready to enable live Gemini AI summaries:

1. Install the Google GenAI SDK:
   ```bash
   pip install google-genai
   ```
2. Copy `backend/.env.example` to `backend/.env`.
3. Add your key inside `backend/.env` (never paste API keys into frontend JavaScript):
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key
   GEMINI_MODEL=gemini-2.5-flash
   ```
4. Restart `python backend/app.py`. The status badge on the Planner and About pages will switch to **Gemini Live**.

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/health` | Server status and AI mode (`sample` or `gemini`) |
| `GET` | `/api/destinations?q=&category=` | List or filter popular destinations |
| `GET` | `/api/destinations/<id>` | Full sample details for a single destination |
| `GET` | `/api/agents` | Metadata for the five specialized AI agents |
| `POST` | `/api/plan` | Run all 5 agents and return a personalized JSON travel plan |
