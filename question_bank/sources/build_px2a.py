"""Build Practice Exam 2, part A (question_bank/px2_batch1.json): 25 mixed questions from
Mathematics through Surveying, and their figures (static/figures/px/px2-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_px2a.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import arrow, hatch, hdim, line, poly, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "px"
OUT = ROOT / "question_bank" / "px2_batch1.json"
SET = "PX2"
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
whole = lambda x: f"{x:,.0f}"


def dms(deg):
    """Degrees to the nearest minute, as 53°40′."""
    total = round(deg * 60)
    return f"{total // 60}°{total % 60:02d}′"


# =====================================================================
# Mathematics and statistics
# =====================================================================

a1, b1 = math.sqrt(400 / 16), math.sqrt(400 / 25)
c1 = math.sqrt(a1**2 - b1**2)
q(1, "MTH", "Analytic geometry", 3,
  "The distance between the two foci of the ellipse \\(16x^2 + 25y^2 = 400\\) is most nearly:",
  (2 * c1, f"Dividing by 400 gives x²/25 + y²/16 = 1, so a = 5, b = 4 and c = √(25 − 16) = 3; the foci are 2c = {2 * c1:.0f} apart."),
  [(c1, "This is c, the distance from the center to one focus; the foci are 2c apart."),
   (2 * a1, "This is 2a, the length of the major axis."),
   (2 * math.sqrt(a1**2 + b1**2), "This uses c² = a² + b², the relation for a hyperbola; for an ellipse c² = a² − b².")],
  f"""Put the equation in standard form by dividing by 400:

\\[\\frac{{x^2}}{{25}} + \\frac{{y^2}}{{16}} = 1 \\quad\\Rightarrow\\quad a = 5,\\ b = 4\\]

For an ellipse the focal distance c satisfies \\(c^2 = a^2 - b^2\\):

\\[c = \\sqrt{{25 - 16}} = 3, \\qquad \\text{{distance between foci}} = 2c = {2 * c1:.0f}\\]""")

f2 = lambda x: x**3 - 12 * x + 5
q(2, "MTH", "Single-variable calculus", 3,
  "The local maximum value of \\(f(x) = x^3 - 12x + 5\\) is:",
  (f2(-2), f"f′(x) = 3x² − 12 = 0 at x = ±2. f″(−2) = −12 < 0, so x = −2 is the maximum: f(−2) = −8 + 24 + 5 = {f2(-2)}."),
  [(f2(2), "This is f(2), the local minimum: f″(2) = +12 > 0."),
   (-2, "This is the x location of the maximum, not the value of f there."),
   (f2(0), "This is f(0), where f″ = 0; that is the inflection point, not an extremum.")],
  f"""Set the first derivative to zero:

\\[f'(x) = 3x^2 - 12 = 0 \\quad\\Rightarrow\\quad x = \\pm 2\\]

Use the second derivative \\(f''(x) = 6x\\) to classify: \\(f''(-2) = -12 < 0\\) (maximum), \\(f''(2) = 12 > 0\\) (minimum).

\\[f(-2) = (-2)^3 - 12(-2) + 5 = {f2(-2)}\\]""",
  fmt=lambda x: f"{x:.0f}".replace("-", "−"))

A3, B3 = (2, 1, -1), (1, -3, 2)
cx = (A3[1] * B3[2] - A3[2] * B3[1], A3[2] * B3[0] - A3[0] * B3[2], A3[0] * B3[1] - A3[1] * B3[0])
area3 = math.sqrt(sum(c * c for c in cx))
dot3 = sum(a * b for a, b in zip(A3, B3))
q(3, "MTH", "Vector operations", 4,
  "The area of the parallelogram with sides \\(\\mathbf{A} = 2\\mathbf{i} + \\mathbf{j} - \\mathbf{k}\\) and \\(\\mathbf{B} = \\mathbf{i} - 3\\mathbf{j} + 2\\mathbf{k}\\) is most nearly:",
  (area3, f"A × B = {cx[0]}i {cx[1]}j {cx[2]}k; its magnitude √{sum(c * c for c in cx)} = {area3:.2f} is the parallelogram's area."),
  [(area3 / 2, "This is half the cross product, the area of the triangle with sides A and B."),
   (abs(dot3), "This is the magnitude of the dot product A · B, which depends on cos θ, not sin θ."),
   (math.sqrt(6) * math.sqrt(14), "This multiplies |A||B| and leaves out sin θ.")],
  f"""The area of a parallelogram is the magnitude of the cross product of its sides:

\\[\\mathbf{{A}} \\times \\mathbf{{B}} = \\begin{{vmatrix}} \\mathbf{{i}} & \\mathbf{{j}} & \\mathbf{{k}} \\\\ 2 & 1 & -1 \\\\ 1 & -3 & 2 \\end{{vmatrix}} = (2 - 3)\\mathbf{{i}} - (4 + 1)\\mathbf{{j}} + (-6 - 1)\\mathbf{{k}} = -\\mathbf{{i}} - 5\\mathbf{{j}} - 7\\mathbf{{k}}\\]

\\[\\text{{area}} = \\sqrt{{1 + 25 + 49}} = \\sqrt{{75}} = {area3:.2f}\\]

Half of this, \\({area3 / 2:.2f}\\), would be the area of the triangle formed by A and B.""")

Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
mu4, sd4, lo4, hi4 = 42, 6, 36, 51
z_lo, z_hi = (lo4 - mu4) / sd4, (hi4 - mu4) / sd4
p4 = Phi(z_hi) - Phi(z_lo)
q(4, "MTH", "Statistics", 4,
  "Annual rainfall at a site is normally distributed with a mean of 42 in and a standard deviation of 6 in. The probability that next year's rainfall is between 36 in and 51 in is most nearly:",
  (p4, f"z = (36 − 42)/6 = −1.0 and z = (51 − 42)/6 = 1.5; P = Φ(1.5) − Φ(−1.0) = 0.9332 − 0.1587 = {p4:.3f}."),
  [(Phi(z_hi) - Phi(-z_lo), "This uses z = +1.0 for 36 in; 36 in is below the mean, so its z is negative."),
   (1 - p4, "This is the probability of falling outside the range."),
   (Phi(z_hi), "This is the probability of rainfall below 51 in; the area below 36 in must be subtracted.")],
  f"""Standardize both limits:

\\[z_1 = \\frac{{36 - 42}}{{6}} = -1.0, \\qquad z_2 = \\frac{{51 - 42}}{{6}} = 1.5\\]

From the unit normal table, \\(\\Phi(1.5) = 0.9332\\) and \\(\\Phi(-1.0) = 1 - 0.8413 = 0.1587\\):

\\[P(36 < X < 51) = 0.9332 - 0.1587 = {p4:.3f}\\]""")

# =====================================================================
# Ethics and professional practice
# =====================================================================

text_q(5, "ETH", "Professional liability", 3,
  "Kofi, a PE, designs a site's storm drainage using the governing codes and the methods that competent local engineers use. Two years later an extreme storm, far larger than the design storm, floods a building. The owner sues Kofi for negligence. Kofi is most likely:",
  [("Not liable, because he met the standard of care; negligence requires a failure to use the care a reasonably prudent engineer would use, not a perfect outcome.", True,
    "Engineers are judged by the standard of care, not by results."),
   ("Liable, because the drainage system failed to prevent the flooding.", False,
    "A failure alone does not prove negligence; the owner must show Kofi fell below the standard of care."),
   ("Liable, because a sealed design is a guarantee that the work will perform in every event.", False,
    "Professional services carry no implied guarantee of results unless the contract expressly gives one."),
   ("Not liable, because negligence claims can only be brought against the contractor who built the system.", False,
    "Designers can be sued for negligence in their own services; the question is whether they met the standard of care.")],
  """To win a negligence claim the plaintiff must show four things:

1. a **duty** owed by the engineer,
2. a **breach** of that duty: failing to meet the **standard of care**, the skill and care a reasonably prudent engineer would use under similar circumstances,
3. **causation**, and
4. **damages**.

Designing to the governing codes and accepted local practice is strong evidence that the standard of care was met. A storm far beyond the design event is a risk the design never claimed to cover, and engineers do not guarantee results unless the contract says so.""")

text_q(6, "ETH", "Contracts and contract law", 4,
  "After a project is finished and the engineer has been paid in full, the developer writes to the engineer promising a $5,000 bonus \"for the excellent work you did.\" The developer later refuses to pay. The promise is most likely unenforceable because:",
  [("The promise lacks a lawful purpose.", False, "Paying a bonus is perfectly lawful; lawful purpose is not the missing element."),
   ("The developer was not competent to make a contract.", False, "Nothing suggests the developer lacked legal capacity."),
   ("The promise was not notarized.", False, "Contracts do not need to be notarized to be enforceable."),
   ("There is no consideration: the engineer gives nothing new in return, and work already completed is past consideration.", True,
    "A promise made for something already done is a gift promise, not a bargain.")],
  """A valid contract needs:

- **offer and acceptance** (mutual agreement),
- **consideration**: each party gives something of value in exchange for the other's promise,
- **competent parties** (legal capacity), and
- a **lawful purpose**.

Here the engineer's work was finished and paid for before the promise was made. Past performance cannot be consideration for a new promise, so the bonus promise is an unenforceable gift promise even though it is in writing.""")

# =====================================================================
# Engineering economics
# =====================================================================

i7, n7, base7, G7 = 0.06, 10, 8000, 600
AG7 = 1 / i7 - n7 / ((1 + i7) ** n7 - 1)
A7 = base7 - G7 * AG7
q(7, "ECON", "Time value of money", 5,
  "A rental income is $8,000 at the end of year 1 and decreases by $600 each year after that, ending at year 10. At 6% interest, the equivalent uniform annual amount is most nearly:",
  (A7, f"(A/G, 6%, 10) = {AG7:.4f}; A = 8,000 − 600({AG7:.4f}) = ${A7:,.0f}."),
  [(base7 - G7 - G7 * AG7, "This starts the decrease in year 1 (base $7,400); in the standard gradient the first change comes at the end of year 2."),
   ((base7 + base7 - (n7 - 1) * G7) / 2, "This is the simple average of the first and last amounts ($8,000 and $2,600), which ignores the time value of money."),
   (base7 + G7 * AG7, "This adds the gradient; the income decreases, so the gradient series is subtracted.")],
  f"""Split the cash flow into a uniform base of $8,000 and a decreasing arithmetic gradient of $600 per year. Convert the gradient to an annual amount:

\\[(A/G,\\ 6\\%,\\ 10) = \\frac{{1}}{{i}} - \\frac{{n}}{{(1+i)^n - 1}} = \\frac{{1}}{{0.06}} - \\frac{{10}}{{1.06^{{10}} - 1}} = {AG7:.4f}\\]

\\[A = 8{{,}}000 - 600({AG7:.4f}) = \\${A7:,.0f}\\]

The gradient is zero in year 1, so the base amount is the year-1 cash flow.""",
  fmt=money)

P8, S8, n8, i8, OM8 = 90000, 15000, 6, 0.08, 6000
AP8 = i8 * (1 + i8) ** n8 / ((1 + i8) ** n8 - 1)
EUAC8 = (P8 - S8) * AP8 + S8 * i8 + OM8
q(8, "ECON", "Cost", 5,
  "A loader costs $90,000, has a 6-year life and a $15,000 salvage value, and costs $6,000 per year to operate and maintain. At 8% interest, its equivalent uniform annual cost of ownership and operation is most nearly:",
  (EUAC8, f"(A/P, 8%, 6) = {AP8:.5f}; EUAC = (90,000 − 15,000)({AP8:.5f}) + 15,000(0.08) + 6,000 = ${EUAC8:,.0f}."),
  [((P8 - S8) / n8 + OM8, "This uses straight-line depreciation, (P − S)/n, which leaves out the interest on the money tied up in the loader."),
   ((P8 - S8) * AP8 - S8 * i8 + OM8, "This subtracts the interest on the salvage value; the term S·i is added, because the salvage amount stays invested for the whole life."),
   (P8 * AP8 + OM8, "This leaves out the salvage value.")],
  f"""Capital recovery with salvage, plus the annual operating cost:

\\[(A/P,\\ 8\\%,\\ 6) = \\frac{{0.08(1.08)^6}}{{1.08^6 - 1}} = {AP8:.5f}\\]

\\[EUAC = (P - S)(A/P) + S\\,i + O\\&M = 75{{,}}000({AP8:.5f}) + 15{{,}}000(0.08) + 6{{,}}000 = \\${EUAC8:,.0f}\\]

The same result comes from \\(P(A/P) - S(A/F) + O\\&M\\).""",
  fmt=money)

pw9, prof9, cost9 = 0.30, 120000, 8000
EV9 = pw9 * prof9 - cost9
q(9, "ECON", "Uncertainty", 3,
  "A contractor estimates a 30% chance of winning a job that would earn a $120,000 profit. Preparing the bid costs $8,000, which is spent whether or not the bid wins. The expected value of submitting the bid is most nearly:",
  (EV9, f"EV = 0.30(120,000) − 8,000 = ${EV9:,.0f}."),
  [(pw9 * prof9 - (1 - pw9) * cost9, "This charges the bid cost only when the bid loses; it is spent in both outcomes."),
   (pw9 * (prof9 - cost9), "This charges the bid cost only when the bid wins."),
   (pw9 * prof9, "This leaves out the bid preparation cost.")],
  f"""Weight each outcome by its probability. The $8,000 is spent in both outcomes:

\\[EV = 0.30(\\$120{{,}}000 - \\$8{{,}}000) + 0.70(-\\$8{{,}}000) = 0.30(\\$120{{,}}000) - \\$8{{,}}000 = \\${EV9:,.0f}\\]""",
  fmt=money)

# =====================================================================
# Statics
# =====================================================================

F10, x10, y10 = 600, 1.5, 0.8
Fx10, Fy10 = F10 * 4 / 5, -F10 * 3 / 5
M10 = x10 * Fy10 - y10 * Fx10
s = 200  # px per m
Ax, Ay = 90, 250
Bx, By = Ax + x10 * s, Ay - y10 * s
FIGURES["px2-0010.svg"] = svg(
    580, 330,
    f'<polyline points="{Ax},{Ay} {Ax},{By} {Bx},{By}" class="o" style="stroke-width:4"/>',
    f'<circle cx="{Ax}" cy="{Ay}" r="4" fill="#111"/>', text(Ax + 14, Ay + 5, "A", "start"),
    f'<circle cx="{Bx}" cy="{By}" r="4" fill="#111"/>', text(Bx - 4, By - 12, "B", "end"),
    arrow(Bx, By, Bx + 100, By + 75, 2), text(Bx + 104, By + 98, "600 N", "start"),
    line(Bx + 40, By + 30, Bx + 80, By + 30, "thin"), line(Bx + 80, By + 30, Bx + 80, By + 60, "thin"),
    text(Bx + 60, By + 24, "4", cls="s"), text(Bx + 88, By + 50, "3", "start", "s"),
    hdim(Ay + 45, Ax, Bx, "1.5 m", below=True, ext=Ay + 6),
    vdim(Ax - 40, By, Ay, "0.8 m", side="left", ext=Ax - 6),
    left=40,
)
q(10, "STAT", "Equivalent force systems", 5,
  "The 600 N force shown acts at point B of the bracket, directed down and to the right with a 3:4 slope. When it is replaced by an equivalent force and couple at A, the magnitude of the couple is most nearly:",
  (abs(M10), f"Fx = 480 N →, Fy = 360 N ↓. M_A = −1.5(360) − 0.8(480) = {M10:.0f} N·m, so {abs(M10):.0f} N·m clockwise."),
  [(x10 * F10 * 3 / 5 - y10 * F10 * 4 / 5, "This gives the two component moments opposite senses; both components turn the bracket clockwise about A."),
   (x10 * F10 * 3 / 5, "This keeps only the moment of the vertical component and drops the 480 N horizontal component."),
   (F10 * math.hypot(x10, y10), "This multiplies the force by the straight-line distance AB, which is not perpendicular to the force.")],
  f"""Resolve the force using the 3-4-5 slope: \\(F_x = 600(4/5) = 480\\ \\text{{N}}\\) (to the right) and \\(F_y = 600(3/5) = 360\\ \\text{{N}}\\) (down). B is 1.5 m right of and 0.8 m above A.

Taking counterclockwise as positive:

\\[M_A = x F_y - y F_x = 1.5(-360) - 0.8(480) = -540 - 384 = {M10:.0f}\\ \\text{{N}}\\cdot\\text{{m}}\\]

The equivalent system at A is the 600 N force plus a couple of \\({abs(M10):.0f}\\ \\text{{N}}\\cdot\\text{{m}}\\) clockwise. The 360 N downward pull acts to the right of A and the 480 N pull acts above A, so both turn the bracket clockwise.""",
  unit="N·m", figure="px2-0010.svg")

A11a, x11a = 20 * 120, 10
A11b, x11b = 80 * 20, 20 + 40
xbar11 = (A11a * x11a + A11b * x11b) / (A11a + A11b)
ybar11 = (A11a * 60 + A11b * 10) / (A11a + A11b)
k = 2  # px per mm
ox, oy = 70, 290
FIGURES["px2-0011.svg"] = svg(
    360, 340,
    poly([(ox, oy), (ox + 100 * k, oy), (ox + 100 * k, oy - 20 * k), (ox + 20 * k, oy - 20 * k),
          (ox + 20 * k, oy - 120 * k), (ox, oy - 120 * k)], "#f3f6fb"),
    hdim(oy + 28, ox, ox + 100 * k, "100 mm", below=True, ext=oy + 4),
    hdim(oy - 120 * k - 14, ox, ox + 20 * k, "20 mm", ext=oy - 120 * k - 4),
    vdim(ox + 100 * k + 22, oy - 20 * k, oy, "20 mm", ext=ox + 100 * k + 4),
    vdim(ox - 22, oy - 120 * k, oy, "120 mm", side="left", ext=ox - 4),
    left=50,
)
q(11, "STAT", "Centroid of area", 3,
  "For the L-shaped area shown (both legs 20 mm thick), the distance from the left edge to the centroid is most nearly:",
  (xbar11, f"Vertical leg 20 × 120 = 2,400 mm² at x = 10; horizontal leg 80 × 20 = 1,600 mm² at x = 60. x̄ = (24,000 + 96,000)/4,000 = {xbar11:.1f} mm."),
  [((A11a * x11a + 100 * 20 * 50) / (A11a + 100 * 20), "This uses the full 100 mm width for the bottom leg, so the 20 mm × 20 mm corner is counted twice."),
   ((x11a + x11b) / 2, "This averages the two centroids without weighting them by area."),
   (ybar11, "This is the distance up from the bottom edge (ȳ), not from the left edge.")],
  f"""Split the area into two rectangles that do not overlap:

| Part | Area (mm²) | x (mm) | A·x (mm³) |
|---|---|---|---|
| vertical leg, 20 × 120 | 2,400 | 10 | 24,000 |
| bottom leg, 80 × 20 | 1,600 | 60 | 96,000 |
| total | 4,000 | | 120,000 |

\\[\\bar{{x}} = \\frac{{\\sum A x}}{{\\sum A}} = \\frac{{120{{,}}000}}{{4{{,}}000}} = {xbar11:.1f}\\ \\text{{mm}}\\]""",
  unit="mm", figure="px2-0011.svg")

W12, mu12, th12 = 100 * 9.81, 0.4, math.radians(30)
P12 = mu12 * W12 / (math.cos(th12) + mu12 * math.sin(th12))
q(12, "STAT", "Static friction", 5,
  "A 100 kg crate rests on a level floor (μs = 0.40). A rope pulls on it at 30° above the horizontal. The rope tension needed to start the crate sliding is most nearly:",
  (P12, f"P cos 30° = 0.40(981 − P sin 30°), so P = 392.4/(0.866 + 0.200) = {P12:.0f} N."),
  [(mu12 * W12, "This is μW, the force for a horizontal pull; the angled rope also lifts and has a smaller horizontal component."),
   (mu12 * W12 / math.cos(th12), "This uses the horizontal component of the pull but keeps N = W; the upward component reduces the normal force."),
   (mu12 * W12 / (math.cos(th12) - mu12 * math.sin(th12)), "This adds the vertical component to the normal force, as if the rope pushed down on the crate.")],
  f"""At impending motion, friction reaches \\(\\mu_s N\\). With W = 100(9.81) = 981 N:

\\[\\sum F_y = 0: \\quad N = 981 - P\\sin 30^\\circ\\]

\\[\\sum F_x = 0: \\quad P\\cos 30^\\circ = 0.40(981 - P\\sin 30^\\circ)\\]

\\[P = \\frac{{0.40(981)}}{{\\cos 30^\\circ + 0.40\\sin 30^\\circ}} = \\frac{{392.4}}{{0.866 + 0.200}} = {P12:.0f}\\ \\text{{N}}\\]

The upward pull reduces the normal force, so less tension is needed than for a horizontal pull.""",
  unit="N", fmt=lambda x: f"{x:.0f}")

P13 = 12
FBC = P13 / (3 / 5)
FAC = FBC * 4 / 5
m = 60  # px per m
Ax13, Ay13 = 90, 250
Bx13, By13 = Ax13, Ay13 - 3 * m
Cx13, Cy13 = Ax13 + 4 * m, Ay13
FIGURES["px2-0013.svg"] = svg(
    420, 300,
    hatch(Ax13 - 26, By13 - 20, 18, Ay13 - By13 + 40), line(Ax13 - 8, By13 - 20, Ax13 - 8, Ay13 + 20),
    line(Ax13, Ay13, Cx13, Cy13), line(Bx13, By13, Cx13, Cy13),
    line(Ax13 - 8, Ay13, Ax13, Ay13), line(Ax13 - 8, By13, Bx13, By13),
    *[f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="#111" stroke-width="1.6"/>'
      for x, y in [(Ax13, Ay13), (Bx13, By13), (Cx13, Cy13)]],
    text(Ax13 + 8, Ay13 + 22, "A", "start"), text(Bx13 + 12, By13 - 6, "B", "start"), text(Cx13 + 10, Cy13 + 20, "C", "start"),
    arrow(Cx13, Cy13 - 80, Cx13, Cy13 - 8, 2), text(Cx13 + 10, Cy13 - 52, "12 kN", "start"),
    hdim(Ay13 + 32, Ax13, Cx13, "4 m", below=True, ext=Ay13 + 8),
    vdim(Ax13 - 48, By13, Ay13, "3 m", side="left", ext=Ax13 - 30),
    left=50,
)
text_q(13, "STAT", "Frames and trusses", 4,
  "The two-member bracket shown is pinned to the wall at A and B and carries a 12 kN load at joint C. The force in member AC is:",
  [("16.0 kN (compression)", True, "From joint C: F_BC(3/5) = 12 gives F_BC = 20 kN; F_AC = 20(4/5) = 16 kN, pushing on joint C, so AC is in compression."),
   ("16.0 kN (tension)", False, "The magnitude is right, but AC pushes outward on joint C to balance the inward pull of BC; it is in compression."),
   ("20.0 kN (compression)", False, "20 kN is the tension in member BC, not the force in AC."),
   ("9.0 kN (compression)", False, "This uses 12(3/4), inverting the slope; the horizontal component of BC is 4/5 of its force.")],
  """Draw the free body of joint C. Member BC rises 3 m over 4 m (length 5 m), so its direction cosines are 3/5 (vertical) and 4/5 (horizontal).

\\[\\sum F_y = 0: \\quad F_{BC}\\left(\\tfrac{3}{5}\\right) = 12 \\quad\\Rightarrow\\quad F_{BC} = 20\\ \\text{kN (tension, pulling C toward B)}\\]

\\[\\sum F_x = 0: \\quad F_{AC} = F_{BC}\\left(\\tfrac{4}{5}\\right) = 16\\ \\text{kN}\\]

BC pulls C to the left, so AC must push C to the right: member AC is in **compression**.""",
  figure="px2-0013.svg")

# =====================================================================
# Dynamics
# =====================================================================

r14, al14, t14 = 0.25, 4.0, 1.5
w14 = al14 * t14
at14, an14 = al14 * r14, w14**2 * r14
q(14, "DYN", "Kinematics", 4,
  "A pulley with a radius of 0.25 m starts from rest and turns with a constant angular acceleration of 4.0 rad/s². At t = 1.5 s, the magnitude of the total acceleration of a point on its rim is most nearly:",
  (math.hypot(at14, an14), f"ω = 4(1.5) = 6 rad/s; a_t = αr = 1.0 m/s²; a_n = ω²r = 9.0 m/s²; a = √(1.0² + 9.0²) = {math.hypot(at14, an14):.2f} m/s²."),
  [(math.hypot(al14 * 2 * r14, w14**2 * 2 * r14), "This uses the 0.50 m diameter as the radius in both components."),
   (an14, "This is the normal component alone; the tangential component αr must be added as a vector."),
   (at14 + an14, "This adds the components as scalars; they are perpendicular, so combine them with the Pythagorean theorem.")],
  f"""With constant α starting from rest, \\(\\omega = \\alpha t = 4.0(1.5) = 6.0\\ \\text{{rad/s}}\\).

\\[a_t = \\alpha r = 4.0(0.25) = 1.0\\ \\text{{m/s}}^2, \\qquad a_n = \\omega^2 r = 6.0^2(0.25) = 9.0\\ \\text{{m/s}}^2\\]

The components are perpendicular:

\\[a = \\sqrt{{a_t^2 + a_n^2}} = \\sqrt{{1.0^2 + 9.0^2}} = {math.hypot(at14, an14):.2f}\\ \\text{{m/s}}^2\\]""",
  unit="m/s²")

m15, L15 = 8, 1.2
Ic15 = m15 * L15**2 / 12
d15 = L15 / 4
I15 = Ic15 + m15 * d15**2
q(15, "DYN", "Mass moments of inertia", 4,
  "A uniform slender rod has a mass of 8 kg and a length of 1.2 m. Its mass moment of inertia about an axis perpendicular to the rod, located 0.30 m from one end, is most nearly:",
  (I15, f"d = 0.60 − 0.30 = 0.30 m; I = mL²/12 + m d² = 8(1.2²)/12 + 8(0.30²) = 0.96 + 0.72 = {I15:.2f} kg·m²."),
  [(Ic15, "This is the centroidal value mL²/12; the axis is 0.30 m from the center, so add md²."),
   (m15 * d15**2, "This is only the parallel-axis term md²; the centroidal moment of inertia must be added to it."),
   (Ic15 - m15 * d15**2, "This subtracts md²; moving the axis away from the centroid always increases I.")],
  f"""The axis is 0.30 m from one end, so it is \\(d = 0.60 - 0.30 = 0.30\\ \\text{{m}}\\) from the center of the rod. Use the parallel-axis theorem:

\\[I_c = \\frac{{mL^2}}{{12}} = \\frac{{8(1.2)^2}}{{12}} = 0.96\\ \\text{{kg}}\\cdot\\text{{m}}^2\\]

\\[I = I_c + m d^2 = 0.96 + 8(0.30)^2 = 0.96 + 0.72 = {I15:.2f}\\ \\text{{kg}}\\cdot\\text{{m}}^2\\]""",
  unit="kg·m²")

# =====================================================================
# Mechanics of materials
# =====================================================================

T16, Do16, Di16 = 4e6, 80, 60
J16 = math.pi * (Do16**4 - Di16**4) / 32
tau16 = T16 * (Do16 / 2) / J16
Am16, t16 = math.pi * ((Do16 + Di16) / 4) ** 2, (Do16 - Di16) / 2
q(16, "MOM", "Stresses and strains", 5,
  "A hollow steel shaft has an outside diameter of 80 mm and an inside diameter of 60 mm. It transmits a torque of 4.0 kN·m. The maximum shear stress in the shaft is most nearly:",
  (tau16, f"J = π(80⁴ − 60⁴)/32 = {J16:,.0f} mm⁴; τ = Tc/J = 4.0 × 10⁶(40)/{J16:,.0f} = {tau16:.1f} MPa."),
  [(T16 * (Do16 / 2) / (math.pi * Do16**4 / 32), "This treats the shaft as solid; the hole reduces J, so the stress is higher."),
   (T16 * (Di16 / 2) / J16, "This uses the inside radius; that is the smallest shear stress, at the inner surface. The maximum is at the outside."),
   (T16 / (2 * Am16 * t16), "This uses the thin-walled tube formula T/(2A_m t), which is not accurate for a wall this thick (t = 10 mm on a 35 mm mean radius).")],
  f"""For a hollow circular shaft, the shear stress is greatest at the outside surface:

\\[J = \\frac{{\\pi(D_o^4 - D_i^4)}}{{32}} = \\frac{{\\pi(80^4 - 60^4)}}{{32}} = {J16:,.0f}\\ \\text{{mm}}^4\\]

\\[\\tau_{{max}} = \\frac{{T c}}{{J}} = \\frac{{(4.0 \\times 10^6\\ \\text{{N}}\\cdot\\text{{mm}})(40\\ \\text{{mm}})}}{{{J16:,.0f}\\ \\text{{mm}}^4}} = {tau16:.1f}\\ \\text{{MPa}}\\]""",
  unit="MPa")

E17, L1, A1, L2, A2, PB, PC = 70e3, 1200, 600, 800, 300, 30e3, 20e3
d1 = (PB + PC) * L1 / (A1 * E17)
d2 = PC * L2 / (A2 * E17)
xa, xb, xc, yc = 60, 300, 460, 90
FIGURES["px2-0017.svg"] = svg(
    600, 200,
    hatch(xa - 22, yc - 50, 18, 100), line(xa - 4, yc - 50, xa - 4, yc + 50),
    f'<rect x="{xa - 4}" y="{yc - 26}" width="{xb - xa + 4}" height="52" class="o" style="fill:#e4e4e4"/>',
    f'<rect x="{xb}" y="{yc - 15}" width="{xc - xb}" height="30" class="o" style="fill:#e4e4e4"/>',
    arrow(xb + 4, yc - 40, xb + 54, yc - 40, 2), line(xb + 4, yc - 40, xb + 4, yc - 26, "thin"),
    text(xb + 60, yc - 35, "30 kN", "start"),
    arrow(xc, yc, xc + 70, yc, 2), text(xc + 76, yc + 5, "20 kN", "start"),
    text(xa + 8, yc + 46, "A", "start"), text(xb + 8, yc + 46, "B", "start"), text(xc + 8, yc + 46, "C", "start"),
    text((xa + xb) / 2, yc + 5, "A = 600 mm²", cls="s"), text((xb + xc) / 2, yc + 34, "A = 300 mm²", cls="s"),
    hdim(yc + 80, xa - 4, xb, "1.2 m", below=False, ext=yc + 26),
    hdim(yc + 80, xb, xc, "0.8 m", below=False, ext=yc + 15),
)
q(17, "MOM", "Deformations", 5,
  "The aluminum bar shown (E = 70 GPa) is fixed at A. Segment AB is 1.2 m long with A = 600 mm², and segment BC is 0.8 m long with A = 300 mm². Axial loads of 30 kN at B and 20 kN at C both act to the right. The elongation of the bar is most nearly:",
  (d1 + d2, f"P_AB = 30 + 20 = 50 kN, P_BC = 20 kN. δ = 50,000(1,200)/(600 × 70,000) + 20,000(800)/(300 × 70,000) = {d1:.3f} + {d2:.3f} = {d1 + d2:.2f} mm."),
  [(d2, "This is the elongation of segment BC alone."),
   (PC * L1 / (A1 * E17) + d2, "This uses 20 kN in segment AB; AB carries both loads, 50 kN."),
   (PB * L1 / (A1 * E17) + d2, "This uses only the 30 kN applied at B for segment AB; the 20 kN at C also passes through AB.")],
  f"""Find the internal force in each segment from a cut and the free body to its right:

- BC: \\(P_{{BC}} = 20\\ \\text{{kN}}\\)
- AB: \\(P_{{AB}} = 30 + 20 = 50\\ \\text{{kN}}\\)

\\[\\delta = \\sum \\frac{{PL}}{{AE}} = \\frac{{50{{,}}000(1{{,}}200)}}{{600(70{{,}}000)}} + \\frac{{20{{,}}000(800)}}{{300(70{{,}}000)}} = {d1:.3f} + {d2:.3f} = {d1 + d2:.2f}\\ \\text{{mm}}\\]""",
  unit="mm", figure="px2-0017.svg")

P18, L18, b18, h18 = 8, 3, 120, 240
M18 = P18 * L18
I18 = b18 * h18**3 / 12
sig18 = M18 * 1e6 * (h18 / 2) / I18
q(18, "MOM", "Shear and moment diagrams", 4,
  "A 3 m cantilever with a rectangular cross section 120 mm wide and 240 mm deep carries an 8 kN load at its free end. The maximum bending stress is most nearly:",
  (sig18, f"M_max = 8(3) = 24 kN·m at the wall; S = bh²/6 = 120(240²)/6 = 1.152 × 10⁶ mm³; σ = 24 × 10⁶/1.152 × 10⁶ = {sig18:.1f} MPa."),
  [(M18 * 1e6 * (h18 / 2) / (b18 * h18**3 / 3), "This uses I = bh³/3, the moment of inertia about the base; bending is about the centroidal axis, bh³/12."),
   (P18 * L18**2 / 2 * 1e6 * (h18 / 2) / I18, "This treats the 8 kN point load as 8 kN/m spread over the span (M = wL²/2)."),
   (M18 * 1e6 * h18 / I18, "This takes c as the full depth; c is the distance from the neutral axis to the extreme fiber, h/2.")],
  f"""For a cantilever with an end load, the maximum moment is at the fixed support:

\\[M_{{max}} = PL = 8(3) = 24\\ \\text{{kN}}\\cdot\\text{{m}}\\]

\\[I = \\frac{{bh^3}}{{12}} = \\frac{{120(240)^3}}{{12}} = 1.382 \\times 10^8\\ \\text{{mm}}^4, \\qquad c = \\frac{{h}}{{2}} = 120\\ \\text{{mm}}\\]

\\[\\sigma = \\frac{{Mc}}{{I}} = \\frac{{24 \\times 10^6 (120)}}{{1.382 \\times 10^8}} = {sig18:.1f}\\ \\text{{MPa}}\\]""",
  unit="MPa")

# =====================================================================
# Materials
# =====================================================================

ret19 = {"No. 4": 20, "No. 8": 60, "No. 16": 90, "No. 30": 110, "No. 50": 120, "No. 100": 70, "Pan": 30}
tot19 = sum(ret19.values())
cum50 = sum(v for k, v in ret19.items() if k in ("No. 4", "No. 8", "No. 16", "No. 30", "No. 50"))
pass50 = 100 * (1 - cum50 / tot19)
q(19, "MATL", "Test methods and specifications", 3,
  "In a sieve analysis of a 500 g sand sample, the masses retained are: No. 4, 20 g; No. 8, 60 g; No. 16, 90 g; No. 30, 110 g; No. 50, 120 g; No. 100, 70 g; pan, 30 g. The percent passing the No. 50 sieve is most nearly:",
  (pass50, f"Cumulative retained through No. 50 = 20 + 60 + 90 + 110 + 120 = 400 g = 80%; percent passing = 100 − 80 = {pass50:.0f}%."),
  [(100 * ret19["Pan"] / tot19, "This is the pan only, the percent passing the No. 100 sieve."),
   (100 * (1 - ret19["No. 50"] / tot19), "This subtracts only the mass retained on the No. 50 sieve; everything retained on the coarser sieves is also not passing."),
   (100 * cum50 / tot19, "This is the cumulative percent retained, not the percent passing.")],
  """Percent passing a sieve is 100 minus the **cumulative** percent retained on that sieve and every coarser sieve:

\\[\\text{cumulative retained (No. 50)} = 20 + 60 + 90 + 110 + 120 = 400\\ \\text{g} = \\frac{400}{500} = 80\\%\\]

\\[\\text{percent passing No. 50} = 100 - 80 = 20\\%\\]

Check: what passes the No. 50 is what was caught on the No. 100 and in the pan, 70 + 30 = 100 g, or 20%.""",
  unit="%", fmt=lambda x: f"{x:.0f}")

Gmb, Gmm, Gsb, Ps = 2.41, 2.52, 2.68, 0.945
Va = 100 * (1 - Gmb / Gmm)
VMA = 100 - 100 * Gmb * Ps / Gsb
VFA = 100 * (VMA - Va) / VMA
VMA_noPs = 100 - 100 * Gmb / Gsb
q(20, "MATL", "Mix design of concrete and asphalt", 7,
  "A compacted asphalt specimen has a bulk specific gravity of 2.41 and a theoretical maximum specific gravity of 2.52. The aggregate is 94.5% of the mix by weight and has a bulk specific gravity of 2.68. The voids filled with asphalt (VFA) are most nearly:",
  (VFA, f"Va = 100(1 − 2.41/2.52) = {Va:.2f}%; VMA = 100 − 2.41(94.5)/2.68 = {VMA:.2f}%; VFA = ({VMA:.2f} − {Va:.2f})/{VMA:.2f} = {VFA:.1f}%."),
  [(VMA, "This is the VMA itself, the voids in the mineral aggregate; VFA is the share of the VMA filled with asphalt."),
   (100 * Va / VMA, "This is Va/VMA, the share of the VMA that is air; VFA is the remainder, (VMA − Va)/VMA."),
   (100 * (VMA_noPs - Va) / VMA_noPs, "This computes VMA without the 94.5% aggregate fraction (Ps), which underestimates VMA.")],
  f"""Three volumetric steps:

\\[V_a = 100\\left(1 - \\frac{{G_{{mb}}}}{{G_{{mm}}}}\\right) = 100\\left(1 - \\frac{{2.41}}{{2.52}}\\right) = {Va:.2f}\\%\\]

\\[VMA = 100 - \\frac{{G_{{mb}} P_s}}{{G_{{sb}}}} = 100 - \\frac{{2.41(94.5)}}{{2.68}} = {VMA:.2f}\\%\\]

\\[VFA = 100\\,\\frac{{VMA - V_a}}{{VMA}} = 100\\,\\frac{{{VMA:.2f} - {Va:.2f}}}{{{VMA:.2f}}} = {VFA:.1f}\\%\\]""",
  unit="%", fmt=lambda x: f"{x:.1f}")

# =====================================================================
# Fluid mechanics
# =====================================================================

d21, n21, L21, h21, mu21 = 0.060, 1200, 0.100, 0.0002, 0.08
w21 = n21 * 2 * math.pi / 60
V21 = w21 * d21 / 2
tau21 = mu21 * V21 / h21
F21 = tau21 * math.pi * d21 * L21
T21 = F21 * d21 / 2
q(21, "FLM", "Fluid properties", 6,
  "A 60 mm diameter shaft turns at 1,200 rpm in a sleeve bearing 100 mm long. The radial clearance of 0.20 mm is filled with oil (μ = 0.08 Pa·s). Assuming a linear velocity profile in the oil film, the torque needed to overcome viscous friction is most nearly:",
  (T21, f"V = ωr = 125.7(0.030) = {V21:.2f} m/s; τ = μV/h = {tau21:,.0f} Pa; F = τπdL = {F21:.1f} N; T = F(r) = {T21:.3f} N·m."),
  [(2 * T21, "This uses the diameter instead of the radius for the surface speed (V = ωd)."),
   (T21 * 60 / (2 * math.pi), "This uses 1,200 as if it were rad/s; convert rpm with 2π/60."),
   (F21, "This is the viscous drag force on the shaft; multiply by the radius to get the torque.")],
  f"""Surface speed of the shaft:

\\[\\omega = \\frac{{1{{,}}200(2\\pi)}}{{60}} = 125.7\\ \\text{{rad/s}}, \\qquad V = \\omega r = 125.7(0.030) = {V21:.2f}\\ \\text{{m/s}}\\]

Shear stress in the film and the drag force on the shaft surface:

\\[\\tau = \\mu \\frac{{V}}{{h}} = 0.08\\,\\frac{{{V21:.2f}}}{{0.0002}} = {tau21:,.0f}\\ \\text{{Pa}}, \\qquad F = \\tau(\\pi d L) = {tau21:,.0f}\\,\\pi(0.060)(0.100) = {F21:.1f}\\ \\text{{N}}\\]

\\[T = F r = {F21:.1f}(0.030) = {T21:.3f}\\ \\text{{N}}\\cdot\\text{{m}}\\]""",
  unit="N·m")

Q22, D22, L22, f22, g = 3.0, 1.0, 1500, 0.018, 32.2
V22 = Q22 / (math.pi / 4 * D22**2)
hf22 = f22 * L22 / D22 * V22**2 / (2 * g)
dp22 = hf22 * 62.4 / 144
q(22, "FLM", "Energy, impulse, and momentum of fluids", 5,
  "Water flows at 3.0 ft³/s through 1,500 ft of horizontal 12-in-diameter pipe with a Darcy friction factor of 0.018. The pressure drop caused by friction is most nearly:",
  (dp22, f"V = 3.0/0.7854 = {V22:.2f} ft/s; h_f = 0.018(1,500/1)({V22:.2f}²/64.4) = {hf22:.2f} ft; Δp = 62.4({hf22:.2f})/144 = {dp22:.2f} psi."),
  [(f22 * L22 / D22 * Q22**2 / (2 * g) * 62.4 / 144, "This puts the flow rate (3.0) in place of the velocity; first find V = Q/A."),
   (hf22, "This is the head loss in feet of water, not the pressure drop in psi; multiply by γ = 62.4 lb/ft³ and divide by 144."),
   (f22 * L22 / (12 * D22) * V22**2 / (2 * g) * 62.4 / 144, "This puts the diameter into L/D in inches (12) while L is in feet; use D = 1.0 ft.")],
  f"""Velocity in the pipe:

\\[V = \\frac{{Q}}{{A}} = \\frac{{3.0}}{{\\pi(1.0)^2/4}} = {V22:.2f}\\ \\text{{ft/s}}\\]

Darcy-Weisbach head loss:

\\[h_f = f\\frac{{L}}{{D}}\\frac{{V^2}}{{2g}} = 0.018\\left(\\frac{{1{{,}}500}}{{1.0}}\\right)\\frac{{{V22:.2f}^2}}{{2(32.2)}} = {hf22:.2f}\\ \\text{{ft}}\\]

In a horizontal pipe of constant diameter the friction loss appears as a pressure drop:

\\[\\Delta p = \\gamma h_f = \\frac{{62.4({hf22:.2f})}}{{144}} = {dp22:.2f}\\ \\text{{psi}}\\]""",
  unit="psi")

L23, W23, H23, draft23, Wb23 = 12, 5, 2.5, 1.5, 300
buoy23 = L23 * W23 * draft23 * 9.81
cargo23 = buoy23 - Wb23
q(23, "FLM", "Fluid statics", 4,
  "A rectangular barge is 12 m long, 5 m wide and 2.5 m deep, and it weighs 300 kN empty. Its draft (depth below the waterline) may not exceed 1.5 m in fresh water. The largest cargo load it can carry is most nearly:",
  (cargo23, f"Buoyancy at 1.5 m draft = 12(5)(1.5)(9.81) = {buoy23:.0f} kN; cargo = {buoy23:.0f} − 300 = {cargo23:.0f} kN."),
  [(L23 * W23 * (H23 - draft23) * 9.81 - Wb23, "This uses the 1.0 m freeboard (2.5 − 1.5) as the submerged depth."),
   (buoy23, "This is the total buoyant force; the barge's own 300 kN weight must come out of it."),
   (L23 * W23 * H23 * 9.81 - Wb23, "This submerges the full 2.5 m depth; the draft is limited to 1.5 m.")],
  f"""For a floating body, buoyancy equals total weight. The displaced volume at the maximum draft is \\(12(5)(1.5) = 90\\ \\text{{m}}^3\\):

\\[F_B = \\gamma V = 9.81(90) = {buoy23:.0f}\\ \\text{{kN}}\\]

\\[W_{{cargo}} = F_B - W_{{barge}} = {buoy23:.0f} - 300 = {cargo23:.0f}\\ \\text{{kN}}\\]""",
  unit="kN", fmt=lambda x: f"{x:,.0f}")

# =====================================================================
# Surveying
# =====================================================================

pts24 = [(100, 100), (520, 160), (460, 480), (140, 400)]
terms24 = [pts24[i][0] * pts24[(i + 1) % 4][1] - pts24[(i + 1) % 4][0] * pts24[i][1] for i in range(4)]
area24 = abs(sum(terms24)) / 2
q(24, "SURV", "Area computations", 4,
  "A lot has corners with these coordinates in feet (easting, northing): A (100, 100), B (520, 160), C (460, 480) and D (140, 400). By the coordinate method, its area is most nearly:",
  (area24, f"Σ(x_i y_(i+1) − x_(i+1) y_i) = −36,000 + 176,000 + 116,800 − 26,000 = 230,800; area = 230,800/2 = {area24:,.0f} ft²."),
  [(abs(sum(terms24[:3])) / 2, "This leaves out the closing term from D back to A."),
   (sum(abs(t) for t in terms24) / 2, "This adds the absolute value of each cross-product term; the signs must be kept."),
   (abs(sum(terms24)), "This leaves out the 1/2 in the coordinate (shoelace) formula.")],
  f"""Go around the lot in order and return to the first point:

\\[2A = \\sum (x_i y_{{i+1}} - x_{{i+1}} y_i)\\]

| Side | \\(x_i y_{{i+1}} - x_{{i+1}} y_i\\) |
|---|---|
| A→B | 100(160) − 520(100) = −36,000 |
| B→C | 520(480) − 460(160) = 176,000 |
| C→D | 460(400) − 140(480) = 116,800 |
| D→A | 140(100) − 100(400) = −26,000 |

\\[2A = 230{{,}}800 \\quad\\Rightarrow\\quad A = {area24:,.0f}\\ \\text{{ft}}^2\\ (\\approx {area24 / 43560:.2f}\\ \\text{{acres}})\\]""",
  unit="ft²", fmt=whole)

N1, E1, N2, E2 = 5240.00, 3180.00, 4912.00, 3626.00
dN, dE = N2 - N1, E2 - E1
brg25 = math.degrees(math.atan(abs(dE) / abs(dN)))
dist25 = math.hypot(dN, dE)
right25 = f"S {dms(brg25)} E, {dist25:.1f} ft"
text_q(25, "SURV", "Coordinate systems", 4,
  "Point 1 has coordinates N 5,240.00 ft, E 3,180.00 ft, and point 2 has N 4,912.00 ft, E 3,626.00 ft. The bearing and length of line 1–2 are:",
  [(f"N {dms(brg25)} E, {dist25:.1f} ft", False, "The northing decreases (ΔN = −328 ft), so the line runs south, not north."),
   (f"S {dms(90 - brg25)} E, {dist25:.1f} ft", False, "This takes the arctangent of ΔN/ΔE; the bearing angle is measured from the north–south line, tan β = |ΔE|/|ΔN|."),
   (f"S {dms(brg25)} E, {abs(dN) + abs(dE):.1f} ft", False, "The bearing is right, but the length adds |ΔN| + |ΔE|; the length is √(ΔN² + ΔE²)."),
   (right25, True, f"ΔN = −328, ΔE = +446: south and east; β = arctan(446/328) = {dms(brg25)}; L = √(328² + 446²) = {dist25:.1f} ft.")],
  f"""Compute the coordinate differences from point 1 to point 2:

\\[\\Delta N = 4{{,}}912.00 - 5{{,}}240.00 = -328.00\\ \\text{{ft}}, \\qquad \\Delta E = 3{{,}}626.00 - 3{{,}}180.00 = +446.00\\ \\text{{ft}}\\]

Negative ΔN and positive ΔE put the line in the SE quadrant.

\\[\\beta = \\arctan\\frac{{|\\Delta E|}}{{|\\Delta N|}} = \\arctan\\frac{{446}}{{328}} = {brg25:.2f}^\\circ = {dms(brg25)} \\quad\\Rightarrow\\quad \\text{{S }} {dms(brg25)} \\text{{ E}}\\]

\\[L = \\sqrt{{328^2 + 446^2}} = {dist25:.1f}\\ \\text{{ft}}\\]""")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "")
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
        print(f'{e["id"]}  {e["domain"]:4} {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:22]}  |  ' +
              "  ".join(c["text"][:14] for c in e["choices"]))
    assert max(letters.values()) <= 7 and min(letters.values()) >= 6, letters


if __name__ == "__main__":
    main()
