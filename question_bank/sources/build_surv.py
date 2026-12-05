"""Build the Surveying question bank (question_bank/surv_batch1.json) and its figures
(static/figures/surv/surv-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_surv.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "surv"
OUT = ROOT / "question_bank" / "surv_batch1.json"
QUESTIONS = []
FIGURES = {}

ANG = "Angles, distances, and trigonometry"
AREA = "Area computations"
EARTH = "Earthwork and volume computations"
COORD = "Coordinate systems"
LEVEL = "Leveling"


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}".replace("-", "−")


def dms(deg):
    """Degrees as 323°08′ (to the nearest minute)."""
    total = round(deg * 60)
    return f"{total // 60}°{total % 60:02d}′"


def f2(x):
    return f"{x:,.2f}".replace("-", "−")


def f3(x):
    return f"{x:,.3f}".replace("-", "−")


def _entry(num, skill, score, stem, explanation, figure):
    entry = {
        "id": f"SURV-{num:04d}", "section": "FEC", "domain": "SURV", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"surv/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"SURV-{num:04d}: choices must differ after rounding: {texts}"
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


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


rad = math.radians

# =====================================================================
# Angles, distances, and trigonometry
# =====================================================================

# 1. Bearing to azimuth
b1 = 35 + 20 / 60
q(1, ANG, 2,
  "A line has a bearing of N 35°20′ W. Its azimuth, measured clockwise from north, is:",
  (360 - b1, "In the NW quadrant, azimuth = 360° − bearing angle = 360° − 35°20′ = 324°40′."),
  [(b1, "This drops the W; an azimuth of 35°20′ is N 35°20′ E."),
   (180 - b1, "This is 180° − 35°20′, the azimuth of a line bearing S 35°20′ E."),
   (180 + b1, "This is 180° + 35°20′, the azimuth of a line bearing S 35°20′ W.")],
  """Azimuths run clockwise from north, 0° to 360°. Convert a bearing by its quadrant:

| Quadrant | Azimuth |
|---|---|
| NE | bearing |
| SE | 180° − bearing |
| SW | 180° + bearing |
| NW | 360° − bearing |

N 35°20′ W is in the NW quadrant: 360° − 35°20′ = **324°40′**.""",
  fmt=dms)

# 2. Horizontal distance from slope distance and zenith angle
S2, z2 = 425.60, 84.5
H2, V2 = S2 * math.sin(rad(z2)), S2 * math.cos(rad(z2))
FIGURES["surv-slope.svg"] = svg(440, 220,
    line(60, 170, 380, 170, "dash"), line(60, 170, 380, 70), line(380, 70, 380, 170, "dash"),
    circle(60, 170, 4, "#111"), circle(380, 70, 4, "#111"),
    line(60, 170, 60, 40, "thin"), text(60, 32, "zenith"),
    '<path d="M 60 120 A 50 50 0 0 1 108 155" class="thin"/>', text(54, 112, "z = 84°30′", "end", "s"),
    text(236, 104, "S = 425.60 ft", "end"), text(220, 190, "horizontal distance H = ?"),
    text(66, 186, "A", "start"), text(388, 66, "B", "start"), left=20)
q(2, ANG, 3,
  "A total station at A measures a slope distance of 425.60 ft and a zenith angle of 84°30′ to B, as shown. The horizontal distance AB is most nearly:",
  (H2, f"H = S sin z = 425.60 sin 84°30′ = {H2:.2f} ft."),
  [(V2, "This is S cos z, the vertical difference, not the horizontal distance."),
   (S2 - V2, "This subtracts the vertical difference from the slope distance; the sides form a right triangle."),
   (S2 / math.sin(rad(z2)), "This divides by sin z; the horizontal leg is shorter than the slope distance.")],
  f"""The zenith angle is measured from straight up, so the horizontal leg is opposite it:

\\[H = S\\sin z = 425.60 \\sin 84.5^\\circ = {H2:.2f}\\ \\text{{ft}}, \\qquad V = S\\cos z = {V2:.2f}\\ \\text{{ft}}\\]

With a **vertical angle** α (measured from horizontal), use \\(H = S\\cos\\alpha\\) instead; here α = 90° − z = 5°30′.""",
  unit="ft", figure="surv-slope.svg", fmt=f2)

# 3. Temperature correction
L3, T3 = 856.42, 38
C3 = 6.45e-6 * (T3 - 68) * L3
q(3, ANG, 4,
  "A distance is measured as 856.42 ft with a steel tape standardized at 68°F. The air temperature during the measurement was 38°F. Using a coefficient of thermal expansion of 6.45 × 10⁻⁶ /°F, the corrected distance is most nearly:",
  (L3 + C3, f"C_t = 6.45 × 10⁻⁶(38 − 68)(856.42) = {C3:.3f} ft; corrected = {L3 + C3:.2f} ft."),
  [(L3 - C3, "This adds the correction's size; a cold tape is shorter, so it reads long and the correction is negative."),
   (L3 - 11.6e-6 * 30 * L3, "This uses the metric coefficient, 11.6 × 10⁻⁶ per °C, with a Fahrenheit temperature change."),
   (L3 + 6.45e-6 * T3 * L3, "This uses the field temperature, 38°F, in place of the change from 68°F.")],
  f"""\\[C_t = \\alpha L (T - T_0) = 6.45 \\times 10^{{-6}}(856.42)(38 - 68) = {C3:.3f}\\ \\text{{ft}}\\]

