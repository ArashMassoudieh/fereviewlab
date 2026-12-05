"""Diagrams for Mathematics and Statistics lessons, parts 4-6
(content/lessons/01-4..6-*.md).

    python question_bank/sources/build_mth_lesson_figures_b.py
"""

import math
from pathlib import Path

from svg import arrow, line, path, poly, text, svg

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "mth"
FIGURES = {}
SHADE = "#d6e6f5"
DARK = "#7fa7d1"


def polyline(points, cls="o"):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" class="{cls}"/>'


def dot(x, y, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#111"/>'


def bold(x, y, s, anchor="middle", italic=False):
    style = "font-weight:bold" + (";font-style:italic" if italic else "")
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{style}">{s}</text>'


# ---------------------------------------------------------------------
# Dot product (projection) and cross product (parallelogram area)
# ---------------------------------------------------------------------
ox, oy = 50, 220
ax, ay = 170, 80     # tip of A
bx, by = 260, 190    # tip of B
ux, uy = bx - ox, by - oy
t = ((ax - ox) * ux + (ay - oy) * uy) / (ux * ux + uy * uy)
px, py = ox + t * ux, oy + t * uy  # foot of the perpendicular from A onto B
ang_a = math.atan2(-(ay - oy), ax - ox)
ang_b = math.atan2(-(by - oy), bx - ox)
r = 40
arc = (f"M{ox + r * math.cos(ang_b):.1f},{oy - r * math.sin(ang_b):.1f} "
       f"A{r},{r} 0 0,0 {ox + r * math.cos(ang_a):.1f},{oy - r * math.sin(ang_a):.1f}")
# right panel: parallelogram in a tilted plane, A x B pointing up
qx, qy = 380, 220
a2 = (qx + 130, qy - 10)
b2 = (qx + 60, qy - 60)
FIGURES["les-vector-dot-cross.svg"] = svg(
    600, 270,
    text(150, 24, "Dot product: projection", cls="s"),
    arrow(ox, oy, ax, ay, 2), arrow(ox, oy, bx, by, 2), bold(ax - 6, ay - 8, "A", "end", True), bold(bx + 8, by + 4, "B", "start", True),
    line(ax, ay, px, py, "dash"),
    f'<line x1="{ox}" y1="{oy + 14}" x2="{px:.1f}" y2="{py + 14:.1f}" stroke="#2a6db0" stroke-width="3"/>',
    text((ox + px) / 2 + 20, (oy + py) / 2 + 40, "Projection of A on B = |A| cos θ", cls="s"),
    path(arc, "thin"), text(ox + 52, oy - 22, "θ", "start", "i"),
    line(330, 30, 330, 250, "dash"),
    text(470, 24, "Cross product: area", cls="s"),
    poly([(qx, qy), a2, (a2[0] + b2[0] - qx, a2[1] + b2[1] - qy), b2], SHADE, "thin"),
    arrow(qx, qy, *a2, 2), arrow(qx, qy, *b2, 2),
    bold(a2[0] + 8, a2[1] + 6, "A", "start", True), bold(b2[0] - 8, b2[1] - 2, "B", "end", True),
    arrow(qx, qy, qx, qy - 160, 2), bold(qx + 8, qy - 145, "A × B", "start", True),
    text(470, 258, "Area = |A × B| = |A||B| sin θ", cls="s"),
)

# ---------------------------------------------------------------------
# Moment of a force as r x F
# ---------------------------------------------------------------------
O = (90, 210)
P = (300, 130)
F_end = (300, 40)
# perpendicular distance from O to the line of action through P along F
fx, fy = F_end[0] - P[0], F_end[1] - P[1]
s = ((O[0] - P[0]) * fx + (O[1] - P[1]) * fy) / (fx * fx + fy * fy)
foot = (P[0] + s * fx, P[1] + s * fy)
FIGURES["les-moment-cross.svg"] = svg(
    480, 270,
    line(foot[0] - 0.4 * fx, foot[1] - 0.4 * fy, F_end[0] + 0.25 * fx, F_end[1] + 0.25 * fy, "dash"),
    text(F_end[0] + 10, F_end[1] + 0.25 * fy + 6, "line of action of F", "start", "s"),
    arrow(*O, P[0] - 3, P[1] + 1, 2), bold((O[0] + P[0]) / 2 + 4, (O[1] + P[1]) / 2 + 22, "r", "middle", True),
    arrow(*P, *F_end, 2.4), bold(F_end[0] + 10, F_end[1] + 4, "F", "start", True),
    f'<line x1="{O[0]}" y1="{O[1] + 36}" x2="{foot[0]}" y2="{foot[1] + 36}" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>',
    line(O[0], O[1] + 8, O[0], O[1] + 42, "dim"), line(foot[0], foot[1] + 4, foot[0], foot[1] + 42, "dim"),
    text((O[0] + foot[0]) / 2, O[1] + 30, "d", "middle", "i"),
    dot(*O), dot(*P, 3), text(O[0] - 8, O[1] - 7, "O", "end"), text(P[0] + 10, P[1] + 16, "P", "start"),
    f'<path d="M{O[0] + 26},{O[1] + 15} A30,30 0 1,0 {O[0] - 26},{O[1] + 15}" fill="none" stroke="#111" stroke-width="1.2" marker-end="url(#a)"/>',
    '<text x="40" y="34" text-anchor="start">M<tspan dy="5" font-size="11">O</tspan><tspan dy="-5"> = r × F</tspan></text>',
    '<text x="40" y="56" text-anchor="start" class="s">|M<tspan dy="4" font-size="10">O</tspan><tspan dy="-4">| = F d (counterclockwise here)</tspan></text>',
)

# ---------------------------------------------------------------------
# Binomial distribution, n = 10, p = 0.05
# ---------------------------------------------------------------------
probs = [math.comb(10, k) * 0.05 ** k * 0.95 ** (10 - k) for k in range(5)]
x0, y0, h = 80, 220, 170
bars = []
for k, pk in enumerate(probs):
    bh = pk / 0.6 * h
    cx = x0 + 30 + k * 70
    color = DARK if k == 2 else SHADE
    bars.append(f'<rect x="{cx - 22}" y="{y0 - bh:.1f}" width="44" height="{bh:.1f}" style="fill:{color};stroke:#111;stroke-width:1"/>')
    bars.append(text(cx, y0 - bh - 6, f"{pk:.3f}", cls="s"))
    bars.append(text(cx, y0 + 18, str(k), cls="s"))
FIGURES["les-binomial-bars.svg"] = svg(
    460, 265,
    arrow(x0, y0, x0 + 360, y0, 1.2), arrow(x0, y0, x0, y0 - h - 20, 1.2),
    *bars,
    *[f'<line x1="{x0 - 5}" y1="{y0 - v / 0.6 * h:.1f}" x2="{x0}" y2="{y0 - v / 0.6 * h:.1f}" class="thin"/>' for v in (0.2, 0.4, 0.6)],
    *[text(x0 - 9, y0 - v / 0.6 * h + 4, f"{v:.1f}", "end", "s") for v in (0.2, 0.4, 0.6)],
    text(x0 + 180, y0 + 42, "Number defective in a sample of 10, x", cls="s"),
    f'<text x="{x0 - 46}" y="{y0 - h / 2}" text-anchor="middle" class="s" transform="rotate(-90 {x0 - 46} {y0 - h / 2})">P(x)</text>',
    text(x0 + 330, 40, "n = 10, p = 0.05", "end", "s"),
    text(x0 + 330, 58, "P(2) = 0.0746 (shaded)", "end", "s"),
    left=10,
)


# ---------------------------------------------------------------------
# Normal curves
# ---------------------------------------------------------------------
def normal_points(x0, y0, w, peak, lo, hi, mu, sd, n=160):
    pts = []
    for i in range(n + 1):
        v = lo + (hi - lo) * i / n
        pdf = math.exp(-0.5 * ((v - mu) / sd) ** 2)
        pts.append((x0 + (v - lo) / (hi - lo) * w, y0 - peak * pdf))
    return pts


mu, sd = 35.0, 3.5
lo, hi = mu - 3.6 * sd, mu + 3.6 * sd
x0, y0, w, peak = 40, 200, 480, 150
X = lambda v: x0 + (v - lo) / (hi - lo) * w
curve = normal_points(x0, y0, w, peak, lo, hi, mu, sd)
tail = [p for p in curve if p[0] <= X(30)]
FIGURES["les-normal-curve.svg"] = svg(
    560, 270,
    poly(tail + [(X(30), y0), (x0, y0)], SHADE, "thin"),
    polyline(curve), arrow(x0, y0, x0 + w + 14, y0, 1.2),
    line(X(mu), y0, X(mu), y0 - peak, "dash"), line(X(30), y0, X(30), y0 - peak * math.exp(-0.5 * (5 / 3.5) ** 2) - 30, "thin"),
    *[line(X(v), y0, X(v), y0 + 5, "thin") for v in (mu - 2 * sd, 30, mu, mu + 2 * sd)],
    text(X(mu), y0 + 20, "μ = 35", cls="s"), text(X(30), y0 + 20, "30", cls="s"),
    text(X(mu - 2 * sd), y0 + 20, "28", cls="s"), text(X(mu + 2 * sd), y0 + 20, "42", cls="s"),
    text(X(mu), y0 + 38, "z = 0", cls="s"), text(X(30), y0 + 38, "z = −1.43", cls="s"),
    text(X(30) - 8, y0 - 70, "F(−1.43) = 0.0764", "end", "s"),
    arrow(X(30) - 60, y0 - 62, X(30) - 20, y0 - 14, 1),
    text(X(mu) + 60, y0 - 120, "σ = 3.5 MPa", "start", "s"),
    text(x0 + w / 2, y0 + 60, "Concrete strength, x (MPa)", cls="s"),
)

x0, y0, w, peak = 30, 230, 500, 150
lo, hi = -3.6, 3.6
Z = lambda v: x0 + (v - lo) / (hi - lo) * w
curve = normal_points(x0, y0, w, peak, lo, hi, 0, 1)
band1 = [p for p in curve if Z(-1) <= p[0] <= Z(1)]
FIGURES["les-normal-rule.svg"] = svg(
    560, 290,
    poly([(Z(-1), y0)] + band1 + [(Z(1), y0)], SHADE, "thin"),
    polyline(curve), arrow(x0, y0, x0 + w + 14, y0, 1.2),
    *[line(Z(v), y0, Z(v), y0 + 5, "thin") for v in range(-3, 4)],
    *[text(Z(v), y0 + 20, lab, cls="s") for v, lab in zip(range(-3, 4), ["μ − 3σ", "μ − 2σ", "μ − σ", "μ", "μ + σ", "μ + 2σ", "μ + 3σ"])],
    f'<line x1="{Z(-1):.1f}" y1="{y0 - 40}" x2="{Z(1):.1f}" y2="{y0 - 40}" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>',
    f'<line x1="{Z(-2):.1f}" y1="{y0 - 175}" x2="{Z(2):.1f}" y2="{y0 - 175}" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>',
    f'<line x1="{Z(-3):.1f}" y1="{y0 - 205}" x2="{Z(3):.1f}" y2="{y0 - 205}" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>',
    line(Z(-2), y0, Z(-2), y0 - 178, "dash"), line(Z(2), y0, Z(2), y0 - 178, "dash"),
    line(Z(-3), y0, Z(-3), y0 - 208, "dash"), line(Z(3), y0, Z(3), y0 - 208, "dash"),
    text(Z(0), y0 - 48, "68%", cls="s"),
    text(Z(0), y0 - 180, "95%", cls="s"), text(Z(0), y0 - 210, "99.7%", cls="s"),
)

# ---------------------------------------------------------------------
# Regression: beam load test
# ---------------------------------------------------------------------
xs = [10, 20, 30, 40, 50]
ys = [1.2, 2.3, 3.5, 4.4, 5.8]
b, a = 0.113, 0.05
x0, y0 = 80, 230
SX, SY = 7.0, 32.0  # px per kN, px per mm
P = lambda x, y: (x0 + x * SX, y0 - y * SY)
pts = [P(x, y) for x, y in zip(xs, ys)]
l1, l2 = P(0, a), P(56, a + b * 56)
fit4 = P(40, a + b * 40)
FIGURES["les-regression-scatter.svg"] = svg(
    600, 290,
    arrow(x0, y0, x0 + 420, y0, 1.2), arrow(x0, y0, x0, y0 - 215, 1.2),
    *[line(P(v, 0)[0], y0, P(v, 0)[0], y0 + 5, "thin") for v in (10, 20, 30, 40, 50)],
    *[text(P(v, 0)[0], y0 + 20, str(v), cls="s") for v in (10, 20, 30, 40, 50)],
    *[line(x0 - 5, P(0, v)[1], x0, P(0, v)[1], "thin") for v in (2, 4, 6)],
    *[text(x0 - 9, P(0, v)[1] + 4, str(v), "end", "s") for v in (2, 4, 6)],
    line(*l1, *l2), *[dot(x, y) for x, y in pts],
    f'<line x1="{pts[3][0]:.1f}" y1="{pts[3][1]:.1f}" x2="{fit4[0]:.1f}" y2="{fit4[1]:.1f}" stroke="#c0392b" stroke-width="3"/>',
    arrow(pts[3][0] + 70, pts[3][1] + 40, pts[3][0] + 6, pts[3][1] + 6, 1),
    text(pts[3][0] + 74, pts[3][1] + 46, "residual e₄ = −0.17 mm", "start", "s"),
    text(l2[0] - 4, l2[1] - 10, "ŷ = 0.05 + 0.113x", "end", "s"),
    text(P(15, 0)[0], 40, "r = 0.998,  R² = 0.997", "start", "s"),
    text(x0 + 210, y0 + 42, "Load, x (kN)", cls="s"),
    f'<text x="{x0 - 44}" y="{y0 - 100}" text-anchor="middle" class="s" transform="rotate(-90 {x0 - 44} {y0 - 100})">Deflection, y (mm)</text>',
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
