"""Diagrams for Mechanics of Materials lesson parts 4-6 (content/lessons/06-4, 06-5, 06-6).

    python question_bank/sources/build_mom_lesson_figures_b.py
"""

import math
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "mom"
FIGURES = {}


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def dot(x, y, r=3.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111"/>'


# ---------------------------------------------------------------------
# Part 4: bending and shear stresses
# ---------------------------------------------------------------------

# 1. Bending stress varies linearly with distance from the neutral axis.
top, bot, cx = 50, 210, 110
na = (top + bot) / 2
sx = 300  # stress-profile axis
parts = [
    rect(cx - 40, top, 80, bot - top, STEEL), text(cx, bot + 24, "cross-section"),
    line(cx - 70, na, cx + 60, na, "dash"), text(cx - 74, na + 4, "N.A.", "end", "s"),
    line(sx, top - 10, sx, bot + 10, "thin"),
    poly([(sx, top), (sx - 70, top), (sx + 70, bot), (sx, bot)], "#eef3f8", "thin"),
    line(sx - 70, top, sx + 70, bot),
    line(sx - 80, na, sx + 90, na, "dash"),
    text(sx - 74, top - 8, "compression", "middle", "s"), text(sx + 74, bot + 18, "tension", "middle", "s"),
    text(sx - 84, top + 22, "σ_max = Mc/I", "end"),
    text(sx + 12, na - 8, "σ = 0", "start", "s"),
    text(sx, bot + 40, "stress for positive (sagging) M"),
]
for k in range(1, 6):
    y = top + (bot - top) * k / 6
    xs = sx - 70 + 140 * k / 6
    if abs(y - na) > 4:
        parts.append(arrow(sx, y, xs, y, 1.1))
FIGURES["les-bend-stress.svg"] = svg(430, 265, *parts, left=20)

# 2. Unsymmetric T-section: neutral axis below the flange, c_top ≠ c_bottom.
s = 1.6  # px per mm
x0, base = 120, 230
yb = 82.73
FIGURES["les-bend-tee.svg"] = svg(420, 270,
    rect(x0 - 10 * s, base - 100 * s, 20 * s, 100 * s, STEEL),
    rect(x0 - 60 * s, base - 120 * s, 120 * s, 20 * s, STEEL),
    line(x0 - 60 * s - 20, base - yb * s, x0 + 60 * s + 20, base - yb * s, "dash"),
    text(x0 + 60 * s + 24, base - yb * s + 4, "N.A.", "start", "s"),
    vdim(x0 + 60 * s + 60, base - 120 * s, base - yb * s, "c_top = 37.3 mm"),
    vdim(x0 + 60 * s + 60, base - yb * s, base, "c_bot = 82.7 mm"),
    hdim(base - 120 * s - 14, x0 - 60 * s, x0 + 60 * s, "120 mm"),
    hdim(base + 22, x0 - 10 * s, x0 + 10 * s, "20 mm", below=True),
    vdim(x0 - 60 * s - 16, base - 120 * s, base - 100 * s, "20 mm", side="left"),
    vdim(x0 - 34, base - 100 * s, base, "100 mm", side="left"),
    left=40)

# 3. Q: the area beyond the level where τ is wanted, times the distance to its centroid.
top, bot, x0, w = 40, 220, 70, 100
na = (top + bot) / 2
yc = top + 50  # the cut
sx = 300
parts = [
    rect(x0, top, w, bot - top, STEEL),
    f'<rect x="{x0}" y="{top}" width="{w}" height="{yc - top}" style="fill:#c9d8e8;stroke:none"/>',
    rect(x0, top, w, bot - top, "none"),
    line(x0 - 20, na, x0 + w + 20, na, "dash"), text(x0 - 24, na + 4, "N.A.", "end", "s"),
    line(x0 - 10, yc, x0 + w + 10, yc, "thin"),
    text(x0 + w / 2 - 10, (top + yc) / 2 + 5, "A′", "end"), dot(x0 + w / 2, (top + yc) / 2, 2.5),
    line(x0 + w / 2, (top + yc) / 2, x0 + w + 32, (top + yc) / 2, "dim"),
    vdim(x0 + w + 28, (top + yc) / 2, na, "ȳ′", side="right"),
    text(x0 + w / 2, bot + 22, "Q = A′ȳ′ (shaded area above the cut)", "middle", "s"),
    line(sx, top - 8, sx, bot + 8, "thin"),
]
pts = []
for k in range(0, 41):
    y = top + (bot - top) * k / 40
    eta = (y - na) / ((bot - top) / 2)
    pts.append((sx + 90 * (1 - eta * eta), y))
parts.append(path("M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts), "o"))
for k in range(1, 8):
    y = top + (bot - top) * k / 8
    eta = (y - na) / ((bot - top) / 2)
    parts.append(arrow(sx, y, sx + 90 * (1 - eta * eta) - 1, y, 1.0))
parts += [text(sx + 96, na + 4, "τ_max = 1.5V/A", "start", "s"), text(sx + 6, top - 12, "τ = 0 at the top and bottom", "start", "s")]
FIGURES["les-bend-shear.svg"] = svg(520, 250, *parts, left=10)

# ---------------------------------------------------------------------
# Part 5: deflection and columns
# ---------------------------------------------------------------------

# 4. Propped cantilever by superposition.
def cantilever(x0, y0, length, load=False, prop=False, label=""):
    ps = [hatch(x0 - 12, y0 - 30, 12, 60), line(x0, y0 - 30, x0, y0 + 30), rect(x0, y0 - 6, length, 12, STEEL)]
    if load:
        ps.append(line(x0, y0 - 28, x0 + length, y0 - 28, "thin"))
        for k in range(9):
            xx = x0 + length * k / 8
            ps.append(arrow(xx, y0 - 28, xx, y0 - 7, 1.0))
    if prop:
        ps.append(arrow(x0 + length, y0 + 46, x0 + length, y0 + 8, 1.6))
    if label:
        ps.append(text(x0 + length / 2, y0 + 64, label, "middle", "s"))
    return "\n".join(ps)


y0 = 80
FIGURES["les-defl-propped.svg"] = svg(640, 160,
    cantilever(20, y0, 150, load=True), poly([(170, y0 + 6), (160, y0 + 22), (180, y0 + 22)], "#fff"),
    circle(165, y0 + 26, 3.5, "#fff"), circle(175, y0 + 26, 3.5, "#fff"),
    text(95, y0 + 64, "propped cantilever", "middle", "s"),
    text(205, y0 + 4, "="),
    cantilever(240, y0, 150, load=True, label="δ₁ = wL⁴/8EI (down)"),
    text(425, y0 + 4, "+"),
    cantilever(460, y0, 150, prop=True, label="δ₂ = RL³/3EI (up)"),
    text(612, y0 + 52, "R", "start", "i"),
    text(320, 22, "δ₁ = δ₂  ⟹  R = 3wL/8", "middle"))

# 5. Effective length factors.
def column(x, top, bot, kind, label):
    ps = []
    h = bot - top
    if kind == "pp":
        d = f"M {x} {top} Q {x + 52} {(top + bot) / 2} {x} {bot}"
    elif kind == "ff":
        d = f"M {x} {top} C {x} {top + h * 0.25} {x + 36} {top + h * 0.25} {x + 36} {(top + bot) / 2} C {x + 36} {bot - h * 0.25} {x} {bot - h * 0.25} {x} {bot}"
    elif kind == "fp":
        d = f"M {x} {top} Q {x + 46} {top + h * 0.45} {x + 14} {bot - h * 0.2} Q {x} {bot - h * 0.05} {x} {bot}"
    else:  # fixed-free
        d = f"M {x} {bot} Q {x} {top + h * 0.3} {x + 46} {top}"
    ps.append(line(x, top, x, bot, "dash") if kind != "ff_" else "")
    ps.append(path(d, "o"))
    # bottom support
    if kind == "pp":
        ps += [poly([(x, bot), (x - 9, bot + 14), (x + 9, bot + 14)], "#fff"), hatch(x - 16, bot + 14, 32, 6)]
    else:
        ps += [line(x - 18, bot, x + 18, bot), hatch(x - 18, bot, 36, 7)]
    # top support
    if kind in ("pp", "fp"):
        ps += [poly([(x, top), (x - 9, top - 14), (x + 9, top - 14)], "#fff"), hatch(x - 16, top - 20, 32, 6)]
    elif kind == "ff":
        ps += [line(x - 18, top, x + 18, top), hatch(x - 18, top - 7, 36, 7)]
    ps.append(text(x + 10, bot + 34, label, "middle", "s"))
    return "\n".join(ps)


FIGURES["les-column-k.svg"] = svg(560, 290,
    column(60, 50, 220, "pp", "pinned–pinned"), text(70, 272, "K = 1.0", "middle", "s"),
    column(200, 50, 220, "ff", "fixed–fixed"), text(210, 272, "K = 0.5 (0.65)", "middle", "s"),
    column(340, 50, 220, "fp", "fixed–pinned"), text(350, 272, "K = 0.7 (0.80)", "middle", "s"),
    column(470, 50, 220, "fr", "fixed–free"), text(480, 272, "K = 2.0 (2.1)", "middle", "s"),
    text(280, 22, "theoretical K (Handbook recommended design value)", "middle", "s"))

# ---------------------------------------------------------------------
# Part 6: Mohr's circle
# ---------------------------------------------------------------------

sxx, syy, txy = 80, -20, 30
c = (sxx + syy) / 2
R = math.hypot((sxx - syy) / 2, txy)
k = 2.2  # px per MPa
ox, oy = 150, 170  # σ = 0, τ = 0
X = lambda s_: ox + k * s_
Y = lambda t_: oy - k * t_  # τ_cw plotted UP (Handbook convention); ccw shear is negative
parts = [
    arrow(X(-45), oy, X(110), oy, 1.2), text(X(110) + 6, oy + 4, "σ", "start", "i"),
    arrow(ox, oy + 90, ox, oy - 100, 1.2), text(ox + 6, oy - 92, "τ, clockwise up", "start", "s"),
    circle(X(c), oy, R * k, "none"),
    line(X(sxx), Y(-txy), X(syy), Y(txy), "thin"),
    dot(X(sxx), Y(-txy)), text(X(sxx) + 8, Y(-txy) + 16, "x: (80, 30 ccw)", "start", "s"),
    dot(X(syy), Y(txy)), text(X(syy) - 8, Y(txy) - 8, "y: (−20, 30 cw)", "end", "s"),
    dot(X(c), oy, 3), text(X(c), oy + 18, "C = 30", "middle", "s"),
    dot(X(c + R), oy), text(X(c + R) + 4, oy + 18, "σ₁ = 88.3", "start", "s"),
    dot(X(c - R), oy), text(X(c - R) - 4, oy + 18, "σ₂ = −28.3", "end", "s"),
    dot(X(c), oy - R * k), text(X(c) + 8, oy - R * k - 6, "τ_max = R = 58.3", "start", "s"),
    line(X(c), oy, X(c), oy - R * k, "dash"),
    text(X(c) + 40, oy + 30, "2θp = 31°", "start", "s"),
    f'<path d="M {X(c) + 34} {oy} A 34 34 0 0 1 {X(c) + 34 * math.cos(math.atan2(txy, (sxx - syy) / 2)):.1f} {oy + 34 * math.sin(math.atan2(txy, (sxx - syy) / 2)):.1f}" class="thin" style="fill:none"/>',
    text(X(-45), 24, "stresses in MPa", "start", "s"),
]
FIGURES["les-mohr-circle.svg"] = svg(470, 300, *parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
