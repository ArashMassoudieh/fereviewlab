"""Build the Statics question bank (question_bank/stat_batch1.json) and its figures
(static/figures/stat/stat-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_stat.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "stat"
OUT = ROOT / "question_bank" / "stat_batch1.json"
QUESTIONS = []
FIGURES = {}


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}"


def _entry(num, skill, score, stem, explanation, figure):
    entry = {
        "id": f"STAT-{num:04d}", "section": "FEC", "domain": "STAT", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"stat/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"STAT-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


def text_q(num, skill, score, stem, choices, explanation, figure=None):
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)]
    assert sum(c for _, c, _ in choices) == 1
    QUESTIONS.append(entry)


# ---------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------

def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def pin(x, y):
    """Pin support under the point (x, y)."""
    return "\n".join([poly([(x, y), (x - 11, y + 18), (x + 11, y + 18)], "#fff"), circle(x, y, 3, "#fff"),
                      line(x - 18, y + 18, x + 18, y + 18), hatch(x - 18, y + 18, 36, 7)])


def roller(x, y):
    return "\n".join([poly([(x, y), (x - 11, y + 14), (x + 11, y + 14)], "#fff"),
                      circle(x - 6, y + 18, 4, "#fff"), circle(x + 6, y + 18, 4, "#fff"),
                      line(x - 18, y + 22, x + 18, y + 22), hatch(x - 18, y + 22, 36, 7)])


def wall(x, y1, y2, side="left"):
    """Fixed wall: a vertical line with hatching on `side`."""
    w = 12
    return "\n".join([hatch(x - w if side == "left" else x, y1, w, y2 - y1), line(x, y1, x, y2)])


def force(x1, y1, x2, y2, label="", dx=0, dy=0, anchor="middle"):
    """Force arrow from tail (x1, y1) to head (x2, y2), label near the tail."""
    parts = [arrow(x1, y1, x2, y2, 1.8)]
    if label:
        parts.append(text(x1 + dx, y1 + dy, label, anchor))
    return "\n".join(parts)


def dist_load(x1, x2, y, h1, h2, n=8):
    """Distributed load drawn on top of a beam whose top edge is at y; heights h1 → h2 (px)."""
    parts = [line(x1, y - h1, x2, y - h2, "thin")]
    for k in range(n + 1):
        x = x1 + (x2 - x1) * k / n
        h = h1 + (h2 - h1) * k / n
        if h > 3:
            parts.append(arrow(x, y - h, x, y - 1, 1.1))
    return "\n".join(parts)


def beam(x1, x2, y, h=12):
    return rect(x1, y, x2 - x1, h, STEEL)


def joint(x, y):
    return circle(x, y, 4, "#fff")


# =====================================================================
# Resultants of force systems
# =====================================================================

# 1. Resultant of two concurrent forces
F1, F2, th = 300, 500, 60
Rx = F1 + F2 * math.cos(math.radians(th))
Ry = F2 * math.sin(math.radians(th))
R1 = math.hypot(Rx, Ry)
ox, oy = 90, 190
FIGURES["stat-two-forces.svg"] = svg(360, 240,
    line(ox - 30, oy, ox + 250, oy, "dash"), text(ox + 256, oy + 4, "x", "start", "i"),
    force(ox, oy, ox + 120, oy), text(ox + 125, oy + 20, "F₁ = 300 N", "start"),
    force(ox, oy, ox + 200 * math.cos(math.radians(60)), oy - 200 * math.sin(math.radians(60))),
    text(ox + 108, oy - 168, "F₂ = 500 N", "start"),
    f'<path d="M {ox + 45} {oy} A 45 45 0 0 0 {ox + 45 * math.cos(math.radians(60)):.1f} {oy - 45 * math.sin(math.radians(60)):.1f}" class="thin" style="fill:none"/>',
    text(ox + 52, oy - 20, "60°", "start"), circle(ox, oy, 3, "#111"))
q(1, "Resultants of force systems", 3,
  "Two forces act at a point as shown: F₁ = 300 N along the x axis and F₂ = 500 N at 60° above it. The magnitude of their resultant is most nearly:",
  (R1, f"Rx = 300 + 500 cos 60° = 550 N, Ry = 500 sin 60° = 433 N, R = √(550² + 433²) = {R1:.0f} N."),
  [(math.hypot(F1, F2), "This combines the forces as if they were perpendicular."),
   (F1 + F2, "This adds the magnitudes as if the forces were collinear."),
   (Rx + Ry, "This adds the components instead of combining them with the Pythagorean theorem.")],
  f"""Add components:

\\[R_x = 300 + 500\\cos 60^\\circ = 550\\ \\text{{N}}, \\qquad R_y = 500\\sin 60^\\circ = {Ry:.1f}\\ \\text{{N}}\\]

\\[R = \\sqrt{{550^2 + {Ry:.1f}^2}} = {R1:.0f}\\ \\text{{N}}\\]

Equivalently, the law of cosines with the 120° angle *opposite* R in the force triangle: \\(R^2 = 300^2 + 500^2 - 2(300)(500)\\cos 120^\\circ\\).""",
  unit="N", figure="stat-two-forces.svg")

# 2. Direction of the resultant of three forces
c45 = math.cos(math.radians(45))
Rx2, Ry2 = 200 - 100 * c45, 150 - 100 * c45
ang2 = math.degrees(math.atan2(Ry2, Rx2))
q(2, "Resultants of force systems", 4,
  "Three forces act at a point: 200 lb in the +x direction, 150 lb in the +y direction, and 100 lb directed down and to the left at 45° below the −x axis. The angle of the resultant, measured counterclockwise from the +x axis, is most nearly:",
  (ang2, f"Rx = 200 − 70.7 = {Rx2:.1f} lb, Ry = 150 − 70.7 = {Ry2:.1f} lb; θ = tan⁻¹({Ry2:.1f}/{Rx2:.1f}) = {ang2:.1f}°."),
  [(math.degrees(math.atan2(150, 200)), "This leaves out the 100 lb force."),
   (math.degrees(math.atan2(150 + 100 * c45, 200 + 100 * c45)), "This adds the 100 lb force's components instead of subtracting them; it points down and left."),
   (math.degrees(math.atan2(Rx2, Ry2)), "This inverts the ratio, tan⁻¹(Rx/Ry), which gives the angle from the y axis.")],
  f"""The 100 lb force has components \\((-70.7, -70.7)\\) lb.

\\[R_x = 200 - 70.7 = {Rx2:.1f}\\ \\text{{lb}}, \\qquad R_y = 150 - 70.7 = {Ry2:.1f}\\ \\text{{lb}}\\]

\\[\\theta = \\tan^{{-1}}\\frac{{R_y}}{{R_x}} = \\tan^{{-1}}\\frac{{{Ry2:.1f}}}{{{Rx2:.1f}}} = {ang2:.1f}^\\circ\\]

