"""Diagrams for Statics lesson parts 1-3 (content/lessons/04-1, 04-2, 04-3).

    python question_bank/sources/build_stat_lesson_figures_a.py
"""

import math
from pathlib import Path

from svg import arrow, hatch, hdim, line, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "stat"
FIGURES = {}
BEAM = "#e4e4e4"


def dashed_arrow(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#111" stroke-width="1.4" '
            f'stroke-dasharray="6 4" marker-end="url(#a)"/>')


def curl(cx, cy, r, ccw=True, start=200, sweep=250):
    """Curved moment arrow around (cx, cy)."""
    a0 = math.radians(start)
    a1 = math.radians(start + (sweep if ccw else -sweep))
    x0, y0 = cx + r * math.cos(a0), cy - r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
    large = 1 if sweep > 180 else 0
    flag = 0 if ccw else 1
    return (f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 {large},{flag} {x1:.1f},{y1:.1f}" '
            f'fill="none" stroke="#111" stroke-width="1.4" marker-end="url(#a)"/>')


def pin(x, y):
    """Pin support whose apex is at (x, y)."""
    return "\n".join([poly([(x, y), (x - 12, y + 18), (x + 12, y + 18)], "#fff"),
                      line(x - 18, y + 18, x + 18, y + 18), hatch(x - 18, y + 18, 36, 7)])


def roller(x, y):
    return "\n".join([poly([(x, y), (x - 12, y + 14), (x + 12, y + 14)], "#fff"),
                      f'<circle cx="{x - 6}" cy="{y + 18}" r="4" class="thin" style="fill:#fff"/>',
                      f'<circle cx="{x + 6}" cy="{y + 18}" r="4" class="thin" style="fill:#fff"/>',
                      line(x - 18, y + 22, x + 18, y + 22), hatch(x - 18, y + 22, 36, 7)])


def down_load(x, y_tip, length=40, label=None, side="right"):
    parts = [arrow(x, y_tip - length, x, y_tip)]
    if label:
        parts.append(text(x + (6 if side == "right" else -6), y_tip - length + 4, label,
                          "start" if side == "right" else "end"))
    return "\n".join(parts)


# ---------------------------------------------------------------------
# Part 1
# ---------------------------------------------------------------------

# 1. Rectangular components of a force
ox, oy, L, th = 70, 220, 210, math.radians(30)
fx, fy = ox + L * math.cos(th), oy - L * math.sin(th)
FIGURES["les-force-components.svg"] = svg(
    400, 270,
    arrow(ox - 20, oy, ox + 250, oy, 1.1), text(ox + 256, oy + 5, "x", "start", "i"),
    arrow(ox, oy + 20, ox, oy - 170, 1.1), text(ox, oy - 176, "y", cls="i"),
    arrow(ox, oy, fx, fy, 2.2), text(fx + 8, fy - 4, "F", "start", "i"),
    f'<line x1="{fx}" y1="{fy}" x2="{fx}" y2="{oy}" class="dash"/>',
    f'<line x1="{fx}" y1="{fy}" x2="{ox}" y2="{fy}" class="dash"/>',
    text((ox + fx) / 2, oy + 22, "F<tspan font-size='10' dy='3'>x</tspan><tspan dy='-3'> = F cos θ</tspan>"),
    text(ox - 8, (oy + fy) / 2 + 5, "F<tspan font-size='10' dy='3'>y</tspan><tspan dy='-3'> = F sin θ</tspan>", "end"),
    f'<path d="M{ox + 55},{oy} A55,55 0 0,0 {ox + 55 * math.cos(th):.1f},{oy - 55 * math.sin(th):.1f}" class="thin"/>',
    text(ox + 64, oy - 12, "θ", "start", "i"),
    left=80,
)

# 2. Moving a force: force-couple equivalence
def beam_with_O(x0, y0, w=210):
    return "\n".join([rect(x0, y0, w, 16, BEAM), f'<circle cx="{x0 + 30}" cy="{y0 + 8}" r="3.5" fill="#111"/>',
                      text(x0 + 16, y0 + 34, "O", cls="i")])


FIGURES["les-force-couple.svg"] = svg(
    600, 200,
    beam_with_O(20, 110), arrow(200, 50, 200, 108, 2), text(208, 60, "F", "start", "i"),
    hdim(150, 50, 200, "d", below=True, ext=126),
    f'<text x="300" y="124" text-anchor="middle" style="font-size:28px">=</text>',
    beam_with_O(360, 110), arrow(390, 50, 390, 108, 2), text(398, 60, "F", "start", "i"),
    curl(390, 118, 34, ccw=False, start=150, sweep=240),
    text(440, 80, "M = Fd", "start", "i"),
    text(130, 190, "Force F acting at distance d from O", cls="s"),
    text(470, 190, "Same force at O plus a couple M = Fd", cls="s"),
)

