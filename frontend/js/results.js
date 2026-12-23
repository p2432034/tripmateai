/**
 * results.js - Renders AI Travel Recommendations on results.html.
 */

document.addEventListener("DOMContentLoaded", () => {
  const container = document.getElementById("resultsContainer");
  const subtitle = document.getElementById("resultsSubtitle");
  const footerMeta = document.getElementById("planMetaFooter");
  const printBtn = document.getElementById("printPlanBtn");

  if (printBtn) {
    printBtn.addEventListener("click", () => window.print());
  }

  const plan = window.TripMateUI.loadPlan();
  if (!plan || !plan.trip_summary) {
    window.TripMateUI.renderEmptyState(
      container,
      "No Trip Plan Generated Yet",
      "Use our interactive Trip Planner to tell TripMate AI where you want to go, your INR budget, and your interests."
    );
    return;
  }

  const { trip_summary: s, recommendations: rec, budget, agent_logs: logs, engine } = plan;
  const esc = window.TripMateUI.escapeHTML;
  const inr = window.TripMateUI.formatINR;

  if (subtitle) {
    subtitle.textContent = `${s.origin} → ${s.destination_name} • ${s.days} day(s) • ${s.travellers} traveller(s) • Powered by 5 AI agents.`;
  }
  if (footerMeta) {
    footerMeta.textContent = `Plan ID: ${plan.plan_id || "TM"} • Engine: ${engine?.label || "Sample Engine"}`;
  }

  const statusChipClass =
    budget.status === "Comfortable"
      ? "chip-success"
      : budget.status === "Balanced"
      ? "chip"
      : "chip-warning";

  const attractionsHtml = (rec.attractions || [])
    .map(
      (a) => `
      <div class="card card-hover info-card">
        <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px; margin-bottom:8px;">
          <span class="chip chip-purple">${esc(a.type)}</span>
          <span style="font-size:0.8rem; color:var(--text-muted); font-weight:600;">${esc(a.duration)}</span>
        </div>
        <h3>${esc(a.name)}</h3>
        <p style="margin: 6px 0 12px;">${esc(a.highlight)}</p>
        <div style="font-size:0.84rem; font-weight:600; color:var(--primary-deep);">
          Entry: ${a.entry_fee > 0 ? `${inr(a.entry_fee)} / person` : "Free Entry"}
        </div>
      </div>
    `
    )
    .join("");

  const hotelsHtml = (rec.hotels || [])
    .map(
      (h) => `
      <div class="card card-hover hotel-card ${h.is_recommended ? "recommended" : ""}">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
          <span class="chip ${h.is_recommended ? "chip-purple" : ""}">
            ${h.is_recommended ? "⭐ Best Match • " : ""}${esc(h.tier)}
          </span>
          <span style="font-size:0.86rem; font-weight:700;">★ ${h.rating}</span>
        </div>
        <h3>${esc(h.name)}</h3>
        <p style="font-size:0.85rem; color:var(--text-muted);">📍 ${esc(h.area)}</p>
        <div class="hotel-price">${inr(h.price_per_night)} <span style="font-size:0.8rem; font-weight:500; color:var(--text-muted);">/ night / room</span></div>
        <div style="font-size:0.83rem; color:var(--text-secondary);">
          Est. stay (${h.rooms_needed || 1} room × ${h.nights || s.nights} night): <strong>${inr(h.estimated_total_cost)}</strong>
        </div>
        <div class="amenities-list" style="margin-top:6px;">
          ${(h.amenities || []).map((am) => `<span class="chip" style="font-size:0.74rem; padding:4px 9px;">${esc(am)}</span>`).join("")}
        </div>
      </div>
    `
    )
    .join("");

  const foodHtml = (rec.local_food || [])
    .map(
      (f) => `
      <div class="food-row">
        <div>
          <strong style="display:block; font-size:0.96rem;">${esc(f.dish)}</strong>
          <span style="font-size:0.84rem; color:var(--text-secondary);">📍 ${esc(f.place)} • ${esc(f.type)}</span>
        </div>
        <span class="chip">${inr(f.avg_cost)} avg</span>
      </div>
    `
    )
    .join("");

  const bestPlacesHtml = (rec.best_places || [])
    .map((p, i) => `<span class="chip">${i + 1}. ${esc(p)}</span>`)
    .join("");

  const reasonsHtml = (rec.reasons || [])
    .map((r) => `<li style="margin-bottom:6px;">✅ ${esc(r)}</li>`)
    .join("");

  const tipsHtml = (rec.tips || [])
    .map((t) => `<li style="margin-bottom:8px;">💡 ${esc(t)}</li>`)
    .join("");

  const traceHtml = (logs || [])
    .map(
      (log) => `
      <div class="trace-item">
        <strong>${esc(log.agent)}</strong>
        <p>${esc(log.summary)}</p>
        <small style="color:var(--purple); font-weight:600; display:block; margin-top:6px;">${log.duration_ms} ms • ${esc(log.status)}</small>
      </div>
    `
    )
    .join("");

  container.innerHTML = `
    <!-- Overview Banner Card -->
    <div class="card trip-overview-card fade-up">
      <div class="trip-overview-img">
        <img src="${esc(s.image)}" alt="${esc(s.destination_name)}" />
        <span class="match-badge">🎯 ${s.match_score}% AI Match</span>
      </div>
      <div class="trip-overview-body">
        <div style="display:flex; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
          <span class="chip chip-purple">${esc(s.state_country)}</span>
          <span class="chip ${statusChipClass}">Budget: ${esc(budget.status)}</span>
          <span class="chip">${esc(s.travel_mode)}</span>
        </div>
        <h2 style="font-size:1.95rem; margin-bottom:8px;">${esc(s.destination_name)}</h2>
        <p style="color:var(--text-secondary); margin-bottom:12px;">${esc(s.ai_summary)}</p>
        <ul style="list-style:none; font-size:0.88rem; color:var(--text-secondary);">${reasonsHtml}</ul>

        <div class="summary-stats">
          <div class="stat-tile">
            <span>Duration</span>
            <strong>${s.days}D / ${s.nights}N</strong>
          </div>
          <div class="stat-tile">
            <span>Travellers</span>
            <strong>${s.travellers} Guest(s)</strong>
          </div>
          <div class="stat-tile">
            <span>Estimated Total</span>
            <strong>${inr(budget.estimated_total)}</strong>
          </div>
          <div class="stat-tile">
            <span>Per Person</span>
            <strong>${inr(budget.per_person_cost)}</strong>
          </div>
        </div>
      </div>
    </div>

    <!-- Best Places to Visit Quick Strip -->
    <div class="card info-card fade-up" style="margin-bottom: 28px;">
      <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; margin-bottom:12px;">
        <h3>📍 Best Places to Visit in ${esc(s.destination_name)}</h3>
        <span style="font-size:0.84rem; color:var(--text-muted);">Best Season: <strong>${esc(s.best_season)}</strong></span>
      </div>
      <div style="display:flex; flex-wrap:wrap; gap:8px;">${bestPlacesHtml}</div>
    </div>

    <!-- Recommended Tourist Attractions -->
    <div style="margin-bottom: 12px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
      <h2 style="font-size:1.5rem;">🏛️ Recommended Tourist Attractions</h2>
      <a href="itinerary.html" class="btn btn-secondary btn-sm">See Day-Wise Schedule →</a>
    </div>
    <div class="three-col-grid">${attractionsHtml}</div>

    <!-- Recommended Hotels -->
    <div style="margin-bottom: 12px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
      <h2 style="font-size:1.5rem;">🏨 Recommended Hotels</h2>
      <span class="chip">Selected by Hotel Agent</span>
    </div>
    <div class="two-col-grid">${hotelsHtml}</div>

    <!-- Local Food & Travel Tips -->
    <div class="two-col-grid">
      <div class="card info-card">
        <h3 style="margin-bottom:14px;">🍲 Local Food Suggestions</h3>
        <div style="display:flex; flex-direction:column; gap:10px;">${foodHtml}</div>
      </div>
      <div class="card info-card" style="background:var(--gradient-soft); border-color:var(--purple-border);">
        <h3 style="margin-bottom:14px;">🧭 Smart Travel Tips</h3>
        <ul style="list-style:none; font-size:0.93rem; color:var(--text-secondary);">${tipsHtml}</ul>
        <div style="margin-top:20px; display:flex; gap:10px; flex-wrap:wrap;">
          <a href="itinerary.html" class="btn btn-primary btn-sm">Open Full Itinerary →</a>
          <a href="budget.html" class="btn btn-secondary btn-sm">View Budget Breakdown</a>
        </div>
      </div>
    </div>

    <!-- Transparent Multi-Agent Execution Trace -->
    <div class="card trace-card fade-up">
      <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px;">
        <div>
          <h3>🤖 Multi-Agent Execution Trace</h3>
          <p style="font-size:0.86rem; color:var(--text-secondary);">
            Live summary of how each specialized Python agent contributed to this plan.
          </p>
        </div>
        <span class="chip chip-purple">${esc(engine?.label || "Sample Engine")}</span>
      </div>
      <div class="trace-list">${traceHtml}</div>
    </div>
  `;
});