Both components are positive, so the resultant is in the first quadrant ({math.hypot(Rx2, Ry2):.0f} lb).""",
  fmt=lambda x: f"{x:.1f}°")

# 3. Moment of a force on a wrench
F3, L3, a3 = 60, 15, 70
M3 = F3 * L3 * math.sin(math.radians(a3))
ox, oy = 50, 150
hx, hy = ox + 250, oy - 30
ang = math.atan2(hy - oy, hx - ox)
fdir = ang + math.radians(a3)
FIGURES["stat-wrench.svg"] = svg(400, 210,
    circle(ox, oy, 14, "#fff"), circle(ox, oy, 3, "#111"), text(ox - 2, oy + 34, "O"),
    line(ox, oy, hx, hy), line(ox + 4, oy + 8, hx + 2, hy + 8, "thin"),
    line(hx, hy, hx + 50 * math.cos(ang), hy + 50 * math.sin(ang), "dash"),
    force(hx + 85 * math.cos(fdir), hy + 85 * math.sin(fdir), hx, hy),
    text(hx - 10 + 85 * math.cos(fdir), hy - 8 + 85 * math.sin(fdir), "60 lb", "end"),
    text(hx + 30, hy + 30, "70°", "start"),
    text((ox + hx) / 2, (oy + hy) / 2 + 30, "15 in"))
q(3, "Resultants of force systems", 3,
  "A 60 lb force is applied at the end of a 15 in wrench handle at 70° to the handle, as shown. The moment of the force about the bolt at O is most nearly:",
  (M3, f"M = F·d·sin θ = 60(15) sin 70° = {M3:.0f} lb·in."),
  [(F3 * L3 * math.cos(math.radians(a3)), "This uses cos 70°; the moment uses the component perpendicular to the handle, F sin 70°."),
   (F3 * L3, "This ignores the angle, as if the force were perpendicular to the handle."),
   (M3 / 12, "This is the moment in lb·ft, labeled with the wrong unit.")],
  f"""Only the component perpendicular to the handle creates a moment about O:

\\[M_O = F\\,(d \\sin\\theta) = 60(15)\\sin 70^\\circ = {M3:.0f}\\ \\text{{lb·in}}\\ ({M3 / 12:.1f}\\ \\text{{lb·ft}})\\]

\\(d\\sin\\theta\\) is the perpendicular distance from O to the force's line of action.""",
  unit="lb·in", figure="stat-wrench.svg")

# 4. Moment by the cross product
r4, F4 = (2, 0, 1), (0, 300, -100)
M4 = (r4[1] * F4[2] - r4[2] * F4[1], r4[2] * F4[0] - r4[0] * F4[2], r4[0] * F4[1] - r4[1] * F4[0])
M4mag = math.sqrt(sum(m * m for m in M4))
q(4, "Resultants of force systems", 5,
  "A force F = 300j − 100k N acts at the point (2, 0, 1) m. The magnitude of its moment about the origin is most nearly:",
  (M4mag, f"M = r × F = ({M4[0]}, {M4[1]}, {M4[2]}) N·m, |M| = {M4mag:.0f} N·m."),
  [(abs(M4[2]), "This is only the z component of the moment."),
   (math.sqrt(5) * math.sqrt(300 ** 2 + 100 ** 2), "This multiplies |r| by |F|, which assumes r and F are perpendicular; they aren't."),
   (sum(abs(m) for m in M4), "This adds the absolute values of the components instead of taking the vector magnitude.")],
  f"""\\[\\mathbf M = \\mathbf r \\times \\mathbf F = \\begin{{vmatrix}} \\mathbf i & \\mathbf j & \\mathbf k \\\\ 2 & 0 & 1 \\\\ 0 & 300 & -100 \\end{{vmatrix}}\\]

\\[\\mathbf M = [0(-100) - 1(300)]\\,\\mathbf i - [2(-100) - 1(0)]\\,\\mathbf j + [2(300) - 0]\\,\\mathbf k = {M4[0]}\\mathbf i + {M4[1]}\\mathbf j + {M4[2]}\\mathbf k\\ \\text{{N·m}}\\]

\\[|\\mathbf M| = \\sqrt{{300^2 + 200^2 + 600^2}} = {M4mag:.0f}\\ \\text{{N·m}}\\]

Watch the minus sign on the j term.""",
  unit="N·m")

# =====================================================================
# Equivalent force systems
# =====================================================================

# 5. Force-couple system at O
F5, a5, x5, y5 = 500, 30, 6, 4
Fx5, Fy5 = F5 * math.cos(math.radians(a5)), -F5 * math.sin(math.radians(a5))
M5 = x5 * Fy5 - y5 * Fx5
s = 40
ox, oy = 60, 230
px, py = ox + x5 * s, oy - y5 * s
FIGURES["stat-bracket.svg"] = svg(450, 290,
    hatch(ox - 30, oy, 60, 10), line(ox - 30, oy, ox + 30, oy),
    poly([(ox - 8, oy), (ox + 8, oy), (ox + 8, py + 8), (px, py + 8), (px, py - 8), (ox - 8, py - 8)], STEEL),
    circle(ox, oy - 4, 3, "#111"), text(ox - 14, oy - 8, "O", "end"),
    force(px - 70 * math.cos(math.radians(a5)), py - 70 * math.sin(math.radians(a5)), px, py),
    text(px - 78, py - 40, "500 lb", "end"),
    line(px, py, px + 62, py, "dash"), line(px, py, px + 60 * math.cos(math.radians(a5)), py + 60 * math.sin(math.radians(a5)), "dash"),
    text(px + 64, py + 22, "30°", "start"),
    hdim(oy + 32, ox, px, "6 ft", below=True), vdim(px + 100, py, oy, "4 ft"))
q(5, "Equivalent force systems", 5,
  "The 500 lb force shown acts at 30° below the horizontal at a point 6 ft right of and 4 ft above O. When it is replaced by an equivalent force and couple at O, the magnitude of the couple is most nearly:",
  (abs(M5), f"M_O = x·Fy − y·Fx = 6(−250) − 4(433) = {M5:.0f} lb·ft, so {abs(M5):,.0f} lb·ft clockwise."),
  [(abs(x5 * Fy5 + y5 * Fx5), "This gives the two component moments opposite signs; both turn the bracket clockwise about O."),
   (abs(x5 * Fy5), "This includes only the vertical component's moment."),
   (F5 * math.hypot(x5, y5), "This multiplies the force by the straight-line distance to O, which isn't perpendicular to the force.")],
  f"""Resolve the force: \\(F_x = 500\\cos 30^\\circ = {Fx5:.0f}\\) lb (to the right), \\(F_y = -500\\sin 30^\\circ = -250\\) lb (down).

\\[M_O = xF_y - yF_x = 6(-250) - 4({Fx5:.0f}) = -1{{,}}500 - {4 * Fx5:,.0f} = {M5:,.0f}\\ \\text{{lb·ft}}\\]

The negative sign means clockwise. Check it physically: the downward component and the rightward component, both acting above and to the right of O, each turn the bracket clockwise, so their moments add. The equivalent system at O is the same 500 lb force plus a {abs(M5):,.0f} lb·ft clockwise couple.""",
  unit="lb·ft", figure="stat-bracket.svg")

# 6. Resultant location of a trapezoidal load
w1, w2, L6 = 2, 6, 6
Rr, xr = w1 * L6, L6 / 2
Rt, xt = (w2 - w1) * L6 / 2, 2 * L6 / 3
x6 = (Rr * xr + Rt * xt) / (Rr + Rt)
s = 50
ax, by = 50, 150
FIGURES["stat-trapezoid.svg"] = svg(420, 240,
    beam(ax, ax + L6 * s, by), pin(ax, by + 12), roller(ax + L6 * s, by + 12),
    dist_load(ax, ax + L6 * s, by, 20, 60, 10),
    text(ax, by - 28, "2 kN/m"), text(ax + L6 * s, by - 68, "6 kN/m"),
    text(ax - 4, by + 50, "A"), text(ax + L6 * s + 4, by + 52, "B"),
    hdim(by + 70, ax, ax + L6 * s, "6 m", below=True))
