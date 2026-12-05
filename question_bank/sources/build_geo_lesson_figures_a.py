"""Diagrams for Geotechnical Engineering lesson parts 1-2 (content/lessons/12-1, 12-2).

    python question_bank/sources/build_geo_lesson_figures_a.py
"""

from pathlib import Path

from svg import AIR, WATER, fill, hatch, line, path, poly, rect, surface, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "geo"
FIGURES = {}
SOIL = "#e8d9b5"
CLAY = "#d9c7a6"
BLUE = "#2f6db5"
RED = "#b5452f"


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def colored(d, color, width=2.0, dash=""):
    extra = f';stroke-dasharray:{dash}' if dash else ""
    return f'<path d="{d}" style="fill:none;stroke:{color};stroke-width:{width}{extra}"/>'


def brace(x, y1, y2, label, side="left"):
    """A dimension bar with end ticks, labeled on one side."""
    t = 6 if side == "right" else -6
    parts = [line(x, y1, x, y2, "thin"), line(x, y1, x - t, y1, "thin"), line(x, y2, x - t, y2, "thin")]
    tx = x + 8 if side == "right" else x - 8
    parts.append(text(tx, (y1 + y2) / 2 + 5, label, "start" if side == "right" else "end"))
    return "\n".join(parts)


# ---------------------------------------------------------------------
# Phase diagram
# ---------------------------------------------------------------------
x0, w = 190, 130
ya, yw, ys, yb = 30, 80, 140, 250
FIGURES["les-phase-diagram.svg"] = svg(520, 280,
    rect(x0, ya, w, yw - ya, AIR), rect(x0, yw, w, ys - yw, WATER), rect(x0, ys, w, yb - ys, SOIL),
    text(x0 + w / 2, (ya + yw) / 2 + 5, "Air"), text(x0 + w / 2, (yw + ys) / 2 + 5, "Water"),
    text(x0 + w / 2, (ys + yb) / 2 + 5, "Solids"),
    brace(x0 - 14, ya, yw, "Va"), brace(x0 - 14, yw, ys, "Vw"), brace(x0 - 14, ys, yb, "Vs"),
    brace(x0 - 70, ya, ys, "Vv"), brace(x0 - 120, ya, yb, "V"),
    brace(x0 + w + 14, ya, yw, "Wa ≈ 0", "right"), brace(x0 + w + 14, yw, ys, "Ww", "right"),
    brace(x0 + w + 14, ys, yb, "Ws", "right"), brace(x0 + w + 100, ya, yb, "W", "right"),
    text(x0 - 60, 20, "Volumes", cls="s"), text(x0 + w + 70, 20, "Weights", cls="s"),
    text(x0 + w / 2, 272, "Assume Vs = 1: then Vv = e, Ws = Gsγw, Ww = wGsγw", cls="s"))

# ---------------------------------------------------------------------
# Plasticity chart
# ---------------------------------------------------------------------
X0, Y0, sx, sy = 60, 290, 4.2, 4.2   # origin and px per unit (LL, PI)
X = lambda ll: X0 + ll * sx
Y = lambda pi: Y0 - pi * sy
a_line = f"M {X(20)} {Y(0)} L {X(100)} {Y(0.73 * 80)}"
u_line = f"M {X(16)} {Y(0.9 * 8)} L {X(72)} {Y(0.9 * 64)}"
parts = [line(X0, Y0, X(100), Y0), line(X0, Y0, X0, Y(62)),
         line(X(50), Y0, X(50), Y(60), "dash")]
for v in range(0, 101, 20):
    parts += [line(X(v), Y0, X(v), Y0 + 5, "thin"), text(X(v), Y0 + 20, str(v), cls="s")]
for v in range(0, 61, 10):
    parts += [line(X0 - 5, Y(v), X0, Y(v), "thin"), text(X0 - 8, Y(v) + 4, str(v), "end", "s")]
