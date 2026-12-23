/* ============================================================================
   TripMate AI – Home Page Logic (Search + Popular Destinations)
   ============================================================================ */

document.addEventListener("DOMContentLoaded", () => {
  TripMate.renderChrome("home");

  const grid = document.getElementById("destinations-grid");
  const statusEl = document.getElementById("destinations-status");
  const searchForm = document.getElementById("hero-search-form");
  const destInput = document.getElementById("hero-destination");
  const budgetInput = document.getElementById("hero-budget");
  const travInput = document.getElementById("hero-travellers");
  const filterBtns = document.querySelectorAll("#category-filters .filter-pill");
  const quickChips = document.querySelectorAll(".quick-chip");

  async function loadDestinations(category = "All", query = "") {
    try {
      const data = await TripMateAPI.getDestinations(query, category);
      statusEl.innerHTML = "";
      renderCards(data.destinations || []);
    } catch (err) {
      statusEl.innerHTML = `
        <div class="alert warning">
          <span>!</span>
          <div>Could not reach the Flask backend (<code>${TripMate.escapeHTML(err.message)}</code>). Start the server with <code>python backend/app.py</code> to load live data.</div>
        </div>
      `;
      grid.innerHTML = "";
    }
  }

  function renderCards(destinations) {
    if (!destinations.length) {
      grid.innerHTML = `
        <div class="card" style="grid-column:1/-1;text-align:center;color:var(--text-muted);">
          No sample destinations matched this filter. You can still enter any custom city in the
          <a href="planner.html" style="color:var(--blue-600);font-weight:600;">Trip Planner</a>!
        </div>
      `;
      return;
    }

    grid.innerHTML = destinations
      .map(
        (d) => `
        <article class="dest-card">
          <div class="dest-media">
            <img src="${TripMate.escapeHTML(d.image)}" alt="${TripMate.escapeHTML(d.name)}" loading="lazy" onerror="this.onerror=null;this.src=TripMate.FALLBACK_IMG;" />
            <span class="dest-rating">★ ${TripMate.escapeHTML(d.rating)}</span>
            <span class="dest-state-badge">${TripMate.escapeHTML(d.state)}</span>
          </div>
          <div class="dest-body">
            <h3 class="dest-title">${TripMate.escapeHTML(d.name)}</h3>
            <p class="dest-tagline">${TripMate.escapeHTML(d.tagline)}</p>
            <div class="tag-row">
              ${(d.categories || [])
                .slice(0, 3)
                .map((c, idx) => `<span class="tag ${idx === 1 ? "purple" : ""}">${TripMate.escapeHTML(c)}</span>`)
                .join("")}
            </div>
            <div class="dest-footer">
              <div class="dest-price">
                <small>${TripMate.escapeHTML(d.ideal_days)} days est.</small>
                <strong>${TripMate.formatINR(d.starting_price)}</strong>
              </div>
              <button type="button" class="btn btn-primary btn-sm plan-dest-btn" data-name="${TripMate.escapeHTML(d.name)}">
                Plan Trip
              </button>
            </div>
          </div>
        </article>
      `
      )
      .join("");

    grid.querySelectorAll(".plan-dest-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        TripMate.savePrefill({ destination: btn.dataset.name });
        window.location.href = "planner.html";
      });
    });
  }

  // Category filter pills
  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      filterBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      loadDestinations(btn.dataset.cat);
    });
  });

  // Trending quick chips inside hero
  quickChips.forEach((chip) => {
    chip.addEventListener("click", () => {
      destInput.value = chip.dataset.dest;
      destInput.focus();
    });
  });

  // Hero Search Form submits pre-filled fields into Trip Planner
  searchForm.addEventListener("submit", (e) => {
    e.preventDefault();
    TripMate.savePrefill({
      destination: destInput.value.trim(),
      budget: Number(budgetInput.value) || 30000,
      travellers: Number(travInput.value) || 2,
    });
    window.location.href = "planner.html";
  });

  loadDestinations("All");
});
