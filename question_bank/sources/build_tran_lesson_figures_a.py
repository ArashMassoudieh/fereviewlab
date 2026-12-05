"""Diagrams for Transportation Engineering lesson parts 1-2 (content/lessons/13-1, 13-2).

    python question_bank/sources/build_tran_lesson_figures_a.py
"""

import math
from pathlib import Path

from svg import arrow, hatch, hdim, line, path, poly, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "tran"
FIGURES = {}
ROAD = "#d9d9d9"


def dot(x, y, r=3.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="fill:#111"/>'


# ---------------------------------------------------------------------
# Part 1: elements of a circular curve
# ---------------------------------------------------------------------
cx, cy, R = 260, 360, 250
PC = (cx - R * math.sin(math.radians(30)), cy - R * math.cos(math.radians(30)))
PT = (2 * cx - PC[0], PC[1])
PI = (cx, cy - R / math.cos(math.radians(30)))
mid = (cx, cy - R)
ext = (PI[0] + 0.45 * (PI[0] - PC[0]), PI[1] + 0.45 * (PI[1] - PC[1]))
back = (PC[0] - 0.3 * (PI[0] - PC[0]), PC[1] - 0.3 * (PI[1] - PC[1]))
ahead = (PT[0] + 0.3 * (PT[0] - PI[0]), PT[1] + 0.3 * (PT[1] - PI[1]))
FIGURES["les-curve-elements.svg"] = svg(520, 390,
    path(f"M{PC[0]:.1f},{PC[1]:.1f} A{R},{R} 0 0,1 {PT[0]:.1f},{PT[1]:.1f}"),
    line(*back, *PI), line(*PI, *ahead), line(*PI, *ext, "dash"),
    line(*PC, *PT, "thin"),
    line(cx, cy, *PC, "thin"), line(cx, cy, *PT, "thin"),
    vdim(cx, PI[1] + 4, mid[1], "E"), vdim(cx, mid[1], PC[1], "M"),
    dot(*PC), dot(*PT), dot(*PI), dot(cx, cy, 3),
    text(PC[0] - 10, PC[1] - 8, "PC", "end"), text(PT[0] + 10, PT[1] - 8, "PT", "start"),
    text(PI[0], PI[1] - 12, "PI"), text(cx, cy + 22, "O"),
    path(f"M{PI[0] + 34:.1f},{PI[1] - 19:.1f} A40,40 0 0,1 {PI[0] + 34:.1f},{PI[1] + 19:.1f}", "thin"),
    text(PI[0] + 46, PI[1] + 4, "Δ", "start"),
    path(f"M{cx - 20:.1f},{cy - 34.6:.1f} A40,40 0 0,1 {cx + 20:.1f},{cy - 34.6:.1f}", "thin"),
    text(cx, cy - 48, "Δ"),
    text(183, 98, "T", "end", "i"), text(337, 98, "T", "start", "i"),
    text(318, 137, "L", "start", "i"), text(200, 160, "LC", cls="i"),
    text(180, 260, "R", "end", "i"), text(340, 260, "R", "start", "i"))

# ---------------------------------------------------------------------
# Part 1: forces on a vehicle on a superelevated curve
# ---------------------------------------------------------------------
x1, y1, x2, y2 = 60, 210, 440, 157
slope = (y1 - y2) / (x2 - x1)
th = math.degrees(math.atan(slope))
yr = lambda x: y1 - slope * (x - x1)
car_cx, car_y = 250, yr(250)
cg = (car_cx - 20 * math.sin(math.radians(th)), car_y - 20 * math.cos(math.radians(th)))
FIGURES["les-superelevation.svg"] = svg(500, 270,
    poly([(x1, y1), (x2, y2), (x2, y2 + 14), (x1, y1 + 14)], ROAD),
    f'<g transform="rotate({-th:.2f} {car_cx} {car_y:.1f})">'
    f'<rect x="{car_cx - 45}" y="{car_y - 40:.1f}" width="90" height="34" class="o" style="fill:#fff"/>'
    f'<circle cx="{car_cx - 28}" cy="{car_y - 6:.1f}" r="6" class="o" style="fill:#555"/>'
    f'<circle cx="{car_cx + 28}" cy="{car_y - 6:.1f}" r="6" class="o" style="fill:#555"/></g>',
    dot(*cg, 3),
    arrow(cg[0], cg[1], cg[0], cg[1] + 80), text(cg[0] + 8, cg[1] + 78, "W", "start"),
    arrow(cg[0], cg[1], cg[0] + 120, cg[1]), text(cg[0] + 96, cg[1] - 10, "mV²/R", "start"),
    line(x1, y1, x1 + 110, y1, "dash"),
    path(f"M{x1 + 80},{y1} A80,80 0 0,0 {x1 + 80 * math.cos(math.radians(th)):.1f},{y1 - 80 * math.sin(math.radians(th)):.1f}", "thin"),
    text(x1 + 92, y1 - 2, "θ", "start"), text(290, 250, "e = tan θ (rise/run of the pavement)", "start", "s"),
    text(290, 220, "side friction f acts along the pavement", "start", "s"),
    arrow(150, 60, 70, 60), text(160, 65, "to center of curve", "start", "s"))

# ---------------------------------------------------------------------
# Part 1: horizontal sightline offset
# ---------------------------------------------------------------------
ox, oy, Rs = 260, 560, 480
pa = (ox + Rs * math.cos(math.radians(120)), oy - Rs * math.sin(math.radians(120)))
pb = (ox + Rs * math.cos(math.radians(60)), pa[1])
top = oy - Rs
rp = (ox + Rs * math.cos(math.radians(100)), oy - Rs * math.sin(math.radians(100)))
FIGURES["les-sightline.svg"] = svg(520, 280,
    path(f"M{ox - (Rs + 30) * 0.94:.1f},{oy - (Rs + 30) * 0.342:.1f} A{Rs + 30},{Rs + 30} 0 0,1 {ox + (Rs + 30) * 0.94:.1f},{oy - (Rs + 30) * 0.342:.1f}", "thin"),
    path(f"M{ox - (Rs - 18) * 0.94:.1f},{oy - (Rs - 18) * 0.342:.1f} A{Rs - 18},{Rs - 18} 0 0,1 {ox + (Rs - 18) * 0.94:.1f},{oy - (Rs - 18) * 0.342:.1f}", "thin"),
    path(f"M{ox - Rs * 0.94:.1f},{oy - Rs * 0.342:.1f} A{Rs},{Rs} 0 0,1 {ox + Rs * 0.94:.1f},{oy - Rs * 0.342:.1f}", "dash"),
    line(*pa, *pb), dot(*pa), dot(*pb),
    text(pa[0] + 4, pa[1] + 22, "driver", "start", "s"), text(pb[0] - 4, pb[1] + 22, "object", "end", "s"),
    vdim(ox, top, pa[1], "M (HSO)"),
    hatch(330, 158, 70, 26), line(330, 158, 400, 158, "thin"), text(365, 202, "obstruction", cls="s"),
    text(20, 222, "dashed: center of the inside lane, radius R", "start", "s"),
    text(20, 246, "sightline: chord; S is measured along the lane centerline", "start", "s"))

# ---------------------------------------------------------------------
# Part 2: elements of a vertical curve
# ---------------------------------------------------------------------
B, V, E = (70, 170), (270, 80), (470, 150)
bez = lambda t: tuple((1 - t) ** 2 * B[i] + 2 * t * (1 - t) * V[i] + t ** 2 * E[i] for i in (0, 1))
P = bez(0.35)
Mv = bez(0.5)
FIGURES["les-vcurve.svg"] = svg(540, 250,
    line(30, 188, V[0], V[1], "dash"), line(V[0], V[1], 510, 136, "dash"),
    path(f"M{B[0]},{B[1]} Q{V[0]},{V[1]} {E[0]},{E[1]}"),
    dot(*B), dot(*V), dot(*E), dot(*P, 3),
    text(B[0] + 8, B[1] + 18, "BVC", "start"), text(E[0] - 4, E[1] + 22, "EVC"), text(V[0], V[1] - 12, "PVI"),
    vdim(V[0], V[1] + 4, Mv[1], ""), text(V[0] + 8, Mv[1] - 8, "e = AL/800", "start"),
    text(112, 136, "G₁", "end"), text(430, 108, "G₂", "start"),
    line(P[0], P[1] + 6, P[0], 212, "thin"),
    text(P[0] + 6, P[1] + 20, "y at x", "start", "s"),
    line(B[0], B[1] + 24, B[0], 230, "thin"), line(E[0], E[1] + 28, E[0], 230, "thin"), line(V[0], Mv[1] + 6, V[0], 230, "thin"),
    hdim(206, B[0], P[0], "x"),
    hdim(226, B[0], V[0], "L/2", below=False), hdim(226, V[0], E[0], "L/2", below=False))

# ---------------------------------------------------------------------
# Part 2: sight distance over a crest
# ---------------------------------------------------------------------
C0, C1, C2 = (40, 170), (260, 60), (480, 170)
bz = lambda t: tuple((1 - t) ** 2 * C0[i] + 2 * t * (1 - t) * C1[i] + t ** 2 * C2[i] for i in (0, 1))
ye = bz((110 - 40) / 440)[1]
eye, obj = (110, ye - 32), (410, ye - 20)
FIGURES["les-crest-sight.svg"] = svg(520, 220,
    path(f"M{C0[0]},{C0[1]} Q{C1[0]},{C1[1]} {C2[0]},{C2[1]}"),
    line(*eye, *obj, "dash"),
    line(110, ye, *eye, "thin"), dot(*eye),
    poly([(404, ye), (416, ye), (416, obj[1]), (404, obj[1])], "#555", "thin"),
    vdim(92, eye[1], ye, "h₁ = 3.5 ft", side="left"), vdim(430, obj[1], ye, "h₂ = 2.0 ft"),
    hdim(70, 110, 410, "S (sight distance)"),
    line(110, 76, 110, eye[1] - 6, "dim"), line(410, 76, 410, obj[1] - 6, "dim"),
    text(260, 200, "crest vertical curve", cls="s"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
