"""Build Practice Exam 2, part B (question_bank/px2_batch2.json): PX2-0026 to PX2-0050,
covering Surveying, Water Resources, Structural, Geotechnical, Transportation and
Construction, plus its figure (static/figures/px/).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_px2b.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import arrow, hatch, line, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "px"
OUT = ROOT / "question_bank" / "px2_batch2.json"
SET = "PX2"
QUESTIONS = []
FIGURES = {}
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}".replace("-", "−")


def sci(x):
    exp = int(math.floor(math.log10(abs(x))))
    return f"{x / 10 ** exp:.2f} × 10{str(exp).translate(SUP)}"


def tex_sci(x):
    exp = int(math.floor(math.log10(abs(x))))
    return f"{x / 10 ** exp:.2f} \\times 10^{{{exp}}}"


def _entry(num, domain, skill, score, stem, explanation, figure):
    entry = {
        "id": f"PX2-{num:04d}", "question_set": SET, "section": "FEC", "domain": domain, "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"px/{figure}"
    return entry


def q(num, domain, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"PX2-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, domain, skill, score, stem, explanation, figure)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


def text_q(num, domain, skill, score, stem, choices, explanation, figure=None):
    entry = _entry(num, domain, skill, score, stem, explanation, figure)
    entry["choices"] = [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)]
    assert sum(c for _, c, _ in choices) == 1
    QUESTIONS.append(entry)


money = lambda x: f"${x:,.0f}"
million = lambda x: f"${x / 1e6:.2f} million"
pct = lambda x: f"{100 * x:.3g}%"
ft2 = lambda x: f"{x:.2f}"

# =====================================================================
# Surveying
# =====================================================================

elA, HI, s26, va, HR = 512.36, 5.12, 640.25, 3.25, 5.50
dv = s26 * math.sin(math.radians(va))
elB = elA + HI + dv - HR
q(26, "SURV", "Angles, distances, and trigonometry", 4,
  "A total station is set up over point A (elevation 512.36 ft) with an instrument height of 5.12 ft. It measures a slope distance of 640.25 ft and a vertical angle of +3°15′ to a prism held 5.50 ft above point B. The elevation of point B is most nearly:",
  (elB, f"V = 640.25 sin 3°15′ = {dv:.2f} ft; El. B = 512.36 + 5.12 + {dv:.2f} − 5.50 = {elB:.2f} ft."),
  [(elA + dv, "This leaves out the instrument and prism heights; they differ by 0.38 ft, so they do not cancel."),
   (elA - HI + dv + HR, "This reverses the signs of the instrument and prism heights."),
   (elA + HI + dv + HR, "This adds the prism height; the line of sight hits the prism above B, so it is subtracted.")],
  f"""Trigonometric leveling: the vertical component of the slope distance is

\\[V = S\\sin\\alpha = 640.25\\sin 3.25^\\circ = {dv:.2f}\\ \\text{{ft}}\\]

\\[El_B = El_A + HI + V - HR = 512.36 + 5.12 + {dv:.2f} - 5.50 = {elB:.2f}\\ \\text{{ft}}\\]

With a zenith angle z instead of a vertical angle, use \\(V = S\\cos z\\).""",
  unit="ft", fmt=ft2)

# =====================================================================
# Water resources
# =====================================================================

r27, n27 = 0.10, 30
T27 = 1 / (1 - (1 - r27) ** (1 / n27))
q(27, "WRE", "Flood control", 5,
  "A levee is designed so that the risk of its design flood being equaled or exceeded at least once during its 30-year design life is no more than 10%. The minimum design return period is most nearly:",
  (T27, f"0.10 = 1 − (1 − 1/T)³⁰, so 1/T = 1 − 0.90^(1/30) and T = {T27:.0f} yr."),
  [(1 / r27, "This takes T = 1/risk and ignores the 30-year life; that is the risk for a single year."),
   (1 / (1 - r27 ** (1 / n27)), "This uses 0.10 in place of the non-exceedance probability 0.90 when taking the 30th root."),
   (n27 / r27, "This uses the approximation risk ≈ n/T, which overstates T when the risk is not small compared with 1.")],
  f"""The probability of at least one exceedance in n years is

\\[R = 1 - \\left(1 - \\frac{{1}}{{T}}\\right)^n\\]

Solve for T with R = 0.10 and n = 30:

\\[1 - \\frac{{1}}{{T}} = 0.90^{{1/30}} = {0.9 ** (1 / 30):.5f} \\quad\\Rightarrow\\quad T = {T27:.0f}\\ \\text{{years}}\\]

A design flood with a "300-year" sound still has about a 10% chance of occurring during a 30-year life.""",
  unit="years")

A1, CN1, A2, CN2, P28 = 25, 70, 15, 98, 3.5
CN28 = (A1 * CN1 + A2 * CN2) / (A1 + A2)


def scs(P, CN):
    S = 1000 / CN - 10
    return (P - 0.2 * S) ** 2 / (P + 0.8 * S), S


Q28, S28 = scs(P28, CN28)
q(28, "WRE", "Stormwater collection and drainage", 5,
  "A 40-acre development is 25 acres of woods (curve number 70) and 15 acres of pavement (curve number 98). Using the area-weighted curve number and the NRCS method, the direct runoff from a 3.5 in storm is most nearly:",
  (Q28, f"CN = (25·70 + 15·98)/40 = {CN28:.1f}; S = {S28:.2f} in; Q = (3.5 − 0.2S)²/(3.5 + 0.8S) = {Q28:.2f} in."),
  [(scs(P28, (CN1 + CN2) / 2)[0], "This averages the two curve numbers without weighting them by area (CN = 84)."),
   (P28 ** 2 / (P28 + S28), "This leaves out the initial abstraction, 0.2S."),
   (P28 - 0.2 * S28, "This takes runoff as rainfall minus the initial abstraction; infiltration continues after runoff starts.")],
  f"""Area-weighted curve number:

\\[CN = \\frac{{25(70) + 15(98)}}{{40}} = {CN28:.1f}\\]

\\[S = \\frac{{1{{,}}000}}{{CN}} - 10 = {S28:.3f}\\ \\text{{in}}, \\qquad I_a = 0.2S = {0.2 * S28:.3f}\\ \\text{{in}}\\]

\\[Q = \\frac{{(P - 0.2S)^2}}{{P + 0.8S}} = \\frac{{(3.5 - {0.2 * S28:.3f})^2}}{{3.5 + {0.8 * S28:.3f}}} = {Q28:.2f}\\ \\text{{in}}\\]""",
  unit="in.", fmt=lambda x: f"{x:.2f}")

L29, D29, C29, Q29 = 1500, 0.30, 120, 0.080
hf29 = 10.67 * L29 * Q29 ** 1.852 / (C29 ** 1.852 * D29 ** 4.8704)
pA, zA, zB = 420, 50, 38
pB = pA + 9.81 * (zA - zB) - 9.81 * hf29
q(29, "WRE", "Water distribution systems", 6,
  "A 1,500 m long, 300 mm diameter water main (Hazen-Williams C = 120) carries 0.080 m³/s from junction A (elevation 50 m, pressure 420 kPa) to junction B (elevation 38 m). The pressure at junction B is most nearly:",
  (pB, f"h_f = 10.67(1,500)(0.08)^1.852/[120^1.852(0.30)^4.87] = {hf29:.2f} m; p_B = 420 + 9.81(12 − {hf29:.2f}) = {pB:.0f} kPa."),
  [(pA - 9.81 * hf29, "This subtracts the friction loss but ignores the 12 m drop in elevation, which adds pressure."),
   (pA - 9.81 * (zA - zB) - 9.81 * hf29, "This subtracts the 12 m elevation drop; going downhill raises the pressure."),
   (pA + 9.81 * (zA - zB), "This ignores the friction loss in the pipe.")],
  f"""Hazen-Williams head loss (SI):

\\[h_f = \\frac{{10.67\\,L\\,Q^{{1.852}}}}{{C^{{1.852}}D^{{4.8704}}}} = \\frac{{10.67(1{{,}}500)(0.080)^{{1.852}}}}{{(120)^{{1.852}}(0.30)^{{4.8704}}}} = {hf29:.2f}\\ \\text{{m}}\\]

Energy from A to B (velocity heads are equal):

\\[\\frac{{p_B}}{{\\gamma}} = \\frac{{p_A}}{{\\gamma}} + (z_A - z_B) - h_f = \\frac{{420}}{{9.81}} + 12 - {hf29:.2f}\\]

\\[p_B = 420 + 9.81(12 - {hf29:.2f}) = {pB:.0f}\\ \\text{{kPa}}\\]""",
  unit="kPa")

D1, D2, Vs, Vb, k30 = 8.6, 3.9, 6, 300, 0.23
P30 = Vs / Vb
BOD5 = (D1 - D2) / P30
L0 = BOD5 / (1 - math.exp(-k30 * 5))
q(30, "WRE", "Water quality", 6,
  "A BOD test uses 6 mL of wastewater diluted to 300 mL. The dissolved oxygen is 8.6 mg/L initially and 3.9 mg/L after 5 days of incubation at 20°C. If the BOD rate constant (base e) is 0.23 per day, the ultimate BOD of the wastewater is most nearly:",
  (L0, f"BOD₅ = (8.6 − 3.9)/(6/300) = {BOD5:.0f} mg/L; L₀ = {BOD5:.0f}/(1 − e^(−0.23·5)) = {L0:.0f} mg/L."),
  [((D1 - D2) / (1 - math.exp(-k30 * 5)), "This leaves out the dilution: the DO drop must be divided by P = 0.02."),
   (BOD5, "This is the 5-day BOD; the ultimate BOD is larger, since only part of the demand is exerted in 5 days."),
   (BOD5 / (1 - 10 ** (-k30 * 5)), "This uses the base-e rate constant in a base-10 expression.")],
  f"""Unseeded BOD with dilution fraction \\(P = 6/300 = 0.02\\):

\\[BOD_5 = \\frac{{D_1 - D_2}}{{P}} = \\frac{{8.6 - 3.9}}{{0.02}} = {BOD5:.0f}\\ \\text{{mg/L}}\\]

\\[BOD_t = L_0\\left(1 - e^{{-kt}}\\right) \\quad\\Rightarrow\\quad L_0 = \\frac{{{BOD5:.0f}}}{{1 - e^{{-0.23(5)}}}} = \\frac{{{BOD5:.0f}}}{{{1 - math.exp(-k30 * 5):.4f}}} = {L0:.0f}\\ \\text{{mg/L}}\\]""",
  unit="mg/L")

U = [0, 15, 40, 25, 10, 0]
P1, P2, base = 2.0, 3.0, 10


def storm(a, b):
    return [a * U[t] + (b * U[t - 1] if t >= 1 else 0) for t in range(len(U))] + [b * U[-1]]


peak = max(storm(P1, P2))
qs = storm(P1, P2)
q(31, "WRE", "Basic hydrology", 7,
  "A watershed's 1-hour unit hydrograph has ordinates of 0, 15, 40, 25, 10 and 0 m³/s per cm of rainfall excess at t = 0, 1, 2, 3, 4 and 5 h. A storm produces 2.0 cm of rainfall excess in the first hour and 3.0 cm in the second hour. With a constant base flow of 10 m³/s, the peak streamflow is most nearly:",
  (peak + base, f"Q(t) = 2U(t) + 3U(t − 1): 30, 125, 170, 95, 30 m³/s at t = 1–5 h; peak = 170 + 10 = {peak + base:.0f} m³/s."),
  [(max(storm(P2, P1)) + base, "This applies the 3.0 cm to the first hour and the 2.0 cm to the second (the lag is on the wrong block)."),
   (peak, "This is the direct-runoff peak; the base flow must be added to get streamflow."),
   ((P1 + P2) * max(U) + base, "This applies all 5.0 cm to the peak ordinate at once, ignoring the 1-hour lag of the second block.")],
  f"""Superpose the unit hydrograph, scaled by each block of excess and lagged by its start time:

| t (h) | U (m³/s/cm) | 2.0U(t) | 3.0U(t − 1) | Direct runoff |
|---|---|---|---|---|
| 1 | 15 | 30 | 0 | 30 |
| 2 | 40 | 80 | 45 | 125 |
| 3 | 25 | 50 | 120 | 170 |
| 4 | 10 | 20 | 75 | 95 |
| 5 | 0 | 0 | 30 | 30 |

The direct runoff peaks at 170 m³/s at t = 3 h. Adding the base flow:

\\[Q_{{peak}} = 170 + 10 = {peak + base:.0f}\\ \\text{{m}}^3/\\text{{s}}\\]""",
  unit="m³/s")

# =====================================================================
# Structural
# =====================================================================

w32, L32, E32, I32 = 1.2, 10, 29_000, 300
win, Lin = w32 / 12, L32 * 12
d32 = win * Lin ** 4 / (8 * E32 * I32)
q(32, "STR", "Deflection of determinate structures", 4,
  "A 10 ft steel cantilever (E = 29,000 ksi, I = 300 in⁴) carries a uniform load of 1.2 kip/ft along its full length. The deflection at the free end is most nearly:",
  (d32, f"δ = wL⁴/(8EI) = (0.1 kip/in)(120 in)⁴/[8(29,000)(300)] = {d32:.3f} in."),
  [(5 * win * Lin ** 4 / (384 * E32 * I32), "This uses 5wL⁴/(384EI), the midspan deflection of a simply supported beam."),
   (w32 * L32 * Lin ** 3 / (3 * E32 * I32), "This lumps the whole load (12 kips) at the tip and uses PL³/(3EI)."),
   (w32 * Lin ** 4 / (8 * E32 * I32), "This leaves w in kip/ft while L is in inches; w must be 0.1 kip/in.")],
  f"""For a cantilever with a uniform load over its full length:

\\[\\delta_{{max}} = \\frac{{wL^4}}{{8EI}} = \\frac{{(1.2/12)(120)^4}}{{8(29{{,}}000)(300)}} = {d32:.3f}\\ \\text{{in}}\\]

Keep the units consistent: w in kip/in and L in inches with E in ksi.""",
  unit="in.", fmt=lambda x: f"{x:.3g}")

text_q(33, "STR", "Determinacy and stability", 3,
  "A straight beam is continuous over four supports: a pin at one end and rollers at the other three. With loads acting in the plane, the beam is:",
  [("Indeterminate to the second degree", True, "Reactions r = 2 + 3 = 5, with 3 equations of equilibrium: 5 − 3 = 2."),
   ("Statically determinate", False, "That would take exactly 3 reaction components; this beam has 5."),
   ("Indeterminate to the first degree", False, "This counts the pin as one reaction; a pin gives two (horizontal and vertical)."),
   ("Unstable", False, "The pin restrains horizontal movement and the vertical supports prevent rotation, so the beam is stable.")],
  """For a beam with no internal hinges:

\\[\\text{degree of indeterminacy} = r - 3\\]

Here a pin (2 reactions) and three rollers (1 each) give r = 5, so the beam is indeterminate to the second degree. Each internal hinge would add one equation (subtract 1). The beam is stable because the reactions are neither all parallel nor all concurrent.""")

P34, L34 = 32, 20
M34 = 3 * P34 * L34 / 16
q(34, "STR", "Indeterminate structures", 5,
  "A 20 ft propped cantilever (fixed at the left end, simply supported at the right) carries a single 32 kip concentrated load at midspan. The magnitude of the moment at the fixed support is most nearly:",
  (M34, f"M_fixed = 3PL/16 = 3(32)(20)/16 = {M34:.0f} kip-ft (the prop carries 5P/16 = 10 kips)."),
  [(5 * P34 / 16 * L34, "This takes only the moment of the prop reaction (RL = 10 × 20) and leaves out the load's moment about the support."),
   (5 * P34 * L34 / 32, "This is 5PL/32, the positive moment under the load (prop reaction × L/2)."),
   (P34 * L34 / 4, "This is PL/4, the maximum moment of a simply supported beam.")],
  f"""For a propped cantilever with a midspan load P, the prop reaction is

\\[R = \\frac{{5P}}{{16}} = \\frac{{5(32)}}{{16}} = 10\\ \\text{{kips}}\\]

Moment at the fixed end, summing moments of the prop and the load about it:

\\[M = P\\frac{{L}}{{2}} - RL = 32(10) - 10(20) = {M34:.0f}\\ \\text{{kip-ft}} \\quad \\left(= \\frac{{3PL}}{{16}}\\right)\\]

