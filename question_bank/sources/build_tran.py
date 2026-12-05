"""Build the Transportation Engineering question bank (question_bank/tran_batch1.json) and its
figures (static/figures/tran/tran-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_tran.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import arrow, hdim, line, path, svg, text

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "tran"
OUT = ROOT / "question_bank" / "tran_batch1.json"
QUESTIONS = []
FIGURES = {}

GEOM = "Geometric design"
PAVE = "Pavement system design"
FLOW = "Traffic capacity and flow theory"
CTRL = "Traffic control devices"
PLAN = "Transportation planning"


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}"


SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(x):
    """3 significant figures; powers of ten written as 5.75 × 10⁶."""
    exp = int(math.floor(math.log10(abs(x))))
    if -2 <= exp <= 4:
        return sig(x)
    return f"{x / 10 ** exp:.2f} × 10{str(exp).translate(SUP)}"


def sta(x):
    """A station in feet written as 36+04.08."""
    return f"{int(x // 100)}+{x % 100:05.2f}"


def _entry(num, skill, score, stem, explanation, figure):
    entry = {
        "id": f"TRAN-{num:04d}", "section": "FEC", "domain": "TRAN", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"tran/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"TRAN-{num:04d}: choices must differ after rounding: {texts}"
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


rad = math.radians
f2 = lambda x: f"{x:.2f}"

# =====================================================================
# Geometric design
# =====================================================================

# 1. Stationing of a horizontal curve
PI1, D1, R1 = 3240.00, 36, 1200
T1 = R1 * math.tan(rad(D1 / 2))
L1 = R1 * rad(D1)
LC1 = 2 * R1 * math.sin(rad(D1 / 2))
PC1 = PI1 - T1
FIGURES["tran-curve.svg"] = svg(500, 360,
    path("M152.8,121.5 A230,230 0 0,1 347.2,121.5"),
    line(94.5, 148.7, 250, 76.2), line(250, 76.2, 405.5, 148.7),
    line(250, 76.2, 312, 47.3, "dash"),
    line(250, 330, 152.8, 121.5, "thin"), line(250, 330, 347.2, 121.5, "thin"),
    '<circle cx="250" cy="330" r="3" style="fill:#111"/>', text(262, 345, "O", "start"),
    '<circle cx="152.8" cy="121.5" r="3.5" style="fill:#111"/>', '<circle cx="347.2" cy="121.5" r="3.5" style="fill:#111"/>',
    '<circle cx="250" cy="76.2" r="3.5" style="fill:#111"/>',
    text(142, 112, "PC", "end"), text(358, 112, "PT", "start"), text(250, 64, "PI"),
    path("M285,60 A40,40 0 0,1 287,93", "thin"), text(296, 84, "Δ", "start"),
    text(190, 87, "T", cls="i"), text(188, 236, "R", "end", "i"), text(312, 236, "R", "start", "i"),
    text(250, 124, "L", cls="i"))
q(1, GEOM, 4,
  "A horizontal curve with a radius of 1,200 ft joins two tangents that intersect at station 32+40.00 with a deflection angle Δ = 36°, as shown. The station of the PT is most nearly:",
  (PC1 + L1, f"T = R tan(Δ/2) = {T1:.2f} ft; PC = 32+40.00 − {T1:.2f} = {sta(PC1)}; L = RΔ = {L1:.2f} ft; PT = PC + L = {sta(PC1 + L1)}."),
  [(PI1 + T1, "This adds T to the PI station; stations run along the curve, so PT = PC + L."),
   (PC1 + LC1, "This adds the long chord; the stationing follows the arc length L."),
   (PI1 + L1, "This adds L to the PI station; L is measured from the PC.")],
  f"""\\[T = R\\tan\\frac{{\\Delta}}{{2}} = 1{{,}}200\\tan 18^\\circ = {T1:.2f}\\ \\text{{ft}}, \\qquad L = \\frac{{\\pi R\\Delta}}{{180^\\circ}} = \\frac{{\\pi(1{{,}}200)(36^\\circ)}}{{180^\\circ}} = {L1:.2f}\\ \\text{{ft}}\\]

\\[\\text{{PC}} = 3{{,}}240.00 - {T1:.2f} = {PC1:.2f} \\;(\\text{{sta }} {sta(PC1)}), \\qquad \\text{{PT}} = {PC1:.2f} + {L1:.2f} = {PC1 + L1:.2f} \\;(\\text{{sta }} {sta(PC1 + L1)})\\]

