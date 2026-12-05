"""Figures for Geotechnical Engineering lessons, parts 3 and 4 (static/figures/geo/les-cons-*,
les-shear-*).

    python question_bank/sources/build_geo_lesson_figures_b.py
"""

import math
from pathlib import Path

from svg import STEEL, WATER, arrow, fill, hatch, hdim, line, path, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "geo"
FIGURES = {}

SAND = "#f2e2b0"
CLAY = "#d9c7b0"


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


# ---------------------------------------------------------------------
# 2:1 stress distribution under a footing
# ---------------------------------------------------------------------
gy, fx1, fx2, zpx = 70, 180, 260, 150  # ground y, footing edges, depth in px (z drawn = 1.875B)
spread = zpx / 2
FIGURES["les-cons-21.svg"] = svg(460, 300,
    line(30, gy, 430, gy, "thin"), hatch(30, gy, 400, 6),
    rect(fx1, gy - 16, fx2 - fx1, 16, STEEL),
    arrow((fx1 + fx2) / 2, 14, (fx1 + fx2) / 2, gy - 18, 1.8), text((fx1 + fx2) / 2 + 8, 26, "Q", "start"),
    line(fx1, gy, fx1 - spread, gy + zpx, "dash"), line(fx2, gy, fx2 + spread, gy + zpx, "dash"),
    line(fx1 - spread, gy + zpx, fx2 + spread, gy + zpx),
    line(fx1 - 30, gy + 60, fx1 - 30, gy + 80, "thin"), line(fx1 - 30, gy + 80, fx1 - 40, gy + 80, "thin"),
    text(fx1 - 24, gy + 75, "2", "start", "s"), text(fx1 - 35, gy + 95, "1", "middle", "s"),
    hdim(gy + 16, fx1, fx2, "B", below=True),
    hdim(gy + zpx + 26, fx1 - spread, fx2 + spread, "B + z", below=True),
    vdim(fx2 + spread + 30, gy, gy + zpx, "z"),
    text((fx1 + fx2) / 2, gy + zpx - 10, "Δσ = Q / [(B + z)(L + z)]", cls="s"))

# ---------------------------------------------------------------------
# e–log σ′ curve with preconsolidation pressure
# ---------------------------------------------------------------------
ox, oy = 70, 240
curve = "M 90 70 C 150 76 190 84 225 100 C 250 112 262 128 280 150 L 400 228"
FIGURES["les-cons-elog.svg"] = svg(460, 290,
    arrow(ox, oy, ox, 30, 1.2), arrow(ox, oy, 430, oy, 1.2),
    text(ox - 10, 40, "e", "end", "i"), text(430, oy + 22, "log σ′", "end"),
    path(curve),
    line(262, 128, 262, oy, "dash"), text(262, oy + 18, "σ′p"),
    text(165, 108, "recompression:", "middle", "s"), text(165, 122, "slope Cr", "middle", "s"),
    text(345, 168, "virgin compression:", "start", "s"), text(345, 182, "slope Cc", "start", "s"),
    line(120, 74, 120, 74, "thin"),
    text(110, oy + 18, "σ′₀", "middle"), line(110, oy, 110, 72, "dash"),
    circle(110, 72, 3.5, "#111"))

# ---------------------------------------------------------------------
# Single versus double drainage
# ---------------------------------------------------------------------
def column(x0, bottom_sand, label):
    w, top, sand_h, clay_h = 150, 50, 30, 120
    parts = [fill(x0, top, w, sand_h, SAND), fill(x0, top + sand_h, w, clay_h, CLAY),
             line(x0, top + sand_h, x0 + w, top + sand_h, "thin"), line(x0, top + sand_h + clay_h, x0 + w, top + sand_h + clay_h, "thin"),
             text(x0 + w / 2, top + 20, "sand", "middle", "s"), text(x0 + w / 2 + 20, top + sand_h + clay_h / 2 - 14, "clay", "middle", "s"),
             rect(x0, top, w, sand_h + clay_h + 30)]
    yb = top + sand_h + clay_h
    if bottom_sand:
        parts += [fill(x0 + 0.5, yb + 0.5, w - 1, 29, SAND), text(x0 + w / 2, yb + 20, "sand", "middle", "s"),
                  arrow(x0 + 30, top + sand_h + clay_h / 2 - 10, x0 + 30, top + sand_h + 4, 1.2),
                  arrow(x0 + 30, top + sand_h + clay_h / 2 + 10, x0 + 30, yb - 4, 1.2),
                  line(x0, top + sand_h + clay_h / 2, x0 + w, top + sand_h + clay_h / 2, "dash"),
                  vdim(x0 + w + 14, top + sand_h, top + sand_h + clay_h / 2, "Hdr = H/2")]
    else:
        parts += [hatch(x0 + 0.5, yb + 0.5, w - 1, 29), text(x0 + w / 2, yb + 20, "rock", "middle", "s"),
                  arrow(x0 + 30, yb - 6, x0 + 30, top + sand_h + 4, 1.2),
                  vdim(x0 + w + 14, top + sand_h, yb, "Hdr = H")]
    parts.append(text(x0 + w / 2, 34, label))
    return "\n".join(parts)


FIGURES["les-cons-drainage.svg"] = svg(560, 250,
    column(20, True, "double drainage"), column(300, False, "single drainage"))

