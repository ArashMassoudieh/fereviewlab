"""Build Practice Exam 1, part A (question_bank/px1_batch1.json): 25 mixed questions in
Mathematics, Ethics, Economics, Statics, Dynamics, Mechanics of Materials, Materials,
Fluid Mechanics and Surveying, plus their figures (static/figures/px/px1-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_px1a.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import WATER, arrow, hatch, line, poly, rect, surface, svg, text, vdim, hdim, fill

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "px"
OUT = ROOT / "question_bank" / "px1_batch1.json"
SET = "PX1"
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


def neg(x):
    return sig(x).replace("-", "−")


def _entry(num, domain, skill, score, stem, explanation, figure, passage):
    entry = {
        "id": f"{SET}-{num:04d}", "question_set": SET, "section": "FEC", "domain": domain, "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if passage:
        entry["passage"] = passage
    if figure:
        entry["figure"] = f"px/{figure}"
    return entry


def q(num, domain, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig, passage=""):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"{SET}-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, domain, skill, score, stem, explanation, figure, passage)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


def text_q(num, domain, skill, score, stem, choices, explanation, figure=None):
    entry = _entry(num, domain, skill, score, stem, explanation, figure, "")
    entry["choices"] = [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)]
    assert sum(c for _, c, _ in choices) == 1
    QUESTIONS.append(entry)


money = lambda x: f"${round(x, -1):,.0f}"
d = math.radians

# =====================================================================
# Mathematics
# =====================================================================

dist = abs(3 * 7 + 4 * 2 - 5) / 5
q(1, "MTH", "Analytic geometry", 3,
  "The perpendicular distance from the point (7, 2) to the line \\(3x + 4y - 5 = 0\\) is most nearly:",
  (dist, f"|3(7) + 4(2) − 5| / √(3² + 4²) = 24/5 = {dist:.2f}."),
  [((3 * 7 + 4 * 2 + 5) / 5, "This flips the sign of the constant term (+5 instead of −5)."),
   ((3 * 7 + 4 * 2) / 5, "This leaves out the constant term −5 of the line's equation."),
   (abs(3 * 7 + 4 * 2 - 5), "This is the numerator only; it still has to be divided by √(A² + B²) = 5.")],
  f"""For a line \\(Ax + By + C = 0\\) and a point \\((x_0, y_0)\\):

\\[d = \\frac{{|Ax_0 + By_0 + C|}}{{\\sqrt{{A^2 + B^2}}}} = \\frac{{|3(7) + 4(2) - 5|}}{{\\sqrt{{3^2 + 4^2}}}} = \\frac{{24}}{{5}} = {dist:.2f}\\]""",
  fmt=lambda x: f"{x:.2f}")

F = lambda x: x**3 - x**2 + x
area2 = F(3) - F(1)
q(2, "MTH", "Single-variable calculus", 3,
  "The area under the curve \\(y = 3x^2 - 2x + 1\\) between x = 1 and x = 3 (the curve stays above the x axis) is most nearly:",
  (area2, f"∫(3x² − 2x + 1)dx = x³ − x² + x; from 1 to 3: 21 − 1 = {area2:.0f}."),
  [(F(3), "This evaluates the antiderivative at the upper limit only and forgets to subtract its value at x = 1."),
   ((3**3 - 3**2) - (1 - 1), "This drops the constant term +1 of the integrand, so its antiderivative x is missing."),
   ((3 * 3**3 - 2 * 3**2 + 3) - (3 - 2 + 1), "This raises each power without dividing by the new exponent (3x³ − 2x² + x).")],
  f"""\\[A = \\int_1^3 (3x^2 - 2x + 1)\\,dx = \\Big[x^3 - x^2 + x\\Big]_1^3 = (27 - 9 + 3) - (1 - 1 + 1) = 21 - 1 = {area2:.0f}\\]""",
  fmt=lambda x: f"{x:.1f}")

A3, B3 = (5, -2, 1), (-1, 3, 4)
dot = sum(a * b for a, b in zip(A3, B3))
mA, mB = math.sqrt(sum(a * a for a in A3)), math.sqrt(sum(b * b for b in B3))
th3 = math.degrees(math.acos(dot / (mA * mB)))
q(3, "MTH", "Vector operations", 4,
  "The angle between the vectors \\(\\mathbf{A} = 5\\mathbf{i} - 2\\mathbf{j} + \\mathbf{k}\\) and \\(\\mathbf{B} = -\\mathbf{i} + 3\\mathbf{j} + 4\\mathbf{k}\\) is most nearly:",
  (th3, f"A·B = −5 − 6 + 4 = −7; |A| = √30, |B| = √26; cos θ = −7/27.93 = {dot / (mA * mB):.3f}, θ = {th3:.1f}°."),
  [(math.degrees(math.acos(abs(dot) / (mA * mB))), "This drops the minus sign of A·B; a negative dot product means the angle is greater than 90°."),
   (math.degrees(math.acos(15 / (mA * mB))), "This adds the products of the components as if all were positive (5 + 6 + 4 = 15)."),
   (math.degrees(math.acos(dot / (30 * 26))), "This divides by |A|²|B|² (30 × 26) instead of |A||B|; the magnitudes need square roots.")],
  f"""\\[\\mathbf{{A}}\\cdot\\mathbf{{B}} = (5)(-1) + (-2)(3) + (1)(4) = -7\\]

\\[|\\mathbf{{A}}| = \\sqrt{{25 + 4 + 1}} = \\sqrt{{30}} = {mA:.3f}, \\qquad |\\mathbf{{B}}| = \\sqrt{{1 + 9 + 16}} = \\sqrt{{26}} = {mB:.3f}\\]

\\[\\cos\\theta = \\frac{{\\mathbf{{A}}\\cdot\\mathbf{{B}}}}{{|\\mathbf{{A}}||\\mathbf{{B}}|}} = \\frac{{-7}}{{{mA * mB:.2f}}} = {dot / (mA * mB):.3f} \\quad\\Rightarrow\\quad \\theta = {th3:.1f}^\\circ\\]

A negative dot product always means an obtuse angle.""",
  fmt=lambda x: f"{x:.1f}°")

w4 = [18.2, 21.5, 19.8, 22.4, 20.1, 17.6]
n4 = len(w4)
mean4 = sum(w4) / n4
ss4 = sum((x - mean4) ** 2 for x in w4)
s4 = math.sqrt(ss4 / (n4 - 1))
q(4, "MTH", "Statistics", 2,
  "Six moisture-content tests on a borrow soil give 18.2, 21.5, 19.8, 22.4, 20.1 and 17.6 percent. The sample standard deviation is most nearly:",
  (s4, f"Mean = {mean4:.2f}%; Σ(x − x̄)² = {ss4:.2f}; s = √({ss4:.2f}/5) = {s4:.2f}%."),
  [(math.sqrt(ss4 / n4), "This divides by n = 6, which gives the population standard deviation; a sample uses n − 1."),
   (ss4 / (n4 - 1), "This is the sample variance; the standard deviation is its square root."),
   (s4 / math.sqrt(n4), "This is the standard error of the mean, s/√n, not the spread of the individual tests.")],
  f"""\\[\\bar{{x}} = \\frac{{119.6}}{{6}} = {mean4:.3f}\\%\\]

