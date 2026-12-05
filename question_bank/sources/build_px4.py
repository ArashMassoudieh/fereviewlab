"""Build Practice Exam 4 (question_bank/px4_batch1.json): a 20-question mixed exam across
every FE Civil subject, weighted like the real exam.

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_px4.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "question_bank" / "px4_batch1.json"
SET = "PX4"
QUESTIONS = []


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}"


def _entry(num, domain, skill, score, stem, explanation, figure):
    entry = {
        "id": f"{SET}-{num:04d}", "question_set": SET, "section": "FEC", "domain": domain, "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"px/{figure}"
    return entry


def q(num, domain, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"{SET}-{num:04d}: choices must differ after rounding: {texts}"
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


pct = lambda x: f"{x:.2f}%"

# =====================================================================
# Mathematics (2)
# =====================================================================

A1, B1 = (6, -2, 3), (2, 1, -2)
dot1 = sum(a * b for a, b in zip(A1, B1))
nB1, nA1 = math.sqrt(sum(b * b for b in B1)), math.sqrt(sum(a * a for a in A1))
q(1, "MTH", "Vector operations", 3,
  "The scalar projection (component) of \\(\\mathbf{A} = 6\\mathbf{i} - 2\\mathbf{j} + 3\\mathbf{k}\\) onto the direction of \\(\\mathbf{B} = 2\\mathbf{i} + \\mathbf{j} - 2\\mathbf{k}\\) is most nearly:",
  (dot1 / nB1, f"A·B = 12 − 2 − 6 = {dot1}; |B| = √(4 + 1 + 4) = {nB1:.0f}; component = {dot1}/{nB1:.0f} = {dot1 / nB1:.3f}."),
  [(dot1, "This is the dot product A·B itself; it still has to be divided by |B|."),
   (dot1 / nB1 ** 2, "This is A·B/|B|², the multiplier on B in the vector projection, not the scalar component."),
   (dot1 / nA1, "This divides by |A| = 7; that gives the projection of B onto A.")],
  f"""The component of \\(\\mathbf A\\) along \\(\\mathbf B\\) is the dot product with the unit vector of \\(\\mathbf B\\):

\\[\\mathbf A \\cdot \\mathbf B = 6(2) + (-2)(1) + 3(-2) = 12 - 2 - 6 = {dot1}\\]

\\[|\\mathbf B| = \\sqrt{{2^2 + 1^2 + (-2)^2}} = 3, \\qquad A_B = \\frac{{\\mathbf A \\cdot \\mathbf B}}{{|\\mathbf B|}} = \\frac{{4}}{{3}} = {dot1 / nB1:.2f}\\]

The vector projection would be \\((4/9)\\mathbf B\\), and dividing by \\(|\\mathbf A|\\) projects the other way.""",
  fmt=lambda x: f"{x:.3g}")

text_q(2, "MTH", "Analytic geometry", 3,
  "The circle \\(x^2 + y^2 + 10x - 4y + 20 = 0\\) has its center and radius at:",
  [("Center (5, −2), radius 3", False, "The signs are reversed: \\(x^2 + 10x\\) completes to \\((x + 5)^2\\), so h = −5."),
   ("Center (−5, 2), radius 3", True, "Completing the square gives \\((x + 5)^2 + (y - 2)^2 = 9\\)."),
   ("Center (−5, 2), radius 9", False, "9 is r²; the radius is its square root."),
   ("Center (−10, 4), radius 9.80", False, "This uses the linear coefficients without halving them.")],
  """Complete the square in x and in y:

\\[(x^2 + 10x + 25) + (y^2 - 4y + 4) = -20 + 25 + 4\\]

\\[(x + 5)^2 + (y - 2)^2 = 9\\]

Compare with \\((x - h)^2 + (y - k)^2 = r^2\\): the center is \\((h, k) = (-5, 2)\\) and \\(r = \\sqrt 9 = 3\\).

Shortcut for \\(x^2 + y^2 + Dx + Ey + F = 0\\): center \\((-D/2, -E/2)\\), \\(r = \\sqrt{(D/2)^2 + (E/2)^2 - F} = \\sqrt{25 + 4 - 20} = 3\\).""")

# =====================================================================
# Ethics (1)
# =====================================================================

text_q(3, "ETH", "Licensure", 2,
  "A licensed engineer learns that a person with no engineering license is offering structural design services to the public and signing drawings as a \"P.E.\" Under the NCEES Model Rules, the engineer should:",
  [("Report the facts to the state licensing board", True, "Licensees must report knowledge of unlicensed practice or misuse of the title to the board."),
   ("Do nothing, since the person is not a licensee and the board has no authority over them", False, "Boards do act against unlicensed practice (often with the state attorney general), and licensees are expected to report it."),
   ("Confront the person privately and report only if the practice continues", False, "The duty is to report to the board; private warnings do not protect the public who already rely on the drawings."),
   ("Notify the person's clients directly that the drawings are invalid", False, "Contacting clients is not the required step and can expose the engineer to claims; the board investigates and acts.")],
  """The NCEES Model Rules (and most state rules) require a licensee who has knowledge or reason to believe that **any person or firm** is violating the licensure law to report it to the board, and to cooperate with the board's investigation.