# CL-ML band between PI 4 and 7, left of the A-line
ll4, ll7 = 4 / 0.73 + 20, 7 / 0.73 + 20
parts.append(poly([(X(12), Y(4)), (X(ll4), Y(4)), (X(ll7), Y(7)), (X(16), Y(7))], "#eee", "thin"))
parts += [colored(a_line, BLUE), colored(u_line, RED, 1.4, "6 4"),
          text(X(84), Y(36), "A-line", "start", "s"), text(X(84), Y(36) + 14, "PI = 0.73(LL − 20)", "start", "s"),
          text(X(60), Y(0.9 * 52) - 8, "U-line", "end", "s"),
          text(X(36), Y(22), "CL"), text(X(72), Y(40), "CH"),
          text(X(38), Y(5) + 2, "ML or OL", cls="s"), text(X(78), Y(12), "MH or OH"),
          text(X(11.5), Y(5.5) + 4, "CL-ML", "end", "s"),
          text(X(50) + 4, Y(58), "LL = 50", "start", "s"),
          circle(X(48), Y(26), 4, RED), text(X(48) - 6, Y(26) - 6, "LL 48, PI 26", "end", "s"),
          text(X(60), Y0 + 40, "Liquid limit, LL"),
          f'<text x="18" y="{Y(30)}" text-anchor="middle" transform="rotate(-90 18 {Y(30)})">Plasticity index, PI</text>']
FIGURES["les-class-plasticity.svg"] = svg(520, 340, *parts)

# ---------------------------------------------------------------------
# Compaction curve with zero-air-voids line
# ---------------------------------------------------------------------
pts = [(10, 104.0), (12, 108.5), (14, 110.8), (16, 109.2), (18, 105.5)]
X0, Y0 = 70, 260
X = lambda wc: X0 + (wc - 8) * 34
Y = lambda gd: Y0 - (gd - 100) * 6.8


def zav(wc, Gs=2.70):
    return Gs * 62.4 / (1 + wc / 100 * Gs)


# smooth curve through the points (quadratic Bezier segments via midpoints)
P = [(X(a), Y(b)) for a, b in pts]
d = f"M {P[0][0]} {P[0][1]}"
for i in range(1, len(P) - 1):
    mx, my = (P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2
    d += f" Q {P[i][0]} {P[i][1]} {mx} {my}"
d += f" L {P[-1][0]} {P[-1][1]}"
zpts = [(wc, zav(wc)) for wc in [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]]
zd = "M " + " L ".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in zpts)
parts = [line(X0, Y0, X(20.5), Y0), line(X0, Y0, X0, Y(132)),
         colored(d, BLUE), colored(zd, RED, 1.6, "6 4"),
         *[circle(x, y, 3.5, "#fff") for x, y in P],
         line(X(14), Y(110.8), X(14), Y0, "dash"), line(X0, Y(110.8), X(14), Y(110.8), "dash"),
         line(X0, Y(0.95 * 110.8), X(20), Y(0.95 * 110.8), "thin"),
         text(X(20), Y(0.95 * 110.8) - 6, "95% of max", "end", "s"),
         text(X(14) + 6, Y(110.8) - 8, "γd,max = 110.8 pcf", "start", "s"),
         text(X(14), Y0 + 34, "w_opt = 14%", cls="s"),
         text(X(16.2), Y(zav(16.2)) - 10, "ZAV line (S = 100%)", "start", "s"),
         text(X(14.5), Y0 + 52, "Water content, w (%)")]
for v in range(8, 21, 2):
    parts += [line(X(v), Y0, X(v), Y0 + 5, "thin"), text(X(v), Y0 + 18, str(v), cls="s")]
for v in range(100, 131, 5):
    parts += [line(X0 - 5, Y(v), X0, Y(v), "thin"), text(X0 - 8, Y(v) + 4, str(v), "end", "s")]
parts.append(f'<text x="18" y="{Y(112)}" text-anchor="middle" transform="rotate(-90 18 {Y(112)})">Dry unit weight, γd (pcf)</text>')
FIGURES["les-test-proctor.svg"] = svg(560, 330, *parts)