\\[\\sum (x_i - \\bar{{x}})^2 = {ss4:.2f}\\]

\\[s = \\sqrt{{\\frac{{\\sum (x_i - \\bar{{x}})^2}}{{n - 1}}}} = \\sqrt{{\\frac{{{ss4:.2f}}}{{5}}}} = {s4:.2f}\\%\\]

Use n − 1 for a sample (the six tests stand for the whole borrow area); n is for an entire population.""",
  unit="%", fmt=lambda x: f"{x:.2f}")

# =====================================================================
# Ethics and professional practice
# =====================================================================

text_q(5, "ETH", "Codes of ethics", 2,
  "Elena, a PE employed by a county, is asked to serve on the panel that will score proposals for a design contract. One of the proposing firms is owned by her brother, although Elena has no financial interest in it. What should she do?",
  [("Score the proposals objectively, since she has no financial interest in her brother's firm.", False,
    "A close family relationship is a conflict of interest even without money involved; objectivity alone doesn't cure the appearance of bias."),
   ("Score her brother's firm a little lower than she otherwise would, to offset any bias.", False,
    "Deliberately distorting the score is unfair to the firm and still hides the conflict from the county."),
   ("Resign from her county position before the selection begins.", False,
    "This goes far beyond what is required; disclosure and recusal fully address the conflict."),
   ("Disclose the relationship to the county and withdraw from scoring the proposals.", True,
    "Codes of ethics require engineers to disclose known or potential conflicts of interest and to avoid participating in decisions they could influence.")],
  """The NCEES Model Rules and the NSPE Code both require engineers to **disclose all known or potential conflicts of interest** to their employer or client, and a public employee should not take part in a decision involving a firm owned by a close relative.

A conflict exists whenever the relationship could reasonably be seen to influence the engineer's judgment; it does not require a financial stake. The usual remedy is disclosure followed by recusal, not resignation.""")

text_q(6, "ETH", "Licensure", 2,
  "Omar's PE license expired last month because he forgot to send in his renewal, although he has completed all of his continuing-education hours. A client asks him to seal a drainage report today. What may Omar do?",
  [("Seal the report, because state law gives every licensee an automatic grace period.", False,
    "Grace periods are not automatic and vary by state; practicing on an expired license is unlicensed practice."),
   ("Seal the report and date it before the expiration date.", False,
    "Back-dating a seal is a fraudulent act and a serious violation in itself."),
   ("Ask a licensed colleague who hasn't reviewed the work to seal it for him.", False,
    "A PE may seal only work done under his or her own responsible charge; sealing unreviewed work is plan stamping."),
   ("Not seal it, or offer the work as a PE, until his license has been renewed or reinstated.", True,
    "Only a currently licensed engineer may seal documents or practice engineering; completing CE hours doesn't renew the license.")],
  """A license authorizes practice only while it is current. After it lapses, the engineer may not:

- seal or sign engineering documents,
- offer or perform engineering services to the public, or
- hold himself out as a PE.

Omar must renew or reinstate his license under the state board's rules first. Completing continuing-education requirements is a condition of renewal, not a substitute for it.""")

# =====================================================================
# Engineering economics
# =====================================================================

F7, i7, n7 = 2_500_000, 0.04, 12
fp7 = (1 + i7) ** n7
A7 = F7 * i7 / (fp7 - 1)
q(7, "ECON", "Time value of money", 4,
  "A utility must accumulate $2,500,000 in 12 years to replace a filter plant. It will make equal deposits at the end of each year into an account earning 4% per year. The annual deposit is most nearly:",
  (A7, f"A = F(A/F, 4%, 12) = 2,500,000 × 0.04/(1.04¹² − 1) = 2,500,000 × 0.06655 = ${A7:,.0f}."),
  [(F7 * i7 * fp7 / (fp7 - 1), "This uses the capital recovery factor (A/P), which treats the $2,500,000 as a present amount."),
   (F7 / n7, "This divides by 12 and ignores the interest earned by the deposits."),
   (F7 / fp7 / n7, "This discounts the future amount to the present and then divides by 12, mixing a single payment with a series.")],
  f"""This is a sinking fund: a future amount F is reached with a uniform series A.

\\[(F/P, 4\\%, 12) = 1.04^{{12}} = {fp7:.4f}\\]

\\[(A/F, 4\\%, 12) = \\frac{{i}}{{(1 + i)^n - 1}} = \\frac{{0.04}}{{{fp7 - 1:.4f}}} = {i7 / (fp7 - 1):.5f}\\]

\\[A = 2{{,}}500{{,}}000({i7 / (fp7 - 1):.5f}) = \\${A7:,.0f}\\]""",
  fmt=money)

fixed8, own8, rent8 = 18_000, 25, 85
be8 = fixed8 / (rent8 - own8)
q(8, "ECON", "Cost", 3,
  "A contractor can buy a compactor for an annual ownership cost of $18,000 plus $25 per operating hour, or rent one for $85 per hour. The number of operating hours per year at which the two options cost the same is most nearly:",
  (be8, f"18,000 + 25h = 85h → h = 18,000/(85 − 25) = {be8:.0f} hours."),
  [(fixed8 / rent8, "This compares the ownership cost with the full rental rate and leaves out the $25/h operating cost of owning."),
   (fixed8 / own8, "This divides the fixed cost by the owner's operating cost only."),
   (fixed8 / (rent8 + own8), "This adds the two hourly rates; break-even uses their difference.")],
  f"""Set the annual costs equal at h hours per year:

\\[18{{,}}000 + 25h = 85h\\]

\\[h = \\frac{{18{{,}}000}}{{85 - 25}} = {be8:.0f}\\ \\text{{hours}}\\]

Above {be8:.0f} hours per year, buying is cheaper; below it, renting is.""",
  unit="hours", fmt=lambda x: f"{x:,.0f}")

