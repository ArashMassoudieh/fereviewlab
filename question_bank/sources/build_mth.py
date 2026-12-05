"""Build the Mathematics and Statistics question bank (question_bank/mth_batch1.json)
and its diagrams (static/figures/mth/mth-*.svg).

As in build_flm.py: every answer is computed from the given data, each wrong
choice is the result of a specific, common mistake (named in its rationale),
and numeric choices are listed in increasing order.

    python question_bank/sources/build_mth.py
"""

import json
import math
from pathlib import Path

from svg import WATER, arrow, hatch, hdim, line, path, poly, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "mth"
OUT = ROOT / "question_bank" / "mth_batch1.json"

QUESTIONS = []
FIGURES = {}
SHADE = "#dce8f6"


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}".replace("-", "−")
    return f"{value:.{digits}f}".replace("-", "−")


def _entry(num, skill, score, stem, explanation, figure):
    entry = {
        "id": f"MTH-{num:04d}", "section": "FEC", "domain": "MTH", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"mth/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    """`correct` is (value, rationale); `wrong` is a list of (value, rationale)."""
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"MTH-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


def text_q(num, skill, score, stem, choices, explanation, figure=None):
    """Word choices in display order: [(text, correct, rationale)]."""
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)]
    QUESTIONS.append(entry)


def axes(x0, y0, w, h, xlabel="x", ylabel="y", xticks=(), yticks=()):
    parts = [arrow(x0 - 8, y0, x0 + w + 14, y0, 1.2), arrow(x0, y0 + 8, x0, y0 - h - 14, 1.2),
             text(x0 + w + 20, y0 + 5, xlabel, "start", "i"), text(x0, y0 - h - 20, ylabel, "middle", "i")]
    for px, lab in xticks:
        parts += [line(px, y0, px, y0 + 5, "thin"), text(px, y0 + 19, lab, cls="s")]
    for py, lab in yticks:
        parts += [line(x0 - 5, py, x0, py, "thin"), text(x0 - 9, py + 4, lab, "end", "s")]
    return "\n".join(parts)


def polyline(points, cls="o"):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" class="{cls}"/>'


def phi(z):
    """Standard normal cumulative probability."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


# =====================================================================
# Analytic geometry (with algebra and trigonometry)
# =====================================================================

# 1. Perpendicular line through a point
m_given = -3 / 4
m_perp = 4 / 3
b1 = 3 - m_perp * 2
q(1, "Analytic geometry", 2,
  "A line passes through the point (2, 3) and is perpendicular to the line \\(3x + 4y = 12\\). Its y-intercept is most nearly:",
  (b1, "The given slope is −3/4, so the perpendicular slope is 4/3; b = 3 − (4/3)(2) = 1/3."),
  [(3 - m_given * 2, "This uses the given line's slope (−3/4), which gives a parallel line."),
   (3 + m_perp * 2, "This uses −4/3. The perpendicular slope is the negative reciprocal of −3/4, which is +4/3."),
   (3 - (3 / 4) * 2, "This uses +3/4, changing the sign but not taking the reciprocal.")],
  f"""**Slope of the given line:** \\(4y = -3x + 12\\), so \\(m_1 = -3/4\\).

**Perpendicular slope:** the negative reciprocal, \\(m_2 = -1/m_1 = 4/3\\) (check: \\(m_1 m_2 = -1\\)).

**Intercept:** \\(y = mx + b\\) through (2, 3): \\(3 = \\tfrac{{4}}{{3}}(2) + b\\), so \\(b = 3 - \\tfrac{{8}}{{3}} = \\tfrac{{1}}{{3}} = {b1:.3f}\\).

The line is \\(y = \\tfrac{{4}}{{3}}x + \\tfrac{{1}}{{3}}\\).""")

# 2. Circle from its general equation
r2 = math.sqrt(11 + 9 + 16)
q(2, "Analytic geometry", 3,
  "The radius of the circle \\(x^2 + y^2 - 6x + 8y - 11 = 0\\) is most nearly:",
  (r2, "Completing the square: (x − 3)² + (y + 4)² = 11 + 9 + 16 = 36, so r = 6."),
  [(math.sqrt(11), "This takes the square root of the constant (11) without completing the square."),
   (math.sqrt(9 + 16), "This adds the completing-the-square terms but leaves out the constant 11."),
   (36.0, "This is r², not r.")],
  f"""**Complete the square** in x and y:

\\[(x^2 - 6x + 9) + (y^2 + 8y + 16) = 11 + 9 + 16\\]

\\[(x - 3)^2 + (y + 4)^2 = 36\\]

This is \\((x - h)^2 + (y - k)^2 = r^2\\) with center (3, −4) and \\(r = \\sqrt{{36}} = 6\\).""",
  fmt=lambda x: f"{x:.2f}")

# 3. Law of cosines (traverse leg)
a3, b3, C3 = 120.0, 85.0, 64.0
c3 = math.sqrt(a3**2 + b3**2 - 2 * a3 * b3 * math.cos(math.radians(C3)))
FIGURES["mth-triangle.svg"] = svg(
    420, 270,
    poly([(60, 230), (340, 230), (147, 52)], "#f6f6f6", "o"),
    path("M100,230 A40,40 0 0,0 77.5,194", "thin"), text(106, 216, "64°", "start"),
    text(200, 254, "120 m"), text(92, 140, "85 m", "end"), text(256, 136, "c = ?", "start", "i"),
    text(50, 246, "A", "end"), text(350, 246, "B", "start"), text(147, 40, "C"),
)
# Note: the 85-m side runs from A at 64° to the 120-m side.
q(3, "Analytic geometry", 4,
  "In the triangle shown, two sides measure 120 m and 85 m, and the angle between them is 64°. The length of the third side is most nearly:",
  (c3, "c² = 120² + 85² − 2(120)(85) cos 64° = 12,682, so c = 113 m."),
  [(math.sqrt(a3**2 + b3**2 - 2 * a3 * b3 * math.cos(C3)), "This evaluates cos 64 with the calculator in radian mode."),
   (math.sqrt(a3**2 + b3**2), "This uses the Pythagorean theorem, which applies only to a 90° angle."),
   (math.sqrt(a3**2 + b3**2 + 2 * a3 * b3 * math.cos(math.radians(C3))), "This adds the 2ab cos C term instead of subtracting it.")],
  f"""Two sides and the included angle are known, so use the **law of cosines**:

\\[c^2 = a^2 + b^2 - 2ab\\cos C = 120^2 + 85^2 - 2(120)(85)\\cos 64°\\]

\\[c^2 = 14{{,}}400 + 7{{,}}225 - 8{{,}}943 = {c3**2:,.0f}\\]

\\[c = {c3:.1f}\\ \\text{{m}}\\]

Check the calculator is in **degree** mode. For two angles and a side, use the law of sines instead.""",
  unit="m", figure="mth-triangle.svg")

# 4. Volume of a conical stockpile
d4, h4 = 30.0, 8.0
V4 = math.pi * (d4 / 2) ** 2 * h4 / 3
q(4, "Analytic geometry", 2,
  "A conical stockpile of gravel is 30 m in diameter at the base and 8 m high. Its volume is most nearly:",
  (V4, "V = πr²h/3 = π(15)²(8)/3 = 1,885 m³."),
  [(math.pi * (d4 / 2) ** 2 * h4 / 2, "This uses ½ instead of ⅓."),
   (math.pi * (d4 / 2) ** 2 * h4, "This is the volume of a cylinder; a cone is one-third of it."),
   (math.pi * d4 ** 2 * h4 / 3, "This uses the diameter (30 m) in place of the radius.")],
  f"""**Cone:** \\(V = \\dfrac{{\\pi r^2 h}}{{3}}\\), with \\(r = 30/2 = 15\\ \\text{{m}}\\):

\\[V = \\frac{{\\pi(15)^2(8)}}{{3}} = {V4:,.0f}\\ \\text{{m}}^3\\]

The Handbook's mensuration tables list the cone, sphere, and other solids.""",
  unit="m³")

# 5. Solving an exponential equation
t5 = math.log(4) / 0.2
q(5, "Analytic geometry", 3,
  "A concentration decays as \\(C = C_0 e^{-0.2t}\\), with t in hours. The time for C to fall to 25% of \\(C_0\\) is most nearly:",
  (t5, "e^(−0.2t) = 0.25, so t = −ln 0.25/0.2 = ln 4/0.2 = 6.93 h."),
  [(math.log10(4) / 0.2, "This uses log₁₀ instead of the natural log."),
   (0.75 / 0.2, "This treats the decay as linear: 75% lost at 0.2 per hour."),
   (1 / (0.2 * 0.25), "This divides 1 by the product of the rate and the fraction, which has no basis.")],
  f"""Divide by \\(C_0\\) and take the **natural log** of both sides:

\\[e^{{-0.2t}} = 0.25 \\quad\\Rightarrow\\quad -0.2t = \\ln 0.25 = -1.386\\]

\\[t = \\frac{{1.386}}{{0.2}} = {t5:.2f}\\ \\text{{h}}\\]

Since 25% is two half-lives, a check: the half-life is \\(\\ln 2/0.2 = 3.47\\) h, and \\(2 \\times 3.47 = 6.93\\) h.""",
  unit="h")

# 6. Identify a conic
text_q(6, "Analytic geometry", 3,
  "The equation \\(4x^2 - 9y^2 + 16x + 18y - 29 = 0\\) represents:",
  [("A circle", False, "A circle needs equal coefficients with the same sign on x² and y²."),
   ("An ellipse", False, "An ellipse has x² and y² coefficients of the same sign (but different values)."),
   ("A parabola", False, "A parabola has only one squared term (B² − 4AC = 0)."),
   ("A hyperbola", True, "The x² and y² coefficients have opposite signs, so B² − 4AC = 0 − 4(4)(−9) = 144 > 0.")],
  """For the general conic \\(Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0\\), the **discriminant** \\(B^2 - 4AC\\) identifies the curve:

| \\(B^2 - 4AC\\) | Curve |
|---|---|
| \\(< 0\\) | ellipse (circle if \\(A = C\\) and \\(B = 0\\)) |
| \\(= 0\\) | parabola |
| \\(> 0\\) | hyperbola |

Here \\(A = 4\\), \\(B = 0\\), \\(C = -9\\): \\(B^2 - 4AC = 144 > 0\\), a **hyperbola**. Completing the square gives \\(4(x + 2)^2 - 9(y - 1)^2 = 36\\), centered at (−2, 1).""")

# =====================================================================
# Single-variable calculus
# =====================================================================

# 7. Product rule
x7 = 3.0
d7 = 6 * x7 * math.log(x7) + 3 * x7
q(7, "Single-variable calculus", 3,
  "For \\(y = 3x^2 \\ln x\\), the slope dy/dx at x = 3 is most nearly:",
  (d7, "Product rule: y′ = 6x ln x + 3x² (1/x) = 18 ln 3 + 9 = 28.8."),
  [(6 * x7 * (1 / x7), "This multiplies the two derivatives (6x)(1/x). The product rule is u′v + uv′."),
   (3 * x7, "This keeps only the second product-rule term, 3x²(1/x) = 3x."),
   (6 * x7 * math.log(x7), "This keeps only the first product-rule term, 6x ln x.")],
  f"""With \\(u = 3x^2\\) and \\(v = \\ln x\\), the **product rule** gives

\\[\\frac{{dy}}{{dx}} = u'v + uv' = 6x\\ln x + 3x^2\\cdot\\frac{{1}}{{x}} = 6x\\ln x + 3x\\]

\\[\\left.\\frac{{dy}}{{dx}}\\right|_{{x=3}} = 18\\ln 3 + 9 = {d7:.1f}\\]

Calculator check: the TI-36X Pro and Casio fx-991 both have a numerical d/dx function.""")

# 8. Optimization: open box
L8 = 60.0
x8 = L8 / 6
FIGURES["mth-box.svg"] = svg(
    420, 260,
    poly([(80, 30), (300, 30), (300, 250), (80, 250)], "#f6f6f6", "o"),
    *[poly(pts, "#fff", "dash") for pts in (
        [(80, 30), (115, 30), (115, 65), (80, 65)], [(265, 30), (300, 30), (300, 65), (265, 65)],
        [(80, 215), (115, 215), (115, 250), (80, 250)], [(265, 215), (300, 215), (300, 250), (265, 250)])],
    line(115, 65, 265, 65, "dash"), line(115, 215, 265, 215, "dash"), line(115, 65, 115, 215, "dash"), line(265, 65, 265, 215, "dash"),
    hdim(18, 80, 300, "60 cm"), vdim(320, 30, 250, "60 cm"),
    text(97, 53, "x", cls="i"), text(70, 53, "x", "end", "i"),
    text(190, 145, "Fold up along", cls="s"), text(190, 161, "dashed lines", cls="s"),
)
q(8, "Single-variable calculus", 5,
  "An open-top box is made from a 60 cm × 60 cm sheet by cutting equal squares of side x from each corner and folding up the sides, as shown. The value of x that gives the largest volume is most nearly:",
  (x8, "V = x(60 − 2x)²; dV/dx = (60 − 2x)(60 − 6x) = 0 gives x = 10 cm (x = 30 gives zero volume)."),
  [(15.0, "This guesses one-quarter of the side. The optimum comes from setting dV/dx = 0."),
   (20.0, "This guesses one-third of the side, which leaves a 20-cm base."),
   (30.0, "This is the other root of dV/dx = 0, where the base shrinks to nothing and V = 0 (a minimum).")],
  f"""**Volume:** base \\((60 - 2x)^2\\), height \\(x\\):

\\[V = x(60 - 2x)^2\\]

**Set the derivative to zero:**

\\[\\frac{{dV}}{{dx}} = (60 - 2x)^2 - 4x(60 - 2x) = (60 - 2x)(60 - 6x) = 0\\]

So \\(x = 30\\) (no box) or \\(x = 10\\ \\text{{cm}}\\). The second derivative is negative at \\(x = 10\\), confirming a maximum: \\(V = 10(40)^2 = 16{{,}}000\\ \\text{{cm}}^3\\).""",
  unit="cm", figure="mth-box.svg")

# 9. L'Hôpital's rule
lim9 = 9 / 2
q(9, "Single-variable calculus", 5,
  "The limit of \\(\\dfrac{1 - \\cos 3x}{x^2}\\) as x → 0 is:",
  (lim9, "L'Hôpital twice: 3 sin 3x/(2x), then 9 cos 3x/2 → 9/2."),
  [(1.5, "This drops the chain-rule factor of 3 in the second differentiation."),
   (3.0, "This stops after one differentiation and treats sin 3x/x as 1 instead of 3."),
   (0.0, "This substitutes x = 0 into the numerator only (1 − cos 0 = 0) and stops, but the limit is 0/0.")],
  f"""Direct substitution gives 0/0, so apply **L'Hôpital's rule** (differentiate top and bottom separately):

\\[\\lim_{{x\\to 0}}\\frac{{1 - \\cos 3x}}{{x^2}} = \\lim_{{x\\to 0}}\\frac{{3\\sin 3x}}{{2x}}\\]

Still 0/0, so apply it again:

\\[= \\lim_{{x\\to 0}}\\frac{{9\\cos 3x}}{{2}} = \\frac{{9}}{{2}} = 4.5\\]""",
  fmt=lambda x: f"{x:.1f}")

# 10. Area between two curves
area10 = 4 - 8 / 3
x0, y0, sx, sy = 70, 240, 110, 40
para = [(x0 + t / 10 * sx, y0 - (t / 10) ** 2 * sy) for t in range(0, 23)]
FIGURES["mth-area-between.svg"] = svg(
    420, 285,
    poly([(x0 + t / 20 * sx, y0 - 2 * (t / 20) * sy) for t in range(0, 41)] +
         [(x0 + t / 20 * sx, y0 - (t / 20) ** 2 * sy) for t in range(40, -1, -1)], SHADE, "thin"),
    axes(x0, y0, 280, 190, xticks=[(x0 + sx, "1"), (x0 + 2 * sx, "2")], yticks=[(y0 - 2 * sy, "2"), (y0 - 4 * sy, "4")]),
    polyline(para), line(x0, y0, x0 + 2.25 * sx, y0 - 4.5 * sy),
    text(x0 + 2.25 * sx + 6, y0 - 4.5 * sy + 16, "y = 2x", "start", "i"),
    text(x0 + 2.2 * sx + 8, y0 - 4.84 * sy + 6, "y = x²", "start", "i"),
    left=10,
)
q(10, "Single-variable calculus", 4,
  "The area enclosed between the curves \\(y = 2x\\) and \\(y = x^2\\), shaded in the figure, is most nearly:",
  (area10, "The curves meet at x = 0 and 2; A = ∫₀² (2x − x²) dx = 4 − 8/3 = 1.33."),
  [(8 / 3, "This is the area under y = x² alone, not the area between the curves."),
   (4.0, "This is the area under y = 2x alone."),
   (4 + 8 / 3, "This adds the two areas instead of subtracting them.")],
  f"""**Intersections:** \\(2x = x^2\\) gives \\(x = 0\\) and \\(x = 2\\). Between them the line is on top (at x = 1, 2 > 1).

\\[A = \\int_0^2 (2x - x^2)\\,dx = \\left[x^2 - \\frac{{x^3}}{{3}}\\right]_0^2 = 4 - \\frac{{8}}{{3}} = {area10:.2f}\\]

Always integrate (top curve − bottom curve).""",
  figure="mth-area-between.svg", fmt=lambda x: f"{x:.2f}")

# 11. Centroid of an area under a curve
A11 = 8 / 3
xbar11 = (2 ** 4 / 4) / A11
ybar11 = 0.5 * (2 ** 5 / 5) / A11
q(11, "Single-variable calculus", 6,
  "The x-coordinate of the centroid of the area under \\(y = x^2\\) from x = 0 to x = 2 is most nearly:",
  (xbar11, "x̄ = ∫x·x² dx / ∫x² dx = 4/(8/3) = 1.50."),
  [(1.0, "This is the midpoint of the interval. The area is concentrated toward x = 2, where the curve is tall."),
   (ybar11, "This is the y-coordinate of the centroid, ȳ = ½∫y² dx / A = 1.2."),
   (4 / 3, "This uses the centroid of a triangle (2/3 of the base), but the region is not a triangle.")],
  f"""\\[A = \\int_0^2 x^2\\,dx = \\frac{{8}}{{3}} \\qquad \\int_0^2 x\\cdot x^2\\,dx = \\frac{{x^4}}{{4}}\\Big|_0^2 = 4\\]

\\[\\bar x = \\frac{{\\int x\\,dA}}{{A}} = \\frac{{4}}{{8/3}} = {xbar11:.2f}\\]

This is the "nth degree parabola" in the Handbook's centroid table (Statics chapter): for \\(y = kx^n\\), \\(\\bar x = \\frac{{n+1}}{{n+2}}b = \\frac{{3}}{{4}}(2) = 1.5\\).""",
  fmt=lambda x: f"{x:.2f}")

# 12. Simpson's rule for a channel cross-section
depths = [0, 1.2, 2.0, 2.4, 1.8, 1.0, 0]
h12 = 5.0
w = [1, 4, 2, 4, 2, 4, 1]
simp = h12 / 3 * sum(wi * di for wi, di in zip(w, depths))
trap = h12 * (sum(depths) - (depths[0] + depths[-1]) / 2)
x0, y0, sx, sy = 40, 50, 60, 55
pts = [(x0 + i * sx, y0 + d * sy) for i, d in enumerate(depths)]
FIGURES["mth-simpson.svg"] = svg(
    460, 230,
    poly([(x0, y0)] + pts[1:-1] + [(x0 + 6 * sx, y0)], WATER, "thin"),
    path("M" + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts), "o"),
    line(x0 - 10, y0, x0 + 6 * sx + 10, y0),
    *[line(x, y0, x, y, "dash") for x, y in pts[1:-1]],
    *[text(x + 4, y0 + (y - y0) / 2 + 4, f"{d}", "start", "s") for (x, y), d in zip(pts[1:-1], depths[1:-1])],
    hdim(30, x0, x0 + sx, "5 m"), text(x0 + 3 * sx, 22, "Water surface", cls="s"),
    text(x0 + 3 * sx, 215, "Depths in meters, at 5-m spacing", cls="s"),
)
q(12, "Single-variable calculus", 6,
  "Soundings across a stream at 5-m intervals give the depths shown (0, 1.2, 2.0, 2.4, 1.8, 1.0, and 0 m). Using Simpson's 1/3 rule, the cross-sectional area is most nearly:",
  (simp, "A = (5/3)[0 + 4(1.2) + 2(2.0) + 4(2.4) + 2(1.8) + 4(1.0) + 0] = (5/3)(26.0) = 43.3 m²."),
  [(h12 / 3 * sum(depths), "This uses h/3 without the 1-4-2-4-…-1 weights."),
   (trap, "This is the trapezoidal rule, not Simpson's rule."),
   (h12 * sum(wi * di for wi, di in zip(w, depths)), "This applies the weights but forgets to divide by 3.")],
  f"""Simpson's 1/3 rule needs an **even number of intervals** (here 6) and weights 1, 4, 2, 4, 2, 4, 1:

\\[A = \\frac{{h}}{{3}}\\left[y_0 + 4y_1 + 2y_2 + 4y_3 + 2y_4 + 4y_5 + y_6\\right]\\]

\\[A = \\frac{{5}}{{3}}\\left[0 + 4.8 + 4.0 + 9.6 + 3.6 + 4.0 + 0\\right] = \\frac{{5}}{{3}}(26.0) = {simp:.1f}\\ \\text{{m}}^2\\]

The trapezoidal rule gives {trap:.1f} m²; Simpson's is more accurate for a smooth, curved bed.""",
  unit="m²", figure="mth-simpson.svg")