\\[L = 856.42 {C3:+.3f} = {L3 + C3:.2f}\\ \\text{{ft}}\\]

A cold tape shrinks, so each "100 ft" is really less than 100 ft and the measured distance is too long: the correction is negative.""",
  unit="ft", fmt=f2)

# 4. Angle closure
n4, err4 = 6, 90  # seconds
q(4, ANG, 2,
  "The interior angles of a closed six-sided traverse are measured, and they add up to 720°01′30″. If the error is distributed equally, the correction to each angle is:",
  (-err4 / n4, "The sum should be (6 − 2)180° = 720°; the error is +1′30″ = +90″, so each angle gets −90″/6 = −15″."),
  [(-err4, "This is the total error, applied to one angle; it is shared among all six."),
   (-err4 / (n4 - 2), "This divides by n − 2 = 4; the error is shared among all n = 6 angles."),
   (-err4 / (n4 - 1), "This divides by n − 1 = 5; every one of the six angles is corrected.")],
  """\\[\\Sigma\\ \\text{interior angles} = (n - 2)180^\\circ = (6 - 2)180^\\circ = 720^\\circ\\]

The measured sum is 1′30″ = 90″ too large, so each of the 6 angles is reduced by 90″/6 = **15″**.""",
  fmt=lambda x: f"{x:g}″".replace("-", "−"))

# 5. Law of cosines
a5, b5, C5 = 320, 410, 62
c5 = math.sqrt(a5 ** 2 + b5 ** 2 - 2 * a5 * b5 * math.cos(rad(C5)))
q(5, ANG, 3,
  "Points A and B are on opposite sides of a pond. From a point C, the distances CA = 320 m and CB = 410 m are measured, and the angle ACB is 62°00′. The distance AB is most nearly:",
  (c5, f"AB² = 320² + 410² − 2(320)(410) cos 62° gives AB = {c5:.1f} m."),
  [(math.sqrt(a5 ** 2 + b5 ** 2), "This uses the Pythagorean theorem; the angle at C is 62°, not 90°."),
   (math.sqrt(a5 ** 2 + b5 ** 2 + 2 * a5 * b5 * math.cos(rad(C5))), "This adds the 2ab cos C term; the law of cosines subtracts it."),
   (a5 ** 2 + b5 ** 2 - 2 * a5 * b5 * math.cos(rad(C5)), "This is AB², without the square root.")],
  f"""\\[AB = \\sqrt{{a^2 + b^2 - 2ab\\cos C}} = \\sqrt{{320^2 + 410^2 - 2(320)(410)\\cos 62^\\circ}} = {c5:.1f}\\ \\text{{m}}\\]

Use the law of cosines when you know two sides and the included angle; use the law of sines when you know an angle and its opposite side.""",
  unit="m", fmt=lambda x: f"{x:,.1f}")

# =====================================================================
# Area computations
# =====================================================================

# 6. Area by coordinates
pts6 = [(0, 0), (400, 50), (350, 300), (50, 250)]  # (E, N), ft
dbl = sum(pts6[i][0] * pts6[(i + 1) % 4][1] - pts6[(i + 1) % 4][0] * pts6[i][1] for i in range(4))
A6 = abs(dbl) / 2
q(6, AREA, 4,
  "A parcel has corners with these coordinates in feet (easting, northing): 1 (0, 0), 2 (400, 50), 3 (350, 300) and 4 (50, 250). Its area is most nearly:",
  (A6 / 43560, f"Twice the area = {abs(dbl):,} ft², so A = {A6:,.0f} ft² = {A6 / 43560:.2f} acres."),
  [(abs(dbl) / 43560, "This leaves out the ½; the cross-multiplication sum is twice the area."),
   (A6 / 10000, "This divides by 10,000, which converts m² to hectares, not ft² to acres."),
   (A6 / 4840, "This divides by 4,840, the square yards in an acre; the area is in square feet.")],
  f"""Cross-multiply around the polygon (E × next N − next E × N):

\\[2A = \\left|\\sum (E_i N_{{i+1}} - E_{{i+1}} N_i)\\right| = |0 + 400(300) - 350(50) + 350(250) - 50(300) + 0| = {abs(dbl):,}\\ \\text{{ft}}^2\\]