I9, M9, B9, n9, i9 = 1_200_000, 30_000, 210_000, 20, 0.06
pa9 = ((1 + i9) ** n9 - 1) / (i9 * (1 + i9) ** n9)
PWB, PWM = B9 * pa9, M9 * pa9
bc9 = PWB / (I9 + PWM)
q(9, "ECON", "Analyses", 7,
  "A highway safety project costs $1,200,000 now and $30,000 per year to maintain. It is expected to save $210,000 per year in crash costs over a 20-year life, with no salvage value. At 6% interest, the conventional benefit–cost ratio is most nearly:",
  (bc9, f"(P/A, 6%, 20) = {pa9:.4f}; PW benefits = ${PWB:,.0f}; PW costs = 1,200,000 + ${PWM:,.0f}; B/C = {bc9:.2f}."),
  [((PWB - PWM) / I9, "This is the modified B/C ratio, which subtracts maintenance from the benefits; the conventional ratio puts it with the costs."),
   (PWB / I9, "This leaves the maintenance cost out entirely."),
   (B9 * n9 / (I9 + M9 * n9), "This adds 20 years of undiscounted cash flows and ignores the time value of money.")],
  f"""\\[(P/A, 6\\%, 20) = \\frac{{(1.06)^{{20}} - 1}}{{0.06(1.06)^{{20}}}} = {pa9:.4f}\\]

\\[PW_B = 210{{,}}000({pa9:.4f}) = \\${PWB:,.0f}\\]

\\[PW_C = 1{{,}}200{{,}}000 + 30{{,}}000({pa9:.4f}) = \\${I9 + PWM:,.0f}\\]

\\[B/C = \\frac{{{PWB:,.0f}}}{{{I9 + PWM:,.0f}}} = {bc9:.2f}\\]

Since B/C > 1, the project is justified. (The modified ratio, (B − M)/I = {(PWB - PWM) / I9:.2f}, leads to the same decision.)""",
  fmt=lambda x: f"{x:.2f}")

# =====================================================================
# Statics
# =====================================================================

forces10 = [(600, 30), (400, 135), (300, 250)]
Rx = sum(f * math.cos(d(a)) for f, a in forces10)
Ry = sum(f * math.sin(d(a)) for f, a in forces10)
R10 = math.hypot(Rx, Ry)
q(10, "STAT", "Resultants of force systems", 4,
  "Three forces act at a point: 600 N at 30°, 400 N at 135° and 300 N at 250°, each angle measured counterclockwise from the +x axis. The magnitude of the resultant is most nearly:",
  (R10, f"Rx = {Rx:.1f} N, Ry = {Ry:.1f} N; R = √(Rx² + Ry²) = {R10:.0f} N."),
  [(sum(f for f, _ in forces10), "This adds the magnitudes as if all three forces pointed the same way."),
   (abs(Rx) + abs(Ry), "This adds Rx and Ry arithmetically; the components combine as perpendicular vectors."),
   (Rx, "This reports only the x component of the resultant.")],
  f"""Resolve each force into components (\\(F\\cos\\theta\\), \\(F\\sin\\theta\\)):

| Force | x (N) | y (N) |
|---|---|---|
| 600 N at 30° | 519.6 | 300.0 |
| 400 N at 135° | −282.8 | 282.8 |
| 300 N at 250° | −102.6 | −281.9 |
| **Sum** | **{Rx:.1f}** | **{Ry:.1f}** |

\\[R = \\sqrt{{{Rx:.1f}^2 + {Ry:.1f}^2}} = {R10:.0f}\\ \\text{{N}}\\]""",
  unit="N")

L11, w11, P11, a11 = 10, 6, 15, 4
W11 = w11 * L11 / 2
RB11 = (W11 * 2 * L11 / 3 + P11 * a11) / L11
RA11 = W11 + P11 - RB11

S, X0, Y0 = 52, 40, 120
parts = [line(X0, Y0, X0 + L11 * S, Y0, "o"), line(X0, Y0 + 6, X0 + L11 * S, Y0 + 6, "o"),
         line(X0, Y0, X0, Y0 + 6, "o"), line(X0 + L11 * S, Y0, X0 + L11 * S, Y0 + 6, "o")]
# pin at A, roller at B
parts += [poly([(X0, Y0 + 6), (X0 - 11, Y0 + 24), (X0 + 11, Y0 + 24)], "#fff"), hatch(X0 - 16, Y0 + 24, 32, 7),
          line(X0 - 16, Y0 + 24, X0 + 16, Y0 + 24, "o")]
xb = X0 + L11 * S
parts += [poly([(xb, Y0 + 6), (xb - 11, Y0 + 20), (xb + 11, Y0 + 20)], "#fff"),
          f'<circle cx="{xb - 6}" cy="{Y0 + 24}" r="3.5" class="o" style="fill:#fff"/>',
          f'<circle cx="{xb + 6}" cy="{Y0 + 24}" r="3.5" class="o" style="fill:#fff"/>',
          hatch(xb - 16, Y0 + 28, 32, 7), line(xb - 16, Y0 + 28, xb + 16, Y0 + 28, "o")]
# triangular load
top = Y0 - 4 - 60
parts.append(line(X0, Y0 - 4, xb, top, "thin"))
for i in range(1, 11):
    x = X0 + i * S
    y = Y0 - 4 - 60 * i / 10
    if y < Y0 - 14:
        parts.append(arrow(x, y, x, Y0 - 2, 1.1))
parts.append(text(xb + 6, top + 4, "6 kN/m", "start"))
# point load
xp = X0 + a11 * S
parts += [arrow(xp, 22, xp, Y0 - 2, 2), text(xp - 6, 22, "15 kN", "end")]
parts += [text(X0, Y0 + 50, "A"), text(xb, Y0 + 50, "B"),
          hdim(Y0 + 70, X0, xp, "4 m", below=True), hdim(Y0 + 70, xp, xb, "6 m", below=True)]
FIGURES["px1-0011.svg"] = svg(L11 * S + 130, Y0 + 98, *parts)

q(11, "STAT", "Equilibrium of rigid bodies", 4,
  "The 10 m beam shown has a pin at A and a roller at B. It carries a distributed load that increases linearly from zero at A to 6 kN/m at B, and a 15 kN load 4 m from A. The vertical reaction at B is most nearly:",
  (RB11, f"Triangle resultant = ½(6)(10) = 30 kN at 2/3(10) = 6.67 m from A. ΣM_A = 0: 10R_B = 30(6.67) + 15(4) → R_B = {RB11:.1f} kN."),
  [(RA11, "This is the reaction at A; taking moments about B gives R_A, not R_B."),
   ((W11 * L11 / 2 + P11 * a11) / L11, "This places the triangular load's resultant at midspan; it acts at the centroid, two-thirds of the way toward the high end."),
   ((W11 * L11 / 3 + P11 * a11) / L11, "This places the resultant one-third of the span from A; the centroid is one-third from the high end, at B.")],
  f"""Replace the triangular load with its resultant:

\\[W = \\tfrac{{1}}{{2}}(6)(10) = 30\\ \\text{{kN}}, \\quad \\text{{acting at}}\\ \\tfrac{{2}}{{3}}(10) = 6.67\\ \\text{{m from A}}\\]

\\[\\sum M_A = 0: \\quad 10R_B - 30(6.67) - 15(4) = 0 \\quad\\Rightarrow\\quad R_B = \\frac{{200 + 60}}{{10}} = {RB11:.1f}\\ \\text{{kN}}\\]

Check: \\(R_A = 30 + 15 - {RB11:.0f} = {RA11:.0f}\\) kN.""",
  unit="kN", figure="px1-0011.svg")