# 13. First-order decay
C0, C5, t5b, t8 = 100.0, 40.0, 5.0, 8.0
k13 = math.log(C0 / C5) / t5b
C8 = C0 * math.exp(-k13 * t8)
q(13, "Single-variable calculus", 6,
  "A contaminant decays according to \\(dC/dt = -kC\\). The concentration falls from 100 mg/L to 40 mg/L in 5 h. The concentration after 8 h is most nearly:",
  (C8, "k = ln(100/40)/5 = 0.183 h⁻¹; C = 100e^(−0.183 × 8) = 23.1 mg/L."),
  [(C0 * math.exp(-math.log10(C0 / C5) / t5b * t8), "This uses log₁₀ instead of the natural log to find k."),
   (C5 * math.exp(-k13 * t8), "This applies 8 h of decay starting from 40 mg/L instead of from 100 mg/L."),
   (C0 * math.exp(-(1 - C5 / C0) / t5b * t8), "This takes k as the fraction lost per hour (0.6/5 = 0.12) instead of using logs.")],
  f"""Separating variables, \\(dC/C = -k\\,dt\\), so \\(C = C_0 e^{{-kt}}\\).

**Rate constant** from the 5-h data:

\\[k = \\frac{{\\ln(C_0/C)}}{{t}} = \\frac{{\\ln(100/40)}}{{5}} = {k13:.4f}\\ \\text{{h}}^{{-1}}\\]

**At 8 h:**

\\[C = 100\\,e^{{-{k13:.4f}(8)}} = {C8:.1f}\\ \\text{{mg/L}}\\]""",
  unit="mg/L")