\\[A = {A6:,.0f}\\ \\text{{ft}}^2 = \\frac{{{A6:,.0f}}}{{43{{,}}560}} = {A6 / 43560:.2f}\\ \\text{{acres}}\\]""",
  unit="acres", fmt=lambda x: f"{x:.2f}")

# 7. Trapezoidal rule
h7, off7 = 20, [12, 18, 23, 19, 15, 10]
A7 = h7 * ((off7[0] + off7[-1]) / 2 + sum(off7[1:-1]))
q(7, AREA, 3,
  "Offsets from a straight survey line to an irregular boundary are measured every 20 ft: 12, 18, 23, 19, 15 and 10 ft. By the trapezoidal rule, the area between the line and the boundary is most nearly:",
  (A7, f"A = 20[(12 + 10)/2 + 18 + 23 + 19 + 15] = {A7:,.0f} ft²."),
  [(h7 * sum(off7), "This gives the end offsets full weight; the trapezoidal rule uses half of each end offset."),
   (sum(off7) / len(off7) * h7 * (len(off7) - 1), "This multiplies the average offset by the length, which overweights the ends."),
   (h7 * sum(off7) / 2, "This halves every offset; only the two end offsets are halved.")],
  f"""\\[A = h\\left(\\frac{{h_1 + h_n}}{{2}} + h_2 + \\cdots + h_{{n-1}}\\right) = 20\\left(\\frac{{12 + 10}}{{2}} + 18 + 23 + 19 + 15\\right) = {A7:,.0f}\\ \\text{{ft}}^2\\]""",
  unit="ft²")

# 8. Simpson's 1/3 rule
h8, off8 = 25, [10, 20, 26, 14, 8]
A8 = h8 / 3 * (off8[0] + 4 * (off8[1] + off8[3]) + 2 * off8[2] + off8[4])
q(8, AREA, 4,
  "Offsets to a curved boundary are taken every 25 ft: 10, 20, 26, 14 and 8 ft. Using Simpson's 1/3 rule, the area is most nearly:",
  (A8, f"A = (25/3)[10 + 4(20 + 14) + 2(26) + 8] = {A8:,.0f} ft²."),
  [(h8 / 3 * (off8[0] + 2 * (off8[1] + off8[3]) + 4 * off8[2] + off8[4]), "This swaps the weights; the even-numbered offsets get 4, the odd interior ones get 2."),
   (h8 * (off8[0] + 4 * (off8[1] + off8[3]) + 2 * off8[2] + off8[4]), "This leaves out the 1/3 in h/3."),
   (h8 / 6 * (off8[0] + 4 * (off8[1] + off8[3]) + 2 * off8[2] + off8[4]), "This uses h/6, from the prismoidal formula, in place of h/3.")],
  f"""Simpson's rule needs an even number of intervals (here 4). Weights run 1, 4, 2, 4, 1:

\\[A = \\frac{{h}}{{3}}\\left[h_1 + 4(h_2 + h_4) + 2h_3 + h_5\\right] = \\frac{{25}}{{3}}\\left[10 + 4(34) + 2(26) + 8\\right] = {A8:,.0f}\\ \\text{{ft}}^2\\]""",
  unit="ft²")

# 9. DMD
lines9 = [("AB", 300, 200), ("BC", -100, 250), ("CA", -200, -450)]
dmd, prev = [], None
for name, lat, dep in lines9:
    d = dep if prev is None else prev[0] + prev[1] + dep
    dmd.append(d)
    prev = (d, dep)
dbl9 = sum(d * lat for d, (_, lat, _) in zip(dmd, lines9))
A9 = abs(dbl9) / 2
q(9, AREA, 5,
  "A three-sided closed traverse has these balanced latitudes and departures (ft): AB, lat +300, dep +200; BC, lat −100, dep +250; CA, lat −200, dep −450. Using the double meridian distance (DMD) method, the enclosed area is most nearly:",
  (A9, f"DMDs are {', '.join(str(d) for d in dmd)}; Σ DMD × lat = {dbl9:,}; A = {A9:,.0f} ft²."),
  [(abs(dbl9), "This is the double area; divide Σ(DMD × lat) by 2."),
   (abs(sum(dep * lat for _, lat, dep in lines9)) / 2, "This uses each line's departure as its DMD, without accumulating."),
   (sum(abs(d * lat) for d, (_, lat, _) in zip(dmd, lines9)) / 2, "This adds the double areas without their signs.")],
  f"""DMD of the first line = its departure; each next DMD = previous DMD + previous departure + this departure.

