"""Diagrams for Surveying lesson parts 1-3 (content/lessons/09-1, 09-2, 09-3).

    python question_bank/sources/build_surv_lesson_figures_a.py
"""

import math
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "surv"
FIGURES = {}
BLUE = "#2f6db5"
RED = "#b8432f"
GROUND = "#efe6d2"


def dot(x, y, r=3.5, color="#111"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="fill:{color};stroke:none"/>'


def arc(cx, cy, r, a1, a2, color="#111", width=1.2):
    """Arc from compass angle a1 to a2 (degrees clockwise from north), drawn clockwise."""
    def pt(a):
        t = math.radians(a)
        return cx + r * math.sin(t), cy - r * math.cos(t)
    (x1, y1), (x2, y2) = pt(a1), pt(a2)
    large = 1 if (a2 - a1) % 360 > 180 else 0
    return (f'<path d="M {x1:.1f} {y1:.1f} A {r} {r} 0 {large} 1 {x2:.1f} {y2:.1f}" '
            f'style="fill:none;stroke:{color};stroke-width:{width}"/>')


def ray(cx, cy, az, length):
    t = math.radians(az)
    return cx + length * math.sin(t), cy - length * math.cos(t)


def colored(x1, y1, x2, y2, color, width=2, dash=False):
    d = ' stroke-dasharray="6 4"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'


def polyline(points, color="#111", width=2, dash=False):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    d = ' stroke-dasharray="6 4"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


# ---------------------------------------------------------------------
# 1. Bearings and azimuths in the four quadrants
# ---------------------------------------------------------------------
cx, cy, R = 260, 210, 150
parts = [
    line(cx, cy - R - 10, cx, cy + R + 10, "thin"), line(cx - R - 10, cy, cx + R + 10, cy, "thin"),
    text(cx, cy - R - 18, "N"), text(cx, cy + R + 30, "S"),
    text(cx + R + 24, cy + 5, "E"), text(cx - R - 24, cy + 5, "W"),
]
lines = [(35 + 20 / 60, "N 35°20′ E", "Az 35°20′"), (137 + 45 / 60, "S 42°15′ E", "Az 137°45′"),
         (198 + 30 / 60, "S 18°30′ W", "Az 198°30′"), (287 + 50 / 60, "N 72°10′ W", "Az 287°50′")]
anchors = ["start", "start", "end", "end"]
for (az, brg, azl), anc in zip(lines, anchors):
    x2, y2 = ray(cx, cy, az, R)
    parts.append(arrow(cx, cy, x2, y2, 1.8))
    dx = 8 if anc == "start" else -8
    dy = -6 if y2 < cy else 16
    parts.append(text(x2 + dx, y2 + dy, brg, anc))
    parts.append(text(x2 + dx, y2 + dy + 16, azl, anc, "s"))
# azimuth arc for the SW line (from north, clockwise)
parts.append(arc(cx, cy, 42, 0, lines[2][0], BLUE, 1.6))
parts.append(f'<text x="{cx + 50}" y="{cy + 36}" class="s" style="fill:{BLUE}">azimuth 198°30′ (from N, clockwise)</text>')
# bearing arc for the SW line (from south toward west)
parts.append(arc(cx, cy, 70, 180, lines[2][0], RED, 1.6))
parts.append(f'<text x="{cx - 30}" y="{cy + 66}" class="s" text-anchor="end" style="fill:{RED}">bearing 18°30′ (from S)</text>')
FIGURES["les-angle-bearing.svg"] = svg(520, 420, *parts)

# ---------------------------------------------------------------------
# 2. Slope distance, zenith angle, horizontal and vertical distance
# ---------------------------------------------------------------------
ax, ay = 90, 250          # instrument axis
bx, by = 470, 110         # target on rod
parts = [
    path("M 20 300 L 90 296 L 300 280 L 470 264 L 540 260 L 540 330 L 20 330 Z", "o", GROUND),
    line(90, 296, 90, ay), rect(78, ay - 18, 24, 18, STEEL), dot(ax, ay),
    line(bx, 264, bx, 70), rect(bx - 5, 70, 10, 194, "#fff"), dot(bx, by),
    colored(ax, ay, bx, by, BLUE, 2), colored(ax, ay, bx, ay, "#555", 1.2, True), colored(bx, ay, bx, by, "#555", 1.2, True),
    line(ax, ay, ax, ay - 120, "dash"),
    arc(ax, ay, 60, 0, math.degrees(math.atan2(bx - ax, ay - by)), RED, 1.6),
    f'<text x="{ax + 6}" y="{ay - 70}" class="s" style="fill:{RED}">zenith angle z</text>',
    f'<text x="{(ax + bx) / 2 - 10}" y="{(ay + by) / 2 - 12}" text-anchor="middle" style="fill:{BLUE}">slope distance S</text>',
    text((ax + bx) / 2, ay - 6, "H = S sin z", cls="s"),
    text(bx - 8, (ay + by) / 2 + 30, "V = S cos z", "end", "s"),
    text(ax - 14, ay - 4, "HI", "end", "s"), text(bx + 12, by + 4, "rod reading r", "start", "s"),
    text(60, 320, "A", cls="s"), text(500, 290, "B", cls="s"),
]
FIGURES["les-angle-zenith.svg"] = svg(560, 340, *parts)

# ---------------------------------------------------------------------
# 3. Interior and deflection angles at a traverse station
# ---------------------------------------------------------------------
P = (250, 190)
A_ = (80, 250)
C_ = (360, 40)
ext = (P[0] + (P[0] - A_[0]) * 0.9, P[1] + (P[1] - A_[1]) * 0.9)
parts = [
    colored(*A_, *P, "#111", 2), colored(*P, *C_, "#111", 2), colored(*P, *ext, "#777", 1.2, True),
    dot(*A_), dot(*P), dot(*C_),
    text(A_[0] - 8, A_[1] + 18, "back station", "start", "s"), text(C_[0] + 6, C_[1] - 8, "forward station", "start", "s"),
    text(P[0] - 6, P[1] + 22, "P", "end"),
    text(ext[0] + 6, ext[1] + 14, "prolongation of back line", "start", "s"),
]
def comp(dx, dy):
    return math.degrees(math.atan2(dx, -dy)) % 360
a_back = comp(A_[0] - P[0], A_[1] - P[1])
a_fwd = comp(C_[0] - P[0], C_[1] - P[1])
a_ext = comp(ext[0] - P[0], ext[1] - P[1])
parts.append(arc(P[0], P[1], 36, a_back, a_fwd, BLUE, 1.8))
parts.append(f'<text x="{P[0] - 30}" y="{P[1] - 44}" class="s" text-anchor="end" style="fill:{BLUE}">interior angle</text>')
parts.append(arc(P[0], P[1], 62, a_fwd, a_ext, RED, 1.8))
parts.append(f'<text x="{P[0] + 60}" y="{P[1] - 62}" class="s" style="fill:{RED}">deflection angle</text>')
FIGURES["les-angle-deflection.svg"] = svg(620, 300, *parts)

# ---------------------------------------------------------------------
# 4. Latitude and departure of one course
# ---------------------------------------------------------------------
x1, y1, x2, y2 = 90, 250, 380, 70
parts = [
    line(x1, y1, x1, y1 - 210, "thin"), text(x1, y1 - 218, "N"),
    colored(x1, y1, x2, y2, BLUE, 2.2), dot(x1, y1), dot(x2, y2),
    colored(x1, y1, x2, y1, RED, 1.6, True), colored(x2, y1, x2, y2, RED, 1.6, True),
    text(x1 - 10, y1 + 4, "1", "end"), text(x2 + 8, y2 - 4, "2", "start"),
    f'<text x="{(x1 + x2) / 2}" y="{y1 + 20}" text-anchor="middle" style="fill:{RED}">departure = L sin(Az)</text>',
    f'<text x="{x2 + 10}" y="{(y1 + y2) / 2 + 4}" style="fill:{RED}">latitude = L cos(Az)</text>',
    f'<text x="{(x1 + x2) / 2 - 20}" y="{(y1 + y2) / 2 - 10}" text-anchor="end" style="fill:{BLUE}">length L</text>',
    arc(x1, y1, 50, 0, math.degrees(math.atan2(x2 - x1, y1 - y2)), "#111", 1.4),
    text(x1 + 18, y1 - 58, "Az", "start", "s"),
    text(100, 300, "North (+latitude) and East (+departure) are positive.", "start", "s"),
]
FIGURES["les-trav-latdep.svg"] = svg(560, 320, *parts)

# ---------------------------------------------------------------------
# 5. Closed traverse with the misclosure (exaggerated)
# ---------------------------------------------------------------------
pts = {"A": (1000.0, 1000.0), "B": (1312.08, 1428.10), "C": (1745.06, 1210.19), "D": (1508.02, 810.05)}
s = 0.36
def map_pt(n, e):
    return 60 + (e - 760) * s, 330 - (n - 960) * s
xy = {k: map_pt(*v) for k, v in pts.items()}
order = ["A", "B", "C", "D"]
parts = [poly([xy[k] for k in order], "#eef3fa")]
labels = {"A": (-10, 16, "end"), "B": (10, 4, "start"), "C": (10, 0, "start"), "D": (-10, 4, "end")}
for k in order:
    parts.append(dot(*xy[k]))
    dx, dy, anc = labels[k]
    parts.append(text(xy[k][0] + dx, xy[k][1] + dy, k, anc))
# misclosure: computed end point A' offset (exaggerated)
ax_, ay_ = xy["A"]
ap = (ax_ + 14, ay_ + 20)
parts += [colored(*xy["D"], *ap, RED, 1.4, True), dot(*ap, 3, RED),
          f'<text x="{ap[0] + 8}" y="{ap[1] + 14}" class="s" style="fill:{RED}">A′ (computed, exaggerated)</text>',
          colored(ax_, ay_, *ap, RED, 2),
          f'<text x="{ax_ - 10}" y="{ay_ + 40}" class="s" text-anchor="end" style="fill:{RED}">linear error of closure</text>']
course = {"AB": "529.75 ft", "BC": "484.66 ft", "CD": "465.09 ft", "DA": "542.45 ft"}
off = {"AB": (-12, 0, "end"), "BC": (10, -6, "start"), "CD": (10, 12, "start"), "DA": (-14, 4, "end")}
for name, lab in course.items():
    (x1, y1), (x2, y2) = xy[name[0]], xy[name[1]]
    dx, dy, anc = off[name]
    parts.append(text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, lab, anc, "s"))