# ---------------------------------------------------------------------
# Mohr–Coulomb envelope with two Mohr circles at failure
# ---------------------------------------------------------------------
ox, oy, s = 50, 250, 0.8
phi = math.radians(30)
c = 30
X = lambda sig: ox + s * sig
Y = lambda tau: oy - s * tau
parts = [arrow(ox, oy, 470, oy, 1.2), arrow(ox, oy, ox, 20, 1.2),
         text(470, oy + 22, "σ′", "end"), text(ox - 8, 30, "τ", "end")]
for p in (110, 230):
    r = (p + c / math.tan(phi)) * math.sin(phi)
    parts.append(f'<path d="M {X(p - r)} {oy} A {s * r} {s * r} 0 0 1 {X(p + r)} {oy}" class="o"/>')
    ts, tt = p - r * math.sin(phi), r * math.cos(phi)
    parts.append(circle(X(ts), Y(tt), 3, "#111"))
sig_end = 470
parts.append(line(X(0), Y(c), X(sig_end), Y(c + sig_end * math.tan(phi))))
parts += [text(ox + 6, Y(c) - 6, "c′", "start"),
          line(X(300), Y(c + 300 * math.tan(phi)), X(360), Y(c + 300 * math.tan(phi)), "thin"),
          f'<path d="M {X(340)} {Y(c + 300 * math.tan(phi))} A 36 36 0 0 0 {X(300) + 34 * math.cos(phi)} {Y(c + 300 * math.tan(phi)) - 34 * math.sin(phi)}" class="thin"/>',
          text(X(352), Y(c + 300 * math.tan(phi)) - 8, "φ′", "start"),
          text(X(372) + 8, Y(c + 372 * math.tan(phi)) + 28, "τ = c′ + σ′ tan φ′", "start", "s"),
          text(100, oy - 20, "test 1", "middle", "s"), text(X(270), oy - 20, "test 2", "middle", "s")]
FIGURES["les-shear-mohr.svg"] = svg(500, 280, *parts)

# ---------------------------------------------------------------------
# Infinite slope element
# ---------------------------------------------------------------------
beta = math.radians(25)
x0, y0 = 40, 250
dx = 400
top = lambda x: y0 - (x - x0) * math.tan(beta)
H = 70  # vertical depth to the slip plane (px)
bx1, bx2 = 200, 270
pts_top = [(bx1, top(bx1)), (bx2, top(bx2))]
pts_bot = [(bx2, top(bx2) + H), (bx1, top(bx1) + H)]
mx = (bx1 + bx2) / 2
my = top(mx) + H / 2
parts = [line(x0, y0, x0 + dx, top(x0 + dx)),
         line(x0, y0 + H, x0 + dx, top(x0 + dx) + H, "dash"),
         poly(pts_top + pts_bot, STEEL),
         arrow(mx, my - 10, mx, my + 26, 1.6), text(mx + 6, my + 22, "W", "start"),
         text(300, 236, "slip plane (parallel to surface)", "start", "s"),
         vdim(bx1 - 16, top(bx1), top(bx1) + H, "H", side="left"),
         text(x0 + 70, y0 - 8, "β", "start"),
         f'<path d="M {x0 + 56} {y0} A 56 56 0 0 0 {x0 + 56 * math.cos(beta)} {y0 - 56 * math.sin(beta)}" class="thin"/>',
         line(x0, y0, x0 + 90, y0, "thin")]
for k in range(3):
    xs = 300 + k * 36
    parts.append(arrow(xs, top(xs) + 34, xs + 30, top(xs + 30) + 34, 1.0))
parts.append(text(330, top(330) - 22, "seepage parallel to slope", "middle", "s"))
FIGURES["les-shear-infinite.svg"] = svg(470, 300, *parts)

# ---------------------------------------------------------------------
# Circular slip surface (φ = 0 analysis)
# ---------------------------------------------------------------------
gy_top, gy_bot = 110, 250
toe_x, crest_x = 160, 300
O = (180, 20)
xa, xb = 120, 400
R = math.hypot(O[0] - xa, O[1] - gy_bot)
ground = f"M 20 {gy_bot} L {toe_x} {gy_bot} L {crest_x} {gy_top} L 470 {gy_top}"
slip = f"M {xa} {gy_bot} A {R:.1f} {R:.1f} 0 0 0 {xb} {gy_top}"
wedge = f"M {xa} {gy_bot} L {toe_x} {gy_bot} L {crest_x} {gy_top} L {xb} {gy_top} A {R:.1f} {R:.1f} 0 0 1 {xa} {gy_bot} Z"
gx = 262  # about the centroid of the sliding mass
FIGURES["les-shear-circle.svg"] = svg(480, 330,
    f'<path d="{wedge}" style="fill:{STEEL};stroke:none"/>',
    path(ground), path(slip, "dash"),
    circle(*O, 3.5, "#111"), text(O[0] - 8, O[1] + 4, "O", "end"),
    line(*O, xb, gy_top, "thin"), text((O[0] + xb) / 2 + 6, (O[1] + gy_top) / 2 - 6, "R", "start"),
    arrow(gx, 150, gx, 200, 1.6), text(gx + 6, 196, "W", "start"),
    line(O[0], O[1], O[0], 170, "thin"), line(gx, 120, gx, 150, "thin"),
    hdim(130, O[0], gx, "d"),
    text(240, 300, "slip circle: arc length L, strength cu along it", "middle", "s"))


def main():
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (FIG_DIR / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {FIG_DIR}")


if __name__ == "__main__":
    main()