| Line | Lat | Dep | DMD | DMD × Lat |
|---|---|---|---|---|
""" + "\n".join(f"| {n} | {lat:+} | {dep:+} | {d} | {d * lat:+,} |" for d, (n, lat, dep) in zip(dmd, lines9)) + f"""

\\[A = \\frac{{|\\Sigma\\, DMD \\times Lat|}}{{2}} = \\frac{{{abs(dbl9):,}}}{{2}} = {A9:,.0f}\\ \\text{{ft}}^2\\]

Check: the last DMD ({dmd[-1]}) equals the last departure with its sign changed.""",
  unit="ft²")

# 10. Triangle area from two sides and the included angle
a10, b10, C10 = 250, 310, 72
A10 = 0.5 * a10 * b10 * math.sin(rad(C10))
q(10, AREA, 2,
  "A triangular lot has two sides of 250 ft and 310 ft with an included angle of 72°00′. Its area is most nearly:",
  (A10, f"A = ½(250)(310) sin 72° = {A10:,.0f} ft²."),
  [(0.5 * a10 * b10 * math.cos(rad(C10)), "This uses cos 72°; the area formula uses the sine of the included angle."),
   (0.5 * a10 * b10, "This is ½ab, which applies only when the angle is 90°."),
   (a10 * b10 * math.sin(rad(C10)), "This leaves out the ½; ab sin C is the area of a parallelogram.")],
  f"""\\[A = \\tfrac12 ab\\sin C = \\tfrac12(250)(310)\\sin 72^\\circ = {A10:,.0f}\\ \\text{{ft}}^2 = {A10 / 43560:.3f}\\ \\text{{acre}}\\]""",
  unit="ft²")

# =====================================================================
# Earthwork and volume computations
# =====================================================================

# 11. Average end area
A1, A2, L11 = 210, 330, 100
V11 = (A1 + A2) / 2 * L11 / 27
q(11, EARTH, 2,
  "Cross sections 100 ft apart along a roadway have cut areas of 210 ft² and 330 ft². By the average end area method, the volume of cut between them is:",
  (V11, f"V = (210 + 330)/2 × 100 = 27,000 ft³ = {V11:,.0f} yd³."),
  [(V11 * 2, "This adds the end areas without averaging them."),
   ((A1 + A2) / 2 * L11 / 9, "This divides by 9, which converts ft² to yd²; a cubic yard is 27 ft³."),
   ((A1 + A2) / 2 * L11, "This is the volume in cubic feet, not cubic yards.")],
  f"""\\[V = \\frac{{A_1 + A_2}}{{2}} L = \\frac{{210 + 330}}{{2}}(100) = 27{{,}}000\\ \\text{{ft}}^3 = \\frac{{27{{,}}000}}{{27}} = {V11:,.0f}\\ \\text{{yd}}^3\\]""",
  unit="yd³")

# 12. Prismoidal formula
Am = 265
V12 = L11 / 6 * (A1 + 4 * Am + A2) / 27
q(12, EARTH, 4,
  "For the same two sections (210 ft² and 330 ft², 100 ft apart), the area at the midpoint section is 265 ft². By the prismoidal formula, the volume is most nearly:",
  (V12, f"V = (100/6)[210 + 4(265) + 330]/27 = {V12:,.0f} yd³."),
  [((A1 + A2) / 2 * L11 / 27, "This is the average end area volume; it ignores the middle section."),
   (L11 / 6 * (A1 + Am + A2) / 27, "This gives the middle area a weight of 1; the prismoidal formula weights it by 4."),
   (L11 / 3 * (A1 + 4 * Am + A2) / 27, "This uses L/3 in place of L/6.")],
  f"""\\[V = \\frac{{L}}{{6}}(A_1 + 4A_m + A_2) = \\frac{{100}}{{6}}\\left[210 + 4(265) + 330\\right] = {V12 * 27:,.0f}\\ \\text{{ft}}^3 = {V12:,.0f}\\ \\text{{yd}}^3\\]

\\(A_m\\) is the area of the actual middle section, not the average of the end areas. The average end area method usually gives a slightly larger volume.""",
  unit="yd³")

# 13. Shrinkage
fill13, shrink13, swell13 = 12_000, 0.15, 0.25
bank13 = fill13 / (1 - shrink13)
q(13, EARTH, 3,
  "An embankment needs 12,000 yd³ of compacted fill. The borrow material shrinks 15% from its bank (in-place) volume when compacted, and swells 25% when loosened. The bank volume that must be excavated is most nearly:",
  (bank13, f"Bank = 12,000/(1 − 0.15) = {bank13:,.0f} yd³."),
  [(fill13 * (1 - shrink13), "This multiplies by 0.85; more bank soil is needed than compacted volume, so divide."),
   (fill13 * (1 + shrink13), "This multiplies by 1.15; a 15% shrinkage means compacted = 0.85 × bank."),
   (bank13 * (1 + swell13), "This is the loose volume to haul, 25% more than the bank volume.")],
  f"""Shrinkage is measured from the bank volume: compacted = bank × (1 − 0.15).