The PT is always **less** than PI + T, because the curve is shorter than the two tangents.""",
  figure="tran-curve.svg", fmt=sta)

# 2. Minimum radius
V2, e2, f2_ = 65, 0.06, 0.11
q(2, GEOM, 3,
  "A highway curve is designed for 65 mph with a maximum superelevation of 0.06 and a side friction factor of 0.11. The minimum radius is most nearly:",
  (V2 ** 2 / (15 * (e2 + f2_)), f"R = V²/[15(e + f)] = 65²/[15(0.17)] = {V2 ** 2 / (15 * (e2 + f2_)):,.0f} ft."),
  [(V2 ** 2 / (15 * e2), "This leaves out side friction."),
   (V2 ** 2 / (15 * f2_), "This leaves out the superelevation; e and f together resist the outward pull."),
   ((V2 * 1.4667) ** 2 / (15 * (e2 + f2_)), "This puts V in ft/s into a formula written for mph.")],
  f"""\\[R_{{min}} = \\frac{{V^2}}{{15(e + f)}} = \\frac{{65^2}}{{15(0.06 + 0.11)}} = {V2 ** 2 / (15 * (e2 + f2_)):,.0f}\\ \\text{{ft}}\\]

(V in mph, R in ft.) The SI form is \\(R = V^2/[127(e + f)]\\) with V in km/h and R in m.""",
  unit="ft")

# 3. Stopping sight distance on a downgrade
V3, t3, a3, G3 = 50, 2.5, 11.2, -0.03
ag = a3 / 32.2
SSD3 = 1.47 * V3 * t3 + V3 ** 2 / (30 * (ag + G3))
q(3, GEOM, 4,
  "Using a perception-reaction time of 2.5 s and a deceleration rate of 11.2 ft/s², the stopping sight distance for a design speed of 50 mph on a 3% downgrade is most nearly:",
  (SSD3, f"SSD = 1.47Vt + V²/[30(a/g + G)] = {1.47 * V3 * t3:.1f} + 2,500/[30(0.348 − 0.03)] = {SSD3:.0f} ft."),
  [(1.47 * V3 * t3 + V3 ** 2 / (30 * ag), "This ignores the grade; a downgrade lengthens the braking distance."),
   (1.47 * V3 * t3 + V3 ** 2 / (30 * (ag - G3)), "This treats the downgrade as an upgrade (G = +0.03)."),
   (V3 ** 2 / (30 * (ag + G3)), "This is the braking distance alone; add the 1.47Vt traveled during perception-reaction.")],
  f"""\\[SSD = 1.47Vt + \\frac{{V^2}}{{30\\left(\\frac{{a}}{{g}} + G\\right)}} = 1.47(50)(2.5) + \\frac{{50^2}}{{30\\left(\\frac{{11.2}}{{32.2}} - 0.03\\right)}} = {1.47 * V3 * t3:.1f} + {V3 ** 2 / (30 * (ag + G3)):.1f} = {SSD3:.0f}\\ \\text{{ft}}\\]

G is negative for a downgrade.""",
  unit="ft")

# 4. Crest vertical curve length for SSD
A4, S4 = 5, 500
L4 = A4 * S4 ** 2 / 2158
q(4, GEOM, 4,
  "A crest vertical curve joins a +3.0% grade to a −2.0% grade. The design stopping sight distance is 500 ft (driver eye 3.5 ft, object 2.0 ft). Assuming the sight distance is less than the curve length, the minimum curve length is most nearly:",
  (L4, f"A = |−2.0 − 3.0| = 5; L = AS²/2,158 = 5(500)²/2,158 = {L4:.0f} ft (> S, as assumed)."),
  [(1 * S4 ** 2 / 2158, "This takes A = 3.0 − 2.0 = 1; A is the algebraic difference, |G₂ − G₁| = 5."),
   (0.05 * S4 ** 2 / 2158, "This uses A = 0.05; in this formula A is in percent."),
   (A4 * S4 ** 2 / 1329, "This uses 1,329, the old constant for a 0.5 ft object; current AASHTO uses a 2.0 ft object and 2,158.")],
  f"""\\[A = |G_2 - G_1| = |-2.0 - 3.0| = 5\\%, \\qquad L = \\frac{{AS^2}}{{2{{,}}158}} = \\frac{{5(500)^2}}{{2{{,}}158}} = {L4:.0f}\\ \\text{{ft}}\\]

