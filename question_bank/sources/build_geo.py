"""Build the Geotechnical Engineering question bank (question_bank/geo_batch1.json) and its
figures (static/figures/geo/geo-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_geo.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import WATER, arrow, fill, hatch, hdim, line, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "geo"
OUT = ROOT / "question_bank" / "geo_batch1.json"
QUESTIONS = []
FIGURES = {}

CLASS = "Index properties and soil classification"
PHASE = "Phase relations"
TESTS = "Laboratory and field tests"
EFF = "Effective stress"
WALL = "Retaining structures"
SHEAR = "Shear strength"
BEAR = "Bearing capacity"
FDN = "Foundation types"
CONS = "Consolidation and settlement"
SLOPE = "Slope stability"
STAB = "Soil stabilization"

SAND = "#efe2bf"
CLAY = "#d9cbb3"
GW = 9.81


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
    """3 significant figures; powers of ten written as 2.89 × 10⁻⁴."""
    exp = int(math.floor(math.log10(abs(x))))
    if -2 <= exp <= 3:
        return sig(x)
    return f"{x / 10 ** exp:.2f} × 10{str(exp).translate(SUP)}"


def _entry(num, skill, score, stem, explanation, figure):
    entry = {
        "id": f"GEO-{num:04d}", "section": "FEC", "domain": "GEO", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"geo/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"GEO-{num:04d}: choices must differ after rounding: {texts}"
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


pct = lambda x: f"{sig(x)}%"
deg = lambda x: f"{x:.1f}°"
rad = math.radians

# =====================================================================
# Index properties and soil classification
# =====================================================================

D10, D30, D60 = 0.15, 0.5, 2.4
Cc1 = D30 ** 2 / (D10 * D60)
q(1, CLASS, 2,
  "A sand has D10 = 0.15 mm, D30 = 0.50 mm and D60 = 2.4 mm. Its coefficient of curvature (gradation) Cc is most nearly:",
  (Cc1, f"Cc = D30²/(D10 × D60) = 0.25/(0.15 × 2.4) = {Cc1:.2f}."),
  [(D10 * D60 / D30 ** 2, "This inverts the ratio."),
   (D30 / (D10 * D60), "This leaves D30 unsquared."),
   (D60 / D10, "This is the coefficient of uniformity, Cu = D60/D10.")],
  f"""\\[C_u = \\frac{{D_{{60}}}}{{D_{{10}}}} = \\frac{{2.4}}{{0.15}} = 16, \\qquad C_c = \\frac{{D_{{30}}^2}}{{D_{{10}}D_{{60}}}} = \\frac{{0.50^2}}{{0.15(2.4)}} = {Cc1:.2f}\\]

A sand is well graded (SW) only if Cu ≥ 6 **and** 1 ≤ Cc ≤ 3. Here Cc < 1, so the sand is poorly graded (SP) despite its large Cu.""",
  fmt=lambda x: f"{x:.3g}")

LL2, PL2 = 45, 20
PI2, Aline = LL2 - PL2, 0.73 * (LL2 - 20)
text_q(2, CLASS, 3,
  "A fine-grained inorganic soil (more than 50% passing the No. 200 sieve) has a liquid limit of 45 and a plastic limit of 20. Its USCS group symbol is:",
  [("ML", False, "ML plots below the A-line; PI = 25 is above it."),
   ("CH", False, "CH needs LL ≥ 50; here LL = 45."),
   ("CL-ML", False, "The dual symbol is for PI between 4 and 7 above the A-line."),
   ("CL", True, "LL < 50 and PI = 25 lies above the A-line (18.3 at LL = 45).")],
  f"""\\[PI = LL - PL = 45 - 20 = 25, \\qquad PI_{{A\\text{{-line}}}} = 0.73(LL - 20) = 0.73(25) = {Aline:.1f}\\]