q(6, "Equivalent force systems", 4,
  "The beam shown carries a distributed load that increases linearly from 2 kN/m at A to 6 kN/m at B over 6 m. The resultant of the load acts at a distance from A of most nearly:",
  (x6, f"Rectangle 12 kN at 3 m plus triangle 12 kN at 4 m: x = (12·3 + 12·4)/24 = {x6:.1f} m."),
  [((Rr * xr + Rt * L6 / 3) / (Rr + Rt), "This puts the triangle's centroid at L/3 from A; it is at 2L/3 from A, nearer the large end."),
   (xr, "This is the midpoint, which would be right only for a uniform load."),
   (xt, "This uses the triangle's centroid alone, ignoring the uniform 2 kN/m part.")],
  f"""Split the trapezoid into a rectangle and a triangle:

| Part | Force (kN) | Location from A (m) |
|---|---|---|
| Rectangle, 2 kN/m × 6 m | 12 | 3 |
| Triangle, (6 − 2)/2 × 6 | 12 | 4 (two-thirds of the way to the high end) |

\\[\\bar x = \\frac{{12(3) + 12(4)}}{{24}} = {x6:.1f}\\ \\text{{m}}\\]

The resultant (24 kN) lies on the heavier side of center, as expected.""",
  unit="m", figure="stat-trapezoid.svg", fmt=lambda x: f"{x:.1f}")

# 7. Force plus couple replaced by a single force
text_q(7, "Equivalent force systems", 4,
  "At point A on a horizontal beam, a 10 kip downward force acts together with a 30 kip·ft clockwise couple. The single force equivalent to this system is a 10 kip downward force located:",
  [("3 ft to the right of A", True,
    "A downward force to the right of A produces a clockwise moment about A; d = M/F = 30/10 = 3 ft."),
   ("3 ft to the left of A", False,
    "A downward force to the left of A produces a counterclockwise moment about A, opposite to the given couple."),
   ("0.33 ft to the right of A", False,
    "This divides F by M; the offset is d = M/F."),
   ("30 ft to the right of A", False,
    "This multiplies instead of dividing: the moment arm is M/F, not M·F.")],
  """The single force must have the same moment about A as the original system:

\\[F d = M \\quad\\Rightarrow\\quad d = \\frac{30}{10} = 3\\ \\text{ft}\\]

**Direction:** a downward force placed to the right of A turns the beam clockwise about A, matching the couple. So the force is 3 ft to the right.""")

# =====================================================================
# Equilibrium of rigid bodies
# =====================================================================

# 8. Simply supported beam with point and uniform loads
P8, a8, w8, L8 = 9, 4, 2, 12
RB8 = (P8 * a8 + w8 * L8 * L8 / 2) / L8
RA8 = P8 + w8 * L8 - RB8
s = 26
ax, by = 50, 130
FIGURES["stat-beam-ss.svg"] = svg(420, 230,
    beam(ax, ax + L8 * s, by), pin(ax, by + 12), roller(ax + L8 * s, by + 12),
    dist_load(ax, ax + L8 * s, by, 22, 22, 12), text(ax + L8 * s / 2 + 60, by - 30, "2 kips/ft"),
    force(ax + a8 * s, by - 80, ax + a8 * s, by - 24), text(ax + a8 * s, by - 86, "9 kips"),
    text(ax - 4, by + 50, "A"), text(ax + L8 * s + 4, by + 52, "B"),
    hdim(by + 66, ax, ax + a8 * s, "4 ft", below=True), hdim(by + 66, ax + a8 * s, ax + L8 * s, "8 ft", below=True))
q(8, "Equilibrium of rigid bodies", 3,
  "The 12 ft simply supported beam shown carries a uniform load of 2 kips/ft over its full length and a 9 kip concentrated load 4 ft from A. The vertical reaction at A is most nearly:",
  (RA8, f"ΣM_A = 0: 12R_B = 9(4) + 24(6), R_B = {RB8:.0f} kips; R_A = 33 − {RB8:.0f} = {RA8:.0f} kips."),
  [(P8 * (L8 - a8) / L8, "This includes only the 9 kip load and leaves out the uniform load."),
   (RB8, "This is the reaction at B."),
   ((P8 + w8 * L8) / 2, "This splits the total load equally, but the 9 kip load is closer to A.")],
  f"""Replace the uniform load with its resultant, \\(2(12) = 24\\) kips at the midspan (6 ft).

\\[\\Sigma M_A = 0:\\quad 12R_B - 9(4) - 24(6) = 0 \\quad\\Rightarrow\\quad R_B = {RB8:.0f}\\ \\text{{kips}}\\]

\\[\\Sigma F_y = 0:\\quad R_A = 9 + 24 - {RB8:.0f} = {RA8:.0f}\\ \\text{{kips}}\\]

Check with \\(\\Sigma M_B\\): \\(12R_A = 9(8) + 24(6) = 216\\), so \\(R_A = 18\\) kips. ✓""",
  unit="kips", figure="stat-beam-ss.svg", fmt=lambda x: f"{x:.1f}")

# 9. Cantilever fixed-end moment
w9, L9, P9 = 5, 3, 10
M9 = w9 * L9 * L9 / 2 + P9 * L9
s = 80
wx, by = 50, 130
FIGURES["stat-cantilever.svg"] = svg(380, 220,
    wall(wx, by - 50, by + 62), beam(wx, wx + L9 * s, by),
    dist_load(wx, wx + L9 * s, by, 22, 22, 10), text(wx + L9 * s / 2, by - 30, "5 kN/m"),
    force(wx + L9 * s - 1, by - 80, wx + L9 * s - 1, by - 1), text(wx + L9 * s - 1, by - 86, "10 kN"), text(wx - 20, by + 10, "A", "end"),
    hdim(by + 44, wx, wx + L9 * s, "3 m", below=True))
q(9, "Equilibrium of rigid bodies", 3,
  "The 3 m cantilever shown carries a uniform load of 5 kN/m and a 10 kN load at its free end. The magnitude of the moment reaction at the fixed support A is most nearly:",
  (M9, f"M_A = 5(3)(1.5) + 10(3) = 22.5 + 30 = {M9:.1f} kN·m."),
  [(P9 * L9, "This includes only the tip load."),
   (w9 * L9 * L9 / 8 + P9 * L9, "This uses wL²/8, the midspan moment of a simply supported beam, for the uniform load."),
   (w9 * L9 * L9 + P9 * L9, "This places the 15 kN resultant of the uniform load at the free end instead of at its centroid (1.5 m).")],
  f"""The uniform load's resultant is \\(5(3) = 15\\) kN acting at 1.5 m from the wall.

\\[\\Sigma M_A = 0:\\quad M_A = 15(1.5) + 10(3) = 22.5 + 30 = {M9:.1f}\\ \\text{{kN·m}}\\]

The vertical reaction is \\(15 + 10 = 25\\) kN. A fixed support supplies a moment as well as forces.""",
  unit="kN·m", figure="stat-cantilever.svg", fmt=lambda x: f"{x:.1f}" if x < 100 else sig(x))

