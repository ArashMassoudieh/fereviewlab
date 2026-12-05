"""Diagrams for Dynamics lesson parts 1-2 (content/lessons/05-1, 05-2).

    python question_bank/sources/build_dyn_lesson_figures_a.py
"""

import math
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, poly, rect, svg, text

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "dyn"
FIGURES = {}
SHADE = "#d6e6f5"


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def polyline(points, cls="o"):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" class="{cls}" style="fill:none"/>'


def dashed_arrow(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#111" stroke-width="1.3" '
            f'stroke-dasharray="6 4" marker-end="url(#a)"/>')


# 1. v-t graph: area = displacement, slope = acceleration
x0, y0, sx, sy = 60, 220, 12, 7.5   # px per second, px per m/s
pts = [(x0, y0), (x0 + 10 * sx, y0 - 20 * sy), (x0 + 30 * sx, y0 - 20 * sy), (x0 + 35 * sx, y0)]
FIGURES["les-kin-vt.svg"] = svg(560, 270,
    poly(pts, SHADE, "thin"), polyline(pts),
    arrow(x0, y0, x0 + 38 * sx, y0, 1.2), arrow(x0, y0, x0, y0 - 24 * sy, 1.2),
    text(x0 + 38 * sx + 6, y0 + 4, "t (s)", "start", "s"), text(x0 - 8, y0 - 24 * sy + 4, "v (m/s)", "end", "s"),
    text(x0 - 8, y0 - 20 * sy + 4, "20", "end", "s"), line(x0 - 4, y0 - 20 * sy, x0, y0 - 20 * sy, "thin"),
    *[text(x0 + t * sx, y0 + 16, str(t), cls="s") for t in (10, 30, 35)],
    text(x0 + 5 * sx, y0 - 40, "100 m", cls="s"), text(x0 + 20 * sx, y0 - 70, "400 m", cls="s"), text(x0 + 31.2 * sx, y0 - 22, "50 m", cls="s"),
    text(x0 + 2 * sx, y0 - 20 * sy - 30, "slope = a = 2 m/s²", "start", "s"),
    arrow(x0 + 5 * sx, y0 - 20 * sy - 24, x0 + 5.5 * sx, y0 - 11 * sy - 4, 1),
    text(x0 + 20 * sx, y0 - 20 * sy - 12, "shaded area = distance = 550 m", cls="s"))

# 2. Projectile launched from a height
g, v0, th, h = 9.81, 20.0, math.radians(35), 15.0
vx, vy = v0 * math.cos(th), v0 * math.sin(th)
t_end = (vy + math.sqrt(vy ** 2 + 2 * g * h)) / g
R = vx * t_end
s = 9.0
ox, oy = 76, 230 - h * s
path = [(ox + vx * t * s, oy - (vy * t - g * t * t / 2) * s) for t in [t_end * k / 40 for k in range(41)]]
tp = vy / g
hx, hy = ox + vx * tp * s, oy - (vy * tp - g * tp * tp / 2) * s
FIGURES["les-proj-path.svg"] = svg(580, 290,
    hatch(20, 230, 520, 8), line(20, 230, 540, 230),
    rect(46, oy, ox - 46, 230 - oy, "#fff", "thin"), hatch(46, oy, ox - 46, 230 - oy),
    polyline(path, "dash"), circle(ox, oy, 4, "#111"),
    arrow(ox, oy, ox + 70 * math.cos(th), oy - 70 * math.sin(th), 1.8), text(ox + 62, oy - 52, "v₀", "start", "i"),
    line(ox, oy, ox + 60, oy, "thin"), text(ox + 44, oy - 8, "θ", "start", "i"),
    arrow(hx, hy, hx + 40, hy, 1.4), text(hx + 6, hy - 10, "at the top, vertical velocity = 0", "start", "s"),
    line(hx, hy, hx, 230, "thin"), text(hx + 6, (hy + oy) / 2 + 10, "H", "start", "i"),
    text(32, (oy + 230) / 2 + 5, "h", "middle", "i"),
    hdim(255, ox, ox + R * s, "range x = vₓ t", below=True),
    text(ox + R * s + 4, 222, "impact", "end", "s"))

