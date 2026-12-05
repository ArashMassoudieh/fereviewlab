"""Diagrams for Statics lesson parts 4-6 (content/lessons/04-4, 04-5, 04-6).

    python question_bank/sources/build_stat_lesson_figures_b.py
"""

import math
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "stat"
FIGURES = {}


def pin(x, y, r=4.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#111" stroke-width="1.5"/>'


def ground_pin(x, y):
    """Pin support: triangle under the point, hatched ground below."""
    return "\n".join([
        poly([(x, y), (x - 12, y + 18), (x + 12, y + 18)], "#fff"),
        line(x - 20, y + 18, x + 20, y + 18),
        hatch(x - 20, y + 18, 40, 8),
        pin(x, y),
    ])


def dot(x, y, r=3.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111"/>'


# ---------------------------------------------------------------------
# Part 4: frames, machines, cables
# ---------------------------------------------------------------------

# 1. Beam ABD pinned to a wall at A, strut BC from the wall; 6 kN at D.
s = 80  # px per m
wx = 60                 # wall face
ay = 100
bx, dx = wx + 2 * s, wx + 4 * s
cy = ay + 1.5 * s
FIGURES["les-frame-strut.svg"] = svg(
    470, 300,
    hatch(wx - 18, ay - 40, 18, 200), line(wx, ay - 40, wx, ay + 160),
    rect(wx, ay - 6, dx - wx + 6, 12, STEEL),
    f'<line x1="{wx}" y1="{cy}" x2="{bx}" y2="{ay}" stroke="#d9d9d9" stroke-width="8" stroke-linecap="round"/>',
    line(wx, cy, bx, ay),
    pin(wx, ay), pin(wx, cy), pin(bx, ay),
    text(wx + 10, ay - 12, "A", "start"), text(wx + 12, cy + 20, "C", "start"), text(bx, ay - 14, "B"),
    text(dx + 10, ay + 5, "D", "start"),
    arrow(dx, ay - 74, dx, ay - 9), text(dx - 8, ay - 56, "6 kN", "end"),
    hdim(cy + 46, wx, bx, "2 m", below=True, ext=ay + 8),
    hdim(cy + 46, bx, dx, "2 m", below=True),
    line(dx, ay + 8, dx, cy + 51, "dim"),
    vdim(wx - 34, ay, cy, "1.5 m", side="left"),
    text(wx + 66, ay + 52, "strut BC", cls="s"),
    left=40,
)

# 2. A-frame: A and B pinned to the ground, members AC and BC pinned at C; 900 lb at D (middle of AC).
s = 52  # px per ft
X = lambda x: 70 + x * s
Y = lambda y: 250 - y * s
FIGURES["les-frame-aframe.svg"] = svg(
    480, 340,
    f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(3)}" y2="{Y(4)}" stroke="#e4e4e4" stroke-width="12" stroke-linecap="round"/>',
    f'<line x1="{X(6)}" y1="{Y(0)}" x2="{X(3)}" y2="{Y(4)}" stroke="#e4e4e4" stroke-width="12" stroke-linecap="round"/>',
    line(X(0), Y(0), X(3), Y(4)), line(X(6), Y(0), X(3), Y(4)),
    ground_pin(X(0), Y(0)), ground_pin(X(6), Y(0)), pin(X(3), Y(4)),
    dot(X(1.5), Y(2)),
    arrow(X(1.5), Y(2) - 70, X(1.5), Y(2) - 6), text(X(1.5) - 8, Y(2) - 52, "900 lb", "end"),
    text(X(0) - 16, Y(0) + 4, "A", "end"), text(X(6) + 16, Y(0) + 4, "B", "start"),
    text(X(3), Y(4) - 12, "C"), text(X(1.5) + 10, Y(2) + 12, "D", "start"),
    line(X(0), Y(0) + 30, X(0), Y(0) + 54, "dim"), line(X(3), Y(0) + 30, X(3), Y(0) + 54, "dim"),
    line(X(6), Y(0) + 30, X(6), Y(0) + 54, "dim"),
    hdim(Y(0) + 48, X(0), X(3), "3 ft", below=True),
    hdim(Y(0) + 48, X(3), X(6), "3 ft", below=True),
    line(X(3) + 8, Y(4), X(6) + 56, Y(4), "dim"), line(X(6) + 26, Y(0), X(6) + 56, Y(0), "dim"),
    vdim(X(6) + 50, Y(4), Y(0), "4 ft"),
)

# 3. Pliers: two members crossing at pin O; hand forces at the handles, jaw forces on the object.
ox, oy = 170, 100
jt = ox - 72      # jaw tips
oc = ox - 60      # object centre, a = 30 mm from O
FIGURES["les-frame-pliers.svg"] = svg(
    520, 210,
    path(f"M{jt},{oy - 12} L{ox},{oy} L{ox + 270},{oy + 40}", "o"),
    path(f"M{jt},{oy + 12} L{ox},{oy} L{ox + 270},{oy - 40}", "o"),
    rect(oc - 8, oy - 6, 16, 12, "#dfe8f1", "thin"),
    pin(ox, oy),
    text(ox, oy - 14, "O"),
    arrow(ox + 270, oy - 88, ox + 270, oy - 46), text(ox + 278, oy - 70, "P", "start", "i"),
    arrow(ox + 270, oy + 88, ox + 270, oy + 46), text(ox + 278, oy + 78, "P", "start", "i"),
    text(oc - 14, oy + 4, "object", "end", "s"),
    line(oc, oy + 10, oc, oy + 66, "dim"), line(ox, oy + 8, ox, oy + 66, "dim"),
    line(ox + 270, oy + 92, ox + 270, oy + 66, "dim"),
    hdim(oy + 60, oc, ox, "a = 30 mm", below=True),
    hdim(oy + 60, ox, ox + 270, "b = 90 mm", below=True),
    text(ox + 120, 24, "Jaw force = P(b/a)", cls="s"),
)

# 4. Cable with two concentrated loads; supports at the same level 12 m apart.
s = 34
X = lambda x: 50 + x * s
Y = lambda y: 60 - y * s
yC = -1.6923
pts = [(0, 0), (4, -2), (8, yC), (12, 0)]
FIGURES["les-frame-cable.svg"] = svg(
    520, 270,
    hatch(X(0) - 30, Y(0) - 26, 30, 32), hatch(X(12), Y(0) - 26, 30, 32),
    path("M" + " L".join(f"{X(x)},{Y(y)}" for x, y in pts)),
    pin(X(0), Y(0)), pin(X(12), Y(0)), dot(X(4), Y(-2)), dot(X(8), Y(yC)),
    line(X(0), Y(0), X(12), Y(0), "dash"),
    text(X(0) - 6, Y(0) + 22, "A", "end"), text(X(12) + 6, Y(0) + 22, "D", "start"),
    text(X(4) - 8, Y(-2) + 18, "B", "end"), text(X(8) + 10, Y(yC) + 16, "C", "start"),
    arrow(X(4), Y(-2) + 4, X(4), Y(-2) + 50), text(X(4), Y(-2) + 66, "10 kN"),
    arrow(X(8), Y(yC) + 4, X(8), Y(yC) + 50), text(X(8), Y(yC) + 66, "6 kN"),
    vdim(X(4) + 14, Y(0), Y(-2), "2 m"),
    vdim(X(8) - 14, Y(0), Y(yC), "yC = ?", side="left"),
    hdim(Y(-2) + 100, X(0), X(4), "4 m", below=True),
    hdim(Y(-2) + 100, X(4), X(8), "4 m", below=True),
    hdim(Y(-2) + 100, X(8), X(12), "4 m", below=True),
)

# ---------------------------------------------------------------------
# Part 5: centroids and moments of inertia
# ---------------------------------------------------------------------

# 5. T-section: flange 200 x 20 mm, web 20 x 180 mm; centroid 142.6 mm above the base.
k = 1.05
x0, base = 120, 250
X = lambda x: x0 + x * k  # x measured from the left edge of the flange
Y = lambda y: base - y * k
yb = 142.63
FIGURES["les-centroid-tee.svg"] = svg(
    500, 300,
    rect(X(0), Y(200), 200 * k, 20 * k, STEEL), rect(X(90), Y(180), 20 * k, 180 * k, STEEL),
    line(X(-30), Y(yb), X(240), Y(yb), "dash"),
    text(X(242), Y(yb) + 4, "centroidal axis", "start", "s"),
    dot(X(100), Y(yb)),
    hdim(Y(200) - 16, X(0), X(200), "200 mm", ext=Y(200) - 4),
    vdim(X(200) + 22, Y(200), Y(180), "20 mm", ext=X(200) + 4),
    vdim(X(-40), Y(yb), Y(0), "ȳ = 142.6 mm", side="left", ext=X(88)),
    line(X(80), Y(0), X(120), Y(0), "thin"),
    hdim(Y(0) + 22, X(90), X(110), "", below=True, ext=Y(0) + 4),
    text(X(124), Y(0) + 26, "20 mm", "start", "s"),
    vdim(X(150), Y(180), Y(0), "180 mm", ext=X(112)),
    text(X(10), Y(190) + 5, "1", "start", "s"), text(X(100), Y(100), "2", cls="s"),
    left=60,
)

# 6. Plate 6 in x 4 in with a 2-in-diameter hole centred at (4.5, 2).
s = 52
X = lambda x: 70 + x * s
Y = lambda y: 260 - y * s
FIGURES["les-centroid-hole.svg"] = svg(
    470, 320,
    rect(X(0), Y(4), 6 * s, 4 * s, STEEL),
    f'<circle cx="{X(4.5)}" cy="{Y(2)}" r="{s}" fill="#fff" stroke="#111" stroke-width="1.6"/>',
    dot(X(4.5), Y(2), 2.5),
    arrow(X(0), Y(0), X(0), Y(4) - 30, 1.1), text(X(0) - 8, Y(4) - 24, "y", "end", "i"),
    arrow(X(0), Y(0), X(6) + 34, Y(0), 1.1), text(X(6) + 38, Y(0) + 5, "x", "start", "i"),
    text(X(0) - 8, Y(0) + 16, "O", "end"),
    hdim(Y(0) + 34, X(0), X(6), "6 in", below=True),
    vdim(X(6) + 24, Y(4), Y(0), "4 in"),
    hdim(Y(2), X(0), X(4.5) - s * 0.0, "", ext=None),
    text(X(2.2), Y(2) - 8, "4.5 in", cls="s"),
    text(X(4.5), Y(2) + s + 20, "hole, d = 2 in", cls="s"),
)

# 7. Triangle: base axis, centroidal axis and apex axis, with the transfer distances.
s = 22
bx0, by = 90, 250
h, b = 9, 6
apex = (bx0 + b * s / 2, by - h * s)
yc = by - h * s / 3
FIGURES["les-inertia-parallel.svg"] = svg(
    500, 310,
    poly([(bx0, by), (bx0 + b * s, by), apex], STEEL),
    line(bx0 - 30, by, bx0 + b * s + 60, by, "dash"), text(bx0 + b * s + 64, by + 4, "base axis", "start", "s"),
    line(bx0 - 30, yc, bx0 + b * s + 60, yc, "dash"), text(bx0 + b * s + 64, yc + 4, "centroidal axis, I = bh³/36", "start", "s"),
    line(bx0 - 30, apex[1], bx0 + b * s + 60, apex[1], "dash"), text(bx0 + b * s + 64, apex[1] + 4, "axis through apex", "start", "s"),
    dot(apex[0], yc),
    vdim(bx0 - 14, yc, by, "h/3 = 3 in", side="left"),
    vdim(bx0 - 14, apex[1], yc, "2h/3 = 6 in", side="left"),
    text(bx0 + b * s + 64, by + 20, "I = bh³/12", "start", "s"),
    hdim(by + 26, bx0, bx0 + b * s, "b = 6 in", below=True),
    left=10,
)

# ---------------------------------------------------------------------
# Part 6: friction
# ---------------------------------------------------------------------

# 8. Block on a 25° incline with W, N, F and the holding force P.
th = math.radians(25)
x0, y0, L = 50, 260, 400
c, sn = math.cos(th), math.sin(th)
top = (x0 + L * c, y0 - L * sn)
u = (c, -sn)        # up the slope
n = (sn, c)         # outward normal is (-sn, -c) in screen coordinates
nn = (-sn, -c)
d0 = 190            # block position along the slope
bw, bh = 80, 52
p0 = (x0 + d0 * u[0], y0 + d0 * u[1])
corners = [p0, (p0[0] + bw * u[0], p0[1] + bw * u[1]),
           (p0[0] + bw * u[0] + bh * nn[0], p0[1] + bw * u[1] + bh * nn[1]),
           (p0[0] + bh * nn[0], p0[1] + bh * nn[1])]
cx = sum(p[0] for p in corners) / 4
cyy = sum(p[1] for p in corners) / 4
mid = (p0[0] + bw / 2 * u[0], p0[1] + bw / 2 * u[1])
FIGURES["les-friction-incline.svg"] = svg(
    500, 300,
    poly([(x0, y0), (top[0], y0), top], "#fff"), hatch(x0, y0, L * c, 8),
    poly(corners, STEEL),
    dot(cx, cyy),
    arrow(cx, cyy, cx, cyy + 80), text(cx + 8, cyy + 76, "W", "start", "i"),
    arrow(mid[0], mid[1], mid[0] + 70 * nn[0], mid[1] + 70 * nn[1]),
    text(mid[0] + 78 * nn[0] - 8, mid[1] + 78 * nn[1], "N", "end", "i"),
    arrow(corners[1][0] + 4 * u[0], corners[1][1] + 4 * u[1] + 0, corners[1][0] + 60 * u[0], corners[1][1] + 60 * u[1]),
    text(corners[1][0] + 66 * u[0], corners[1][1] + 66 * u[1] + 16, "F", "start", "i"),
    arrow(p0[0] + bh / 2 * nn[0] - 80 * u[0], p0[1] + bh / 2 * nn[1] - 80 * u[1],
          p0[0] + bh / 2 * nn[0] - 4 * u[0], p0[1] + bh / 2 * nn[1] - 4 * u[1]),
    text(p0[0] + bh / 2 * nn[0] - 88 * u[0], p0[1] + bh / 2 * nn[1] - 88 * u[1] - 6, "P", "end", "i"),
    path(f"M{x0 + 60},{y0} A60,60 0 0,0 {x0 + 60 * c},{y0 - 60 * sn}", "thin"),
    text(x0 + 70, y0 - 10, "25°", "start", "s"),
)

# 9. Crate pushed sideways: sliding vs tipping about corner O.
s = 90
x0, y0 = 150, 270
bw, bh = 1.0 * s, 2.0 * s
FIGURES["les-friction-tipping.svg"] = svg(
    460, 330,
    line(40, y0, 420, y0), hatch(40, y0, 380, 8),
    rect(x0, y0 - bh, bw, bh, STEEL),
    dot(x0 + bw / 2, y0 - bh / 2),
    arrow(x0 + bw / 2, y0 - bh / 2, x0 + bw / 2, y0 - bh / 2 + 70), text(x0 + bw / 2 + 8, y0 - bh / 2 + 62, "W", "start", "i"),
    arrow(x0 - 80, y0 - 1.5 * s, x0 - 4, y0 - 1.5 * s), text(x0 - 84, y0 - 1.5 * s + 5, "P", "end", "i"),
    arrow(x0 + bw + 60, y0 - 12, x0 + bw + 4, y0 - 12), text(x0 + bw + 64, y0 - 8, "F", "start", "i"),
    arrow(x0 + bw, y0 + 60, x0 + bw, y0 + 12), text(x0 + bw + 8, y0 + 50, "N (at O when tipping)", "start", "s"),
    pin(x0 + bw, y0, 4), text(x0 + bw - 6, y0 - 8, "O", "end"),
    vdim(x0 - 34, y0 - 1.5 * s, y0, "h = 1.5 m", side="left"),
    vdim(x0 + bw + 30, y0 - bh, y0 - 24, "2 m"),
    hdim(y0 - bh - 16, x0, x0 + bw, "1 m"),
)

# 10. Wedge lifting a block that is held by a vertical (frictionless) guide.
x0, y0 = 60, 250
alpha = math.radians(10)
wl = 330                      # wedge length
wt = 14 + wl * math.tan(alpha)  # thick end on the left
wedge = [(x0 + 30, y0), (x0 + 30 + wl, y0), (x0 + 30 + wl, y0 - 14), (x0 + 30, y0 - wt)]
# block sits on the slope near the middle
bxl, bxr = x0 + 150, x0 + 250
slope_y = lambda x: y0 - 14 - (x0 + 30 + wl - x) * math.tan(alpha)
blk = [(bxl, slope_y(bxl)), (bxr, slope_y(bxr)), (bxr, slope_y(bxr) - 90), (bxl, slope_y(bxl) - 90)]
blk = [(bxl, slope_y(bxl)), (bxr, slope_y(bxr)), (bxr, 70), (bxl, 70)]
FIGURES["les-friction-wedge.svg"] = svg(
    500, 300,
    line(30, y0, 470, y0), hatch(30, y0, 440, 8),
    hatch(bxr + 1, 40, 12, slope_y(bxr) - 60), line(bxr + 1, 40, bxr + 1, slope_y(bxr) - 20),
    poly(blk, STEEL), poly(wedge, "#f2e2b0"),
    text((bxl + bxr) / 2, 120, "block", cls="s"),
    arrow((bxl + bxr) / 2, 10, (bxl + bxr) / 2, 66), text((bxl + bxr) / 2 + 8, 30, "W", "start", "i"),
    arrow(x0 - 40, y0 - 22, x0 + 26, y0 - 22), text(x0 - 44, y0 - 18, "P", "end", "i"),
    text(bxr + 24, 60, "guide", "start", "s"),
    text(x0 + 80, y0 - 12, "wedge", cls="s"),
    path(f"M{x0 + 30 + wl - 110},{y0 - 14} L{x0 + 30 + wl},{y0 - 14}", "dash"),
    text(x0 + 30 + wl - 50, y0 - 2, "10°", cls="s"),
)

# 11. Belt or rope on a drum: tight side T2, slack side T1, contact angle beta.
cx, cy, r = 220, 140, 70
FIGURES["les-friction-belt.svg"] = svg(
    460, 300,
    f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e4e4e4" stroke="#111" stroke-width="1.6"/>',
    pin(cx, cy),
    path(f"M{cx - r},{cy} A{r},{r} 0 0,1 {cx + r},{cy}", "o"),
    f'<path d="M{cx - r},{cy} A{r},{r} 0 0,1 {cx + r},{cy}" fill="none" stroke="#111" stroke-width="4"/>',
    line(cx - r, cy, cx - r, cy + 100, "o"), line(cx + r, cy, cx + r, cy + 100, "o"),
    arrow(cx - r, cy + 100, cx - r, cy + 140), text(cx - r - 8, cy + 132, "T₂ (tight)", "end"),
    arrow(cx + r, cy + 100, cx + r, cy + 140), text(cx + r + 8, cy + 132, "T₁ (slack)", "start"),
    path(f"M{cx - 40},{cy} A40,40 0 0,1 {cx + 40},{cy}", "dash"),
    text(cx, cy - 50, "β = 180°", cls="s"),
    text(cx, 24, "T₂ = T₁ e^(μβ), β in radians", cls="s"),
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
