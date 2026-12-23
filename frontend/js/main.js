/* ============================================================================
   TripMate AI – Shared UI Helpers, Navigation & Trip State
   ============================================================================ */

window.TripMate = {
  FALLBACK_IMG:
    "data:image/svg+xml;charset=UTF-8," +
    encodeURIComponent(
      `<svg xmlns="http://www.w3.org/2000/svg" width="800" height="500" viewBox="0 0 800 500">
        <defs>
          <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#2563eb"/>
            <stop offset="55%" stop-color="#6366f1"/>
            <stop offset="100%" stop-color="#a78bfa"/>
          </linearGradient>
        </defs>
        <rect width="800" height="500" fill="url(#g)"/>
        <circle cx="660" cy="110" r="120" fill="rgba(255,255,255,0.14)"/>
        <path d="M0 390 Q220 310 420 370 T800 340 L800 500 L0 500 Z" fill="rgba(255,255,255,0.16)"/>
        <text x="50%" y="50%" text-anchor="middle" fill="#fff" font-family="Arial,sans-serif" font-size="36" font-weight="bold">TripMate AI</text>
      </svg>`
    ),

  formatINR(value) {
    const num = Math.round(Number(value) || 0);
    return `₹${num.toLocaleString("en-IN")}`;
  },

  escapeHTML(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#039;");
  },

  savePlan(plan) {
    localStorage.setItem(window.TRIPMATE_CONFIG.STORAGE_KEY, JSON.stringify(plan));
  },

  getPlan() {
    try {
      const raw = localStorage.getItem(window.TRIPMATE_CONFIG.STORAGE_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch {
      return null;
    }
  },

  savePrefill(data) {
    localStorage.setItem(window.TRIPMATE_CONFIG.PREFILL_KEY, JSON.stringify(data));
  },

  consumePrefill() {
    try {
      const raw = localStorage.getItem(window.TRIPMATE_CONFIG.PREFILL_KEY);
      if (!raw) return null;
      localStorage.removeItem(window.TRIPMATE_CONFIG.PREFILL_KEY);
      return JSON.parse(raw);
    } catch {
      return null;
    }
  },

  showToast(message) {
    let toast = document.getElementById("tm-toast");
    if (!toast) {
      toast = document.createElement("div");
      toast.id = "tm-toast";
      toast.className = "toast";
      document.body.appendChild(toast);
    }
    toast.textContent = message;
    toast.classList.add("show");
    clearTimeout(toast._timer);
    toast._timer = setTimeout(() => toast.classList.remove("show"), 3200);
  },

  logoSVG() {
    return `
      <span class="brand-mark" aria-hidden="true">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M22 2L11 13"/>
          <path d="M22 2L15 22L11 13L2 9L22 2Z"/>
        </svg>
      </span>
    `;
  },

  renderChrome(activePage) {
    const navEl = document.getElementById("site-header");
    if (navEl) {
      const links = [
        { id: "home", href: "index.html", label: "Home" },
        { id: "planner", href: "planner.html", label: "Trip Planner" },
        { id: "recommendations", href: "recommendations.html", label: "Recommendations" },
        { id: "itinerary", href: "itinerary.html", label: "Itinerary" },
        { id: "budget", href: "budget.html", label: "Budget" },
        { id: "about", href: "about.html", label: "About" },
      ];

      navEl.className = "navbar";
      navEl.innerHTML = `
        <div class="container nav-inner">
          <a href="index.html" class="brand">
            ${this.logoSVG()}
            <span>TripMate <span class="brand-ai">AI</span></span>
          </a>
          <ul class="nav-links" id="nav-links">
            ${links
              .map(
                (l) =>
                  `<li><a href="${l.href}" class="${
                    l.id === activePage ? "active" : ""
                  }">${l.label}</a></li>`
              )
              .join("")}
          </ul>
          <div class="nav-actions">
            <a href="planner.html" class="btn btn-primary btn-sm">Plan My Trip</a>
            <button class="nav-toggle" id="nav-toggle" aria-label="Toggle menu" aria-expanded="false">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">
                <line x1="4" y1="7" x2="20" y2="7"/>
                <line x1="4" y1="12" x2="20" y2="12"/>
                <line x1="4" y1="17" x2="20" y2="17"/>
              </svg>
            </button>
          </div>
        </div>
      `;

      const toggle = document.getElementById("nav-toggle");
      const menu = document.getElementById("nav-links");
      if (toggle && menu) {
        toggle.addEventListener("click", () => {
          const isOpen = menu.classList.toggle("open");
          toggle.setAttribute("aria-expanded", String(isOpen));
        });
      }

      window.addEventListener("scroll", () => {
        navEl.classList.toggle("scrolled", window.scrollY > 12);
      });
    }

    const footerEl = document.getElementById("site-footer");
    if (footerEl) {
      footerEl.className = "footer";
      footerEl.innerHTML = `
        <div class="container">
          <div class="footer-grid">
            <div>
              <a href="index.html" class="brand">${this.logoSVG()}<span>TripMate <span class="brand-ai">AI</span></span></a>
              <p style="font-size:0.9rem;color:#94a3b8;max-width:300px;">
                An intelligent multi-agent travel planning and recommendation system
                built for effortless, budget-friendly journeys.
              </p>
            </div>
            <div>
              <h4>Explore</h4>
              <ul>
                <li><a href="index.html">Home</a></li>
                <li><a href="planner.html">Trip Planner</a></li>
                <li><a href="about.html">About & Architecture</a></li>
              </ul>
            </div>
            <div>
              <h4>Your Trip</h4>
              <ul>
                <li><a href="recommendations.html">AI Recommendations</a></li>
                <li><a href="itinerary.html">Day-Wise Itinerary</a></li>
                <li><a href="budget.html">Budget Breakdown</a></li>
              </ul>
            </div>
            <div>
              <h4>AI Agents</h4>
              <ul>
                <li>Destination Agent</li>
                <li>Itinerary Agent</li>
                <li>Budget & Hotel Agents</li>
                <li>Recommendation Agent</li>
              </ul>
            </div>
          </div>
          <div class="footer-bottom">
            <span>© ${new Date().getFullYear()} TripMate AI. Built with HTML, CSS, JavaScript & Python Flask.</span>
            <span>Ready for Gemini API integration · Sample data mode active by default</span>
          </div>
        </div>
      `;
    }

    this.initRevealAnimations();
  },

  renderTripSummaryBar(plan, activeTab) {
    const el = document.getElementById("trip-summary-bar");
    if (!el || !plan) return;
    const t = plan.trip;
    el.innerHTML = `
      <div class="trip-summary-bar">
        <div class="trip-summary-main">
          <img class="trip-thumb" src="${this.escapeHTML(t.image)}" alt="${this.escapeHTML(t.destination)}" onerror="this.onerror=null;this.src=TripMate.FALLBACK_IMG;" />
          <div>
            <h2 style="font-size:1.3rem;">${this.escapeHTML(t.starting_location)} → ${this.escapeHTML(t.destination)}</h2>
            <div class="trip-meta-pills">
              <span class="tag">${t.days} Day${t.days > 1 ? "s" : ""}</span>
              <span class="tag purple">${t.travellers} Traveller${t.travellers > 1 ? "s" : ""}</span>
              <span class="tag">${this.escapeHTML(t.travel_mode)}</span>
              <span class="tag success">${this.formatINR(plan.budget.estimated_total)} est.</span>
            </div>
          </div>
        </div>
        <div class="subnav-tabs no-print">
          <a href="recommendations.html" class="btn btn-sm ${activeTab === "recommendations" ? "btn-primary" : "btn-secondary"}">Recommendations</a>
          <a href="itinerary.html" class="btn btn-sm ${activeTab === "itinerary" ? "btn-primary" : "btn-secondary"}">Itinerary</a>
          <a href="budget.html" class="btn btn-sm ${activeTab === "budget" ? "btn-primary" : "btn-secondary"}">Budget</a>
          <a href="planner.html" class="btn btn-sm btn-secondary">Edit Trip</a>
        </div>
      </div>
    `;
  },

  async loadDemoPlan(destination = "Goa") {
    const dep = new Date();
    dep.setDate(dep.getDate() + 10);
    const ret = new Date(dep);
    ret.setDate(dep.getDate() + 3);
    const fmt = (d) => d.toISOString().split("T")[0];

    const plan = await window.TripMateAPI.generateTripPlan({
      starting_location: "Mumbai",
      destination,
      departure_date: fmt(dep),
      return_date: fmt(ret),
      travellers: 2,
      budget: 28000,
      preferences: ["Nature", "Relaxation", "Historical"],
      travel_mode: "Train",
    });
    this.savePlan(plan);
    return plan;
  },

  initRevealAnimations() {
    const els = document.querySelectorAll(".reveal");
    if (!("IntersectionObserver" in window)) {
      els.forEach((el) => el.classList.add("visible"));
      return;
    }
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1 }
    );
    els.forEach((el) => observer.observe(el));
  },
};