# Parallel-chord truss: 6 panels × 3 m, depth 4 m, 20 kN at L1..L5
pan, dep, P12 = 3, 4, 20
R12 = 5 * P12 / 2
M_L3 = R12 * 9 - P12 * (6 + 3)
F12 = M_L3 / dep

S2, X2, Ytop = 42, 40, 40
Ybot = Ytop + dep * S2
parts = []
xs = [X2 + i * pan * S2 for i in range(7)]
parts += [line(xs[0], Ytop, xs[6], Ytop), line(xs[0], Ybot, xs[6], Ybot)]
for x in xs:
    parts.append(line(x, Ytop, x, Ybot))
for i in range(3):
    parts.append(line(xs[i], Ytop, xs[i + 1], Ybot))
for i in range(3, 6):
    parts.append(line(xs[i + 1], Ytop, xs[i], Ybot))
for i, x in enumerate(xs):
    parts.append(text(x, Ytop - 9, f"U{i}"))
    parts.append(text(x - 22 if i == 0 else x + 22 if i == 6 else x + 6, Ybot + 18, f"L{i}", "end" if i == 0 else "start", "s"))
for i in range(1, 6):
    parts += [arrow(xs[i], Ybot + 4, xs[i], Ybot + 40, 1.6), text(xs[i], Ybot + 55, "20 kN", "middle", "s")]
# supports
parts += [poly([(xs[0], Ybot), (xs[0] - 11, Ybot + 18), (xs[0] + 11, Ybot + 18)], "#fff"), hatch(xs[0] - 16, Ybot + 18, 32, 7)]
parts += [poly([(xs[6], Ybot), (xs[6] - 11, Ybot + 14), (xs[6] + 11, Ybot + 14)], "#fff"),
          f'<circle cx="{xs[6] - 6}" cy="{Ybot + 18}" r="3.5" class="o" style="fill:#fff"/>',
          f'<circle cx="{xs[6] + 6}" cy="{Ybot + 18}" r="3.5" class="o" style="fill:#fff"/>',
          hatch(xs[6] - 16, Ybot + 22, 32, 7)]
parts += [vdim(xs[6] + 34, Ytop, Ybot, "4 m"), hdim(Ybot + 80, xs[0], xs[6], "6 panels at 3 m = 18 m", below=False)]
FIGURES["px1-0012.svg"] = svg(xs[6] + 80, Ybot + 92, *parts)

q(12, "STAT", "Frames and trusses", 7,
  "The truss shown has six 3 m panels, a depth of 4 m, and a 20 kN load at each interior bottom joint. Using the method of sections, the magnitude of the force in top chord member U2U3 is most nearly:",
  (F12, f"R = 50 kN. Cut U2U3, U2L3 and L2L3 and take moments about L3: 4F = 50(9) − 20(6) − 20(3) = 270 → F = {F12:.1f} kN (compression)."),
  [(M_L3 / 5, "This divides by the 5 m length of a diagonal; the lever arm of a chord force about L3 is the 4 m truss depth."),
   ((R12 * 6 - P12 * 3) / dep, "This takes moments about L2; the moment center must be L3, where the other two cut members (U2L3 and L2L3) meet."),
   (M_L3 / pan, "This divides by the 3 m panel length instead of the 4 m depth.")],
  f"""By symmetry each reaction is \\(R = 5(20)/2 = 50\\) kN.

Pass a section through panel 3, cutting U2U3, the diagonal U2L3 and L2L3. Two of the three (U2L3 and L2L3) meet at L3, so take moments about L3 for the left part:

\\[\\sum M_{{L3}} = 0: \\quad 50(9) - 20(6) - 20(3) - F_{{U2U3}}(4) = 0\\]

\\[F_{{U2U3}} = \\frac{{450 - 180}}{{4}} = {F12:.1f}\\ \\text{{kN}}\\]

The top chord is in **compression**, as expected for a simply supported truss under gravity load.""",
  unit="kN", figure="px1-0012.svg")

bf, tf, tw, hw = 300, 20, 20, 260
Ifl = bf * tf**3 / 12
dfl = hw / 2 + tf / 2
Iw = tw * hw**3 / 12
I13 = 2 * (Ifl + bf * tf * dfl**2) + Iw
q(13, "STAT", "Area moments of inertia", 5,
  "A built-up I-section has two 300 mm × 20 mm flanges welded to a 260 mm × 20 mm web, for a total depth of 300 mm. Its moment of inertia about the horizontal centroidal axis is most nearly:",
  (I13, f"Each flange: 300(20)³/12 + 6,000(140)² = 117.8 × 10⁶; web: 20(260)³/12 = 29.3 × 10⁶; I = {I13 / 1e6:.0f} × 10⁶ mm⁴."),
  [(2 * Ifl + Iw, "This leaves out the parallel-axis term Ad² for the flanges, which is most of the total."),
   (2 * (Ifl + bf * tf * dfl**2), "This includes the flanges but leaves out the web."),
   (2 * (Ifl + bf * tf * 150**2) + Iw, "This measures the flange distance to the outer face (150 mm); d goes to each flange's own centroid, 140 mm.")],
  f"""By symmetry the centroid is at mid-depth. Each flange centroid is \\(d = 130 + 10 = 140\\) mm from it.

\\[I_{{flange}} = \\frac{{300(20)^3}}{{12}} + (300)(20)(140)^2 = 0.2 \\times 10^6 + 117.6 \\times 10^6 = 117.8 \\times 10^6\\ \\text{{mm}}^4\\]

\\[I_{{web}} = \\frac{{20(260)^3}}{{12}} = 29.3 \\times 10^6\\ \\text{{mm}}^4\\]

\\[I = 2(117.8 \\times 10^6) + 29.3 \\times 10^6 = {I13 / 1e6:.0f} \\times 10^6\\ \\text{{mm}}^4\\]""",
  fmt=lambda x: f"{x / 1e6:.3g} × 10⁶ mm⁴")

# =====================================================================
# Dynamics
# =====================================================================

