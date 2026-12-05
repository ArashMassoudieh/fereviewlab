// Test-taking page: navigation, autosave, flags, and the countdown.
// The server enforces the deadline; this timer is only a display and a
// trigger for auto-submit.
(function () {
  "use strict";

  const root = document.getElementById("test");
  const answerUrl = root.dataset.answerUrl;
  const total = Number(root.dataset.total);
  const csrfToken = document.querySelector("#submit-form [name=csrfmiddlewaretoken]").value;
  const sections = [...root.querySelectorAll("section.question")];
  const state = new Map(
    JSON.parse(document.getElementById("attempt-state").textContent).map((s) => [s.position, s])
  );

  const el = (id) => document.getElementById(id);
  const timerEl = el("timer");
  const saveStatus = el("save-status");
  const overview = el("overview");
  const submitForm = el("submit-form");
  let current = 1;
  let submitting = false;

  // ---------- Restore saved answers ----------
  for (const section of sections) {
    const s = state.get(Number(section.dataset.position));
    const radio = s.response && section.querySelector(`input[type=radio][value="${s.response}"]`);
    if (radio) radio.checked = true;
    const spr = section.querySelector("[data-spr]");
    if (spr) spr.value = s.response;
    section.querySelector("[data-flag]").setAttribute("aria-pressed", String(s.flagged));
  }

  // ---------- Navigation ----------
  function show(position) {
    current = Math.min(Math.max(position, 1), total);
    sections.forEach((s) => (s.hidden = Number(s.dataset.position) !== current));
    el("current-num").textContent = current;
    el("prev").disabled = current === 1;
    el("next").textContent = current === total ? "Review" : "Next";
    history.replaceState(null, "", "#q" + current);
    window.scrollTo({ top: 0 });
  }

  el("prev").addEventListener("click", () => show(current - 1));
  el("next").addEventListener("click", () => (current === total ? openOverview() : show(current + 1)));
  el("open-overview").addEventListener("click", openOverview);
  el("close-overview").addEventListener("click", () => overview.close());

  function openOverview() {
    const nav = el("navigator");
    nav.replaceChildren();
    let answered = 0;
    let flagged = 0;
    for (const [position, s] of state) {
      const b = document.createElement("button");
      b.type = "button";
      b.textContent = position;
      b.classList.toggle("answered", Boolean(s.response));
      b.classList.toggle("flagged", s.flagged);
      b.classList.toggle("current", position === current);
      b.setAttribute(
        "aria-label",
        `Question ${position}, ${s.response ? "answered" : "unanswered"}${s.flagged ? ", marked for review" : ""}`
      );
      b.addEventListener("click", () => {
        overview.close();
        show(position);
      });
      nav.append(b);
      answered += Boolean(s.response);
      flagged += s.flagged;
    }
    const unanswered = total - answered;
    el("overview-summary").textContent =
      `${answered} of ${total} answered` +
      (unanswered ? ` · ${unanswered} unanswered` : "") +
      (flagged ? ` · ${flagged} marked for review` : "") +
      ". Unanswered questions are scored as incorrect.";
    overview.showModal();
  }

  // ---------- Autosave ----------
  // One pending payload per question; newer edits replace older unsent ones.
  const pending = new Map();
  let inFlight = null;
  let retryTimer = null;

  function setStatus(text, isError) {
    saveStatus.textContent = text;
    saveStatus.classList.toggle("error", Boolean(isError));
  }

  function queueSave(position, fields) {
    pending.set(position, { ...(pending.get(position) || {}), ...fields });
    setStatus("Saving…");
    if (!inFlight) inFlight = drain().finally(() => (inFlight = null));
  }

  async function drain() {
    let error = null;
    while (pending.size) {
      const [position, fields] = pending.entries().next().value;
      pending.delete(position);
      let res;
      try {
        res = await fetch(answerUrl, {
          method: "POST",
          headers: { "Content-Type": "application/json", "X-CSRFToken": csrfToken },
          body: JSON.stringify({ position, ...fields }),
        });
      } catch {
        // Network failure: put it back (unless something newer arrived) and retry soon.
        pending.set(position, { ...fields, ...(pending.get(position) || {}) });
        setStatus("Not saved — retrying…", true);
        clearTimeout(retryTimer);
        retryTimer = setTimeout(() => queueSave(position, {}), 3000);
        return;
      }
      const data = await res.json().catch(() => ({}));
      if (res.status === 409 && data.redirect) {
        submitting = true;
        window.location.href = data.redirect;
        return;
      }
      if (!res.ok) {
        error = data.error || "Could not save";
        continue;
      }
      if (typeof data.seconds_remaining === "number") syncClock(data.seconds_remaining);
    }
    setStatus(error || "Saved", Boolean(error));
  }

  async function flush(timeoutMs) {
    const deadline = Date.now() + timeoutMs;
    while ((pending.size || inFlight) && Date.now() < deadline) {
      if (inFlight) await Promise.race([inFlight, new Promise((r) => setTimeout(r, 250))]);
      else queueSave(pending.keys().next().value, {});
    }
  }

  root.addEventListener("change", (e) => {
    if (e.target.type !== "radio") return;
    const position = Number(e.target.closest("section").dataset.position);
    state.get(position).response = e.target.value;
    queueSave(position, { response: e.target.value });
  });

  const sprTimers = new Map();
  root.addEventListener("input", (e) => {
    if (!e.target.matches("[data-spr]")) return;
    const input = e.target;
    const cleaned = input.value.replace(/[^0-9./-]/g, "");
    if (cleaned !== input.value) input.value = cleaned;
    const position = Number(input.closest("section").dataset.position);
    state.get(position).response = cleaned.trim();
    clearTimeout(sprTimers.get(position));
    sprTimers.set(position, setTimeout(() => queueSave(position, { response: cleaned.trim() }), 400));
  });

  root.addEventListener("click", (e) => {
    const flag = e.target.closest("[data-flag]");
    if (!flag) return;
    const position = Number(flag.closest("section").dataset.position);
    const flagged = flag.getAttribute("aria-pressed") !== "true";
    flag.setAttribute("aria-pressed", String(flagged));
    state.get(position).flagged = flagged;
    queueSave(position, { flagged });
  });

  window.addEventListener("beforeunload", (e) => {
    if (!submitting && (pending.size || inFlight)) e.preventDefault();
  });

  // ---------- Timer ----------
  // Count down from the server's remaining time using the monotonic clock,
  // so a wrong system clock on the student's device doesn't matter.
  let endsAt = performance.now() + Number(root.dataset.secondsRemaining) * 1000;

  function syncClock(secondsRemaining) {
    const serverEnd = performance.now() + secondsRemaining * 1000;
    // Only ever move the end earlier; small network delays shouldn't add time.
    if (serverEnd < endsAt - 2000) endsAt = serverEnd;
  }

  function tick() {
    const left = Math.max(0, Math.ceil((endsAt - performance.now()) / 1000));
    const m = Math.floor(left / 60);
    const s = String(left % 60).padStart(2, "0");
    timerEl.textContent = `${m}:${s}`;
    timerEl.classList.toggle("low", left <= 300);
    if (left === 300) timerEl.classList.remove("hidden-timer"); // always show the last 5 minutes
    if (left === 0) return autoSubmit();
    setTimeout(tick, 250);
  }

  el("toggle-timer").addEventListener("click", (e) => {
    const hidden = timerEl.classList.toggle("hidden-timer");
    e.target.textContent = hidden ? "Show timer" : "Hide timer";
  });

  async function autoSubmit() {
    if (submitting) return;
    submitting = true;
    setStatus("Time's up — submitting…");
    await flush(4000);
    submitForm.elements.auto.value = "1";
    submitForm.submit();
  }

  submitForm.addEventListener("submit", async (e) => {
    if (submitting) return;
    e.preventDefault();
    const unanswered = [...state.values()].filter((s) => !s.response).length;
    if (unanswered && !confirm(`You have ${unanswered} unanswered question(s). Submit anyway?`)) return;
    submitting = true;
    await flush(4000);
    submitForm.submit();
  });

  // ---------- Start ----------
  const fromHash = Number((location.hash.match(/^#q(\d+)$/) || [])[1]);
  show(fromHash || 1);
  tick();
})();
