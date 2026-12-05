"""Diagrams for Mechanics of Materials lesson parts 1-3 (content/lessons/06-1, 06-2, 06-3).

    python question_bank/sources/build_mom_lesson_figures_a.py
"""

import math
from pathlib import Path

from svg import arrow, hatch, hdim, line, path, poly, rect, svg, text

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "mom"
FIGURES = {}
BEAM = "#e4e4e4"
SHADE_POS = "#d6e6f5"
SHADE_NEG = "#f6d5d5"


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def wall(x, y1, y2, side="left"):
    w = 12
    return "\n".join([hatch(x - w if side == "left" else x, y1, w, y2 - y1), line(x, y1, x, y2)])


def pin(x, y):
    return "\n".join([poly([(x, y), (x - 11, y + 17), (x + 11, y + 17)], "#fff"),
                      line(x - 17, y + 17, x + 17, y + 17), hatch(x - 17, y + 17, 34, 6)])


def roller(x, y):
    return "\n".join([poly([(x, y), (x - 11, y + 13), (x + 11, y + 13)], "#fff"),
                      circle(x - 5, y + 17, 4, "#fff", "thin"), circle(x + 5, y + 17, 4, "#fff", "thin"),
                      line(x - 17, y + 21, x + 17, y + 21), hatch(x - 17, y + 21, 34, 6)])


def curl(cx, cy, r, ccw=True, start=200, sweep=250, width=1.4):
    """Curved moment arrow around (cx, cy); angles in degrees, counterclockwise from +x."""
    a0 = math.radians(start)
    a1 = math.radians(start + (sweep if ccw else -sweep))
    x0, y0 = cx + r * math.cos(a0), cy - r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
    large = 1 if sweep > 180 else 0
    flag = 0 if ccw else 1
    return (f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 {large},{flag} {x1:.1f},{y1:.1f}" '
            f'fill="none" stroke="#111" stroke-width="{width}" marker-end="url(#a)"/>')


def udl(x1, x2, y, h=22, n=9):
    parts = [line(x1, y - h, x2, y - h, "thin")]
    for k in range(n):
        x = x1 + (x2 - x1) * k / (n - 1)
        parts.append(arrow(x, y - h, x, y - 1, 1.1))
    return "\n".join(parts)


def plot(x0, scale_x, y_axis, scale_y, pts, label, values, length):
    """A V or M diagram: baseline at y_axis, pts = [(x, value)], positive plotted upward.
    values = [(x, value, text, dy)] annotations."""
    xs = [(x0 + x * scale_x, y_axis - v * scale_y) for x, v in pts]
    parts = [text(x0 - 10, y_axis + 5, label, "end", "i")]
    # Shade positive and negative regions separately by splitting at zero crossings.
    poly_pts = [(x0 + pts[0][0] * scale_x, y_axis)] + xs + [(x0 + pts[-1][0] * scale_x, y_axis)]
    pos = [(x, min(y, y_axis)) for x, y in poly_pts]
    neg = [(x, max(y, y_axis)) for x, y in poly_pts]
    parts.append(poly(pos, SHADE_POS, "thin"))
    parts.append(poly(neg, SHADE_NEG, "thin"))
    parts.append(line(x0, y_axis, x0 + length * scale_x, y_axis, "thin"))
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in xs)
    parts.append(path(d, "o"))
    for x, v, s, dy in values:
        parts.append(text(x0 + x * scale_x, y_axis - v * scale_y + dy, s, cls="s"))
    return "\n".join(parts)


def zero_crossings(points):
    """Insert points where a polyline crosses zero so shading splits cleanly."""
    out = [points[0]]
    for (x1, v1), (x2, v2) in zip(points, points[1:]):
        if v1 * v2 < 0 and x2 != x1:
            xz = x1 + (x2 - x1) * v1 / (v1 - v2)
            out.append((xz, 0))
        out.append((x2, v2))
    return out


# ---------------------------------------------------------------------
# Part 1
# ---------------------------------------------------------------------