v14, a14, x14, g = 20, 35, 25, 9.81
vx, vy = v14 * math.cos(d(a14)), v14 * math.sin(d(a14))
t14 = x14 / vx
y14 = vy * t14 - g * t14**2 / 2
ts = x14 / vy
q(14, "DYN", "Kinematics", 4,
  "A ball is kicked from level ground at 20 m/s and 35° above the horizontal toward a wall 25 m away. Neglecting air resistance, the height at which the ball hits the wall is most nearly:",
  (y14, f"t = 25/(20 cos 35°) = {t14:.3f} s; y = (20 sin 35°)t − ½(9.81)t² = {y14:.2f} m."),
  [(vy**2 / (2 * g), "This is the maximum height of the flight; the ball reaches the wall after its peak."),
   (v14 * math.cos(d(a14)) * ts - g * ts**2 / 2, "This swaps sine and cosine, using the vertical velocity to cover the horizontal distance."),
   (vy * t14, "This leaves out gravity, so the ball rises in a straight line.")],
  f"""Horizontal motion has constant velocity; use it to find the time to reach the wall:

\\[v_x = 20\\cos 35^\\circ = {vx:.2f}\\ \\text{{m/s}}, \\qquad t = \\frac{{25}}{{{vx:.2f}}} = {t14:.3f}\\ \\text{{s}}\\]

Then the vertical position at that time:

\\[y = (20\\sin 35^\\circ)t - \\tfrac{{1}}{{2}}gt^2 = {vy:.2f}({t14:.3f}) - 4.905({t14:.3f})^2 = {y14:.2f}\\ \\text{{m}}\\]""",
  unit="m")

v15, th15, mu15 = 8, 20, 0.25
a15 = g * (math.sin(d(th15)) + mu15 * math.cos(d(th15)))
s15 = v15**2 / (2 * a15)
q(15, "DYN", "Force acceleration", 5,
  "A block is given an initial speed of 8 m/s up a 20° incline. The coefficient of kinetic friction is 0.25. The distance the block slides up the incline before it stops is most nearly:",
  (s15, f"Deceleration = g(sin 20° + 0.25 cos 20°) = {a15:.2f} m/s²; s = v²/2a = 64/{2 * a15:.2f} = {s15:.2f} m."),
  [(v15**2 / (2 * g * (math.sin(d(th15)) + mu15 * math.sin(d(th15)))), "This takes the normal force as mg sin θ; it is mg cos θ."),
   (v15**2 / (2 * g * math.sin(d(th15))), "This leaves out friction."),
   (v15**2 / (2 * g * (math.sin(d(th15)) - mu15 * math.cos(d(th15)))), "This has friction acting up the slope; while the block moves up, friction acts down the slope with gravity.")],
  f"""Moving up the incline, both the weight component and friction act down the slope:

\\[a = g(\\sin\\theta + \\mu_k\\cos\\theta) = 9.81(\\sin 20^\\circ + 0.25\\cos 20^\\circ) = 9.81(0.342 + 0.235) = {a15:.2f}\\ \\text{{m/s}}^2\\]

\\[0 = v_0^2 - 2as \\quad\\Rightarrow\\quad s = \\frac{{8^2}}{{2({a15:.2f})}} = {s15:.2f}\\ \\text{{m}}\\]""",
  unit="m")

# =====================================================================
# Mechanics of materials
# =====================================================================

L16, w16, P16, a16 = 24, 1.5, 12, 8
RA16 = (w16 * L16 * L16 / 2 + P16 * (L16 - a16)) / L16
x0 = a16 + (RA16 - w16 * a16 - P16) / w16
M16 = RA16 * x0 - w16 * x0**2 / 2 - P16 * (x0 - a16)
q(16, "MOM", "Shear and moment diagrams", 7,
  "A 24 ft simply supported beam carries a uniform load of 1.5 kips/ft over its full length and a 12 kip concentrated load 8 ft from the left support. The maximum bending moment is most nearly:",
  (M16, f"R_A = {RA16:.1f} kips; shear is zero at x = {x0:.2f} ft; M = {RA16:.0f}({x0:.2f}) − 0.75({x0:.2f})² − 12({x0 - a16:.2f}) = {M16:.0f} kip·ft."),
  [(w16 * L16**2 / 8, "This is the moment from the uniform load alone; the concentrated load is left out."),
   (w16 * L16**2 / 8 + P16 * a16 * (L16 - a16) / L16, "This adds the two separate maximum moments, but they occur at different points (midspan and under the load)."),
   (w16 * L16**2 / 8 + P16 * L16 / 4, "This treats the 12 kip load as if it were at midspan (PL/4).")],
  f"""Reactions (\\(\\sum M_B = 0\\)):

\\[R_A = \\frac{{1.5(24)(12) + 12(16)}}{{24}} = \\frac{{432 + 192}}{{24}} = {RA16:.1f}\\ \\text{{kips}}\\]

Shear: \\(V = 26 - 1.5x\\) up to the load, so \\(V = 14\\) kips just left of x = 8 ft and \\(14 - 12 = 2\\) kips just right of it. It reaches zero at

\\[x = 8 + \\frac{{2}}{{1.5}} = {x0:.2f}\\ \\text{{ft}}\\]

\\[M_{{max}} = 26({x0:.2f}) - \\frac{{1.5({x0:.2f})^2}}{{2}} - 12({x0:.2f} - 8) = {M16:.0f}\\ \\text{{kip·ft}}\\]

The maximum moment is where the shear changes sign, not under the load or at midspan.""",
  unit="kip·ft")

L17, gap17, al, E17, dT = 1500, 0.5, 23e-6, 70_000, 60
free17 = al * dT * L17
sig17 = E17 * (free17 - gap17) / L17

Wl, Y17 = 30, 30
bar_len = 380
parts = [hatch(0, Y17 - 20, Wl, 100), line(Wl, Y17 - 20, Wl, Y17 + 80),
         hatch(Wl + bar_len + 18, Y17 - 20, Wl, 100), line(Wl + bar_len + 18, Y17 - 20, Wl + bar_len + 18, Y17 + 80),
         rect(Wl, Y17 + 18, bar_len, 24, "#e4e4e4"),
         text(Wl + bar_len / 2, Y17 + 35, "aluminum bar", "middle", "s"),
         hdim(Y17 + 70, Wl, Wl + bar_len, "1.5 m", below=False),
         line(Wl + bar_len + 2, Y17 + 14, Wl + bar_len + 9, Y17 + 4, "dim"),
         text(Wl + bar_len - 2, Y17 + 4, "0.5 mm gap", "end", "s")]
FIGURES["px1-0017.svg"] = svg(Wl * 2 + bar_len + 18, Y17 + 85, *parts)