PI is above the A-line, so the soil is a clay (C); LL < 50 makes it low plasticity (L): **CL**.""")

# =====================================================================
# Phase relations
# =====================================================================

g3, w3 = 118, 0.14
q(3, PHASE, 2,
  "A soil sample has a moist unit weight of 118 lb/ft³ at a water content of 14%. Its dry unit weight is most nearly:",
  (g3 / (1 + w3), f"γd = γ/(1 + w) = 118/1.14 = {g3 / (1 + w3):.1f} lb/ft³."),
  [(g3 * (1 - w3), "This multiplies by (1 − w); water content is the water weight over the dry weight, so divide by (1 + w)."),
   (g3 - w3 * 62.4, "This subtracts w × γw; the water weight is w times the dry weight, not times γw."),
   (g3 / (1 + 14), "This uses w = 14 in place of 0.14; the water content must be a decimal.")],
  f"""\\[\\gamma_d = \\frac{{\\gamma}}{{1 + w}} = \\frac{{118}}{{1.14}} = {g3 / (1 + w3):.1f}\\ \\text{{lb/ft}}^3\\]""",
  unit="lb/ft³", fmt=lambda x: f"{x:.1f}")

Gs4, w4 = 2.70, 0.20
e4 = w4 * Gs4
gsat4 = (Gs4 + e4) * GW / (1 + e4)
q(4, PHASE, 4,
  "A saturated clay has a water content of 20% and a specific gravity of solids of 2.70. Its saturated unit weight is most nearly:",
  (gsat4, f"e = wGs/S = 0.20(2.70) = {e4:.2f}; γsat = (Gs + e)γw/(1 + e) = {gsat4:.2f} kN/m³."),
  [(Gs4 * GW / (1 + e4), "This is the dry unit weight, Gsγw/(1 + e); a saturated soil adds the weight of water in the voids."),
   (gsat4 - GW, "This is the buoyant unit weight, γsat − γw."),
   ((Gs4 + e4) * GW, "This leaves out the (1 + e) in the denominator.")],
  f"""For a saturated soil S = 1, so \\(e = wG_s = 0.20(2.70) = {e4:.2f}\\).

\\[\\gamma_{{sat}} = \\frac{{(G_s + e)\\gamma_w}}{{1 + e}} = \\frac{{(2.70 + {e4:.2f})(9.81)}}{{1 + {e4:.2f}}} = {gsat4:.2f}\\ \\text{{kN/m}}^3\\]""",
  unit="kN/m³", fmt=lambda x: f"{x:.1f}")

w5, Gs5, e5 = 0.18, 2.68, 0.65
q(5, PHASE, 3,
  "A soil has a water content of 18%, a specific gravity of solids of 2.68 and a void ratio of 0.65. Its degree of saturation is most nearly:",
  (100 * w5 * Gs5 / e5, f"S = wGs/e = 0.18(2.68)/0.65 = {w5 * Gs5 / e5:.3f} = {100 * w5 * Gs5 / e5:.1f}%."),
  [(100 * e5 / (w5 * Gs5), "This inverts Se = wGs; a degree of saturation above 100% is impossible."),
   (100 * w5 / e5, "This leaves out Gs."),
   (100 * w5 * Gs5, "This is wGs, which equals Se, not S.")],
  f"""\\[S e = w G_s \\quad\\Rightarrow\\quad S = \\frac{{wG_s}}{{e}} = \\frac{{0.18(2.68)}}{{0.65}} = {w5 * Gs5 / e5:.3f} = {100 * w5 * Gs5 / e5:.1f}\\%\\]""",
  fmt=pct)

# =====================================================================
# Laboratory and field tests
# =====================================================================

a6, A6, L6, t6, h1, h2 = 0.5, 30, 15, 600, 100, 50
k6 = a6 * L6 / (A6 * t6) * math.log(h1 / h2)
q(6, TESTS, 4,
  "In a falling-head permeability test, the standpipe area is 0.5 cm², the specimen area is 30 cm² and the specimen length is 15 cm. The head falls from 100 cm to 50 cm in 600 s. The hydraulic conductivity is most nearly:",
  (k6, f"k = (aL/At) ln(h₁/h₂) = [0.5(15)/(30 × 600)] ln 2 = {sci(k6)} cm/s."),
  [(a6 * L6 / (A6 * t6) * math.log10(h1 / h2), "This uses log₁₀; the falling-head equation uses the natural log."),
   (a6 * L6 / (A6 * t6), "This leaves out the ln(h₁/h₂) term."),
   (A6 * L6 / (a6 * t6) * math.log(h1 / h2), "This swaps the standpipe and specimen areas.")],
  f"""\\[k = \\frac{{aL}}{{At}}\\ln\\frac{{h_1}}{{h_2}} = \\frac{{0.5(15)}}{{30(600)}}\\ln\\frac{{100}}{{50}} = {k6:.2e}\\ \\text{{cm/s}}\\]

