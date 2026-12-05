"""Build the Mechanics of Materials question bank (question_bank/mom_batch1.json) and its
figures (static/figures/mom/mom-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_mom.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "mom"
OUT = ROOT / "question_bank" / "mom_batch1.json"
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


def _entry(num, skill, score, stem, explanation, figure):
    entry = {
        "id": f"MOM-{num:04d}", "section": "FEC", "domain": "MOM", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"mom/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"MOM-{num:04d}: choices must differ after rounding: {texts}"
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
# Drawing helpers (as in build_stat.py)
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


def wall(x, y1, y2):
    return "\n".join([hatch(x - 12, y1, 12, y2 - y1), line(x, y1, x, y2)])


def force(x1, y1, x2, y2, label="", dx=0, dy=0, anchor="middle"):
    parts = [arrow(x1, y1, x2, y2, 1.8)]
    if label:
        parts.append(text(x1 + dx, y1 + dy, label, anchor))
    return "\n".join(parts)


def dist_load(x1, x2, y, h1, h2, n=8):
    parts = [line(x1, y - h1, x2, y - h2, "thin")]
    for k in range(n + 1):
        x = x1 + (x2 - x1) * k / n
        h = h1 + (h2 - h1) * k / n
        if h > 3:
            parts.append(arrow(x, y - h, x, y - 1, 1.1))
    return "\n".join(parts)


def beam(x1, x2, y, h=12):
    return rect(x1, y, x2 - x1, h, STEEL)


# =====================================================================
# Shear and moment diagrams
# =====================================================================

# 1. Simply supported beam, center load
P1, L1 = 40, 8
s = 36
ax, by = 50, 120
FIGURES["mom-ss-center.svg"] = svg(420, 220,
    beam(ax, ax + L1 * s, by), pin(ax, by + 12), roller(ax + L1 * s, by + 12),
    force(ax + L1 * s / 2, by - 64, ax + L1 * s / 2, by - 2), text(ax + L1 * s / 2, by - 70, "40 kN"),
    text(ax - 4, by + 50, "A"), text(ax + L1 * s + 4, by + 52, "B"),
    hdim(by + 66, ax, ax + L1 * s / 2, "4 m", below=True), hdim(by + 66, ax + L1 * s / 2, ax + L1 * s, "4 m", below=True))
q(1, "Shear and moment diagrams", 2,
  "The 8 m simply supported beam shown carries a 40 kN load at midspan. The maximum bending moment is:",
  (P1 * L1 / 4, "Each reaction is 20 kN; M_max = 20(4) = 80 kN·m (PL/4)."),
  [(P1 * L1 / 8, "This is PL/8, the fixed-end moment of a fixed-fixed beam, not the simply supported value."),
   (P1 * L1 / 2, "This uses PL/2; the reaction is P/2, so M = (P/2)(L/2) = PL/4."),
   (P1 * L1, "This multiplies the load by the full span.")],
  """Reactions are 20 kN each. The moment peaks under the load:

\\[M_{max} = R_A \\cdot \\frac{L}{2} = 20(4) = 80\\ \\text{kN-m} = \\frac{PL}{4}\\]

The shear diagram is +20 kN to midspan and −20 kN after; the moment diagram is a triangle.""",
  unit="kN·m", figure="mom-ss-center.svg")

# 2. Uniform load
w2, L2 = 3, 20
q(2, "Shear and moment diagrams", 2,
  "A 20 ft simply supported beam carries a uniform load of 3 kips/ft over its full length. The maximum bending moment is:",
  (w2 * L2 ** 2 / 8, "M_max = wL²/8 = 3(400)/8 = 150 kip·ft."),
  [(w2 * L2 ** 2, "This uses wL² without the 1/8."),
   (w2 * L2 ** 2 / 4, "This uses wL²/4; the simply supported value is wL²/8."),
   (w2 * L2 ** 2 / 2, "This is wL²/2, the fixed-end moment of a cantilever with this load.")],
  """\\[M_{max} = \\frac{wL^2}{8} = \\frac{3(20)^2}{8} = 150\\ \\text{kip-ft}\\]

It occurs at midspan, where the shear crosses zero. Check by the area method: the shear-diagram area from the support to midspan is \\(\\tfrac12(30)(10) = 150\\). ✓""",
  unit="kip·ft")

# 3. Cantilever: maximum shear
w3, L3, P3 = 4, 3, 6
s = 80
wx, by = 50, 120
FIGURES["mom-cantilever.svg"] = svg(380, 210,
    wall(wx, by - 50, by + 62), beam(wx, wx + L3 * s, by),
    dist_load(wx, wx + L3 * s, by, 22, 22, 10), text(wx + L3 * s / 2, by - 30, "4 kN/m"),
    force(wx + L3 * s - 1, by - 80, wx + L3 * s - 1, by - 1), text(wx + L3 * s - 1, by - 86, "6 kN"),
    hdim(by + 44, wx, wx + L3 * s, "3 m", below=True))
q(3, "Shear and moment diagrams", 3,
  "The 3 m cantilever shown carries a uniform load of 4 kN/m and a 6 kN load at its free end. The maximum shear force in the beam is:",
  (w3 * L3 + P3, "At the wall, V = 4(3) + 6 = 18 kN."),
  [(P3, "This is the shear just at the free end, under the point load."),
   (w3 * L3, "This includes only the uniform load."),
   (w3 * L3 ** 2 / 2 + P3 * L3, "This is the moment at the wall (36 kN·m), not the shear.")],
  """Shear grows from the free end toward the wall as more load accumulates:

\\[V_{max} = 6 + 4(3) = 18\\ \\text{kN} \\ (\\text{at the wall})\\]

The moment at the wall is \\(4(3)(1.5) + 6(3) = 36\\) kN-m.""",
  unit="kN", figure="mom-cantilever.svg")

# 4. Location of maximum moment, partial uniform load
w4, L4, a4 = 6, 10, 5
RA4 = w4 * a4 * (L4 - a4 / 2) / L4
x4 = RA4 / w4
M4 = RA4 * x4 - w4 * x4 ** 2 / 2
s = 30
ax, by = 50, 120
FIGURES["mom-partial.svg"] = svg(420, 220,
    beam(ax, ax + L4 * s, by), pin(ax, by + 12), roller(ax + L4 * s, by + 12),
    dist_load(ax, ax + a4 * s, by, 26, 26, 8), text(ax + a4 * s / 2, by - 34, "6 kN/m"),
    text(ax - 4, by + 50, "A"), text(ax + L4 * s + 4, by + 52, "B"),
    hdim(by + 66, ax, ax + a4 * s, "5 m", below=True), hdim(by + 66, ax + a4 * s, ax + L4 * s, "5 m", below=True))
q(4, "Shear and moment diagrams", 5,
  "The 10 m simply supported beam shown carries 6 kN/m over its left half only. The maximum bending moment occurs at a distance from A of most nearly:",
  (x4, f"R_A = 30(7.5)/10 = 22.5 kN; V = 22.5 − 6x = 0 at x = {x4:.2f} m."),
  [(L4 - a4 / 2, "This is the distance from B to the load's resultant; the maximum moment is where the shear is zero."),
   (L4 / 2, "This is midspan, where the maximum moment would be only for a symmetric load."),
   (L4 - x4, "This measures the zero-shear point from B instead of A.")],
  f"""Reactions: \\(\\Sigma M_B = 0\\): \\(10R_A = 30(7.5)\\), so \\(R_A = 22.5\\) kN (and \\(R_B = 7.5\\) kN).

Within the loaded part, \\(V(x) = 22.5 - 6x\\). The moment is maximum where \\(V = 0\\):

\\[x = \\frac{{22.5}}{{6}} = {x4:.2f}\\ \\text{{m}}, \\qquad M_{{max}} = 22.5({x4:.2f}) - \\frac{{6({x4:.2f})^2}}{{2}} = {M4:.1f}\\ \\text{{kN-m}}\\]""",
  unit="m", figure="mom-partial.svg", fmt=lambda x: f"{x:.2f}")

# 5. Overhang: negative moment at the support
P5, Lab, ov = 10, 6, 2
s = 40
ax, by = 50, 120
FIGURES["mom-overhang.svg"] = svg(420, 220,
    beam(ax, ax + (Lab + ov) * s, by), pin(ax, by + 12), roller(ax + Lab * s, by + 12),
    force(ax + (Lab + ov) * s - 2, by - 60, ax + (Lab + ov) * s - 2, by - 2), text(ax + (Lab + ov) * s - 2, by - 66, "10 kN"),
    text(ax - 4, by + 50, "A"), text(ax + Lab * s + 4, by + 52, "B"),
    hdim(by + 66, ax, ax + Lab * s, "6 m", below=True), hdim(by + 66, ax + Lab * s, ax + (Lab + ov) * s, "2 m", below=True))
q(5, "Shear and moment diagrams", 4,
  "The beam shown has supports at A and B, 6 m apart, and a 10 kN load at the end of a 2 m overhang. The magnitude of the maximum bending moment is:",
  (P5 * ov, "The maximum moment is at B: M = −10(2) = −20 kN·m (hogging)."),
  [(P5, "This is the load itself, not a moment."),
   (P5 * (Lab + ov) / Lab, "This is the reaction at B, 13.3 kN, not a moment."),
   (P5 * (Lab + ov), "This takes the moment about A; the internal moment at B uses only the overhang to its right.")],
  """Cut the beam just at B and look to the right: only the 10 kN load, 2 m away.

\\[M_B = -10(2) = -20\\ \\text{kN-m}\\]

Between A and B the moment varies linearly from 0 at A to −20 kN-m at B (the reaction at A acts downward, 3.33 kN), so the beam bends with tension on top everywhere.""",
  unit="kN·m", figure="mom-overhang.svg")

# 6. Shape of the diagrams
text_q(6, "Shear and moment diagrams", 2,
  "Along a beam segment with no distributed load (only point loads at its ends), the shear diagram and moment diagram are:",
  [("Shear constant; moment linear", True,
    "With w = 0, dV/dx = 0 so V is constant, and dM/dx = V is constant, so M is a straight line."),
   ("Shear linear; moment parabolic", False,
    "This is the pattern under a uniform load: dV/dx = −w is constant, so V is linear and M is parabolic."),
   ("Shear zero; moment zero", False,
    "Shear and moment are generally nonzero between loads; only their slopes follow from the loading."),
   ("Shear constant; moment constant", False,
    "M is constant only where V = 0, for example between two equal symmetric loads (pure bending).")],
  """The load–shear–moment relationships:

\\[\\frac{dV}{dx} = -w, \\qquad \\frac{dM}{dx} = V\\]

With \\(w = 0\\), V is constant and M is linear. Under a uniform load, V is linear and M parabolic; under a linearly varying load, V is parabolic and M cubic. A point load makes a jump in V; an applied couple makes a jump in M.""")

# =====================================================================
# Stresses and strains
# =====================================================================

# 7. Axial stress in a rod
P7, d7 = 50e3, 20
A7 = math.pi * d7 ** 2 / 4
q(7, "Stresses and strains", 2,
  "A 20 mm diameter steel rod carries an axial tensile load of 50 kN. The normal stress in the rod is most nearly:",
  (P7 / A7, f"σ = P/A = 50,000/(π·20²/4) = 50,000/314.2 = {P7 / A7:.0f} MPa."),
  [(P7 / (math.pi * d7 ** 2), "This uses πd² for the area; the area of a circle is πd²/4."),
   (P7 / d7 ** 2, "This uses d² for the area, leaving out π/4."),
   (P7 / (math.pi * (d7 / 2) ** 2 / 4), "This uses the radius in the πd²/4 formula.")],
  f"""\\[A = \\frac{{\\pi d^2}}{{4}} = \\frac{{\\pi (20)^2}}{{4}} = 314.2\\ \\text{{mm}}^2, \\qquad \\sigma = \\frac{{P}}{{A}} = \\frac{{50{{,}}000\\ \\text{{N}}}}{{314.2\\ \\text{{mm}}^2}} = {P7 / A7:.0f}\\ \\text{{MPa}}\\]

N/mm² is the same as MPa, which keeps SI problems simple.""",
  unit="MPa")

# 8. Pin in double shear
P8, d8, t8 = 30e3, 16, 10
A8 = math.pi * d8 ** 2 / 4
FIGURES["mom-clevis.svg"] = svg(420, 220,
    rect(60, 60, 170, 20, STEEL), rect(60, 140, 170, 20, STEEL), poly([(60, 60), (40, 60), (40, 160), (60, 160)], STEEL),
    rect(150, 92, 200, 36, STEEL), rect(190, 50, 20, 120, "#fff"),
    force(350, 110, 400, 110), text(380, 100, "30 kN"), force(40, 110, 0 + 6, 110),
    text(200, 44, "pin, d = 16 mm"), text(275, 150, "plate, 10 mm thick", "start", "s"))
q(8, "Stresses and strains", 3,
  "A 30 kN load is carried through a clevis by a 16 mm diameter pin in double shear, as shown. The average shear stress in the pin is most nearly:",
  (P8 / (2 * A8), f"Two shear planes: τ = P/(2A) = 30,000/(2·201.1) = {P8 / (2 * A8):.1f} MPa."),
  [(P8 / (2 * math.pi * d8 ** 2), "This uses πd² for the pin's area; it is πd²/4."),
   (P8 / A8, "This is single shear; the pin is cut on two planes, so each carries half the load."),
   (P8 / (d8 * t8), "This is the bearing stress on the 10 mm plate, P/(dt), not the pin shear.")],
  f"""In a clevis the pin is sheared on **two** planes, one at each face of the center plate:

\\[\\tau = \\frac{{P}}{{2A}} = \\frac{{30{{,}}000}}{{2(201.1)}} = {P8 / (2 * A8):.1f}\\ \\text{{MPa}}, \\qquad A = \\frac{{\\pi(16)^2}}{{4}} = 201.1\\ \\text{{mm}}^2\\]

The bearing stress on the center plate is \\(P/(dt) = 30{{,}}000/(16 \\times 10) = 188\\) MPa.""",
  unit="MPa", figure="mom-clevis.svg")

# 9. Poisson's ratio: change in diameter
sg9, E9, nu9, d9 = 200, 200e3, 0.3, 50
eps9 = sg9 / E9
q(9, "Stresses and strains", 4,
  "A 50 mm diameter steel bar (E = 200 GPa, ν = 0.3) is loaded to an axial tensile stress of 200 MPa. The decrease in its diameter is most nearly:",
  (nu9 * eps9 * d9, "ε_axial = 200/200,000 = 0.001; ε_lateral = −0.3(0.001) = −0.0003; Δd = 0.0003(50) = 0.015 mm."),
  [(nu9 * sg9 / 20e3 * d9, "This uses E = 20 GPa; 200 GPa is 200,000 MPa."),
   (eps9 * d9, "This uses the axial strain for the diameter; the lateral strain is ν times smaller."),
   (eps9 * d9 / nu9, "This divides by ν instead of multiplying.")],
  """\\[\\varepsilon_{axial} = \\frac{\\sigma}{E} = \\frac{200}{200{,}000} = 0.001, \\qquad \\varepsilon_{lat} = -\\nu\\varepsilon_{axial} = -0.0003\\]