# 1. Stress-strain diagram for mild steel
ox, oy = 70, 275
curve = [(0, 0), (40, 150), (46, 162), (52, 158), (150, 158), (190, 185), (260, 215), (330, 222), (380, 210), (420, 185)]
d = "M " + " L ".join(f"{ox + x} {oy - y}" for x, y in curve[:5])
d += f" C {ox + 220} {oy - 205}, {ox + 300} {oy - 230}, {ox + 340} {oy - 222} S {ox + 400} {oy - 205}, {ox + 420} {oy - 185}"
FIGURES["les-axial-stress-strain.svg"] = svg(
    560, 320,
    arrow(ox, oy, ox + 470, oy, 1.1), text(ox + 476, oy + 5, "ε", "start", "i"),
    arrow(ox, oy, ox, oy - 250, 1.1), text(ox, oy - 256, "σ", cls="i"),
    path(d, "o"),
    circle(ox + 40, oy - 150, 3, "#111"), text(ox + 34, oy - 150, "proportional limit", "end", "s"),
    circle(ox + 46, oy - 162, 3, "#111"), text(ox + 54, oy - 172, "yield point", "start", "s"),
    text(ox + 100, oy - 146, "yielding", cls="s"),
    text(ox + 230, oy - 178, "strain hardening", cls="s"),
    circle(ox + 340, oy - 222, 3, "#111"), text(ox + 340, oy - 232, "ultimate strength", cls="s"),
    text(ox + 394, oy - 206, "necking", "start", "s"),
    circle(ox + 420, oy - 185, 3, "#111"), text(ox + 424, oy - 172, "fracture", "start", "s"),
    line(ox + 8, oy - 30, ox + 22, oy - 30, "thin"), line(ox + 22, oy - 30, ox + 22, oy - 82, "thin"),
    text(ox + 28, oy - 50, "slope = E", "start", "s"),
    text(ox + 20, oy + 20, "elastic", cls="s"), text(ox + 230, oy + 20, "plastic", cls="s"),
    line(ox + 44, oy - 4, ox + 44, oy + 4, "thin"),
    left=10,
)

# 2. Stepped bar with two axial loads (Example 1.3)
y = 120
xa, xb, xc = 60, 260, 460
FIGURES["les-axial-bar.svg"] = svg(
    560, 230,
    wall(xa, y - 50, y + 50),
    rect(xa, y - 22, xb - xa, 44, BEAM), rect(xb, y - 13, xc - xb, 26, BEAM),
    arrow(xb, y - 36, xb + 60, y - 36, 1.8), line(xb, y - 22, xb, y - 40, "thin"), text(xb + 30, y - 44, "60 kN"),
    arrow(xc + 70, y, xc + 2, y, 1.8), text(xc + 40, y - 10, "20 kN"),
    text(xa - 4, y + 66, "A"), text(xb, y + 66, "B"), text(xc, y + 66, "C"),
    text((xa + xb) / 2, y + 5, "A = 500 mm²", cls="s"), text((xb + xc) / 2, y + 5, "A = 300 mm²", cls="s"),
    hdim(y + 90, xa, xb, "1.0 m", below=True), hdim(y + 90, xb, xc, "1.5 m", below=True),
)

# 3. Single and double shear
def bolt(cx, top, bottom):
    return "\n".join([rect(cx - 9, top, 18, bottom - top, "#bdbdbd"), rect(cx - 16, top - 8, 32, 8, "#bdbdbd"),
                      rect(cx - 16, bottom, 32, 8, "#bdbdbd")])


FIGURES["les-axial-shear.svg"] = svg(
    640, 250,
    text(160, 24, "Single shear (lap joint)"),
    rect(60, 100, 140, 18, BEAM), rect(120, 118, 140, 18, BEAM), bolt(160, 92, 144),
    f'<line x1="130" y1="118" x2="190" y2="118" class="dash"/>', text(200, 166, "one shear plane", "start", "s"),
    arrow(60, 109, 18, 109, 1.6), text(30, 98, "P", "middle", "i"), arrow(260, 127, 302, 127, 1.6), text(290, 116, "P", "middle", "i"),
    text(160, 210, "V = P, τ = P/A", cls="s"),
    text(480, 24, "Double shear (clevis)"),
    rect(370, 80, 140, 18, BEAM), rect(370, 134, 140, 18, BEAM), rect(450, 98, 140, 36, BEAM), bolt(480, 72, 152),
    f'<line x1="450" y1="98" x2="510" y2="98" class="dash"/>', f'<line x1="450" y1="134" x2="510" y2="134" class="dash"/>',
    text(500, 180, "two shear planes", "start", "s"),
    arrow(450, 116, 380, 116, 1.6), text(400, 110, "P", "middle", "i"), arrow(590, 116, 632, 116, 1.6),
    text(620, 106, "P", "middle", "i"),
    text(480, 210, "V = P/2 on each plane, τ = P/(2A)", cls="s"),
)