# 10. Two-cable sign
W10, a, b = 200, 30, 45
T2 = W10 / (math.cos(math.radians(b)) / math.cos(math.radians(a)) * math.sin(math.radians(a)) + math.sin(math.radians(b)))
T1 = T2 * math.cos(math.radians(b)) / math.cos(math.radians(a))
cx, cy = 250, 150
FIGURES["stat-cables.svg"] = svg(420, 250,
    hatch(30, 20, 360, 10), line(30, 30, 390, 30),
    line(cx, cy, cx - 120 / math.tan(math.radians(a)), 30), line(cx, cy, cx + 120, 30),
    joint(cx, cy), line(cx, cy, cx, cy + 30), rect(cx - 40, cy + 30, 80, 44, STEEL),
    text(cx, cy + 57, "200 lb"),
    text(cx - 120 / math.tan(math.radians(a)) + 40, 52, "30°", "start"), text(cx + 120 - 40, 52, "45°", "end"),
    text(cx - 110, cy - 60, "Cable 1"), text(cx + 80, cy - 60, "Cable 2", "start"))
q(10, "Equilibrium of rigid bodies", 4,
  "A 200 lb sign hangs from two cables as shown. Cable 1 makes 30° with the horizontal ceiling and Cable 2 makes 45°. The tension in Cable 2 is most nearly:",
  (T2, f"ΣFx: T₁ cos 30° = T₂ cos 45°; ΣFy: T₁ sin 30° + T₂ sin 45° = 200. Solving: T₂ = {T2:.0f} lb, T₁ = {T1:.0f} lb."),
  [(T1, "This is the tension in Cable 1."),
   (W10, "This sets the cable tension equal to the weight; each cable carries only part of it, at an angle."),
   (W10 / math.sin(math.radians(b)), "This gives all 200 lb to Cable 2, ignoring Cable 1.")],
  f"""Free-body diagram of the joint where the cables meet:

\\[\\Sigma F_x = 0:\\quad T_1\\cos 30^\\circ = T_2\\cos 45^\\circ \\quad\\Rightarrow\\quad T_1 = {math.cos(math.radians(45)) / math.cos(math.radians(30)):.4f}\\,T_2\\]

\\[\\Sigma F_y = 0:\\quad T_1\\sin 30^\\circ + T_2\\sin 45^\\circ = 200\\]

\\[({math.cos(math.radians(45)) / math.cos(math.radians(30)):.4f})(0.5)T_2 + 0.7071\\,T_2 = 200 \\quad\\Rightarrow\\quad T_2 = {T2:.0f}\\ \\text{{lb}},\\ T_1 = {T1:.0f}\\ \\text{{lb}}\\]

The steeper cable carries more of the load. Lami's theorem, \\(T/\\sin(\\text{{opposite angle}})\\) equal for all three forces, gives the same result.""",
  unit="lb", figure="stat-cables.svg")

# 11. Beam with an overhang
P11a, x11a, P11b, x11b, L11 = 15, 4, 20, 10, 8
RB11 = (P11a * x11a + P11b * x11b) / L11
s = 30
ax, by = 50, 120
FIGURES["stat-overhang.svg"] = svg(420, 220,
    beam(ax, ax + x11b * s, by), pin(ax, by + 12), roller(ax + L11 * s, by + 12),
    force(ax + x11a * s, by - 60, ax + x11a * s, by - 2), text(ax + x11a * s, by - 66, "15 kN"),
    force(ax + x11b * s - 2, by - 60, ax + x11b * s - 2, by - 2), text(ax + x11b * s - 2, by - 66, "20 kN"),
    text(ax - 4, by + 50, "A"), text(ax + L11 * s + 4, by + 52, "B"),
    hdim(by + 66, ax, ax + x11a * s, "4 m", below=True), hdim(by + 66, ax + x11a * s, ax + L11 * s, "4 m", below=True),
    hdim(by + 66, ax + L11 * s, ax + x11b * s, "2 m", below=True))
q(11, "Equilibrium of rigid bodies", 4,
  "The beam shown is supported by a pin at A and a roller at B, 8 m apart, and overhangs 2 m past B. It carries 15 kN at midspan and 20 kN at the free end. The reaction at B is most nearly:",
  (RB11, f"ΣM_A = 0: 8R_B = 15(4) + 20(10), R_B = {RB11:.1f} kN."),
  [((P11a + P11b) / 2, "This splits the total load equally between the supports."),
   ((P11a * x11a + P11b * x11b) / x11b, "This uses the 10 m beam length as the lever arm of R_B; B is 8 m from A."),
   (P11b + P11a / 2, "This gives B all of the overhang load plus half the midspan load; the overhang load also lifts A, putting more than 20 kN on B.")],
  f"""\\[\\Sigma M_A = 0:\\quad 8R_B - 15(4) - 20(10) = 0 \\quad\\Rightarrow\\quad R_B = \\frac{{260}}{{8}} = {RB11:.1f}\\ \\text{{kN}}\\]

\\[\\Sigma F_y = 0:\\quad R_A = 35 - {RB11:.1f} = {35 - RB11:.1f}\\ \\text{{kN}}\\]

The overhang load acts like a lever about B, which reduces the reaction at A. With a larger overhang load, A could even be pulled downward.""",
  unit="kN", figure="stat-overhang.svg", fmt=lambda x: f"{x:.1f}")

# =====================================================================
# Frames and trusses
# =====================================================================

# 12. Triangular truss, method of joints
s = 40
x0, y0 = 60, 215
FIGURES["stat-truss-tri.svg"] = svg(475, 290,
    line(x0, y0, x0 + 8 * s, y0), line(x0, y0, x0 + 4 * s, y0 - 3 * s), line(x0 + 8 * s, y0, x0 + 4 * s, y0 - 3 * s),
    joint(x0, y0), joint(x0 + 8 * s, y0), joint(x0 + 4 * s, y0 - 3 * s),
    pin(x0, y0 + 4), roller(x0 + 8 * s, y0 + 4),
    force(x0 + 4 * s, y0 - 3 * s - 60, x0 + 4 * s, y0 - 3 * s - 6), text(x0 + 4 * s, y0 - 3 * s - 66, "12 kN"),
    text(x0 - 10, y0 - 6, "A", "end"), text(x0 + 8 * s + 10, y0 - 6, "B", "start"), text(x0 + 4 * s + 10, y0 - 3 * s - 6, "C", "start"),
    hdim(y0 + 50, x0, x0 + 8 * s, "8 m", below=True), vdim(x0 + 8 * s + 40, y0 - 3 * s, y0, "3 m"))
text_q(12, "Frames and trusses", 3,
  "The truss shown carries 12 kN at its apex C. The force in member AC is:",
  [("10 kN (tension)", False,
    "The magnitude is right, but AC pushes on joint A to balance the upward reaction; it is in compression. AB is the member in tension."),
   ("10 kN (compression)", True,
    "At joint A: 6 kN up from the reaction balances the vertical component of AC, (3/5)F = 6, so F = 10 kN, pushing on the joint (compression)."),
   ("8 kN (tension)", False,
    "This is the force in the bottom chord AB, the horizontal component of AC."),
   ("6 kN (compression)", False,
    "This is the reaction at A, the vertical component of AC. The member force is larger: 6/(3/5).")],
  """By symmetry each reaction is 6 kN. Member AC rises 3 m over 4 m, so its length ratio is 3-4-5.

**Joint A:**

\\[\\Sigma F_y = 0:\\quad 6 + \\tfrac35 F_{AC} = 0 \\quad\\Rightarrow\\quad F_{AC} = -10\\ \\text{kN}\\]

\\[\\Sigma F_x = 0:\\quad F_{AB} + \\tfrac45 F_{AC} = 0 \\quad\\Rightarrow\\quad F_{AB} = +8\\ \\text{kN}\\]

Assuming tension positive, AC = −10 kN, i.e., **10 kN compression**, and AB = 8 kN tension.""",
  figure="stat-truss-tri.svg")