\\[\\Delta d = \\varepsilon_{lat}\\, d = -0.0003(50) = -0.015\\ \\text{mm}\\]

The bar gets longer and thinner.""",
  unit="mm", fmt=lambda x: f"{x:.3g}")

# 10. Thermal stress in a restrained bar
E10, al10, dT10 = 200e3, 12e-6, 40
s10 = E10 * al10 * dT10
q(10, "Stresses and strains", 3,
  "A steel bar (E = 200 GPa, α = 12 × 10⁻⁶ /°C) is fixed between two rigid walls with no initial stress. Its temperature then rises 40°C. The magnitude of the thermal stress is most nearly:",
  (s10, "σ = EαΔT = 200,000(12 × 10⁻⁶)(40) = 96 MPa (compression)."),
  [(al10 * dT10, "This is the free thermal strain, αΔT, not the stress."),
   (0, "This assumes no stress because the length doesn't change; the walls prevent the expansion, which creates the stress."),
   (s10 / 2, "This halves the stress; the full thermal strain is suppressed.")],
  """The walls prevent the free expansion \\(\\alpha\\Delta T L\\), so the bar carries a compressive strain of the same size:

\\[\\sigma = E\\alpha\\Delta T = 200{,}000(12 \\times 10^{-6})(40) = 96\\ \\text{MPa (compression)}\\]

The length and cross-section don't matter.""",
  unit="MPa", fmt=lambda x: "0" if x == 0 else sig(x))

# 11. Torsional shear stress, solid shaft
T11, d11 = 2e6, 50
tau11 = 16 * T11 / (math.pi * d11 ** 3)
q(11, "Stresses and strains", 3,
  "A solid circular shaft of 50 mm diameter transmits a torque of 2 kN·m. The maximum shear stress in the shaft is most nearly:",
  (tau11, f"τ = Tc/J = 16T/(πd³) = 16(2 × 10⁶)/(π·50³) = {tau11:.1f} MPa."),
  [(8 * T11 / (math.pi * d11 ** 3), "This uses πd⁴/16 for J; for a solid shaft J = πd⁴/32."),
   (32 * T11 / (math.pi * d11 ** 3), "This uses c = d; the outer fiber is at c = d/2."),
   (16 * T11 / (math.pi * (d11 / 2) ** 3), "This puts the radius into 16T/(πd³), which needs the diameter.")],
  f"""\\[J = \\frac{{\\pi d^4}}{{32}} = \\frac{{\\pi (50)^4}}{{32}} = {math.pi * 50 ** 4 / 32:,.0f}\\ \\text{{mm}}^4, \\qquad \\tau_{{max}} = \\frac{{Tc}}{{J}} = \\frac{{2 \\times 10^6 (25)}}{{{math.pi * 50 ** 4 / 32:,.0f}}} = {tau11:.1f}\\ \\text{{MPa}}\\]

For a solid shaft this simplifies to \\(\\tau = 16T/(\\pi d^3)\\). Note 2 kN-m = 2 × 10⁶ N-mm.""",
  unit="MPa", fmt=lambda x: f"{x:.1f}" if x < 100 else sig(x))

# 12. Torque from power
hp12, rpm12 = 50, 1750
T12 = 63025 * hp12 / rpm12
q(12, "Stresses and strains", 3,
  "A motor delivers 50 hp to a shaft turning at 1,750 rpm. The torque in the shaft is most nearly:",
  (T12, f"T = 63,025(hp)/rpm = 63,025(50)/1,750 = {T12:,.0f} lb·in."),
  [(T12 / 12, "This is the torque in lb·ft (150), labeled lb·in."),
   (50 * 550 / rpm12 * 12, "This uses rpm as if it were rad/s; convert rpm to rad/s with ω = 2π(rpm)/60."),
   (T12 * 12, "This multiplies by 12 when converting; going from lb·ft to lb·in is ×12, but the value was already in lb·in.")],
  f"""\\[P = T\\omega, \\qquad \\omega = \\frac{{2\\pi(1{{,}}750)}}{{60}} = 183.3\\ \\text{{rad/s}}, \\qquad P = 50(550) = 27{{,}}500\\ \\text{{ft-lb/s}}\\]

\\[T = \\frac{{27{{,}}500}}{{183.3}} = 150.1\\ \\text{{lb-ft}} = {T12:,.0f}\\ \\text{{lb-in}}\\]

The shortcut \\(T\\ (\\text{{lb-in}}) = 63{{,}}025\\,\\text{{hp}}/\\text{{rpm}}\\) gives the same result directly.""",
  unit="lb·in")

