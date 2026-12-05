"""Build the Structural Engineering question bank (question_bank/str_batch1.json) and its
figures (static/figures/str/str-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_str.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "str"
OUT = ROOT / "question_bank" / "str_batch1.json"
QUESTIONS = []
FIGURES = {}

ANA = "Analysis of determinate structures"
DEF = "Deflection of determinate structures"
COL = "Column analysis"
DET = "Determinacy and stability"
IND = "Indeterminate structures"
LOAD = "Loads and load combinations"
STEEL_D = "Steel design"
RC = "Reinforced concrete design"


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
        "id": f"STR-{num:04d}", "section": "FEC", "domain": "STR", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"str/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"STR-{num:04d}: choices must differ after rounding: {texts}"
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
# Drawing helpers (as in build_mom.py)
# ---------------------------------------------------------------------

def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def pin(x, y):
    return "\n".join([poly([(x, y), (x - 11, y + 18), (x + 11, y + 18)], "#fff"), circle(x, y, 3, "#fff"),
                      line(x - 18, y + 18, x + 18, y + 18), hatch(x - 18, y + 18, 36, 7)])


def roller(x, y):
    return "\n".join([poly([(x, y), (x - 11, y + 14), (x + 11, y + 14)], "#fff"),
                      circle(x - 6, y + 18, 4, "#fff"), circle(x + 6, y + 18, 4, "#fff"),
                      line(x - 18, y + 22, x + 18, y + 22), hatch(x - 18, y + 22, 36, 7)])


def force(x1, y1, x2, y2):
    return arrow(x1, y1, x2, y2, 1.8)


def dist_load(x1, x2, y, h, n=10):
    parts = [line(x1, y - h, x2, y - h, "thin")]
    for k in range(n + 1):
        x = x1 + (x2 - x1) * k / n
        parts.append(arrow(x, y - h, x, y - 1, 1.1))
    return "\n".join(parts)


kft = lambda x: f"{x:,.0f}"

# =====================================================================
# Loads and load combinations
# =====================================================================

# 1. Governing LRFD combination
D1, L1 = 0.8, 1.0
q(1, LOAD, 2,
  "A floor beam carries a service dead load of 0.8 kip/ft and a service live load of 1.0 kip/ft (no roof, snow, wind or seismic load). Using the ASCE 7 strength (LRFD) load combinations, the governing factored load is:",
  (1.2 * D1 + 1.6 * L1, "1.4D = 1.12 kip/ft; 1.2D + 1.6L = 0.96 + 1.60 = 2.56 kip/ft, which governs."),
  [(1.4 * D1, "This is 1.4D, which governs only when the live load is small."),
   (D1 + L1, "This is D + L, the ASD (service) combination, not a factored LRFD load."),
   (1.4 * D1 + 1.7 * L1, "This uses the old ACI factors 1.4D + 1.7L; ASCE 7 uses 1.2D + 1.6L.")],
  """Check the combinations that include only D and L:

\\[w_u = 1.4D = 1.4(0.8) = 1.12\\ \\text{kip/ft}\\]

\\[w_u = 1.2D + 1.6L = 1.2(0.8) + 1.6(1.0) = 2.56\\ \\text{kip/ft} \\quad \\leftarrow \\text{governs}\\]""",
  unit="kip/ft", fmt=lambda x: f"{x:.2f}")

# 2. Tributary area of an edge column
bx, by = 25, 30
q(2, LOAD, 2,
  "A floor is framed on a regular column grid with bays 25 ft wide along the building's edge and 30 ft deep. The tributary floor area of a typical edge (exterior, non-corner) column is:",
  (bx * by / 2, "An edge column collects half a bay on each side along the edge (25 ft) and half a bay inward (15 ft): 25 × 15 = 375 ft²."),
  [(bx * by, "This is an interior column's area; an edge column has floor on one side only."),
   (bx * by / 4, "This is a corner column's area, a quarter of a bay."),
   (2 * bx * by, "This counts a full bay on each side; a column supports half the distance to each neighbor.")],
  """A column carries the floor out to halfway to each neighboring column.