q(17, "MOM", "Stresses and strains", 5,
  "An aluminum bar (E = 70 GPa, α = 23 × 10⁻⁶ /°C) 1.5 m long is placed between two rigid walls with a 0.5 mm gap at one end, as shown. Its temperature then rises by 60°C. The compressive stress in the bar is most nearly:",
  (sig17, f"Free expansion = 23 × 10⁻⁶(60)(1,500) = {free17:.2f} mm; restrained = {free17:.2f} − 0.5 = {free17 - gap17:.2f} mm; σ = 70,000({free17 - gap17:.2f})/1,500 = {sig17:.1f} MPa."),
  [(E17 * free17 / L17, "This ignores the gap, as if the bar were fixed between the walls from the start."),
   (E17 * gap17 / L17, "This is the stress that would close the gap, not the stress left after it closes."),
   (E17 * (12e-6 * dT * L17 - gap17) / L17, "This uses the thermal coefficient of steel (12 × 10⁻⁶ /°C) instead of aluminum's.")],
  f"""The bar first expands freely until the 0.5 mm gap closes; only the rest of the expansion is prevented.

\\[\\delta_{{free}} = \\alpha\\,\\Delta T\\,L = (23 \\times 10^{{-6}})(60)(1{{,}}500) = {free17:.2f}\\ \\text{{mm}}\\]

\\[\\delta_{{restrained}} = {free17:.2f} - 0.5 = {free17 - gap17:.2f}\\ \\text{{mm}}\\]

\\[\\sigma = E\\frac{{\\delta_{{restrained}}}}{{L}} = 70{{,}}000\\left(\\frac{{{free17 - gap17:.2f}}}{{1{{,}}500}}\\right) = {sig17:.1f}\\ \\text{{MPa (compression)}}\\]""",
  unit="MPa")

sx, sy, txy = -40, 60, -25
c18 = (sx + sy) / 2
R18 = math.hypot((sx - sy) / 2, txy)
s2 = c18 - R18
q(18, "MOM", "Combined stresses, principal stresses, and Mohr's circle", 7,
  "A point in a plate is in plane stress with σx = 40 MPa (compression), σy = 60 MPa (tension) and τxy = −25 MPa. The minimum (most compressive) principal stress is most nearly:",
  (s2, f"Center = (−40 + 60)/2 = 10 MPa; R = √(50² + 25²) = {R18:.1f} MPa; σ₂ = 10 − {R18:.1f} = {s2:.1f} MPa."),
  [(c18 - math.hypot(sx - sy, txy), "This uses the full difference σx − σy (100 MPa) in the radius instead of half of it."),
   ((sx - sy) / 2 - R18, "This takes the center of Mohr's circle as (σx − σy)/2; the center is the average normal stress, (σx + σy)/2."),
   (-R18, "This reports the negative radius and forgets to add the center of the circle (10 MPa).")],
  f"""\\[\\sigma_{{avg}} = \\frac{{\\sigma_x + \\sigma_y}}{{2}} = \\frac{{-40 + 60}}{{2}} = 10\\ \\text{{MPa}}\\]

\\[R = \\sqrt{{\\left(\\frac{{\\sigma_x - \\sigma_y}}{{2}}\\right)^2 + \\tau_{{xy}}^2}} = \\sqrt{{(-50)^2 + (-25)^2}} = {R18:.1f}\\ \\text{{MPa}}\\]

\\[\\sigma_2 = \\sigma_{{avg}} - R = 10 - {R18:.1f} = {s2:.1f}\\ \\text{{MPa}}\\]

(The maximum principal stress is \\(\\sigma_1 = 10 + {R18:.1f} = {c18 + R18:.1f}\\) MPa.) Compression is negative, and the sign of τxy doesn't change the principal stresses.""",
  unit="MPa", fmt=neg)

# =====================================================================
# Materials
# =====================================================================

wc19, sacks19 = 0.42, 7.0
cement19 = sacks19 * 94
water19 = wc19 * cement19
gal19 = water19 / 8.34
q(19, "MATL", "Mix design of concrete and asphalt", 3,
  "A concrete mix is designed with 7.0 sacks of portland cement per cubic yard and a water–cement ratio of 0.42 by weight. The mixing water required per cubic yard is most nearly:",
  (gal19, f"Cement = 7.0(94) = {cement19:.0f} lb; water = 0.42({cement19:.0f}) = {water19:.0f} lb = {water19:.0f}/8.34 = {gal19:.1f} gal."),
  [(water19 / 62.4, "This converts the water's weight to cubic feet (÷ 62.4 lb/ft³), not gallons."),
   (wc19 * sacks19 * 100 / 8.34, "This takes a sack of cement as 100 lb; a U.S. sack of portland cement weighs 94 lb."),
   (cement19 / wc19 / 8.34, "This divides the cement by the w/c ratio instead of multiplying.")],
  f"""\\[\\text{{Cement}} = 7.0\\ \\text{{sacks}} \\times 94\\ \\text{{lb/sack}} = {cement19:.0f}\\ \\text{{lb}}\\]

\\[\\text{{Water}} = (w/c)(\\text{{cement}}) = 0.42({cement19:.0f}) = {water19:.0f}\\ \\text{{lb}}\\]

\\[\\frac{{{water19:.0f}\\ \\text{{lb}}}}{{8.34\\ \\text{{lb/gal}}}} = {gal19:.1f}\\ \\text{{gal}}\\]

This is the net mixing water for SSD aggregates; adjust it for the aggregates' actual moisture in the field.""",
  unit="gal")

P20, d20, L20, dl20 = 3000, 0.357, 1.400, 0.0042
A20 = math.pi * d20**2 / 4
E20 = (P20 / A20) / (dl20 / L20)
q(20, "MATL", "Physical and mechanical properties", 3,
  "In a tension test of an aluminum specimen with a 0.357 in diameter, a load of 3,000 lb produces an elongation of 0.0042 in over a 1.400 in gauge length, within the elastic range. The modulus of elasticity is most nearly:",
  (E20, f"σ = 3,000/0.1001 = {P20 / A20:,.0f} psi; ε = 0.0042/1.400 = 0.0030; E = σ/ε = {E20 / 1e6:.2f} × 10⁶ psi."),
  [((P20 / (math.pi * d20**2)) / (dl20 / L20), "This uses the diameter as the radius when computing the area (A = πd² instead of πd²/4)."),
   ((P20 / A20) / dl20, "This uses the elongation as the strain without dividing by the 1.400 in gauge length."),
   (P20 / dl20, "This is load divided by elongation, the specimen's stiffness in lb/in, not a material modulus.")],
  f"""\\[A = \\frac{{\\pi(0.357)^2}}{{4}} = 0.1001\\ \\text{{in}}^2, \\qquad \\sigma = \\frac{{3{{,}}000}}{{0.1001}} = {P20 / A20:,.0f}\\ \\text{{psi}}\\]

\\[\\varepsilon = \\frac{{0.0042}}{{1.400}} = 0.0030\\]

\\[E = \\frac{{\\sigma}}{{\\varepsilon}} = \\frac{{{P20 / A20:,.0f}}}{{0.0030}} = {E20 / 1e6:.2f} \\times 10^6\\ \\text{{psi}}\\]

That is the typical modulus of aluminum, about one-third that of steel.""",
  fmt=lambda x: f"{x / 1e6:.2f} × 10⁶ psi")

