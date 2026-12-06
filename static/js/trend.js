// Score trend chart on the student home page: one line per section, x = each
// finished test in order, y = FE readiness (0-100) after that test. Hover/arrow keys show a
// crosshair with every series' value; the table view below has all the data.
(function () {
  "use strict";

  const data = JSON.parse(document.getElementById("trend-data").textContent).filter((d) => d.score !== null);
  const MAX = 100;
  const root = document.getElementById("trend-chart");
  const legend = document.getElementById("trend-legend");
  const SERIES = [
    { key: "FEC", name: "FE Civil readiness", color: "var(--series-1)" },
  ].filter((s) => data.some((d) => d.section === s.key));
  const NS = "http://www.w3.org/2000/svg";
  const fmtDate = (iso) =>
    new Date(iso + "T12:00:00").toLocaleDateString(undefined, { month: "short", day: "numeric" });

  function el(name, attrs, parent) {
    const node = document.createElementNS(NS, name);
    for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
    if (parent) parent.append(node);
    return node;
  }

  // Legend (always present for 2+ series; line keys mirror the line marks).
  if (SERIES.length > 1) {
    for (const s of SERIES) {
      const item = document.createElement("span");
      item.className = "legend-item";
      const key = document.createElement("span");
      key.className = "legend-line";
      key.style.background = s.color;
      item.append(key, document.createTextNode(s.name));
      legend.append(item);
    }
  }

  const tooltip = document.createElement("div");
  tooltip.className = "chart-tooltip";
  tooltip.hidden = true;
  root.append(tooltip);

  let svg = null;
  let active = null;

  function draw() {
    if (svg) svg.remove();
    const width = root.clientWidth;
    const height = 240;
    const m = { top: 14, right: SERIES.length > 1 ? 130 : 24, bottom: 30, left: 40 };
    const w = width - m.left - m.right;
    const h = height - m.top - m.bottom;
    const x = (i) => m.left + (data.length === 1 ? w / 2 : (i * w) / (data.length - 1));
    const y = (score) => m.top + h - (score / MAX) * h;

    svg = el("svg", { width, height, role: "img", "aria-label": "Section score after each test, oldest to newest" });
    root.prepend(svg);

    // Recessive hairline grid and y labels.
    for (const tick of [0, 0.25, 0.5, 0.75, 1].map((f) => f * MAX)) {
      el("line", { x1: m.left, x2: m.left + w, y1: y(tick), y2: y(tick), class: "grid" }, svg);
      el("text", { x: m.left - 8, y: y(tick) + 4, class: "axis-label", "text-anchor": "end" }, svg).textContent = tick;
    }
    // A few date labels along the bottom (first, last, and evenly spaced between).
    const step = Math.max(1, Math.ceil(data.length / Math.max(2, Math.floor(w / 90))));
    data.forEach((d, i) => {
      if (i % step && i !== data.length - 1) return;
      if (i !== data.length - 1 && data.length - 1 - i < step) return;
      el("text", { x: x(i), y: height - 8, class: "axis-label", "text-anchor": "middle" }, svg).textContent = fmtDate(d.date);
    });

    const crosshair = el("line", { y1: m.top, y2: m.top + h, class: "crosshair", visibility: "hidden" }, svg);

    for (const s of SERIES) {
      const pts = data.map((d, i) => ({ ...d, i })).filter((d) => d.section === s.key);
      if (pts.length > 1) {
        el("path", {
          d: pts.map((p, k) => `${k ? "L" : "M"}${x(p.i)},${y(p.score)}`).join(""),
          fill: "none", stroke: s.color, "stroke-width": 2, "stroke-linejoin": "round", "stroke-linecap": "round",
        }, svg);
      }
      for (const p of pts) {
        el("circle", { cx: x(p.i), cy: y(p.score), r: 4.5, fill: s.color, stroke: "var(--card)", "stroke-width": 2 }, svg);
      }
      // Direct label at the series' last point (only with a legend, i.e. 2+ series).
      if (SERIES.length > 1) {
        const last = pts[pts.length - 1];
        el("text", { x: m.left + w + 10, y: y(last.score) + 4, class: "direct-label" }, svg).textContent =
          `${s.name} ${last.score}`;
      }
    }
    // Keep the two end labels from overlapping.
    const labels = [...svg.querySelectorAll(".direct-label")];
    if (labels.length === 2) {
      const [a, b] = labels.map((t) => Number(t.getAttribute("y")));
      if (Math.abs(a - b) < 16) {
        const mid = (a + b) / 2;
        labels[0].setAttribute("y", a <= b ? mid - 8 : mid + 8);
        labels[1].setAttribute("y", a <= b ? mid + 8 : mid - 8);
      }
    }

    // Hit area: the whole plot, snapping to the nearest test.
    const hit = el("rect", { x: m.left - 10, y: m.top, width: w + 20, height: h, fill: "transparent" }, svg);
    const nearest = (px) => {
      let best = 0;
      data.forEach((_, i) => { if (Math.abs(x(i) - px) < Math.abs(x(best) - px)) best = i; });
      return best;
    };
    function show(i) {
      active = i;
      const d = data[i];
      crosshair.setAttribute("x1", x(i));
      crosshair.setAttribute("x2", x(i));
      crosshair.setAttribute("visibility", "visible");
      tooltip.replaceChildren();
      const value = document.createElement("div");
      value.className = "tt-value";
      const key = document.createElement("span");
      key.className = "legend-line";
      key.style.background = SERIES.find((s) => s.key === d.section).color;
      value.append(key, document.createTextNode(`${d.score} · ${d.correct} correct`));
      const label = document.createElement("div");
      label.className = "tt-label";
      label.textContent = `${d.test} · ${fmtDate(d.date)}`;
      tooltip.append(value, label);
      tooltip.hidden = false;
      const left = Math.min(Math.max(x(i) - tooltip.offsetWidth / 2, 0), width - tooltip.offsetWidth);
      tooltip.style.left = left + "px";
      tooltip.style.top = Math.max(0, y(d.score) - tooltip.offsetHeight - 12) + "px";
    }
    function hide() {
      active = null;
      crosshair.setAttribute("visibility", "hidden");
      tooltip.hidden = true;
    }
    hit.addEventListener("pointermove", (e) => show(nearest(e.offsetX)));
    hit.addEventListener("pointerleave", hide);
    root.onkeydown = (e) => {
      if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
      e.preventDefault();
      const next = active === null ? data.length - 1 : active + (e.key === "ArrowRight" ? 1 : -1);
      show(Math.min(Math.max(next, 0), data.length - 1));
    };
    root.onblur = hide;
  }

  root.tabIndex = 0;
  root.setAttribute("aria-describedby", "trend-legend");
  draw();
  let resizeTimer;
  window.addEventListener("resize", () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(draw, 150);
  });
})();
