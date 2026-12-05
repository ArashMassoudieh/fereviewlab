"""Build Practice Exam 3 (question_bank/px3_batch1.json): a 20-question mixed FE Civil exam,
and its figures (static/figures/px/px3-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_px3.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import arrow, hatch, hdim, line, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "px"
OUT = ROOT / "question_bank" / "px3_batch1.json"
SET = "PX3"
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


money = lambda x: f"${x:,.0f}"
G = 9.81
GW = 9.81

# =====================================================================
# Mathematics and statistics
# =====================================================================

n1, p1 = 12, 0.08
P_none = (1 - p1) ** n1
P_one = n1 * p1 * (1 - p1) ** (n1 - 1)
q(1, "MTH", "Statistics", 4,
  "Records show that 8% of field welds on a project need repair. If 12 welds are chosen at random, the probability that exactly one of them needs repair is most nearly:",
  (P_one, f"P(1) = C(12,1)(0.08)(0.92)¹¹ = 12(0.08)(0.3996) = {P_one:.3f}."),
  [(P_none, "This is the probability that none of the 12 welds needs repair, (0.92)¹²."),
   (1 - P_none, "This is the probability that at least one weld needs repair, 1 − (0.92)¹²."),
   (P_none + P_one, "This is the probability of at most one repair, P(0) + P(1).")],
  f"""Each weld is an independent trial with \\(p = 0.08\\), so the number needing repair is binomial with \\(n = 12\\):

\\[P(x) = \\binom{{n}}{{x}}p^x(1 - p)^{{n - x}}\\]

\\[P(1) = \\binom{{12}}{{1}}(0.08)^1(0.92)^{{11}} = 12(0.08)(0.3996) = {P_one:.3f}\\]

Read the wording carefully: "exactly one", "at least one" \\((1 - 0.92^{{12}} = {1 - P_none:.3f})\\) and "at most one" \\((P_0 + P_1 = {P_none + P_one:.3f})\\) are different questions.""",
  fmt=lambda x: f"{x:.3f}")

f = lambda x: x ** 3 + 2
integral2 = (3 ** 4 - 1 ** 4) / 4 + 2 * (3 - 1)
avg2 = integral2 / (3 - 1)
q(2, "MTH", "Single-variable calculus", 3,
  "The average value of f(x) = x³ + 2 over the interval 1 ≤ x ≤ 3 is most nearly:",
  (avg2, f"∫₁³(x³ + 2)dx = [x⁴/4 + 2x]₁³ = {integral2:.0f}; average = {integral2:.0f}/(3 − 1) = {avg2:.0f}."),
  [(integral2, "This is the integral itself; the average value divides it by the interval length, b − a = 2."),
   ((f(1) + f(3)) / 2, "This averages the two end values, which is exact only for a straight line."),
   (f(2), "This is f at the midpoint of the interval, not its average value.")],
  f"""\\[\\bar f = \\frac{{1}}{{b - a}}\\int_a^b f(x)\\,dx = \\frac{{1}}{{3 - 1}}\\int_1^3 (x^3 + 2)\\,dx\\]

\\[\\int_1^3 (x^3 + 2)\\,dx = \\left[\\frac{{x^4}}{{4}} + 2x\\right]_1^3 = \\left(\\frac{{81}}{{4}} + 6\\right) - \\left(\\frac{{1}}{{4}} + 2\\right) = {integral2:.0f}\\]

\\[\\bar f = \\frac{{{integral2:.0f}}}{{2}} = {avg2:.0f}\\]""",
  fmt=lambda x: f"{x:.0f}")

# =====================================================================
# Ethics and professional practice
# =====================================================================

text_q(3, "ETH", "Codes of ethics", 2,
  "An engineer reviewing shop drawings finds that the contractor has substituted beam connections that do not meet the design and could fail under full load. Her project manager tells her to approve the drawings anyway to keep the job on schedule. Her most appropriate course of action is to:",
  [("Decline to approve the drawings, explain the hazard to her manager in writing, and notify the owner or the appropriate authority if it is not corrected", True,
    "Public safety comes first. She must not approve unsafe work, should raise it through her employer first, and must go further if it isn't fixed."),
   ("Approve the drawings with a note in the file recording her objection", False,
    "Signing off on work she knows is unsafe violates her duty to the public, whatever she writes in the file."),
   ("Approve the drawings, since the project manager is responsible for the decision", False,
    "Her obligation to protect the public is personal; following an instruction does not transfer it."),
   ("Report the project manager to a newspaper before taking any other step", False,
    "Going public first skips the steps the codes expect: notify the employer, then the client or the authority.")],
  """The codes put the public first: engineers shall **hold paramount the safety, health, and welfare of the public**.

When an engineer's judgment is overruled in a way that endangers life or property, she should:

1. Refuse to approve or seal the unsafe work.
2. Notify her employer or client of the possible consequences, preferably in writing.
3. If the hazard is not corrected, notify the appropriate authority, such as the owner or the building official.