# =====================================================================
# Vector operations (and linear algebra)
# =====================================================================

# 14. Angle between two vectors
A = (3, -2, 6)
B = (2, 4, -4)
dot = sum(a * b for a, b in zip(A, B))
magA, magB = math.sqrt(sum(a * a for a in A)), math.sqrt(sum(b * b for b in B))
th14 = math.degrees(math.acos(dot / (magA * magB)))
q(14, "Vector operations", 4,
  "The angle between the vectors \\(\\mathbf{A} = 3\\mathbf{i} - 2\\mathbf{j} + 6\\mathbf{k}\\) and \\(\\mathbf{B} = 2\\mathbf{i} + 4\\mathbf{j} - 4\\mathbf{k}\\) is most nearly:",
  (th14, "A·B = 6 − 8 − 24 = −26; |A| = 7, |B| = 6; θ = cos⁻¹(−26/42) = 128°."),
  [(math.degrees(math.asin(abs(dot) / (magA * magB))), "This uses the inverse sine of |A·B|/(|A||B|). The dot product gives the cosine."),
   (math.degrees(math.acos(abs(dot) / (magA * magB))), "This drops the minus sign on A·B. A negative dot product means an obtuse angle."),
   (math.degrees(math.acos(dot / (magA**2 * magB**2))), "This divides by the squared magnitudes (49 × 36) instead of the magnitudes.")],
  f"""\\[\\mathbf{{A}}\\cdot\\mathbf{{B}} = 3(2) + (-2)(4) + 6(-4) = {dot}\\]

\\[|\\mathbf{{A}}| = \\sqrt{{9 + 4 + 36}} = 7 \\qquad |\\mathbf{{B}}| = \\sqrt{{4 + 16 + 16}} = 6\\]

\\[\\cos\\theta = \\frac{{\\mathbf{{A}}\\cdot\\mathbf{{B}}}}{{|\\mathbf{{A}}||\\mathbf{{B}}|}} = \\frac{{-26}}{{42}} = -0.619 \\quad\\Rightarrow\\quad \\theta = {th14:.1f}°\\]""",
  unit="°")