| Column | Tributary area |
|---|---|
| Interior | 25 × 30 = 750 ft² |
| Edge | 25 × 15 = **375 ft²** |
| Corner | 12.5 × 15 = 187.5 ft² |""",
  unit="ft²", fmt=lambda x: f"{x:,.0f}" if x == int(x) else f"{x:,.1f}")

# 3. Influence line for midspan moment
L3, P3, w3 = 40, 20, 1.0
y3 = L3 / 4
M3 = P3 * y3 + w3 * 0.5 * L3 * y3
q(3, LOAD, 4,
  "A 40 ft simply supported beam carries a moving 20 kip concentrated load and a moving uniform load of 1.0 kip/ft that can occupy any part of the span. Using the influence line for moment at midspan, the maximum midspan moment is:",
  (M3, f"Peak ordinate L/4 = 10 ft; M = 20(10) + 1.0 × (area ½ × 40 × 10) = {M3:.0f} kip-ft."),
  [(P3 * y3, "This includes only the concentrated load; the uniform load also adds moment over the whole span."),
   (P3 * y3 + w3 * 0.5 * (L3 / 2) * y3, "This places the uniform load on half the span; every ordinate is positive, so load the whole span."),
   (P3 * y3 + w3 * L3 * y3, "This multiplies the uniform load by the span times the peak ordinate; use the area under the influence line.")],
  f"""The influence line for midspan moment is a triangle with peak \\(ab/L = 20(20)/40 = 10\\) ft at midspan.

- Concentrated load at the peak: \\(20(10) = 200\\) kip-ft.
- Uniform load over the positive area: \\(1.0 \\times \\tfrac12(40)(10) = 200\\) kip-ft.

\\[M_{{max}} = 200 + 200 = {M3:.0f}\\ \\text{{kip-ft}}\\]""",
  unit="kip-ft")

# =====================================================================
# Determinacy and stability
# =====================================================================

text_q(4, DET, 3,
  "A plane truss has 14 members, 8 joints and 4 support reaction components, and its geometry is stable. The truss is:",
  [("Statically determinate", False, "Determinate needs m + r = 2j; here 18 > 16."),
   ("Indeterminate to the first degree", False, "This would be m + r − 2j = 1; here it is 2."),
   ("Unstable", False, "A truss is unstable when m + r < 2j or the members or supports are badly arranged; here m + r > 2j and the geometry is stable."),
   ("Indeterminate to the second degree", True, "m + r − 2j = 14 + 4 − 16 = 2.")],
  """For a plane truss compare the unknowns (m member forces + r reactions) with the equations (2 per joint):

\\[m + r - 2j = 14 + 4 - 2(8) = 2\\]

So the truss is statically indeterminate to the **second degree** (two redundants). If the result were negative, the truss would be unstable.""")

text_q(5, DET, 4,
  "A beam is fixed at its left end, rests on rollers at two other points, and has one internal hinge. All loads are in the plane. The beam is:",
  [("Indeterminate to the first degree", True, "r − 3 − c = 5 − 3 − 1 = 1."),
   ("Statically determinate", False, "That would need r = 3 + c = 4; there are 5 reaction components."),
   ("Indeterminate to the second degree", False, "This forgets the hinge, which adds one equation (M = 0)."),
   ("Unstable", False, "There are more reactions than the equations need, and the hinge does not create a mechanism here.")],
  """The fixed support gives 3 reactions and each roller 1, so r = 5. Each internal hinge adds one condition equation (zero moment), c = 1:

\\[\\text{degree} = r - (3 + c) = 5 - (3 + 1) = 1\\]

The beam is indeterminate to the **first degree**. Always check stability too: a hinge with no support beyond it can make a mechanism.""")

text_q(6, DET, 4,
  "A single-bay, single-story rectangular portal frame has both column bases fixed and rigid beam-to-column joints. The frame is:",
  [("Statically determinate", False, "A frame with two fixed bases has 6 reactions and only 3 equilibrium equations."),
   ("Indeterminate to the first degree", False, "That is the count with two pinned bases (r = 4)."),
   ("Indeterminate to the second degree", False, "That is the count with one fixed and one pinned base (r = 5)."),
   ("Indeterminate to the third degree", True, "3m + r − 3j − c = 3(3) + 6 − 3(4) − 0 = 3.")],
  """For a plane frame:

\\[\\text{degree} = (3m + r) - (3j + c) = (3 \\cdot 3 + 6) - (3 \\cdot 4 + 0) = 3\\]

(m = 3 members, j = 4 joints, r = 3 + 3 for two fixed bases, c = 0 hinges.) With two pinned bases the frame would be indeterminate to the first degree; a hinge at midspan of the beam would make that three-hinged frame determinate.""")

# =====================================================================
# Analysis of determinate structures
# =====================================================================

# 7. Overhanging beam reaction
Lab, Lbc, w7 = 20, 5, 2
W7 = w7 * (Lab + Lbc)
RB = W7 * (Lab + Lbc) / 2 / Lab
q(7, ANA, 3,
  "A beam is simply supported at A and B, 20 ft apart, and overhangs B by 5 ft. It carries a uniform load of 2 kip/ft over its full 25 ft length. The reaction at B is most nearly:",
  (RB, f"ΣM_A = 0: 20R_B = 50(12.5), so R_B = {RB:.2f} kips."),
  [(W7 - RB, "This is the reaction at A."),
   (W7 / 2, "This splits the load equally; the overhang shifts more of it to B."),
   (w7 * Lab / 2, "This leaves out the 5 ft overhang load.")],
  f"""The total load is \\(2(25) = 50\\) kips, acting at 12.5 ft from A.