\\[V_{{bank}} = \\frac{{V_{{compacted}}}}{{1 - \\text{{shrinkage}}}} = \\frac{{12{{,}}000}}{{0.85}} = {bank13:,.0f}\\ \\text{{yd}}^3\\]

The trucks carry the loose volume, \\({bank13:,.0f}(1.25) = {bank13 * 1.25:,.0f}\\) yd³.""",
  unit="yd³")

# 14. Borrow pit
s14 = 20
corners1 = [4.0, 3.0, 5.0, 2.0]   # corners used by one square
corners2 = [6.0, 4.0]             # corners shared by two squares
sumnh = sum(corners1) + 2 * sum(corners2)
V14 = s14 ** 2 / 4 * sumnh / 27
x0, y0, sq = 80, 50, 120
FIGURES["surv-borrow.svg"] = svg(420, 230,
    rect(x0, y0, sq, sq, STEEL), rect(x0 + sq, y0, sq, sq, STEEL),
    text(x0 - 6, y0 - 6, "4.0", "end"), text(x0 + sq, y0 - 8, "6.0"), text(x0 + 2 * sq + 6, y0 - 6, "3.0", "start"),
    text(x0 - 6, y0 + sq + 16, "2.0", "end"), text(x0 + sq, y0 + sq + 18, "4.0"), text(x0 + 2 * sq + 6, y0 + sq + 16, "5.0", "start"),
    hdim(y0 + sq + 40, x0, x0 + sq, "20 ft", below=True), hdim(y0 + sq + 40, x0 + sq, x0 + 2 * sq, "20 ft", below=True),
    vdim(x0 + 2 * sq + 50, y0, y0 + sq, "20 ft"),
    text(x0 + sq, 18, "depth of cut (ft) at each corner", cls="s"))
q(14, EARTH, 4,
  "A borrow pit is laid out as two 20 ft × 20 ft squares, as shown. The depths of cut (ft) are marked at the grid corners. By the unit-area (borrow-pit) method, the volume of excavation is most nearly:",
  (V14, f"V = (400/4)[(4 + 3 + 5 + 2) + 2(6 + 4)]/27 = {V14:.0f} yd³."),
  [(s14 ** 2 / 4 * (sum(corners1) + sum(corners2)) / 27, "This counts the two shared corners once; each corner is counted once for every square that uses it."),
   (sum(corners1 + corners2) / 6 * 2 * s14 ** 2 / 27, "This multiplies the plain average depth by the area, which underweights the shared corners."),
   (s14 ** 2 * sumnh / 27, "This leaves out the 1/4; each square's volume is its area times the average of its four corners.")],
  f"""Each square's volume is its area times the average of its four corner cuts. Adding the squares counts each corner once per square that uses it (n):

\\[V = \\frac{{A}}{{4}}\\Sigma n h = \\frac{{400}}{{4}}\\left[1(4.0 + 3.0 + 5.0 + 2.0) + 2(6.0 + 4.0)\\right] = 100(34) = 3{{,}}400\\ \\text{{ft}}^3 = {V14:.0f}\\ \\text{{yd}}^3\\]""",
  unit="yd³", figure="surv-borrow.svg")

# 15. Mass diagram
text_q(15, EARTH, 3,
  "On a mass diagram (cumulative earthwork volume plotted against station), a segment where the curve rises from left to right indicates:",
  [("Embankment (fill) exceeds excavation", False, "Fill makes the cumulative volume drop, so the curve falls."),
   ("The earthwork balances, with no haul", False, "Balance points are where a horizontal balance line crosses the curve."),
   ("Overhaul is required", False, "Overhaul depends on haul distances beyond the free-haul limit, not on the slope of the curve."),
   ("Excavation (cut) exceeds embankment", True, "Cut adds to the cumulative volume, so the curve rises.")],
  """The mass diagram plots cumulative (cut − fill) volume, with fill already adjusted for shrinkage.