L > S, so the S < L formula was the right one. If it had come out shorter than S, use \\(L = 2S - 2{{,}}158/A\\).""",
  unit="ft")

# 5. High point of a crest vertical curve
PVI5, E5, g1, g2, L5 = 2000, 350.00, 2.5, -1.5, 600
BVC5 = PVI5 - L5 / 2
Eb = E5 - g1 * (L5 / 2) / 100
r5 = (g2 - g1) / (L5 / 100)
xh = -g1 / r5
Eh = Eb + g1 * xh + r5 / 2 * xh ** 2
FIGURES["tran-vcurve.svg"] = svg(520, 230,
    line(40, 180, 260, 92, "dash"), line(260, 92, 490, 152, "dash"),
    path("M80,164 Q260,92 440,139"),
    '<circle cx="80" cy="164" r="3.5" style="fill:#111"/>', '<circle cx="440" cy="139" r="3.5" style="fill:#111"/>',
    '<circle cx="260" cy="92" r="3.5" style="fill:#111"/>',
    text(88, 184, "BVC", "start"), text(448, 160, "EVC", "start"), text(260, 40, "PVI: sta 20+00"), text(260, 58, "elev 350.00 ft"),
    text(110, 132, "+2.5%"), text(410, 112, "−1.5%"),
    line(80, 172, 80, 205, "thin"), line(440, 147, 440, 205, "thin"),
    hdim(200, 80, 440, "L = 600 ft", below=True))
q(5, GEOM, 5,
  "The crest vertical curve shown joins a +2.5% grade to a −1.5% grade. The PVI is at station 20+00, elevation 350.00 ft, and the curve is 600 ft long. The elevation of the highest point on the curve is most nearly:",
  (Eh, f"BVC at 17+00, elev {Eb:.2f}; r = (−1.5 − 2.5)/6 = {r5:.3f} %/sta; high point at x = 2.5/{-r5:.3f} = {xh:.2f} sta; y = {Eb:.2f} + 2.5({xh:.2f}) − {-r5 / 2:.4f}({xh:.2f})² = {Eh:.2f} ft."),
  [(E5, "This is the PVI elevation; the curve passes below the PVI."),
   (E5 - (g1 - g2) * L5 / 800, "This is the curve elevation at the PVI station (PVI − AL/800); the high point is farther along, where the grade is zero."),
   (Eb + g1 * xh + r5 * xh ** 2, "This leaves out the ½ in (r/2)x², which brings you back to the BVC elevation.")],
  f"""Work from the BVC, at station 20+00 − 3+00 = 17+00:

\\[y_{{BVC}} = 350.00 - 0.025(300) = {Eb:.2f}\\ \\text{{ft}}, \\qquad r = \\frac{{G_2 - G_1}}{{L}} = \\frac{{-1.5 - 2.5}}{{6\\ \\text{{sta}}}} = {r5:.4f}\\ \\%/\\text{{sta}}\\]

The grade is zero at

\\[x = -\\frac{{G_1}}{{r}} = \\frac{{2.5}}{{{-r5:.4f}}} = {xh:.2f}\\ \\text{{sta}} \\;(\\text{{sta }} {sta(BVC5 + 100 * xh)})\\]

\\[y = y_{{BVC}} + G_1x + \\frac{{r}}{{2}}x^2 = {Eb:.2f} + 2.5({xh:.2f}) - {-r5 / 2:.4f}({xh:.2f})^2 = {Eh:.2f}\\ \\text{{ft}}\\]""",
  unit="ft", figure="tran-vcurve.svg", fmt=f2)

# 6. Horizontal sightline offset
R6, S6 = 800, 400
ang6 = 28.65 * S6 / R6
M6 = R6 * (1 - math.cos(rad(ang6)))
q(6, GEOM, 4,
  "A horizontal curve has a radius of 800 ft measured to the center of the inside lane. To provide a stopping sight distance of 400 ft, the minimum clear distance from the center of the inside lane to a roadside obstruction is most nearly:",
  (M6, f"HSO = R[1 − cos(28.65S/R)] = 800[1 − cos {ang6:.3f}°] = {M6:.1f} ft."),
  [(R6 * (1 - math.cos(rad(57.3 * S6 / R6))), "This uses 57.3S/R, the full central angle; the sightline spans half of it, 28.65S/R."),
   (R6 * (1 - math.sin(rad(ang6))), "This uses sine in place of cosine."),
   (R6 * (1 - math.cos(ang6)), "This takes the cosine of 14.3 in radians; 28.65S/R is in degrees.")],
  f"""\\[HSO = R\\left[1 - \\cos\\left(\\frac{{28.65S}}{{R}}\\right)\\right] = 800\\left[1 - \\cos\\left(\\frac{{28.65(400)}}{{800}}\\right)\\right] = 800(1 - \\cos {ang6:.3f}^\\circ) = {M6:.1f}\\ \\text{{ft}}\\]

The angle is in degrees: 28.65 = 90/π, half of 57.3°/rad. Trees, cut slopes or buildings must stay outside this offset.""",
  unit="ft", fmt=lambda x: f"{x:.3g}")

text_q(7, GEOM, 2,
  "The main operational drawback of a full cloverleaf interchange is:",
  [("It needs traffic signals on the crossroad", False, "A full cloverleaf has no signals or left turns across traffic; that is a drawback of a diamond."),
   ("Weaving between entering and exiting loop-ramp traffic", True,
    "Traffic entering from one loop must cross traffic leaving for the next loop in a short distance on the freeway."),
   ("It provides no access for some movements", False, "A full cloverleaf serves all eight turning movements."),
   ("It requires left-hand exits from the freeway", False, "All cloverleaf ramps exit and enter on the right.")],
  """Common interchange types:

- **Diamond:** simple and compact, but left turns on the crossroad need signals or stop control.
- **Partial cloverleaf (parclo):** loops in some quadrants; fewer conflicts than a diamond.
- **Full cloverleaf:** no signals, but loops create **weaving** on the freeway between successive loops; collector-distributor roads move the weave off the main lanes.
- **Directional:** high-speed direct ramps for every movement; the most expensive.""")

# =====================================================================
# Pavement system design
# =====================================================================

N8, LEFs, LEFt, yrs = 400, 0.189, 0.857, 20
TF8 = LEFs + 2 * LEFt
ESAL8 = N8 * TF8 * 365 * yrs
q(8, PAVE, 3,
  "The design lane of a highway carries 400 trucks per day, all of one type: a 12-kip single axle (load equivalency factor 0.189) and two 32-kip tandem axles (0.857 each, from the FE Reference Handbook's table). With no traffic growth, the total 18-kip ESALs over a 20-year design life are most nearly:",
  (ESAL8, f"Truck factor = 0.189 + 2(0.857) = {TF8:.3f}; ESAL = 400({TF8:.3f})(365)(20) = {sci(ESAL8)}."),
  [(N8 * (LEFs + LEFt) * 365 * yrs, "This counts one tandem axle; the truck has two."),
   (2 * ESAL8, "This doubles for two directions; the 400 trucks are already in the design lane."),
   (N8 * TF8 * yrs, "This leaves out the 365 days per year.")],
  f"""\\[TF = 0.189 + 2(0.857) = {TF8:.3f}\\ \\text{{ESAL per truck}}\\]

\\[ESAL = (400\\ \\text{{trucks/day}})({TF8:.3f})(365)(20) = {ESAL8:,.0f}\\]

With growth, multiply the first-year ESALs by the growth factor \\([(1 + g)^n - 1]/g\\) in place of n.""",
  fmt=sci)

P9 = 24
q(9, PAVE, 2,
  "Using the fourth-power law, one pass of a 24-kip single axle does about how many times the pavement damage of one pass of the standard 18-kip single axle?",
  ((P9 / 18) ** 4, f"(24/18)⁴ = {(P9 / 18) ** 4:.2f}."),
  [(P9 / 18, "This uses the load ratio directly; damage grows with about the fourth power of the load."),
   ((P9 / 18) ** 2, "This squares the ratio; the exponent is about 4."),
   ((P9 / 18) ** 3, "This cubes the ratio; the exponent is about 4.")],
  f"""\\[LEF \\approx \\left(\\frac{{P}}{{18}}\\right)^4 = \\left(\\frac{{24}}{{18}}\\right)^4 = {(P9 / 18) ** 4:.2f}\\]

A 33% heavier axle does about three times the damage, which is why overloaded trucks matter so much.""",
  fmt=lambda x: f"{x:.3g}")

SN10, a1, a2, D2, m2, a3, D3, m3 = 4.2, 0.44, 0.14, 8, 1.0, 0.11, 10, 0.9
base, sub = a2 * D2 * m2, a3 * D3 * m3
D1 = (SN10 - base - sub) / a1
q(10, PAVE, 4,
  "A flexible pavement needs a structural number of 4.2. It will have an 8 in granular base (a₂ = 0.14, m₂ = 1.0) and a 10 in subbase (a₃ = 0.11, m₃ = 0.9) under an asphalt surface (a₁ = 0.44). The minimum asphalt thickness is most nearly:",
  (D1, f"SN = a₁D₁ + a₂D₂m₂ + a₃D₃m₃: 4.2 = 0.44D₁ + {base:.2f} + {sub:.2f}, D₁ = {D1:.2f} in."),
  [((SN10 - base - a3 * D3) / a1, "This leaves out the subbase drainage coefficient m₃ = 0.9."),
   (SN10 / a1, "This ignores the base and subbase; they carry part of the required SN."),
   ((SN10 - base - sub) * a1, "This multiplies by a₁; solve SN₁ = a₁D₁ for D₁ by dividing.")],
  f"""\\[SN = a_1D_1 + a_2D_2m_2 + a_3D_3m_3\\]

\\[4.2 = 0.44D_1 + 0.14(8)(1.0) + 0.11(10)(0.9) = 0.44D_1 + {base:.2f} + {sub:.2f}\\]

\\[D_1 = \\frac{{4.2 - {base + sub:.2f}}}{{0.44}} = {D1:.2f}\\ \\text{{in}}\\]

In practice, round up to the nearest half inch: 5.0 in.""",
  unit="in", fmt=lambda x: f"{x:.3g}")

text_q(11, PAVE, 2,
  "Repeated tensile strain at the bottom of the asphalt layer under wheel loads causes which pavement distress?",
  [("Transverse (thermal) cracking", False, "Thermal cracks form when the asphalt shrinks in cold weather, not from wheel loads."),
   ("Rutting", False, "Rutting is permanent deformation from vertical compressive strain, often at the top of the subgrade."),
   ("Bleeding", False, "Bleeding is excess binder rising to the surface, a mix-design problem."),
   ("Alligator (fatigue) cracking", True, "Cracks start at the bottom of the layer and spread up into an interconnected pattern in the wheel paths.")],
  """Mechanistic-empirical design controls two critical strains:

- **Horizontal tensile strain at the bottom of the asphalt** → fatigue (alligator) cracking.
- **Vertical compressive strain at the top of the subgrade** → rutting.

Thermal cracking, bleeding and raveling come from climate and materials rather than load.""")

# =====================================================================
# Traffic capacity and flow theory
# =====================================================================

vf, kj, v12 = 60, 200, 45
k12 = kj * (1 - v12 / vf)
q(12, FLOW, 4,
  "A freeway lane follows the Greenshields model with a free-flow speed of 60 mph and a jam density of 200 veh/mi. When the space-mean speed is 45 mph, the flow is most nearly:",
  (v12 * k12, f"k = kj(1 − v/vf) = 200(0.25) = {k12:.0f} veh/mi; q = vk = 45({k12:.0f}) = {v12 * k12:,.0f} veh/h."),
  [(vf * kj / 4, "This is the capacity, vf·kj/4, reached only at 30 mph."),
   (v12 * kj * v12 / vf, "This takes k = kj(v/vf); density falls as speed rises, so k = kj(1 − v/vf)."),
   (v12 * kj, "This uses the jam density; at jam density the speed is zero.")],
  f"""Greenshields: speed falls linearly with density, \\(v = v_f(1 - k/k_j)\\).

\\[k = k_j\\left(1 - \\frac{{v}}{{v_f}}\\right) = 200\\left(1 - \\frac{{45}}{{60}}\\right) = {k12:.0f}\\ \\text{{veh/mi}}, \\qquad q = vk = 45({k12:.0f}) = {v12 * k12:,.0f}\\ \\text{{veh/h}}\\]

Capacity is \\(q_{{max}} = v_fk_j/4 = 3{{,}}000\\) veh/h, at \\(v = v_f/2\\) and \\(k = k_j/2\\).""",
  unit="veh/h")

c13 = [420, 465, 510, 480]
V13 = sum(c13)
q(13, FLOW, 2,
  "Fifteen-minute counts during the peak hour at a site are 420, 465, 510 and 480 vehicles. The peak hour factor is most nearly:",
  (V13 / (4 * max(c13)), f"PHF = V/(4V₁₅) = {V13:,}/[4(510)] = {V13 / (4 * max(c13)):.3f}."),
  [(4 * max(c13) / V13, "This inverts the ratio; the PHF cannot exceed 1."),
   (V13 / (4 * min(c13)), "This uses the lowest 15-minute count; the PHF uses the highest, and cannot exceed 1."),
   (V13 / (4 * V13 / 4), "This divides by four times the average count, which always gives 1.")],
  f"""\\[PHF = \\frac{{V}}{{4V_{{15}}}} = \\frac{{420 + 465 + 510 + 480}}{{4(510)}} = \\frac{{{V13:,}}}{{2{{,}}040}} = {V13 / (4 * max(c13)):.3f}\\]

The PHF is between 0.25 and 1. Divide an hourly volume by the PHF to get the peak 15-minute flow rate used in capacity analysis.""",
  fmt=lambda x: f"{x:.3f}")

t14, d14 = [10, 12, 14, 16], 1000
sms = d14 / (sum(t14) / len(t14))
tms = sum(d14 / t for t in t14) / len(t14)
q(14, FLOW, 4,
  "Four vehicles cross a 1,000 ft section of road in 10, 12, 14 and 16 s. The space-mean speed is most nearly:",
  (sms / 1.4667, f"vs = d/t̄ = 1,000/13 = {sms:.1f} ft/s = {sms / 1.4667:.1f} mph."),
  [(tms / 1.4667, "This is the time-mean speed, the average of the individual speeds; space-mean speed uses the average travel time."),
   (sms, "This is in ft/s, not mph."),
   (sms * 1.4667, "This multiplies by 1.467; 1 mph = 1.467 ft/s, so divide.")],
  f"""\\[v_s = \\frac{{d}}{{\\bar t}} = \\frac{{1{{,}}000}}{{(10 + 12 + 14 + 16)/4}} = \\frac{{1{{,}}000}}{{13}} = {sms:.1f}\\ \\text{{ft/s}} = \\frac{{{sms:.1f}}}{{1.467}} = {sms / 1.4667:.1f}\\ \\text{{mph}}\\]