Practicing engineering or using the title "P.E." without a license is a violation of the state's licensure law, so the board, not the engineer, investigates and takes action. The reason is the same as for every rule on licensure: protecting the health, safety and welfare of the public.""")

# =====================================================================
# Engineering economics (1)
# =====================================================================

r4 = 0.18
ieff = (1 + r4 / 12) ** 12 - 1
q(4, "ECON", "Time value of money", 3,
  "A credit card charges a nominal 18% per year, compounded monthly. The effective annual interest rate is most nearly:",
  (100 * ieff, f"i = (1 + 0.18/12)¹² − 1 = (1.015)¹² − 1 = {100 * ieff:.2f}%."),
  [(18.0, "This is the nominal rate; compounding raises the effective rate above it."),
   (100 * ((1 + r4 / 4) ** 4 - 1), "This compounds quarterly (4.5% four times), not monthly."),
   (100 * ((1 + r4 / 2) ** 2 - 1), "This compounds semiannually (9% twice), not monthly.")],
  f"""\\[i_{{eff}} = \\left(1 + \\frac{{r}}{{m}}\\right)^m - 1 = \\left(1 + \\frac{{0.18}}{{12}}\\right)^{{12}} - 1 = (1.015)^{{12}} - 1 = {ieff:.4f} = {100 * ieff:.2f}\\%\\]

More compounding periods give a higher effective rate: semiannual {100 * ((1 + r4 / 2) ** 2 - 1):.2f}%, quarterly {100 * ((1 + r4 / 4) ** 4 - 1):.2f}%, monthly {100 * ieff:.2f}%, and continuous \\(e^{{0.18}} - 1\\) = {100 * (math.exp(r4) - 1):.2f}%.""",
  fmt=pct)

# =====================================================================
# Statics (2)
# =====================================================================

W5, mu5, beta5 = 150, 0.30, math.pi
P5 = W5 * math.exp(mu5 * beta5)
q(5, "STAT", "Static friction", 4,
  "A 150 lb load hangs from a rope that passes over a fixed horizontal pipe, contacting half of its circumference (180°). The coefficient of static friction between the rope and the pipe is 0.30. The smallest pull on the other end of the rope that will start to raise the load is most nearly:",
  (P5, f"Raising: the pull is the tight side. P = We^(μβ) = 150e^(0.30π) = 150({math.exp(mu5 * beta5):.3f}) = {P5:.0f} lb."),
  [(W5 / math.exp(mu5 * beta5), "This is the smallest pull that holds the load from slipping down; to raise it, the pull is the larger tension."),
   (W5 * (1 + mu5 * beta5), "This uses 1 + μβ in place of the exponential e^(μβ)."),
   (W5 * math.exp(mu5 * 2 * math.pi), "This uses a full turn, 2π, for the wrap angle; the rope covers only half the pipe, π.")],
  f"""For a rope or flat belt on a fixed drum, the belt friction equation is

\\[\\frac{{T_1}}{{T_2}} = e^{{\\mu\\beta}} \\qquad (T_1 = \\text{{tight side}},\\ \\beta \\text{{ in radians}})\\]

To raise the load, the pull P overcomes friction, so it is the tight side and the load is the slack side:

\\[P = We^{{\\mu\\beta}} = 150\\,e^{{0.30\\pi}} = 150(e^{{0.942}}) = 150({math.exp(mu5 * beta5):.3f}) = {P5:.0f}\\ \\text{{lb}}\\]

To only hold the load, friction helps instead: \\(P = W/e^{{\\mu\\beta}} = {W5 / math.exp(mu5 * beta5):.1f}\\) lb.""",
  unit="lb")