\\[\\Sigma M_A = 0: \\quad 20R_B = 50(12.5) \\quad\\Rightarrow\\quad R_B = {RB:.2f}\\ \\text{{kips}}, \\qquad R_A = 50 - {RB:.2f} = {W7 - RB:.2f}\\ \\text{{kips}}\\]

The moment at B is \\(-2(5)^2/2 = -25\\) kip-ft (top in tension).""",
  unit="kips", fmt=lambda x: f"{x:.2f}".rstrip("0").rstrip("."))

# 8. Truss by the method of sections
p, h = 10, 10
R8 = 15
F8 = (R8 * 2 * p - 10 * p) / h
x0, y0, s8 = 50, 60, 80
top = [(x0 + s8 * i, y0) for i in range(1, 4)]
bot = [(x0 + s8 * i, y0 + s8) for i in range(5)]
members = [(bot[i], bot[i + 1]) for i in range(4)] + [(top[0], top[1]), (top[1], top[2])]
members += [(bot[0], top[0]), (top[2], bot[4])]                      # end posts
members += [(bot[i], top[i - 1]) for i in range(1, 4)]               # verticals
members += [(top[0], bot[2]), (top[2], bot[2])]                      # diagonals
parts = [line(*p1, *p2) for p1, p2 in members]
for i in range(1, 4):
    parts.append(force(bot[i][0], bot[i][1] + 4, bot[i][0], bot[i][1] + 40))
    parts.append(text(bot[i][0] + 6, bot[i][1] + 34, "10 k", "start", "s"))
FIGURES["str-truss.svg"] = svg(480, 240,
    *parts, pin(*bot[0]), roller(*bot[4]),
    text(top[0][0] - 8, top[0][1] - 6, "C", "end"), text(top[1][0] + 8, top[1][1] - 6, "D", "start"),
    text((top[0][0] + top[1][0]) / 2, top[0][1] - 8, "CD = ?", cls="s"),
    hdim(214, bot[0][0], bot[1][0], "10 ft", below=True), vdim(bot[4][0] + 40, y0, y0 + s8, "10 ft"))
q(8, ANA, 4,
  "The truss shown has four 10 ft panels, a depth of 10 ft and a 10 kip load at each interior bottom joint. The force in top-chord member CD at midspan is most nearly:",
  (F8, f"R = 15 kips. Section through midspan, moments about the bottom-center joint: F(10) = 15(20) − 10(10), F = {F8:.0f} kips (compression)."),
  [(R8, "This is the support reaction, not the chord force."),
   (F8 * math.sqrt(2), "This multiplies by √2, as for a diagonal; the chord is horizontal."),
   (R8 * 2 * p / h, "This leaves out the 10 kip load at the first interior joint when summing moments.")],
  f"""By symmetry each reaction is \\(30/2 = 15\\) kips. Cut through CD and take moments about the bottom-chord joint directly below midspan (where the other cut members meet):

\\[F_{{CD}}(10) = 15(20) - 10(10) = 200 \\quad\\Rightarrow\\quad F_{{CD}} = {F8:.0f}\\ \\text{{kips (compression)}}\\]

The top chord of a simply supported truss is in compression, like the top of a beam.""",
  unit="kips (C)", figure="str-truss.svg")

# 9. Three-hinged arch thrust
L9, h9, w9 = 40, 16, 2
H9 = w9 * L9 ** 2 / (8 * h9)
q(9, ANA, 4,
  "A symmetric three-hinged arch spans 40 ft between pinned supports at the same level and has a rise of 16 ft to the crown hinge. It carries a uniform load of 2 kip/ft over the full span. The horizontal thrust at each support is most nearly:",
  (H9, f"H = wL²/(8h) = 2(40)²/(8 × 16) = {H9:.0f} kips."),
  [(w9 * L9 / 2, "This is the vertical reaction, wL/2."),
   (w9 * L9 ** 2 / (8 * h9 / 2), "This uses half the rise; h is the full rise to the crown hinge."),
   (w9 * L9 ** 2 / (16 * h9), "This takes moments of only half the half-span load.")],
  f"""Each vertical reaction is \\(wL/2 = 40\\) kips. Cut at the crown hinge (M = 0) and take moments of the left half about it:

\\[H h = V\\frac{{L}}{{2}} - w\\frac{{L}}{{2}}\\cdot\\frac{{L}}{{4}} \\quad\\Rightarrow\\quad H = \\frac{{wL^2}}{{8h}} = \\frac{{2(40)^2}}{{8(16)}} = {H9:.0f}\\ \\text{{kips}}\\]

The thrust is the simple-beam midspan moment, \\(wL^2/8 = 400\\) kip-ft, divided by the rise.""",
  unit="kips")

# =====================================================================
# Deflection of determinate structures
# =====================================================================

# 10. Cantilever tip deflection
P10, L10, E, I10 = 10, 144, 29_000, 500
d10 = P10 * L10 ** 3 / (3 * E * I10)
q(10, DEF, 3,
  "A 12 ft steel cantilever (E = 29,000 ksi, I = 500 in⁴) carries a 10 kip load at its free end. The tip deflection is most nearly:",
  (d10, f"δ = PL³/(3EI) = 10(144)³/[3(29,000)(500)] = {d10:.3f} in."),
  [(P10 * L10 ** 3 / (8 * E * I10), "This uses the 8EI of a uniformly loaded cantilever."),
   (P10 * L10 ** 3 / (48 * E * I10), "This uses PL³/(48EI), the simply supported beam with a midspan load."),
   (P10 * 12 ** 3 / (3 * E * I10), "This uses L in feet with E and I in inches.")],
  f"""\\[\\delta = \\frac{{PL^3}}{{3EI}} = \\frac{{10(144)^3}}{{3(29{{,}}000)(500)}} = {d10:.3f}\\ \\text{{in}}\\]

Keep units consistent: L = 12 ft = 144 in.""",
  unit="in", fmt=lambda x: f"{x:.3g}")

# 11. Truss deflection by virtual work
mem = [("AB", 30, 1.0, 120), ("BC", -20, -0.5, 160), ("CD", 25, 0.8, 200)]
A11 = 2
sum_nNL = sum(N * n * L for _, N, n, L in mem)
d11 = sum_nNL / (A11 * E)
q(11, DEF, 5,
  "A truss joint deflection is found by virtual work. Every member has A = 2 in² and E = 29,000 ksi, and only three members carry force under both the real loads (N) and the unit load (n): AB, N = +30 kips, n = +1.0, L = 120 in; BC, N = −20 kips, n = −0.5, L = 160 in; CD, N = +25 kips, n = +0.8, L = 200 in. The joint deflection is most nearly:",
  (d11, f"Σ nNL = 3,600 + 1,600 + 4,000 = {sum_nNL:,} kip-in; Δ = {sum_nNL:,}/(2 × 29,000) = {d11:.3f} in."),
  [((3600 - 1600 + 4000) / (A11 * E), "This drops a sign: (−20)(−0.5) is positive, so BC adds to the deflection."),
   (sum(N * L for _, N, n, L in mem) / (A11 * E), "This leaves out the unit-load forces n; each term is n × N × L."),
   (sum_nNL / 12 / (A11 * E), "This divides the lengths by 12, using feet with E in ksi and A in in².")],
  f"""\\[\\Delta = \\sum \\frac{{nNL}}{{AE}} = \\frac{{(1.0)(30)(120) + (-0.5)(-20)(160) + (0.8)(25)(200)}}{{2(29{{,}}000)}} = \\frac{{{sum_nNL:,}}}{{58{{,}}000}} = {d11:.3f}\\ \\text{{in}}\\]

A positive result means the joint moves in the direction of the unit load.""",
  unit="in", fmt=lambda x: f"{x:.3g}")

# 12. Simply supported beam deflection
w12, L12, I12 = 1.5 / 12, 360, 800
d12 = 5 * w12 * L12 ** 4 / (384 * E * I12)
q(12, DEF, 3,
  "A 30 ft simply supported steel beam (E = 29,000 ksi, I = 800 in⁴) carries a uniform service live load of 1.5 kip/ft. The midspan deflection is most nearly:",
  (d12, f"w = 0.125 kip/in, L = 360 in: δ = 5wL⁴/(384EI) = {d12:.2f} in (more than L/360 = 1.0 in)."),
  [(5 * 1.5 * L12 ** 4 / (384 * E * I12), "This leaves w in kip/ft while L is in inches."),
   (1.5 * 30 * L12 ** 3 / (48 * E * I12), "This lumps the load into one midspan force, wL, and uses PL³/(48EI)."),
   (w12 * L12 ** 4 / (8 * E * I12), "This uses wL⁴/(8EI), the cantilever formula.")],
  f"""\\[\\delta = \\frac{{5wL^4}}{{384EI}} = \\frac{{5(0.125)(360)^4}}{{384(29{{,}}000)(800)}} = {d12:.2f}\\ \\text{{in}}\\]