# 15. Moment as a cross product
r15 = (2, 3, 0)
F15 = (200, -150, 100)
M15 = (r15[1] * F15[2] - r15[2] * F15[1], r15[2] * F15[0] - r15[0] * F15[2], r15[0] * F15[1] - r15[1] * F15[0])
magM = math.sqrt(sum(m * m for m in M15))
q(15, "Vector operations", 6,
  "A force \\(\\mathbf{F} = 200\\mathbf{i} - 150\\mathbf{j} + 100\\mathbf{k}\\) N acts at the point (2, 3, 0) m. The magnitude of its moment about the origin is most nearly:",
  (magM, "M = r × F = 300i − 200j − 900k N·m; |M| = √940,000 = 970 N·m."),
  [(abs(sum(a * b for a, b in zip(r15, F15))), "This is |r · F|, the dot product, not the cross product."),
   (math.sqrt(M15[0] ** 2 + M15[1] ** 2), "This leaves out the k-component of the moment (−900)."),
   (math.sqrt(M15[0] ** 2 + M15[1] ** 2 + (r15[0] * F15[1] + r15[1] * F15[0]) ** 2), "This adds instead of subtracts in the k-component: 2(−150) + 3(200) = 300.")],
  f"""\\[\\mathbf{{M}} = \\mathbf{{r}}\\times\\mathbf{{F}} = \\begin{{vmatrix}}\\mathbf{{i}} & \\mathbf{{j}} & \\mathbf{{k}}\\\\ 2 & 3 & 0\\\\ 200 & -150 & 100\\end{{vmatrix}}\\]

\\[= \\mathbf{{i}}[3(100) - 0] - \\mathbf{{j}}[2(100) - 0] + \\mathbf{{k}}[2(-150) - 3(200)] = 300\\mathbf{{i}} - 200\\mathbf{{j}} - 900\\mathbf{{k}}\\ \\text{{N}}\\cdot\\text{{m}}\\]

\\[|\\mathbf{{M}}| = \\sqrt{{300^2 + 200^2 + 900^2}} = {magM:.0f}\\ \\text{{N}}\\cdot\\text{{m}}\\]""",
  unit="N·m")