parts.append(line(470, 60, 470, 20, "thin"))
parts.append(arrow(470, 60, 470, 18, 1.2))
parts.append(text(470, 74, "N", cls="s"))
FIGURES["les-trav-closure.svg"] = svg(520, 380, *parts)

# ---------------------------------------------------------------------
# 6. Irregular boundary with offsets
# ---------------------------------------------------------------------
h = [12.4, 18.6, 21.3, 19.8, 23.5, 17.2, 14.0]
x0, y0, dx, k = 60, 250, 70, 7.5
tops = [(x0 + i * dx, y0 - v * k) for i, v in enumerate(h)]
curve = "M " + " ".join(f"{x:.1f} {y:.1f}" for x, y in tops)
parts = [
    poly([(x0, y0)] + tops + [(x0 + 6 * dx, y0)], "#eef3fa", "thin"),
    path(curve.replace("M ", "M ", 1), "o"),
    line(x0 - 20, y0, x0 + 6 * dx + 20, y0),
    text(x0 + 6 * dx + 24, y0 + 4, "traverse line", "start", "s"),
    text(x0 + 3 * dx, 40, "irregular boundary (stream, fence)", cls="s"),
]
for i, (x, y) in enumerate(tops):
    parts.append(line(x, y0, x, y, "thin"))
    parts.append(text(x + (4 if i < 6 else -4), (y + y0) / 2 + 4, f"{h[i]}", "start" if i < 6 else "end", "s"))