The time-mean speed, \\(\\tfrac14(100 + 83.3 + 71.4 + 62.5) = {tms:.1f}\\) ft/s = {tms / 1.4667:.1f} mph, is always at least the space-mean speed. Use space-mean speed in \\(q = vk\\).""",
  unit="mph", fmt=lambda x: f"{x:.1f}")

V15, N15, PHF15, fHV15, S15 = 3000, 2, 0.92, 0.96, 62
vp15 = V15 / (PHF15 * N15 * fHV15)
D15 = vp15 / S15
text_q(15, FLOW, 4,
  "A two-lane (one direction) basic freeway segment carries 3,000 veh/h with a peak hour factor of 0.92 and a heavy-vehicle adjustment factor of 0.96. The average passenger-car speed is 62 mph. Using the density thresholds A ≤ 11, B ≤ 18, C ≤ 26, D ≤ 35, E ≤ 45 pc/mi/ln, the level of service is:",
  [("LOS C", False, f"This skips the PHF and heavy-vehicle adjustments: 1,500/62 = {1500 / 62:.1f} pc/mi/ln."),
   ("LOS D", True, f"vp = 3,000/[0.92(2)(0.96)] = {vp15:,.0f} pc/h/ln; D = {vp15:,.0f}/62 = {D15:.1f} pc/mi/ln, between 26 and 35."),
   ("LOS E", False, f"LOS E needs a density between 35 and 45 pc/mi/ln; here D = {D15:.1f}."),
   ("LOS F", False, f"This forgets to divide by the 2 lanes: D = {2 * D15:.1f} pc/mi/ln.")],
  f"""\\[v_p = \\frac{{V}}{{PHF \\cdot N \\cdot f_{{HV}}}} = \\frac{{3{{,}}000}}{{0.92(2)(0.96)}} = {vp15:,.0f}\\ \\text{{pc/h/ln}}\\]

\\[D = \\frac{{v_p}}{{S}} = \\frac{{{vp15:,.0f}}}{{62}} = {D15:.1f}\\ \\text{{pc/mi/ln}} \\quad\\Rightarrow\\quad \\text{{LOS D}}\\]""")

h16, s16 = 2.4, 120
q16 = 3600 / h16
k16 = 5280 / s16
q(16, FLOW, 3,
  "In a traffic stream the average headway is 2.4 s and the average spacing is 120 ft. The space-mean speed is most nearly:",
  (q16 / k16, f"q = 3,600/2.4 = {q16:,.0f} veh/h; k = 5,280/120 = {k16:.0f} veh/mi; v = q/k = {q16 / k16:.1f} mph."),
  [(s16 / h16, "This is spacing/headway in ft/s, not mph."),
   (s16 / h16 * 1.4667, "This multiplies ft/s by 1.467; divide to get mph."),
   (q16 / s16, "This divides the flow by the spacing; density is 5,280/spacing in veh/mi.")],
  f"""\\[q = \\frac{{3{{,}}600}}{{h}} = \\frac{{3{{,}}600}}{{2.4}} = {q16:,.0f}\\ \\text{{veh/h}}, \\qquad k = \\frac{{5{{,}}280}}{{s}} = \\frac{{5{{,}}280}}{{120}} = {k16:.0f}\\ \\text{{veh/mi}}\\]

\\[v = \\frac{{q}}{{k}} = \\frac{{{q16:,.0f}}}{{{k16:.0f}}} = {q16 / k16:.1f}\\ \\text{{mph}}\\]

Equivalently, \\(v = s/h = 120/2.4 = 50\\) ft/s = {q16 / k16:.1f} mph.""",
  unit="mph", fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Traffic control devices
# =====================================================================

t17, v17, a17 = 1.0, 45 * 1.4667, 10
y17 = t17 + v17 / (2 * a17)
q(17, CTRL, 3,
  "An approach to a signalized intersection is level and has a speed of 45 mph. Using a perception-reaction time of 1.0 s and a deceleration rate of 10 ft/s², the ITE yellow change interval is most nearly:",
  (y17, f"y = t + v/(2a + 2Gg) = 1.0 + 66/[2(10)] = {y17:.2f} s."),
  [(t17 + 45 / (2 * a17), "This uses the speed in mph; v must be in ft/s (45 mph = 66 ft/s)."),
   (t17 + v17 / a17, "This leaves out the 2 in the denominator."),
   (v17 / (2 * a17), "This leaves out the perception-reaction time.")],
  f"""\\[y = t + \\frac{{v}}{{2a + 2Gg}} = 1.0 + \\frac{{66}}{{2(10) + 0}} = {y17:.2f}\\ \\text{{s}}\\]

v = 45(1.467) = 66 ft/s; on a level approach G = 0.""",
  unit="s", fmt=f2)

W18, L18 = 60, 20
q(18, CTRL, 3,
  "The same 45 mph approach (66 ft/s) crosses an intersection 60 ft wide, and the design vehicle is 20 ft long. The all-red clearance interval is most nearly:",
  ((W18 + L18) / v17, f"r = (W + L)/v = (60 + 20)/66 = {(W18 + L18) / v17:.2f} s."),
  [(W18 / v17, "This leaves out the vehicle length; the whole vehicle must clear the far side."),
   ((W18 + L18) / 45, "This uses the speed in mph; v must be in ft/s."),
   ((W18 - L18) / v17, "This subtracts the vehicle length; it is added.")],
  f"""\\[r = \\frac{{W + L}}{{v}} = \\frac{{60 + 20}}{{66}} = {(W18 + L18) / v17:.2f}\\ \\text{{s}}\\]