# 16. Scalar projection
A16, B16 = (4, 3), (1, 1)
proj = (A16[0] * B16[0] + A16[1] * B16[1]) / math.sqrt(2)
q(16, "Vector operations", 3,
  "The scalar projection (component) of \\(\\mathbf{A} = 4\\mathbf{i} + 3\\mathbf{j}\\) in the direction of \\(\\mathbf{B} = \\mathbf{i} + \\mathbf{j}\\) is most nearly:",
  (proj, "comp = A·B/|B| = 7/√2 = 4.95."),
  [(7 * math.sqrt(2), "This multiplies A·B by |B| instead of dividing by it."),
   (7 / 2, "This divides by |B|² = 2, which gives the coefficient of the vector projection, not its length."),
   (7.0, "This is A·B without dividing by |B|; B is not a unit vector.")],
  f"""The component of A along B uses the **unit vector** in B's direction:

\\[\\text{{comp}}_{{\\mathbf{{B}}}}\\mathbf{{A}} = \\mathbf{{A}}\\cdot\\frac{{\\mathbf{{B}}}}{{|\\mathbf{{B}}|}} = \\frac{{4(1) + 3(1)}}{{\\sqrt{{2}}}} = \\frac{{7}}{{\\sqrt{{2}}}} = {proj:.2f}\\]

The vector projection is \\((7/2)(\\mathbf{{i}} + \\mathbf{{j}})\\), whose length is also 4.95.""",
  fmt=lambda x: f"{x:.2f}")