# 3. Resultants of distributed loads
def uniform(x0, y0, w, h, n=7):
    parts = [rect(x0, y0 - h, w, h, "#f3f3f3", "thin")]
    for k in range(n):
        x = x0 + k * w / (n - 1)
        parts.append(arrow(x, y0 - h, x, y0 - 1, 1.1))
    return "\n".join(parts)


def triangle(x0, y0, w, h, n=7):
    parts = [poly([(x0, y0), (x0 + w, y0 - h), (x0 + w, y0)], "#f3f3f3", "thin")]
    for k in range(1, n):
        x = x0 + k * w / (n - 1)
        top = y0 - h * k / (n - 1)
        if y0 - top > 10:
            parts.append(arrow(x, top, x, y0 - 1, 1.1))
    return "\n".join(parts)


y0 = 150
FIGURES["les-force-distributed.svg"] = svg(
    640, 240,
    uniform(30, y0, 220, 40), rect(30, y0, 220, 14, BEAM), text(36, y0 - 48, "w", "start", "i"),
    dashed_arrow(140, y0 - 95, 140, y0 - 44), text(148, y0 - 82, "W = wL", "start", "i"),
    hdim(y0 + 36, 30, 140, "L/2", below=True, ext=y0 + 14), hdim(y0 + 72, 30, 250, "L", below=True, ext=y0 + 14),
    triangle(360, y0, 240, 70), rect(360, y0, 240, 14, BEAM), text(600, y0 - 78, "w₀", "middle", "i"),
    dashed_arrow(520, y0 - 125, 520, y0 - 48), text(528, y0 - 110, "W = w₀L/2", "start", "i"),
    hdim(y0 + 36, 360, 520, "2L/3", below=True, ext=y0 + 14), hdim(y0 + 72, 360, 600, "L", below=True, ext=y0 + 14),
)

# ---------------------------------------------------------------------
# Part 2
# ---------------------------------------------------------------------

# 4. Supports and their reactions
def panel_title(x, s):
    return text(x, 24, s)


FIGURES["les-eq-supports.svg"] = svg(
    660, 230,
    panel_title(110, "Roller"), rect(30, 90, 160, 14, BEAM), roller(110, 104),
    arrow(110, 200, 110, 152, 1.6), text(118, 196, "R", "start", "i"),
    text(110, 222, "1 unknown (⊥ to surface)", cls="s"),
    panel_title(330, "Pin (hinge)"), rect(250, 90, 160, 14, BEAM), pin(330, 104),
    arrow(330, 200, 330, 152, 1.6), text(338, 196, "A<tspan font-size='10' dy='3'>y</tspan>", "start", "i"),
    arrow(270, 140, 312, 140, 1.6), text(266, 145, "A<tspan font-size='10' dy='3'>x</tspan>", "end", "i"),
    text(330, 222, "2 unknowns", cls="s"),
    panel_title(550, "Fixed"), hatch(470, 60, 16, 90), line(486, 60, 486, 150), rect(486, 90, 140, 14, BEAM),
    arrow(500, 190, 500, 106, 1.6), text(508, 186, "A<tspan font-size='10' dy='3'>y</tspan>", "start", "i"),
    arrow(600, 135, 516, 135, 1.6), text(604, 140, "A<tspan font-size='10' dy='3'>x</tspan>", "start", "i"),
    curl(486, 97, 26, ccw=True, start=-60, sweep=120), text(522, 72, "M<tspan font-size='10' dy='3'>A</tspan>", "start", "i"),
    text(550, 222, "3 unknowns", cls="s"),
)

# 5. Example 2.1 beam: 20 ft, 10 kip at 5 ft, 2 kip/ft over the right 10 ft
s, bx, by = 26, 50, 130   # 26 px per ft
FIGURES["les-eq-beam.svg"] = svg(
    620, 250,
    rect(bx, by, 20 * s, 14, BEAM), pin(bx, by + 14), roller(bx + 20 * s, by + 14),
    text(bx - 26, by + 22, "A", "end", "i"), text(bx + 20 * s + 22, by + 30, "B", "start", "i"),
    down_load(bx + 5 * s, by - 1, 60, "10 kips"),
    uniform(bx + 10 * s, by, 10 * s, 32, n=9), text(bx + 15 * s, by - 42, "2 kips/ft", cls="s"),
    hdim(by + 70, bx, bx + 5 * s, "5 ft", below=True, ext=by + 46),
    hdim(by + 70, bx + 5 * s, bx + 10 * s, "5 ft", below=True, ext=by + 46),
    hdim(by + 70, bx + 10 * s, bx + 20 * s, "10 ft", below=True, ext=by + 46),
)

