/* ============================================================================
   TripMate AI – Trip Planner Form & Multi-Agent Progress Runner
   ============================================================================ */

document.addEventListener("DOMContentLoaded", async () => {
  TripMate.renderChrome("planner");

  const form = document.getElementById("trip-planner-form");
  const alertEl = document.getElementById("planner-alert");
  const originEl = document.getElementById("starting-location");
  const destEl = document.getElementById("destination");
  const depEl = document.getElementById("departure-date");
  const retEl = document.getElementById("return-date");
  const durationEl = document.getElementById("duration-preview");
  const travEl = document.getElementById("travellers");
  const budgetEl = document.getElementById("budget");
  const genBtn = document.getElementById("generate-btn");
  const badgeEl = document.getElementById("ai-mode-badge");
  const agentSteps = Array.from(document.querySelectorAll("#agent-progress-list .agent-step"));

  // Default smart dates (+10 days to +13 days)
  const today = new Date();
  const depDefault = new Date(today);
  depDefault.setDate(depDefault.getDate() + 10);
  const retDefault = new Date(depDefault);
  retDefault.setDate(retDefault.getDate() + 3);
  const fmtDate = (d) => d.toISOString().split("T")[0];

  depEl.value = fmtDate(depDefault);
  depEl.min = fmtDate(today);
  retEl.value = fmtDate(retDefault);
  retEl.min = fmtDate(today);

  // Apply prefill passed from Home Page or Edit Trip
  const prefill = TripMate.consumePrefill();
  if (prefill) {
    if (prefill.destination) destEl.value = prefill.destination;
    if (prefill.budget) budgetEl.value = prefill.budget;
    if (prefill.travellers) travEl.value = prefill.travellers;
  } else {
    const existing = TripMate.getPlan();
    if (existing && existing.trip) {
      originEl.value = existing.trip.starting_location || "Mumbai";
      destEl.value = existing.trip.destination || "";
      travEl.value = existing.trip.travellers || 2;
      budgetEl.value = existing.trip.budget || 30000;
      if (existing.trip.departure_date) depEl.value = existing.trip.departure_date;
      if (existing.trip.return_date) retEl.value = existing.trip.return_date;
      const modeRadio = form.querySelector(`input[name="travel_mode"][value="${existing.trip.travel_mode}"]`);
      if (modeRadio) modeRadio.checked = true;
      if (Array.isArray(existing.trip.preferences) && existing.trip.preferences.length) {
        form.querySelectorAll('input[name="preferences"]').forEach((cb) => {
          cb.checked = existing.trip.preferences.includes(cb.value);
        });
      }
    }
  }

  function updateDuration() {
    if (!depEl.value || !retEl.value) {
      durationEl.textContent = "Select departure and return dates";
      return;
    }
    const d1 = new Date(depEl.value);
    const d2 = new Date(retEl.value);
    const diff = Math.round((d2 - d1) / (1000 * 60 * 60 * 24));
    if (diff < 0) {
      durationEl.textContent = "Return date is before departure (will auto-swap).";
      durationEl.style.color = "var(--warning-text)";
    } else if (diff + 1 > 14) {
      durationEl.textContent = `${diff + 1} days selected (capped to 14 days for crisp itineraries).`;
      durationEl.style.color = "var(--warning-text)";
    } else {
      const days = diff + 1;
      const nights = Math.max(1, days - 1);
      durationEl.textContent = `${days} day${days > 1 ? "s" : ""} · ${nights} night${nights > 1 ? "s" : ""}`;
      durationEl.style.color = "var(--blue-700)";
    }
  }

  depEl.addEventListener("change", () => {
    if (retEl.value && retEl.value < depEl.value) {
      const next = new Date(depEl.value);
      next.setDate(next.getDate() + 2);
      retEl.value = fmtDate(next);
    }
    updateDuration();
  });
  retEl.addEventListener("change", updateDuration);
  updateDuration();

  // Travellers stepper
  document.getElementById("trav-minus").addEventListener("click", () => {
    travEl.value = Math.max(1, (parseInt(travEl.value, 10) || 1) - 1);
  });
  document.getElementById("trav-plus").addEventListener("click", () => {
    travEl.value = Math.min(30, (parseInt(travEl.value, 10) || 1) + 1);
  });

  // Budget quick presets
  document.querySelectorAll(".preset-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      budgetEl.value = btn.dataset.budget;
    });
  });

  // Check backend health & Gemini mode
  try {
    const health = await TripMateAPI.checkHealth();
    badgeEl.textContent = health.gemini_configured ? "Gemini Live" : "Sample Mode";
    badgeEl.className = health.gemini_configured ? "tag success" : "tag purple";
  } catch {
    badgeEl.textContent = "Backend Offline";
    badgeEl.className = "tag";
    alertEl.innerHTML = `
      <div class="alert warning">
        <span>!</span>
        <div>Start the Flask backend first (<code>python backend/app.py</code>) so the five AI agents can generate your travel plan.</div>
      </div>
    `;
  }

  function resetSteps() {
    agentSteps.forEach((s, idx) => {
      s.classList.remove("active", "done");
      s.querySelector(".agent-step-badge").textContent = String(idx + 1);
    });
  }

  async function animateAgents() {
    for (let i = 0; i < agentSteps.length; i++) {
      const step = agentSteps[i];
      step.classList.add("active");
      await new Promise((r) => setTimeout(r, 170));
      step.classList.remove("active");
      step.classList.add("done");
      step.querySelector(".agent-step-badge").textContent = "✓";
    }
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    alertEl.innerHTML = "";

    const origin = originEl.value.trim();
    const destination = destEl.value.trim();
    const travellers = parseInt(travEl.value, 10);
    const budget = Number(budgetEl.value);
    const preferences = Array.from(form.querySelectorAll('input[name="preferences"]:checked')).map(
      (cb) => cb.value
    );
    const travelMode = (form.querySelector('input[name="travel_mode"]:checked') || {}).value || "Train";

    if (!origin) {
      alertEl.innerHTML = `<div class="alert danger">Please enter your starting location.</div>`;
      originEl.focus();
      return;
    }
    if (!travellers || travellers < 1 || travellers > 30) {
      alertEl.innerHTML = `<div class="alert danger">Travellers must be between 1 and 30.</div>`;
      travEl.focus();
      return;
    }
    if (!budget || budget < 1000) {
      alertEl.innerHTML = `<div class="alert danger">Please enter a total budget of at least ₹1,000.</div>`;
      budgetEl.focus();
      return;
    }

    genBtn.disabled = true;
    genBtn.innerHTML = `<span class="spinner"></span> Running 5 AI Agents...`;
    resetSteps();

    try {
      const [plan] = await Promise.all([
        TripMateAPI.generateTripPlan({
          starting_location: origin,
          destination,
          departure_date: depEl.value,
          return_date: retEl.value,
          travellers,
          budget,
          preferences,
          travel_mode: travelMode,
        }),
        animateAgents(),
      ]);

      TripMate.savePlan(plan);
      TripMate.showToast(`Trip to ${plan.trip.destination} generated!`);
      setTimeout(() => {
        window.location.href = "recommendations.html";
      }, 350);
    } catch (err) {
      resetSteps();
      alertEl.innerHTML = `
        <div class="alert danger">
          <span>✕</span>
          <div>${TripMate.escapeHTML(err.message)}. Make sure the Flask backend is running on port 5000.</div>
        </div>
      `;
      genBtn.disabled = false;
      genBtn.textContent = "Generate My AI Travel Plan";
    }
  });
});
