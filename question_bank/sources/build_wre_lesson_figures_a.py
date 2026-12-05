"""Diagrams for Water Resources lessons, parts 1-3 (content/lessons/10-1..3-*.md).

    python question_bank/sources/build_wre_lesson_figures_a.py
"""

import math
from pathlib import Path

from svg import STEEL, WATER, arrow, fill, hatch, hdim, line, path, poly, rect, surface, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "wre"
FIGURES = {}


def axes(x0, y0, w, h, xlabel, ylabel):
    """Plot axes with the origin at (x0, y0) in SVG coordinates (y grows downward)."""
    return "\n".join([
        arrow(x0, y0, x0 + w, y0), arrow(x0, y0, x0, y0 - h),
        text(x0 + w / 2, y0 + 34, xlabel),
        f'<text x="{x0 - 30}" y="{y0 - h / 2}" text-anchor="middle" transform="rotate(-90 {x0 - 30} {y0 - h / 2})">{ylabel}</text>',
    ])


def curve(points, cls="o"):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return path(d, cls)


# ---------------------------------------------------------------------
# IDF curves: i = a / (t + b) for three return periods
X0, Y0, W, H = 70, 250, 380, 210
def idf_pt(t, a):            # t in minutes (0-120), i in in/h (0-8)
    i = a / (t + 12)
    return X0 + t / 120 * W, Y0 - i / 8 * H

parts = [axes(X0, Y0, W + 15, H + 15, "Duration (min)", "Intensity (in./h)")]
for t in (0, 30, 60, 90, 120):
    x = X0 + t / 120 * W
    parts += [line(x, Y0, x, Y0 + 5, "thin"), text(x, Y0 + 19, str(t), cls="s")]
for i in (0, 2, 4, 6, 8):
    y = Y0 - i / 8 * H
    parts += [line(X0 - 5, y, X0, y, "thin"), text(X0 - 9, y + 4, str(i), "end", "s")]
for a, label in ((70, "10-yr"), (95, "25-yr"), (125, "100-yr")):
    pts = [idf_pt(t, a) for t in range(5, 121, 2)]
    parts.append(curve(pts))
    ex, ey = pts[-1]
    ly = {125: Y0 - 40, 95: Y0 - 22, 70: Y0 - 4}[a]
    parts.append(line(ex, ey, ex + 14, ly - 4, "thin"))
    parts.append(text(ex + 17, ly, label, "start", "s"))
# Reading example: 25-yr storm, t_c = 30 min
xr, yr = idf_pt(30, 95)
parts += [line(xr, Y0, xr, yr, "dash"), line(X0, yr, xr, yr, "dash"),
          text(xr + 6, Y0 - 12, "t = tc", "start", "s"), text(X0 + 6, yr - 6, "i", "start", "i")]
FIGURES["les-idf-curves.svg"] = svg(520, 300, *parts, left=10)


# ---------------------------------------------------------------------
# Storm hydrograph under a rainfall hyetograph
X0, Y0, W, H = 70, 280, 420, 170
def hyd(t):                  # gamma-shaped runoff on top of a baseflow
    base = 18
    return base + 150 * (t / 3) ** 2 * math.exp(2 * (1 - t / 3)) if t > 0 else base
def hpt(t):
    return X0 + t / 14 * W, Y0 - hyd(t) / 170 * H

parts = [axes(X0, Y0, W + 15, H + 25, "Time", "Discharge, Q")]
# hyetograph hanging from the top
for k, depth in enumerate((14, 34, 22, 9)):
    xb = X0 + 18 + k * 18
    parts.append(rect(xb, 40, 18, depth, "#cfd8e6", "thin"))
parts.append(line(X0, 40, X0 + 150, 40, "thin"))
parts.append(text(X0 + 112, 60, "Rainfall", "start", "s"))
pts = [hpt(t / 4) for t in range(0, 57)]
parts.append(curve(pts))
parts.append(line(X0, Y0 - 18 / 170 * H, X0 + W, Y0 - 18 / 170 * H, "dash"))
parts.append(text(X0 + W - 4, Y0 - 18 / 170 * H - 6, "Baseflow", "end", "s"))
xp, yp = hpt(3)
parts += [line(xp, yp, xp, Y0, "dash"), text(xp + 8, yp - 6, "Peak discharge", "start", "s"),
          text(xp + 130, 150, "Direct runoff: area between", "start", "s"),
          text(xp + 130, 166, "curve and baseflow = volume", "start", "s"),
          line(xp + 126, 160, xp + 40, 205, "thin"),
          hdim(Y0 - 105, X0 + 45, xp, "lag", ext=None),
          text(X0 + 8, 100, "Rising limb", "start", "s"), line(X0 + 30, 104, hpt(1.1)[0] + 2, hpt(1.1)[1], "thin"),
          text(xp + 125, 196, "Recession limb", "start", "s")]
FIGURES["les-hydrograph.svg"] = svg(540, 330, *parts, left=10)


