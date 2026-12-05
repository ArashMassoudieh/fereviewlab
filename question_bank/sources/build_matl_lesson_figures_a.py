"""Diagrams for Materials lesson parts 1-2 (content/lessons/07-1, 07-2).

    python question_bank/sources/build_matl_lesson_figures_a.py
"""

import math
from pathlib import Path

from svg import AIR, STEEL, line, rect, svg, text

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "matl"
FIGURES = {}
BINDER = "#3b3b3b"
ABSORBED = "#8a8a8a"
AGG = "#e8dcc0"
BLUE = "#2f6db5"


def circle(cx, cy, r, color="#111"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill:{color};stroke:none"/>'


def polyline(points, color="#111", width=2, dash=False):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    d = ' stroke-dasharray="7 4"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def axes(x0, y0, w, h, xticks, yticks, xlabel, ylabel, xmap, ymap):
    """Plot frame with tick labels. xmap/ymap convert data values to pixels."""
    parts = [line(x0, y0, x0 + w, y0), line(x0, y0, x0, y0 - h)]
    for v, lab in xticks:
        x = xmap(v)
        parts += [line(x, y0, x, y0 + 5, "thin"), line(x, y0, x, y0 - h, "dim").replace('class="dim"', 'class="dim" style="stroke:#ccc"'),
                  text(x, y0 + 20, lab, cls="s")]
    for v, lab in yticks:
        y = ymap(v)
        parts += [line(x0 - 5, y, x0, y, "thin"), line(x0, y, x0 + w, y, "dim").replace('class="dim"', 'class="dim" style="stroke:#ccc"'),
                  text(x0 - 9, y + 4, lab, "end", "s")]
    parts.append(text(x0 + w / 2, y0 + 42, xlabel))
    parts.append(f'<text x="{x0 - 52}" y="{y0 - h / 2}" text-anchor="middle" transform="rotate(-90 {x0 - 52} {y0 - h / 2})">{ylabel}</text>')
    return "\n".join(parts)


# ---------------------------------------------------------------------
# 1. Compressive strength vs w/c ratio (ACI 211.1 table values)
# ---------------------------------------------------------------------
NON_AIR = [(0.33, 7000), (0.41, 6000), (0.48, 5000), (0.57, 4000), (0.68, 3000), (0.82, 2000)]
AIR_ENT = [(0.32, 6000), (0.40, 5000), (0.48, 4000), (0.59, 3000), (0.74, 2000)]
x0, y0, w, h = 80, 300, 380, 250
xm = lambda v: x0 + (v - 0.30) / (0.90 - 0.30) * w
ym = lambda v: y0 - (v - 1000) / (8000 - 1000) * h
FIGURES["les-conc-wc.svg"] = svg(500, 360,
    axes(x0, y0, w, h, [(v / 100, f"{v / 100:.1f}") for v in range(30, 91, 10)],
         [(v, f"{v:,}") for v in range(1000, 8001, 1000)], "Water–cement ratio, w/c (by mass)",
         "28-day strength, f′c (psi)", xm, ym),
    polyline([(xm(a), ym(b)) for a, b in NON_AIR], "#111"),
    *[circle(xm(a), ym(b), 3.5) for a, b in NON_AIR],
    polyline([(xm(a), ym(b)) for a, b in AIR_ENT], BLUE, dash=True),
    *[circle(xm(a), ym(b), 3.5, BLUE) for a, b in AIR_ENT],
    text(xm(0.62), ym(4300), "Non-air-entrained", "start"),
    f'<text x="{xm(0.36)}" y="{ym(3300)}" text-anchor="start" style="fill:{BLUE}">Air-entrained</text>')

# ---------------------------------------------------------------------
# 2. Strength gain with age (moist cured, percent of 28-day strength)
# ---------------------------------------------------------------------
AGE = [(1, 16), (3, 40), (7, 65), (14, 85), (28, 100), (56, 110), (90, 115)]
x0, y0, w, h = 80, 290, 380, 230
xm = lambda d: x0 + math.log10(d) / math.log10(100) * w
ym = lambda p: y0 - p / 125 * h
FIGURES["les-conc-age.svg"] = svg(500, 350,
    axes(x0, y0, w, h, [(d, str(d)) for d in (1, 3, 7, 14, 28, 56, 90)],
         [(p, f"{p}%") for p in range(0, 126, 25)], "Age (days, log scale)", "Percent of 28-day strength", xm, ym),
    polyline([(xm(d), ym(p)) for d, p in AGE]),
    *[circle(xm(d), ym(p), 3.5) for d, p in AGE],
    text(xm(7) + 8, ym(65) + 18, "7 days ≈ 65–70%", "start", "s"),
    text(xm(28) - 6, ym(100) - 12, "28 days = f′c", "end", "s"),
    text(xm(14), ym(22), "Moist curing throughout", "middle", "s"))

# ---------------------------------------------------------------------
# 3. Gradation curve (semi-log): well graded, uniform, gap graded
# ---------------------------------------------------------------------
SIEVES = [("No. 200", 0.075), ("No. 100", 0.15), ("No. 50", 0.3), ("No. 30", 0.6), ("No. 16", 1.18),
          ("No. 8", 2.36), ("No. 4", 4.75), ("3/8 in", 9.5), ("3/4 in", 19)]
x0, y0, w, h = 80, 300, 440, 240
xm = lambda d: x0 + (math.log10(d) - math.log10(0.075)) / (math.log10(19) - math.log10(0.075)) * w
ym = lambda p: y0 - p / 100 * h
WELL = [(0.075, 4), (0.15, 8), (0.3, 14), (0.6, 22), (1.18, 32), (2.36, 44), (4.75, 60), (9.5, 80), (19, 100)]
UNIF = [(0.075, 0), (0.15, 0), (0.3, 1), (0.6, 2), (1.18, 4), (2.36, 10), (4.75, 70), (9.5, 98), (19, 100)]
GAP = [(0.075, 3), (0.15, 8), (0.3, 18), (0.6, 30), (1.18, 34), (2.36, 35), (4.75, 37), (9.5, 70), (19, 100)]
FIGURES["les-agg-gradation.svg"] = svg(560, 380,
    axes(x0, y0, w, h, [(d, n) for n, d in SIEVES[::2]] + [],
         [(p, f"{p}") for p in range(0, 101, 20)], "Sieve opening (log scale)", "Percent passing", xm, ym),
    *[text(xm(d), y0 + 34, f"{d:g} mm", cls="s") for _, d in SIEVES[::2]],
    polyline([(xm(d), ym(p)) for d, p in WELL]),
    polyline([(xm(d), ym(p)) for d, p in UNIF], BLUE, dash=True),
    polyline([(xm(d), ym(p)) for d, p in GAP], "#b5562f"),
    text(xm(0.45), ym(30), "Well graded", "end"),
    f'<text x="{xm(3.3)}" y="{ym(64)}" text-anchor="end" style="fill:{BLUE}">Uniform</text>',
    f'<text x="{xm(6.2)}" y="{ym(30)}" text-anchor="start" style="fill:#b5562f">Gap graded</text>')
# Move the x-axis label below the mm row.
FIGURES["les-agg-gradation.svg"] = FIGURES["les-agg-gradation.svg"].replace(
    f'y="{y0 + 42}" text-anchor="middle">Sieve opening', f'y="{y0 + 60}" text-anchor="middle">Sieve opening')

# ---------------------------------------------------------------------
# 4. Phase diagram of compacted asphalt mix
# ---------------------------------------------------------------------
bx, top, bw = 200, 40, 110
# heights (not to scale, chosen for legibility)
h_air, h_be, h_ba, h_agg = 34, 50, 18, 150
ys = [top, top + h_air, top + h_air + h_be, top + h_air + h_be + h_ba, top + h_air + h_be + h_ba + h_agg]
lx = bx - 14
rx = bx + bw + 14


def brace(x, y1, y2, label, side):
    """Bracket with a label, left (end-anchored) or right (start-anchored)."""
    d = -8 if side == "left" else 8
    p = [line(x, y1 + 1, x, y2 - 1, "thin"), line(x, y1 + 1, x - d, y1 + 1, "thin"), line(x, y2 - 1, x - d, y2 - 1, "thin")]
    tx = x + (-6 if side == "left" else 6)
    p.append(text(tx, (y1 + y2) / 2 + 5, label, "end" if side == "left" else "start", "s"))
    return "\n".join(p)


FIGURES["les-agg-phase.svg"] = svg(600, 330,
    rect(bx, ys[0], bw, h_air, AIR),
    rect(bx, ys[1], bw, h_be, BINDER),
    rect(bx, ys[2], bw, h_ba, ABSORBED),
    rect(bx, ys[3], bw, h_agg, AGG),
    text(bx + bw / 2, ys[0] + 22, "Air"),
    f'<text x="{bx + bw / 2}" y="{ys[1] + 30}" text-anchor="middle" style="fill:#fff">Effective binder</text>',
    f'<text x="{bx + bw / 2}" y="{ys[2] + 14}" text-anchor="middle" class="s" style="fill:#fff">Absorbed binder</text>',
    text(bx + bw / 2, ys[3] + h_agg / 2, "Aggregate"),
    text(bx + bw / 2, ys[3] + h_agg / 2 + 18, "(volume at Gsb)", cls="s"),
    # left: VTM, VMA, VFA
    brace(lx, ys[0], ys[1], "VTM (air voids)", "left"),
    brace(lx - 118, ys[0], ys[2], "VMA", "left"),
    brace(lx, ys[1], ys[2], "VFA = Vbe / VMA", "left"),
    brace(lx - 118, ys[2], ys[4], "Vsb", "left"),
    # right: mix relations
    brace(rx, ys[0], ys[4], "Total volume (Gmb)", "right"),
    brace(rx + 140, ys[1], ys[4], "Without air (Gmm)", "right"),
    text(bx + bw / 2, 320, "Compacted asphalt mix (not to scale)", cls="s"),
    left=40)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