F6, ang6, x6, y6 = 250, 30, 3, 2
Fx6, Fy6 = F6 * math.cos(math.radians(ang6)), F6 * math.sin(math.radians(ang6))
M6 = x6 * Fy6 - y6 * Fx6
text_q(6, "STAT", "Resultants of force systems", 4,
  "A 250 N force acts at the point (3, 2) m, directed up and to the right at 30° above the positive x axis. The moment of the force about the origin is most nearly:",
  [("58 N·m counterclockwise", False, "The magnitude is right but the sense is not: M = xFy − yFx is negative, which is clockwise."),
   ("400 N·m counterclockwise", False, "This swaps the components, computing xFx − yFy."),
   ("808 N·m counterclockwise", False, "This adds the two moment terms; the moment of Fx about the origin opposes the moment of Fy."),
   ("58 N·m clockwise", True, "M = 3(125) − 2(216.5) = −58 N·m: clockwise.")],
  f"""Resolve the force: \\(F_x = 250\\cos 30° = {Fx6:.1f}\\) N and \\(F_y = 250\\sin 30° = {Fy6:.0f}\\) N.

For a force at \\((x, y)\\), the moment about the origin (counterclockwise positive) is

\\[M_O = xF_y - yF_x = 3({Fy6:.0f}) - 2({Fx6:.1f}) = {x6 * Fy6:.0f} - {y6 * Fx6:.0f} = {M6:.0f}\\ \\text{{N}}\\cdot\\text{{m}}\\]

The negative sign means **clockwise**: \\(F_y\\) turns the point counterclockwise about O, but \\(F_x\\), acting 2 m above O, turns it clockwise, and that term is larger.""")

# =====================================================================
# Dynamics (1)
# =====================================================================

v7, a7 = 90 / 3.6, 4.5
d7 = v7 ** 2 / (2 * a7)
q(7, "DYN", "Kinematics", 3,
  "A truck traveling at 90 km/h brakes with a constant deceleration of 4.5 m/s². The distance it travels while braking to a stop is most nearly:",
  (d7, f"v₀ = 90/3.6 = 25 m/s; d = v₀²/(2a) = 625/9 = {d7:.1f} m."),
  [(v7 ** 2 / a7, "This leaves out the 2 in v² = v₀² − 2ad."),
   ((90 * 0.44704) ** 2 / (2 * a7), "This converts 90 as if it were mi/h (× 0.447); km/h converts by dividing by 3.6."),
   (90 ** 2 / (2 * a7), "This uses 90 km/h without converting it to m/s.")],
  f"""With constant deceleration, \\(v^2 = v_0^2 - 2ad\\), and the final speed is zero:

\\[v_0 = \\frac{{90\\ \\text{{km/h}}}}{{3.6}} = 25\\ \\text{{m/s}}, \\qquad d = \\frac{{v_0^2}}{{2a}} = \\frac{{25^2}}{{2(4.5)}} = {d7:.1f}\\ \\text{{m}}\\]

The braking time is \\(t = v_0/a = 5.56\\) s, and \\(d = \\tfrac12 v_0 t\\) gives the same {d7:.1f} m.""",
  unit="m")

# =====================================================================
# Mechanics of materials (1)
# =====================================================================

T8, L8, G8, do8, di8 = 3000, 1.5, 80e9, 0.080, 0.060
J8 = math.pi / 32 * (do8 ** 4 - di8 ** 4)
phi8 = T8 * L8 / (G8 * J8)
J8s = math.pi / 32 * do8 ** 4
q(8, "MOM", "Deformations", 5,
  "A hollow steel shaft (G = 80 GPa) with an outside diameter of 80 mm and an inside diameter of 60 mm is 1.5 m long. It carries a torque of 3 kN·m. The angle of twist is most nearly:",
  (math.degrees(phi8), f"J = (π/32)(0.080⁴ − 0.060⁴) = {J8 * 1e6:.3f} × 10⁻⁶ m⁴; φ = TL/(GJ) = {phi8:.4f} rad = {math.degrees(phi8):.2f}°."),
  [(math.degrees(T8 * L8 / (G8 * J8s)), "This uses J of a solid 80 mm shaft; removing the core lowers J and increases the twist."),
   (phi8, "This is the angle in radians; convert to degrees by multiplying by 180/π."),
   (math.degrees(T8 * L8 / (G8 * math.pi / 2 * (do8 ** 4 - di8 ** 4))), "This puts diameters into J = (π/2)(r_o⁴ − r_i⁴), which needs radii; J comes out 16 times too large.")],
  f"""\\[J = \\frac{{\\pi}}{{32}}(d_o^4 - d_i^4) = \\frac{{\\pi}}{{32}}(0.080^4 - 0.060^4) = {J8 * 1e6:.3f} \\times 10^{{-6}}\\ \\text{{m}}^4\\]

\\[\\phi = \\frac{{TL}}{{GJ}} = \\frac{{3{{,}}000(1.5)}}{{80 \\times 10^9({J8 * 1e6:.3f} \\times 10^{{-6}})}} = {phi8:.4f}\\ \\text{{rad}} = {math.degrees(phi8):.2f}°\\]

Keep the units consistent (N, m, Pa); the formula gives radians, so convert to degrees at the end.""",
  fmt=lambda x: f"{x:.3g}°")

# =====================================================================
# Materials (1)
# =====================================================================