# 13. Pratt truss, method of sections
P13, pan, h13 = 10, 4, 3
R13 = 1.5 * P13
M13 = R13 * 2 * pan - P13 * pan
F13 = M13 / h13
s = 22
x0, y0 = 50, 200
H = h13 * s * 1.0
parts = []
for k in range(5):
    parts.append(joint(x0 + k * pan * s, y0))
xs = [x0 + k * pan * s for k in range(5)]
yt = y0 - h13 * s * 1.0 - 34
top = [(xs[k], yt) for k in range(1, 4)]
parts += [line(xs[0], y0, xs[4], y0), line(xs[1], yt, xs[3], yt), line(xs[0], y0, xs[1], yt), line(xs[4], y0, xs[3], yt)]
parts += [line(xs[k], y0, xs[k], yt) for k in (1, 2, 3)]
parts += [line(xs[1], yt, xs[2], y0), line(xs[3], yt, xs[2], y0)]
parts += [joint(x, yt) for x in xs[1:4]]
parts += [pin(xs[0], y0 + 4), roller(xs[4], y0 + 4)]
for k in (1, 2, 3):
    parts.append(force(xs[k], y0 + 8, xs[k], y0 + 48))
    parts.append(text(xs[k] + 6, y0 + 62, "10 kN", "start"))
parts += [text(xs[0] - 8, y0 - 6, "L0", "end"), text(xs[1] - 6, y0 - 8, "L1", "end"), text(xs[2] + 8, y0 - 8, "L2", "start"),
          text(xs[3] + 6, y0 - 8, "L3", "start"), text(xs[4] + 8, y0 - 6, "L4", "start"),
          text(xs[1], yt - 10, "U1"), text(xs[2], yt - 10, "U2"), text(xs[3], yt - 10, "U3")]
parts += [line((xs[1] + xs[2]) / 2 + 6, yt - 24, (xs[1] + xs[2]) / 2 - 6, y0 + 18, "dash")]
parts += [hdim(y0 + 90, xs[0], xs[4], "4 panels at 4 m = 16 m", below=True), vdim(xs[4] + 40, yt, y0, "3 m")]
FIGURES["stat-truss-pratt.svg"] = svg(500, 320, *parts)
q(13, "Frames and trusses", 6,
  "The Pratt truss shown has four 4 m panels, a depth of 3 m, and 10 kN loads at L1, L2, and L3. Using the section shown, the force in top-chord member U1U2 is most nearly:",
  (F13, f"R = 15 kN. ΣM about L2 for the left part: 15(8) − 10(4) − F(3) = 0, F = {F13:.1f} kN (compression)."),
  [(M13 / (2 * pan), "This divides the 80 kN·m moment by 8 m; the top chord's lever arm about L2 is the 3 m depth."),
   (P13 * pan / h13, "This includes only the 10 kN load's moment and leaves out the reaction."),
   (R13 * pan / h13, "This takes moments about U1 (15 × 4/3), which gives the bottom-chord force in L1L2, not the top chord.")],
  f"""Reactions by symmetry: \\(R_{{L0}} = R_{{L4}} = 15\\) kN.

Cut through U1U2, U1L2 and L1L2 and keep the left part. The diagonal U1L2 and the bottom chord L1L2 both pass through **L2**, so take moments there:

\\[\\Sigma M_{{L2}} = 0:\\quad 15(8) - 10(4) + F_{{U1U2}}(3) = 0 \\quad\\Rightarrow\\quad F_{{U1U2}} = -{F13:.1f}\\ \\text{{kN}}\\]

The negative sign (with tension assumed) means **{F13:.1f} kN compression**: top chords of a simply supported truss are in compression, like the top of a beam.

Shortcut: chord force = bending moment at the opposite joint ÷ truss depth = 80/3.""",
  unit="kN", figure="stat-truss-pratt.svg")

# 14. Zero-force members
text_q(14, "Frames and trusses", 2,
  "In a truss, a joint with no external load or support connects three members, two of which are collinear. The force in the third (non-collinear) member is:",
  [("Zero", True,
    "Summing forces perpendicular to the two collinear members leaves only the third member's force, so it must be zero."),
   ("Equal to the force in each collinear member", False,
    "The collinear members carry equal forces to each other, but the third member gets nothing."),
   ("Half the force in the collinear members", False,
    "No component of the collinear members acts perpendicular to their line, so nothing balances the third member."),
   ("Impossible to find without the truss's loads", False,
    "This joint rule holds for any loading, as long as the joint itself is unloaded.")],
  """Take axes along and perpendicular to the two collinear members. Perpendicular to their line, the only force at the joint is the component of the third member, so

\\[\\Sigma F_\\perp = 0:\\quad F_3 \\sin\\theta = 0 \\quad\\Rightarrow\\quad F_3 = 0\\]

The other zero-force rule: at an unloaded joint with only **two non-collinear** members, both are zero. Spotting zero-force members first saves time on the exam.""")

# 15. Bracket with a strut (two-force member)
P15, a15, L15, d15 = 600, 4, 6, 3
Fy15 = P15 * L15 / a15
F15 = Fy15 * math.hypot(a15, d15) / d15
s = 45
wx, ay = 60, 90
FIGURES["stat-strut.svg"] = svg(430, 260,
    wall(wx, ay - 50, ay + d15 * s + 40),
    rect(wx, ay - 6, L15 * s, 12, STEEL), circle(wx + 6, ay, 4, "#fff"),
    line(wx + 6, ay + d15 * s, wx + a15 * s, ay),
    circle(wx + 6, ay + d15 * s, 4, "#fff"), circle(wx + a15 * s, ay, 4, "#fff"),
    force(wx + L15 * s - 4, ay - 70, wx + L15 * s - 4, ay - 8), text(wx + L15 * s - 4, ay - 76, "600 lb"),
    text(wx + 18, ay - 12, "A", "start"), text(wx + a15 * s, ay - 12, "B"), text(wx + L15 * s + 10, ay + 4, "C", "start"),
    text(wx + 18, ay + d15 * s + 18, "D", "start"),
    hdim(ay - 30, wx + 6, wx + a15 * s, "4 ft"), hdim(ay - 30, wx + a15 * s, wx + L15 * s - 4, "2 ft"),
    vdim(wx - 30, ay, ay + d15 * s, "3 ft", side="left"))
q(15, "Frames and trusses", 5,
  "Bar ABC is pinned to the wall at A and supported by strut BD, which is pinned at both ends. A 600 lb load hangs at C. The force in strut BD is most nearly:",
  (F15, f"BD is a two-force member along its own 3-4-5 line. ΣM_A: (3/5)F(4) = 600(6), F = {F15:,.0f} lb (compression)."),
  [(Fy15, "This is only the vertical component of the strut force."),
   (P15 * L15 / a15 / (a15 / math.hypot(a15, d15)), "This divides the vertical component by cos θ (4/5) instead of sin θ (3/5)."),
   (Fy15 * a15 / d15, "This is the horizontal component of the strut force.")],
  f"""Strut BD is pinned at both ends with no load between, so it is a **two-force member**: its force acts along the line DB, which rises 3 ft over 4 ft (a 3-4-5 triangle).

\\[\\Sigma M_A = 0:\\quad \\tfrac35 F_{{BD}}(4) - 600(6) = 0 \\quad\\Rightarrow\\quad F_{{BD}} = {F15:,.0f}\\ \\text{{lb}}\\]

The strut pushes up on the bar, so it is in compression. Its components are {Fy15:.0f} lb vertical and {Fy15 * a15 / d15:,.0f} lb horizontal.""",
  unit="lb", figure="stat-strut.svg")

