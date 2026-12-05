"""Build the Water Resources and Environmental Engineering question bank
(question_bank/wre_batch1.json) and its diagrams (static/figures/wre/wre-*.svg).

As in build_flm.py: every answer is computed from the given data, each wrong
choice is the result of a specific, common mistake (named in its rationale),
and numeric choices are listed in increasing order.

    python question_bank/sources/build_wre.py
"""

import json
import math
from pathlib import Path

from svg import (STEEL, WATER, arrow, fill, hatch, hdim, line, path, poly, rect, surface, svg, text, vdim)

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "wre"
OUT = ROOT / "question_bank" / "wre_batch1.json"

G = 9.81
GAMMA_W = 9.81  # kN/m^3

QUESTIONS = []
FIGURES = {}
SOIL = "#efe3cf"
CLAY = "#d9c7a7"


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}"


def sci(x, n=3):
    exp = int(math.floor(math.log10(abs(x))))
    mant = x / 10**exp
    return f"\\({mant:.{n - 1}f} \\times 10^{{{exp}}}\\)"


def _entry(num, skill, score, stem, explanation, figure, passage=""):
    entry = {
        "id": f"WRE-{num:04d}", "section": "FEC", "domain": "WRE", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if passage:
        entry["passage"] = passage
    if figure:
        entry["figure"] = f"wre/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig, passage=""):
    """`correct` is (value, rationale); `wrong` is a list of (value, rationale)."""
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"WRE-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, skill, score, stem, explanation, figure, passage)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


# ---------------------------------------------------------------------
# Small plotting helper for hydrographs and pump curves
# ---------------------------------------------------------------------

def axes(x0, y0, w, h, xlabel, ylabel, xticks=(), yticks=()):
    """Axes with origin at (x0, y0) in SVG coordinates. Ticks are (pixel, label)."""
    parts = [arrow(x0, y0, x0 + w + 12, y0, 1.2), arrow(x0, y0, x0, y0 - h - 12, 1.2),
             text(x0 + w / 2, y0 + 36, xlabel, cls="s")]
    parts.append(f'<text x="{x0 - 44}" y="{y0 - h / 2}" text-anchor="middle" class="s" '
                 f'transform="rotate(-90 {x0 - 44} {y0 - h / 2})">{ylabel}</text>')
    for px, lab in xticks:
        parts += [line(px, y0, px, y0 + 5, "thin"), text(px, y0 + 19, lab, cls="s")]
    for py, lab in yticks:
        parts += [line(x0 - 5, py, x0, py, "thin"), text(x0 - 9, py + 4, lab, "end", "s")]
    return "\n".join(parts)


def polyline(points, cls="o"):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" class="{cls}"/>'


# =====================================================================
# Basic hydrology
# =====================================================================

# 1. Rational Method with a weighted runoff coefficient
A_pave, C_pave, A_lawn, C_lawn, i1 = 4.0, 0.90, 8.0, 0.20, 60.0
A1 = A_pave + A_lawn
Cw = (A_pave * C_pave + A_lawn * C_lawn) / A1
Q1 = Cw * i1 * A1 / 360
FIGURES["wre-watershed.svg"] = svg(
    440, 230,
    path("M40,40 L300,30 L400,90 L380,190 L180,205 L50,170 Z", "o", "#f4f7ee"),
    path("M40,40 L170,35 L190,120 L120,180 L50,170 Z", "thin", "#dcdcdc"),
    text(105, 95, "Paved", cls="s"), text(105, 112, "4 ha, C = 0.90", cls="s"),
    text(270, 118, "Lawns and parks", "start", "s"), text(270, 135, "8 ha, C = 0.20", "start", "s"),
    path("M210,70 C230,130 300,170 380,188", "dash"),
    arrow(380, 190, 425, 205), text(425, 224, "Outlet", "end", "s"),
)
q(1, "Basic hydrology", 3,
  "The 12-ha watershed shown is 4 ha of pavement (C = 0.90) and 8 ha of lawns (C = 0.20). For a design rainfall intensity of 60 mm/h (for a duration equal to the time of concentration), the peak runoff by the Rational Method is most nearly:",
  (Q1, "Area-weighted C = (4 × 0.90 + 8 × 0.20)/12 = 0.433; Q = CiA/360 = 0.433(60)(12)/360 = 0.867 m³/s."),
  [(Q1 * 360, "This leaves out the 360 unit-conversion factor, which is needed with i in mm/h and A in hectares."),
   ((C_pave + C_lawn) / 2 * i1 * A1 / 360, "This averages the two C values (0.55) without weighting them by area."),
   (C_pave * i1 * A1 / 360, "This uses the pavement's C = 0.90 for the whole watershed.")],
  f"""**Area-weighted runoff coefficient:**

\\[C = \\frac{{\\sum C_i A_i}}{{\\sum A_i}} = \\frac{{0.90(4) + 0.20(8)}}{{12}} = {Cw:.3f}\\]

**Rational Method** (SI form, with \\(i\\) in mm/h and \\(A\\) in hectares, giving m³/s):

\\[Q = \\frac{{CiA}}{{360}} = \\frac{{{Cw:.3f}(60)(12)}}{{360}} = {Q1:.3f}\\ \\text{{m}}^3/\\text{{s}}\\]

The 360 comes from unit conversion: (mm/h)(ha) = (10⁻³ m)(10⁴ m²)/(3600 s) = 1/360 m³/s. In USCS, \\(Q = CiA\\) gives cfs directly from in./h and acres.""",
  unit="m³/s", figure="wre-watershed.svg")

# 2. Risk of exceedance over a design life
T2, n2 = 50, 25
risk = 1 - (1 - 1 / T2) ** n2
q(2, "Basic hydrology", 3,
  "A culvert is designed for the 50-year flood. The probability that the design flood is equaled or exceeded at least once during the culvert's 25-year design life is most nearly:",
  (risk, "Risk = 1 − (1 − 1/50)²⁵ = 1 − 0.98²⁵ = 0.397."),
  [(1 / T2, "This is the probability in any single year, not over 25 years."),
   (n2 / T2, "This adds the annual probabilities (25 × 0.02), which overstates the risk because exceedances can repeat."),
   ((1 - 1 / T2) ** n2, "This is the probability that the flood is *not* exceeded in 25 years.")],
  f"""The annual exceedance probability is \\(p = 1/T = 1/50 = 0.02\\). The chance of **no** exceedance in one year is \\(1 - p\\), and in \\(n\\) independent years it is \\((1 - p)^n\\). So:

\\[\\text{{Risk}} = 1 - \\left(1 - \\frac{{1}}{{T}}\\right)^n = 1 - (0.98)^{{25}} = 1 - {(1 - 1 / T2) ** n2:.3f} = {risk:.3f}\\]

About a 40% chance: a "50-year" flood is far from rare over a structure's life.""",
  fmt=lambda x: f"{x:.3f}")

# 3. SCS curve number runoff
P3, CN3 = 4.0, 80
S3 = 1000 / CN3 - 10
Q3 = (P3 - 0.2 * S3) ** 2 / (P3 + 0.8 * S3)
S3_bad = 1000 / CN3
q(3, "Basic hydrology", 5,
  "A 4.0-in. storm falls on a watershed with an NRCS (SCS) curve number of 80. The direct runoff depth is most nearly:",
  (Q3, "S = 1000/80 − 10 = 2.5 in.; Q = (4.0 − 0.5)²/(4.0 + 2.0) = 2.04 in."),
  [((P3 - 0.2 * S3_bad) ** 2 / (P3 + 0.8 * S3_bad), "This uses S = 1000/CN = 12.5 in., leaving out the − 10."),
   ((P3 - 0.2 * S3) ** 2 / (P3 + 0.2 * S3), "This uses P + 0.2S in the denominator instead of P + 0.8S."),
   (P3 ** 2 / (P3 + S3), "This leaves out the initial abstraction (0.2S) entirely.")],
  f"""**Potential maximum retention:**

\\[S = \\frac{{1000}}{{CN}} - 10 = \\frac{{1000}}{{80}} - 10 = 2.5\\ \\text{{in.}}\\]

The initial abstraction is \\(0.2S = 0.5\\) in. (rain lost before runoff starts). **Runoff depth:**

\\[Q = \\frac{{(P - 0.2S)^2}}{{P + 0.8S}} = \\frac{{(4.0 - 0.5)^2}}{{4.0 + 0.8(2.5)}} = \\frac{{12.25}}{{6.0}} = {Q3:.2f}\\ \\text{{in.}}\\]

The equation applies only when \\(P > 0.2S\\); otherwise there is no runoff.""",
  unit="in.")

# 4. Watershed area from a triangular unit hydrograph
tb4, qp4 = 10.0, 30.0   # h, m^3/s per cm
vol4 = 0.5 * tb4 * 3600 * qp4
area4 = vol4 / 0.01 / 1e6
x0, y0, w, h = 70, 190, 300, 140
FIGURES["wre-unit-hydrograph.svg"] = svg(
    420, 245,
    axes(x0, y0, w, h, "Time (h)", "Q (m³/s per cm)",
         xticks=[(x0, "0"), (x0 + 90, "3"), (x0 + 300, "10")], yticks=[(y0 - 120, "30")]),
    poly([(x0, y0), (x0 + 90, y0 - 120), (x0 + 300, y0)], "#e6eef8", "o"),
    line(x0, y0 - 120, x0 + 90, y0 - 120, "dash"), line(x0 + 90, y0, x0 + 90, y0 - 120, "dash"),
    text(x0 + 200, y0 - 95, "1-cm, 2-h unit hydrograph", "start", "s"),
    left=20,
)
q(4, "Basic hydrology", 6,
  "The 2-hour unit hydrograph for a watershed is triangular, as shown, with a peak of 30 m³/s per cm of runoff and a base of 10 h. The drainage area of the watershed is most nearly:",
  (area4, "Volume under the hydrograph = ½(10 × 3600 s)(30) = 540,000 m³ = 1 cm over the area, so A = 540,000/0.01 = 5.4 × 10⁷ m² = 54 km²."),
  [(vol4 / 1e6, "This sets the volume equal to the area without dividing by the 1-cm (0.01 m) runoff depth."),
   (2 * area4, "This takes the volume as base × peak, leaving out the ½ for a triangle."),
   (vol4 / 0.001 / 1e6, "This divides by 1 mm (0.001 m) instead of 1 cm (0.01 m).")],
  f"""A unit hydrograph is the runoff from **exactly 1 cm** (or 1 in.) of excess rainfall spread uniformly over the watershed. So the volume under it equals the watershed area times 1 cm.

**Volume under the triangle:**

\\[V = \\tfrac{{1}}{{2}}(t_b)(Q_p) = \\tfrac{{1}}{{2}}(10 \\times 3600\\ \\text{{s}})(30\\ \\text{{m}}^3/\\text{{s}}) = 540{{,}}000\\ \\text{{m}}^3\\]

**Area:**

\\[A = \\frac{{V}}{{0.01\\ \\text{{m}}}} = 5.4 \\times 10^7\\ \\text{{m}}^2 = {area4:.0f}\\ \\text{{km}}^2\\]""",
  unit="km²")

# =====================================================================
# Basic hydraulics (open channels)
# =====================================================================

# 5. Manning's equation, rectangular channel
b5, y5, n5, S5 = 3.0, 1.2, 0.015, 0.001
A5, P5 = b5 * y5, b5 + 2 * y5
R5 = A5 / P5
Q5 = A5 / n5 * R5 ** (2 / 3) * S5 ** 0.5
FIGURES["wre-channel.svg"] = svg(
    420, 222,
    fill(110, 70, 200, 90, WATER), line(110, 30, 110, 160), line(110, 160, 310, 160), line(310, 160, 310, 30),
    hatch(96, 30, 14, 144), hatch(310, 30, 14, 144), hatch(96, 160, 228, 14),
    line(110, 70, 310, 70, "thin"), surface(250, 70),
    vdim(350, 70, 160, "y = 1.2 m", ext=318), hdim(190, 110, 310, "b = 3.0 m", below=True),
    text(210, 120, "n = 0.015", cls="s"), text(210, 138, "S = 0.001", cls="s"),
)
q(5, "Basic hydraulics", 4,
  "The rectangular concrete channel shown is 3.0 m wide and flows 1.2 m deep. Manning's n is 0.015, and the channel slope is 0.001. The flow rate is most nearly:",
  (Q5, "A = 3.6 m², P = 5.4 m, R = 0.667 m; Q = (1/0.015)(3.6)(0.667)^(2/3)(0.001)^(1/2) = 5.79 m³/s."),
  [(A5 / n5 * R5 ** (2 / 3) * S5, "This uses S instead of S^(1/2)."),
   (A5 / n5 * (A5 / (2 * b5 + 2 * y5)) ** (2 / 3) * S5 ** 0.5, "This includes the free-surface width in the wetted perimeter. Only the wetted boundary counts."),
   (A5 / n5 * y5 ** (2 / 3) * S5 ** 0.5, "This uses the depth (1.2 m) as the hydraulic radius.")],
  f"""**Geometry:** \\(A = by = 3.0(1.2) = 3.6\\ \\text{{m}}^2\\). The wetted perimeter is the bottom plus two sides (not the free surface): \\(P = 3.0 + 2(1.2) = 5.4\\ \\text{{m}}\\). So \\(R = A/P = {R5:.3f}\\ \\text{{m}}\\).

**Manning (SI):**

\\[Q = \\frac{{1}}{{n}} A R^{{2/3}} S^{{1/2}} = \\frac{{1}}{{0.015}}(3.6)({R5:.3f})^{{2/3}}(0.001)^{{1/2}} = {Q5:.2f}\\ \\text{{m}}^3/\\text{{s}}\\]

In USCS units the constant is 1.486 instead of 1.0.""",
  unit="m³/s", figure="wre-channel.svg")

# 6. Critical depth in a rectangular channel
Q6, b6 = 12.0, 4.0
q6 = Q6 / b6
yc6 = (q6 ** 2 / G) ** (1 / 3)
q(6, "Basic hydraulics", 4,
  "A rectangular channel 4.0 m wide carries 12 m³/s. The critical depth is most nearly:",
  (yc6, "q = 12/4 = 3.0 m²/s; y_c = (q²/g)^(1/3) = (9/9.81)^(1/3) = 0.972 m."),
  [((q6 / G) ** (1 / 3), "This uses q instead of q² in y_c = (q²/g)^(1/3)."),
   ((q6 ** 2) ** (1 / 3), "This leaves out g."),
   ((Q6 ** 2 / G) ** (1 / 3), "This uses the total flow Q instead of the flow per unit width q = Q/b.")],
  f"""For a rectangular channel, use the flow per unit width, \\(q = Q/b = 12/4 = 3.0\\ \\text{{m}}^2/\\text{{s}}\\).

\\[y_c = \\left(\\frac{{q^2}}{{g}}\\right)^{{1/3}} = \\left(\\frac{{3.0^2}}{{9.81}}\\right)^{{1/3}} = {yc6:.3f}\\ \\text{{m}}\\]

At critical depth the specific energy is a minimum, \\(E_c = 1.5\\,y_c\\), and the Froude number is 1. Deeper flow is subcritical; shallower flow is supercritical.""",
  unit="m")

# 7. Hydraulic jump
y7, V7 = 0.40, 6.0
Fr7 = V7 / math.sqrt(G * y7)
y7b = y7 / 2 * (math.sqrt(1 + 8 * Fr7 ** 2) - 1)
FIGURES["wre-jump.svg"] = svg(
    500, 190,
    path("M20,140 L180,140 C210,140 225,70 260,62 L480,62 L480,160 L20,160 Z", "thin", WATER),
    path("M180,140 C200,128 205,95 215,95 C225,85 235,105 245,80 C252,70 258,66 262,62", "thin"),
    line(20, 160, 480, 160), hatch(20, 160, 460, 12),
    arrow(40, 150, 120, 150), text(80, 130, "V₁ = 6.0 m/s", cls="s"),
    vdim(10, 140, 160, "y₁ = 0.40 m", side="left", ext=20), vdim(430, 62, 160, "y₂ = ?", side="left"),
    text(220, 40, "Hydraulic jump", cls="s"),
    left=100,
)
q(7, "Basic hydraulics", 6,
  "Water flows at 6.0 m/s and 0.40 m deep in a wide rectangular channel, and a hydraulic jump forms, as shown. The depth just downstream of the jump is most nearly:",
  (y7b, "Fr₁ = 6/√(9.81 × 0.40) = 3.03; y₂ = (0.40/2)(√(1 + 8 × 3.03²) − 1) = 1.53 m."),
  [(y7 / 2 * (math.sqrt(1 + 8 * Fr7) - 1), "This uses Fr₁ instead of Fr₁² under the square root."),
   (y7 * Fr7, "This multiplies the upstream depth by the Froude number, which is not the jump equation."),
   (y7 * (math.sqrt(1 + 8 * Fr7 ** 2) - 1), "This leaves out the ½ in the conjugate-depth equation.")],
  f"""**Upstream Froude number:**

\\[Fr_1 = \\frac{{V_1}}{{\\sqrt{{g y_1}}}} = \\frac{{6.0}}{{\\sqrt{{9.81(0.40)}}}} = {Fr7:.2f}\\]

It is supercritical (\\(Fr_1 > 1\\)), so a jump is possible. **Conjugate (sequent) depth:**

\\[y_2 = \\frac{{y_1}}{{2}}\\left(\\sqrt{{1 + 8Fr_1^2}} - 1\\right) = \\frac{{0.40}}{{2}}\\left(\\sqrt{{1 + 8({Fr7:.2f})^2}} - 1\\right) = {y7b:.2f}\\ \\text{{m}}\\]

Energy lost in the jump: \\((y_2 - y_1)^3/(4y_1y_2) = {(y7b - y7) ** 3 / (4 * y7 * y7b):.2f}\\ \\text{{m}}\\).""",
  unit="m", figure="wre-jump.svg")

# =====================================================================
# Pumps
# =====================================================================

# 8. Brake horsepower (USCS)
gpm8, H8, eta8 = 1500.0, 150.0, 0.78
cfs8 = gpm8 / 448.8
bhp8 = 62.4 * cfs8 * H8 / eta8 / 550
q(8, "Pumps", 3,
  "A pump delivers 1,500 gpm of water against a total dynamic head of 150 ft. The pump efficiency is 78%. The brake horsepower required is most nearly:",
  (bhp8, "Q = 1500/448.8 = 3.34 cfs; P = 62.4(3.34)(150)/(0.78 × 550) = 72.9 hp."),
  [(62.4 * cfs8 * H8 * eta8 / 550, "This multiplies by the efficiency. A pump needs more input power than it delivers, so divide."),
   (62.4 * cfs8 * H8 / 550, "This is the water horsepower, the power delivered to the water, without the efficiency."),
   (62.4 * (gpm8 / 7.48) * H8 / eta8 / 550, "This converts gallons to cubic feet but leaves the flow per minute instead of per second.")],
  f"""**Flow in cfs:** \\(Q = 1500/448.8 = {cfs8:.3f}\\ \\text{{ft}}^3/\\text{{s}}\\) (1 cfs = 448.8 gpm).

**Brake (input) power:**

\\[P = \\frac{{\\gamma Q H}}{{\\eta}} = \\frac{{62.4({cfs8:.3f})(150)}}{{0.78}} = {62.4 * cfs8 * H8 / eta8:,.0f}\\ \\text{{ft}}\\cdot\\text{{lbf/s}}\\]

\\[\\frac{{{62.4 * cfs8 * H8 / eta8:,.0f}}}{{550}} = {bhp8:.1f}\\ \\text{{hp}}\\]

Handy shortcut: \\(\\text{{hp}} = Q_{{gpm}} H_{{ft}}/(3960\\,\\eta)\\) for water.""",
  unit="hp")

# 9. Affinity laws
N1, N2, P9 = 1750.0, 1450.0, 25.0
P9b = P9 * (N2 / N1) ** 3
q(9, "Pumps", 4,
  "A centrifugal pump running at 1,750 rpm delivers 0.05 m³/s at a head of 40 m and draws 25 kW. If the speed is reduced to 1,450 rpm, the power drawn is most nearly:",
  (P9b, "Power varies with speed cubed: 25(1450/1750)³ = 14.2 kW."),
  [(P9 * (N2 / N1) ** 2, "This uses the square of the speed ratio, which is the rule for head."),
   (P9 * (N2 / N1), "This uses the speed ratio to the first power, which is the rule for flow."),
   (P9 * (N1 / N2) ** 3, "This inverts the speed ratio, so the power goes up instead of down.")],
  f"""**Affinity laws** for one pump at different speeds:

\\[\\frac{{Q_2}}{{Q_1}} = \\frac{{N_2}}{{N_1}} \\qquad \\frac{{H_2}}{{H_1}} = \\left(\\frac{{N_2}}{{N_1}}\\right)^2 \\qquad \\frac{{P_2}}{{P_1}} = \\left(\\frac{{N_2}}{{N_1}}\\right)^3\\]

\\[P_2 = 25\\left(\\frac{{1450}}{{1750}}\\right)^3 = 25({(N2 / N1) ** 3:.3f}) = {P9b:.1f}\\ \\text{{kW}}\\]

The same exponents apply to a change in impeller diameter (at constant speed), approximately.""",
  unit="kW")

# 10. Operating point from pump and system curves
Q10 = math.sqrt((50 - 20) / 3000)
x0, y0, w, h = 80, 230, 320, 180
sx, sy = w / 0.25, h / 60  # px per m^3/s, px per m
pump = [(x0 + qq * sx, y0 - (50 - 1000 * qq ** 2) * sy) for qq in [i * 0.01 for i in range(0, 23)]]
syst = [(x0 + qq * sx, y0 - (20 + 2000 * qq ** 2) * sy) for qq in [i * 0.005 for i in range(0, 30)]]
FIGURES["wre-pump-curves.svg"] = svg(
    480, 285,
    axes(x0, y0, w, h, "Flow, Q (m³/s)", "Head, H (m)",
         xticks=[(x0 + v * sx, f"{v:g}") for v in (0, 0.05, 0.10, 0.15, 0.20, 0.25)],
         yticks=[(y0 - v * sy, str(v)) for v in (20, 40, 60)]),
    *[line(x0, y0 - v * sy, x0 + w, y0 - v * sy, "dash") for v in (20, 40, 60)],
    polyline(pump), polyline(syst),
    text(x0 + 0.17 * sx, y0 - 30 * sy, "Pump: H = 50 − 1000Q²", "start", "s"),
    text(x0 + 0.15 * sx + 8, y0 - 53.5 * sy, "System: H = 20 + 2000Q²", "start", "s"),
    left=10,
)
q(10, "Pumps", 5,
  "The curves for a pump and the pipeline it serves are shown, with H in meters and Q in m³/s. The pump curve is \\(H = 50 - 1000Q^2\\), and the system curve is \\(H = 20 + 2000Q^2\\). The flow delivered is most nearly:",
  (Q10 * 1000, "Set the curves equal: 50 − 1000Q² = 20 + 2000Q², so Q² = 30/3000 and Q = 0.100 m³/s = 100 L/s."),
  [(math.sqrt(50 / 3000) * 1000, "This leaves out the 20-m static lift in the system curve."),
   (math.sqrt(30 / 1000) * 1000, "This sets the pump head equal to the static lift alone (20 m), ignoring friction in the system."),
   (math.sqrt(50 / 1000) * 1000, "This is the pump's runout flow (H = 0), not the operating point.")],
  f"""The pump operates where it supplies exactly the head the system needs, at the **intersection** of the curves:

\\[50 - 1000Q^2 = 20 + 2000Q^2 \\quad\\Rightarrow\\quad 3000Q^2 = 30 \\quad\\Rightarrow\\quad Q = {Q10:.3f}\\ \\text{{m}}^3/\\text{{s}} = {Q10 * 1000:.0f}\\ \\text{{L/s}}\\]

The operating head is \\(H = 50 - 1000(0.1)^2 = 40\\ \\text{{m}}\\). The system curve's 20 m is the static lift; the \\(2000Q^2\\) term is friction and minor losses.""",
  unit="L/s", figure="wre-pump-curves.svg")

# =====================================================================
# Water distribution systems
# =====================================================================

# 11. Pressure at a node fed by an elevated tank
el_ws, el_node, hl11 = 150.0, 105.0, 8.0
p11 = GAMMA_W * (el_ws - el_node - hl11)
FIGURES["wre-tank-node.svg"] = svg(
    480, 260,
    rect(60, 40, 70, 50, WATER), line(60, 40, 130, 40), surface(95, 50), line(95, 90, 95, 200),
    line(80, 90, 70, 220, "thin"), line(110, 90, 120, 220, "thin"),
    text(140, 52, "El. 150 m (water surface)", "start", "s"),
    line(95, 200, 420, 215), text(260, 198, "Head loss to J = 8 m", cls="s"),
    hatch(20, 220, 440, 12), line(20, 220, 460, 220, "thin"),
    path("M415,215 a5,5 0 1,0 10,0 a5,5 0 1,0 -10,0", "o", "#111"), text(420, 245, "Junction J, El. 105 m", cls="s"),
    left=10,
)
q(11, "Water distribution systems", 3,
  "An elevated tank with its water surface at El. 150 m supplies junction J at El. 105 m, as shown. At the design flow, the head loss between the tank and J is 8 m. The pressure at J is most nearly:",
  (p11, "Available head = 150 − 105 − 8 = 37 m; p = 9.81(37) = 363 kPa."),
  [(GAMMA_W * (el_ws - el_node), "This leaves out the 8-m head loss, which is the static (no-flow) pressure."),
   (GAMMA_W * (el_ws - el_node + hl11), "This adds the head loss instead of subtracting it."),
   (GAMMA_W * (el_ws - el_node - hl11) / 6.895, "This converts the answer to psi (52.6 psi), but the choices are in kPa.")],
  f"""**Energy equation** from the tank surface (p = 0, V ≈ 0) to J (velocity head negligible):

\\[150 = 105 + \\frac{{p_J}}{{\\gamma}} + 8 \\quad\\Rightarrow\\quad \\frac{{p_J}}{{\\gamma}} = 37\\ \\text{{m}}\\]

\\[p_J = 9.81(37) = {p11:.0f}\\ \\text{{kPa}}\\ (\\approx {p11 / 6.895:.0f}\\ \\text{{psi}})\\]

That is within the usual distribution range of about 35–80 psi (240–550 kPa).""",
  unit="kPa", figure="wre-tank-node.svg")

# 12. Hardy Cross correction for one loop
k12 = {"AB": 200, "BC": 300, "CA": 150}
Q12 = {"AB": 0.10, "BC": 0.05, "CA": -0.12}
h12 = {p: k12[p] * Q12[p] * abs(Q12[p]) for p in k12}
sum_h, sum_d = sum(h12.values()), sum(2 * k12[p] * abs(Q12[p]) for p in k12)
dQ12 = -sum_h / sum_d
FIGURES["wre-loop.svg"] = svg(
    420, 250,
    line(80, 60, 340, 60), line(340, 60, 210, 210), line(210, 210, 80, 60),
    *[path(f"M{x - 5},{y} a5,5 0 1,0 10,0 a5,5 0 1,0 -10,0", "o", "#111") for x, y in ((80, 60), (340, 60), (210, 210))],
    text(68, 52, "A", "end"), text(352, 52, "B", "start"), text(210, 232, "C"),
    text(210, 48, "AB: k = 200, Q = 0.10 →", cls="s"),
    text(290, 145, "BC: k = 300,", "start", "s"), text(290, 161, "Q = 0.05", "start", "s"),
    text(130, 145, "CA: k = 150,", "end", "s"), text(130, 161, "Q = 0.12 (C to A)", "end", "s"),
    '<path d="M188,128 A24,24 0 1,1 212,152" fill="none" stroke="#111" stroke-width="1.2" marker-end="url(#a)"/>',
    text(212, 133, "+", cls="s"),
    left=10,
)
q(12, "Water distribution systems", 8,
  "The single pipe loop shown has head losses \\(h = kQ|Q|\\) (h in m, Q in m³/s). Assumed flows are 0.10 m³/s from A to B, 0.05 m³/s from B to C, and 0.12 m³/s from C to A. Taking clockwise flow as positive, the first Hardy Cross flow correction, ΔQ, is most nearly:",
  (dQ12, "Σh = 2.00 + 0.75 − 2.16 = 0.59 m; Σ2k|Q| = 106; ΔQ = −0.59/106 = −0.0056 m³/s."),
  [(-sum(abs(v) for v in h12.values()) / sum_d, "This adds the head losses without their signs (Σ|h|), so counterclockwise losses don't cancel."),
   (-sum_h / (sum_d / 2), "This leaves out the 2 in the denominator, Σ2k|Q| (for h ∝ Q², n = 2)."),
   (sum_h / sum_d, "This drops the minus sign, so the correction moves the flows the wrong way.")],
  f"""Around any closed loop the head losses must sum to zero. **Signed losses** (clockwise positive):

\\[h_{{AB}} = 200(0.10)^2 = 2.00 \\qquad h_{{BC}} = 300(0.05)^2 = 0.75 \\qquad h_{{CA}} = -150(0.12)^2 = -2.16\\]

\\[\\sum h = {sum_h:.2f}\\ \\text{{m}} \\qquad \\sum 2k|Q| = 2(20 + 15 + 18) = {sum_d:.0f}\\]

**Hardy Cross correction** (for \\(h = kQ^n\\), the denominator is \\(n\\sum |h/Q| = \\sum 2k|Q|\\)):

\\[\\Delta Q = -\\frac{{\\sum h}}{{\\sum 2k|Q|}} = -\\frac{{{sum_h:.2f}}}{{{sum_d:.0f}}} = {dQ12:.4f}\\ \\text{{m}}^3/\\text{{s}}\\]

The clockwise loss is too large, so the clockwise flows shrink: AB becomes 0.0944, BC 0.0444, and CA (counterclockwise) grows to 0.1256 m³/s. Repeat until ΔQ is negligible.""",
  unit="m³/s", figure="wre-loop.svg", fmt=lambda x: f"{x:+.4f}".replace("-", "−"))

# =====================================================================
# Flood control
# =====================================================================

# 13. Detention storage from triangular hydrographs
Qi13, Qo13, tb13 = 12.0, 5.0, 3.0
V13 = 0.5 * tb13 * 3600 * (Qi13 - Qo13)
x0, y0, w, h = 70, 210, 330, 160
sx, sy = w / 3.5, h / 13
FIGURES["wre-detention.svg"] = svg(
    450, 265,
    axes(x0, y0, w, h, "Time (h)", "Q (m³/s)",
         xticks=[(x0 + t * sx, str(t)) for t in (0, 1, 2, 3)], yticks=[(y0 - v * sy, str(v)) for v in (5, 12)]),
    poly([(x0, y0), (x0 + 1 * sx, y0 - 12 * sy), (x0 + 3 * sx, y0)], "#e6eef8", "o"),
    polyline([(x0, y0), (x0 + 1.6 * sx, y0 - 5 * sy), (x0 + 3.0 * sx, y0 - 1.0 * sy), (x0 + 3.4 * sx, y0 - 0.2 * sy)], "dash"),
    line(x0, y0 - 5 * sy, x0 + 3.3 * sx, y0 - 5 * sy, "thin"),
    text(x0 + 1 * sx + 8, y0 - 12 * sy - 6, "Inflow (post-development)", "start", "s"),
    text(x0 + 2.0 * sx + 14, y0 - 5 * sy - 8, "Allowed outflow = 5 m³/s", "start", "s"),
    left=10,
)
q(13, "Flood control", 5,
  "A detention pond must limit the peak outflow to 5 m³/s. The post-development inflow hydrograph is triangular, peaking at 12 m³/s at 1 h, with a 3-h base, as shown. Using the simplified triangular-hydrograph method (storage = ½ × base × difference in peaks), the required storage is most nearly:",
  (V13, "V = ½(3 × 3600 s)(12 − 5) = 37,800 m³."),
  [(0.5 * tb13 * 3600 * Qo13, "This uses the outflow peak (5 m³/s) instead of the difference in peaks."),
   (0.5 * tb13 * 3600 * Qi13, "This is the whole inflow volume. Only the part above the allowed outflow must be stored."),
   (0.5 * tb13 * 60 * (Qi13 - Qo13), "This converts the base time to minutes instead of seconds, while Q is in m³/s.")],
  f"""Storage is the area between the inflow and outflow hydrographs. The quick approximation treats it as a triangle with the inflow's base and a height equal to the difference in peaks:

\\[V_s = \\tfrac{{1}}{{2}}\\,t_b\\,(Q_{{p,in}} - Q_{{p,out}}) = \\tfrac{{1}}{{2}}(3 \\times 3600)(12 - 5) = {V13:,.0f}\\ \\text{{m}}^3\\]

A final design would route the inflow through the pond (level-pool or storage-indication routing) to confirm the peak outflow.""",
  unit="m³", figure="wre-detention.svg")

# 14. Spillway head from the weir equation
Q14, C14, L14 = 100.0, 2.2, 25.0
H14 = (Q14 / (C14 * L14)) ** (2 / 3)
q(14, "Flood control", 4,
  "An overflow spillway with a crest length of 25 m and a discharge coefficient C = 2.2 (SI, for \\(Q = CLH^{3/2}\\)) must pass the 100-year flood of 100 m³/s. The head on the crest is most nearly:",
  (H14, "H = [Q/(CL)]^(2/3) = (100/55)^(2/3) = 1.49 m."),
  [((Q14 / (C14 * L14)) ** 0.5, "This takes the square root of Q/(CL) instead of raising it to the 2/3 power."),
   (Q14 / (C14 * L14), "This treats Q as proportional to H, leaving out the 3/2 exponent."),
   ((Q14 / (C14 * L14)) ** 1.5, "This raises Q/(CL) to the 3/2 power instead of the 2/3 power.")],
  f"""Solve the weir equation for the head:

\\[Q = CLH^{{3/2}} \\quad\\Rightarrow\\quad H = \\left(\\frac{{Q}}{{CL}}\\right)^{{2/3}} = \\left(\\frac{{100}}{{2.2(25)}}\\right)^{{2/3}} = ({Q14 / (C14 * L14):.3f})^{{2/3}} = {H14:.2f}\\ \\text{{m}}\\]

The dam's crest must sit above the spillway crest by this head plus freeboard for waves.

The FE Reference Handbook lists C = 1.84 (SI) for a sharp-crested rectangular weir. An overflow spillway is shaped to pass more flow, so its C is higher. When a problem gives C, use the value given.""",
  unit="m")

# =====================================================================
# Stormwater collection and drainage
# =====================================================================

# 15. Full-pipe capacity of a storm sewer
D15, n15, S15 = 0.60, 0.013, 0.005
A15, R15 = math.pi * D15 ** 2 / 4, D15 / 4
Q15 = A15 / n15 * R15 ** (2 / 3) * S15 ** 0.5
q(15, "Stormwater collection and drainage", 4,
  "A 600-mm concrete storm sewer (n = 0.013) is laid on a slope of 0.5%. Its capacity flowing full is most nearly:",
  (Q15, "R = D/4 = 0.15 m; V = (1/0.013)(0.15)^(2/3)(0.005)^(1/2) = 1.54 m/s; Q = 0.283(1.54) = 0.435 m³/s."),
  [(1.486 * Q15, "This uses the USCS constant 1.486 with SI units."),
   (A15 / n15 * D15 ** (2 / 3) * S15 ** 0.5, "This uses the diameter as the hydraulic radius. For a full pipe, R = D/4."),
   (math.pi * D15 ** 2 / n15 * R15 ** (2 / 3) * S15 ** 0.5, "This uses A = πD² instead of πD²/4.")],
  f"""For a circular pipe flowing full, \\(A = \\pi D^2/4 = {A15:.4f}\\ \\text{{m}}^2\\) and \\(R = A/P = D/4 = 0.15\\ \\text{{m}}\\). The slope is 0.5% = 0.005.

\\[V = \\frac{{1}}{{n}}R^{{2/3}}S^{{1/2}} = \\frac{{1}}{{0.013}}(0.15)^{{2/3}}(0.005)^{{1/2}} = {Q15 / A15:.2f}\\ \\text{{m/s}}\\]

\\[Q = AV = {A15:.4f}({Q15 / A15:.2f}) = {Q15:.3f}\\ \\text{{m}}^3/\\text{{s}}\\]

The velocity exceeds the usual 0.6 m/s (2 ft/s) minimum for self-cleaning.""",
  unit="m³/s")

# 16. Culvert headwater under outlet control
D16, L16, n16, ke16, Q16 = 1.2, 40.0, 0.012, 0.5, 3.0
A16, R16 = math.pi * D16 ** 2 / 4, D16 / 4
V16 = Q16 / A16
hv16 = V16 ** 2 / (2 * G)
fr16 = 2 * G * n16 ** 2 * L16 / R16 ** (4 / 3)
H16 = (1 + ke16 + fr16) * hv16
FIGURES["wre-culvert.svg"] = svg(
    520, 250,
    poly([(20, 90), (205, 90), (150, 200), (20, 200)], WATER, "thin"), line(20, 90, 205, 90, "thin"), surface(60, 90),
    poly([(370, 140), (500, 140), (500, 200), (400, 200)], WATER, "thin"), line(370, 140, 500, 140, "thin"), surface(460, 140),
    poly([(150, 200), (220, 60), (330, 60), (400, 200)], SOIL, "o"), line(220, 60, 330, 60),
    rect(130, 160, 290, 40, WATER), arrow(240, 180, 310, 180, 1.2),
    hatch(20, 200, 480, 14), line(20, 200, 500, 200),
    line(400, 90, 495, 90, "dash"), vdim(485, 90, 140, "H", side="left"),
    text(275, 50, "Roadway", cls="s"), text(275, 120, "Embankment", cls="s"),
    text(75, 140, "Headwater", cls="s"), text(260, 236, "Barrel: D = 1.2 m, L = 40 m, n = 0.012, flowing full", cls="s"),
    text(445, 175, "Tailwater", cls="s"),
)
q(16, "Stormwater collection and drainage", 8,
  "A 1.2-m-diameter concrete culvert 40 m long (n = 0.012, entrance loss coefficient \\(k_e = 0.5\\)) flows full under outlet control, carrying 3.0 m³/s, as shown. The difference H between the headwater and tailwater levels is most nearly:",
  (H16, "V = 3.0/1.131 = 2.65 m/s, V²/2g = 0.359 m; friction term 2gn²L/R^(4/3) = 0.563; H = (1 + 0.5 + 0.563)(0.359) = 0.740 m."),
  [((ke16 + fr16) * hv16, "This leaves out the exit loss (1.0 velocity head) at the outlet."),
   ((1 + ke16) * hv16, "This leaves out pipe friction."),
   ((1 + ke16 + fr16) * V16 ** 2 / G, "This uses V²/g instead of V²/2g for the velocity head.")],
  f"""Under outlet control with the barrel flowing full, the head difference covers the entrance loss, friction, and the exit loss:

\\[H = \\left(1 + k_e + \\frac{{2g n^2 L}}{{R^{{4/3}}}}\\right)\\frac{{V^2}}{{2g}}\\]

**Velocity head:** \\(A = \\pi(1.2)^2/4 = {A16:.3f}\\ \\text{{m}}^2\\), \\(V = 3.0/{A16:.3f} = {V16:.2f}\\ \\text{{m/s}}\\), \\(V^2/2g = {hv16:.3f}\\ \\text{{m}}\\).

**Friction term** (\\(R = D/4 = 0.30\\ \\text{{m}}\\)): \\(\\dfrac{{2(9.81)(0.012)^2(40)}}{{(0.30)^{{4/3}}}} = {fr16:.3f}\\)

\\[H = (1 + 0.5 + {fr16:.3f})({hv16:.3f}) = {H16:.3f}\\ \\text{{m}}\\]

The friction term is Manning's equation rewritten in velocity heads.""",
  unit="m", figure="wre-culvert.svg")

# =====================================================================
# Groundwater
# =====================================================================

# 17. Seepage velocity and travel time
K17, dh17, L17, ne17 = 15.0, 0.60, 300.0, 0.25
i17 = dh17 / L17
v17 = K17 * i17 / ne17
t17 = L17 / v17 / 365
q(17, "Groundwater", 5,
  "Groundwater heads in two monitoring wells 300 m apart are 25.0 m and 24.4 m. The aquifer's hydraulic conductivity is 15 m/day and its effective porosity is 0.25. The time for a conservative contaminant to travel between the wells is most nearly:",
  (t17, "i = 0.6/300 = 0.002; seepage velocity v = Ki/n = 15(0.002)/0.25 = 0.12 m/day; t = 300/0.12 = 2,500 days = 6.85 years."),
  [(L17 / v17, "This is the travel time in days (2,500), not years."),
   (L17 / (K17 * i17 * ne17) / 365,
    "This multiplies the Darcy velocity by the porosity instead of dividing by it."),
   (L17 / (K17 * i17) / 365, "This uses the Darcy velocity (Ki), which is slower than the actual velocity in the pores.")],
  f"""**Hydraulic gradient:** \\(i = \\Delta h/L = (25.0 - 24.4)/300 = {i17}\\).

The **Darcy velocity** \\(Ki\\) is a flow per unit of *total* area. Water moves only through the pores, so the actual average (seepage) velocity is faster:

\\[v_s = \\frac{{Ki}}{{n_e}} = \\frac{{15(0.002)}}{{0.25}} = {v17:.2f}\\ \\text{{m/day}}\\]

\\[t = \\frac{{L}}{{v_s}} = \\frac{{300}}{{{v17:.2f}}} = {L17 / v17:,.0f}\\ \\text{{days}} = {t17:.2f}\\ \\text{{years}}\\]""",
  unit="years")

# 18. Confined aquifer, Thiem equation for K
Q18, b18, r1, r2, s1, s2 = 0.030, 20.0, 15.0, 60.0, 3.2, 1.8
dh18 = s1 - s2
K18 = Q18 * math.log(r2 / r1) / (2 * math.pi * b18 * dh18)
FIGURES["wre-confined-well.svg"] = svg(
    540, 300,
    fill(20, 140, 500, 90, WATER), hatch(20, 230, 500, 14), line(20, 230, 520, 230),
    poly([(20, 112), (520, 112), (520, 140), (20, 140)], CLAY, "thin"), poly([(20, 60), (520, 60), (520, 112), (20, 112)], SOIL, "thin"),
    line(20, 60, 520, 60), text(470, 130, "Confining layer", "middle", "s"), text(300, 195, "Confined aquifer", "middle", "s"),
    rect(54, 30, 12, 200, "#fff"), arrow(60, 30, 60, 8),
    rect(212, 40, 6, 100, "#fff", "thin"), rect(392, 40, 6, 100, "#fff", "thin"),
    path("M70,96 C120,60 170,50 215,46 C280,40 340,36 395,34 L520,30", "dash"),
    text(250, 24, "Piezometric surface", "start", "s"), text(72, 20, "Q = 0.030 m³/s", "start", "s"),
    vdim(498, 140, 230, "b = 20 m", side="left"),
    hdim(258, 60, 215, "r₁ = 15 m", below=True), hdim(282, 60, 395, "r₂ = 60 m", below=True),
    text(208, 76, "s₁ = 3.2 m", "end", "s"), text(388, 76, "s₂ = 1.8 m", "end", "s"),
)
q(18, "Groundwater", 7,
  "A well fully penetrating a confined aquifer 20 m thick is pumped at 0.030 m³/s. At steady state, observation wells 15 m and 60 m from the pumped well show drawdowns of 3.2 m and 1.8 m, as shown. The hydraulic conductivity of the aquifer is most nearly:",
  (K18, "K = Q ln(r₂/r₁)/[2πb(h₂ − h₁)] = 0.030 ln 4/[2π(20)(1.4)] = 2.36 × 10⁻⁴ m/s."),
  [(Q18 * math.log10(r2 / r1) / (2 * math.pi * b18 * dh18), "This uses log₁₀ instead of the natural log in the Thiem equation."),
   (Q18 * math.log(r2 / r1) / (math.pi * b18 * dh18), "This uses π instead of 2π (mixing in the unconfined form)."),
   (Q18 * math.log(r2 - r1) / (2 * math.pi * b18 * dh18), "This takes ln(r₂ − r₁) instead of ln(r₂/r₁).")],
  f"""**Thiem equation (confined aquifer, steady state):**

\\[Q = \\frac{{2\\pi K b\\,(h_2 - h_1)}}{{\\ln(r_2/r_1)}}\\]

The head difference between the observation wells equals the difference in drawdowns: \\(h_2 - h_1 = s_1 - s_2 = 3.2 - 1.8 = 1.4\\ \\text{{m}}\\).

\\[K = \\frac{{Q\\ln(r_2/r_1)}}{{2\\pi b(h_2 - h_1)}} = \\frac{{0.030\\ln(60/15)}}{{2\\pi(20)(1.4)}} = {sci(K18)[2:-2]}\\ \\text{{m/s}}\\]

The transmissivity is \\(T = Kb = {sci(K18 * b18)[2:-2]}\\ \\text{{m}}^2/\\text{{s}}\\), typical of a clean sand aquifer.""",
  unit="m/s", figure="wre-confined-well.svg", fmt=sci)

# 19. Unconfined aquifer, Thiem equation for Q
K19, h1, h2, r19a, r19b = 5e-4, 18.0, 20.0, 10.0, 100.0
Q19 = math.pi * K19 * (h2 ** 2 - h1 ** 2) / math.log(r19b / r19a)
q(19, "Groundwater", 6,
  "A well fully penetrates an unconfined aquifer with K = \\(5 \\times 10^{-4}\\) m/s. At steady state, the saturated thickness (water-table height above the impermeable base) is 18 m at 10 m from the well and 20 m at 100 m. The pumping rate is most nearly:",
  (Q19, "Q = πK(h₂² − h₁²)/ln(r₂/r₁) = π(5 × 10⁻⁴)(400 − 324)/ln 10 = 0.0518 m³/s."),
  [(math.pi * K19 * (h2 - h1) ** 2 / math.log(r19b / r19a), "This uses (h₂ − h₁)² instead of h₂² − h₁²."),
   (2 * math.pi * K19 * (h2 ** 2 - h1 ** 2) / math.log(r19b / r19a), "This uses 2π (from the confined form) with the unconfined h² terms."),
   (math.pi * K19 * (h2 ** 2 - h1 ** 2) / math.log10(r19b / r19a), "This uses log₁₀ instead of the natural log.")],
  f"""**Thiem equation (unconfined aquifer):** the saturated thickness changes with the water table, which gives squared heads:

\\[Q = \\frac{{\\pi K (h_2^2 - h_1^2)}}{{\\ln(r_2/r_1)}} = \\frac{{\\pi(5 \\times 10^{{-4}})(20^2 - 18^2)}}{{\\ln(100/10)}} = \\frac{{\\pi(5 \\times 10^{{-4}})(76)}}{{2.303}} = {Q19:.4f}\\ \\text{{m}}^3/\\text{{s}}\\]

Here \\(h\\) is measured from the base of the aquifer, not as a drawdown.""",
  unit="m³/s")

# =====================================================================
# Water quality
# =====================================================================

# 20. Mixing at an outfall
Qr, Cr, Qw, Cw20 = 8.0, 2.0, 0.5, 150.0
C20 = (Qr * Cr + Qw * Cw20) / (Qr + Qw)
FIGURES["wre-mixing.svg"] = svg(
    500, 200,
    path("M20,60 L480,60 L480,140 L20,140 Z", "thin", WATER), line(20, 60, 480, 60), line(20, 140, 480, 140),
    hatch(20, 46, 460, 14), hatch(20, 140, 200, 14), hatch(250, 140, 230, 14),
    rect(220, 140, 30, 50, WATER, "thin"), arrow(235, 190, 235, 146),
    arrow(40, 100, 120, 100), text(80, 88, "River", cls="s"), text(80, 120, "8.0 m³/s, BOD 2 mg/L", "start", "s"),
    text(262, 182, "Wastewater: 0.5 m³/s, BOD 150 mg/L", "start", "s"),
    arrow(360, 100, 440, 100), text(400, 88, "Mixed: C = ?", cls="s"),
)
q(20, "Water quality", 3,
  "A treatment plant discharges 0.5 m³/s of effluent with a BOD of 150 mg/L into a river carrying 8.0 m³/s with a BOD of 2 mg/L, as shown. Assuming complete mixing, the BOD just downstream is most nearly:",
  (C20, "C = (8.0 × 2 + 0.5 × 150)/(8.0 + 0.5) = 91/8.5 = 10.7 mg/L."),
  [(Qr * Cr + Qw * Cw20, "This adds the mass flows (91 g/s) but never divides by the combined flow."),
   ((Qr * Cr + Qw * Cw20) / Qr, "This divides by the river flow alone instead of the combined flow."),
   ((Cr + Cw20) / 2, "This averages the two concentrations without weighting them by flow.")],
  f"""**Mass balance** at the outfall: the mass flow of BOD in equals the mass flow out.

\\[C = \\frac{{Q_r C_r + Q_w C_w}}{{Q_r + Q_w}} = \\frac{{8.0(2) + 0.5(150)}}{{8.0 + 0.5}} = \\frac{{91}}{{8.5}} = {C20:.1f}\\ \\text{{mg/L}}\\]

The same weighting works for dissolved oxygen, temperature, and any other conservative quantity.""",
  unit="mg/L", figure="wre-mixing.svg")

# 21. BOD5 with a temperature correction
L0, k20, T21 = 250.0, 0.23, 15.0
kT = k20 * 1.047 ** (T21 - 20)
bod21 = L0 * (1 - math.exp(-kT * 5))
q(21, "Water quality", 6,
  "A wastewater has an ultimate BOD of 250 mg/L and a BOD rate constant (base e) of 0.23 per day at 20°C. Using θ = 1.047, the 5-day BOD exerted at 15°C is most nearly:",
  (bod21, "k₁₅ = 0.23(1.047)⁻⁵ = 0.183/day; BOD₅ = 250(1 − e^(−0.183 × 5)) = 150 mg/L."),
  [(L0 * (1 - math.exp(-k20 * 5)), "This uses the 20°C rate constant without correcting it to 15°C."),
   (L0 * (1 - math.exp(-k20 * 1.047 ** 5 * 5)), "This applies the temperature correction in the wrong direction, raising k at the lower temperature."),
   (L0 * (1 - 10 ** (-kT * 5)), "This uses a base-10 exponential with a base-e rate constant.")],
  f"""**Temperature correction** (rates slow down in colder water):

\\[k_T = k_{{20}}\\,\\theta^{{T - 20}} = 0.23(1.047)^{{15 - 20}} = {kT:.4f}\\ \\text{{day}}^{{-1}}\\]

**First-order BOD exertion:**

\\[BOD_t = L_0\\left(1 - e^{{-kt}}\\right) = 250\\left(1 - e^{{-{kT:.4f}(5)}}\\right) = {bod21:.0f}\\ \\text{{mg/L}}\\]

At 20°C the same sample would exert 171 mg/L in 5 days.

The FE Reference Handbook's table gives θ = 1.135 for the BOD rate between 4°C and 20°C (1.056 from 20°C to 30°C). Many texts use 1.047. When a problem states θ, as this one does, use the value given.""",
  unit="mg/L")

# 22. Total hardness as CaCO3
Ca, Mg = 60.0, 18.0
TH = Ca * 50.04 / 20.04 + Mg * 50.04 / 12.15
q(22, "Water quality", 4,
  "A water sample contains 60 mg/L of calcium (Ca²⁺) and 18 mg/L of magnesium (Mg²⁺). Its total hardness, in mg/L as CaCO₃, is most nearly:",
  (TH, "Ca: 60(50.0/20.0) = 150; Mg: 18(50.0/12.2) = 74; total ≈ 224 mg/L as CaCO₃."),
  [(Ca + Mg, "This adds the ion concentrations without converting them to CaCO₃ equivalents."),
   (Ca * 50.04 / 40.08 + Mg * 50.04 / 24.31, "This divides by the atomic weights (40.1 and 24.3) instead of the equivalent weights (20.0 and 12.2)."),
   (Ca * 50.04 / 20.04, "This counts calcium only. Magnesium also causes hardness.")],
  f"""Hardness is the sum of the divalent cations, each expressed as CaCO₃:

\\[\\text{{mg/L as CaCO}}_3 = (\\text{{mg/L of ion}})\\frac{{\\text{{EW of CaCO}}_3}}{{\\text{{EW of ion}}}}\\]

Equivalent weight = molecular weight ÷ charge: CaCO₃ = 100/2 = 50.0, Ca²⁺ = 40.1/2 = 20.0, Mg²⁺ = 24.3/2 = 12.2.

\\[TH = 60\\left(\\frac{{50.0}}{{20.0}}\\right) + 18\\left(\\frac{{50.0}}{{12.2}}\\right) = {Ca * 50.04 / 20.04:.0f} + {Mg * 50.04 / 12.15:.0f} = {TH:.0f}\\ \\text{{mg/L as CaCO}}_3\\]

On the usual scale (soft below 75, hard 150–300 mg/L as CaCO₃), this water is hard.""",
  unit="mg/L as CaCO₃")

# =====================================================================
# Water and wastewater treatment
# =====================================================================

# 23. Sedimentation basin diameter from the overflow rate
Q23, v0 = 10000.0, 30.0
A23 = Q23 / v0
D23 = math.sqrt(4 * A23 / math.pi)
q(23, "Water and wastewater treatment", 3,
  "A circular primary clarifier treats 10,000 m³/day at a design overflow rate of 30 m³/m²·day. The required diameter is most nearly:",
  (D23, "A = Q/v₀ = 10,000/30 = 333 m²; D = √(4A/π) = 20.6 m."),
  [(math.sqrt(4 * (Q23 / 24) / v0 / math.pi), "This uses the flow per hour (417 m³/h) with a per-day overflow rate."),
   (math.sqrt(A23 / math.pi), "This solves A = πD² (leaving out the 4), which gives the radius, not the diameter."),
   (math.sqrt(A23), "This takes the square root of the area, as for a square tank.")],
  f"""The **overflow rate** (surface loading rate) is the flow divided by the surface area, so

\\[A = \\frac{{Q}}{{v_0}} = \\frac{{10{{,}}000\\ \\text{{m}}^3/\\text{{d}}}}{{30\\ \\text{{m}}^3/\\text{{m}}^2\\cdot\\text{{d}}}} = {A23:.0f}\\ \\text{{m}}^2\\]

\\[D = \\sqrt{{\\frac{{4A}}{{\\pi}}}} = \\sqrt{{\\frac{{4({A23:.0f})}}{{\\pi}}}} = {D23:.1f}\\ \\text{{m}}\\]

Any particle that settles faster than \\(v_0\\) (30 m/day here) is fully removed in an ideal basin, regardless of depth.""",
  unit="m")

# 24. Food-to-microorganism ratio
Q24, S0, V24, X24 = 8000.0, 200.0, 2500.0, 2500.0
FM = Q24 * S0 / (V24 * X24)
q(24, "Water and wastewater treatment", 4,
  "An activated sludge aeration tank of 2,500 m³ treats 8,000 m³/day of primary effluent with a BOD of 200 mg/L. The mixed-liquor volatile suspended solids concentration is 2,500 mg/L. The food-to-microorganism (F/M) ratio is most nearly:",
  (FM, "F/M = QS₀/(VX) = 8000(200)/[2500(2500)] = 0.256 per day."),
  [(Q24 / 24 * S0 / (V24 * X24), "This uses the flow per hour with the volume, giving F/M per hour, not per day."),
   (V24 / Q24, "This is the hydraulic detention time V/Q in days, not the F/M ratio."),
   (V24 * X24 / (Q24 * S0), "This inverts the ratio (microorganisms over food).")],
  f"""**F/M** compares the BOD fed each day with the mass of microorganisms in the aeration tank:

\\[\\frac{{F}}{{M}} = \\frac{{Q S_0}}{{V X}} = \\frac{{(8000\\ \\text{{m}}^3/\\text{{d}})(200\\ \\text{{mg/L}})}}{{(2500\\ \\text{{m}}^3)(2500\\ \\text{{mg/L}})}} = {FM:.3f}\\ \\text{{day}}^{{-1}}\\]

The mg/L and m³ units cancel. Conventional activated sludge runs at about 0.2–0.4 per day.""",
  unit="day⁻¹")

# 25. Disinfection CT
CT, V25, Q25, bf = 120.0, 500.0, 0.2, 0.5
T10 = bf * V25 / Q25 / 60
C25 = CT / T10
q(25, "Water and wastewater treatment", 6,
  "A chlorine contact tank has a volume of 500 m³ and a baffling factor (T₁₀/T) of 0.5. It treats 0.2 m³/s, and the required CT for the target inactivation is 120 mg·min/L. The minimum chlorine residual is most nearly:",
  (C25, "T = V/Q = 2,500 s = 41.7 min; T₁₀ = 0.5(41.7) = 20.8 min; C = 120/20.8 = 5.76 mg/L."),
  [(CT / (bf * V25 / Q25), "This uses the contact time in seconds with a CT in mg·min/L."),
   (CT / (V25 / Q25 / 60 / bf),
    "This divides the detention time by the baffling factor instead of multiplying, overstating the contact time."),
   (CT / (V25 / Q25 / 60), "This uses the theoretical detention time without the baffling factor.")],
  f"""**Theoretical detention time:** \\(T = V/Q = 500/0.2 = 2{{,}}500\\ \\text{{s}} = {V25 / Q25 / 60:.1f}\\ \\text{{min}}\\).

Real tanks short-circuit, so CT credit uses \\(T_{{10}}\\), the time by which 10% of the water has passed through:

\\[T_{{10}} = 0.5({V25 / Q25 / 60:.1f}) = {T10:.1f}\\ \\text{{min}}\\]

\\[C = \\frac{{CT}}{{T_{{10}}}} = \\frac{{120}}{{{T10:.1f}}} = {C25:.2f}\\ \\text{{mg/L}}\\]

Better baffling (a higher \\(T_{{10}}/T\\)) would allow a lower residual.""",
  unit="mg/L")


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 25, len(QUESTIONS)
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
        print(f'{e["id"]}  {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"]}  |  ' +
              "  ".join(c["text"] for c in e["choices"]))


if __name__ == "__main__":
    main()