# 13. Bending stress in a rectangular beam
b13, h13, M13 = 100, 300, 45e6
S13 = b13 * h13 ** 2 / 6
q(13, "Stresses and strains", 3,
  "A rectangular timber beam 100 mm wide and 300 mm deep carries a maximum bending moment of 45 kN·m about its strong axis. The maximum bending stress is most nearly:",
  (M13 / S13, "S = bh²/6 = 100(300)²/6 = 1.5 × 10⁶ mm³; σ = M/S = 45 × 10⁶/1.5 × 10⁶ = 30 MPa."),
  [(M13 / (b13 * h13 ** 2 / 3), "This uses bh²/3 for the section modulus; it is bh²/6."),
   (M13 * h13 / (b13 * h13 ** 3 / 12), "This uses c = h; the extreme fiber is h/2 from the neutral axis."),
   (M13 / (h13 * b13 ** 2 / 6), "This swaps b and h, which is the weak-axis section modulus.")],
  f"""\\[S = \\frac{{bh^2}}{{6}} = \\frac{{100(300)^2}}{{6}} = 1.5 \\times 10^6\\ \\text{{mm}}^3, \\qquad \\sigma = \\frac{{M}}{{S}} = \\frac{{45 \\times 10^6}}{{1.5 \\times 10^6}} = 30\\ \\text{{MPa}}\\]

Equivalently \\(\\sigma = Mc/I\\) with \\(I = bh^3/12 = 2.25 \\times 10^8\\) mm⁴ and \\(c = 150\\) mm.""",
  unit="MPa", fmt=lambda x: f"{x:g}")

# 14. Maximum transverse shear stress
V14, b14, h14 = 60e3, 100, 300
A14 = b14 * h14
q(14, "Stresses and strains", 4,
  "The same 100 mm × 300 mm beam carries a maximum shear force of 60 kN. The maximum transverse shear stress is most nearly:",
  (1.5 * V14 / A14, "For a rectangle, τ_max = 1.5V/A = 1.5(60,000)/30,000 = 3.0 MPa, at the neutral axis."),
  [(V14 / A14, "This is the average shear, V/A; the maximum in a rectangle is 1.5 times that."),
   (4 * V14 / (3 * A14), "This uses 4V/(3A), the factor for a solid circle."),
   (V14 * (A14 * h14 / 2) / (b14 * h14 ** 3 / 12 * b14), "This uses Q for the whole section about its base; Q is for the area above the neutral axis, about the neutral axis.")],
  """\\[\\tau = \\frac{VQ}{Ib}, \\quad Q = \\left(100 \\times 150\\right)(75) = 1.125 \\times 10^6\\ \\text{mm}^3, \\quad I = \\frac{100(300)^3}{12} = 2.25 \\times 10^8\\ \\text{mm}^4\\]

\\[\\tau_{max} = \\frac{60{,}000(1.125 \\times 10^6)}{2.25 \\times 10^8 (100)} = 3.0\\ \\text{MPa} = 1.5\\frac{V}{A}\\]

The shear stress is largest at the neutral axis and zero at the top and bottom.""",
  unit="MPa", fmt=lambda x: f"{x:.1f}")

# =====================================================================
# Deformations
# =====================================================================

# 15. Axial deformation
P15, L15, A15, E15 = 80e3, 2000, 500, 200e3
d15 = P15 * L15 / (A15 * E15)
q(15, "Deformations", 2,
  "A 2 m long steel bar (E = 200 GPa) with a cross-sectional area of 500 mm² carries an axial load of 80 kN. Its elongation is most nearly:",
  (d15, f"δ = PL/AE = 80,000(2,000)/(500 × 200,000) = {d15:.1f} mm."),
  [(P15 / (A15 * E15), "This is the strain, P/(AE), not the elongation."),
   (d15 / 2, "This uses half the length."),
   (P15 * L15 / (A15 * 20e3), "This uses E = 20 GPa; 200 GPa = 200,000 MPa (N/mm²).")],
  f"""Keep units consistent (N, mm, MPa):

\\[\\delta = \\frac{{PL}}{{AE}} = \\frac{{80{{,}}000(2{{,}}000)}}{{500(200{{,}}000)}} = {d15:.1f}\\ \\text{{mm}}\\]

The stress is 160 MPa, below yield for structural steel, so Hooke's law applies.""",
  unit="mm", fmt=lambda x: f"{x:.2g}" if x < 0.01 else f"{x:.1f}" if x < 10 else f"{x:.0f}")

# 16. Stepped bar
P16, L1_, A1_, L2_, A2_, E16 = 10, 48, 2, 36, 1, 29000
d16 = P16 * (L1_ / A1_ + L2_ / A2_) / E16
FIGURES["mom-stepped.svg"] = svg(440, 170,
    wall(50, 40, 130), rect(50, 60, 190, 50, STEEL), rect(240, 72, 140, 26, STEEL),
    force(380, 85, 430, 85), text(410, 75, "10 kips"),
    text(145, 90, "A = 2 in²"), text(310, 90, "A = 1 in²", cls="s"),
    hdim(140, 50, 240, "4 ft", below=True), hdim(140, 240, 380, "3 ft", below=True))