A9, B9, C9 = 3000, 3054, 1910
q(9, "MATL", "Physical and mechanical properties", 4,
  "A coarse aggregate sample has an oven-dry mass of 3,000 g, a saturated surface-dry (SSD) mass of 3,054 g and a mass in water of 1,910 g. Its apparent specific gravity is most nearly:",
  (A9 / (A9 - C9), f"Apparent SG = A/(A − C) = 3,000/(3,000 − 1,910) = {A9 / (A9 - C9):.3f}."),
  [(A9 / (B9 - C9), "This is the bulk (oven-dry) specific gravity, A/(B − C), which includes the permeable pores in the volume."),
   (B9 / (B9 - C9), "This is the bulk SSD specific gravity, B/(B − C)."),
   (B9 / C9, "This divides by the mass in water; the volume comes from the mass lost in water, not the mass in water.")],
  f"""With A = oven-dry mass, B = SSD mass and C = mass in water (ASTM C127):

| Specific gravity | Formula | Value |
|---|---|---|
| Bulk (oven-dry) | \\(A/(B - C)\\) | {A9 / (B9 - C9):.3f} |
| Bulk SSD | \\(B/(B - C)\\) | {B9 / (B9 - C9):.3f} |
| Apparent | \\(A/(A - C)\\) | {A9 / (A9 - C9):.3f} |

The apparent value counts only the solid material, leaving out the water-permeable pores, so it is always the largest. The absorption is \\((B - A)/A = 54/3{{,}}000 = {100 * (B9 - A9) / A9:.1f}\\%\\).""",
  fmt=lambda x: f"{x:.3f}")

# =====================================================================
# Fluid mechanics (1)
# =====================================================================

dp10, rho10 = 4.0 * 144, 1.94
V10 = math.sqrt(2 * dp10 / rho10)
q(10, "FLM", "Flow measurement", 4,
  "A Pitot-static tube in a water pipe is connected to a differential pressure gauge that reads 4.0 psi (stagnation minus static). Taking the density of water as 1.94 slug/ft³, the velocity at the tube tip is most nearly:",
  (V10, f"Δp = 4.0(144) = 576 lb/ft²; V = √(2Δp/ρ) = √(2(576)/1.94) = {V10:.1f} ft/s."),
  [(math.sqrt(2 * 4.0 / rho10), "This leaves the pressure in psi; convert to lb/ft² (× 144) first."),
   (math.sqrt(2 * dp10 / 62.4), "This divides by the specific weight, 62.4 lb/ft³, instead of the density in slug/ft³."),
   (math.sqrt(dp10 / rho10), "This leaves out the 2 in V = √(2Δp/ρ).")],
  f"""The stagnation pressure exceeds the static pressure by the dynamic pressure:

\\[p_0 - p = \\tfrac12\\rho V^2 \\quad\\Rightarrow\\quad V = \\sqrt{{\\frac{{2(p_0 - p)}}{{\\rho}}}}\\]

\\[\\Delta p = 4.0\\ \\text{{psi}} \\times 144 = 576\\ \\text{{lb/ft}}^2, \\qquad V = \\sqrt{{\\frac{{2(576)}}{{1.94}}}} = {V10:.1f}\\ \\text{{ft/s}}\\]

In USCS units, density must be in slug/ft³ (= lb·s²/ft⁴) for the units to give ft/s.""",
  unit="ft/s")

# =====================================================================
# Surveying (1)
# =====================================================================

b11, L11 = 4, 50
area11 = lambda h: (b11 + h) * h   # 1:1 side slopes
A1_11, A2_11, Am11 = area11(6), area11(10), area11(8)
Vp11 = L11 / 6 * (A1_11 + 4 * Am11 + A2_11)
Va11 = (A1_11 + A2_11) / 2 * L11
q(11, "SURV", "Earthwork and volume computations", 5,
  "A trench has a 4 ft bottom width and 1:1 side slopes. It is 6 ft deep at one end and 10 ft deep at the other, 50 ft away, and its depth varies uniformly. By the prismoidal formula, the volume of excavation is most nearly:",
  (Vp11 / 27, f"A₁ = (4 + 6)(6) = {A1_11} ft², A₂ = (4 + 10)(10) = {A2_11} ft², mid-section (8 ft deep) Am = {Am11} ft²; V = (50/6)({A1_11} + 4·{Am11} + {A2_11}) = {Vp11:,.0f} ft³ = {Vp11 / 27:.0f} yd³."),
  [(Va11 / 27, "This is the average end area volume, which overestimates a section whose area varies with depth squared."),
   (L11 / 3 * (A1_11 + 4 * Am11 + A2_11) / 27, "This uses L/3 in place of L/6 in the prismoidal formula."),
   (Vp11, "This is the volume in ft³; divide by 27 for cubic yards.")],
  f"""End areas of the trapezoid (bottom 4 ft, 1:1 slopes, so top width = 4 + 2h):

\\[A = (b + h)h: \\quad A_1 = (4 + 6)(6) = {A1_11}\\ \\text{{ft}}^2, \\quad A_2 = (4 + 10)(10) = {A2_11}\\ \\text{{ft}}^2\\]

The middle area comes from the middle **dimensions** (8 ft deep), not the average of the end areas:

\\[A_m = (4 + 8)(8) = {Am11}\\ \\text{{ft}}^2\\]

\\[V = \\frac{{L}}{{6}}(A_1 + 4A_m + A_2) = \\frac{{50}}{{6}}({A1_11} + 4({Am11}) + {A2_11}) = {Vp11:,.0f}\\ \\text{{ft}}^3 = {Vp11 / 27:.0f}\\ \\text{{yd}}^3\\]

The average end area method gives {Va11:,.0f} ft³ = {Va11 / 27:.0f} yd³, slightly high.""",
  unit="yd³", fmt=lambda x: f"{x:,.0f}")