The falling-head test suits fine-grained soils; the constant-head test, \\(k = QL/(Aht)\\), suits sands and gravels.""".replace("e-04", " \\times 10^{-4}"),
  unit="cm/s", fmt=sci)

gf, wf, gmax = 125, 0.12, 118
gd7 = gf / (1 + wf)
q(7, TESTS, 3,
  "A sand-cone test on a compacted fill gives a moist unit weight of 125 lb/ft³ at a water content of 12%. The standard Proctor maximum dry unit weight of the soil is 118 lb/ft³. The relative compaction is most nearly:",
  (100 * gd7 / gmax, f"γd = 125/1.12 = {gd7:.1f} lb/ft³; RC = {gd7:.1f}/118 = {100 * gd7 / gmax:.1f}%."),
  [(100 * gf / gmax, "This uses the moist unit weight; relative compaction compares dry unit weights."),
   (100 * gf * (1 - wf) / gmax, "This finds the dry unit weight as γ(1 − w); it is γ/(1 + w)."),
   (100 * gf * (1 + wf) / gmax, "This multiplies by (1 + w); the dry unit weight is less than the moist one.")],
  f"""\\[\\gamma_d = \\frac{{\\gamma}}{{1 + w}} = \\frac{{125}}{{1.12}} = {gd7:.1f}\\ \\text{{lb/ft}}^3, \\qquad RC = \\frac{{\\gamma_{{d,field}}}}{{\\gamma_{{d,max}}}} = \\frac{{{gd7:.1f}}}{{118}} = {100 * gd7 / gmax:.1f}\\%\\]

Specifications typically require 95% of the standard Proctor maximum, so this fill would be rejected.""",
  fmt=pct)

# =====================================================================
# Effective stress
# =====================================================================

h_dry, h_wet, gm, gs8 = 2, 5, 17.5, 20.0
sig8 = h_dry * gm + h_wet * gs8
u8 = h_wet * GW
x0 = 60
FIGURES["geo-profile.svg"] = svg(420, 260,
    fill(x0, 30, 240, 50, SAND), fill(x0, 80, 240, 125, CLAY), line(x0, 30, x0 + 240, 30),
    line(x0, 80, x0 + 240, 80, "dash"), poly([(x0 + 200, 80), (x0 + 192, 72), (x0 + 208, 72)], "#fff"),
    line(x0 + 194, 86, x0 + 206, 86, "thin"),
    text(x0 + 40, 60, "sand, γ = 17.5 kN/m³", "start", "s"), text(x0 + 40, 160, "sand, γsat = 20.0 kN/m³", "start", "s"),
    text(x0 + 214, 75, "water table", "start", "s"),
    '<circle cx="150" cy="205" r="5" class="o" style="fill:#111"/>', text(160, 222, "A", "start"),
    vdim(x0 - 40, 30, 80, "2 m"), vdim(x0 - 40, 80, 205, "5 m"), left=20)
q(8, EFF, 3,
  "In the soil profile shown, the water table is 2 m below the ground surface. The sand above it has γ = 17.5 kN/m³ and the sand below it has γsat = 20.0 kN/m³. The vertical effective stress at point A, 7 m below the surface, is most nearly:",
  (sig8 - u8, f"σ = 2(17.5) + 5(20.0) = {sig8:.0f} kPa; u = 5(9.81) = {u8:.2f} kPa; σ′ = {sig8 - u8:.1f} kPa."),
  [   (7 * gm - u8, "This uses the moist unit weight, 17.5, for the saturated sand below the water table too."),
   (7 * (gs8 - GW), "This uses the buoyant unit weight for the full depth; the top 2 m is above the water table and not buoyed."),
   (sig8 - 7 * GW, "This measures the water pressure from the ground surface; u depends on the depth below the water table.")],
  f"""\\[\\sigma = 2(17.5) + 5(20.0) = {sig8:.0f}\\ \\text{{kPa}}, \\qquad u = 5(9.81) = {u8:.2f}\\ \\text{{kPa}}\\]