# 6. Example 2.3 boom and cable
s, ax, ay = 70, 70, 260   # 70 px per m
bx2, cy = ax + 4 * s, ay - 3 * s
FIGURES["les-eq-boom.svg"] = svg(
    420, 380,
    hatch(ax - 22, cy - 20, 16, ay - cy + 50), line(ax - 6, cy - 20, ax - 6, ay + 30),
    rect(ax, ay - 7, 4 * s, 14, BEAM), f'<circle cx="{ax}" cy="{ay}" r="5" class="thin" style="fill:#fff"/>',
    line(ax - 6, ay, ax, ay, "thin"),
    line(ax - 6, cy, bx2, ay - 7, "o"), f'<circle cx="{ax - 6}" cy="{cy}" r="4" class="thin" style="fill:#fff"/>',
    text(ax + 8, ay + 26, "A", "start", "i"), text(ax + 2, cy - 4, "C", "start", "i"), text(bx2 + 8, ay - 12, "B", "start", "i"),
    text(ax + 2.2 * s, cy + 1.2 * s - 8, "cable", "start", "s"),
    down_load(bx2, ay + 64, 54, "10 kN"),
    hdim(ay + 88, ax, bx2, "4 m", below=True, ext=ay + 10),
    vdim(ax - 40, cy, ay, "3 m", side="left"),
    left=50,
)

# ---------------------------------------------------------------------
# Part 3
# ---------------------------------------------------------------------

# 7. Example truss: 3 panels x 4 m, 3 m deep; 24 kN at B, 12 kN at C; section through EF, EC, BC
s, x0, yb = 40, 60, 230
P = {"A": (0, 0), "B": (4, 0), "C": (8, 0), "D": (12, 0), "E": (4, 3), "F": (8, 3)}
xy = {k: (x0 + s * x, yb - s * y) for k, (x, y) in P.items()}
members = ["AB", "BC", "CD", "AE", "EF", "FD", "BE", "CF", "EC"]
parts = [line(*xy[m[0]], *xy[m[1]]) for m in members]
for k, (x, y) in xy.items():
    parts.append(f'<circle cx="{x}" cy="{y}" r="4" class="thin" style="fill:#fff"/>')
offsets = {"A": (-14, -8), "B": (-12, -8), "C": (14, -8), "D": (16, -8), "E": (-10, -10), "F": (10, -10)}
for k, (dx, dy) in offsets.items():
    parts.append(text(xy[k][0] + dx, xy[k][1] + dy, k, cls="i"))
parts += [pin(xy["A"][0], xy["A"][1] + 4), roller(xy["D"][0], xy["D"][1] + 4),
          arrow(xy["B"][0], yb + 8, xy["B"][0], yb + 48), text(xy["B"][0], yb + 66, "24 kN"),
          arrow(xy["C"][0], yb + 8, xy["C"][0], yb + 48), text(xy["C"][0], yb + 66, "12 kN"),
          f'<line x1="{x0 + 6.6 * s}" y1="{yb - 3.8 * s}" x2="{x0 + 5.4 * s}" y2="{yb + 0.8 * s}" stroke="#c0392b" '
          f'stroke-width="1.6" stroke-dasharray="7 4"/>',
          text(x0 + 6.7 * s, yb - 3.9 * s, "section", "start", "s"),
          hdim(yb + 80, xy["A"][0], xy["B"][0], "4 m", below=True), hdim(yb + 80, xy["B"][0], xy["C"][0], "4 m", below=True),
          hdim(yb + 80, xy["C"][0], xy["D"][0], "4 m", below=True),
          vdim(xy["D"][0] + 40, xy["F"][1], xy["D"][1], "3 m", ext=xy["F"][0] + 6)]
FIGURES["les-truss-example.svg"] = svg(620, 340, *parts)

# 8. Zero-force member rules
def joint(cx, cy, rays, zero, load=False):
    out = []
    for ang in rays:
        a = math.radians(ang)
        x2, y2 = cx + 80 * math.cos(a), cy - 80 * math.sin(a)
        cls = "dash" if ang in zero else "o"
        out.append(line(cx, cy, x2, y2, cls))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" class="thin" style="fill:#fff"/>')
    return "\n".join(out)


FIGURES["les-truss-zero.svg"] = svg(
    640, 230,
    text(160, 24, "Rule 1: two non-collinear members, no load"), joint(150, 150, [0, 120], [0, 120]),
    text(160, 210, "both members are zero-force", cls="s"),
    text(480, 24, "Rule 2: two collinear members + one more, no load"), joint(480, 140, [0, 180, 90], [90]),
    text(480, 210, "the third member is zero-force", cls="s"),
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