# 17. 3x3 determinant
Mx = [[1, 2, -1], [2, -1, 3], [3, 1, 1]]


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


d17 = det3(Mx)
q(17, "Vector operations", 4,
  "The determinant of the coefficient matrix of the system \\(x + 2y - z = 3\\), \\(2x - y + 3z = 6\\), \\(3x + y + z = 8\\) is:",
  (d17, "1(−1 − 3) − 2(2 − 9) + (−1)(2 + 3) = −4 + 14 − 5 = 5."),
  [(1 * (-4) + 2 * (-7) + (-1) * 5, "This uses + for every cofactor. The signs alternate +, −, + along the first row."),
   (1 * (-1) * 1, "This multiplies only the main diagonal, which works only for triangular matrices."),
   (1 * (-4) - 2 * (-7), "This leaves out the third cofactor term.")],
  f"""Expand along the first row, with alternating signs \\(+, -, +\\):

\\[\\begin{{vmatrix}}1 & 2 & -1\\\\ 2 & -1 & 3\\\\ 3 & 1 & 1\\end{{vmatrix}} = 1\\begin{{vmatrix}}-1 & 3\\\\ 1 & 1\\end{{vmatrix}} - 2\\begin{{vmatrix}}2 & 3\\\\ 3 & 1\\end{{vmatrix}} + (-1)\\begin{{vmatrix}}2 & -1\\\\ 3 & 1\\end{{vmatrix}}\\]

\\[= 1(-4) - 2(-7) - 1(5) = {d17}\\]

The determinant is not zero, so the system has a unique solution: by Cramer's rule, x = 2, y = 1, z = 1.""",
  fmt=lambda x: f"{x:g}".replace("-", "−"))

# =====================================================================
# Statistics
# =====================================================================

# 18. Sample standard deviation
data18 = [31, 28, 34, 30, 27]
n18 = len(data18)
mean18 = sum(data18) / n18
ss18 = sum((x - mean18) ** 2 for x in data18)
s18 = math.sqrt(ss18 / (n18 - 1))
q(18, "Statistics", 3,
  "Five concrete cylinders break at 31, 28, 34, 30, and 27 MPa. The sample standard deviation is most nearly:",
  (s18, "Mean = 30; Σ(x − x̄)² = 30; s = √(30/4) = 2.74 MPa."),
  [(math.sqrt(ss18 / n18), "This divides by n (the population formula) instead of n − 1 for a sample."),
   (ss18 / n18, "This is the population variance (30/5), not a standard deviation."),
   (ss18 / (n18 - 1), "This is the sample variance (30/4); take its square root.")],
  f"""**Mean:** \\(\\bar x = 150/5 = 30\\ \\text{{MPa}}\\). Deviations: 1, −2, 4, 0, −3.

\\[\\sum (x_i - \\bar x)^2 = 1 + 4 + 16 + 0 + 9 = 30\\]

**Sample** standard deviation (divide by \\(n - 1\\)):

\\[s = \\sqrt{{\\frac{{30}}{{5 - 1}}}} = {s18:.2f}\\ \\text{{MPa}}\\]

On a calculator's statistics mode, use \\(s_x\\) (sample), not \\(\\sigma_x\\) (population).""",
  unit="MPa")