Approving with a private objection, or deferring to a supervisor, does not meet that duty.""")

# =====================================================================
# Engineering economics
# =====================================================================

i4 = 0.10
AP = lambda i, n: i * (1 + i) ** n / ((1 + i) ** n - 1)
AF = lambda i, n: i / ((1 + i) ** n - 1)
PA = lambda i, n: ((1 + i) ** n - 1) / (i * (1 + i) ** n)
PF = lambda i, n: (1 + i) ** -n
cA, omA, sA, nA = 120_000, 18_000, 20_000, 6
cB, omB, sB, nB = 160_000, 12_000, 30_000, 8
euacA = cA * AP(i4, nA) + omA - sA * AF(i4, nA)
euacB = cB * AP(i4, nB) + omB - sB * AF(i4, nB)
euacA0 = cA * AP(i4, nA) + omA
euacB0 = cB * AP(i4, nB) + omB
pwA = cA + omA * PA(i4, nA) - sA * PF(i4, nA)
pwB = cB + omB * PA(i4, nB) - sB * PF(i4, nB)
k = lambda x: f"${x / 1000:,.1f}k".replace(".0k", "k")
r100 = lambda x: f"${round(x, -2):,.0f}"
text_q(4, "ECON", "Analyses", 6,
  "A contractor is choosing between two loaders at an interest rate of 10% per year. Loader A costs $120,000, costs $18,000 per year to operate, and has a $20,000 salvage value after 6 years. Loader B costs $160,000, costs $12,000 per year to operate, and has a $30,000 salvage value after 8 years. The better choice, and the basis for it, is:",
  [(f"Loader A, because its present worth ({r100(pwA)}) is lower than B's ({r100(pwB)})", False,
    "Present worths over unequal lives (6 and 8 years) aren't comparable; A's covers 2 fewer years of service."),
   (f"Loader B, because its equivalent uniform annual cost ({r100(euacB)}) is lower than A's ({r100(euacA)})", True,
    "Annual cost compares the alternatives fairly over different lives, assuming each is replaced in kind."),
   (f"Loader B, because its equivalent uniform annual cost ({r100(euacB0)}) is lower than A's ({r100(euacA0)})", False,
    "These annual costs leave out the salvage values, which reduce each loader's cost."),
   ("Loader A, because its first cost is $40,000 lower", False,
    "First cost alone ignores the operating costs and salvage values over each loader's life.")],
  f"""With unequal lives, compare **equivalent uniform annual cost** (EUAC). Each life repeats, so one year of service stands for the whole.

\\[EUAC = P(A/P, i, n) + \\text{{O\\&M}} - S(A/F, i, n)\\]

Loader A, \\(n = 6\\): \\((A/P, 10\\%, 6) = {AP(i4, nA):.4f}\\), \\((A/F, 10\\%, 6) = {AF(i4, nA):.4f}\\)

\\[EUAC_A = 120{{,}}000({AP(i4, nA):.4f}) + 18{{,}}000 - 20{{,}}000({AF(i4, nA):.4f}) = \\${euacA:,.0f}\\]

Loader B, \\(n = 8\\): \\((A/P, 10\\%, 8) = {AP(i4, nB):.4f}\\), \\((A/F, 10\\%, 8) = {AF(i4, nB):.4f}\\)

\\[EUAC_B = 160{{,}}000({AP(i4, nB):.4f}) + 12{{,}}000 - 30{{,}}000({AF(i4, nB):.4f}) = \\${euacB:,.0f}\\]

**Loader B** costs less per year. A present-worth comparison would need a common study period (24 years here), not the two different lives.""")

# =====================================================================
# Statics
# =====================================================================

W5, a5, b5, s5 = 150, 12, 28, 4
H5 = W5 / (s5 / a5 + s5 / b5)
T1 = H5 * math.hypot(a5, s5) / a5
T2 = H5 * math.hypot(b5, s5) / b5
half5 = (W5 / 2) / (s5 / math.hypot(a5, s5))
parts = [
    hatch(10, 20, 24, 150), line(34, 20, 34, 170),
    hatch(526, 20, 24, 150), line(526, 20, 526, 170),
]
xA, xB, yT = 34, 526, 50
xL = xA + (xB - xA) * a5 / (a5 + b5)
yL = yT + 60
parts += [
    line(xA, yT, xL, yL), line(xL, yL, xB, yT),
    rect(xL - 13, yL + 2, 26, 30, "#e4e4e4"), text(xL, yL + 22, "W", cls="i"),
    line(xL, yL, xL, yL + 2, "thin"),
    line(xA, yT, xB, yT, "dash"),
    vdim(xB - 40, yT, yL, "4 ft", side="left"),
    hdim(190, xA, xL, "12 ft", ext=170), hdim(190, xL, xB, "28 ft", ext=170),
    text((xA + xL) / 2 - 10, (yT + yL) / 2 + 22, "1", cls="i"),
    text((xL + xB) / 2 + 10, (yT + yL) / 2 + 22, "2", cls="i"),
]
FIGURES["px3-0005.svg"] = svg(560, 205, *parts)
q(5, "STAT", "Equilibrium of rigid bodies", 6,
  "A 150 lb traffic signal hangs from a wire strung between two poles 40 ft apart, as shown. The signal is 12 ft from the left pole, and the wire there sags 4 ft below the two attachment points, which are at the same height. The tension in segment 1 is most nearly:",
  (T1, f"H(4/12 + 4/28) = 150, so H = {H5:.0f} lb; T₁ = H√(12² + 4²)/12 = {T1:.0f} lb."),
  [(H5, "This is only the horizontal component of the tension, the same in both segments."),
   (T2, "This is the tension in segment 2, the flatter segment, which carries less."),
   (half5, "This assumes each segment carries half the weight; the steeper segment carries more.")],
  f"""At the signal, the horizontal components balance, so both segments share the same horizontal tension \\(H\\). The vertical components carry the weight:

\\[H\\tan\\theta_1 + H\\tan\\theta_2 = W \\quad\\Rightarrow\\quad H\\left(\\frac{{4}}{{12}} + \\frac{{4}}{{28}}\\right) = 150 \\quad\\Rightarrow\\quad H = {H5:.1f}\\ \\text{{lb}}\\]

\\[T_1 = \\frac{{H}}{{\\cos\\theta_1}} = {H5:.1f}\\,\\frac{{\\sqrt{{12^2 + 4^2}}}}{{12}} = {T1:.0f}\\ \\text{{lb}}, \\qquad T_2 = {H5:.1f}\\,\\frac{{\\sqrt{{28^2 + 4^2}}}}{{28}} = {T2:.0f}\\ \\text{{lb}}\\]

The steeper segment, closer to the load, carries the larger share of the weight.""",
  unit="lb", figure="px3-0005.svg", fmt=lambda x: f"{x:.0f}")

A1, y1, A2, y2 = 1 * 8, 4.0, 5 * 1, 0.5
ybar = (A1 * y1 + A2 * y2) / (A1 + A2)
ydbl = (A1 * y1 + 6 * 0.5) / (A1 + 6)
xbar = (A1 * 0.5 + A2 * 3.5) / (A1 + A2)
s = 34  # px per inch
ox, oy = 70, 330
parts = [
    poly([(ox, oy), (ox + 6 * s, oy), (ox + 6 * s, oy - s), (ox + s, oy - s), (ox + s, oy - 8 * s), (ox, oy - 8 * s)], "#e4e4e4"),
    vdim(ox - 22, oy - 8 * s, oy, "8 in", side="left"),
    hdim(oy - 8 * s - 12, ox, ox + s, "1 in"),
    hdim(oy + 22, ox, ox + 6 * s, "6 in", below=True),
    vdim(ox + 6 * s + 22, oy - s, oy, "1 in", ext=ox + 6 * s),
]
FIGURES["px3-0006.svg"] = svg(330, 370, *parts, left=10)
q(6, "STAT", "Centroid of area", 4,
  "The L-shaped area shown is made of a vertical leg 1 in wide and 8 in tall and a horizontal leg 1 in thick that extends to a total width of 6 in. The distance from the bottom edge to the centroid is most nearly:",
  (ybar, f"Vertical leg 1 × 8 (A = 8, ȳ = 4.0) plus horizontal leg 5 × 1 (A = 5, ȳ = 0.5): ȳ = (32 + 2.5)/13 = {ybar:.2f} in."),
  [(ydbl, "This takes the horizontal leg as the full 6 in, counting the 1 in × 1 in corner twice."),
   ((y1 + y2) / 2, "This averages the two centroids without weighting them by area."),
   (xbar, "This is x̄, the distance from the left edge, not from the bottom.")],
  f"""Split the L into two rectangles that don't overlap: the full-height vertical leg and the remaining 5 in of the horizontal leg.

| Part | \\(A\\) (in²) | \\(\\bar y\\) (in) | \\(A\\bar y\\) (in³) |
|---|---|---|---|
| Vertical leg, 1 × 8 | 8 | 4.0 | 32.0 |
| Horizontal leg, 5 × 1 | 5 | 0.5 | 2.5 |
| Total | 13 | | 34.5 |

\\[\\bar y = \\frac{{\\sum A\\bar y}}{{\\sum A}} = \\frac{{34.5}}{{13}} = {ybar:.2f}\\ \\text{{in}}\\]

Make sure the corner square is counted only once.""",
  unit="in", figure="px3-0006.svg", fmt=lambda x: f"{x:.2f}")

# =====================================================================
# Dynamics
# =====================================================================

L7, th7, mu7 = 20, math.radians(25), 0.20
v7 = math.sqrt(2 * G * L7 * (math.sin(th7) - mu7 * math.cos(th7)))
q(7, "DYN", "Force acceleration", 5,
  "A 50 kg crate starts from rest and slides 20 m down a ramp inclined at 25° to the horizontal. The coefficient of kinetic friction is 0.20. Its speed at the bottom of the ramp is most nearly:",
  (v7, f"v² = 2gL(sin 25° − 0.20 cos 25°) = 2(9.81)(20)(0.2414) → v = {v7:.2f} m/s."),
  [(math.sqrt(2 * G * L7 * math.sin(th7)), "This ignores friction, so all the drop in height becomes speed."),
   (math.sqrt(2 * G * L7 * (math.sin(th7) - mu7)), "This takes the friction force as μmg; on a slope the normal force is mg cos θ."),
   (math.sqrt(2 * G * L7 * (math.cos(th7) - mu7 * math.sin(th7))), "This swaps sine and cosine, as if the ramp were inclined at 65°.")],
  f"""Use work and energy along the ramp. Gravity does work \\(mgL\\sin\\theta\\); friction removes \\(\\mu_k mg\\cos\\theta \\cdot L\\):