The positive moment under the load is \\(R(L/2) = 100\\) kip-ft, so the fixed-end moment governs.""",
  unit="kip-ft")

wD, wL, L35, Fy = 1.0, 1.5, 30, 50
wu = 1.2 * wD + 1.6 * wL
Mu = wu * L35 ** 2 / 8
Zreq = Mu * 12 / (0.9 * Fy)
q(35, "STR", "Steel design", 6,
  "A 30 ft simply supported floor beam of A992 steel (Fy = 50 ksi) has continuous lateral support and a compact section. It carries a dead load of 1.0 kip/ft (including its weight) and a live load of 1.5 kip/ft. Using LRFD, the minimum plastic section modulus Zx required is most nearly:",
  (Zreq, f"w_u = 1.2(1.0) + 1.6(1.5) = {wu:.1f} kip/ft; M_u = {Mu:.0f} kip-ft; Z = {Mu:.0f}(12)/(0.9·50) = {Zreq:.0f} in³."),
  [((wD + wL) * L35 ** 2 / 8 * 12 / (0.9 * Fy), "This uses the unfactored service load, 2.5 kip/ft."),
   (Mu * 12 / Fy, "This leaves out the resistance factor φ = 0.90."),
   (Mu * 12 / (0.9 * 36), "This uses Fy = 36 ksi (A36); A992 steel has Fy = 50 ksi.")],
  f"""Factored load and moment:

\\[w_u = 1.2D + 1.6L = 1.2(1.0) + 1.6(1.5) = {wu:.1f}\\ \\text{{kip/ft}}, \\qquad M_u = \\frac{{w_uL^2}}{{8}} = \\frac{{{wu:.1f}(30)^2}}{{8}} = {Mu:.0f}\\ \\text{{kip-ft}}\\]

With full lateral support a compact beam reaches \\(M_p = F_yZ_x\\), and \\(\\phi = 0.90\\):

\\[Z_{{req}} = \\frac{{M_u}}{{\\phi F_y}} = \\frac{{{Mu:.0f}(12)}}{{0.90(50)}} = {Zreq:.0f}\\ \\text{{in}}^3\\]""",
  unit="in³")

b36, d36, As36, fc36, fy36 = 14, 24, 4.0, 5000, 60_000
a36 = As36 * fy36 / (0.85 * fc36 * b36)
beta = 0.85 - 0.05 * (fc36 - 4000) / 1000
c36 = a36 / beta
et = 0.003 * (d36 - c36) / c36
c_wrong = a36 / 0.85
q(36, "STR", "Reinforced concrete design", 7,
  "A rectangular beam has b = 14 in, d = 24 in and As = 4.0 in² of Grade 60 steel, with f′c = 5,000 psi. The net tensile strain in the steel at nominal flexural strength is most nearly:",
  (et, f"a = 4.0(60)/[0.85(5)(14)] = {a36:.2f} in; β₁ = 0.80, c = {c36:.2f} in; ε_t = 0.003(24 − {c36:.2f})/{c36:.2f} = {et:.4f}."),
  [(0.003 * (d36 - c36) / d36, "This divides by d instead of c in the strain triangle."),
   (0.003 * (d36 - c_wrong) / c_wrong, "This uses β₁ = 0.85; for f′c = 5,000 psi, β₁ = 0.80."),
   (0.003 * (d36 - a36) / a36, "This uses the stress-block depth a as the neutral-axis depth c.")],
  f"""Depth of the equivalent stress block:

\\[a = \\frac{{A_sf_y}}{{0.85f'_cb}} = \\frac{{4.0(60)}}{{0.85(5)(14)}} = {a36:.2f}\\ \\text{{in}}\\]

For f′c = 5,000 psi, \\(\\beta_1 = 0.85 - 0.05(1) = 0.80\\), so \\(c = a/\\beta_1 = {c36:.2f}\\) in. From the strain diagram:

\\[\\varepsilon_t = 0.003\\,\\frac{{d - c}}{{c}} = 0.003\\,\\frac{{24 - {c36:.2f}}}{{{c36:.2f}}} = {et:.4f}\\]

Since \\(\\varepsilon_t \\ge 0.005\\), the section is tension-controlled and \\(\\phi = 0.90\\).""",
  fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Geotechnical
# =====================================================================

LL, PL, w37 = 52, 24, 41
LI = (w37 - PL) / (LL - PL)
q(37, "GEO", "Index properties and soil classification", 3,
  "A clay has a liquid limit of 52, a plastic limit of 24 and a natural water content of 41%. Its liquidity index is most nearly:",
  (LI, f"LI = (w − PL)/PI = (41 − 24)/(52 − 24) = {LI:.3f}."),
  [((w37 - PL) / LL, "This divides by the liquid limit instead of the plasticity index."),
   ((LL - w37) / (LL - PL), "This is the consistency index, (LL − w)/PI."),
   ((w37 - PL) / w37, "This divides by the water content instead of the plasticity index.")],
  f"""\\[PI = LL - PL = 52 - 24 = 28\\]

\\[LI = \\frac{{w - PL}}{{PI}} = \\frac{{41 - 24}}{{28}} = {LI:.3f}\\]

LI = 0 at the plastic limit and 1 at the liquid limit; a value between 0 and 1 means the soil is in the plastic range. The consistency index is \\(CI = 1 - LI\\).""",
  fmt=lambda x: f"{x:.3f}")

D38, L38, h38, V38, t38 = 7.5, 15, 60, 450, 5 * 60
A38 = math.pi * D38 ** 2 / 4
k38 = V38 * L38 / (A38 * h38 * t38)
q(38, "GEO", "Laboratory and field tests", 4,
  "In a constant-head permeability test, a sand specimen 7.5 cm in diameter and 15 cm long is under a constant head difference of 60 cm. A volume of 450 cm³ of water is collected in 5 min. The hydraulic conductivity is most nearly:",
  (k38, f"A = π(7.5)²/4 = {A38:.2f} cm²; k = QL/(Aht) = 450(15)/[{A38:.2f}(60)(300)] = {sci(k38)} cm/s."),
  [(V38 / (A38 * h38 * t38), "This leaves out the specimen length; the gradient is h/L, not h."),
   (V38 * L38 / (math.pi * D38 ** 2 * h38 * t38), "This uses πD² for the area (radius taken as the diameter)."),
   (V38 * L38 / (A38 * h38 * 5), "This uses the time in minutes; with cm and cm³, the time must be in seconds for cm/s.")],
  f"""Darcy's law with \\(i = h/L\\):

\\[k = \\frac{{VL}}{{Aht}} = \\frac{{450(15)}}{{{A38:.2f}(60)(300)}} = {tex_sci(k38)}\\ \\text{{cm/s}}\\]

The constant-head test suits clean sands and gravels; the falling-head test is used for less pervious soils.""",
  unit="cm/s", fmt=sci)

H39, g39, phi39, q39 = 5, 19, 34, 15
Ka = math.tan(math.radians(45 - phi39 / 2)) ** 2
Ps = 0.5 * Ka * g39 * H39 ** 2
Pq = Ka * q39 * H39
K0 = 1 - math.sin(math.radians(phi39))


def wall_fig():
    top, bot = 50, 250
    return svg(400, 290,
        hatch(60, top, 40, bot - top), rect(60, top, 40, bot - top),
        line(100, top, 380, top), line(0, bot, 380, bot), hatch(0, bot, 380, 14),
        *[arrow(130 + 40 * i, 22, 130 + 40 * i, top - 3, 1.2) for i in range(7)],
        line(125, 22, 375, 22, "thin"),
        text(250, 15, "q = 15 kPa", cls="s"),
        text(245, 140, "Sand: γ = 19 kN/m³"), text(245, 163, "φ = 34°, c = 0"),
        vdim(30, top, bot, "5 m", side="left"),
        left=50)


FIGURES["px2-0039.svg"] = wall_fig()
q(39, "GEO", "Retaining structures", 5,
  "The smooth vertical wall shown retains 5 m of dry sand (γ = 19 kN/m³, φ = 34°, c = 0) with a level surface that carries a uniform surcharge of 15 kPa. Using Rankine theory, the total active force on the wall is most nearly:",
  (Ps + Pq, f"Ka = tan²28° = {Ka:.3f}; Pa = ½({Ka:.3f})(19)(5)² + {Ka:.3f}(15)(5) = {Ps:.1f} + {Pq:.1f} = {Ps + Pq:.1f} kN/m."),
  [(Ps, "This leaves out the surcharge, which adds a rectangle Kaq over the full height."),
   (Ps + q39 * H39, "This applies the full surcharge q over the height without multiplying it by Ka."),
   (K0 * (0.5 * g39 * H39 ** 2 + q39 * H39), "This uses the at-rest coefficient K₀ = 1 − sin φ; a wall free to move develops active pressure.")],
  f"""\\[K_a = \\tan^2\\left(45^\\circ - \\frac{{\\phi}}{{2}}\\right) = \\tan^2 28^\\circ = {Ka:.4f}\\]

Soil (triangle) plus surcharge (rectangle):

\\[P_a = \\tfrac{{1}}{{2}}K_a\\gamma H^2 + K_aqH = \\tfrac{{1}}{{2}}({Ka:.4f})(19)(5)^2 + {Ka:.4f}(15)(5) = {Ps:.1f} + {Pq:.1f} = {Ps + Pq:.1f}\\ \\text{{kN/m}}\\]

The soil force acts at H/3 above the base and the surcharge force at H/2.""",
  unit="kN/m", figure="px2-0039.svg")

c40, phi40, g40, z40, b40 = 8, 25, 18, 3, 30
cb, tb = math.cos(math.radians(b40)), math.tan(math.radians(b40))
tp = math.tan(math.radians(phi40))
term_c = c40 / (g40 * z40 * cb ** 2 * tb)
FS40 = term_c + tp / tb
q(40, "GEO", "Slope stability", 6,
  "A long natural slope inclined at 30° has a 3 m thick layer of dry soil (γ = 18 kN/m³, c′ = 8 kPa, φ′ = 25°) over rock. Treating it as an infinite slope with the failure plane at the soil–rock contact, the factor of safety is most nearly:",
  (FS40, f"FS = c′/(γz cos²β tan β) + tan φ′/tan β = {term_c:.3f} + {tp / tb:.3f} = {FS40:.2f}."),
  [(tp / tb, "This leaves out the cohesion term; c′ = 8 kPa adds resistance."),
   (c40 / (g40 * z40 * cb * tb) + tp / tb, "This uses cos β instead of cos²β in the cohesion term."),
   (c40 / (g40 * z40) + tp / tb, "This divides c′ by γz alone, leaving out cos²β tan β in the cohesion term.")],
  f"""For a dry infinite slope with cohesion, failure plane at depth z:

\\[FS = \\frac{{c'}}{{\\gamma z\\cos^2\\beta\\tan\\beta}} + \\frac{{\\tan\\phi'}}{{\\tan\\beta}}\\]

\\[FS = \\frac{{8}}{{18(3)\\cos^2 30^\\circ\\tan 30^\\circ}} + \\frac{{\\tan 25^\\circ}}{{\\tan 30^\\circ}} = {term_c:.3f} + {tp / tb:.3f} = {FS40:.2f}\\]

Without cohesion the slope would be unstable (FS < 1); the cohesion term keeps it just above 1. It shrinks as the layer gets thicker.""",
  fmt=lambda x: f"{x:.2f}")

D41, L41, g41, K41, d41 = 0.35, 12, 18, 1.0, 24
sv_mid = g41 * L41 / 2
fs41 = K41 * sv_mid * math.tan(math.radians(d41))
As41 = math.pi * D41 * L41
Qs = fs41 * As41
q(41, "GEO", "Foundation types", 6,
  "A 0.35 m diameter closed-end pipe pile is driven 12 m into a uniform dry sand (γ = 18 kN/m³). Take K = 1.0 and a soil–pile friction angle δ = 24°. Using the average vertical effective stress along the shaft, the ultimate skin friction capacity is most nearly:",
  (Qs, f"σ′v,avg = 18(6) = {sv_mid:.0f} kPa; f = 1.0({sv_mid:.0f})tan 24° = {fs41:.1f} kPa; Qs = f(π·0.35·12) = {Qs:.0f} kN."),
  [(4 * D41 * L41 * fs41, "This takes the perimeter as 4D, as for a square pile; a round pile's perimeter is πD."),
   (K41 * g41 * L41 * math.tan(math.radians(d41)) * As41, "This uses the effective stress at the pile tip (216 kPa) over the whole shaft instead of the average."),
   (K41 * sv_mid * As41, "This leaves out tan δ; the unit friction is Kσ′v tan δ.")],
  f"""β-method for a pile in sand, using the average effective stress along the shaft (at mid-depth, since the stress grows linearly):

\\[\\bar\\sigma'_v = 18(6) = {sv_mid:.0f}\\ \\text{{kPa}}, \\qquad f_s = K\\bar\\sigma'_v\\tan\\delta = 1.0({sv_mid:.0f})\\tan 24^\\circ = {fs41:.1f}\\ \\text{{kPa}}\\]

\\[Q_s = f_s(\\pi DL) = {fs41:.1f}\\,\\pi(0.35)(12) = {Qs:.0f}\\ \\text{{kN}}\\]

In practice the effective stress stops growing below a critical depth (about 10–20 diameters), which this simple estimate ignores.""",
  unit="kN")

# =====================================================================
# Transportation
# =====================================================================

V42, t42, a42 = 45, 2.5, 11.2
SSD = 1.47 * V42 * t42 + 1.075 * V42 ** 2 / a42
q(42, "TRAN", "Geometric design", 3,
  "Using a perception-reaction time of 2.5 s and a deceleration rate of 11.2 ft/s², the stopping sight distance on a level road with a design speed of 45 mph is most nearly:",
  (SSD, f"SSD = 1.47(45)(2.5) + 1.075(45)²/11.2 = {1.47 * V42 * t42:.0f} + {1.075 * V42 ** 2 / a42:.0f} = {SSD:.0f} ft."),
  [(1.075 * V42 ** 2 / a42, "This is the braking distance alone; the distance traveled during the reaction time must be added."),
   (1.47 * V42 * 1.0 + 1.075 * V42 ** 2 / a42, "This uses a 1.0 s reaction time (the value for signal timing); AASHTO SSD uses 2.5 s."),
   (1.47 * V42 * t42 + 1.075 * (1.47 * V42) ** 2 / a42, "This puts the speed in ft/s into 1.075V²/a, which already expects mph.")],
  f"""\\[SSD = 1.47Vt + 1.075\\frac{{V^2}}{{a}} = 1.47(45)(2.5) + 1.075\\frac{{(45)^2}}{{11.2}} = {1.47 * V42 * t42:.1f} + {1.075 * V42 ** 2 / a42:.1f} = {SSD:.0f}\\ \\text{{ft}}\\]

V is in mph in both terms; the constants 1.47 and 1.075 do the unit conversion. On a grade G, the braking term becomes \\(V^2/[30(a/32.2 \\pm G)]\\).""",
  unit="ft")

W43, v43, walk = 60, 3.5, 7
q(43, "TRAN", "Traffic control devices", 3,
  "A crosswalk at a signalized intersection is 60 ft long, curb to curb. Using the MUTCD walking speed of 3.5 ft/s, the pedestrian clearance time (flashing DON'T WALK) is most nearly:",
  (W43 / v43, f"Clearance = distance/speed = 60/3.5 = {W43 / v43:.1f} s."),
  [(W43 / 2 / v43, "This times only half the crossing, to the centerline; pedestrians must reach the far curb."),
   (W43 / 4.0, "This uses 4.0 ft/s, the walking speed in older editions of the MUTCD."),
   (W43 / v43 + walk, "This adds the 7 s WALK interval; the clearance interval follows the WALK display.")],
  f"""\\[t_{{clearance}} = \\frac{{\\text{{crossing distance}}}}{{\\text{{walking speed}}}} = \\frac{{60}}{{3.5}} = {W43 / v43:.1f}\\ \\text{{s}}\\]

The pedestrian phase is the WALK interval (at least 7 s, 4 s in some cases) followed by this clearance time. A walking speed of 3.0 ft/s or less is used where many slower pedestrians cross.""",
  unit="s")

q1, k1, q2, k2 = 1800, 30, 1200, 120
w44 = (q2 - q1) / (k2 - k1)
text_q(44, "TRAN", "Traffic capacity and flow theory", 6,
  "Upstream of a lane closure, traffic flows at 1,800 veh/h with a density of 30 veh/mi. In the queue behind the closure, the flow is 1,200 veh/h and the density is 120 veh/mi. The shock wave at the back of the queue moves:",
  [("About 6.7 mph upstream", True, f"w = (q₂ − q₁)/(k₂ − k₁) = (1,200 − 1,800)/(120 − 30) = {w44:.1f} mph; the negative sign means it moves upstream, so the queue grows."),
   ("About 50 mph upstream", False, "This is the difference between the two stream speeds (60 − 10 mph), not the speed of the boundary between the states."),
   ("About 6.7 mph downstream", False, "This loses the sign: the flow drops while the density rises, so the wave moves against traffic."),
   ("About 20 mph downstream", False, "This divides the sum of the flows by the sum of the densities, which is not a wave speed.")],
  f"""The speed of a shock wave between two traffic states is

\\[w = \\frac{{q_2 - q_1}}{{k_2 - k_1}} = \\frac{{1{{,}}200 - 1{{,}}800}}{{120 - 30}} = {w44:.2f}\\ \\text{{mph}}\\]

A negative value means the wave moves upstream (against traffic), so the back of the queue grows at about 6.7 mph. The vehicles themselves move at 60 mph (upstream) and 10 mph (in the queue).""")

text_q(45, "TRAN", "Pavement system design", 3,
  "In a jointed plain concrete pavement, smooth dowel bars are placed across the transverse joints mainly to:",
  [("Hold adjacent lanes together at the longitudinal joint", False, "That is the job of deformed tie bars at longitudinal joints."),
   ("Control the width of shrinkage cracks within the slab", False, "That is done by distributed steel in jointed reinforced or continuously reinforced pavements."),
   ("Raise the flexural strength (modulus of rupture) of the concrete", False, "Dowels do not change the strength of the concrete itself."),
   ("Transfer wheel loads across the joint and reduce faulting", True, "Smooth dowels let the slabs expand and contract but carry shear across the joint, so the slab ends deflect together.")],
  """Steel in rigid pavements:

- **Dowel bars** (smooth, greased, at transverse joints): load transfer across the joint while allowing movement; they prevent faulting and pumping.
- **Tie bars** (deformed, at longitudinal joints): keep lanes from separating; they are not designed for load transfer.
- **Distributed or continuous reinforcement** (JRCP, CRCP): holds cracks tight.

Rigid pavements carry load by slab bending, so their thickness depends on the concrete's modulus of rupture and the subgrade's modulus of reaction k.""")

N46, CMF46, cost46, Cc, i46, n46 = 12, 0.75, 80_000, 450_000, 0.06, 10
PA = (1 - (1 + i46) ** -n46) / i46
B46 = N46 * (1 - CMF46) * cost46 * PA
q(46, "TRAN", "Transportation planning", 6,
  "An intersection averages 12 injury crashes per year, each costing $80,000. A $450,000 improvement has a crash modification factor of 0.75 and a 10-year life. At 6% interest, the benefit-cost ratio of the improvement is most nearly:",
  (B46 / Cc, f"Crashes avoided = 12(1 − 0.75) = 3/yr; benefit = 3(80,000)(P/A,6%,10) = 240,000({PA:.4f}) = ${B46:,.0f}; B/C = {B46 / Cc:.2f}."),
  [(N46 * (1 - CMF46) * cost46 / Cc, "This counts only one year of benefits."),
   (N46 * (1 - CMF46) * cost46 * n46 / Cc, "This adds 10 years of benefits without discounting them."),
   (N46 * CMF46 * cost46 * PA / Cc, "This treats the CMF of 0.75 as the share of crashes removed; it is the share that remain.")],
  f"""A CMF multiplies the expected crashes, so the reduction is \\(1 - CMF\\):

\\[\\Delta N = 12(1 - 0.75) = 3\\ \\text{{crashes/yr}}, \\qquad \\text{{annual benefit}} = 3(\\$80{{,}}000) = \\$240{{,}}000\\]

\\[PW_{{benefits}} = 240{{,}}000\\,(P/A, 6\\%, 10) = 240{{,}}000({PA:.4f}) = \\${B46:,.0f}\\]

\\[B/C = \\frac{{{B46:,.0f}}}{{450{{,}}000}} = {B46 / Cc:.2f}\\]

B/C > 1, so the improvement is justified.""",
  fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Construction
# =====================================================================

hi, lo, interval, dist_in, scale = 112, 104, 2, 2.4, 50
run = dist_in * scale
grade = (hi - lo) / run
q(47, "CONS", "Interpretation of engineering drawings", 4,
  "On a site plan drawn at 1 in = 50 ft with a 2 ft contour interval, a proposed path crosses five contour lines, labeled 112, 110, 108, 106 and 104, in a straight line 2.4 in long on the drawing, from the 112 contour to the 104 contour. The average grade of the path is most nearly:",
  (grade, f"Rise = 112 − 104 = 8 ft; run = 2.4 × 50 = 120 ft; grade = 8/120 = {100 * grade:.2f}%."),
  [(5 * interval / run, "This counts five intervals because there are five contour lines; five lines bound only four intervals (8 ft)."),
   ((hi - lo) / (run * 12), "This multiplies the run by 12, as if the scale were in inches."),
   ((hi - lo) / (run / 12), "This divides the run by 12; at 1 in = 50 ft, 2.4 in is already 120 ft.")],
  f"""\\[\\text{{rise}} = 112 - 104 = 8\\ \\text{{ft}} \\quad (4\\ \\text{{intervals of}}\\ 2\\ \\text{{ft}})\\]

\\[\\text{{run}} = 2.4\\ \\text{{in}} \\times 50\\ \\frac{{\\text{{ft}}}}{{\\text{{in}}}} = 120\\ \\text{{ft}}, \\qquad \\text{{grade}} = \\frac{{8}}{{120}} = {100 * grade:.2f}\\%\\]

Closely spaced contours mean steep ground; contours that point uphill (V-shapes) mark a stream or swale.""",
  fmt=pct)

net = {"A": (4, []), "B": (7, ["A"]), "C": (2, ["A"]), "D": (3, ["C"]), "E": (4, ["B", "D"]),
       "F": (5, ["B"]), "G": (3, ["E", "F"])}
ES, EF = {}, {}
for k, (dur, pre) in net.items():
    ES[k] = max((EF[p] for p in pre), default=0)
    EF[k] = ES[k] + dur
end = max(EF.values())
succ = {k: [s for s, (_, pre) in net.items() if k in pre] for k in net}
LF, LS = {}, {}
for k in reversed(list(net)):
    LF[k] = min((LS[s] for s in succ[k]), default=end)
    LS[k] = LF[k] - net[k][0]
FF_D = min(ES[s] for s in succ["D"]) - EF["D"]
TF_D = LF["D"] - EF["D"]
assert (end, FF_D, TF_D) == (19, 2, 3)
q(48, "CONS", "Project controls", 6,
  "A project has these activities (duration in days; predecessors): A (4; none), B (7; A), C (2; A), D (3; C), E (4; B and D), F (5; B) and G (3; E and F). The free float of activity D is most nearly:",
  (FF_D, f"ES/EF: A 0–4, B 4–11, C 4–6, D 6–9, E 11–15, F 11–16, G 16–19. FF_D = ES_E − EF_D = 11 − 9 = {FF_D} days."),
  [(TF_D, "This is D's total float (LF − EF = 12 − 9); free float is measured against the successor's early start."),
   (ES["E"] - ES["D"], "This subtracts D's early start instead of its early finish."),
   (EF["E"] - EF["D"], "This subtracts from E's early finish instead of its early start.")],
  f"""Forward pass (ES, EF): A 0–4, B 4–11, C 4–6, D 6–9, E max(11, 9) = 11–15, F 11–16, G max(15, 16) = 16–19. The project takes 19 days on the critical path A–B–F–G.

\\[FF_D = ES_E - EF_D = 11 - 9 = {FF_D}\\ \\text{{days}}\\]

Backward pass: LF of E = 16, so LS of E = 12 and LF of D = 12, giving

\\[TF_D = LF_D - EF_D = 12 - 9 = {TF_D}\\ \\text{{days}}\\]

D can slip 2 days without delaying E's early start, and 3 days without delaying the project.""",
  unit="days", fmt=lambda x: f"{x:.0f}")

C0, I0, I1, F0, F1 = 3.2e6, 1850, 2310, 0.95, 1.08
C49 = C0 * (I1 / I0) * (F1 / F0)
q(49, "CONS", "Construction estimating", 4,
  "A similar building cost $3.2 million when the construction cost index was 1,850, in a city with a location factor of 0.95. The index is now 2,310, and the new building will be in a city with a location factor of 1.08. The estimated cost of the new building is most nearly:",
  (C49, f"C = 3.2M(2,310/1,850)(1.08/0.95) = ${C49 / 1e6:.2f} million."),
  [(C0 * (I0 / I1) * (F1 / F0), "This inverts the cost index ratio; costs rise with the index."),
   (C0 * (I1 / I0) * (F0 / F1), "This inverts the location factor ratio; the new city is the more expensive one."),
   (C0 * (I1 / I0), "This adjusts for time but not for location.")],
  f"""Adjust for time with the cost index and for place with the location factor:

\\[C_{{new}} = C_{{old}}\\left(\\frac{{I_{{now}}}}{{I_{{then}}}}\\right)\\left(\\frac{{F_{{new}}}}{{F_{{old}}}}\\right) = 3.2\\left(\\frac{{2{{,}}310}}{{1{{,}}850}}\\right)\\left(\\frac{{1.08}}{{0.95}}\\right) = \\${C49 / 1e6:.2f}\\ \\text{{million}}\\]""",
  fmt=million)

text_q(50, "CONS", "Project administration", 4,
  "During excavation, a contractor hits rock at a depth where the boring logs in the contract documents showed only clay. The contractor's usual remedy for the added cost is a claim under the contract's:",
  [("Type II differing site conditions clause", False, "Type II covers unusual conditions that the documents are silent about; here the documents showed something different."),
   ("Force majeure clause", False, "Force majeure covers events beyond either party's control, such as war, strikes or extreme weather, and usually grants time only."),
   ("Liquidated damages clause", False, "Liquidated damages are what the contractor owes the owner for late completion, not a basis for a claim."),
   ("Type I differing site conditions clause", True, "Type I applies when subsurface conditions differ materially from those indicated in the contract documents.")],
  """Differing site conditions (DSC) clauses shift the risk of unknown subsurface conditions to the owner, so bidders need not add large contingencies:

- **Type I:** conditions differ materially from those **indicated in the contract documents** (borings, plans).
- **Type II:** unknown physical conditions of an **unusual nature**, differing from those ordinarily encountered, where the documents say nothing.

The contractor must give prompt written notice before disturbing the condition; the owner then investigates and issues a change order if the claim is valid.""")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "")
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 25, len(QUESTIONS)
    assert [e["id"] for e in QUESTIONS] == [f"PX2-{n:04d}" for n in range(26, 51)]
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
        print(f'{e["id"]}  {e["domain"]:4} {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:18]}  |  ' +
              "  ".join(c["text"][:14] for c in e["choices"]))
    assert max(letters.values()) <= 7 and min(letters.values()) >= 6, letters


if __name__ == "__main__":
    main()