The live-load limit L/360 = 360/360 = 1.0 in, so this beam fails the serviceability check.""",
  unit="in", fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Column analysis
# =====================================================================

q(13, COL, 2,
  "A 20 ft column is fixed at its base and pinned at its top, with no sidesway. Using the AISC recommended design value of K, the effective length is:",
  (0.8 * 20, "The recommended K for fixed–pinned is 0.80, so KL = 0.80(20) = 16 ft."),
  [(0.7 * 20, "This uses the theoretical K = 0.7; AISC recommends 0.80 because real bases are not perfectly fixed."),
   (0.65 * 20, "This uses K = 0.65, the recommended fixed–fixed value; the top is pinned, not fixed."),
   (0.5 * 20, "This uses K = 0.5, the theoretical fixed–fixed value.")],
  """| End conditions | Theoretical K | Recommended K |
|---|---|---|
| Fixed–fixed | 0.5 | 0.65 |
| Fixed–pinned | 0.7 | **0.80** |
| Pinned–pinned | 1.0 | 1.0 |
| Fixed–free | 2.0 | 2.1 |

\\[KL = 0.80(20) = 16\\ \\text{ft}\\]""",
  unit="ft", fmt=lambda x: f"{x:g}")

KL14, rx, ry = 16 * 12, 4.35, 2.54
q(14, COL, 3,
  "A W10×49 column (rx = 4.35 in, ry = 2.54 in) has an effective length of 16 ft about both axes. Its governing slenderness ratio is most nearly:",
  (KL14 / ry, f"KL/r is largest about the weak axis: 192/2.54 = {KL14 / ry:.1f}."),
  [(KL14 / rx, "This uses the strong-axis r; the column buckles about the axis with the larger KL/r."),
   (16 / ry, "This uses KL in feet with r in inches."),
   (20 * 12 / ry, "This uses a 20 ft length; the given effective length is 16 ft.")],
  f"""\\[\\frac{{KL}}{{r_y}} = \\frac{{16(12)}}{{2.54}} = {KL14 / ry:.1f}, \\qquad \\frac{{KL}}{{r_x}} = \\frac{{192}}{{4.35}} = {KL14 / rx:.1f}\\]

With the same KL about both axes, the weak (y) axis governs. Bracing the weak axis at midheight would halve its KL.""",
  fmt=lambda x: f"{x:.1f}")

slr, Fy = 140, 50
Fe = math.pi ** 2 * E / slr ** 2
Fcr = 0.877 * Fe
q(15, COL, 5,
  "An A992 steel column (Fy = 50 ksi, E = 29,000 ksi) has a governing slenderness ratio KL/r = 140. Using the AISC flexural buckling equations, the nominal critical stress Fcr is most nearly:",
  (Fcr, f"Fe = π²E/140² = {Fe:.1f} ksi. KL/r > 4.71√(E/Fy) = 113, so the buckling is elastic: Fcr = 0.877Fe = {Fcr:.1f} ksi."),
  [(Fe, "This is the Euler stress Fe; AISC reduces it to 0.877Fe for initial crookedness."),
   (0.658 ** (Fy / Fe) * Fy, "This uses the inelastic equation; KL/r = 140 is above the 4.71√(E/Fy) = 113 limit."),
   (0.9 * Fcr, "This is the design stress φFcr; the question asks for the nominal Fcr.")],
  f"""\\[F_e = \\frac{{\\pi^2 E}}{{(KL/r)^2}} = \\frac{{\\pi^2(29{{,}}000)}}{{140^2}} = {Fe:.1f}\\ \\text{{ksi}}\\]

\\[4.71\\sqrt{{E/F_y}} = 4.71\\sqrt{{29{{,}}000/50}} = 113 < 140 \\quad\\Rightarrow\\quad F_{{cr}} = 0.877F_e = {Fcr:.1f}\\ \\text{{ksi}}\\]