# ---------------------------------------------------------------------
# Part 2
# ---------------------------------------------------------------------

# 4. Torsion of a circular shaft and the shear stress distribution
cy = 120
FIGURES["les-torsion-shaft.svg"] = svg(
    640, 250,
    wall(40, cy - 60, cy + 60),
    rect(40, cy - 28, 260, 56, BEAM), f'<ellipse cx="300" cy="{cy}" rx="10" ry="28" class="o" style="fill:{BEAM}"/>',
    curl(318, cy, 40, ccw=True, start=230, sweep=260, width=1.8), text(370, cy - 34, "T", "start", "i"),
    line(40, cy, 300, cy, "dash"),
    text(170, cy + 56, "length L", cls="s"),
    # Cross-section with linear shear stress distribution
    circle(510, cy, 70, BEAM), circle(510, cy, 2.5, "#111"),
    line(510, cy, 510, cy - 70, "thin"),
    arrow(510, cy - 70, 552, cy - 70, 1.4), arrow(510, cy - 47, 538, cy - 47, 1.4), arrow(510, cy - 23, 524, cy - 23, 1.4),
    line(510, cy, 552, cy - 70, "dash"),
    text(558, cy - 66, "τ<tspan font-size='9' dy='3'>max</tspan><tspan dy='-3'> = Tc/J</tspan>", "start", "s"),
    text(510, cy + 92, "τ grows linearly from 0 at the center", cls="s"),
    text(510, cy + 108, "to τ<tspan font-size='9' dy='3'>max</tspan><tspan dy='-3'> at the surface</tspan>", cls="s"),
)

# 5. Stepped shaft with two torques (Example 2.5)
cy = 115
xa, xb, xc = 60, 300, 480
FIGURES["les-torsion-stepped.svg"] = svg(
    600, 245,
    wall(xa, cy - 55, cy + 55),
    rect(xa, cy - 30, xb - xa, 60, BEAM), rect(xb, cy - 22, xc - xb, 44, BEAM),
    line(xa, cy, xc + 20, cy, "dash"),
    curl(xb, cy, 42, ccw=True, start=235, sweep=250, width=1.8), text(xb + 12, cy - 50, "1.0 kN·m", "start", "s"),
    curl(xc, cy, 34, ccw=True, start=235, sweep=250, width=1.8), text(xc + 10, cy - 42, "0.5 kN·m", "start", "s"),
    text(xa - 4, cy + 72, "A"), text(xb, cy + 72, "B"), text(xc, cy + 72, "C"),
    text((xa + xb) / 2, cy - 10, "d = 40 mm", cls="s"), text((xb + xc) / 2 - 20, cy - 8, "d = 30 mm", cls="s"),
    hdim(cy + 92, xa, xb, "0.8 m", below=True), hdim(cy + 92, xb, xc, "0.6 m", below=True),
)

# ---------------------------------------------------------------------
# Part 3
# ---------------------------------------------------------------------

# 6. Sign convention for V and M
FIGURES["les-vm-sign.svg"] = svg(
    600, 220,
    text(150, 24, "Positive shear"),
    rect(100, 90, 100, 40, BEAM), arrow(100, 150, 100, 92, 1.8), arrow(200, 70, 200, 128, 1.8),
    text(92, 160, "V", "end", "i"), text(208, 70, "V", "start", "i"),
    text(150, 190, "left face up, right face down", cls="s"),
    text(150, 206, "(turns the element clockwise)", cls="s"),
    text(450, 24, "Positive moment"),
    rect(400, 90, 100, 40, BEAM), curl(400, 110, 30, ccw=False, start=240, sweep=120, width=1.6),
    curl(500, 110, 30, ccw=True, start=300, sweep=120, width=1.6),
    text(370, 80, "M", "end", "i"), text(530, 80, "M", "start", "i"),
    path("M 405 150 Q 450 170 495 150", "dash"),
    text(450, 190, "bends the beam concave up (sagging):", cls="s"),
    text(450, 206, "top in compression, bottom in tension", cls="s"),
)


def beam_panel(x0, sx, y, length, supports):
    parts = [rect(x0, y, length * sx, 12, BEAM)]
    for kind, x in supports:
        parts.append(pin(x0 + x * sx, y + 12) if kind == "pin" else roller(x0 + x * sx, y + 12))
    return "\n".join(parts)