# 16. Pliers
Fh, dh, dj = 20, 4, 1
Fj = Fh * dh / dj
q(16, "Frames and trusses", 2,
  "A pair of pliers has its pin 4 in from where the hand squeezes and 1 in from where the jaws grip. A 20 lb squeeze on each handle produces a gripping force at the jaws of:",
  (Fj, "ΣM about the pin for one half: F(1) = 20(4), F = 80 lb."),
  [(Fh * dj / dh, "This inverts the lever ratio."),
   (Fh, "This assumes the jaws grip with the same force as the hand."),
   (Fh + Fj, "This is the force on the pin (20 + 80), not the gripping force.")],
  """Take one half of the pliers as a free body and sum moments about the pin:

\\[F_{\\text{jaw}}(1) = 20(4) \\quad\\Rightarrow\\quad F_{\\text{jaw}} = 80\\ \\text{lb}\\]

The pin carries the sum, \\(20 + 80 = 100\\) lb. A machine like this multiplies force by the ratio of the lever arms.""",
  unit="lb", fmt=lambda x: f"{x:g}")

# =====================================================================
# Centroid of area
# =====================================================================

# 17. T-section centroid (also used by 21)
bf, tf, tw, hw = 8, 2, 2, 10
Aw, yw = tw * hw, hw / 2
Af, yf = bf * tf, hw + tf / 2
ybar = (Aw * yw + Af * yf) / (Aw + Af)
s = 16
cx, base = 200, 230
FIGURES["stat-tee.svg"] = svg(400, 270,
    rect(cx - tw * s / 2, base - hw * s, tw * s, hw * s, STEEL),
    rect(cx - bf * s / 2, base - (hw + tf) * s, bf * s, tf * s, STEEL),
    hdim(base - (hw + tf) * s - 16, cx - bf * s / 2, cx + bf * s / 2, "8 in"),
    hdim(base + 22, cx - tw * s / 2, cx + tw * s / 2, "2 in", below=True),
    vdim(cx + bf * s / 2 + 22, base - (hw + tf) * s, base - hw * s, "2 in"),
    vdim(cx - tw * s / 2 - 40, base - hw * s, base, "10 in", side="left"))
q(17, "Centroid of area", 3,
  "For the T-section shown (an 8 in × 2 in flange on a 2 in × 10 in web), the distance from the bottom of the web to the centroid is most nearly:",
  (ybar, f"ȳ = [20(5) + 16(11)]/36 = {ybar:.2f} in."),
  [(12 - ybar, "This is the distance from the top of the flange."),
   ((hw + tf) / 2, "This is half the total depth; the section isn't symmetric about mid-depth."),
   ((yw + yf) / 2, "This averages the two centroids without weighting them by area.")],
  f"""Measure from the bottom of the web:

| Part | A (in²) | ȳ (in) | Aȳ (in³) |
|---|---|---|---|
| Web 2 × 10 | 20 | 5 | 100 |
| Flange 8 × 2 | 16 | 11 | 176 |
| Total | 36 | | 276 |

\\[\\bar y = \\frac{{\\Sigma A\\bar y}}{{\\Sigma A}} = \\frac{{276}}{{36}} = {ybar:.2f}\\ \\text{{in}}\\]""",
  unit="in", figure="stat-tee.svg", fmt=lambda x: f"{x:.2f}")

# 18. Plate with a circular hole
B18, H18, D18, xh = 300, 200, 100, 225
Ar, Ah = B18 * H18, math.pi * D18 ** 2 / 4
x18 = (Ar * B18 / 2 - Ah * xh) / (Ar - Ah)
s = 1
x0, y0 = 50, 40
FIGURES["stat-plate-hole.svg"] = svg(450, 330,
    rect(x0, y0, B18, H18, STEEL), circle(x0 + xh, y0 + H18 / 2, D18 / 2, "#fff"),
    line(x0 + xh - 6, y0 + H18 / 2, x0 + xh + 6, y0 + H18 / 2, "thin"), line(x0 + xh, y0 + H18 / 2 - 6, x0 + xh, y0 + H18 / 2 + 6, "thin"),
    text(x0 + xh, y0 + H18 / 2 + 22, "⌀100", cls="s"),
    hdim(y0 + H18 + 24, x0, x0 + B18, "300 mm", below=True),
    hdim(y0 + H18 + 52, x0, x0 + xh, "225 mm", below=True, ext=y0 + H18),
    vdim(x0 + B18 + 24, y0, y0 + H18, "200 mm"))
q(18, "Centroid of area", 4,
  "A 300 mm × 200 mm plate has a 100 mm diameter hole whose center is 225 mm from the left edge, as shown. The distance from the left edge to the centroid of the plate is most nearly:",
  (x18, f"x̄ = [60,000(150) − 7,854(225)]/(60,000 − 7,854) = {x18:.1f} mm."),
  [((Ar * B18 / 2 - Ah * xh) / Ar, "This subtracts the hole's first moment but divides by the full rectangle area instead of the net area."),
   (B18 / 2, "This ignores the hole."),
   ((Ar * B18 / 2 + Ah * xh) / (Ar + Ah), "This adds the hole as if it were extra material; a hole is a negative area.")],
  f"""Treat the hole as a **negative area**:

| Part | A (mm²) | x̄ (mm) | Ax̄ (mm³) |
|---|---|---|---|
| Rectangle | 60,000 | 150 | 9,000,000 |
| Hole | −{Ah:,.0f} | 225 | −{Ah * xh:,.0f} |
| Net | {Ar - Ah:,.0f} | | {Ar * B18 / 2 - Ah * xh:,.0f} |

\\[\\bar x = \\frac{{{Ar * B18 / 2 - Ah * xh:,.0f}}}{{{Ar - Ah:,.0f}}} = {x18:.1f}\\ \\text{{mm}}\\]

Removing material on the right shifts the centroid to the left of 150 mm.""",
  unit="mm", figure="stat-plate-hole.svg", fmt=lambda x: f"{x:.1f}")

# 19. Rectangle plus triangle
br, hr, bt = 4, 9, 6
A1, x1 = br * hr, br / 2
A2, x2 = bt * hr / 2, br + bt / 3
x19 = (A1 * x1 + A2 * x2) / (A1 + A2)
s = 22
x0, base = 60, 240
FIGURES["stat-rect-tri.svg"] = svg(400, 290,
    poly([(x0, base), (x0 + (br + bt) * s, base), (x0 + br * s, base - hr * s), (x0, base - hr * s)], STEEL),
    line(x0 + br * s, base, x0 + br * s, base - hr * s, "dash"),
    hdim(base + 24, x0, x0 + br * s, "4 ft", below=True), hdim(base + 24, x0 + br * s, x0 + (br + bt) * s, "6 ft", below=True),
    vdim(x0 - 24, base - hr * s, base, "9 ft", side="left"),
    text(x0 - 4, base + 16, "O", "end"))