\\[\\tfrac{{1}}{{2}}mv^2 = mgL(\\sin\\theta - \\mu_k\\cos\\theta)\\]

The mass cancels:

\\[v = \\sqrt{{2(9.81)(20)(\\sin 25^\\circ - 0.20\\cos 25^\\circ)}} = \\sqrt{{392.4(0.4226 - 0.1813)}} = {v7:.2f}\\ \\text{{m/s}}\\]""",
  unit="m/s")

# =====================================================================
# Mechanics of materials
# =====================================================================

P8, b8, d8, e8 = 120, 10, 16, 2
A8 = b8 * d8
S8 = b8 * d8 ** 2 / 6
S8w = d8 * b8 ** 2 / 6
smax = P8 / A8 + P8 * e8 / S8
smin = P8 / A8 - P8 * e8 / S8
q(8, "MOM", "Combined stresses, principal stresses, and Mohr's circle", 5,
  "A short 10 in × 16 in concrete pier carries a 120 kip compressive load applied 2 in from the centroid along the 16 in dimension. The maximum compressive stress in the pier is most nearly:",
  (smax, f"P/A = 120/160 = 0.750 ksi; M/S = 120(2)/[10(16)²/6] = {P8 * e8 / S8:.3f} ksi; σmax = {smax:.2f} ksi."),
  [(P8 / A8, "This is the average stress P/A only; the eccentric load also bends the pier."),
   (smin, "This is the stress on the opposite face, P/A − M/S, the minimum compression."),
   (P8 / A8 + P8 * e8 / S8w, "This uses the section modulus about the weak axis, 16(10)²/6; the load is offset along the 16 in side.")],
  f"""An eccentric load is an axial load plus a moment \\(M = Pe\\):

\\[A = 10(16) = 160\\ \\text{{in}}^2, \\qquad S = \\frac{{bd^2}}{{6}} = \\frac{{10(16)^2}}{{6}} = {S8:.1f}\\ \\text{{in}}^3\\]

\\[\\sigma = \\frac{{P}}{{A}} \\pm \\frac{{Pe}}{{S}} = \\frac{{120}}{{160}} \\pm \\frac{{120(2)}}{{{S8:.1f}}} = 0.750 \\pm {P8 * e8 / S8:.3f}\\ \\text{{ksi}}\\]

The maximum compression is \\({smax:.2f}\\) ksi on the face nearer the load and the minimum is \\({smin:.3f}\\) ksi. Both are compressive because \\(e = 2\\) in is inside the kern, \\(d/6 = 2.67\\) in.""",
  unit="ksi")

# =====================================================================
# Materials
# =====================================================================

P9, D9 = 260_000, 100
f9 = P9 / (math.pi / 4 * D9 ** 2)
q(9, "MATL", "Test methods and specifications", 2,
  "A 100 mm × 200 mm concrete cylinder fails at a load of 260 kN in a compression test (ASTM C39). The compressive strength is most nearly:",
  (f9, f"f = P/A = 260,000 N/[π(100)²/4 mm²] = 260,000/7,854 = {f9:.1f} MPa."),
  [(P9 / D9 ** 2, "This divides by d², the area of a square, instead of πd²/4."),
   (2 * P9 / (math.pi * 200 * D9), "This is the splitting-tension formula, 2P/(πLD), which applies when the cylinder is loaded on its side."),
   (P9 / (math.pi / 4 * (D9 / 2) ** 2), "This uses the radius (50 mm) in place of the diameter in πd²/4.")],
  f"""In a compression test the load acts on the circular end of the cylinder:

\\[A = \\frac{{\\pi d^2}}{{4}} = \\frac{{\\pi(100)^2}}{{4}} = 7{{,}}854\\ \\text{{mm}}^2\\]

\\[f = \\frac{{P}}{{A}} = \\frac{{260{{,}}000\\ \\text{{N}}}}{{7{{,}}854\\ \\text{{mm}}^2}} = {f9:.1f}\\ \\text{{MPa}}\\]

(1 N/mm² = 1 MPa.) A strength test result is the average of at least two cylinders from the same sample.""",
  unit="MPa")

# =====================================================================
# Fluid mechanics
# =====================================================================

Q10, D1, D2, rho = 0.010, 0.075, 0.025, 1000
A1n, A2n = math.pi / 4 * D1 ** 2, math.pi / 4 * D2 ** 2
V1, V2 = Q10 / A1n, Q10 / A2n
p1 = rho * (V2 ** 2 - V1 ** 2) / 2
F10 = p1 * A1n - rho * Q10 * (V2 - V1)
q(10, "FLM", "Energy, impulse, and momentum of fluids", 8,
  "A horizontal nozzle reduces a 75 mm hose to a 25 mm outlet and discharges 0.010 m³/s of water into the atmosphere. Neglecting losses, the force that the water exerts on the nozzle is most nearly:",
  (F10, f"V₁ = {V1:.2f} m/s, V₂ = {V2:.2f} m/s; p₁ = ρ(V₂² − V₁²)/2 = {p1 / 1000:.1f} kPa; F = p₁A₁ − ρQ(V₂ − V₁) = {p1 * A1n:.0f} − {rho * Q10 * (V2 - V1):.0f} = {F10:.0f} N."),
  [(p1 * A1n, "This is the pressure force at the inlet alone; part of it goes into accelerating the water."),
   (rho * Q10 * (V2 - V1), "This is only the momentum change, leaving out the inlet pressure force."),
   (p1 * A1n + rho * Q10 * (V2 - V1), "This adds the momentum change with the wrong sign.")],
  f"""**Velocities:**