for i in range(6):
    parts.append(hdim(y0 + 22, x0 + i * dx, x0 + (i + 1) * dx, "20 ft", below=True))
FIGURES["les-trav-offsets.svg"] = svg(600, 290, *parts)

# ---------------------------------------------------------------------
# 7. Cross section in cut (coordinates: offset, height above grade)
# ---------------------------------------------------------------------
sc = 8
X = lambda o: 300 + o * sc
Y = lambda h: 150 - h * sc
sect = [(-31.0, 8.0), (0.0, 6.0), (23.8, 4.4), (15.0, 0.0), (-15.0, 0.0)]
ground = [(-36, 8.3), (-31.0, 8.0), (0.0, 6.0), (23.8, 4.4), (30, 4.0)]
parts = [
    poly([(X(o), Y(v)) for o, v in sect], "#f3e6c8"),
    polyline([(X(o), Y(v)) for o, v in ground], "#6b4e1e", 2),
    line(X(0), Y(0) + 14, X(0), Y(9.5), "dash"), text(X(0), Y(9.5) - 6, "CL", cls="s"),
    text(X(26), Y(4.0) + 20, "original ground", "start", "s"),
    text(X(-7), Y(2.5), "cut", cls=""),
    text(X(-31), Y(8) - 14, "(−31, 8.0)", cls="s"), text(X(0) + 6, Y(6) - 10, "(0, 6.0)", "start", "s"),
    text(X(23.8) + 6, Y(4.4) - 8, "(23.8, 4.4)", "start", "s"),
    text(X(-15), Y(0) + 18, "(−15, 0)", cls="s"), text(X(15), Y(0) + 18, "(15, 0)", cls="s"),
    text(X(-23), Y(3.6), "2:1", cls="s"), text(X(19.6) + 10, Y(2.0), "2:1", "start", "s"),
    text(X(0), Y(0) + 40, "roadway 30 ft", cls="s"),
]
FIGURES["les-earth-section.svg"] = svg(640, 210, *parts)

