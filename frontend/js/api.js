/* ============================================================================
   TripMate AI – Backend API Wrapper
   Communicates with the Python Flask multi-agent backend using JSON.
   ============================================================================ */

window.TripMateAPI = {
  async request(path, options = {}) {
    const url = `${window.TRIPMATE_CONFIG.API_BASE}${path}`;
    const response = await fetch(url, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });

    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
      throw new Error(data.error || `Request failed (${response.status})`);
    }
    return data;
  },

  async checkHealth() {
    return this.request("/health");
  },

  async getDestinations(query = "", category = "") {
    const params = new URLSearchParams();
    if (query) params.set("q", query);
    if (category && category !== "All") params.set("category", category);
    const qs = params.toString();
    return this.request(`/destinations${qs ? `?${qs}` : ""}`);
  },

  async getAgents() {
    return this.request("/agents");
  },

  async generateTripPlan(payload) {
    return this.request("/plan", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
};