# =====================================================================
# Water resources (2)
# =====================================================================

Q12, T12, r1_12, r2_12, s1_12 = 0.040, 0.015, 20, 80, 2.5
ds12 = Q12 / (2 * math.pi * T12) * math.log(r2_12 / r1_12)
q(12, "WRE", "Groundwater", 5,
  "A well fully penetrating a confined aquifer with a transmissivity of 0.015 m²/s is pumped at 0.040 m³/s. At steady state, the drawdown 20 m from the well is 2.5 m. The drawdown 80 m from the well is most nearly:",
  (s1_12 - ds12, f"s₁ − s₂ = Q ln(r₂/r₁)/(2πT) = 0.040 ln 4/(2π·0.015) = {ds12:.3f} m; s₂ = 2.5 − {ds12:.3f} = {s1_12 - ds12:.2f} m."),
  [(s1_12 - Q12 / (2 * math.pi * T12) * math.log10(r2_12 / r1_12), "This uses log₁₀ in the Thiem equation, which needs the natural log."),
   (s1_12 + ds12, "This adds the difference; drawdown decreases with distance from the well."),
   (s1_12 - Q12 / (math.pi * T12) * math.log(r2_12 / r1_12), "This uses πT in place of 2πT.")],
  f"""The Thiem equation for a confined aquifer, with \\(T = Kb\\):

\\[Q = \\frac{{2\\pi T(s_1 - s_2)}}{{\\ln(r_2/r_1)}} \\quad\\Rightarrow\\quad s_1 - s_2 = \\frac{{Q\\ln(r_2/r_1)}}{{2\\pi T}} = \\frac{{0.040\\ln(80/20)}}{{2\\pi(0.015)}} = {ds12:.3f}\\ \\text{{m}}\\]

\\[s_2 = 2.5 - {ds12:.3f} = {s1_12 - ds12:.2f}\\ \\text{{m}}\\]""",
  unit="m")

