/* ============================================================================
   TripMate AI – Budget Breakdown & Inline SVG Donut Chart
   ============================================================================ */

document.addEventListener("DOMContentLoaded", () => {
  TripMate.renderChrome("budget");

  const root = document.getElementById("budget-root");
  const plan = TripMate.getPlan();

  if (!plan || !plan.budget) {
    root.innerHTML = `
      <div class="empty-state">
        <div style="font-size:2.4rem;">💰</div>
        <h3>No Budget Breakdown Yet</h3>
        <p>Generate a trip plan to calculate Transportation, Accommodation, Food, Sightseeing, and Other expenses in Indian Rupees (₹).</p>
        <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
          <a href="planner.html" class="btn btn-primary">Plan My Trip</a>
          <button type="button" id="load-demo-btn" class="btn btn-secondary">Load Sample Manali Plan</button>
        </div>
      </div>
    `;
    document.getElementById("load-demo-btn").addEventListener("click", async (e) => {
      e.target.disabled = true;
      e.target.textContent = "Generating...";
      try {
        await TripMate.loadDemoPlan("Manali");
        window.location.reload();
      } catch {
        e.target.disabled = false;
        e.target.textContent = "Load Sample Manali Plan";
        TripMate.showToast("Start Flask backend (python backend/app.py) first.");
      }
    });
    return;
  }

  TripMate.renderTripSummaryBar(plan, "budget");

  const b = plan.budget;
  const statusClass =
    b.status === "within_budget" ? "success" : b.status === "slightly_over" ? "warning" : "danger";

  // Build crisp responsive SVG donut chart
  const size = 240;
  const radius = 88;
  const stroke = 32;
  const circumference = 2 * Math.PI * radius;
  let offset = 0;

  const segments = b.categories
    .map((cat) => {
      const share = Math.max(0.01, cat.amount / Math.max(1, b.estimated_total));
      const dash = share * circumference;
      const svgSeg = `
        <circle
          cx="${size / 2}"
          cy="${size / 2}"
          r="${radius}"
          fill="none"
          stroke="${cat.color}"
          stroke-width="${stroke}"
          stroke-dasharray="${dash} ${circumference - dash}"
          stroke-dashoffset="${-offset}"
          transform="rotate(-90 ${size / 2} ${size / 2})"
        >
          <title>${TripMate.escapeHTML(cat.label)}: ${TripMate.formatINR(cat.amount)} (${cat.percent}%)</title>
        </circle>
      `;
      offset += dash;
      return svgSeg;
    })
    .join("");

  root.innerHTML = `
    <!-- Budget Status Banner -->
    <div class="alert ${statusClass}" style="margin-bottom:24px;font-size:0.96rem;">
      <strong style="white-space:nowrap;">${TripMate.escapeHTML(b.status_label)}:</strong>
      <span>${TripMate.escapeHTML(b.status_message)}</span>
    </div>

    <!-- Top KPI Cards -->
    <div class="kpi-grid">
      <div class="kpi-card highlight">
        <div class="kpi-label">Estimated Trip Total</div>
        <div class="kpi-value">${TripMate.formatINR(b.estimated_total)}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Your Target Budget</div>
        <div class="kpi-value">${TripMate.formatINR(b.user_budget)}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Cost Per Person</div>
        <div class="kpi-value">${TripMate.formatINR(b.per_person)}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Average Per Day</div>
        <div class="kpi-value">${TripMate.formatINR(b.per_day)}</div>
      </div>
    </div>

    <!-- Donut Chart + Detailed Category Breakdown -->
    <div class="budget-grid" style="margin-bottom:28px;">
      <div class="card donut-wrap">
        <h3 style="font-size:1.2rem;align-self:flex-start;">Expense Distribution</h3>
        <svg viewBox="0 0 ${size} ${size}" width="240" height="240" role="img" aria-label="Trip Budget Donut Chart">
          <circle cx="${size / 2}" cy="${size / 2}" r="${radius}" fill="none" stroke="#eef2ff" stroke-width="${stroke}" />
          ${segments}
          <text x="50%" y="47%" text-anchor="middle" fill="#64748b" font-size="13" font-weight="600">TOTAL EST.</text>
          <text x="50%" y="56%" text-anchor="middle" fill="#0f172a" font-size="22" font-weight="800">${TripMate.formatINR(b.estimated_total)}</text>
        </svg>
        <div class="donut-legend">
          ${b.categories
            .map(
              (c) => `
              <div class="legend-item">
                <span class="legend-swatch" style="background:${c.color};"></span>
                <span>${TripMate.escapeHTML(c.label)} (${c.percent}%)</span>
              </div>
            `
            )
            .join("")}
        </div>
      </div>

      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;flex-wrap:wrap;gap:8px;">
          <h3 style="font-size:1.2rem;">Category-Wise Breakdown (INR)</h3>
          <span class="tag purple">${b.utilization_percent}% of target budget</span>
        </div>
        ${b.categories
          .map(
            (c) => `
            <div class="expense-row">
              <div class="expense-top">
                <strong>${TripMate.escapeHTML(c.label)}</strong>
                <span class="expense-amount">${TripMate.formatINR(c.amount)} <small style="color:var(--text-muted);font-weight:500;">(${c.percent}%)</small></span>
              </div>
              <div class="progress-track">
                <div class="progress-fill" style="width:${Math.max(4, c.percent)}%;background:${c.color};"></div>
              </div>
              <div class="expense-note">${TripMate.escapeHTML(c.note)}</div>
            </div>
          `
          )
          .join("")}
      </div>
    </div>

    <!-- Budget Saving Tips -->
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-bottom:14px;">
        <div>
          <span class="eyebrow" style="margin-bottom:8px;">Smart Savings</span>
          <h3 style="font-size:1.2rem;">Tips from the Budget Agent</h3>
        </div>
        <div style="display:flex;gap:10px;flex-wrap:wrap;" class="no-print">
          <a href="planner.html" class="btn btn-secondary btn-sm">Adjust Budget or Mode</a>
          <button type="button" id="print-budget-btn" class="btn btn-primary btn-sm">Print Budget</button>
        </div>
      </div>
      <div class="cards-grid-2" style="gap:12px;">
        ${(b.saving_tips || [])
          .map(
            (tip) => `
            <div style="padding:14px 16px;border-radius:12px;background:var(--bg-soft-blue);border:1px solid var(--border-accent);font-size:0.9rem;color:var(--text-secondary);">
              💡 ${TripMate.escapeHTML(tip)}
            </div>
          `
          )
          .join("")}
      </div>
    </div>
  `;

  document.getElementById("print-budget-btn").addEventListener("click", () => window.print());
});
