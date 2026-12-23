/* ============================================================================
   TripMate AI – AI Travel Recommendations Renderer
   ============================================================================ */

document.addEventListener("DOMContentLoaded", () => {
  TripMate.renderChrome("recommendations");

  const root = document.getElementById("recommendations-root");
  const plan = TripMate.getPlan();

  if (!plan) {
    root.innerHTML = `
      <div class="empty-state">
        <div style="font-size:2.4rem;">🧭</div>
        <h3>No Trip Plan Generated Yet</h3>
        <p>Use the Trip Planner to create a custom journey, or load a ready-made Goa demo plan right now to explore all recommendations.</p>
        <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
          <a href="planner.html" class="btn btn-primary">Open Trip Planner</a>
          <button type="button" id="load-demo-btn" class="btn btn-secondary">Load Sample Goa Plan</button>
        </div>
      </div>
    `;
    const demoBtn = document.getElementById("load-demo-btn");
    demoBtn.addEventListener("click", async () => {
      demoBtn.disabled = true;
      demoBtn.textContent = "Generating...";
      try {
        await TripMate.loadDemoPlan("Goa");
        window.location.reload();
      } catch (err) {
        demoBtn.disabled = false;
        demoBtn.textContent = "Load Sample Goa Plan";
        TripMate.showToast("Start Flask backend (python backend/app.py) first.");
      }
    });
    return;
  }

  TripMate.renderTripSummaryBar(plan, "recommendations");

  const { trip, recommendations: rec, budget, agent_trace: trace, meta } = plan;

  root.innerHTML = `
    <!-- Personalized AI Summary -->
    <div class="card" style="background:var(--gradient-soft);border-color:var(--border-accent);margin-bottom:28px;">
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:10px;">
        <span class="eyebrow" style="margin:0;">Recommendation Agent Summary</span>
        <span class="tag ${meta.ai_mode === "gemini" ? "success" : "purple"}">
          ${meta.ai_mode === "gemini" ? "Enhanced by Gemini API" : "Curated Sample Data Mode"}
        </span>
      </div>
      <h2 style="font-size:1.45rem;margin-bottom:8px;">${TripMate.escapeHTML(rec.tagline)}</h2>
      <p style="color:var(--text-secondary);margin-bottom:12px;">${TripMate.escapeHTML(plan.summary)}</p>
      <div class="trip-meta-pills">
        <span class="tag">Best Time: ${TripMate.escapeHTML(trip.best_time)}</span>
        <span class="tag purple">Match Score: ${TripMate.escapeHTML(meta.match_score)}%</span>
        <span class="tag">Est. Total: ${TripMate.formatINR(budget.estimated_total)}</span>
        <span class="tag">Per Person: ${TripMate.formatINR(budget.per_person)}</span>
      </div>
    </div>

    <!-- Recommended Tourist Attractions -->
    <div style="margin-bottom:40px;">
      <div class="section-header left">
        <span class="eyebrow">Top Sights</span>
        <h2 class="section-title" style="font-size:1.65rem;">Recommended Tourist Attractions</h2>
        <p class="section-subtitle">Sorted first by your selected travel preferences.</p>
      </div>
      <div class="cards-grid-3">
        ${rec.attractions
          .map(
            (a) => `
            <div class="card card-hover" style="padding:20px;display:flex;flex-direction:column;gap:8px;">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                <span class="tag purple">${TripMate.escapeHTML(a.category)}</span>
                <span style="font-size:0.8rem;font-weight:700;color:var(--blue-700);">
                  ${a.entry_fee > 0 ? TripMate.formatINR(a.entry_fee) : "Free Entry"}
                </span>
              </div>
              <h3 style="font-size:1.05rem;">${TripMate.escapeHTML(a.name)}</h3>
              <p style="font-size:0.88rem;color:var(--text-muted);flex:1;">${TripMate.escapeHTML(a.description)}</p>
              <div style="font-size:0.8rem;color:var(--text-secondary);padding-top:8px;border-top:1px dashed var(--border-light);display:flex;justify-content:space-between;">
                <span>📍 ${TripMate.escapeHTML(a.area)}</span>
                <span>⏱ ${TripMate.escapeHTML(a.duration)}</span>
              </div>
            </div>
          `
          )
          .join("")}
      </div>
    </div>

    <!-- Best Places to Visit -->
    <div style="margin-bottom:40px;">
      <div class="section-header left">
        <span class="eyebrow">Must-See Highlights</span>
        <h2 class="section-title" style="font-size:1.65rem;">Best Places to Visit in ${TripMate.escapeHTML(trip.destination)}</h2>
      </div>
      <ul class="place-list">
        ${rec.best_places
          .map(
            (place, idx) => `
            <li class="place-item">
              <span class="place-num">${idx + 1}</span>
              <span>${TripMate.escapeHTML(place)}</span>
            </li>
          `
          )
          .join("")}
      </ul>
    </div>

    <!-- Recommended Hotels -->
    <div style="margin-bottom:40px;">
      <div class="section-header left">
        <span class="eyebrow">Hotel Agent Picks</span>
        <h2 class="section-title" style="font-size:1.65rem;">Recommended Hotels</h2>
        <p class="section-subtitle">
          Calculated for ${plan.hotel_plan.rooms_needed} room(s) × ${plan.hotel_plan.nights} night(s)
          based on your ₹${Number(trip.budget).toLocaleString("en-IN")} total budget.
        </p>
      </div>
      <div class="cards-grid-3">
        ${rec.hotels
          .map(
            (h) => `
            <div class="hotel-card ${h.recommended ? "recommended" : ""}">
              <span class="hotel-badge">${TripMate.escapeHTML(h.badge)}</span>
              <span class="tag" style="width:fit-content;">${TripMate.escapeHTML(h.tier)} · ★ ${TripMate.escapeHTML(h.rating)}</span>
              <h3 style="font-size:1.12rem;padding-right:80px;">${TripMate.escapeHTML(h.name)}</h3>
              <div style="font-size:0.84rem;color:var(--purple-700);font-weight:600;">📍 ${TripMate.escapeHTML(h.area)}</div>
              <p style="font-size:0.88rem;color:var(--text-muted);">${TripMate.escapeHTML(h.description)}</p>
              <div class="tag-row" style="margin-bottom:6px;">
                ${(h.amenities || []).map((am) => `<span class="tag purple">${TripMate.escapeHTML(am)}</span>`).join("")}
              </div>
              <div class="hotel-price">
                <div>
                  <small style="display:block;font-size:0.74rem;color:var(--text-muted);">Per night / room</small>
                  <strong>${TripMate.formatINR(h.price_per_night)}</strong>
                </div>
                <div style="text-align:right;">
                  <small style="display:block;font-size:0.74rem;color:var(--text-muted);">Est. stay total</small>
                  <span style="font-weight:700;color:var(--text-primary);">${TripMate.formatINR(h.estimated_stay_total)}</span>
                </div>
              </div>
            </div>
          `
          )
          .join("")}
      </div>
    </div>

    <!-- Local Food Suggestions -->
    <div style="margin-bottom:40px;">
      <div class="section-header left">
        <span class="eyebrow">Local Flavours</span>
        <h2 class="section-title" style="font-size:1.65rem;">Local Food Suggestions</h2>
      </div>
      <div class="cards-grid">
        ${rec.local_food
          .map(
            (f) => `
            <div class="food-card">
              <div style="display:flex;justify-content:space-between;align-items:center;">
                <span class="tag">${TripMate.escapeHTML(f.type)}</span>
                <span style="font-size:0.8rem;font-weight:700;color:var(--purple-700);">${TripMate.escapeHTML(f.price_range)}</span>
              </div>
              <h3 style="font-size:1.02rem;margin-top:4px;">${TripMate.escapeHTML(f.name)}</h3>
              <p style="font-size:0.86rem;color:var(--text-muted);flex:1;">${TripMate.escapeHTML(f.description)}</p>
              <div style="font-size:0.8rem;color:var(--text-secondary);padding-top:8px;border-top:1px dashed var(--border-light);">
                Where to try: <strong>${TripMate.escapeHTML(f.where_to_try)}</strong>
              </div>
            </div>
          `
          )
          .join("")}
      </div>
    </div>

    <!-- Estimated Travel Expenses + Packing Tips -->
    <div class="cards-grid-2" style="margin-bottom:36px;">
      <div class="card">
        <span class="eyebrow">Budget Snapshot</span>
        <h3 style="font-size:1.25rem;margin-bottom:12px;">Estimated Travel Expenses</h3>
        ${budget.categories
          .map(
            (cat) => `
            <div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid var(--border-light);font-size:0.93rem;">
              <span>${TripMate.escapeHTML(cat.label)}</span>
              <strong style="color:var(--blue-700);">${TripMate.formatINR(cat.amount)}</strong>
            </div>
          `
          )
          .join("")}
        <div style="display:flex;justify-content:space-between;padding-top:12px;font-size:1.08rem;">
          <strong>Estimated Total</strong>
          <strong style="color:var(--purple-700);">${TripMate.formatINR(budget.estimated_total)}</strong>
        </div>
        <div style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap;">
          <a href="budget.html" class="btn btn-primary btn-sm">View Full Budget Chart</a>
          <a href="itinerary.html" class="btn btn-secondary btn-sm">Open Day-Wise Itinerary</a>
        </div>
      </div>

      <div class="card">
        <span class="eyebrow">Travel Readiness</span>
        <h3 style="font-size:1.25rem;margin-bottom:12px;">Packing & Travel Tips</h3>
        <ul style="padding-left:18px;color:var(--text-secondary);display:grid;gap:10px;font-size:0.93rem;">
          ${(rec.packing_tips || []).map((tip) => `<li>${TripMate.escapeHTML(tip)}</li>`).join("")}
        </ul>
      </div>
    </div>

    <!-- Multi-Agent Execution Trace -->
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:14px;">
        <h3 style="font-size:1.15rem;">Multi-Agent Execution Trace</h3>
        <span class="tag success">All 5 Agents Completed</span>
      </div>
      <div class="cards-grid-3" style="gap:12px;">
        ${(trace || [])
          .map(
            (t) => `
            <div style="padding:14px;border-radius:12px;background:#f8fafc;border:1px solid var(--border-light);">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
                <strong style="font-size:0.88rem;color:var(--blue-700);">${TripMate.escapeHTML(t.agent)}</strong>
                <span style="font-size:0.74rem;color:var(--text-muted);">${TripMate.escapeHTML(t.duration_ms)} ms</span>
              </div>
              <p style="font-size:0.82rem;color:var(--text-secondary);">${TripMate.escapeHTML(t.summary)}</p>
            </div>
          `
          )
          .join("")}
      </div>
    </div>
  `;
});