\\[V_1 = \\frac{{Q}}{{A_1}} = \\frac{{0.010}}{{\\pi(0.075)^2/4}} = {V1:.2f}\\ \\text{{m/s}}, \\qquad V_2 = \\frac{{0.010}}{{\\pi(0.025)^2/4}} = {V2:.2f}\\ \\text{{m/s}}\\]

**Inlet pressure** (Bernoulli, \\(p_2 = 0\\) gage):

\\[p_1 = \\frac{{\\rho(V_2^2 - V_1^2)}}{{2}} = \\frac{{1000({V2:.2f}^2 - {V1:.2f}^2)}}{{2}} = {p1 / 1000:.1f}\\ \\text{{kPa}}\\]

**Momentum** on the water in the nozzle, with \\(F_N\\) the force of the nozzle on the water (positive downstream):

\\[p_1A_1 + F_N = \\rho Q(V_2 - V_1) \\quad\\Rightarrow\\quad F_N = \\rho Q(V_2 - V_1) - p_1A_1 = {rho * Q10 * (V2 - V1):.0f} - {p1 * A1n:.0f} = {-F10:.0f}\\ \\text{{N}}\\]

The water pushes on the nozzle with an equal and opposite force, **{F10:.0f} N downstream**. This is the force the coupling must hold.""",
  unit="N", fmt=lambda x: f"{x:.0f}")

# =====================================================================
# Surveying
# =====================================================================

text_q(11, "SURV", "Angles, distances, and trigonometry", 4,
  "The azimuth of traverse line AB is 72°15′. At B, the deflection angle to line BC is 38°25′ right. The bearing of line BC is:",
  [("N 33°50′ E", False, "This subtracts the deflection angle (72°15′ − 38°25′), which is correct only for a deflection to the left."),
   ("N 69°20′ E", False, "The azimuth 110°40′ is in the southeast quadrant, so the bearing is measured from south."),
   ("S 20°40′ E", False, "This measures the bearing from east (110°40′ − 90°); bearings are measured from north or south."),
   ("S 69°20′ E", True, "Az BC = 72°15′ + 38°25′ = 110°40′; in the SE quadrant the bearing is S (180° − 110°40′) E = S 69°20′ E.")],
  """A deflection angle is measured from the prolongation of the previous line: add it to the azimuth if it is to the right, and subtract it if it is to the left.