# =====================================================================
# Fluid mechanics
# =====================================================================

b21, L21, th21, top21, gam = 1.5, 2.5, 60, 2.0, 9.81
hc21 = top21 + L21 / 2 * math.sin(d(th21))
F21 = gam * hc21 * b21 * L21

ox, oy, Sc = 70, 40, 52
gx1, gy1 = ox + 60, oy + top21 * Sc
gx2 = gx1 + L21 * Sc * math.cos(d(th21))
gy2 = gy1 + L21 * Sc * math.sin(d(th21))
water = poly([(ox - 50, oy), (gx1 - top21 * Sc / math.tan(d(th21)), oy), (gx1, gy1), (gx2, gy2), (ox - 50, gy2)], WATER, "thin")
parts = [water,
         line(gx1 - top21 * Sc / math.tan(d(th21)), oy, gx1, gy1, "o"),
         f'<path d="M{gx2 - 34},{gy2} A34,34 0 0,1 {gx2 - 34 * math.cos(d(th21)):.1f},{gy2 - 34 * math.sin(d(th21)):.1f}" class="thin" style="fill:none"/>',
         f'<line x1="{gx1}" y1="{gy1}" x2="{gx2}" y2="{gy2}" stroke="#111" stroke-width="5"/>',
         surface(ox, oy),
         vdim(ox - 30, oy, gy1, "2 m", side="right"),
         line(ox - 36, gy1, gx1 - 4, gy1, "dash"),
         text((gx1 + gx2) / 2 + 16, (gy1 + gy2) / 2 + 2, "gate, 2.5 m", "start"),
         text((gx1 + gx2) / 2 + 16, (gy1 + gy2) / 2 + 20, "(1.5 m wide)", "start", "s"),
         line(gx2, gy2, gx2 + 60, gy2, "o"),
         text(gx2 - 50, gy2 - 10, "60°", "middle")]
FIGURES["px1-0021.svg"] = svg(gx2 + 160, gy2 + 50, *parts, left=60)

q(21, "FLM", "Fluid statics", 5,
  "A rectangular gate 1.5 m wide and 2.5 m long (measured along the slope) lies in a wall inclined at 60° to the horizontal, as shown. Its top edge is 2 m below the water surface. The resultant hydrostatic force on the gate is most nearly:",
  (F21, f"h_c = 2 + 1.25 sin 60° = {hc21:.3f} m; F = γh_cA = 9.81({hc21:.3f})(1.5 × 2.5) = {F21:.0f} kN."),
  [(gam * top21 * b21 * L21, "This uses the depth of the top edge instead of the depth of the gate's centroid."),
   (gam * (top21 + L21 / 2 * math.cos(d(th21))) * b21 * L21, "This uses cos 60° to find the centroid's extra depth; the vertical drop along a 60° slope is L sin 60°."),
   (gam * (top21 + L21 / 2) * b21 * L21, "This adds half the slope length (1.25 m) as if it were vertical depth.")],
  f"""The force on a plane surface is the pressure at its centroid times its area:

\\[h_c = 2 + \\frac{{2.5}}{{2}}\\sin 60^\\circ = 2 + 1.083 = {hc21:.3f}\\ \\text{{m}}\\]

\\[F = \\gamma h_c A = 9.81({hc21:.3f})(1.5 \\times 2.5) = {F21:.0f}\\ \\text{{kN}}\\]

Only vertical depth matters for pressure; the slope length enters through the area and, by its vertical projection, the centroid depth.""",
  unit="kN", figure="px1-0021.svg")

Q22, D1, D2, p1, dz = 0.03, 0.150, 0.075, 250, 1.5
V1 = Q22 / (math.pi * D1**2 / 4)
V2 = Q22 / (math.pi * D2**2 / 4)
dv = (V2**2 - V1**2) / 2  # kPa with rho = 1000 kg/m3 -> J/kg = kPa/ (1000/1000)
p2 = p1 - dv - gam * dz
q(22, "FLM", "Energy, impulse, and momentum of fluids", 7,
  "Water flows upward at 0.03 m³/s through a vertical pipe that contracts from 150 mm diameter at section 1 to 75 mm at section 2, which is 1.5 m higher. The pressure at section 1 is 250 kPa. Neglecting losses, the pressure at section 2 is most nearly:",
  (p2, f"V₁ = {V1:.2f} m/s, V₂ = {V2:.2f} m/s; p₂ = 250 − (V₂² − V₁²)/2 − 9.81(1.5) = 250 − {dv:.1f} − {gam * dz:.1f} = {p2:.0f} kPa."),
  [(p1 - dv, "This leaves out the 1.5 m rise in elevation."),
   (p1 - gam * dz, "This leaves out the change in velocity head through the contraction."),
   (p1 - dv + gam * dz, "This adds the elevation term; rising 1.5 m lowers the pressure.")],
  f"""\\[V_1 = \\frac{{0.03}}{{\\pi(0.150)^2/4}} = {V1:.2f}\\ \\text{{m/s}}, \\qquad V_2 = \\frac{{0.03}}{{\\pi(0.075)^2/4}} = {V2:.2f}\\ \\text{{m/s}}\\]

Bernoulli between 1 and 2 (multiply each head by γ to work in kPa; \\(\\rho = 1{{,}}000\\) kg/m³):

\\[p_2 = p_1 - \\frac{{\\rho(V_2^2 - V_1^2)}}{{2}} - \\gamma(z_2 - z_1) = 250 - \\frac{{{V2:.2f}^2 - {V1:.2f}^2}}{{2}} - 9.81(1.5)\\]

\\[p_2 = 250 - {dv:.1f} - {gam * dz:.1f} = {p2:.0f}\\ \\text{{kPa}}\\]""",
  unit="kPa")