The design strength is \\(\\phi_c F_{{cr}} A_g\\) with \\(\\phi_c = 0.90\\).""",
  unit="ksi", fmt=lambda x: f"{x:.1f}")

# =====================================================================
# Indeterminate structures
# =====================================================================

w16, L16 = 2, 24
q(16, IND, 3,
  "A 24 ft propped cantilever (fixed at one end, simply supported at the other) carries a uniform load of 2 kip/ft. The reaction at the simple support is:",
  (3 * w16 * L16 / 8, "R = 3wL/8 = 3(2)(24)/8 = 18 kips."),
  [(w16 * L16 / 2, "This is wL/2, the simple-beam reaction; the fixed end takes more of the load."),
   (5 * w16 * L16 / 8, "This is the reaction at the fixed end, 5wL/8."),
   (w16 * L16, "This is the total load on the beam, wL.")],
  """Remove the prop and restore compatibility: the cantilever's tip deflection under w, \\(wL^4/8EI\\), must be cancelled by the prop's \\(RL^3/3EI\\):

\\[R = \\frac{3wL}{8} = \\frac{3(2)(24)}{8} = 18\\ \\text{kips}\\]

The fixed end carries \\(5wL/8 = 30\\) kips and a moment of \\(wL^2/8 = 144\\) kip-ft.""",
  unit="kips", fmt=lambda x: f"{x:g}")

w17, L17 = 3, 20
q(17, IND, 2,
  "A 20 ft beam fixed at both ends carries a uniform load of 3 kip/ft. The moment at each fixed end is:",
  (w17 * L17 ** 2 / 12, "FEM = wL²/12 = 3(400)/12 = 100 kip-ft."),
  [(w17 * L17 ** 2 / 8, "This is wL²/8, the simple-span midspan moment."),
   (w17 * L17 ** 2 / 24, "This is wL²/24, the midspan moment of the fixed-fixed beam."),
   (w17 * L17 ** 2 / 2, "This is wL²/2, the fixed-end moment of a cantilever.")],
  """\\[M_{end} = \\frac{wL^2}{12} = \\frac{3(20)^2}{12} = 100\\ \\text{kip-ft}, \\qquad M_{mid} = \\frac{wL^2}{24} = 50\\ \\text{kip-ft}\\]

The two add to the simple-beam value: 100 + 50 = 150 = wL²/8.""",
  unit="kip-ft", fmt=lambda x: f"{x:g}")

w18, L18 = 1.5, 20
q(18, IND, 3,
  "A continuous beam has two equal 20 ft spans and carries a uniform load of 1.5 kip/ft on both spans. The reaction at the interior support is:",
  (1.25 * w18 * L18, "R = 1.25wL = 1.25(1.5)(20) = 37.5 kips."),
  [(w18 * L18, "This treats the spans as two simple beams (wL/2 from each); continuity puts more load on the middle support."),
   (0.375 * w18 * L18, "This is an end reaction, 0.375wL."),
   (2 * w18 * L18, "This is the total load on both spans.")],
  """For two equal spans under full uniform load:

- End reactions: \\(0.375wL = 11.25\\) kips each.
- Interior reaction: \\(1.25wL = 37.5\\) kips.
- Moment over the interior support: \\(-wL^2/8 = -75\\) kip-ft.

Check: \\(2(11.25) + 37.5 = 60 = 1.5(40)\\).""",
  unit="kips", fmt=lambda x: f"{x:g}")

# =====================================================================
# Steel design
# =====================================================================

b19, t19, Fy19, Fu19, db = 8, 0.5, 36, 58, 1.0
Ag = b19 * t19
An = (b19 - 2 * (db + 0.125)) * t19
yld, rup = 0.9 * Fy19 * Ag, 0.75 * Fu19 * An
q(19, STEEL_D, 4,
  "An 8 in × ½ in A36 plate (Fy = 36 ksi, Fu = 58 ksi) is a tension member connected by two 1 in diameter bolts in one row across its width, using standard holes. Taking U = 1.0, the LRFD design tensile strength is most nearly:",
  (min(yld, rup), f"Yielding: 0.90(36)(4.0) = {yld:.0f} kips. Rupture: An = (8 − 2 × 1.125)(0.5) = {An:.3f} in², 0.75(58)({An:.3f}) = {rup:.0f} kips, which governs."),
  [(yld, "This is gross-section yielding; net-section rupture is smaller here."),
   (Fy19 * Ag, "This is the nominal yield strength, FyAg, without φ = 0.90."),
   (Fu19 * An, "This is the nominal rupture strength, FuAe, without φ = 0.75.")],
  f"""Check both limit states and take the smaller:

\\[\\phi P_n = 0.90F_yA_g = 0.90(36)(8 \\times 0.5) = {yld:.1f}\\ \\text{{kips}}\\]

\\[A_n = \\left[8 - 2(1 + \\tfrac18)\\right](0.5) = {An:.3f}\\ \\text{{in}}^2, \\qquad \\phi P_n = 0.75F_uA_e = 0.75(58)({An:.3f}) = {rup:.1f}\\ \\text{{kips}}\\]