# ---------------------------------------------------------------------
# Channel cross-sections: rectangle, trapezoid, partly full circle
parts = []
# rectangle
parts += [fill(30, 70, 120, 70, WATER), path("M30,30 L30,140 L150,140 L150,30"),
          line(30, 70, 150, 70, "thin"), surface(90, 70),
          vdim(165, 70, 140, "y"), hdim(165, 30, 150, "b", below=True),
          text(90, 215, "Rectangle", cls="s"), text(90, 233, "A = by,  P = b + 2y", cls="s")]
# trapezoid (side slope z:1, z = 1.5)
bx, by, b, y, zf = 290, 140, 80, 70, 1.0
parts += [poly([(bx, by), (bx + b, by), (bx + b + zf * y, by - y), (bx - zf * y, by - y)], WATER, "thin"),
          path(f"M{bx - y - 25},{by - y - 25} L{bx},{by} L{bx + b},{by} L{bx + b + y + 25},{by - y - 25}"),
          surface(bx + b / 2, by - y), vdim(bx + b + 10, by - y, by, "y"),
          hdim(by + 25, bx, bx + b, "b", below=True),
          line(bx + b + 40, by - 40, bx + b + 70, by - 40, "thin"), line(bx + b + 70, by - 40, bx + b + 70, by - 70, "thin"),
          text(bx + b + 55, by - 27, "z", cls="s"), text(bx + b + 76, by - 51, "1", "start", "s"),
          text(bx + b / 2, 215, "Trapezoid (side slope z:1)", cls="s"),
          text(bx + b / 2, 233, "A = (b + zy)y,  P = b + 2y√(1 + z²)", cls="s")]
# circle, flowing partly full
cx, cy, r = 600, 95, 55
yw = cy + 18                              # water surface below the center
half = math.sqrt(r * r - (yw - cy) ** 2)
parts += [path(f"M{cx - half:.1f},{yw} A{r},{r} 0 0,0 {cx + half:.1f},{yw} Z", "thin", WATER),
          f'<circle cx="{cx}" cy="{cy}" r="{r}" class="o" style="fill:none"/>',
          surface(cx, yw, 7), vdim(cx + r + 14, yw, cy + r, "y"),
          hdim(cy - r - 10, cx - r, cx + r, "D"),
          text(cx, 215, "Circular pipe, partly full", cls="s"), text(cx, 233, "Full or half full: R = D/4", cls="s")]
FIGURES["les-channel-sections.svg"] = svg(700, 250, *parts)


# ---------------------------------------------------------------------
# Specific energy diagram, rectangular channel, q = 2 m^2/s
q, g = 2.0, 9.81
yc = (q * q / g) ** (1 / 3)
X0, Y0, S = 70, 290, 150           # 150 px per metre on both axes
def ept(yv):
    return X0 + (yv + q * q / (2 * g * yv * yv)) * S, Y0 - yv * S
parts = [axes(X0, Y0, 300, 260, "Specific energy, E", "Depth, y")]
parts.append(curve([ept(0.30 + k * 0.01) for k in range(0, 141)]))
parts.append(line(X0, Y0, X0 + 250, Y0 - 250, "dash"))
parts.append(text(X0 + 215, Y0 - 228, "E = y", "end", "s"))
xc, ycp = ept(yc)
parts += [line(X0, ycp, xc, ycp, "dash"), line(xc, ycp, xc, Y0, "dash"),
          text(X0 - 6, ycp + 4, "yc", "end", "i"), text(xc, Y0 + 16, "Emin", cls="s"),
          f'<circle cx="{xc:.1f}" cy="{ycp:.1f}" r="3" fill="#111"/>']
E1 = 1.5 + q * q / (2 * g * 1.5 ** 2)
ya = 0.4167
xs, ys = ept(1.5)
xa, ya_ = ept(ya)
parts += [line(xs, ys, xs, Y0, "thin"), f'<circle cx="{xs:.1f}" cy="{ys:.1f}" r="3" fill="#111"/>',
          f'<circle cx="{xa:.1f}" cy="{ya_:.1f}" r="3" fill="#111"/>',
          text(xs + 8, ys + 4, "y₁ (subcritical)", "start", "s"), text(xa + 8, ya_ + 4, "y₂ (supercritical)", "start", "s"),
          text(xs - 4, Y0 + 16, "E₁", "start", "s"),
          text(xs + 12, Y0 - 160, "Subcritical", "start", "s"), text(xs + 12, Y0 - 146, "branch, Fr &lt; 1", "start", "s"),
          text(xa + 70, Y0 - 26, "Supercritical branch, Fr > 1", "start", "s")]
FIGURES["les-specific-energy.svg"] = svg(560, 330, *parts, left=10)