- **Rising curve:** cut section; **falling curve:** fill section.
- **Maximum or minimum:** a change from cut to fill or back.
- **Balance line:** a horizontal line; between two crossings, cut equals fill, and the area between the curve and the line is the haul in station-yards.""")

# =====================================================================
# Coordinate systems
# =====================================================================

# 16. Inverse azimuth
dN, dE = 400, -300
az16 = math.degrees(math.atan2(dE, dN)) % 360
brg = math.degrees(math.atan(abs(dE) / abs(dN)))
q(16, COORD, 3,
  "Point A has coordinates N 1,000.00 ft, E 2,000.00 ft, and point B has N 1,400.00 ft, E 1,700.00 ft. The azimuth (from north) of line AB is most nearly:",
  (az16, f"ΔN = +400, ΔE = −300; bearing = N tan⁻¹(300/400) W = N {dms(brg)} W; azimuth = 360° − {dms(brg)} = {dms(az16)}."),
  [(brg, "This is the bearing angle; with ΔE negative the line points northwest, so the azimuth is 360° minus it."),
   (180 - brg, "This places the line in the SE quadrant; ΔN is positive and ΔE negative, so it is NW."),
   (360 - math.degrees(math.atan(abs(dN) / abs(dE))), "This takes tan⁻¹(ΔN/ΔE); the bearing angle from north is tan⁻¹(ΔE/ΔN).")],
  f"""\\[\\Delta N = 1{{,}}400 - 1{{,}}000 = +400, \\qquad \\Delta E = 1{{,}}700 - 2{{,}}000 = -300\\]

\\[\\text{{bearing angle}} = \\tan^{{-1}}\\left|\\frac{{\\Delta E}}{{\\Delta N}}\\right| = \\tan^{{-1}}\\frac{{300}}{{400}} = 36.87^\\circ\\]

North and west: bearing N {dms(brg)} W, azimuth = 360° − 36°52′ = **{dms(az16)}**. The distance is \\(\\sqrt{{400^2 + 300^2}} = 500.00\\) ft.""",
  fmt=dms)

# 17. Combined factor
ground, elev, R, k = 2500.00, 1500, 20_906_000, 0.99996
ef = R / (R + elev)
cf = ef * k
q(17, COORD, 5,
  "A ground distance of 2,500.00 ft is measured at an average elevation of 1,500 ft. The state plane grid scale factor for the line is 0.99996; use an earth radius of 20,906,000 ft. The grid distance is most nearly:",
  (ground * cf, f"Elevation factor = R/(R + h) = {ef:.7f}; combined factor = {cf:.7f}; grid = {ground * cf:.2f} ft."),
  [(ground * k, "This applies only the grid scale factor; the elevation (sea-level) factor also reduces the distance."),
   (ground * ef, "This applies only the elevation factor and leaves out the grid scale factor."),
   (ground / cf, "This divides by the combined factor; going from ground to grid, multiply.")],
  f"""\\[EF = \\frac{{R}}{{R + h}} = \\frac{{20{{,}}906{{,}}000}}{{20{{,}}907{{,}}500}} = {ef:.7f}\\]

\\[CF = EF \\times k = {ef:.7f}(0.99996) = {cf:.7f}\\]

\\[\\text{{grid}} = \\text{{ground}} \\times CF = 2{{,}}500.00({cf:.7f}) = {ground * cf:.2f}\\ \\text{{ft}}\\]

To go from grid back to ground, divide by CF.""",
  unit="ft", fmt=f2)

# 18. Length of a degree of longitude
lat18 = 40
q(18, COORD, 3,
  "Taking one degree of latitude as 111.3 km, the length of one degree of longitude at latitude 40° N is most nearly:",
  (111.3 * math.cos(rad(lat18)), f"Meridians converge: 111.3 cos 40° = {111.3 * math.cos(rad(lat18)):.1f} km."),
  [(111.3 * math.sin(rad(lat18)), "This uses sin 40°; the length shrinks as cos φ, reaching zero at the poles."),
   (111.3, "This is a degree of latitude; degrees of longitude shrink toward the poles."),
   (111.3 / math.cos(rad(lat18)), "This divides by cos 40°; a degree of longitude is shorter away from the equator, not longer.")],
  f"""Parallels of latitude are circles of radius \\(R\\cos\\phi\\), so

\\[\\text{{1° of longitude}} \\approx 111.3\\cos\\phi = 111.3\\cos 40^\\circ = {111.3 * math.cos(rad(lat18)):.1f}\\ \\text{{km}}\\]

A degree of latitude stays about 111 km (69 mi) everywhere.""",
  unit="km", fmt=lambda x: f"{x:.1f}")

# 19. Orthometric height
h19, N19 = 152.40, -32.10
q(19, COORD, 3,
  "A GNSS receiver gives an ellipsoid height of 152.40 m at a point where the geoid height (geoid undulation) is −32.10 m. The orthometric height (elevation above the geoid) is most nearly:",
  (h19 - N19, f"H = h − N = 152.40 − (−32.10) = {h19 - N19:.2f} m."),
  [(h19 + N19, "This adds N; the orthometric height is H = h − N, and N is negative here."),
   (h19, "This is the ellipsoid height; elevations are measured from the geoid."),
   (-N19, "This is the size of the geoid height, the separation between the geoid and the ellipsoid.")],
  f"""\\[H = h - N = 152.40 - (-32.10) = {h19 - N19:.2f}\\ \\text{{m}}\\]