\\[\\sigma' = \\sigma - u = {sig8:.0f} - {u8:.2f} = {sig8 - u8:.1f}\\ \\text{{kPa}}\\]

Shortcut: \\(\\sigma' = 2(17.5) + 5(20.0 - 9.81) = {sig8 - u8:.1f}\\) kPa.""",
  unit="kPa", figure="geo-profile.svg", fmt=lambda x: f"{x:.1f}")

gs9 = 19.8
q(9, EFF, 3,
  "Water flows upward through a sand with a saturated unit weight of 19.8 kN/m³. The critical hydraulic gradient that would cause a quick (boiling) condition is most nearly:",
  ((gs9 - GW) / GW, f"i_c = γ′/γw = (19.8 − 9.81)/9.81 = {(gs9 - GW) / GW:.2f}."),
  [(gs9 / GW, "This uses γsat; the critical gradient uses the buoyant unit weight γ′ = γsat − γw."),
   (GW / (gs9 - GW), "This inverts the ratio."),
   ((gs9 - GW) / gs9, "This divides by γsat; the critical gradient is γ′ divided by γw.")],
  f"""Upward seepage reduces the effective stress by \\(i\\gamma_w z\\). It reaches zero when

\\[i_c = \\frac{{\\gamma'}}{{\\gamma_w}} = \\frac{{19.8 - 9.81}}{{9.81}} = {(gs9 - GW) / GW:.2f}\\]

Most soils have \\(i_c \\approx 1\\). The factor of safety against heave is \\(i_c/i\\).""",
  fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Retaining structures
# =====================================================================

H10, g10, phi10 = 6, 18, 30
Ka = math.tan(rad(45 - phi10 / 2)) ** 2
Kp10 = 1 / Ka
K0 = 1 - math.sin(rad(phi10))
FIGURES["geo-wall.svg"] = svg(400, 250,
    fill(150, 40, 200, 180, SAND), rect(120, 40, 30, 180, "#e4e4e4"),
    line(150, 40, 350, 40), hatch(90, 220, 280, 8), line(90, 220, 370, 220),
    text(250, 110, "sand", cls="s"), text(250, 128, "γ = 18 kN/m³", cls="s"), text(250, 146, "φ = 30°, c = 0", cls="s"),
    vdim(80, 40, 220, "6 m"), text(135, 30, "wall"))
q(10, WALL, 3,
  "The smooth vertical wall shown retains 6 m of dry sand (γ = 18 kN/m³, φ = 30°, c = 0) with a level surface. Using Rankine theory, the total active force on the wall per meter of length is most nearly:",
  (0.5 * Ka * g10 * H10 ** 2, f"Ka = tan²(45° − 15°) = 1/3; Pa = ½KaγH² = ½(1/3)(18)(6)² = {0.5 * Ka * g10 * H10 ** 2:.0f} kN/m."),
  [(0.5 * K0 * g10 * H10 ** 2, "This uses the at-rest coefficient K0 = 1 − sin φ = 0.5; a wall that can move away from the soil develops the active state."),
   (Ka * g10 * H10 ** 2, "This leaves out the ½; the force is the area of the triangular pressure diagram."),
   (0.5 * Kp10 * g10 * H10 ** 2, "This uses the passive coefficient Kp = 3.")],
  f"""\\[K_a = \\tan^2\\left(45^\\circ - \\frac{{\\phi}}{{2}}\\right) = \\tan^2 30^\\circ = 0.333\\]

\\[P_a = \\tfrac12 K_a \\gamma H^2 = \\tfrac12(0.333)(18)(6)^2 = {0.5 * Ka * g10 * H10 ** 2:.0f}\\ \\text{{kN/m}}\\]

It acts at H/3 = 2 m above the base.""",
  unit="kN/m", figure="geo-wall.svg")

phi11 = 32
Kp = math.tan(rad(45 + phi11 / 2)) ** 2
q(11, WALL, 2,
  "For a cohesionless soil with φ = 32°, the Rankine passive earth pressure coefficient is most nearly:",
  (Kp, f"Kp = tan²(45° + 16°) = {Kp:.2f}."),
  [(1 / Kp, "This is the active coefficient, Ka = tan²(45° − φ/2)."),
   (1 - math.sin(rad(phi11)), "This is the at-rest coefficient, K0 = 1 − sin φ."),
   (math.tan(rad(45 + phi11 / 2)), "This leaves out the square.")],
  f"""\\[K_p = \\tan^2\\left(45^\\circ + \\frac{{\\phi}}{{2}}\\right) = \\tan^2 61^\\circ = {Kp:.2f}, \\qquad K_a = \\frac{{1}}{{K_p}} = {1 / Kp:.3f}\\]

Ka < K0 < Kp: the passive state needs much more movement to develop, so designs often reduce or ignore it.""",
  fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Shear strength
# =====================================================================

q(12, SHEAR, 2,
  "A direct shear test on a dry, cohesionless sand fails at a shear stress of 70 kPa under a normal stress of 100 kPa. The friction angle is most nearly:",
  (math.degrees(math.atan(0.7)), f"tan φ = 70/100, φ = {math.degrees(math.atan(0.7)):.1f}°."),
  [(math.degrees(math.asin(0.7)), "This uses sin⁻¹; on the failure plane τ = σ tan φ."),
   (math.degrees(math.atan(100 / 70)), "This inverts the ratio, tan⁻¹(σ/τ)."),
   (45 + math.degrees(math.atan(0.7)) / 2, "This is 45° + φ/2, the angle of the failure plane in a triaxial test.")],
  f"""\\[\\tau = c + \\sigma\\tan\\phi \\quad\\Rightarrow\\quad \\phi = \\tan^{{-1}}\\frac{{70}}{{100}} = {math.degrees(math.atan(0.7)):.1f}^\\circ\\]""",
  fmt=deg)

s3, phi13 = 150, 32
Kp13 = math.tan(rad(45 + phi13 / 2)) ** 2
s1 = s3 * Kp13
q(13, SHEAR, 4,
  "A consolidated-drained triaxial test on a sand (c′ = 0, φ′ = 32°) is run at a confining pressure of 150 kPa. The deviator stress at failure is most nearly:",
  (s1 - s3, f"σ₁ = σ₃ tan²(45° + 16°) = 150({Kp13:.3f}) = {s1:.0f} kPa; deviator = σ₁ − σ₃ = {s1 - s3:.0f} kPa."),
  [(s1, "This is σ₁, the major principal stress; the deviator stress is σ₁ − σ₃."),
   (s3 * math.tan(rad(45 + phi13 / 2)) - s3, "This leaves out the square on tan(45° + φ/2)."),
   (s3 * math.tan(rad(phi13)), "This is σ tan φ, the shear strength on a plane with 150 kPa normal stress.")],
  f"""For c′ = 0 the Mohr–Coulomb failure condition is

\\[\\sigma_1 = \\sigma_3\\tan^2\\left(45^\\circ + \\frac{{\\phi'}}{{2}}\\right) = 150\\tan^2 61^\\circ = {s1:.0f}\\ \\text{{kPa}}\\]

\\[\\sigma_1 - \\sigma_3 = {s1:.0f} - 150 = {s1 - s3:.0f}\\ \\text{{kPa}}\\]

The failure plane is inclined at 45° + φ/2 = 61° to the horizontal.""",
  unit="kPa")

# =====================================================================
# Bearing capacity
# =====================================================================

qu14, Df14, g14 = 100, 1.0, 18
su14 = qu14 / 2
q(14, BEAR, 3,
  "A long strip footing is founded 1.0 m deep in a saturated clay with an unconfined compressive strength of 100 kPa (φ = 0). The soil unit weight is 18 kN/m³. Using Nc = 5.14 and Nq = 1.0, the ultimate bearing capacity is most nearly:",
  (5.14 * su14 + g14 * Df14, f"c = su = qu/2 = 50 kPa; qult = 5.14(50) + 18(1.0)(1.0) = {5.14 * su14 + g14 * Df14:.0f} kPa."),
  [(5.14 * su14, "This leaves out the overburden term qNq = γDf."),
   (5.14 * qu14 + g14 * Df14, "This uses qu as the cohesion; for φ = 0, c = su = qu/2."),
   (5.14 * su14 * 1.3 + g14 * Df14, "This applies the 1.3 shape factor of a square footing; this is a strip.")],
  f"""For φ = 0, \\(N_\\gamma = 0\\) and the cohesion is the undrained strength, \\(c = s_u = q_u/2 = 50\\) kPa:

\\[q_{{ult}} = cN_c + \\gamma D_f N_q = 50(5.14) + 18(1.0)(1.0) = {5.14 * su14 + g14 * Df14:.0f}\\ \\text{{kPa}}\\]""",
  unit="kPa")

B15, Df15, g15, Nq, Ng = 2.0, 1.5, 18, 18.4, 22.4
qult15 = Df15 * g15 * Nq + 0.5 * g15 * B15 * Ng
q(15, BEAR, 4,
  "A 2.0 m wide strip footing is founded 1.5 m deep in a dry sand (c = 0, γ = 18 kN/m³). The bearing capacity factors are Nq = 18.4 and Nγ = 22.4. The ultimate bearing capacity is most nearly:",
  (qult15, f"qult = 18(1.5)(18.4) + ½(18)(2.0)(22.4) = {Df15 * g15 * Nq:.1f} + {0.5 * g15 * B15 * Ng:.1f} = {qult15:.0f} kPa."),
  [(0.5 * g15 * B15 * Ng, "This leaves out the overburden term γDfNq."),
   (Df15 * g15 * Nq, "This leaves out the ½γBNγ term."),
   (Df15 * g15 * Nq + g15 * B15 * Ng, "This leaves out the ½ in ½γBNγ.")],
  f"""With c = 0, the cohesion term drops out:

\\[q_{{ult}} = \\gamma D_f N_q + \\tfrac12\\gamma B N_\\gamma = 18(1.5)(18.4) + \\tfrac12(18)(2.0)(22.4) = {Df15 * g15 * Nq:.1f} + {0.5 * g15 * B15 * Ng:.1f} = {qult15:.0f}\\ \\text{{kPa}}\\]""",
  unit="kPa")

gsat16 = 20.0
gb = gsat16 - GW
qult16 = Df15 * gb * Nq + 0.5 * gb * B15 * Ng
q(16, BEAR, 5,
  "The footing of the previous problem (B = 2.0 m strip, Df = 1.5 m, Nq = 18.4, Nγ = 22.4) is instead in a sand whose water table is at the ground surface, with γsat = 20.0 kN/m³. Using a factor of safety of 3, the allowable bearing capacity is most nearly:",
  (qult16 / 3, f"γ′ = 20.0 − 9.81 = {gb:.2f} kN/m³; qult = {gb:.2f}(1.5)(18.4) + ½({gb:.2f})(2.0)(22.4) = {qult16:.0f} kPa; qall = {qult16 / 3:.0f} kPa."),
  [(qult15 / 3, "This uses the dry unit weight; with the water table at the surface, both terms use γ′."),
   ((Df15 * gsat16 * Nq + 0.5 * gsat16 * B15 * Ng) / 3, "This uses γsat; below the water table use the buoyant unit weight γ′."),
   (qult16, "This is the ultimate capacity, without the factor of safety.")],
  f"""With the water table at the ground surface, every soil weight is buoyant: \\(\\gamma' = 20.0 - 9.81 = {gb:.2f}\\) kN/m³.

\\[q_{{ult}} = {gb:.2f}(1.5)(18.4) + \\tfrac12({gb:.2f})(2.0)(22.4) = {qult16:.0f}\\ \\text{{kPa}}, \\qquad q_{{all}} = \\frac{{{qult16:.0f}}}{{3}} = {qult16 / 3:.0f}\\ \\text{{kPa}}\\]

A rising water table roughly halves the bearing capacity of a sand.""",
  unit="kPa")

# =====================================================================
# Foundation types
# =====================================================================

D17, L17, su17, a17 = 0.4, 15, 60, 0.7
Qs = a17 * su17 * math.pi * D17 * L17
q(17, FDN, 3,
  "A 0.4 m diameter pile is driven 15 m into a uniform clay with an undrained shear strength of 60 kPa. Using an adhesion factor α = 0.7, the ultimate skin friction capacity is most nearly:",
  (Qs, f"Qs = α su (πD)L = 0.7(60)(π × 0.4)(15) = {Qs:.0f} kN."),
  [(su17 * math.pi * D17 * L17, "This leaves out the adhesion factor α."),
   (a17 * su17 * 4 * D17 * L17, "This uses a square pile's perimeter, 4D; a round pile's is πD."),
   (9 * su17 * math.pi * D17 ** 2 / 4, "This is the end bearing, 9su × Ap, not the skin friction.")],
  f"""\\[Q_s = \\alpha s_u (\\pi D) L = 0.7(60)(\\pi \\times 0.4)(15) = {Qs:.0f}\\ \\text{{kN}}\\]

The end bearing adds \\(9s_uA_p = 9(60)(0.126) = {9 * su17 * math.pi * D17 ** 2 / 4:.0f}\\) kN, so a friction pile in clay gets most of its capacity from the shaft.""",
  unit="kN")

text_q(18, FDN, 3,
  "A building with heavy column loads is to be built on 20 m of soft, compressible clay underlain by sound rock. The most appropriate foundation is usually:",
  [("Shallow spread footings in the clay", False, "Soft clay gives low bearing capacity and large consolidation settlement under heavy loads."),
   ("A mat foundation on the clay surface", False, "A mat spreads the load, but heavy loads on 20 m of soft clay would still settle too much."),
   ("Wall footings under each line of columns", False, "These are shallow footings too, with the same bearing and settlement problems."),
   ("Deep foundations (piles or drilled shafts) bearing on the rock", True,
    "Deep foundations carry the load through the soft clay to the rock, avoiding consolidation settlement.")],
  """Choose the foundation by where competent material is:

- **Spread or wall footings:** strong soil near the surface.
- **Mat:** moderate soil, or when footings would cover more than about half the building area.
- **Piles or drilled shafts:** weak or compressible soil over a firm layer, as here. End-bearing piles on rock also avoid long-term consolidation settlement.""")

# =====================================================================
# Consolidation and settlement
# =====================================================================

H19, Cc, e0, s0, ds = 5, 0.36, 1.05, 90, 50
S19 = Cc * H19 / (1 + e0) * math.log10((s0 + ds) / s0) * 1000
q(19, CONS, 4,
  "A 5 m normally consolidated clay layer has Cc = 0.36 and an initial void ratio of 1.05. A building raises the effective stress at mid-layer from 90 kPa to 140 kPa. The primary consolidation settlement is most nearly:",
  (S19, f"S = [CcH/(1 + e₀)] log(σ′f/σ′₀) = [0.36(5)/2.05] log(140/90) = {S19 / 1000:.4f} m = {S19:.0f} mm."),
  [(Cc * H19 * math.log10((s0 + ds) / s0) * 1000, "This leaves out the (1 + e₀) in the denominator."),
   (Cc * H19 / e0 * math.log10((s0 + ds) / s0) * 1000, "This divides by e₀; the equation uses 1 + e₀."),
   (Cc * H19 / (1 + e0) * math.log((s0 + ds) / s0) * 1000, "This uses the natural log; Cc is defined per log₁₀ cycle.")],
  f"""\\[S = \\frac{{C_c H}}{{1 + e_0}}\\log\\frac{{\\sigma'_0 + \\Delta\\sigma}}{{\\sigma'_0}} = \\frac{{0.36(5)}}{{2.05}}\\log\\frac{{140}}{{90}} = {S19 / 1000:.4f}\\ \\text{{m}} = {S19:.0f}\\ \\text{{mm}}\\]""",
  unit="mm")

Cr, sp = 0.06, 170
S20 = Cr * H19 / (1 + e0) * math.log10((s0 + ds) / s0) * 1000
q(20, CONS, 4,
  "The clay of the previous problem (H = 5 m, e₀ = 1.05, σ′₀ = 90 kPa, final stress 140 kPa) is instead overconsolidated, with a preconsolidation pressure of 170 kPa and a recompression index Cr = 0.06. The consolidation settlement is most nearly:",
  (S20, f"The final stress (140 kPa) stays below σ′p, so only recompression: S = [0.06(5)/2.05] log(140/90) = {S20:.1f} mm."),
  [(Cr * H19 / (1 + e0) * math.log10(sp / s0) * 1000, "This takes the stress up to σ′p = 170 kPa; the final stress is only 140 kPa."),
   (Cr * H19 * math.log10((s0 + ds) / s0) * 1000, "This leaves out the (1 + e₀)."),
   (S19, "This uses Cc; below the preconsolidation pressure the clay follows the flatter recompression line, Cr.")],
  f"""Since \\(\\sigma'_f = 140 < \\sigma'_p = 170\\) kPa, the clay stays on the recompression line:

\\[S = \\frac{{C_r H}}{{1 + e_0}}\\log\\frac{{\\sigma'_f}}{{\\sigma'_0}} = \\frac{{0.06(5)}}{{2.05}}\\log\\frac{{140}}{{90}} = {S20:.1f}\\ \\text{{mm}}\\]

If the final stress passed σ′p, add \\(\\frac{{C_cH}}{{1 + e_0}}\\log(\\sigma'_f/\\sigma'_p)\\) for the part above σ′p.""",
  unit="mm", fmt=lambda x: f"{x:.3g}")

H21, cv, Tv50 = 8, 3, 0.197
t21 = Tv50 * (H21 / 2) ** 2 / cv
q(21, CONS, 4,
  "An 8 m clay layer lies between two sand layers and has a coefficient of consolidation of 3 m²/yr. The time for 50% primary consolidation (Tv = 0.197) is most nearly:",
  (t21, f"Double drainage: Hdr = 8/2 = 4 m; t = TvHdr²/cv = 0.197(4)²/3 = {t21:.2f} yr."),
  [(Tv50 * H21 ** 2 / cv, "This uses the full thickness as the drainage path; with sand above and below, Hdr = H/2."),
   (0.848 * (H21 / 2) ** 2 / cv, "This uses Tv = 0.848, the value for 90% consolidation."),
   (Tv50 * (H21 / 2) / cv, "This leaves Hdr unsquared.")],
  f"""\\[t = \\frac{{T_v H_{{dr}}^2}}{{c_v}} = \\frac{{0.197(4)^2}}{{3}} = {t21:.2f}\\ \\text{{yr}}\\]

Time grows with the **square** of the drainage path: a single-drained layer (Hdr = 8 m) would take four times as long.""",
  unit="yr", fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Slope stability
# =====================================================================

phi22, beta = 36, 28
FS22 = math.tan(rad(phi22)) / math.tan(rad(beta))
q(22, SLOPE, 2,
  "A long, dry slope of cohesionless sand (φ = 36°) is inclined at 28° to the horizontal. Its factor of safety against sliding along a plane parallel to the surface is most nearly:",
  (FS22, f"FS = tan φ/tan β = tan 36°/tan 28° = {FS22:.2f}."),
  [(1 / FS22, "This inverts the ratio; FS is resisting over driving."),
   (math.cos(rad(phi22)) / math.cos(rad(beta)), "This uses cosines; for a dry cohesionless infinite slope FS = tan φ/tan β."),
   (math.sin(rad(phi22)) / math.sin(rad(beta)), "This uses sines in place of tangents.")],
  f"""\\[FS = \\frac{{\\tan\\phi}}{{\\tan\\beta}} = \\frac{{\\tan 36^\\circ}}{{\\tan 28^\\circ}} = {FS22:.2f}\\]

A dry cohesionless slope is stable as long as β < φ, whatever its height.""",
  fmt=lambda x: f"{x:.3g}")

gsat23 = 21.0
FS23 = (gsat23 - GW) / gsat23 * FS22
q(23, SLOPE, 4,
  "The slope of the previous problem (φ = 36°, β = 28°) becomes saturated, with seepage parallel to the slope and the water table at the surface. The sand's saturated unit weight is 21.0 kN/m³. The factor of safety is now most nearly:",
  (FS23, f"FS = (γ′/γsat)(tan φ/tan β) = ({gsat23 - GW:.2f}/21.0)({FS22:.3f}) = {FS23:.2f}."),
  [(GW / gsat23 * FS22, "This uses γw/γsat; the reduction factor is γ′/γsat."),
   (FS22, "This is the dry value; seepage pressure roughly halves the factor of safety."),
   ((gsat23 - GW) / GW * FS22, "This uses γ′/γw in place of γ′/γsat.")],
  f"""\\[FS = \\frac{{\\gamma'}}{{\\gamma_{{sat}}}}\\cdot\\frac{{\\tan\\phi}}{{\\tan\\beta}} = \\frac{{{gsat23 - GW:.2f}}}{{21.0}}({FS22:.3f}) = {FS23:.2f}\\]

FS < 1: the saturated slope fails. Drainage is one of the most effective ways to stabilize slopes.""",
  fmt=lambda x: f"{x:.3g}")

# =====================================================================
# Soil stabilization
# =====================================================================

text_q(24, STAB, 2,
  "Lime stabilization is most effective for improving which soil?",
  [("Clean, uniformly graded sand", False, "Sands have no clay minerals for lime to react with; cement suits them better."),
   ("Well-graded gravel", False, "Gravels already have high strength and drain freely."),
   ("Organic peat", False, "Organic matter interferes with the chemical reactions of lime and cement."),
   ("Highly plastic clay", True, "Lime reacts with clay minerals, lowering the plasticity and swell and raising the strength.")],
  """Match the additive to the soil:

- **Lime:** plastic clays. It reduces PI and swell, improves workability, and gains strength over time through pozzolanic reactions.
- **Portland cement:** granular and low-plasticity soils (soil-cement).
- **Fly ash:** often with lime or cement, for a range of soils.""")

text_q(25, STAB, 2,
  "A geotextile is placed between a soft clay subgrade and the crushed-stone base of an unpaved road. Its main function is:",
  [("Containment of liquids", False, "That is the job of an impermeable geomembrane."),
   ("Reinforcement of the base", False, "Reinforcement is mainly the job of a geogrid, though a geotextile can add some."),
   ("Separation", True, "It keeps the fine subgrade from pumping up into the stone and the stone from punching into the clay."),
   ("Drainage along its plane", False, "Lateral drainage uses a geonet or geocomposite; a woven geotextile carries little flow in its plane.")],
  """Geosynthetic functions:

| Function | Typical product |
|---|---|
| Separation | geotextile |
| Filtration | geotextile |
| Reinforcement | geogrid (MSE walls, steep slopes, bases) |
| Drainage | geonet or geocomposite |
| Containment | geomembrane (landfill liners) |""")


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