q(16, "Deformations", 4,
  "The steel bar shown (E = 29,000 ksi) has a 4 ft segment with A = 2 in² and a 3 ft segment with A = 1 in², and carries a 10 kip axial load. Its total elongation is most nearly:",
  (d16, f"δ = (P/E)ΣL/A = (10/29,000)(48/2 + 36/1) = {d16:.4f} in."),
  [(P16 * (4 / A1_ + 3 / A2_) / E16, "This uses the lengths in feet with E in ksi; the lengths must be in inches."),
   (P16 * (L1_ + L2_) / (A1_ * E16), "This uses the larger area for the whole length."),
   (P16 * L2_ / (A2_ * E16), "This includes only the 3 ft segment; both segments stretch.")],
  f"""Add the segments; each carries the full 10 kips:

\\[\\delta = \\sum \\frac{{PL}}{{AE}} = \\frac{{10}}{{29{{,}}000}}\\left(\\frac{{48}}{{2}} + \\frac{{36}}{{1}}\\right) = \\frac{{10(60)}}{{29{{,}}000}} = {d16:.4f}\\ \\text{{in}}\\]

Lengths in inches, force in kips, area in in², E in ksi: consistent.""",
  unit="in", figure="mom-stepped.svg", fmt=lambda x: f"{x:.3g}")

# 17. Angle of twist
T17, L17, d17, G17 = 500e3, 1500, 40, 80e3
J17 = math.pi * d17 ** 4 / 32
phi17 = T17 * L17 / (G17 * J17)
q(17, "Deformations", 4,
  "A 40 mm diameter solid steel shaft (G = 80 GPa), 1.5 m long, carries a torque of 500 N·m. The angle of twist is most nearly:",
  (math.degrees(phi17), f"φ = TL/GJ = 500,000(1,500)/(80,000 × 251,300) = {phi17:.4f} rad = {math.degrees(phi17):.2f}°."),
  [(phi17, "This is the angle in radians, labeled as degrees."),
   (math.degrees(T17 * L17 / (G17 * math.pi * d17 ** 4 / 2)), "This uses the diameter as the radius in J = πr⁴/2."),
   (math.degrees(T17 * L17 / (G17 * math.pi * d17 ** 4 / 16)), "This uses πd⁴/16 for J; for a solid shaft J = πd⁴/32.")],
  f"""\\[J = \\frac{{\\pi (40)^4}}{{32}} = {J17:,.0f}\\ \\text{{mm}}^4, \\qquad \\phi = \\frac{{TL}}{{GJ}} = \\frac{{500{{,}}000(1{{,}}500)}}{{80{{,}}000({J17:,.0f})}} = {phi17:.4f}\\ \\text{{rad}}\\]

\\[\\phi = {phi17:.4f} \\times \\frac{{180}}{{\\pi}} = {math.degrees(phi17):.2f}^\\circ\\]""",
  fmt=lambda x: f"{x:.3g}°" if x >= 0.1 else f"{x:.4f}°")

# 18. Simply supported beam deflection, center load
P18, L18, E18, I18 = 20e3, 6000, 200e3, 80e6
d18 = P18 * L18 ** 3 / (48 * E18 * I18)
q(18, "Deformations", 4,
  "A 6 m simply supported steel beam (E = 200 GPa, I = 80 × 10⁶ mm⁴) carries a 20 kN load at midspan. The midspan deflection is most nearly:",
  (d18, f"δ = PL³/(48EI) = 20,000(6,000)³/(48 × 200,000 × 80 × 10⁶) = {d18:.2f} mm."),
  [(P18 * L18 ** 3 / (192 * E18 * I18), "This uses PL³/(192EI), the value for a beam fixed at both ends."),
   (5 * P18 * L18 ** 3 / (384 * E18 * I18), "This uses 5/384, the uniform-load coefficient, with a point load."),
   (P18 / 1000 * L18 ** 3 / (48 * E18 * I18), "This leaves the load in kN while the other units are N and mm.")],
  f"""From the Handbook beam table (simply supported, center load):

\\[\\delta_{{max}} = \\frac{{PL^3}}{{48EI}} = \\frac{{20{{,}}000(6{{,}}000)^3}}{{48(200{{,}}000)(80 \\times 10^6)}} = {d18:.2f}\\ \\text{{mm}}\\]

That is L/{L18 / d18:.0f}, typical of serviceability limits like L/360 for live load.""",
  unit="mm", fmt=lambda x: f"{x:.3g}")

# 19. Cantilever deflection, uniform load
w19, L19, E19, I19 = 2 / 12, 120, 29000, 300
d19 = w19 * L19 ** 4 / (8 * E19 * I19)
q(19, "Deformations", 5,
  "A 10 ft steel cantilever (E = 29,000 ksi, I = 300 in⁴) carries a uniform load of 2 kips/ft. The deflection at the free end is most nearly:",
  (d19, f"δ = wL⁴/(8EI) with w = 2/12 kip/in and L = 120 in: {d19:.3f} in."),
  [(5 * w19 * L19 ** 4 / (384 * E19 * I19), "This uses 5wL⁴/(384EI), the simply supported beam's midspan deflection."),
   (w19 * L19 * L19 ** 3 / (3 * E19 * I19), "This treats the whole load (20 kips) as a point load at the free end."),
   (2 * L19 ** 4 / (8 * E19 * I19), "This leaves w in kips/ft while L is in inches; w must be 2/12 kip/in.")],
  f"""Convert to kips and inches: \\(w = 2/12 = 0.1667\\) kip/in, \\(L = 120\\) in.

\\[\\delta = \\frac{{wL^4}}{{8EI}} = \\frac{{0.1667(120)^4}}{{8(29{{,}}000)(300)}} = {d19:.3f}\\ \\text{{in}}\\]

Unit mismatches (kips/ft with inches) are the most common error in deflection problems.""",
  unit="in", fmt=lambda x: f"{x:.3g}")