h is measured from the ellipsoid (GPS), H from the geoid (mean sea level, NAVD 88), and N is the geoid's height above the ellipsoid. In the conterminous US the geoid lies below the ellipsoid, so N is negative and H is larger than h.""",
  unit="m", fmt=f2)

# 20. State plane projections
text_q(20, COORD, 2,
  "A state plane coordinate zone that is long in the east–west direction, such as Tennessee's, uses which map projection?",
  [("Transverse Mercator", False, "Transverse Mercator is used for zones that are long north–south."),
   ("Universal Transverse Mercator (UTM)", False, "UTM is a worldwide system of 6°-wide zones, not a state plane projection."),
   ("Polyconic", False, "Polyconic was used for old topographic quadrangles, not state plane zones."),
   ("Lambert conformal conic", True, "A cone touching along parallels keeps scale error small along an east–west zone.")],
  """State plane zones are kept small enough that the grid scale factor stays within about 1 part in 10,000.

- **Lambert conformal conic:** zones long east–west (Tennessee, Pennsylvania).
- **Transverse Mercator:** zones long north–south (Vermont, Illinois).
- **Oblique Mercator:** one skewed zone, the Alaska panhandle.""")

# =====================================================================
# Leveling
# =====================================================================

# 21. Differential leveling
bm, bs1, fs1, bs2, fs2 = 352.18, 5.42, 3.17, 2.86, 8.04
elevB = bm + bs1 - fs1 + bs2 - fs2
FIGURES["surv-level.svg"] = svg(500, 230,
    line(20, 190, 480, 190, "thin"),
    rect(40, 120, 8, 70, "#fff"), text(44, 112, "BM"),
    rect(240, 140, 8, 50, "#fff"), text(244, 132, "TP1"),
    rect(440, 100, 8, 90, "#fff"), text(444, 92, "B"),
    line(140, 190, 140, 78), line(130, 78, 150, 78), circle(140, 74, 4, "#111"),
    line(340, 190, 340, 60), line(330, 60, 350, 60), circle(340, 56, 4, "#111"),
    line(48, 126, 140, 74, "dash"), line(140, 74, 240, 146, "dash"),
    line(248, 140, 340, 56, "dash"), line(340, 56, 440, 104, "dash"),
    text(86, 92, "BS 5.42", "end", "s"), text(196, 102, "FS 3.17", "start", "s"),
    text(286, 88, "BS 2.86", "end", "s"), text(396, 70, "FS 8.04", "start", "s"),
    text(44, 214, "Elev. 352.18 ft", "start", "s"))
FIGURES["surv-level.svg"] = FIGURES["surv-level.svg"].replace("\n\n", "\n")
q(21, LEVEL, 3,
  "A level run starts at a benchmark with elevation 352.18 ft, as shown. Readings: BS 5.42 on the BM, FS 3.17 on TP1, BS 2.86 on TP1 and FS 8.04 on point B. The elevation of B is most nearly:",
  (elevB, f"Elev B = 352.18 + 5.42 − 3.17 + 2.86 − 8.04 = {elevB:.2f} ft."),
  [(bm - bs1 + fs1 - bs2 + fs2, "This swaps the signs: a backsight is added and a foresight is subtracted."),
   (bm + bs1 + fs1 + bs2 + fs2, "This adds every reading; foresights are subtracted."),
   (bm + bs1, "This is the height of instrument at the first setup, not the elevation of B.")],
  f"""HI = elevation + BS; elevation = HI − FS.

| Point | BS | HI | FS | Elevation |
|---|---|---|---|---|
| BM | 5.42 | {bm + bs1:.2f} | | 352.18 |
| TP1 | 2.86 | {bm + bs1 - fs1 + bs2:.2f} | 3.17 | {bm + bs1 - fs1:.2f} |
| B | | | 8.04 | {elevB:.2f} |

Check: ΣBS − ΣFS = 8.28 − 11.21 = −2.93 = {elevB:.2f} − 352.18.""",
  unit="ft", figure="surv-level.svg", fmt=f2)

# 22. Curvature and refraction
M22 = 4.0
q(22, LEVEL, 3,
  "Using the FE Reference Handbook's combined correction for earth curvature and atmospheric refraction, the correction for a sight 4,000 ft long is most nearly:",
  (0.0206 * M22 ** 2, f"h_cr = 0.0206M² with M in thousands of feet: 0.0206(4.0)² = {0.0206 * M22 ** 2:.3f} ft."),
  [(0.0206 * M22, "This leaves out the square; the correction grows with the square of the distance."),
   (0.0239 * M22 ** 2, "This is curvature alone (0.0239M²); refraction bends the sight back down and reduces it."),
   (0.0206 * (M22 * 10) ** 2, "This uses the distance in hundreds of feet; M is in thousands of feet.")],
  f"""\\[h_{{cr}} = 0.0206 M^2 = 0.0206(4.0)^2 = {0.0206 * M22 ** 2:.3f}\\ \\text{{ft}} \\qquad (M \\text{{ in thousands of feet}})\\]

In SI, \\(h_{{cr}} = 0.0675K^2\\) m with K in kilometers. Balancing backsight and foresight distances cancels this error in differential leveling.""",
  unit="ft", fmt=lambda x: f"{x:.3g}")