# 3. Normal and tangential components on a curved path
cx, cy, rr = 300, 300, 230
a0, a1 = math.radians(150), math.radians(40)
arc = [(cx + rr * math.cos(a0 + (a1 - a0) * k / 40), cy - rr * math.sin(a0 + (a1 - a0) * k / 40)) for k in range(41)]
ap = math.radians(105)
px, py = cx + rr * math.cos(ap), cy - rr * math.sin(ap)
tx, ty = math.sin(ap), math.cos(ap)    # tangent, direction of travel (clockwise)
nx, ny = cx - px, cy - py
nl = math.hypot(nx, ny)
nx, ny = nx / nl, ny / nl
FIGURES["les-kin-nt.svg"] = svg(560, 280,
    polyline(arc), circle(px, py, 5, "#111"),
    line(px, py, px + nx * (rr - 60), py + ny * (rr - 60), "dash"),
    text(px + nx * 120 + 10, py + ny * 120, "ρ", "start", "i"), text(px + nx * (rr - 60) + 8, py + ny * (rr - 60), "toward the center of curvature", "start", "s"),
    arrow(px, py, px + tx * 95, py + ty * 95, 1.8), text(px + tx * 100, py + ty * 100 - 8, "v,  aₜ = dv/dt", "start", "s"),
    arrow(px, py, px + nx * 75, py + ny * 75, 1.8), text(px + nx * 75 - 10, py + ny * 75 + 6, "aₙ = v²/ρ", "end", "s"),
    dashed_arrow(px, py, px + tx * 60 + nx * 75, py + ty * 60 + ny * 75),
    text(px + tx * 60 + nx * 75 + 8, py + ty * 60 + ny * 75 + 12, "a (total)", "start", "s"),
    text(arc[0][0] + 6, arc[0][1] + 20, "path", "start", "s"))

# 4. Rolling without slipping: velocities and the instant center
cx, cy, rw = 220, 150, 80
FIGURES["les-rot-rolling.svg"] = svg(560, 270,
    hatch(40, cy + rw, 480, 8), line(40, cy + rw, 520, cy + rw),
    circle(cx, cy, rw, STEEL), circle(cx, cy, 4, "#111"), circle(cx, cy + rw, 4, "#fff"),
    arrow(cx, cy, cx + 60, cy, 1.8), text(cx + 28, cy + 20, "v = rω", "middle", "s"),
    arrow(cx, cy - rw, cx + 120, cy - rw, 1.8), text(cx + 124, cy - rw + 4, "2v (top)", "start", "s"),
    arrow(cx + rw, cy, cx + rw + 50, cy + 50, 1.8), text(cx + rw + 54, cy + 50, "√2 v", "start", "s"),
    line(cx, cy + rw, cx + rw, cy, "dash"), line(cx, cy + rw, cx, cy - rw, "dash"),
    text(cx - 10, cy + rw + 26, "contact point: v = 0 (instant center)", "start", "s"),
    f'<path d="M{cx - 30},{cy - 52} A60,60 0 0,1 {cx + 30},{cy - 52}" fill="none" stroke="#111" stroke-width="1.3" marker-end="url(#a)"/>',
    text(cx, cy - 34, "ω", "middle", "i"),
    text(450, 60, "Speed of any point =", "middle", "s"), text(450, 78, "ω × its distance from", "middle", "s"), text(450, 96, "the contact point", "middle", "s"))

# 5. Sliding ladder: instant center from perpendiculars to the two known velocities
s5 = 40
wx, fy = 120, 230
ax, by = wx + 3 * s5, fy - 4 * s5
FIGURES["les-rot-ladder.svg"] = svg(520, 280,
    hatch(wx - 12, 30, 12, fy - 30), line(wx, 30, wx, fy), hatch(wx - 12, fy, 380, 8), line(wx - 12, fy, 480, fy),
    line(ax, fy, wx, by), circle(ax, fy, 4, "#fff"), circle(wx, by, 4, "#fff"),
    text(ax + 8, fy - 8, "A", "start"), text(wx - 18, by + 4, "B", "end"),
    arrow(ax, fy, ax + 70, fy, 1.8), text(ax + 74, fy - 6, "v_A = 2 m/s", "start", "s"),
    arrow(wx, by, wx, by + 52, 1.8), text(wx + 8, by + 68, "v_B", "start", "s"),
    line(ax, fy, ax, by - 10, "dash"), line(wx, by, ax + 10, by, "dash"),
    circle(ax, by, 5, "#111"), text(ax + 10, by - 6, "IC", "start"),
    text(ax + 10, (fy + by) / 2, "4 m", "start", "s"), text((wx + ax) / 2, by - 8, "3 m", "middle", "s"),
    text(300, 70, "IC: where the perpendiculars", "start", "s"), text(300, 86, "to v_A and v_B meet", "start", "s"))

# 6. Slender rod: axis through G vs. axis through the end
lx, ly, L6 = 90, 130, 340
FIGURES["les-inertia-rod.svg"] = svg(520, 250,
    rect(lx, ly - 7, L6, 14, STEEL),
    line(lx, ly - 50, lx, ly + 50, "dash"), line(lx + L6 / 2, ly - 50, lx + L6 / 2, ly + 50, "dash"),
    text(lx, ly - 58, "axis at end A: I = mL²/3"), text(lx + L6 / 2 + 40, ly - 58, "axis at G: I = mL²/12", "start"),
    circle(lx + L6 / 2, ly, 4, "#111"), text(lx + L6 / 2 + 8, ly + 24, "G", "start"), text(lx - 10, ly + 5, "A", "end"),
    hdim(ly + 46, lx, lx + L6 / 2, "d = L/2", below=True),
    hdim(ly + 84, lx, lx + L6, "L", below=True),
    text(lx + L6 + 8, ly + 5, "mass m", "start", "s"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