# ---------------------------------------------------------------------
# 8. Borrow pit grid with corner multipliers
# ---------------------------------------------------------------------
grid = [[4.2, 5.0, 5.8, 6.1], [3.6, 4.4, 5.2, 5.5], [3.0, 3.8, 4.6, 4.9]]
mult = [[1, 2, 2, 1], [2, 4, 4, 2], [1, 2, 2, 1]]
gx, gy, cell = 90, 60, 110
parts = []
for r in range(2):
    for c in range(3):
        parts.append(rect(gx + c * cell, gy + r * cell, cell, cell, "#f3e6c8"))
for r in range(3):
    for c in range(4):
        x, y = gx + c * cell, gy + r * cell
        parts.append(dot(x, y))
        parts.append(text(x + 6, y - 6, f"{grid[r][c]}", "start", "s"))
        parts.append(f'<text x="{x + 6}" y="{y + 16}" class="s" style="fill:{BLUE}">×{mult[r][c]}</text>')
parts += [hdim(gy + 2 * cell + 34, gx, gx + cell, "20 ft", below=True),
          vdim(gx - 22, gy, gy + cell, "20 ft", side="left"),
          text(gx + 1.5 * cell, 30, "cut depth (ft) at each corner; blue = number of squares sharing it", cls="s")]
FIGURES["les-earth-borrow.svg"] = svg(520, 350, *parts)

# ---------------------------------------------------------------------
# 9. Mass diagram
# ---------------------------------------------------------------------
x0, y0 = 70, 180          # origin (station 0, ordinate 0)
sx, sy = 30, 0.012        # px per station, px per yd³
data = [(0, 0), (2, 3500), (4, 8000), (6, 10000), (8, 8500), (10, 4000), (12, 0), (14, -3500), (16, -5000), (18, -3000), (20, 0)]
pts = [(x0 + st * sx, y0 - v * sy) for st, v in data]
from_ = [(x0 + (2 + 2500 / 2250) * sx, y0 - 6000 * sy), (x0 + (8 + 2500 / 2250) * sx, y0 - 6000 * sy)]
parts = [
    line(x0, 30, x0, 300, "thin"), line(x0, y0, x0 + 20 * sx + 20, y0, "thin"),
    polyline(pts, BLUE, 2.2),
    text(x0 + 20 * sx + 22, y0 + 4, "station", "start", "s"),
    f'<text x="{x0 - 44}" y="{y0}" text-anchor="middle" transform="rotate(-90 {x0 - 44} {y0})" class="s">cumulative volume (yd³)</text>',
    colored(from_[0][0], from_[0][1], from_[1][0], from_[1][1], RED, 1.8),
    f'<text x="{(from_[0][0] + from_[1][0]) / 2}" y="{from_[0][1] - 26}" text-anchor="middle" class="s" style="fill:{RED}">balance line</text>',
    text(x0 + 6 * sx, y0 - 10000 * sy - 10, "rising = cut, falling = fill", cls="s"),
    dot(x0, y0, 3.5, RED), dot(x0 + 12 * sx, y0, 3.5, RED), dot(x0 + 20 * sx, y0, 3.5, RED),
    text(x0 + 12 * sx, y0 + 18, "balance point", cls="s"),
    text(x0 + 16 * sx, y0 + 5000 * sy + 18, "below axis: haul backward", cls="s"),
]
for st in range(0, 21, 4):
    parts.append(text(x0 + st * sx, 318, f"{st}+00", cls="s"))