# ---------------------------------------------------------------------
# Hydraulic jump in a horizontal rectangular channel
bed = 200
parts = [hatch(20, bed, 520, 14), line(20, bed, 540, bed),
         path(f"M20,{bed - 40} L210,{bed - 40} C240,{bed - 40} 250,{bed - 130} 300,{bed - 140} L540,{bed - 140} L540,{bed} L20,{bed} Z",
              "thin", WATER),
         path(f"M20,{bed - 40} L210,{bed - 40} C240,{bed - 40} 250,{bed - 130} 300,{bed - 140} L540,{bed - 140}"),
         path(f"M235,{bed - 75} q15,-25 35,-10 q-20,0 -20,20", "thin"),  # roller
         arrow(60, bed - 20, 130, bed - 20), text(95, bed - 52, "V₁ (fast, shallow)", cls="s"),
         arrow(380, bed - 70, 440, bed - 70), text(420, bed - 152, "V₂ (slow, deep)", cls="s"),
         vdim(170, bed - 40, bed, "y₁"), vdim(500, bed - 140, bed, "y₂"),
         text(260, bed - 158, "Jump (roller)", cls="s"),
         text(95, bed + 34, "Supercritical, Fr₁ > 1", cls="s"), text(440, bed + 34, "Subcritical, Fr₂ &lt; 1", cls="s")]
FIGURES["les-hydraulic-jump.svg"] = svg(560, 250, *parts)


# ---------------------------------------------------------------------
# Pump curve, system curve, and operating point (H = 50 - 1000Q^2, H = 20 + 1500Q^2)
X0, Y0 = 70, 280
def hq(Q, Hd):               # Q in m^3/s (0-0.2), H in m (0-60)
    return X0 + Q / 0.2 * 380, Y0 - Hd / 60 * 230
parts = [axes(X0, Y0, 400, 250, "Flow rate, Q (m³/s)", "Head, H (m)")]
for Qt in (0, 0.05, 0.10, 0.15, 0.20):
    x, _ = hq(Qt, 0)
    parts += [line(x, Y0, x, Y0 + 5, "thin"), text(x, Y0 + 19, f"{Qt:g}", cls="s")]
for Ht in (0, 20, 40, 60):
    _, yv = hq(0, Ht)
    parts += [line(X0 - 5, yv, X0, yv, "thin"), text(X0 - 9, yv + 4, str(Ht), "end", "s")]
parts.append(curve([hq(k / 1000, 50 - 1000 * (k / 1000) ** 2) for k in range(0, 201, 4)]))
parts.append(curve([hq(k / 1000, 20 + 1500 * (k / 1000) ** 2) for k in range(0, 181, 4)]))
Qop = math.sqrt(30 / 2500)
xo, yo = hq(Qop, 38)
parts += [f'<circle cx="{xo:.1f}" cy="{yo:.1f}" r="4" fill="#111"/>',
          line(X0, yo, xo, yo, "dash"), line(xo, yo, xo, Y0, "dash"),
          line(xo + 4, yo - 3, hq(0.149, 0)[0], hq(0, 47)[1], "thin"),
          text(hq(0.151, 0)[0], hq(0, 47)[1] + 4, "Operating point", "start", "s"),
          text(hq(0.03, 0)[0], hq(0, 52)[1], "Pump curve", "start", "s"),
          text(hq(0.155, 0)[0], hq(0, 62)[1], "System curve", "end", "s"),
          vdim(hq(0.015, 0)[0], hq(0, 20)[1], Y0, "Static head", side="right")]
FIGURES["les-pump-system-curve.svg"] = svg(520, 330, *parts, left=10)


# ---------------------------------------------------------------------
# Single pipe loop for the Hardy Cross example
pts = {"A": (90, 60), "B": (390, 60), "C": (390, 220), "D": (90, 220)}
parts = []
for a, b in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")):
    parts.append(line(*pts[a], *pts[b]))
for name, (x, y) in pts.items():
    parts.append(f'<circle cx="{x}" cy="{y}" r="6" style="fill:#fff" class="o"/>')
    parts.append(text(x + (-14 if x < 200 else 14), y + (-10 if y < 100 else 22), name))
parts += [arrow(200, 45, 280, 45), text(240, 32, "1: k = 100, Q = 0.08", cls="s"),
          arrow(405, 110, 405, 170), text(415, 145, "2: k = 200", "start", "s"), text(415, 161, "Q = 0.05", "start", "s"),
          arrow(200, 235, 280, 235), text(240, 258, "3: k = 300, Q = 0.02", cls="s"),
          arrow(75, 110, 75, 170), text(65, 137, "4: k = 150", "end", "s"), text(65, 153, "Q = 0.04", "end", "s"),
          path("M210,150 A30,30 0 1,1 270,150", "thin"), arrow(270, 150, 271, 156, 1.2),
          text(240, 140, "+", cls="s"), text(240, 186, "clockwise = +", cls="s"),
          arrow(20, 60, 82, 60), text(16, 64, "0.12 in", "end", "s"),
          arrow(398, 220, 450, 220), text(456, 224, "0.07 out", "start", "s"),
          arrow(390, 52, 390, 14), text(398, 24, "0.03 out", "start", "s"),
          arrow(90, 228, 90, 268), text(98, 266, "0.02 out", "start", "s"),
          text(240, 300, "Flows in m³/s; h = kQ²", cls="s")]
FIGURES["les-pipe-loop.svg"] = svg(530, 310, *parts, left=70)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