The yellow and all-red intervals together make up the change and clearance period.""",
  unit="s", fmt=f2)

L19, Ys = 12, [0.30, 0.25, 0.15]
Y19 = sum(Ys)
C19 = (1.5 * L19 + 5) / (1 - Y19)
q(19, CTRL, 3,
  "A three-phase signal has a total lost time of 12 s per cycle. The critical flow ratios (v/s) of the phases are 0.30, 0.25 and 0.15. Webster's optimum cycle length is most nearly:",
  (C19, f"Y = 0.30 + 0.25 + 0.15 = 0.70; C₀ = (1.5L + 5)/(1 − Y) = (18 + 5)/0.30 = {C19:.1f} s."),
  [((L19 + 5) / (1 - Y19), "This leaves out the 1.5 on the lost time."),
   ((1.5 * L19 + 5) / Y19, "This divides by Y; the denominator is 1 − Y."),
   ((1.5 * 4 + 5) / (1 - Y19), "This uses the 4 s lost per phase in place of the 12 s total.")],
  f"""\\[Y = \\sum\\left(\\frac{{v}}{{s}}\\right)_{{crit}} = 0.30 + 0.25 + 0.15 = 0.70\\]

\\[C_0 = \\frac{{1.5L + 5}}{{1 - Y}} = \\frac{{1.5(12) + 5}}{{1 - 0.70}} = {C19:.1f}\\ \\text{{s}}\\]

Round up to a practical value such as 80 s, then split the effective green \\(C - L\\) among the phases in proportion to their v/s ratios.""",
  unit="s", fmt=lambda x: f"{x:.1f}")

text_q(20, CTRL, 1,
  "In the MUTCD, an orange background on a sign indicates:",
  [("Temporary traffic control (work zones)", True, "Orange is reserved for temporary traffic control, such as construction and maintenance."),
   ("A general warning", False, "General warning signs are yellow."),
   ("Recreational and cultural interest", False, "Those guide signs are brown."),
   ("Motorist services", False, "Service signs are blue.")],
  """MUTCD sign colors:

| Color | Use |
|---|---|
| Red | stop, yield, prohibition |
| Yellow | general warning |
| Fluorescent yellow-green | school, pedestrian and bicycle warning |
| Orange | temporary traffic control |
| White | regulatory |
| Green | guidance and directions |
| Blue | motorist services |
| Brown | recreational and cultural interest |""")

# =====================================================================
# Transportation planning
# =====================================================================

HH21, P21, A21 = 300, 3, 1.5
per21 = 0.5 + 2.1 * P21 + 1.6 * A21
q(21, PLAN, 3,
  "A trip-generation model gives daily trips per household as T = 0.5 + 2.1P + 1.6A, where P is persons and A is autos per household. A zone has 300 households averaging 3.0 persons and 1.5 autos. The daily trips produced by the zone are most nearly:",
  (HH21 * per21, f"T = 0.5 + 2.1(3.0) + 1.6(1.5) = {per21:.1f} trips/household; 300({per21:.1f}) = {HH21 * per21:,.0f} trips/day."),
  [(HH21 * (per21 - 0.5) + 0.5, "This adds the constant once for the zone; the model is per household, so the 0.5 applies to each."),
   (HH21 * (0.5 + 2.1 * P21), "This leaves out the autos term."),
   (HH21 * (0.5 + 2.1 + 1.6 * A21), "This uses one person per household in place of 3.0.")],
  f"""\\[T = 0.5 + 2.1(3.0) + 1.6(1.5) = {per21:.1f}\\ \\text{{trips per household}}\\]

\\[T_{{zone}} = 300({per21:.1f}) = {HH21 * per21:,.0f}\\ \\text{{trips/day}}\\]""",
  unit="trips/day")

P22, A2, A3, F2, F3 = 1000, 300, 500, 40, 20
T12 = P22 * A2 * F2 / (A2 * F2 + A3 * F3)
q(22, PLAN, 4,
  "Zone 1 produces 1,000 trips. Zone 2 attracts 300 trips and zone 3 attracts 500, and the friction factors from zone 1 are F₁₂ = 40 and F₁₃ = 20. Using the gravity model with no adjustment factors, the trips from zone 1 to zone 2 are most nearly:",
  (T12, f"T₁₂ = P₁A₂F₁₂/ΣAⱼF₁ⱼ = 1,000(300)(40)/[300(40) + 500(20)] = 1,000(12,000/22,000) = {T12:.0f}."),
  [(P22 * A2 / (A2 + A3), "This ignores the friction factors and splits the trips by attractions alone."),
   (P22 * (A2 / F2) / (A2 / F2 + A3 / F3), "This divides by the friction factors; a larger friction factor means a more attractive trip, so multiply."),
   (P22 - T12, "This is the trip to zone 3.")],
  f"""\\[T_{{12}} = P_1\\frac{{A_2F_{{12}}}}{{A_2F_{{12}} + A_3F_{{13}}}} = 1{{,}}000\\left[\\frac{{300(40)}}{{300(40) + 500(20)}}\\right] = 1{{,}}000\\left(\\frac{{12{{,}}000}}{{22{{,}}000}}\\right) = {T12:.0f}\\ \\text{{trips}}\\]