# 19. Normal probability
mu19, sd19, x19 = 35.0, 4.0, 30.0
z19 = (x19 - mu19) / sd19
p19 = phi(z19)
FIGURES["mth-normal.svg"] = svg(
    460, 220,
    poly([(60 + i, 180 - 140 * math.exp(-((i - 200) / 60) ** 2 / 2)) for i in range(0, 126)] + [(185, 180), (60, 180)], SHADE, "thin"),
    polyline([(60 + i, 180 - 140 * math.exp(-((i - 200) / 60) ** 2 / 2)) for i in range(0, 341, 2)]),
    line(40, 180, 420, 180), line(260, 180, 260, 40, "dash"), line(185, 180, 185, 122, "thin"),
    text(260, 200, "μ = 35 MPa", cls="s"), text(185, 200, "30", cls="s"),
    text(130, 138, "P = ?", "end", "s"), line(133, 142, 165, 172, "thin"), text(300, 60, "σ = 4 MPa", "start", "s"),
)
q(19, "Statistics", 4,
  "The compressive strength of a concrete mix is normally distributed with a mean of 35 MPa and a standard deviation of 4 MPa. The probability that a cylinder tests below 30 MPa (shaded) is most nearly:",
  (p19, "z = (30 − 35)/4 = −1.25; P(Z < −1.25) = 0.106."),
  [(phi((x19 - mu19) / sd19 ** 2), "This divides by the variance (16) instead of the standard deviation in the z-score."),
   (0.5 - p19, "This is the table area between the mean and z = 1.25, not the tail area."),
   (1 - p19, "This is the probability of testing above 30 MPa.")],
  f"""**Standardize:**

\\[z = \\frac{{x - \\mu}}{{\\sigma}} = \\frac{{30 - 35}}{{4}} = -1.25\\]

From the unit normal table, \\(F(1.25) = 0.8944\\), so by symmetry

\\[P(X < 30) = P(Z < -1.25) = 1 - 0.8944 = {p19:.4f}\\]

About 1 cylinder in 9 would test below 30 MPa.""",
  figure="mth-normal.svg", fmt=lambda x: f"{x:.3f}")

# 20. Binomial probability
n20, p20 = 8, 0.10
P1 = math.comb(n20, 1) * p20 * (1 - p20) ** 7
q(20, "Statistics", 5,
  "Ten percent of the precast units from a plant have a defect. If 8 units are selected at random, the probability that exactly one is defective is most nearly:",
  (P1, "P(1) = C(8,1)(0.1)(0.9)⁷ = 8(0.1)(0.478) = 0.383."),
  [(p20 * (1 - p20) ** 7, "This leaves out the 8 ways to choose which unit is defective, C(8,1)."),
   ((1 - p20) ** 8, "This is the probability that none is defective."),
   (1 - (1 - p20) ** 8, "This is the probability of at least one defective unit.")],
  f"""**Binomial distribution** with \\(n = 8\\), \\(p = 0.10\\):

\\[P(X = x) = \\binom{{n}}{{x}}p^x(1 - p)^{{n - x}}\\]

\\[P(X = 1) = \\binom{{8}}{{1}}(0.10)^1(0.90)^7 = 8(0.10)(0.4783) = {P1:.3f}\\]""",
  fmt=lambda x: f"{x:.3f}")

# 21. Confidence interval with t
n21, xbar21, s21, t21 = 16, 42.0, 3.2, 2.131
upper = xbar21 + t21 * s21 / math.sqrt(n21)
q(21, "Statistics", 6,
  "Sixteen soil samples have a mean moisture content of 42.0% with a sample standard deviation of 3.2%. The upper limit of the two-sided 95% confidence interval for the true mean is most nearly:",
  (upper, "t(0.025, 15 dof) = 2.131; 42.0 + 2.131(3.2/√16) = 43.70%."),
  [(xbar21 + 1.96 * s21 / math.sqrt(n21), "This uses z = 1.96. With σ unknown and n = 16, use Student's t with 15 degrees of freedom."),
   (xbar21 + t21 * s21, "This leaves out the √n; the interval is built from the standard error s/√n."),
   (xbar21 + t21 * s21 / n21, "This divides by n instead of √n.")],
  f"""σ is unknown and the sample is small, so use **Student's t** with \\(n - 1 = 15\\) degrees of freedom. For 95% two-sided, \\(t_{{0.025,15}} = 2.131\\).

\\[\\bar x \\pm t\\frac{{s}}{{\\sqrt n}} = 42.0 \\pm 2.131\\frac{{3.2}}{{\\sqrt{{16}}}} = 42.0 \\pm {t21 * s21 / 4:.2f}\\]

Upper limit: **{upper:.2f}%**. (The interval is 40.30% to 43.70%.)""",
  unit="%", fmt=lambda x: f"{x:.2f}")