# 7. Simply supported beam with a point load (Example 3.1)
x0, sx, L = 70, 75, 6
yb = 70
V = [(0, 20), (2, 20), (2, -10), (6, -10)]
M = [(0, 0), (2, 40), (6, 0)]
FIGURES["les-vm-point.svg"] = svg(
    600, 420,
    beam_panel(x0, sx, yb, L, [("pin", 0), ("roller", 6)]),
    arrow(x0 + 2 * sx, yb - 50, x0 + 2 * sx, yb - 2, 1.8), text(x0 + 2 * sx + 6, yb - 38, "30 kN", "start"),
    text(x0 - 4, yb + 48, "A"), text(x0 + 6 * sx + 4, yb + 50, "B"),
    text(x0, yb - 8, "20 kN ↑", "middle", "s"), text(x0 + 6 * sx, yb - 8, "10 kN ↑", "middle", "s"),
    hdim(yb + 66, x0, x0 + 2 * sx, "2 m", below=False), hdim(yb + 66, x0 + 2 * sx, x0 + 6 * sx, "4 m", below=False),
    plot(x0, sx, 210, 2.2, zero_crossings(V), "V", [(1, 20, "+20 kN", -6), (4, -10, "−10 kN", 16)], L),
    plot(x0, sx, 370, 2.0, M, "M", [(2.6, 40, "40 kN·m", -8)], L),
    line(x0 + 2 * sx, yb + 12, x0 + 2 * sx, 380, "dash"),
)

# 8. Simply supported beam with a uniform load (Example 3.2)
x0, sx, L = 70, 22.5, 20
yb = 80
V = [(x, 40 - 4 * x) for x in range(0, 21)]
M = [(x, 40 * x - 2 * x * x) for x in range(0, 21)]
FIGURES["les-vm-uniform.svg"] = svg(
    600, 420,
    udl(x0, x0 + L * sx, yb, 24, 11), text(x0 + L * sx / 2, yb - 32, "w = 4 kips/ft"),
    beam_panel(x0, sx, yb, L, [("pin", 0), ("roller", 20)]),
    hdim(yb + 60, x0, x0 + L * sx, "20 ft", below=False),
    plot(x0, sx, 215, 1.1, zero_crossings(V), "V", [(1.6, 40, "+40 kips", -6), (18.4, -40, "−40 kips", 16)], L),
    plot(x0, sx, 380, 0.5, M, "M", [(10, 200, "wL²/8 = 200 kip·ft", -8)], L),
    line(x0 + 10 * sx, 200, x0 + 10 * sx, 250, "dash"), text(x0 + 10 * sx + 6, 246, "V = 0", "start", "s"),
)

# 9. Beam with an overhang (Example 3.3)
x0, sx, L = 70, 46, 10
yb = 80


def M3(x):
    if x <= 8:
        return 35 * x - 5 * x * x
    return -20 * (10 - x)


Vp = [(0, 35)] + [(x / 2, 35 - 5 * x) for x in range(1, 17)] + [(8, 20), (10, 20)]
Mp = [(x / 4, M3(x / 4)) for x in range(0, 41)]
FIGURES["les-vm-overhang.svg"] = svg(
    600, 450,
    udl(x0, x0 + 8 * sx, yb, 24, 11), text(x0 + 4 * sx, yb - 32, "10 kN/m"),
    arrow(x0 + 10 * sx - 1, yb - 52, x0 + 10 * sx - 1, yb - 2, 1.8), text(x0 + 10 * sx - 8, yb - 44, "20 kN", "end"),
    beam_panel(x0, sx, yb, L, [("pin", 0), ("roller", 8)]),
    text(x0 - 4, yb + 48, "A"), text(x0 + 8 * sx + 4, yb + 50, "B"),
    hdim(yb + 66, x0, x0 + 8 * sx, "8 m", below=False), hdim(yb + 66, x0 + 8 * sx, x0 + 10 * sx, "2 m", below=False),
    plot(x0, sx, 225, 1.4, zero_crossings(Vp),
         "V", [(0.4, 35, "+35", -6), (8.0, -45, "−45", 16), (9, 20, "+20", -6), (2.2, 0, "V = 0 at 3.5 m", 16)], L),
    plot(x0, sx, 380, 0.85, zero_crossings(Mp),
         "M", [(3.5, 61.25, "+61.25 kN·m", -8), (8, -40, "−40 kN·m", 18), (6.0, 0, "M = 0 at 7 m", 16)], L),
    line(x0 + 3.5 * sx, 225, x0 + 3.5 * sx, 300, "dash"),
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
