/**
 * common.js - Shared UI helpers for TripMate AI.
 *
 * Includes: mobile menu toggle, sticky navbar shadow, toast notifications,
 * INR currency formatting, safe HTML escaping, and localStorage plan helpers.
 */

const TRIP_STORAGE_KEY = "tripmate_latest_plan_v1";

window.TripMateUI = {
  /** Format numbers cleanly as Indian Rupees (e.g., ₹35,000) */
  formatINR(value) {
    const num = Math.round(Number(value) || 0);
    return `₹${num.toLocaleString("en-IN")}`;
  },

  /** Safely escape user text before inserting into HTML */
  escapeHTML(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  },

  /** Show a subtle toast notification */
  showToast(message, type = "info") {
    const container = document.getElementById("toastContainer");
    if (!container) return;
    const toast = document.createElement("div");
    toast.className = `toast ${type}`;
    toast.textContent = message;
    container.appendChild(toast);
    setTimeout(() => {
      toast.style.opacity = "0";
      toast.style.transform = "translateY(10px)";
      toast.style.transition = "all 0.25s ease";
      setTimeout(() => toast.remove(), 260);
    }, 3400);
  },

  /** Save and load the generated trip plan across pages */
  savePlan(plan) {
    try {
      localStorage.setItem(TRIP_STORAGE_KEY, JSON.stringify(plan));
    } catch (e) {
      console.warn("Could not save trip plan to localStorage:", e);
    }
  },

  loadPlan() {
    try {
      const raw = localStorage.getItem(TRIP_STORAGE_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch (e) {
      return null;
    }
  },

  /** Render an attractive empty state if no trip plan exists yet */
  renderEmptyState(container, title, message) {
    container.innerHTML = `
      <div class="card empty-state fade-up">
        <div class="empty-icon">🗺️</div>
        <h2 style="margin-bottom: 10px;">${this.escapeHTML(title)}</h2>
        <p style="color: var(--text-secondary); margin-bottom: 24px;">
          ${this.escapeHTML(message)}
        </p>
        <div style="display: flex; justify-content: center; flex-wrap: wrap; gap: 12px;">
          <a href="planner.html" class="btn btn-primary">Plan My First Trip ✨</a>
          <a href="index.html" class="btn btn-secondary">Browse Destinations</a>
        </div>
      </div>
    `;
  },

  /** Check backend health and update status badges softly */
  async checkBackendStatus() {
    const footerBadge = document.getElementById("footerEngineBadge");
    const plannerBadge = document.getElementById("plannerEngineBadge");
    const statLabel = document.getElementById("engineModeStat");

    try {
      const health = await window.TripMateAPI.getHealth();
      const label = health.engine?.label || "Flask Backend Online";
      if (footerBadge) {
        footerBadge.innerHTML = `<span class="status-dot"></span> ${this.escapeHTML(label)}`;
      }
      if (plannerBadge) {
        plannerBadge.innerHTML = `<span class="status-dot"></span> ${this.escapeHTML(label)}`;
      }
      if (statLabel) {
        statLabel.textContent = health.engine?.mode === "gemini" ? "Gemini Live" : "Flask Online";
      }
    } catch (err) {
      if (footerBadge) {
        footerBadge.innerHTML = `<span class="status-dot" style="background:#f59e0b;box-shadow:0 0 0 3px rgba(245,158,11,0.28);"></span> Preview Mode (Offline)`;
      }
      if (plannerBadge) {
        plannerBadge.innerHTML = `<span class="status-dot" style="background:#f59e0b;box-shadow:0 0 0 3px rgba(245,158,11,0.28);"></span> Offline Preview Ready`;
      }
      if (statLabel) {
        statLabel.textContent = "Preview Ready";
      }
    }
  },
};

/* Initialize shared navbar behavior on every page */
document.addEventListener("DOMContentLoaded", () => {
  const navbar = document.getElementById("navbar");
  const mobileToggle = document.getElementById("mobileToggle");

  if (navbar) {
    window.addEventListener("scroll", () => {
      navbar.classList.toggle("scrolled", window.scrollY > 12);
    });
  }

  if (mobileToggle && navbar) {
    mobileToggle.addEventListener("click", () => {
      navbar.classList.toggle("menu-open");
    });

    // Close menu after clicking a nav link on mobile
    navbar.querySelectorAll(".nav-links a").forEach((link) => {
      link.addEventListener("click", () => navbar.classList.remove("menu-open"));
    });
  }

  window.TripMateUI.checkBackendStatus();
});