Rupture governs: **{min(yld, rup):.0f} kips**. A bolt hole is taken 1/8 in larger than the bolt.""",
  unit="kips")

Zx, Sx = 101, 88.9
Mp = 0.9 * 50 * Zx / 12
q(20, STEEL_D, 3,
  "A W18×50 beam of A992 steel (Fy = 50 ksi, Zx = 101 in³, Sx = 88.9 in³) has continuous lateral support and a compact section. Its LRFD design flexural strength is most nearly:",
  (Mp, f"φMn = φFyZx = 0.90(50)(101)/12 = {Mp:.0f} kip-ft."),
  [(0.9 * 50 * Sx / 12, "This uses Sx; a compact, fully braced beam reaches the plastic moment, FyZx."),
   (50 * Zx / 12, "This is the nominal Mp without φ = 0.90."),
   (0.9 * 36 * Zx / 12, "This uses Fy = 36 ksi (A36); A992 steel has Fy = 50 ksi.")],
  f"""With full lateral support (\\(L_b \\le L_p\\)) and a compact section, the beam reaches its plastic moment:

\\[\\phi M_n = \\phi F_y Z_x = 0.90(50)(101) = 4{{,}}545\\ \\text{{kip-in}} = {Mp:.0f}\\ \\text{{kip-ft}}\\]""",
  unit="kip-ft")

w21, L21 = 0.25, 10
Rw = 0.75 * 0.6 * 70 * 0.707 * w21 * L21
q(21, STEEL_D, 4,
  "A ¼ in fillet weld made with E70 electrodes has a total length of 10 in. Its LRFD design strength (load in the direction of the weld axis) is most nearly:",
  (Rw, f"φRn = 0.75(0.60)(70)(0.707 × 0.25)(10) = {Rw:.1f} kips."),
  [(0.75 * 0.6 * 70 * w21 * L21, "This uses the leg size as the throat; the effective throat is 0.707 × leg."),
   (0.75 * 70 * 0.707 * w21 * L21, "This leaves out the 0.60 factor on FEXX."),
   (0.9 * 0.6 * 70 * 0.707 * w21 * L21, "This uses φ = 0.90; welds use φ = 0.75.")],
  f"""\\[\\phi R_n = \\phi(0.60F_{{EXX}})(0.707w)L = 0.75(0.60)(70)(0.707)(0.25)(10) = {Rw:.1f}\\ \\text{{kips}}\\]

A handy figure: each 1/16 in of E70 fillet weld is worth \\(0.75(0.6)(70)(0.707)/16 = 1.39\\) kips per inch.""",
  unit="kips", fmt=lambda x: f"{x:.1f}")

Ab = math.pi * 0.75 ** 2 / 4
Rb = 0.75 * 54 * Ab * 4
q(22, STEEL_D, 3,
  "A lap splice uses four ¾ in diameter Group A (A325) bolts in single shear with threads included in the shear plane (Fnv = 54 ksi). The LRFD design shear strength of the bolt group is most nearly:",
  (Rb, f"Ab = π(0.75)²/4 = {Ab:.3f} in²; φRn = 0.75(54)({Ab:.3f})(4) = {Rb:.1f} kips."),
  [(2 * Rb, "This counts two shear planes per bolt; a lap splice is in single shear."),
   (54 * Ab * 4, "This is the nominal strength without φ = 0.75."),
   (0.75 * 68 * Ab * 4, "This uses Fnv = 68 ksi, the value with threads excluded from the shear plane.")],
  f"""\\[\\phi R_n = \\phi F_{{nv}} A_b \\times (\\text{{bolts}}) \\times (\\text{{shear planes}}) = 0.75(54)(0.442)(4)(1) = {Rb:.1f}\\ \\text{{kips}}\\]