# ---------------------------------------------------------------------
# Falling-head permeameter
# ---------------------------------------------------------------------
cx = 200
FIGURES["les-test-falling.svg"] = svg(460, 330,
    # standpipe
    rect(cx - 7, 20, 14, 170, "#fff"), fill(cx - 6, 50, 12, 140, WATER),
    line(cx - 30, 50, cx - 10, 50, "thin"), line(cx - 30, 110, cx - 10, 110, "thin"),
    text(cx + 14, 54, "level at t₁", "start", "s"), text(cx + 14, 114, "level at t₂", "start", "s"),
    text(cx + 14, 34, "standpipe, area a", "start", "s"),
    # cell with sample
    rect(cx - 60, 190, 120, 20, WATER), rect(cx - 60, 210, 120, 60, SOIL), rect(cx - 60, 270, 120, 14, WATER),
    line(cx - 60, 190, cx - 60, 284), line(cx + 60, 190, cx + 60, 284), line(cx - 60, 190, cx + 60, 190),
    text(cx, 245, "soil, area A", cls="s"),
    vdim(cx + 76, 210, 270, "L"),
    # outlet and tailwater
    line(cx + 60, 278, cx + 120, 278), line(cx + 60, 284, cx + 126, 284),
    fill(cx + 110, 288, 90, 26, WATER), line(cx + 110, 288, cx + 200, 288, "thin"),
    line(cx + 110, 288, cx + 110, 316), line(cx + 110, 316, cx + 200, 316), line(cx + 200, 288, cx + 200, 316),
    surface(cx + 160, 288),
    # heads measured from the tailwater
    line(cx - 30, 288, cx + 110, 288, "dash"),
    vdim(cx - 40, 50, 288, "h₁", side="left"), vdim(cx - 90, 110, 288, "h₂", side="left"))

# ---------------------------------------------------------------------
# Effective stress profile
# ---------------------------------------------------------------------
top, scale = 40, 22   # y of ground, px per m
yd = lambda z: top + z * scale
sx = 0.5              # px per kPa
gx = [240, 390, 540]  # left edges of the three diagrams
profile = [(0, 0, 0), (3, 51, 0), (7, 129, 39.24), (12, 219, 88.29)]
parts = [fill(20, yd(0), 140, 3 * scale, SOIL), fill(20, yd(3), 140, 4 * scale, SOIL), fill(20, yd(7), 140, 5 * scale, CLAY),
         rect(20, yd(0), 140, 12 * scale), line(20, yd(3), 160, yd(3), "dash"), line(20, yd(7), 160, yd(7)),
         surface(120, yd(3)),
         text(90, yd(1.5) + 5, "sand, γ = 17.0", cls="s"), text(90, yd(5) + 5, "sand, γsat = 19.5", cls="s"),
         text(90, yd(9.5) + 5, "clay, γsat = 18.0", cls="s"),
         text(170, yd(0) + 5, "0 m", "start", "s"), text(170, yd(3) + 5, "3 m", "start", "s"),
         text(170, yd(7) + 5, "7 m", "start", "s"), text(170, yd(12) + 5, "12 m", "start", "s")]
for g0, name, idx in [(gx[0], "σ", 1), (gx[1], "u", 2), (gx[2], "σ′", None)]:
    vals = [(z, (s if idx == 1 else u if idx == 2 else s - u)) for z, s, u in profile]
    poly_pts = [(g0, yd(0))] + [(g0 + v * sx, yd(z)) for z, v in vals] + [(g0, yd(12))]
    parts.append(poly(poly_pts, "#e9eef6" if name != "u" else WATER, "thin"))
    parts.append(line(g0, yd(0), g0, yd(12) + 6))
    parts.append(text(g0 + 40, yd(0) - 14, name))
    for z, v in vals[1:]:
        parts.append(text(g0 + v * sx + 4, yd(z) + 4, f"{v:.0f}", "start", "s"))
parts.append(text(gx[1] + 30, yd(12) + 26, "stresses in kPa", cls="s"))
FIGURES["les-eff-profile.svg"] = svg(700, 330, *parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
