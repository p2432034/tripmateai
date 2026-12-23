/* ============================================================================
   TripMate AI – Day-Wise Itinerary Renderer
   ============================================================================ */

document.addEventListener("DOMContentLoaded", () => {
  TripMate.renderChrome("itinerary");

  const root = document.getElementById("itinerary-root");
  const plan = TripMate.getPlan();

  if (!plan || !Array.isArray(plan.itinerary) || !plan.itinerary.length) {
    root.innerHTML = `
      <div class="empty-state">
        <div style="font-size:2.4rem;">📅</div>
        <h3>No Itinerary Created Yet</h3>
        <p>Plan a trip first to generate a personalized morning, afternoon, and evening schedule — or load a sample Jaipur plan.</p>
        <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
          <a href="planner.html" class="btn btn-primary">Plan My Trip</a>
          <button type="button" id="load-demo-btn" class="btn btn-secondary">Load Sample Jaipur Plan</button>
        </div>
      </div>
    `;
    document.getElementById("load-demo-btn").addEventListener("click", async (e) => {
      e.target.disabled = true;
      e.target.textContent = "Generating...";
      try {
        await TripMate.loadDemoPlan("Jaipur");
        window.location.reload();
      } catch {
        e.target.disabled = false;
        e.target.textContent = "Load Sample Jaipur Plan";
        TripMate.showToast("Start Flask backend (python backend/app.py) first.");
      }
    });
    return;
  }

  TripMate.renderTripSummaryBar(plan, "itinerary");

  const days = plan.itinerary;
  let activeFilter = "all";

  function renderSlot(label, icon, cssClass, slot) {
    return `
      <div class="slot-card ${cssClass}">
        <div class="slot-label">
          <span>${icon} ${label}</span>
          <span>${TripMate.escapeHTML(slot.time || "")}</span>
        </div>
        <h4>${TripMate.escapeHTML(slot.title)}</h4>
        <p>${TripMate.escapeHTML(slot.description)}</p>
        ${
          slot.meal_note
            ? `<div style="font-size:0.8rem;background:var(--bg-soft-purple);color:var(--purple-700);padding:6px 10px;border-radius:8px;font-weight:500;">🍽 ${TripMate.escapeHTML(slot.meal_note)}</div>`
            : ""
        }
        <div class="slot-footer">
          <span>📍 ${TripMate.escapeHTML(slot.place)} · ${TripMate.escapeHTML(slot.duration)}</span>
          <span style="color:var(--blue-700);">${slot.estimated_cost > 0 ? TripMate.formatINR(slot.estimated_cost) : "Free"}</span>
        </div>
      </div>
    `;
  }

  function renderDays() {
    const visible = activeFilter === "all" ? days : days.filter((d) => String(d.day) === activeFilter);
    const listEl = document.getElementById("itinerary-days-list");
    listEl.innerHTML = visible
      .map(
        (d) => `
        <article class="day-card">
          <div class="day-card-header">
            <div>
              <h3>${TripMate.escapeHTML(d.title)}</h3>
              <span style="font-size:0.85rem;color:var(--text-muted);">${TripMate.escapeHTML(d.date_label)}</span>
            </div>
            <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">
              <span class="day-cost-pill">${TripMate.formatINR(d.estimated_cost_per_person)} / person</span>
              <span class="day-cost-pill" style="background:var(--gradient-brand);color:#fff;border:none;">
                ${TripMate.formatINR(d.estimated_total_cost)} group est.
              </span>
            </div>
          </div>

          <div class="slots-grid">
            ${renderSlot("Morning", "🌅", "morning", d.morning)}
            ${renderSlot("Afternoon", "☀️", "afternoon", d.afternoon)}
            ${renderSlot("Evening", "🌆", "evening", d.evening)}
          </div>

          <div class="day-places-bar">
            <strong>Places to visit:</strong>
            ${(d.places_to_visit || [])
              .map((p) => `<span class="tag">${TripMate.escapeHTML(p)}</span>`)
              .join("")}
            <span style="margin-left:auto;font-size:0.78rem;">*Includes ₹300/person local transit & snacks buffer</span>
          </div>
        </article>
      `
      )
      .join("");
  }

  root.innerHTML = `
    <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px;margin-bottom:20px;" class="no-print">
      <div class="day-tabs" style="margin-bottom:0;" id="day-tabs">
        <button class="day-tab active" data-day="all">All ${days.length} Days</button>
        ${days.map((d) => `<button class="day-tab" data-day="${d.day}">Day ${d.day}</button>`).join("")}
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button type="button" id="copy-itinerary-btn" class="btn btn-secondary btn-sm">Copy Summary</button>
        <button type="button" id="print-itinerary-btn" class="btn btn-primary btn-sm">Print / Save PDF</button>
      </div>
    </div>

    <div id="itinerary-days-list"></div>
  `;

  document.querySelectorAll("#day-tabs .day-tab").forEach((tab) => {
    tab.addEventListener("click", () => {
      document.querySelectorAll("#day-tabs .day-tab").forEach((t) => t.classList.remove("active"));
      tab.classList.add("active");
      activeFilter = tab.dataset.day;
      renderDays();
    });
  });

  document.getElementById("print-itinerary-btn").addEventListener("click", () => window.print());

  document.getElementById("copy-itinerary-btn").addEventListener("click", async () => {
    const lines = [
      `TripMate AI Itinerary: ${plan.trip.starting_location} -> ${plan.trip.destination}`,
      `Dates: ${plan.trip.departure_date} to ${plan.trip.return_date} (${plan.trip.days} days, ${plan.trip.travellers} travellers)`,
      "",
    ];
    days.forEach((d) => {
      lines.push(`${d.title} (${d.date_label}) — Est. ${TripMate.formatINR(d.estimated_total_cost)}`);
      lines.push(`  Morning:   ${d.morning.title} (${d.morning.place})`);
      lines.push(`  Afternoon: ${d.afternoon.title} (${d.afternoon.place})`);
      lines.push(`  Evening:   ${d.evening.title} (${d.evening.place})`);
      lines.push("");
    });
    try {
      await navigator.clipboard.writeText(lines.join("\n"));
      TripMate.showToast("Itinerary copied to clipboard!");
    } catch {
      TripMate.showToast("Copy unavailable — please use Print / Save PDF.");
    }
  });

  renderDays();
});