q(19, "Centroid of area", 4,
  "The area shown is a 4 ft × 9 ft rectangle with a right triangle (6 ft base, 9 ft height) attached to its right side. The horizontal distance from the left edge to the centroid is most nearly:",
  (x19, f"Rectangle 36 ft² at 2 ft; triangle 27 ft² at 4 + 6/3 = 6 ft; x̄ = (72 + 162)/63 = {x19:.2f} ft."),
  [((x1 + x2) / 2, "This averages the two centroids (2 ft and 6 ft) without weighting them by area."),
   ((A1 * x1 + 2 * A2 * x2) / (A1 + 2 * A2), "This uses bh = 54 ft² for the triangle; a triangle's area is bh/2."),
   ((A1 * x1 + A2 * (br + 2 * bt / 3)) / (A1 + A2), "This places the triangle's centroid 2b/3 from its vertical side; it is b/3 from the vertical (right-angle) side.")],
  f"""| Part | A (ft²) | x̄ (ft) | Ax̄ (ft³) |
|---|---|---|---|
| Rectangle 4 × 9 | 36 | 2 | 72 |
| Triangle ½(6)(9) | 27 | 4 + 6/3 = 6 | 162 |
| Total | 63 | | 234 |

\\[\\bar x = \\frac{{234}}{{63}} = {x19:.2f}\\ \\text{{ft}}\\]

A right triangle's centroid is one-third of the base from the right-angle side, where the area is concentrated.""",
  unit="ft", figure="stat-rect-tri.svg", fmt=lambda x: f"{x:.2f}")

# =====================================================================
# Area moments of inertia
# =====================================================================

# 20. Rectangle about its base
b20, h20 = 4, 12
q(20, "Area moments of inertia", 2,
  "The moment of inertia of a 4 in wide × 12 in deep rectangle about its base (the 4 in side) is:",
  (b20 * h20 ** 3 / 3, "I_base = bh³/3 = 4(12)³/3 = 2,304 in⁴."),
  [(b20 * h20 ** 3 / 36, "This is bh³/36, the centroidal value for a triangle."),
   (h20 * b20 ** 3 / 3, "This swaps b and h: the depth perpendicular to the axis is the cubed term."),
   (b20 * h20 ** 3 / 12, "This is the centroidal moment of inertia, bh³/12, not the value about the base.")],
  f"""About the base:

\\[I_{{base}} = \\frac{{bh^3}}{{3}} = \\frac{{4(12)^3}}{{3}} = 2{{,}}304\\ \\text{{in}}^4\\]

Check with the parallel-axis theorem: \\(I_c + Ad^2 = \\frac{{4(12)^3}}{{12}} + 48(6)^2 = 576 + 1{{,}}728 = 2{{,}}304\\) in⁴. ✓""",
  unit="in⁴", fmt=lambda x: f"{x:,.0f}")

# 21. T-section centroidal moment of inertia
Iw = tw * hw ** 3 / 12 + Aw * (ybar - yw) ** 2
If = bf * tf ** 3 / 12 + Af * (yf - ybar) ** 2
I21 = Iw + If
I_noshift = tw * hw ** 3 / 12 + bf * tf ** 3 / 12
I_mid = tw * hw ** 3 / 12 + Aw * (6 - yw) ** 2 + bf * tf ** 3 / 12 + Af * (yf - 6) ** 2
I_base = tw * hw ** 3 / 3 + bf * tf ** 3 / 12 + Af * yf ** 2
q(21, "Area moments of inertia", 6,
  "For the T-section shown, the centroid is 7.67 in above the bottom of the web. The moment of inertia about the horizontal centroidal axis is most nearly:",
  (I21, f"Web: 166.7 + 20(2.67)² = {Iw:.1f}; flange: 5.3 + 16(3.33)² = {If:.1f}; total {I21:.0f} in⁴."),
  [(I_noshift, "This adds the parts' own centroidal values and leaves out the Ad² terms."),
   (I_mid, "This measures the parallel-axis distances from mid-depth (6 in) instead of from the section's centroid."),
   (I_base, "This is the moment of inertia about the bottom of the web, not the centroidal axis.")],
  f"""Use the parallel-axis theorem for each part, with \\(d\\) measured to the section centroid (\\(\\bar y = {ybar:.2f}\\) in):

| Part | \\(I_c\\) (in⁴) | A (in²) | d (in) | \\(Ad^2\\) (in⁴) |
|---|---|---|---|---|
| Web | 2(10)³/12 = 166.7 | 20 | {ybar - yw:.2f} | {Aw * (ybar - yw) ** 2:.1f} |
| Flange | 8(2)³/12 = 5.3 | 16 | {yf - ybar:.2f} | {Af * (yf - ybar) ** 2:.1f} |

\\[I = \\Sigma (I_c + Ad^2) = {Iw:.1f} + {If:.1f} = {I21:.0f}\\ \\text{{in}}^4\\]

The Ad² terms make up most of the total; leaving them out is the most common mistake.""",
  unit="in⁴", figure="stat-tee.svg")

# 22. Radius of gyration
b22, h22 = 100, 300
q(22, "Area moments of inertia", 3,
  "A rectangular section is 100 mm wide and 300 mm deep. Its radius of gyration about the horizontal centroidal (strong) axis is most nearly:",
  (h22 / math.sqrt(12), "r = √(I/A) = √[(bh³/12)/(bh)] = h/√12 = 300/√12 = 86.6 mm."),
  [(b22 / math.sqrt(12), "This is the radius of gyration about the weak (vertical) axis, b/√12."),
   (h22 / 2, "This is the distance from the centroid to the extreme fiber, c = h/2."),
   (h22 / math.sqrt(3), "This is the radius of gyration about the base, h/√3.")],
  f"""\\[r = \\sqrt{{\\frac{{I}}{{A}}}} = \\sqrt{{\\frac{{bh^3/12}}{{bh}}}} = \\frac{{h}}{{\\sqrt{{12}}}} = \\frac{{300}}{{\\sqrt{{12}}}} = {h22 / math.sqrt(12):.1f}\\ \\text{{mm}}\\]

For the strong axis, \\(h\\) is the depth (300 mm). Column buckling is governed by the *smallest* r, here \\(100/\\sqrt{{12}} = 28.9\\) mm.""",
  unit="mm", fmt=lambda x: f"{x:.1f}")

# =====================================================================
# Static friction
# =====================================================================

# 23. Pushing a block up an incline
m23, th23, mu23 = 50, 25, 0.35
W23 = m23 * 9.81
st, ct = math.sin(math.radians(th23)), math.cos(math.radians(th23))
P23 = W23 * (st + mu23 * ct)
x0, y0, L = 50, 230, 320
ang = math.radians(th23)
x1, y1 = x0 + L * math.cos(ang), y0 - L * math.sin(ang)
mx, my = x0 + 0.55 * L * math.cos(ang), y0 - 0.55 * L * math.sin(ang)
bw, bh = 70, 46
ux, uy = math.cos(ang), -math.sin(ang)
nx, ny = -math.sin(ang), -math.cos(ang)
corners = [(mx, my), (mx + bw * ux, my + bw * uy), (mx + bw * ux + bh * nx, my + bw * uy + bh * ny), (mx + bh * nx, my + bh * ny)]
cxb = mx + bw / 2 * ux + bh / 2 * nx
cyb = my + bw / 2 * uy + bh / 2 * ny
FIGURES["stat-incline.svg"] = svg(420, 270,
    poly([(x0, y0), (x1, y0), (x1, y1)], "#fff"), hatch(x0, y0, x1 - x0, 8),
    poly(corners, STEEL), text(cxb, cyb + 5, "50 kg"),
    force(mx - 80 * ux + bh / 2 * nx, my - 80 * uy + bh / 2 * ny, mx - 2 * ux + bh / 2 * nx, my - 2 * uy + bh / 2 * ny),
    text(mx - 86 * ux + bh / 2 * nx, my - 86 * uy + bh / 2 * ny - 6, "P", "end", "i"),
    text(x0 + 60, y0 - 8, "25°", "start"), text(x1 - 60, y0 - 40, "μs = 0.35", "end"))