# 20. Euler buckling
E20, I20, L20 = 200e3, 8e6, 4000
Pcr = lambda K: math.pi ** 2 * E20 * I20 / (K * L20) ** 2 / 1000
q(20, "Deformations", 4,
  "A 4 m steel column (E = 200 GPa, I = 8 × 10⁶ mm⁴ about its weak axis) is pinned at both ends. Its Euler critical buckling load is most nearly:",
  (Pcr(1), f"P_cr = π²EI/(KL)² with K = 1: π²(200,000)(8 × 10⁶)/(4,000)² = {Pcr(1):.0f} kN."),
  [(Pcr(2), "This uses K = 2, the value for a column fixed at one end and free at the other."),
   (Pcr(0.7), "This uses K = 0.7, for one end fixed and the other pinned."),
   (Pcr(0.5), "This uses K = 0.5, for both ends fixed.")],
  f"""For pinned–pinned, the effective length factor is \\(K = 1\\):

\\[P_{{cr}} = \\frac{{\\pi^2 EI}}{{(KL)^2}} = \\frac{{\\pi^2(200{{,}}000)(8 \\times 10^6)}}{{(4{{,}}000)^2}} = {Pcr(1) * 1000:,.0f}\\ \\text{{N}} \\approx {Pcr(1):.0f}\\ \\text{{kN}}\\]

Always use the **weak-axis** I (smallest r): the column buckles about the axis that gives the lowest load.""",
  unit="kN")

# =====================================================================
# Combined stresses, principal stresses, and Mohr's circle
# =====================================================================

# 21. Principal stress
sx, sy, txy = 80, -20, 30
c21, R21 = (sx + sy) / 2, math.hypot((sx - sy) / 2, txy)
FIGURES["mom-element.svg"] = svg(380, 260,
    rect(140, 80, 100, 100, STEEL),
    force(240, 130, 300, 130), force(140, 130, 80, 130), text(306, 134, "80 MPa", "start"),
    force(190, 80, 190, 112), force(190, 180, 190, 148), text(190, 58, "20 MPa (compression)"),
    force(150, 74, 230, 74), force(230, 186, 150, 186), force(246, 170, 246, 90), force(134, 90, 134, 170),
    text(254, 98, "τ = 30 MPa", "start"))
q(21, "Combined stresses, principal stresses, and Mohr's circle", 5,
  "An element is in plane stress with σx = 80 MPa (tension), σy = −20 MPa (compression), and τxy = 30 MPa, as shown. The maximum principal stress is most nearly:",
  (c21 + R21, f"Center (80 − 20)/2 = 30, R = √(50² + 30²) = {R21:.1f}; σ₁ = 30 + {R21:.1f} = {c21 + R21:.1f} MPa."),
  [(c21 - R21, "This is the minimum principal stress, σ₂."),
   (R21, "This is the radius of Mohr's circle, the maximum in-plane shear stress."),
   (sx, "This is σx; the shear stress makes the principal stress larger.")],
  f"""\\[\\sigma_{{1,2}} = \\frac{{\\sigma_x + \\sigma_y}}{{2}} \\pm \\sqrt{{\\left(\\frac{{\\sigma_x - \\sigma_y}}{{2}}\\right)^2 + \\tau_{{xy}}^2}} = 30 \\pm \\sqrt{{50^2 + 30^2}} = 30 \\pm {R21:.1f}\\]

\\[\\sigma_1 = {c21 + R21:.1f}\\ \\text{{MPa}}, \\qquad \\sigma_2 = {c21 - R21:.1f}\\ \\text{{MPa}}\\]

On Mohr's circle: center at 30, radius {R21:.1f}.""",
  unit="MPa", figure="mom-element.svg", fmt=lambda x: f"{x:.1f}".replace("-", "−"))

# 22. Maximum in-plane shear
sx2, sy2, t2 = 60, 20, 15
R22 = math.hypot((sx2 - sy2) / 2, t2)
q(22, "Combined stresses, principal stresses, and Mohr's circle", 4,
  "An element has σx = 60 ksi, σy = 20 ksi, and τxy = 15 ksi. The maximum in-plane shear stress is:",
  (R22, "τ_max = √[((60 − 20)/2)² + 15²] = √(400 + 225) = 25 ksi."),
  [((sx2 + sy2) / 2 + R22, "This is the maximum principal stress, σ₁ = 40 + 25."),
   (2 * R22, "This is the diameter of Mohr's circle; the maximum shear is the radius."),
   ((sx2 + sy2) / 2, "This is the average normal stress, the center of Mohr's circle.")],
  """\\[\\tau_{max} = R = \\sqrt{\\left(\\frac{\\sigma_x - \\sigma_y}{2}\\right)^2 + \\tau_{xy}^2} = \\sqrt{20^2 + 15^2} = 25\\ \\text{ksi}\\]

It acts on planes 45° from the principal planes, where the normal stress equals the average, 40 ksi.""",
  unit="ksi", fmt=lambda x: f"{x:g}")

