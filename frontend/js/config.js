/* ============================================================================
   TripMate AI – Frontend Configuration
   No API keys are ever stored in frontend JavaScript.
   When served by Flask (http://localhost:5000), relative '/api' works seamlessly.
   If you open the HTML via Live Server (e.g., port 5500), it automatically
   points to http://127.0.0.1:5000/api.
   ============================================================================ */

window.TRIPMATE_CONFIG = {
  API_BASE:
    window.location.protocol === "file:" ||
    (window.location.port && window.location.port !== "5000")
      ? "http://127.0.0.1:5000/api"
      : "/api",
  STORAGE_KEY: "tripmate_ai_current_plan",
  PREFILL_KEY: "tripmate_ai_prefill",
};