C23, Dp, Do, dp23 = 0.62, 0.300, 0.150, 30_000
beta = Do / Dp
A0 = math.pi * Do**2 / 4
Q23 = C23 * A0 * math.sqrt(2 * dp23 / 1000)     # FE Handbook form: C already includes the approach velocity
q(23, "FLM", "Flow measurement", 5,
  "An orifice meter with a 150 mm diameter opening is installed in a 300 mm water pipe. The orifice coefficient C is 0.62, and the measured pressure difference across the orifice is 30 kPa. Using the FE Reference Handbook's orifice meter equation, the flow rate is most nearly:",
  (Q23, f"Q = CA₀√(2Δp/ρ) = 0.62(0.01767)√(2(30,000)/1,000) = 0.62(0.01767)(7.746) = {Q23:.4f} m³/s."),
  [(C23 * A0 * math.sqrt(2 * dp23 / 1000 / (1 - beta**4)), "This divides by 1 − β⁴ as well. The handbook's orifice coefficient C already includes the approach-velocity effect, so that correction is applied twice."),
   (C23 * A0 * math.sqrt(dp23 / 1000), "This leaves the 2 out of √(2Δp/ρ)."),
   (A0 * math.sqrt(2 * dp23 / 1000), "This leaves out the orifice coefficient, giving the ideal flow.")],
  rf"""The FE Reference Handbook writes the orifice meter as \(Q = C A_0 \sqrt{{2\Delta p/\rho}}\), where the orifice coefficient \(C\) already includes the approach-velocity (area ratio) effect. So no separate \(1/\sqrt{{1 - \beta^4}}\) factor is applied.

\[A_0 = \frac{{\pi(0.150)^2}}{{4}} = 0.01767\ \text{{m}}^2\]

\[Q = C A_0 \sqrt{{\frac{{2\Delta p}}{{\rho}}}} = 0.62(0.01767)\sqrt{{\frac{{2(30{{,}}000)}}{{1{{,}}000}}}} = 0.62(0.01767)(7.746) = {Q23:.4f}\ \text{{m}}^3/\text{{s}}\]""",
  unit="m³/s")

# =====================================================================
# Surveying
# =====================================================================

courses = [("AB", 412.36, 215.80), ("BC", -148.20, 390.55), ("CD", -390.04, -120.30), ("DA", 126.20, -486.29)]
lengths = [math.hypot(la, de) for _, la, de in courses]
P24 = sum(lengths)
elat = sum(la for _, la, _ in courses)
edep = sum(de for _, _, de in courses)
e24 = math.hypot(elat, edep)
rows = "\n".join(f"| {n} | {Lc:.2f} | {la:+.2f} | {de:+.2f} |" for (n, la, de), Lc in zip(courses, lengths))
passage24 = f"""| Course | Length (ft) | Latitude (ft) | Departure (ft) |
|---|---|---|---|
{rows}"""
q(24, "SURV", "Angles, distances, and trigonometry", 5,
  "The latitudes and departures of a closed four-sided traverse are given in the table. The relative precision of the traverse is most nearly:",
  (P24 / e24, f"ΣLat = {elat:+.2f} ft, ΣDep = {edep:+.2f} ft; linear misclosure = √(0.32² + 0.24²) = {e24:.2f} ft; precision = 1:({P24:,.1f}/{e24:.2f}) = 1:{round(P24 / e24, -1):,.0f}."),
  [(P24 / (abs(elat) + abs(edep)), "This adds the latitude and departure errors arithmetically; the linear misclosure is their vector sum."),
   (P24 / abs(elat), "This uses only the error in latitudes and ignores the departure error."),
   (P24 / abs(elat + edep), "This adds the signed errors (0.32 − 0.24 = 0.08 ft), so they partly cancel.")],
  f"""Add the latitudes and the departures; for a closed traverse each sum should be zero.

\\[\\sum \\text{{Lat}} = {elat:+.2f}\\ \\text{{ft}}, \\qquad \\sum \\text{{Dep}} = {edep:+.2f}\\ \\text{{ft}}\\]

\\[\\text{{Linear misclosure}} = \\sqrt{{(0.32)^2 + (-0.24)^2}} = {e24:.2f}\\ \\text{{ft}}\\]

\\[\\text{{Perimeter}} = {P24:,.2f}\\ \\text{{ft}}, \\qquad \\text{{precision}} = \\frac{{{e24:.2f}}}{{{P24:,.2f}}} = \\frac{{1}}{{{P24 / e24:,.0f}}} \\approx 1:{round(P24 / e24, -1):,.0f}\\]""",
  fmt=lambda x: f"1:{round(x, -1):,.0f}", passage=passage24)

BM25 = 104.215
bs = [1.842, 2.105, 0.774]
fs = [0.937, 3.418, 2.651]
elevB = BM25 + sum(bs) - sum(fs)
tp2 = BM25 + bs[0] - fs[0] + bs[1] - fs[1]
q(25, "SURV", "Leveling", 3,
  "A level run starts at benchmark A (elevation 104.215 m). Setup 1: backsight 1.842 m on A, foresight 0.937 m on TP1. Setup 2: backsight 2.105 m on TP1, foresight 3.418 m on TP2. Setup 3: backsight 0.774 m on TP2, foresight 2.651 m on point B. The elevation of B is most nearly:",
  (elevB, f"Elev B = 104.215 + ΣBS − ΣFS = 104.215 + 4.721 − 7.006 = {elevB:.3f} m."),
  [(BM25 - sum(bs) + sum(fs), "This subtracts the backsights and adds the foresights; a backsight is added to get the height of instrument."),
   (BM25 + bs[0] + bs[2] - fs[0] - fs[2], "This leaves out setup 2 (the TP1 to TP2 readings)."),
   (tp2 + bs[2], "This is the height of instrument at setup 3; the foresight to B still has to be subtracted.")],
  f"""For each setup, HI = elevation + BS, and the next elevation = HI − FS. Over the whole run:

\\[\\text{{Elev}}_B = \\text{{Elev}}_A + \\sum BS - \\sum FS\\]

\\[\\sum BS = 1.842 + 2.105 + 0.774 = 4.721\\ \\text{{m}}, \\qquad \\sum FS = 0.937 + 3.418 + 2.651 = 7.006\\ \\text{{m}}\\]

\\[\\text{{Elev}}_B = 104.215 + 4.721 - 7.006 = {elevB:.3f}\\ \\text{{m}}\\]

Check by setups: TP1 = 105.120, TP2 = 103.807, B = {elevB:.3f} m.""",
  unit="m", fmt=lambda x: f"{x:.3f}")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "")
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 25, len(QUESTIONS)
    assert [e["id"] for e in QUESTIONS] == [f"{SET}-{i:04d}" for i in range(1, 26)]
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
        print(f'{e["id"]}  {e["domain"]:4} d={e["difficulty_score"]}  {right["label"]}: {right["text"][:22]:22}  |  ' +
              "  ".join(c["text"][:16] for c in e["choices"]))
    assert max(letters.values()) <= 7 and min(letters.values()) >= 6, letters


if __name__ == "__main__":
    main()