FIGURES["les-earth-mass.svg"] = svg(760, 330, *parts)


# ---------------------------------------------------------------------
# 1.5 Inaccessible distance across a river (Example 1.7), drawn to scale
# ---------------------------------------------------------------------
k = 0.8                   # px per ft
angA, angB = 58 + 40 / 60, 71 + 15 / 60
AC7 = 250 * math.sin(math.radians(angB)) / math.sin(math.radians(180 - angA - angB))
A7 = (150, 290)
B7 = (A7[0] + 250 * k, A7[1])
C7 = (A7[0] + AC7 * k * math.cos(math.radians(angA)), A7[1] - AC7 * k * math.sin(math.radians(angA)))


def az(p, q):
    """Compass azimuth (clockwise from screen north) from p to q."""
    return math.degrees(math.atan2(q[0] - p[0], p[1] - q[1])) % 360


def mid_label(p, q, s, off, anchor="middle", color="#111"):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    return f'<text x="{mx + off[0]:.1f}" y="{my + off[1]:.1f}" text-anchor="{anchor}" class="s" style="fill:{color}">{s}</text>'


parts = [
    path("M 0 0 L 560 0 L 560 112 C 450 104 320 122 200 110 C 120 102 60 116 0 108 Z", "bank", GROUND),
    path("M 0 108 C 60 116 120 102 200 110 C 320 122 450 104 560 112 L 560 250 "
         "C 470 258 360 244 240 254 C 140 262 70 248 0 254 Z", "bank", "#dbe9f6"),
    path("M 0 254 C 70 248 140 262 240 254 C 360 244 470 258 560 250 L 560 340 L 0 340 Z", "bank", GROUND),
    path("M 0 108 C 60 116 120 102 200 110 C 320 122 450 104 560 112", "thin"),
    path("M 0 254 C 70 248 140 262 240 254 C 360 244 470 258 560 250", "thin"),
    text(470, 185, "river", cls="s"),
    colored(*A7, *B7, "#111", 3),
    colored(*A7, *C7, BLUE, 2, True), colored(*B7, *C7, BLUE, 2, True),
    dot(*A7), dot(*B7), dot(*C7),
    text(A7[0] - 10, A7[1] + 6, "A", "end"), text(B7[0] + 10, B7[1] + 6, "B", "start"),
    text(C7[0] - 12, C7[1] - 6, "C", "end"),
    arc(*A7, 36, az(A7, C7), az(A7, B7), RED, 1.6),
    arc(*B7, 36, az(B7, A7), az(B7, C7), RED, 1.6),
    arc(*C7, 40, az(C7, B7), az(C7, A7), RED, 1.6),
    f'<text x="{A7[0] - 22}" y="{A7[1] - 22}" text-anchor="end" class="s" style="fill:{RED}">A = 58°40′</text>',
    f'<text x="{B7[0] + 22}" y="{B7[1] - 22}" class="s" style="fill:{RED}">B = 71°15′</text>',
    f'<text x="{C7[0] + 16}" y="{C7[1] - 6}" class="s" style="fill:{RED}">C = 50°05′</text>',
    mid_label(A7, B7, "c = AB = 250.00 ft (baseline, measured)", (0, 24)),
    mid_label(A7, C7, "b = AC = ?", (-14, 0), "end", BLUE),
    mid_label(B7, C7, "a = BC = ?", (14, 0), "start", BLUE),
    text(280, 328, "Each side is named for the angle opposite it: a faces A, b faces B, c faces C.", cls="s"),
]
FIGURES["les-angle-river.svg"] = svg(560, 340, *parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