# 23. Thin-walled pressure vessel
p23, r23, t23 = 2, 750, 12
q(23, "Combined stresses, principal stresses, and Mohr's circle", 3,
  "A cylindrical tank with an inside radius of 0.75 m and a wall thickness of 12 mm holds gas at 2 MPa. The hoop (circumferential) stress is most nearly:",
  (p23 * r23 / t23, "σ_hoop = pr/t = 2(750)/12 = 125 MPa."),
  [(p23 * 0.75 / t23, "This uses the radius in meters with the thickness in millimeters."),
   (p23 * r23 / (2 * t23), "This is the longitudinal stress, pr/(2t)."),
   (p23 * 2 * r23 / t23, "This uses the diameter in place of the radius.")],
  """\\[\\sigma_{hoop} = \\frac{pr}{t} = \\frac{2(750)}{12} = 125\\ \\text{MPa}, \\qquad \\sigma_{long} = \\frac{pr}{2t} = 62.5\\ \\text{MPa}\\]

The hoop stress is twice the longitudinal stress, which is why cylinders split lengthwise. Thin-wall theory applies since \\(r/t = 62.5 > 10\\). The Handbook uses the mean radius, r = 750 + 6 = 756 mm, which gives 126 MPa, the same choice.""",
  unit="MPa", fmt=lambda x: f"{x:.3g}")

# 24. Eccentric load on a short post
P24, b24, e24 = 400e3, 200, 30
A24 = b24 ** 2
I24 = b24 ** 4 / 12
sb = P24 * e24 * (b24 / 2) / I24
FIGURES["mom-post.svg"] = svg(400, 290,
    rect(140, 80, 120, 150, STEEL), hatch(100, 230, 200, 8), line(100, 230, 300, 230),
    force(218, 20, 218, 78), text(226, 34, "400 kN", "start"),
    line(200, 70, 200, 236, "dash"), hdim(60, 200, 218, "30 mm"),
    hdim(254, 140, 260, "200 mm × 200 mm", below=True))
q(24, "Combined stresses, principal stresses, and Mohr's circle", 5,
  "A short 200 mm × 200 mm post carries a 400 kN compressive load applied 30 mm from its centroid along one axis, as shown. The maximum compressive stress is most nearly:",
  (P24 / A24 + sb, f"P/A = 10 MPa; Mc/I = 400,000(30)(100)/(1.333 × 10⁸) = {sb:.0f} MPa; σ_max = {P24 / A24 + sb:.0f} MPa."),
  [(P24 / A24 - sb, "This is the minimum stress, on the far side (P/A − Mc/I)."),
   (sb, "This is the bending stress alone."),
   (P24 / A24, "This is P/A alone; the eccentricity adds bending.")],
  f"""An eccentric load equals a centric load plus a moment \\(M = Pe = 400{{,}}000(30) = 12 \\times 10^6\\) N-mm.

\\[\\sigma = \\frac{{P}}{{A}} \\pm \\frac{{Mc}}{{I}} = \\frac{{400{{,}}000}}{{40{{,}}000}} \\pm \\frac{{12 \\times 10^6 (100)}}{{200(200)^3/12}} = 10 \\pm {sb:.0f}\\ \\text{{MPa}}\\]

Maximum {P24 / A24 + sb:.0f} MPa on the loaded side, minimum {P24 / A24 - sb:.0f} MPa (still compression) on the far side. The whole section stays in compression because e = 30 mm is inside the kern (b/6 = 33.3 mm).""",
  unit="MPa", figure="mom-post.svg", fmt=lambda x: f"{x:g}")

# 25. Angle to the principal planes
thp = 0.5 * math.degrees(math.atan2(2 * txy, sx - sy))
q(25, "Combined stresses, principal stresses, and Mohr's circle", 5,
  "For the element of the earlier problem (σx = 80 MPa, σy = −20 MPa, τxy = 30 MPa), the angle from the x axis to the plane of maximum principal stress is most nearly:",
  (thp, f"tan 2θp = 2τxy/(σx − σy) = 60/100, 2θp = 31.0°, θp = {thp:.1f}°."),
  [(thp + 90, "This locates the plane of the minimum principal stress, 90° from the σ₁ plane."),
   (math.degrees(math.atan(txy / (sx - sy))), "This takes tan θp = τxy/(σx − σy), without the double angle."),
   (2 * thp, "This is 2θp, the angle on Mohr's circle; the element rotates half as much.")],
  f"""\\[\\tan 2\\theta_p = \\frac{{2\\tau_{{xy}}}}{{\\sigma_x - \\sigma_y}} = \\frac{{2(30)}}{{80 - (-20)}} = 0.6 \\quad\\Rightarrow\\quad 2\\theta_p = 31.0^\\circ, \\quad \\theta_p = {thp:.1f}^\\circ\\]

Angles on Mohr's circle are **twice** the physical rotation of the element. Since σx > σy and τxy > 0, this angle (counterclockwise from x) locates σ₁.""",
  fmt=lambda x: f"{x:.1f}°")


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