q(23, "Static friction", 4,
  "A 50 kg block rests on a 25° incline with μs = 0.35. The force P, parallel to the incline, needed to start the block moving up the incline is most nearly:",
  (P23, f"P = W(sin 25° + μs cos 25°) = 490.5(0.4226 + 0.3172) = {P23:.0f} N."),
  [(W23 * (st - mu23 * ct), "This is the force needed to keep the block from sliding down: friction then acts up the slope."),
   (mu23 * W23, "This uses μW, as if the surface were level; the normal force on the incline is W cos θ, and gravity also acts down the slope."),
   (W23 * st, "This is only the gravity component along the slope; friction must also be overcome.")],
  f"""When the block is about to move **up**, friction acts **down** the slope at its maximum value, \\(\\mu_s N\\).

\\[N = W\\cos 25^\\circ = 490.5(0.9063) = {W23 * ct:.1f}\\ \\text{{N}}\\]

\\[P = W\\sin 25^\\circ + \\mu_s N = 207.3 + 0.35({W23 * ct:.1f}) = {P23:.0f}\\ \\text{{N}}\\]

\\(W = mg = 50(9.81) = 490.5\\) N. Since \\(\\tan 25^\\circ = 0.466 > 0.35\\), the block would slide down on its own without P.""",
  unit="N", figure="stat-incline.svg")

# 24. Tipping versus sliding
W24, h24, b24, hp, mu24 = 200, 4, 2, 3, 0.4
Ps, Pt = mu24 * W24, W24 * (b24 / 2) / hp
s = 40
x0, base = 140, 230
FIGURES["stat-tip.svg"] = svg(400, 280,
    hatch(40, base, 320, 8), line(40, base, 360, base),
    rect(x0, base - h24 * s, b24 * s, h24 * s, STEEL), text(x0 + b24 * s / 2, base - h24 * s / 2, "200 lb"),
    force(x0 - 80, base - hp * s, x0 - 2, base - hp * s), text(x0 - 86, base - hp * s + 5, "P", "end", "i"),
    vdim(x0 - 30, base - hp * s, base, "3 ft", side="left"),
    hdim(base - h24 * s - 16, x0, x0 + b24 * s, "2 ft"),
    vdim(x0 + b24 * s + 24, base - h24 * s, base, "4 ft"),
    text(x0 + b24 * s + 70, base - 10, "μs = 0.4", "start"))
text_q(24, "Static friction", 5,
  "A 200 lb crate, 2 ft wide and 4 ft tall, sits on a floor with μs = 0.4. A horizontal force P is applied 3 ft above the floor, as shown. As P increases, the crate will first:",
  [("Tip, at P = 66.7 lb", True,
    "Tipping about the far corner needs P(3) = 200(1), P = 66.7 lb, less than the 80 lb needed to slide."),
   ("Slide, at P = 80 lb", False,
    "Sliding needs μsW = 80 lb, but the crate tips first at the lower force of 66.7 lb."),
   ("Slide, at P = 66.7 lb", False,
    "66.7 lb is the tipping force; sliding needs 80 lb."),
   ("Tip, at P = 133 lb", False,
    "This uses the full 2 ft width as the weight's lever arm; the weight acts at the center, 1 ft from the tipping corner.")],
  """Find the force for each failure mode and pick the smaller one.

**Sliding:** \\(P = \\mu_s W = 0.4(200) = 80\\) lb.

**Tipping** about the far bottom corner (the normal force moves to that corner):

\\[P(3) = 200(1) \\quad\\Rightarrow\\quad P = 66.7\\ \\text{lb}\\]

66.7 lb < 80 lb, so the crate **tips first**. Applying P lower (below 1/0.4 × 1 = 2.5 ft) would make it slide first.""",
  figure="stat-tip.svg")

# 25. Rope around a post
T2_25, mu25, turns = 500, 0.25, 1.5
beta = 2 * math.pi * turns
T1_25 = T2_25 / math.exp(mu25 * beta)
q(25, "Static friction", 5,
  "A rope wrapped 1.5 turns around a fixed post holds a 500 lb load. The coefficient of static friction between the rope and the post is 0.25. The smallest pull on the free end that keeps the load from slipping is most nearly:",
  (T1_25, f"β = 1.5(2π) = 9.42 rad; T₁ = 500/e^(0.25 × 9.42) = 500/{math.exp(mu25 * beta):.2f} = {T1_25:.1f} lb."),
  [(T2_25 / math.exp(mu25 * 2 * math.pi), "This uses one full turn (2π) instead of 1.5 turns."),
   (T2_25 / math.exp(mu25 * math.pi), "This uses half a turn (π) for the wrap angle."),
   (T2_25 / math.exp(mu25 * turns), "This uses 1.5 as the angle in radians; 1.5 turns is 3π rad.")],
  f"""Belt friction: \\(T_2 = T_1 e^{{\\mu\\beta}}\\), with \\(T_2\\) the larger (load-side) tension and \\(\\beta\\) in **radians**.

\\[\\beta = 1.5(2\\pi) = {beta:.3f}\\ \\text{{rad}}, \\qquad e^{{\\mu\\beta}} = e^{{0.25({beta:.3f})}} = {math.exp(mu25 * beta):.2f}\\]

\\[T_1 = \\frac{{500}}{{{math.exp(mu25 * beta):.2f}}} = {T1_25:.1f}\\ \\text{{lb}}\\]

Each extra turn multiplies the holding power by \\(e^{{0.25 \\cdot 2\\pi}} = {math.exp(mu25 * 2 * math.pi):.2f}\\).""",
  unit="lb")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them,
    and units such as lb·in as lb-in (KaTeX has no middle dot in \text)."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "-")
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 25, len(QUESTIONS)
    for e in QUESTIONS:
        e["explanation"] = tidy_math(e["explanation"])
    letters = Counter(next(c["label"] for c in e["choices"] if c["correct"]) for e in QUESTIONS)
    print(dict(sorted(letters.items())))
    assert max(letters.values()) <= 7 and min(letters.values()) >= 6, letters
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (FIG_DIR / name).write_text(content, encoding="utf-8")
    for e in QUESTIONS:
        if "figure" in e:
            assert (FIG_DIR / e["figure"].split("/", 1)[1]).exists(), e["id"]
    OUT.write_text(json.dumps({"questions": QUESTIONS}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(QUESTIONS)} questions and {len(FIGURES)} figures")
    for e in QUESTIONS:
        right = next(c for c in e["choices"] if c["correct"])
        print(f'{e["id"]}  {e["skill"][:22]:22}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:28]}  |  ' +
              "  ".join(c["text"][:22] for c in e["choices"]))


if __name__ == "__main__":
    main()