Bearing and tearout at the holes must also be checked.""",
  unit="kips", fmt=lambda x: f"{x:.1f}")

# =====================================================================
# Reinforced concrete design
# =====================================================================

b, d, As, fy, fc = 12, 20, 3.0, 60, 4
a = As * fy / (0.85 * fc * b)
c = a / 0.85
et = 0.003 * (d - c) / c
Mn = As * fy * (d - a / 2) / 12
q(23, RC, 5,
  "A rectangular beam has b = 12 in, d = 20 in and As = 3.0 in² of Grade 60 steel, with f′c = 4,000 psi. Its design moment strength φMn is most nearly:",
  (0.9 * Mn, f"a = 3.0(60)/[0.85(4)(12)] = {a:.2f} in; εt = {et:.4f} > 0.005, so φ = 0.90; φMn = 0.90(3.0)(60)(20 − {a / 2:.2f})/12 = {0.9 * Mn:.0f} kip-ft."),
  [(0.9 * As * fy * (d - a) / 12, "This uses d − a; the compression resultant acts at a/2 from the top."),
   (Mn, "This is the nominal Mn without φ = 0.90."),
   (0.9 * As * fy * d / 12, "This uses d as the lever arm, ignoring the depth of the stress block.")],
  f"""\\[a = \\frac{{A_s f_y}}{{0.85f'_c b}} = \\frac{{3.0(60)}}{{0.85(4)(12)}} = {a:.2f}\\ \\text{{in}}, \\qquad c = \\frac{{a}}{{\\beta_1}} = \\frac{{{a:.2f}}}{{0.85}} = {c:.2f}\\ \\text{{in}}\\]

\\[\\varepsilon_t = 0.003\\frac{{d - c}}{{c}} = {et:.4f} > 0.005 \\quad\\Rightarrow\\quad \\text{{tension-controlled}},\\ \\phi = 0.90\\]

\\[\\phi M_n = 0.90A_s f_y\\left(d - \\frac{{a}}{{2}}\\right) = 0.90(3.0)(60)(20 - {a / 2:.2f}) = {0.9 * Mn * 12:,.0f}\\ \\text{{kip-in}} = {0.9 * Mn:.0f}\\ \\text{{kip-ft}}\\]""",
  unit="kip-ft")

b24, d24 = 14, 22
Vc = 2 * math.sqrt(4000) * b24 * d24 / 1000
q(24, RC, 3,
  "A rectangular beam has bw = 14 in and d = 22 in, with normal-weight concrete of f′c = 4,000 psi. Using the simplified ACI expression, the design shear strength provided by the concrete, φVc, is most nearly:",
  (0.75 * Vc, f"Vc = 2√4,000(14)(22) = {Vc * 1000:,.0f} lb = {Vc:.1f} kips; φVc = 0.75({Vc:.1f}) = {0.75 * Vc:.1f} kips."),
  [(Vc, "This is the nominal Vc without φ = 0.75."),
   (0.75 * 2 * math.sqrt(4) * b24 * d24 / 1000, "This puts f′c in ksi under the root; the 2√f′c expression needs psi."),
   (0.9 * Vc, "This uses φ = 0.90; shear uses φ = 0.75.")],
  f"""\\[V_c = 2\\lambda\\sqrt{{f'_c}}\\,b_w d = 2(1.0)\\sqrt{{4{{,}}000}}(14)(22) = {Vc * 1000:,.0f}\\ \\text{{lb}} = {Vc:.1f}\\ \\text{{kips}}\\]

\\[\\phi V_c = 0.75({Vc:.1f}) = {0.75 * Vc:.1f}\\ \\text{{kips}}\\]

Stirrups are required where \\(V_u > \\phi V_c/2\\).""",
  unit="kips", fmt=lambda x: f"{x:.3g}")

Ag25, Ast, fc25 = 16 * 16, 8.0, 5
P0 = 0.85 * fc25 * (Ag25 - Ast) + fy * Ast
q(25, RC, 4,
  "A 16 in × 16 in tied column has eight No. 9 bars (Ast = 8.0 in²), f′c = 5,000 psi and fy = 60,000 psi. Its maximum design axial strength φPn,max is most nearly:",
  (0.8 * 0.65 * P0, f"P₀ = 0.85(5)(256 − 8) + 60(8) = {P0:,.0f} kips; φPn,max = 0.80(0.65)({P0:,.0f}) = {0.8 * 0.65 * P0:.0f} kips."),
  [(0.8 * 0.65 * (0.85 * fc25 * Ag25 + fy * Ast), "This uses the gross area for the concrete without subtracting the steel area."),
   (0.65 * P0, "This leaves out the 0.80 factor that caps the strength of a tied column for accidental eccentricity."),
   (P0, "This is the nominal P₀ with neither φ nor the 0.80 factor.")],
  f"""\\[P_0 = 0.85f'_c(A_g - A_{{st}}) + f_yA_{{st}} = 0.85(5)(256 - 8) + 60(8) = {P0:,.0f}\\ \\text{{kips}}\\]

\\[\\phi P_{{n,max}} = 0.80\\phi P_0 = 0.80(0.65)({P0:,.0f}) = {0.8 * 0.65 * P0:.0f}\\ \\text{{kips}}\\]

Tied columns use φ = 0.65 and 0.80; spiral columns use φ = 0.75 and 0.85. The steel ratio, 8/256 = 3.1%, is within the 1–8% limits.""",
  unit="kips")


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