\\[Az_{BC} = 72^\\circ15' + 38^\\circ25' = 110^\\circ40'\\]

An azimuth between 90° and 180° lies in the southeast quadrant:

\\[\\text{Bearing} = S\\,(180^\\circ - 110^\\circ40')\\,E = S\\,69^\\circ20'\\,E\\]""")

# =====================================================================
# Water resources and environmental
# =====================================================================

patm, pv, hf12, npshr = 14.7, 0.34, 3.0, 15.0
hatm = patm * 144 / 62.4
hv = pv * 144 / 62.4
zmax = hatm - hv - hf12 - npshr
q(12, "WRE", "Pumps", 7,
  "A pump lifts 68°F water (vapor pressure 0.34 psia) from an open sump at sea level (14.7 psia). Friction and entrance losses in the suction line are 3.0 ft, and the pump requires an NPSH of 15 ft. The maximum height of the pump above the sump water surface is most nearly:",
  (zmax, f"NPSHA = (14.7 − 0.34)(144)/62.4 − z − 3.0 ≥ 15 → z ≤ {hatm - hv:.2f} − 3.0 − 15 = {zmax:.1f} ft."),
  [(hatm - hf12 - npshr, "This leaves out the vapor pressure head, 0.78 ft."),
   (hatm - hv - npshr, "This leaves out the 3.0 ft of suction-line losses."),
   (hatm - hv - hf12, "This sets NPSHA to zero; it must be at least the 15 ft the pump requires.")],
  f"""For a pump above the supply surface (suction lift \\(z\\)):

\\[NPSH_A = \\frac{{p_{{atm}} - p_v}}{{\\gamma}} - z - h_f\\]

\\[\\frac{{p_{{atm}} - p_v}}{{\\gamma}} = \\frac{{(14.7 - 0.34)(144)}}{{62.4}} = {hatm - hv:.2f}\\ \\text{{ft}}\\]

Set \\(NPSH_A = NPSH_R\\):

\\[{hatm - hv:.2f} - z - 3.0 = 15 \\quad\\Rightarrow\\quad z_{{max}} = {zmax:.1f}\\ \\text{{ft}}\\]

A higher setting would cavitate the pump; in practice a margin of a few feet is kept below this limit.""",
  unit="ft")

Q13, dem, res, purity = 6.0, 2.8, 0.6, 0.65
pure13 = Q13 * (dem + res) * 8.34
hypo13 = pure13 / purity
q(13, "WRE", "Water and wastewater treatment", 4,
  "A 6.0 MGD water plant has a chlorine demand of 2.8 mg/L and must keep a free residual of 0.6 mg/L. The plant feeds calcium hypochlorite containing 65% available chlorine. The required hypochlorite feed is most nearly:",
  (hypo13, f"Dose = 2.8 + 0.6 = 3.4 mg/L; chlorine = 6.0(3.4)(8.34) = {pure13:.0f} lb/day; hypochlorite = {pure13:.0f}/0.65 = {hypo13:.0f} lb/day."),
  [(pure13, "This is the pure chlorine needed; the product is only 65% available chlorine."),
   (Q13 * dem * 8.34 / purity, "This doses only the demand; the residual must be added on top of it."),
   (pure13 * purity, "This multiplies by 0.65; a weaker product requires more pounds, not fewer.")],
  f"""The dose is the demand plus the residual: \\(3.4\\) mg/L. In US units:

\\[\\text{{lb/day}} = Q\\,(\\text{{MGD}}) \\times C\\,(\\text{{mg/L}}) \\times 8.34 = 6.0(3.4)(8.34) = {pure13:.0f}\\ \\text{{lb/day of chlorine}}\\]

Divide by the fraction of available chlorine:

\\[\\frac{{{pure13:.0f}}}{{0.65}} = {hypo13:.0f}\\ \\text{{lb/day of calcium hypochlorite}}\\]""",
  unit="lb/day", fmt=lambda x: f"{x:.0f}")

# =====================================================================
# Structural engineering
# =====================================================================

bx, by, D14, L14 = 28, 32, 90, 60
AT14 = bx * by
Pu14 = (1.2 * D14 + 1.6 * L14) * AT14 / 1000
q(14, "STR", "Loads and load combinations", 3,
  "A floor is framed on a regular 28 ft × 32 ft column grid. The dead load is 90 psf and the live load is 60 psf. Ignoring live load reduction, the factored load (1.2D + 1.6L) that one floor delivers to a typical interior column is most nearly:",
  (Pu14, f"Tributary area = 28(32) = {AT14} ft²; wu = 1.2(90) + 1.6(60) = 204 psf; Pu = 204({AT14}) = {Pu14:.0f} kips."),
  [(Pu14 / 2, "This uses half a bay (448 ft²), the tributary area of an edge column, not an interior one."),
   ((D14 + L14) * AT14 / 1000, "This is the unfactored service load, D + L."),
   ((1.4 * D14 + 1.7 * L14) * AT14 / 1000, "This uses the old ACI factors 1.4D + 1.7L; ASCE 7 uses 1.2D + 1.6L.")],
  f"""An interior column picks up half of each adjacent bay in both directions, which is one full bay:

\\[A_T = 28(32) = {AT14}\\ \\text{{ft}}^2\\]

\\[w_u = 1.2(90) + 1.6(60) = 204\\ \\text{{psf}}, \\qquad P_u = 204({AT14}) = {Pu14 * 1000:,.0f}\\ \\text{{lb}} = {Pu14:.0f}\\ \\text{{kips}}\\]

Also check 1.4D = 1.4(90)({AT14}) = {1.4 * D14 * AT14 / 1000:.0f} kips, which doesn't govern. (With live load reduction, \\(K_{{LL}}A_T = 4({AT14})\\) would allow a smaller L.)""",
  unit="kips", fmt=lambda x: f"{x:.0f}")

span, ovh, w15, P15 = 30, 10, 1.2, 15
ymax15 = (span + ovh) / span
R15 = w15 * 0.5 * (span + ovh) * ymax15 + P15 * ymax15
s = 12
ox, oy = 40, 70
xa, xb, xc = ox, ox + span * s, ox + (span + ovh) * s
parts = [
    rect(xa, oy - 6, xc - xa, 12, "#e4e4e4"),
    poly([(xa, oy + 6), (xa - 10, oy + 24), (xa + 10, oy + 24)], "#fff"),
    line(xa - 16, oy + 24, xa + 16, oy + 24),
    poly([(xb, oy + 6), (xb - 10, oy + 20), (xb + 10, oy + 20)], "#fff"),
    f'<circle cx="{xb - 5}" cy="{oy + 23.5}" r="3.5" class="thin" style="fill:#fff"/>',
    f'<circle cx="{xb + 5}" cy="{oy + 23.5}" r="3.5" class="thin" style="fill:#fff"/>',
    line(xb - 16, oy + 27, xb + 16, oy + 27),
    text(xa, oy - 14, "A"), text(xb, oy - 14, "B"), text(xc, oy - 14, "C"),
    hdim(oy + 56, xa, xb, "30 ft", below=True, ext=oy + 34),
    hdim(oy + 56, xb, xc, "10 ft", below=True, ext=oy + 34),
]
FIGURES["px3-0015.svg"] = svg(560, 155, *parts)
q(15, "STR", "Analysis of determinate structures", 7,
  "The beam shown is pinned at A, supported on a roller at B, and overhangs 10 ft to C. It carries a moving 15 kip concentrated load and a uniform live load of 1.2 kips/ft that can occupy any part of the beam. Using the influence line for the reaction at B, the maximum reaction at B is most nearly:",
  (R15, f"The influence line for R_B rises from 0 at A to 1.0 at B and 4/3 at C. R_B = 1.2(½)(40)(4/3) + 15(4/3) = 32.0 + 20.0 = {R15:.0f} kips."),
  [(w15 * 0.5 * span * 1 + P15, "This loads only the 30 ft span and puts the point load at B; the overhang ordinates are larger than 1."),
   (w15 * 0.5 * span * 1 + P15 * ymax15, "This puts the point load at C but leaves the uniform load off the overhang, where it also increases R_B."),
   (w15 * 0.5 * (span + ovh) * ymax15 + P15, "This loads the whole beam but puts the point load at B; its largest ordinate, 4/3, is at C.")],
  f"""For a unit load at distance \\(x\\) from A, moments about A give \\(R_B = x/30\\). The influence line is a straight line from 0 at A, through 1.0 at B, to \\(40/30 = 4/3\\) at C, and it is positive everywhere on the beam.

- **Uniform load:** load the whole positive region, A to C. Effect = \\(w\\) × area = \\(1.2 \\times \\tfrac{{1}}{{2}}(40)(4/3) = 32.0\\) kips.
- **Concentrated load:** place it at the largest ordinate, C. Effect = \\(15(4/3) = 20.0\\) kips.

\\[R_{{B,max}} = 32.0 + 20.0 = {R15:.0f}\\ \\text{{kips}}\\]

Loads on the overhang raise the reaction at B by more than their own value, so the overhang must be loaded too.""",
  unit="kips", figure="px3-0015.svg", fmt=lambda x: f"{x:.0f}")

# =====================================================================
# Geotechnical engineering
# =====================================================================

H16, gs16, dh16 = 4.0, 20.0, 1.5
sig16 = (gs16 - GW) * H16 - dh16 * GW
q(16, "GEO", "Effective stress", 5,
  "Water flows upward through a sand layer 4.0 m thick (saturated unit weight 20.0 kN/m³), losing 1.5 m of total head between the bottom and the top of the layer. Water stands at the top of the sand. The vertical effective stress at the bottom of the sand layer is most nearly:",
  (sig16, f"σ′ = γ′H − Δh·γw = (20.0 − 9.81)(4.0) − 1.5(9.81) = {(gs16 - GW) * H16:.1f} − {dh16 * GW:.1f} = {sig16:.1f} kPa."),
  [((gs16 - GW) * H16, "This is the effective stress with no flow; upward seepage reduces it."),
   ((gs16 - GW) * H16 + dh16 * GW, "This adds the seepage force, which is correct only for downward flow."),
   (gs16 * H16 - dh16 * GW, "This starts from the total stress, γsat·H, without subtracting the hydrostatic pore pressure.")],
  f"""With upward flow, the pore pressure at the bottom is the hydrostatic value plus the extra head that drives the flow:

\\[\\sigma = 20.0(4.0) = 80.0\\ \\text{{kPa}}, \\qquad u = 9.81(4.0 + 1.5) = {GW * (H16 + dh16):.1f}\\ \\text{{kPa}}\\]

\\[\\sigma' = \\sigma - u = 80.0 - {GW * (H16 + dh16):.1f} = {sig16:.1f}\\ \\text{{kPa}}\\]

Equivalently, \\(\\sigma' = \\gamma' H - i\\gamma_w H\\) with \\(i = 1.5/4.0 = 0.375\\). The critical gradient here is \\(\\gamma'/\\gamma_w = {(gs16 - GW) / GW:.2f}\\), so the sand is not yet quick.""",
  unit="kPa")

H17, cv17, T90, T50 = 7.0, 2.4, 0.848, 0.197
t17 = T90 * H17 ** 2 / cv17
q(17, "GEO", "Consolidation and settlement", 3,
  "A clay layer 7.0 m thick lies on impermeable rock and is overlain by sand. Its coefficient of consolidation is 2.4 m²/yr. The time for 90% primary consolidation (Tv = 0.848) is most nearly:",
  (t17, f"Single drainage, so H_dr = 7.0 m: t = TvH²/cv = 0.848(7.0)²/2.4 = {t17:.1f} yr."),
  [(T90 * (H17 / 2) ** 2 / cv17, "This uses H_dr = 3.5 m (double drainage); the rock below is impermeable, so water drains only upward."),
   (T50 * H17 ** 2 / cv17, "This uses Tv = 0.197, the time factor for 50% consolidation."),
   (T90 * (2 * H17) ** 2 / cv17, "This doubles the layer thickness; for single drainage H_dr equals the full thickness.")],
  f"""\\[t = \\frac{{T_v H_{{dr}}^2}}{{c_v}}\\]

The drainage path is the longest distance water travels to a draining boundary. With sand above and impermeable rock below, the water drains only up through the full thickness: \\(H_{{dr}} = 7.0\\) m.

\\[t_{{90}} = \\frac{{0.848(7.0)^2}}{{2.4}} = {t17:.1f}\\ \\text{{yr}}\\]

If the rock were replaced by sand, \\(H_{{dr}}\\) would be 3.5 m and the time would drop to a quarter.""",
  unit="yr")

# =====================================================================
# Transportation engineering
# =====================================================================

v18 = [35, 42, 48, 55, 65]
vt18 = sum(v18) / len(v18)
vs18 = len(v18) / sum(1 / v for v in v18)
var18 = sum((v - vt18) ** 2 for v in v18) / (len(v18) - 1)
q(18, "TRAN", "Traffic capacity and flow theory", 3,
  "Spot speeds of five vehicles passing a point on a highway are 35, 42, 48, 55 and 65 mph. The space-mean speed is most nearly:",
  (vs18, f"Space-mean speed is the harmonic mean of the spot speeds: 5/(1/35 + 1/42 + 1/48 + 1/55 + 1/65) = {vs18:.1f} mph."),
  [(vt18, "This is the arithmetic mean of the spot speeds, which is the time-mean speed."),
   (48, "This is the median spot speed."),
   (vt18 + var18 / vt18, "This adds σ²/v̄t to the time-mean speed; the space-mean speed is lower than the time-mean speed, not higher.")],
  f"""Time-mean speed is the arithmetic mean of spot speeds; space-mean speed is their **harmonic mean**:

\\[\\bar v_s = \\frac{{n}}{{\\sum 1/v_i}} = \\frac{{5}}{{\\frac{{1}}{{35}} + \\frac{{1}}{{42}} + \\frac{{1}}{{48}} + \\frac{{1}}{{55}} + \\frac{{1}}{{65}}}} = \\frac{{5}}{{{sum(1 / v for v in v18):.5f}}} = {vs18:.1f}\\ \\text{{mph}}\\]

The time-mean speed is \\({vt18:.1f}\\) mph. The space-mean speed is always the smaller of the two, because faster vehicles pass a point more often and weigh more in the spot sample. Use \\(\\bar v_s\\) in \\(q = \\bar v_s k\\).""",
  unit="mph", fmt=lambda x: f"{x:.1f}")

R19, e19, V19 = 800, 0.06, 55
f19 = V19 ** 2 / (15 * R19) - e19
q(19, "TRAN", "Geometric design", 5,
  "A horizontal curve has a radius of 800 ft and a superelevation of 0.06. For a car traveling at 55 mph, the side friction factor needed to hold the curve is most nearly:",
  (f19, f"e + f = V²/(15R) = 55²/[15(800)] = {V19 ** 2 / (15 * R19):.3f}; f = {V19 ** 2 / (15 * R19):.3f} − 0.06 = {f19:.3f}."),
  [(V19 ** 2 / (15 * R19), "This is e + f; the superelevation supplies part of the needed force, so subtract e."),
   (V19 ** 2 / (15 * R19) + e19, "This adds e instead of subtracting it."),
   ((V19 * 1.4667) ** 2 / (15 * R19) - e19, "This uses the speed in ft/s (80.7) in V²/(15R), which is written for mph.")],
  f"""The point-mass curve equation, with \\(V\\) in mph and \\(R\\) in ft:

\\[e + f = \\frac{{V^2}}{{15R}} = \\frac{{55^2}}{{15(800)}} = {V19 ** 2 / (15 * R19):.3f}\\]

\\[f = {V19 ** 2 / (15 * R19):.3f} - 0.06 = {f19:.3f}\\]

This is well above the side friction AASHTO allows for design at 55 mph (about 0.14), so 55 mph is too fast for this curve.""",
  fmt=lambda x: f"{x:.3f}")

# =====================================================================
# Construction engineering
# =====================================================================

V20, pct, gmax, gbank = 15_000, 0.95, 118, 105
bank20 = V20 * pct * gmax / gbank
q(20, "CONS", "Construction operations and methods", 7,
  "An embankment needs 15,000 yd³ of compacted fill at 95% of the maximum dry unit weight of 118 lb/ft³. The borrow soil has an in-place dry unit weight of 105 lb/ft³. The volume to excavate from the borrow pit is most nearly:",
  (bank20, f"Fill dry unit weight = 0.95(118) = {pct * gmax:.1f} lb/ft³; bank volume = 15,000({pct * gmax:.1f})/105 = {bank20:,.0f} yd³."),
  [(V20 * gmax / gbank, "This compacts to 100% of the maximum dry unit weight; the specification asks for 95%."),
   (V20 * gbank / (pct * gmax), "This inverts the ratio; the denser fill needs more than 15,000 yd³ of looser bank soil."),
   (V20 * gbank / gmax, "This inverts the ratio and also leaves out the 95%.")],
  f"""The mass of dry soil is the same in the borrow pit and in the fill:

\\[V_{{bank}}\\,\\gamma_{{d,bank}} = V_{{fill}}\\,\\gamma_{{d,fill}}\\]

\\[\\gamma_{{d,fill}} = 0.95(118) = {pct * gmax:.1f}\\ \\text{{lb/ft}}^3\\]

\\[V_{{bank}} = 15{{,}}000\\left(\\frac{{{pct * gmax:.1f}}}{{105}}\\right) = {bank20:,.0f}\\ \\text{{yd}}^3\\]

Because the fill is denser than the soil in place, more bank volume is needed than the compacted volume.""",
  unit="yd³", fmt=lambda x: f"{x:,.0f}" if x < 1000 else f"{round(x, -2):,.0f}")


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
        print(f'{e["id"]}  {e["domain"]:4} {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:22]}  |  ' +
              "  ".join(c["text"][:14] for c in e["choices"]))
    assert set(letters.values()) == {5}, letters


if __name__ == "__main__":
    main()