# 22. Least-squares slope
xs = [1, 2, 3, 4, 5]
ys = [2.1, 3.9, 6.2, 7.8, 10.0]
mx, my = sum(xs) / 5, sum(ys) / 5
Sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
Sxx = sum((x - mx) ** 2 for x in xs)
Syy = sum((y - my) ** 2 for y in ys)
slope = Sxy / Sxx
x0, y0, sx, sy = 70, 220, 60, 16
FIGURES["mth-scatter.svg"] = svg(
    440, 270,
    axes(x0, y0, 330, 175, xticks=[(x0 + x * sx, str(x)) for x in xs], yticks=[(y0 - v * sy, str(v)) for v in (2, 4, 6, 8, 10)]),
    *[path(f"M{x0 + x * sx - 4},{y0 - y * sy} a4,4 0 1,0 8,0 a4,4 0 1,0 -8,0", "o", "#111") for x, y in zip(xs, ys)],
    line(x0 + 0.5 * sx, y0 - (my + slope * (0.5 - mx)) * sy, x0 + 5.4 * sx, y0 - (my + slope * (5.4 - mx)) * sy, "dash"),
    text(x0 + 3.2 * sx, y0 - 9.6 * sy, "Best-fit line?", "end", "s"),
    left=10,
)
q(22, "Statistics", 6,
  "Settlement readings y (mm) at times x (months) are (1, 2.1), (2, 3.9), (3, 6.2), (4, 7.8), and (5, 10.0), as plotted. The slope of the least-squares line, in mm per month, is most nearly:",
  (slope, "x̄ = 3, ȳ = 6.0; Sxy = 19.7, Sxx = 10; b = 19.7/10 = 1.97."),
  [(Sxy / Syy, "This divides by Syy instead of Sxx, which regresses x on y."),
   (Sxy / math.sqrt(Sxx * Syy), "This is the correlation coefficient r, not the slope."),
   (Sxy / 5, "This divides Sxy by n instead of by Sxx.")],
  f"""**Means:** \\(\\bar x = 3\\), \\(\\bar y = 30.0/5 = 6.0\\).

\\[S_{{xy}} = \\sum(x_i - \\bar x)(y_i - \\bar y) = (-2)(-3.9) + (-1)(-2.1) + 0 + (1)(1.8) + (2)(4.0) = {Sxy:.1f}\\]

\\[S_{{xx}} = \\sum(x_i - \\bar x)^2 = 4 + 1 + 0 + 1 + 4 = {Sxx:.0f}\\]

\\[b = \\frac{{S_{{xy}}}}{{S_{{xx}}}} = {slope:.2f}\\ \\text{{mm/month}} \\qquad a = \\bar y - b\\bar x = {my - slope * mx:.2f}\\]

The correlation coefficient is \\(r = S_{{xy}}/\\sqrt{{S_{{xx}}S_{{yy}}}} = {Sxy / math.sqrt(Sxx * Syy):.3f}\\): a very strong linear fit. Most FE calculators do this in their regression mode.""",
  figure="mth-scatter.svg")

# 23. Combinations
c23 = math.comb(12, 5)
q(23, "Statistics", 2,
  "A committee of 5 engineers is to be chosen from 12. The number of different committees possible is:",
  (c23, "Order doesn't matter: C(12, 5) = 12!/(5! 7!) = 792."),
  [(12 * 5, "This multiplies 12 by 5, which counts nothing meaningful here."),
   (math.perm(12, 5), "This is the number of permutations, which treats the order of selection as distinct."),
   (12 ** 5, "This allows the same person to be chosen more than once.")],
  f"""A committee is an unordered group, so count **combinations**:

\\[\\binom{{12}}{{5}} = \\frac{{12!}}{{5!\\,7!}} = \\frac{{12 \\cdot 11 \\cdot 10 \\cdot 9 \\cdot 8}}{{5 \\cdot 4 \\cdot 3 \\cdot 2 \\cdot 1}} = {c23}\\]

If the five roles were different (chair, secretary, …), order would matter: \\(P(12, 5) = 95{{,}}040\\).""",
  fmt=lambda x: f"{x:,}")

# 24. Bayes' theorem
pd, sens, fp = 0.02, 0.95, 0.04
p_pos = pd * sens + (1 - pd) * fp
post = pd * sens / p_pos
q(24, "Statistics", 7,
  "Two percent of field welds are defective. An ultrasonic test flags 95% of defective welds and also (falsely) flags 4% of good welds. If a weld is flagged, the probability that it is actually defective is most nearly:",
  (post, "P(D | flag) = (0.02 × 0.95)/(0.02 × 0.95 + 0.98 × 0.04) = 0.019/0.0582 = 0.326."),
  [(sens / (sens + fp), "This compares the two flag rates (0.95/0.99) and ignores that only 2% of welds are defective."),
   (p_pos, "This is the total probability that a weld is flagged."),
   (sens, "This is P(flag | defective), the reverse of what's asked.")],
  f"""**Bayes' theorem:**

\\[P(D\\mid +) = \\frac{{P(+\\mid D)\\,P(D)}}{{P(+\\mid D)P(D) + P(+\\mid G)P(G)}}\\]

\\[= \\frac{{0.95(0.02)}}{{0.95(0.02) + 0.04(0.98)}} = \\frac{{0.0190}}{{0.0582}} = {post:.3f}\\]

Because good welds vastly outnumber bad ones, about two-thirds of flagged welds are actually fine.""",
  fmt=lambda x: f"{x:.3f}" if x >= 0.1 else f"{x:.4f}")

# 25. Poisson probability
lam = 3.0
P_le1 = math.exp(-lam) * (1 + lam)
q(25, "Statistics", 5,
  "An intersection averages 3 reportable crashes per year, and crashes follow a Poisson distribution. The probability of at most one crash next year is most nearly:",
  (P_le1, "P(0) + P(1) = e⁻³(1 + 3) = 0.199."),
  [(1 - P_le1, "This is the probability of two or more crashes, the complement of what's asked."),
   (math.exp(-lam) * lam, "This is P(1) only."),
   (1 - math.exp(-lam), "This is the probability of at least one crash.")],
  f"""**Poisson distribution** with mean \\(\\lambda = 3\\):

\\[P(X = x) = \\frac{{\\lambda^x e^{{-\\lambda}}}}{{x!}}\\]

\\[P(X \\le 1) = e^{{-3}}\\left(\\frac{{3^0}}{{0!}} + \\frac{{3^1}}{{1!}}\\right) = 0.0498(1 + 3) = {P_le1:.3f}\\]""",
  fmt=lambda x: f"{x:.3f}" if x >= 0.1 else f"{x:.4f}")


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
