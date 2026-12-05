"""Diagrams for Dynamics lesson parts 3-4 (content/lessons/05-3, 05-4).

    python question_bank/sources/build_dyn_lesson_figures_b.py
"""

import math
from pathlib import Path

from svg import STEEL, arrow, hatch, line, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "dyn"
FIGURES = {}


def circle(cx, cy, r, color="#fff", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def dot(x, y, r=3.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111"/>'


# ---------------------------------------------------------------------
# Part 3: force and acceleration
# ---------------------------------------------------------------------

# 1. Block on a table connected over a pulley to a hanging block.
ty = 120                      # table top
tx2 = 300                     # table edge
pr = 16                       # pulley radius
px, py = tx2 + pr, ty - pr    # pulley center, cord leaves the top at height ty - 2pr... keep cord level with block mid
ax1, aw, ah = 110, 90, 50     # block A
cord_y = ty - ah / 2
px, py = tx2 + 6, cord_y + pr
bx = px + pr                  # hanging cord x
FIGURES["les-force-pulley.svg"] = svg(
    470, 330,
    rect(40, ty, tx2 - 40, 14, STEEL), line(60, ty + 14, 60, 300), line(tx2 - 20, ty + 14, tx2 - 20, 300),
    hatch(30, 300, 300, 8), line(30, 300, 330, 300),
    rect(ax1, ty - ah, aw, ah, "#fff"), text(ax1 + aw / 2, ty - ah / 2 + 5, "A (10 kg)"),
    line(ax1 + aw, cord_y, px, cord_y),
    circle(px, py, pr), dot(px, py, 2.5), line(px, py, tx2 - 4, ty + 8, "thin"),
    line(bx, py, bx, 210),
    rect(bx - 32, 210, 64, 46, "#fff"), text(bx, 238, "B (5 kg)"),
    arrow(ax1 + 10, ty - ah - 16, ax1 + 70, ty - ah - 16), text(ax1 + 40, ty - ah - 24, "a"),
    arrow(bx + 52, 214, bx + 52, 256), text(bx + 60, 240, "a", "start"),
    text(ax1 + aw + 52, cord_y - 8, "T"), text(bx + 8, 180, "T", "start"),
    text(170, ty + 40, "frictionless", cls="s"),
)

# 2. Banked curve, cross-section: weight, normal force, acceleration toward the center.
th = math.radians(15)
x0, y0, L = 70, 250, 330
x1, y1 = x0 + L * math.cos(th), y0 - L * math.sin(th)
ux, uy = math.cos(th), -math.sin(th)
nx, ny = -math.sin(th), -math.cos(th)      # outward normal (up-left)
cx0 = x0 + 0.5 * L * ux
cy0 = y0 + 0.5 * L * uy
w, h = 90, 44
car = [(cx0 - w / 2 * ux, cy0 - w / 2 * uy), (cx0 + w / 2 * ux, cy0 + w / 2 * uy),
       (cx0 + w / 2 * ux + h * nx, cy0 + w / 2 * uy + h * ny), (cx0 - w / 2 * ux + h * nx, cy0 - w / 2 * uy + h * ny)]
gx, gy = cx0 + h / 2 * nx, cy0 + h / 2 * ny
FIGURES["les-force-banked.svg"] = svg(
    480, 300,
    poly([(x0, y0), (x1, y0), (x1, y1)], "#f3f3f3"), hatch(x0, y0, x1 - x0, 8),
    poly(car, STEEL), dot(gx, gy),
    arrow(gx, gy, gx, gy + 52), text(gx + 8, gy + 50, "W = mg", "start"),
    arrow(gx, gy, gx + 95 * nx, gy + 95 * ny), text(gx + 95 * nx - 6, gy + 95 * ny - 4, "N", "end"),
    arrow(gx + 55, gy - 118, gx - 55, gy - 118), text(gx, gy - 128, "aₙ = v²/ρ, toward the center of the curve", "middle", "s"),
    text(x0 + 70, y0 - 8, "θ", "start", "i"),
    text(x1 - 6, y0 - 12, "outside of curve", "end", "s"),
)

# 3. Drum on a fixed axle with a hanging mass.
ox, oy, r = 170, 110, 60
FIGURES["les-force-drum.svg"] = svg(
    380, 320,
    hatch(ox - 50, 20, 100, 10), line(ox - 50, 30, ox + 50, 30),
    line(ox - 18, 30, ox, oy, "thin"), line(ox + 18, 30, ox, oy, "thin"),
    circle(ox, oy, r, STEEL), circle(ox, oy, 5), text(ox + 12, oy - 8, "O", "start"),
    line(ox, oy, ox - r * math.cos(math.radians(35)), oy + r * math.sin(math.radians(35)), "thin"),
    text(ox - 36, oy + 4, "r", "middle", "i"),
    line(ox + r, oy, ox + r, 230),
    rect(ox + r - 30, 230, 60, 46, "#fff"), text(ox + r, 258, "m"),
    arrow(ox + r + 46, 236, ox + r + 46, 276), text(ox + r + 54, 260, "a = rα", "start"),
    text(ox + r + 8, 190, "T", "start"),
    f'<path d="M {ox - 20} {oy + r + 12} A {r + 14} {r + 14} 0 0 1 {ox - r - 12} {oy + 14}" class="thin" style="fill:none" marker-end="url(#a)"/>',
    text(ox - r - 14, oy + r - 2, "α", "end"),
    text(ox - 60, oy + 112, "solid disk: I = ½MR²", "middle", "s"),
)

# ---------------------------------------------------------------------
# Part 4: work-energy and impulse-momentum
# ---------------------------------------------------------------------

# 4. Package dropped onto a spring.
gx0, base = 80, 290
sx = 200
coils = []
top = 200
n = 8
for k in range(n):
    y_a = base - k * (base - top) / n
    y_b = base - (k + 0.5) * (base - top) / n
    coils.append(line(sx - 22 if k % 2 == 0 else sx + 22, y_a, sx + 22 if k % 2 == 0 else sx - 22, y_b, "thin"))
    coils.append(line(sx + 22 if k % 2 == 0 else sx - 22, y_b, sx - 22 if k % 2 == 0 else sx + 22, y_a - (base - top) / n, "thin"))
FIGURES["les-energy-spring.svg"] = svg(
    420, 320,
    hatch(gx0, base, 240, 8), line(gx0, base, gx0 + 240, base),
    *coils, rect(sx - 34, top - 6, 68, 6, STEEL),
    rect(sx - 30, 70, 60, 40, "#fff"), text(sx, 95, "10 lb"),
    line(sx + 40, 110, sx + 110, 110, "dim"), line(sx + 40, top - 6, sx + 110, top - 6, "dim"),
    vdim(sx + 100, 110, top - 6, "h = 2 ft"),
    text(sx - 50, top + 50, "k = 60 lb/in", "end", "s"),
    arrow(sx - 50, 70, sx - 50, 120), text(sx - 58, 98, "v₁ = 0", "end", "s"),
)

# 5. Plastic collision of two cars, before and after.
def car(x, y, w, label):
    return "\n".join([rect(x, y, w, 34, STEEL), circle(x + 14, y + 40, 8), circle(x + w - 14, y + 40, 8),
                      text(x + w / 2, y + 22, label, cls="s")])


FIGURES["les-impulse-collision.svg"] = svg(
    520, 270,
    text(20, 30, "Before", "start"), line(20, 102, 500, 102, "thin"),
    car(60, 50, 110, "A: 2,000 kg"), arrow(178, 66, 238, 66), text(208, 58, "15 m/s"),
    car(330, 50, 90, "B: 1,000 kg"), text(375, 40, "at rest", cls="s"),
    text(20, 150, "After (they stick together)", "start"), line(20, 222, 500, 222, "thin"),
    car(200, 170, 110, "A"), car(310, 170, 90, "B"), arrow(410, 186, 470, 186), text(440, 178, "v′ = ?"),
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