Zone 3 gets the remaining {P22 - T12:.0f}. Friction factors fall with travel time, so nearer zones get more trips.""",
  unit="trips")

Ua, Ub = -1.2, -2.0
Pb = math.exp(Ub) / (math.exp(Ua) + math.exp(Ub))
q(23, PLAN, 3,
  "In a binary logit mode-choice model, the utility of auto is −1.2 and the utility of bus is −2.0. The probability of choosing the bus is most nearly:",
  (Pb, f"P(bus) = e^(−2.0)/[e^(−1.2) + e^(−2.0)] = 0.135/(0.301 + 0.135) = {Pb:.3f}."),
  [(1 - Pb, "This is the probability of choosing auto."),
   (Ua / (Ua + Ub), "This divides the utilities directly; the logit model uses their exponentials."),
   (math.exp(Ub), "This is e^U for bus alone, without dividing by the sum over both modes.")],
  f"""\\[P(\\text{{bus}}) = \\frac{{e^{{U_b}}}}{{e^{{U_a}} + e^{{U_b}}}} = \\frac{{e^{{-2.0}}}}{{e^{{-1.2}} + e^{{-2.0}}}} = \\frac{{0.135}}{{0.301 + 0.135}} = {Pb:.3f}\\]

Only the difference in utilities matters: \\(P(\\text{{bus}}) = 1/(1 + e^{{U_a - U_b}}) = 1/(1 + e^{{0.8}})\\).""",
  fmt=lambda x: f"{x:.3f}")

N24, ADT24, Y24, L24 = 36, 18000, 5, 4.2
VMT24 = ADT24 * 365 * Y24 * L24
R24 = N24 * 1e6 / VMT24
q(24, PLAN, 3,
  "A 4.2 mi highway segment with an ADT of 18,000 vehicles had 36 crashes in 5 years. The crash rate per million vehicle-miles traveled is most nearly:",
  (R24, f"VMT = 18,000(365)(5)(4.2) = {VMT24:,.0f}; R = 36(10⁶)/VMT = {R24:.3f} crashes per million VMT."),
  [(N24 / VMT24, "This is crashes per vehicle-mile; multiply by 10⁶ for the rate per million VMT."),
   (N24 * 1e6 / (ADT24 * 365 * Y24), "This leaves out the segment length; a segment rate is per vehicle-mile."),
   (N24 * 1e8 / VMT24, "This is the rate per 100 million VMT, a unit some agencies report; the question (and the FE Reference Handbook) uses per million VMT.")],
  f"""The FE Reference Handbook gives the segment crash rate per million vehicle-miles:

\\[R_{{MVM}} = \\frac{{A(10^6)}}{{VMT}}, \\qquad VMT = (ADT)(365)(Y)(L) = 18{{,}}000(365)(5)(4.2) = {VMT24:,.0f}\\]

\\[R_{{MVM}} = \\frac{{36(10^6)}}{{{VMT24:,.0f}}} = {R24:.3f}\\ \\text{{crashes per million VMT}}\\]

For an intersection, use the entering vehicles and no length: \\(R = A(10^6)/[(ADT)(365)(Y)]\\) per million entering vehicles.""",
  fmt=sci)

N25, cmf1, cmf2 = 30, 0.80, 0.90
q(25, PLAN, 3,
  "An intersection averages 30 crashes per year. Two countermeasures are installed, with crash modification factors of 0.80 and 0.90. Assuming their effects are independent, the expected crashes per year afterward are most nearly:",
  (N25 * cmf1 * cmf2, f"N = 30(0.80)(0.90) = {N25 * cmf1 * cmf2:.1f} crashes/yr."),
  [(N25 * (1 - (1 - cmf1) - (1 - cmf2)), "This adds the 20% and 10% reductions; CMFs multiply."),
   (N25 * (1 - cmf1 * cmf2), "This is the number of crashes prevented, not the number expected afterward."),
   (N25 * (cmf1 + cmf2) / 2, "This averages the CMFs; they multiply.")],
  f"""\\[N_{{after}} = N_{{before}} \\times CMF_1 \\times CMF_2 = 30(0.80)(0.90) = {N25 * cmf1 * cmf2:.1f}\\ \\text{{crashes/yr}}\\]

The combined CMF is 0.72, a 28% reduction, less than the 30% you'd get by adding.""",
  unit="crashes/yr", fmt=lambda x: f"{x:.1f}")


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