# 23. Elevation along a grade
e23, g23 = 245.30, -0.024
q(23, LEVEL, 2,
  "The elevation of a road centerline at station 12+00 is 245.30 ft, and the grade is −2.40%. The centerline elevation at station 15+50 is most nearly:",
  (e23 + g23 * 350, "The stations are 350 ft apart: 245.30 − 0.024(350) = 236.90 ft."),
  [(e23 - g23 * 350, "This climbs 8.40 ft; a −2.40% grade falls in the direction of increasing stations."),
   (e23 + g23 * 1550, "This measures 1,550 ft from station 0+00; the distance is from 12+00 to 15+50."),
   (e23 + g23 / 10 * 350, "This uses 0.0024 for 2.40%; 2.40% is 0.024 ft per ft.")],
  """Station 15+50 is 1,550 ft and 12+00 is 1,200 ft from the start, so they are 350 ft apart.

\\[\\text{elev} = 245.30 + (-0.024)(350) = 245.30 - 8.40 = 236.90\\ \\text{ft}\\]""",
  unit="ft", fmt=f2)

# 24. Adjusting a level loop
err24, L24, d24, elev24 = 0.024, 4.0, 1.5, 125.437
q(24, LEVEL, 4,
  "A level loop 4.0 km long closes on its starting benchmark with an error of +0.024 m (the computed elevation is too high). A point 1.5 km along the loop has an unadjusted elevation of 125.437 m. Distributing the error in proportion to distance, its adjusted elevation is most nearly:",
  (elev24 - err24 * d24 / L24, f"Correction = −0.024(1.5/4.0) = −0.009 m; adjusted = {elev24 - err24 * d24 / L24:.3f} m."),
  [(elev24 + err24 * d24 / L24, "This adds the correction; the computed elevations are too high, so subtract."),
   (elev24 - err24, "This applies the whole error at this point; only 1.5/4.0 of it has built up by here."),
   (elev24 - err24 * (L24 - d24) / L24, "This uses the remaining distance, 2.5 km, in place of the distance traveled.")],
  f"""The error builds up along the loop, so the correction at a point is proportional to the distance from the start:

\\[C = -e\\,\\frac{{d}}{{L}} = -0.024\\left(\\frac{{1.5}}{{4.0}}\\right) = -0.009\\ \\text{{m}}\\]

\\[\\text{{adjusted}} = 125.437 - 0.009 = {elev24 - err24 * d24 / L24:.3f}\\ \\text{{m}}\\]""",
  unit="m", fmt=f3)

# 25. Percent grade between two stations
e1, e2, s1, s2 = 512.40, 498.80, 300, 750
g25 = (e2 - e1) / (s2 - s1) * 100
q(25, LEVEL, 2,
  "Ground elevations are 512.40 ft at station 3+00 and 498.80 ft at station 7+50. The average grade between them is most nearly:",
  (g25, f"Grade = (498.80 − 512.40)/450 × 100 = {g25:.2f}%."),
  [(-g25, "This reverses the sign; the ground falls as the stations increase."),
   ((e2 - e1) / s2 * 100, "This divides by 750 ft, the station of the second point; the run is 750 − 300 = 450 ft."),
   ((e2 - e1) / (s2 - s1), "This leaves the grade as a decimal (ft per ft) and labels it a percent.")],
  f"""\\[G = \\frac{{\\Delta\\text{{elev}}}}{{\\Delta\\text{{station}}}} \\times 100 = \\frac{{498.80 - 512.40}}{{750 - 300}} \\times 100 = \\frac{{-13.60}}{{450}} \\times 100 = {g25:.2f}\\%\\]""",
  fmt=lambda x: f"{x:.3g}%".replace("-", "−"))


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them,
    and units such as kN·m as kN-m (KaTeX has no middle dot in \text)."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "-")
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 25, len(QUESTIONS)
    for e in QUESTIONS:
        e["explanation"] = tidy_math(e["explanation"])
    letters = Counter(next(c["label"] for c in e["choices"] if c["correct"]) for e in QUESTIONS)
    print(dict(sorted(letters.items())))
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
        print(f'{e["id"]}  {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:18]}  |  ' +
              "  ".join(c["text"][:14] for c in e["choices"]))
    assert max(letters.values()) <= 7 and min(letters.values()) >= 6, letters


if __name__ == "__main__":
    main()