b13, Q13, y13, g = 10, 400, 1.5, 32.2
V13 = Q13 / (b13 * y13)
Fr13 = V13 / math.sqrt(g * y13)
q(13, "WRE", "Basic hydraulics", 4,
  "A 10 ft wide rectangular channel carries 400 ft³/s at a depth of 1.5 ft. The Froude number of the flow is most nearly:",
  (Fr13, f"V = 400/(10 × 1.5) = {V13:.2f} ft/s; Fr = V/√(gy) = {V13:.2f}/√(32.2 × 1.5) = {Fr13:.2f}: supercritical."),
  [(V13 ** 2 / (g * y13), "This is V²/(gy), the square of the Froude number."),
   ((Q13 / b13) / math.sqrt(g * y13), "This uses the unit discharge q = 40 ft²/s in place of the velocity."),
   (V13 / math.sqrt(g * b13), "This uses the channel width in place of the depth in √(gy).")],
  f"""\\[V = \\frac{{Q}}{{by}} = \\frac{{400}}{{10(1.5)}} = {V13:.2f}\\ \\text{{ft/s}}\\]

For a rectangular channel the hydraulic depth is the flow depth:

\\[Fr = \\frac{{V}}{{\\sqrt{{gy}}}} = \\frac{{{V13:.2f}}}{{\\sqrt{{32.2(1.5)}}}} = {Fr13:.2f}\\]

Fr > 1, so the flow is **supercritical** (shallow and fast); a hydraulic jump would form if it met subcritical flow downstream.""",
  fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Structural (2)
# =====================================================================

L14, rx14, ry14 = 24 * 12, 5.13, 1.94
q(14, "STR", "Column analysis", 7,
  "A W12×40 column (rx = 5.13 in, ry = 1.94 in) is 24 ft tall and pinned at both ends. It is braced against weak-axis buckling at its third points. The governing slenderness ratio is most nearly:",
  (L14 / rx14, f"Strong axis: KL/rx = 1.0(288)/5.13 = {L14 / rx14:.1f}. Weak axis, unbraced 8 ft: KL/ry = 96/1.94 = {L14 / 3 / ry14:.1f}. The larger, {L14 / rx14:.1f}, governs."),
  [(L14 / ry14, "This ignores the weak-axis bracing and uses the full 24 ft about the weak axis."),
   (L14 / 3 / ry14, "This is the braced weak-axis value; the strong axis, unbraced over 24 ft, is more slender."),
   (L14 / 3 / rx14, "This applies the 8 ft bracing to the strong axis as well; the braces resist only weak-axis buckling.")],
  f"""Check each axis with its own unbraced length (K = 1.0, pinned ends):

\\[\\left(\\frac{{KL}}{{r}}\\right)_x = \\frac{{1.0(24 \\times 12)}}{{5.13}} = {L14 / rx14:.1f}, \\qquad \\left(\\frac{{KL}}{{r}}\\right)_y = \\frac{{1.0(8 \\times 12)}}{{1.94}} = {L14 / 3 / ry14:.1f}\\]

The larger slenderness ratio governs: **{L14 / rx14:.1f}** (strong axis). Bracing the weak axis is effective only until the strong axis becomes the more slender one.""",
  fmt=lambda x: f"{x:.3g}")

Ab15 = math.pi / 4 * 0.875 ** 2
Rn15 = 0.75 * 68 * Ab15 * 2 * 3
q(15, "STR", "Steel design", 5,
  "A connection uses three 7/8 in diameter Group A (A325) bolts in double shear, with the threads excluded from the shear planes (Fnv = 68 ksi). The LRFD design shear strength of the bolt group is most nearly:",
  (Rn15, f"Ab = π(0.875)²/4 = {Ab15:.4f} in²; φRn = 0.75(68)({Ab15:.4f})(2 planes)(3 bolts) = {Rn15:.0f} kips."),
  [(Rn15 / 2, "This counts one shear plane per bolt; in double shear each bolt is cut in two places."),
   (0.75 * 54 * Ab15 * 2 * 3, "This uses Fnv = 54 ksi, which applies when threads are included in the shear planes."),
   (68 * Ab15 * 2 * 3, "This is the nominal strength Rn, without φ = 0.75.")],
  f"""\\[A_b = \\frac{{\\pi(0.875)^2}}{{4}} = {Ab15:.4f}\\ \\text{{in}}^2\\]

\\[\\phi R_n = \\phi F_{{nv}}A_b n_s n_b = 0.75(68)({Ab15:.4f})(2)(3) = {Rn15:.0f}\\ \\text{{kips}}\\]

Threads excluded (X) use 68 ksi for Group A bolts; threads included (N) use 54 ksi. Bearing and tearout at the holes must be checked separately.""",
  unit="kips")

# =====================================================================
# Geotechnical (2)
# =====================================================================

B16, Df16, gam16, gsat16, d16, Nq16, Ng16 = 1.5, 1.0, 18.0, 20.0, 0.6, 23.18, 30.21
gp16 = gsat16 - 9.81
gbar16 = gp16 + d16 / B16 * (gam16 - gp16)
qterm = gam16 * Df16 * Nq16
qult16 = qterm + 0.5 * gbar16 * B16 * Ng16
q(16, "GEO", "Bearing capacity", 7,
  "A 1.5 m wide strip footing is founded 1.0 m deep in sand (c = 0, φ = 32°, Nq = 23.18, Nγ = 30.21). The sand has γ = 18.0 kN/m³ above the water table and γsat = 20.0 kN/m³ below it. The water table is 0.6 m below the footing base. The ultimate bearing capacity is most nearly:",
  (qult16, f"γ′ = 20.0 − 9.81 = {gp16:.2f}; water within B of the base: γ̄ = {gp16:.2f} + (0.6/1.5)(18.0 − {gp16:.2f}) = {gbar16:.2f} kN/m³; q_ult = 18(1.0)(23.18) + 0.5({gbar16:.2f})(1.5)(30.21) = {qult16:.0f} kPa."),
  [(qterm + 0.5 * gp16 * B16 * Ng16, "This uses γ′ in the third term as if the water table were at the footing base."),
   (qterm + 0.5 * gam16 * B16 * Ng16, "This ignores the water table; it is less than B below the base, so it does reduce the third term."),
   (qterm + 0.5 * (gsat16 + d16 / B16 * (gam16 - gsat16)) * B16 * Ng16, "This interpolates with γsat instead of the buoyant unit weight γ′ = γsat − γw.")],
  f"""The water table is between the base and a depth B below it (case 2), so the overburden term uses the moist unit weight and the third term uses an interpolated unit weight:

\\[\\gamma' = 20.0 - 9.81 = {gp16:.2f}, \\qquad \\bar\\gamma = \\gamma' + \\frac{{d}}{{B}}(\\gamma - \\gamma') = {gp16:.2f} + \\frac{{0.6}}{{1.5}}(18.0 - {gp16:.2f}) = {gbar16:.2f}\\ \\text{{kN/m}}^3\\]

\\[q_{{ult}} = \\gamma D_f N_q + \\tfrac12\\bar\\gamma BN_\\gamma = 18.0(1.0)(23.18) + 0.5({gbar16:.2f})(1.5)(30.21) = {qterm:.0f} + {0.5 * gbar16 * B16 * Ng16:.0f} = {qult16:.0f}\\ \\text{{kPa}}\\]""",
  unit="kPa", fmt=lambda x: f"{x:,.0f}")

D17, P17, eps17 = 1.4, 32.0, 0.08
A0_17 = math.pi / 4 * D17 ** 2
Ac17 = A0_17 / (1 - eps17)
qu17 = P17 / Ac17
q(17, "GEO", "Shear strength", 7,
  "In an unconfined compression test on a saturated clay, a specimen 1.4 in in diameter fails under an axial load of 32.0 lb at an axial strain of 8%. Correcting the area for the strain, the undrained shear strength is most nearly:",
  (qu17 / 2, f"A₀ = π(1.4)²/4 = {A0_17:.3f} in²; A = A₀/(1 − 0.08) = {Ac17:.3f} in²; qu = 32.0/{Ac17:.3f} = {qu17:.2f} psi; su = qu/2 = {qu17 / 2:.2f} psi."),
  [(P17 / A0_17 / 2, "This leaves out the area correction; the specimen bulges, so the area at failure is larger than A₀."),
   (P17 / (A0_17 * (1 - eps17)) / 2, "This multiplies A₀ by (1 − ε); the corrected area is A₀ divided by (1 − ε)."),
   (qu17, "This is the unconfined compressive strength qu; the undrained shear strength is half of it.")],
  f"""The specimen shortens and bulges, so the area at failure is

\\[A = \\frac{{A_0}}{{1 - \\varepsilon}} = \\frac{{\\pi(1.4)^2/4}}{{1 - 0.08}} = \\frac{{{A0_17:.3f}}}{{0.92}} = {Ac17:.3f}\\ \\text{{in}}^2\\]

\\[q_u = \\frac{{P}}{{A}} = \\frac{{32.0}}{{{Ac17:.3f}}} = {qu17:.2f}\\ \\text{{psi}}, \\qquad s_u = \\frac{{q_u}}{{2}} = {qu17 / 2:.2f}\\ \\text{{psi}}\\]

The test has \\(\\sigma_3 = 0\\), so the Mohr circle passes through the origin and its radius, \\(q_u/2\\), is the undrained strength.""",
  unit="psi", fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Transportation (2)
# =====================================================================

SN18, a1, D1, a2, m2, a3, D3, m3 = 4.0, 0.40, 5, 0.12, 0.8, 0.09, 9, 1.0
rest18 = SN18 - a1 * D1 - a3 * m3 * D3
D2 = rest18 / (a2 * m2)
q(18, "TRAN", "Pavement system design", 5,
  "A flexible pavement needs a structural number of 4.0. It will have a 5 in asphalt surface (a₁ = 0.40) and a 9 in subbase (a₃ = 0.09, m₃ = 1.0). The granular base has a₂ = 0.12 and a drainage coefficient m₂ = 0.8. The required base thickness is most nearly:",
  (D2, f"SN = a₁D₁ + a₂m₂D₂ + a₃m₃D₃: 4.0 = 2.00 + 0.096D₂ + 0.81, so D₂ = 1.19/0.096 = {D2:.1f} in."),
  [(rest18 / a2, "This leaves out the drainage coefficient m₂ = 0.8."),
   (rest18 * m2 / a2, "This multiplies by m₂ instead of dividing; poor drainage makes the base thicker, not thinner."),
   ((SN18 - a1 * D1) / (a2 * m2), "This leaves out the subbase's contribution, 0.09(1.0)(9) = 0.81.")],
  f"""\\[SN = a_1D_1 + a_2m_2D_2 + a_3m_3D_3\\]

\\[4.0 = 0.40(5) + 0.12(0.8)D_2 + 0.09(1.0)(9) = 2.00 + 0.096D_2 + 0.81\\]

\\[D_2 = \\frac{{4.0 - 2.81}}{{0.096}} = {D2:.1f}\\ \\text{{in}}\\]

A drainage coefficient below 1.0 reduces the layer's effective contribution, so more thickness is needed.""",
  unit="in")

N19, CRF19, cost19, P19, n19, i19 = 12, 0.30, 80_000, 1_500_000, 15, 0.06
AP19 = i19 * (1 + i19) ** n19 / ((1 + i19) ** n19 - 1)
ben19 = N19 * CRF19 * cost19
bc19 = ben19 / (P19 * AP19)
q(19, "TRAN", "Transportation planning", 7,
  "An intersection averages 12 injury crashes per year, each costing $80,000. A $1,500,000 improvement is expected to reduce these crashes by 30% over a 15-year life. At 6% interest, the benefit-cost ratio is most nearly:",
  (bc19, f"Annual benefit = 12(0.30)($80,000) = ${ben19:,.0f}; annual cost = $1,500,000(A/P, 6%, 15) = $1,500,000({AP19:.5f}) = ${P19 * AP19:,.0f}; B/C = {bc19:.2f}."),
  [(ben19 * n19 / P19, "This ignores interest, comparing 15 years of undiscounted benefits with the first cost."),
   (N19 * (1 - CRF19) * cost19 / (P19 * AP19), "This uses 70% (the crash modification factor) as the reduction; 70% of the crashes remain."),
   (N19 * cost19 / (P19 * AP19), "This counts every crash as prevented, leaving out the 30% reduction factor.")],
  f"""Benefits are the crash costs avoided each year:

\\[B = 12(0.30)(\\$80{{,}}000) = \\${ben19:,.0f}\\ \\text{{per year}}\\]

Annualize the first cost with the capital recovery factor:

\\[(A/P, 6\\%, 15) = \\frac{{0.06(1.06)^{{15}}}}{{(1.06)^{{15}} - 1}} = {AP19:.5f}, \\qquad C = \\$1{{,}}500{{,}}000({AP19:.5f}) = \\${P19 * AP19:,.0f}\\]

\\[B/C = \\frac{{{ben19:,.0f}}}{{{P19 * AP19:,.0f}}} = {bc19:.2f}\\]

B/C > 1, so the improvement is economically justified. A crash reduction factor (CRF) of 30% is a crash modification factor (CMF) of 0.70.""",
  fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Construction (1)
# =====================================================================

acts20 = [(5, 7, 12), (3, 6, 9), (8, 10, 15)]
te20 = sum((a + 4 * m + b) / 6 for a, m, b in acts20)
var20 = sum(((b - a) / 6) ** 2 for a, m, b in acts20)
text_q(20, "CONS", "Project controls", 5,
  "The critical path of a project has three activities with PERT time estimates (optimistic, most likely, pessimistic) of (5, 7, 12), (3, 6, 9) and (8, 10, 15) days. The expected duration and standard deviation of the path are most nearly:",
  [("23.0 days and 1.93 days", False, "23 days is the sum of the most likely times; the expected time weights a, m and b as (a + 4m + b)/6."),
   (f"{te20:.1f} days and {math.sqrt(var20):.2f} days", True, "Add the expected times, then add the variances and take the square root."),
   (f"{te20:.1f} days and {sum((b - a) / 6 for a, m, b in acts20):.2f} days", False, "This adds the standard deviations; variances add, standard deviations do not."),
   (f"{te20:.1f} days and {var20:.2f} days", False, "This is the path variance; the standard deviation is its square root.")],
  f"""For each activity, \\(t_e = (a + 4m + b)/6\\) and \\(\\sigma^2 = [(b - a)/6]^2\\):

| Activity | \\(t_e\\) | \\(\\sigma^2\\) |
|---|---|---|
| (5, 7, 12) | 7.5 | 1.361 |
| (3, 6, 9) | 6.0 | 1.000 |
| (8, 10, 15) | 10.5 | 1.361 |

\\[T_e = 7.5 + 6.0 + 10.5 = {te20:.1f}\\ \\text{{days}}, \\qquad \\sigma_T = \\sqrt{{1.361 + 1.000 + 1.361}} = \\sqrt{{{var20:.3f}}} = {math.sqrt(var20):.2f}\\ \\text{{days}}\\]

The probability of finishing by a date D follows from \\(z = (D - T_e)/\\sigma_T\\) and the normal table.""")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "")
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 20, len(QUESTIONS)
    for e in QUESTIONS:
        e["explanation"] = tidy_math(e["explanation"])
    letters = Counter(next(c["label"] for c in e["choices"] if c["correct"]) for e in QUESTIONS)
    print(dict(sorted(letters.items())))
    print(dict(Counter(e["domain"] for e in QUESTIONS)))
    OUT.write_text(json.dumps({"questions": QUESTIONS}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(QUESTIONS)} questions")
    for e in QUESTIONS:
        right = next(c for c in e["choices"] if c["correct"])
        print(f'{e["id"]}  {e["domain"]:4} {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:24]}  |  ' +
              "  ".join(c["text"][:14] for c in e["choices"]))
    assert set(letters.values()) == {5}, letters


if __name__ == "__main__":
    main()
