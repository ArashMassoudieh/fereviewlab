"""Build the Fluid Mechanics question bank (question_bank/flm_batch1.json) and
its diagrams (static/figures/flm/*.svg).

Every answer is computed here from the given data, and each wrong choice is
the result of a specific, common mistake (named in its rationale). Choices are
listed in increasing numeric order, as on the FE exam.

    python question_bank/sources/build_flm.py
"""

import json
import math
from pathlib import Path

from svg import (MERCURY, OIL, STEEL, WATER, arrow, fill, hatch, hdim, line, path, poly, rect, surface,
                 svg, text, vdim)

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "flm"
OUT = ROOT / "question_bank" / "flm_batch1.json"

G = 9.81          # m/s^2
RHO_W = 1000.0    # kg/m^3
GAMMA_W = 9.81    # kN/m^3
GAMMA_W_US = 62.4 # lbf/ft^3

QUESTIONS = []
FIGURES = {}


def sig(x, n=3):
    """Round to n significant figures and format without trailing noise."""
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}"


def sci(x, n=3):
    """Scientific notation in KaTeX, e.g. \\(3.22 \\times 10^{-4}\\)."""
    exp = int(math.floor(math.log10(abs(x))))
    mant = x / 10**exp
    return f"\\({mant:.{n - 1}f} \\times 10^{{{exp}}}\\)"


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig, passage=""):
    """Add a question. `correct` is (value, rationale); `wrong` is a list of (value, rationale)."""
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"FLM-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    choices = []
    for label, (value, is_correct, rationale) in zip("ABCD", options):
        choices.append({
            "label": label,
            "text": f"{fmt(value)} {unit}".strip(),
            "correct": is_correct,
            "rationale": rationale,
        })
    entry = {
        "id": f"FLM-{num:04d}",
        "section": "FEC",
        "domain": "FLM",
        "skill": skill,
        "difficulty_score": score,
        "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ",
        "stem": stem,
        "choices": choices,
        "explanation": explanation,
    }
    if passage:
        entry["passage"] = passage
    if figure:
        entry["figure"] = f"flm/{figure}"
    QUESTIONS.append(entry)


def text_q(num, skill, score, stem, choices, explanation, figure=None):
    """A question whose choices are words, given in display order: [(text, correct, rationale)]."""
    entry = {
        "id": f"FLM-{num:04d}", "section": "FEC", "domain": "FLM", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem,
        "choices": [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)],
        "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"flm/{figure}"
    QUESTIONS.append(entry)


# =====================================================================
# Fluid properties
# =====================================================================

# 1. Specific gravity from mass and volume
mass, vol = 425.0, 0.50
rho = mass / vol
sg = rho / RHO_W
q(1, "Fluid properties", 2,
  "A tank holds \\(0.50\\ \\text{m}^3\\) of oil with a mass of 425 kg. The specific gravity of the oil is most nearly:",
  (sg, "SG = ρ/ρ_water = 850/1000 = 0.85."),
  [(mass / 1000, "This divides the mass by 1,000 without first dividing by the volume to get density."),
   (rho * G / 1000, "This is the specific weight in kN/m³ (ρg), not the specific gravity."),
   (1 / sg, "This is ρ_water/ρ_oil, the inverse of the specific gravity.")],
  f"""**Density:** \\(\\rho = m/V = 425/0.50 = 850\\ \\text{{kg/m}}^3\\)

**Specific gravity** compares the density with that of water at 4°C (1000 kg/m³):

\\[SG = \\frac{{\\rho}}{{\\rho_w}} = \\frac{{850}}{{1000}} = {sg:.2f}\\]

SG is dimensionless. SG < 1, so the oil floats on water.""")

# 2. Kinematic viscosity
mu, sg2 = 0.29, 0.90
nu = mu / (sg2 * RHO_W)
q(2, "Fluid properties", 3,
  "An oil has a specific gravity of 0.90 and an absolute (dynamic) viscosity of \\(0.29\\ \\text{Pa}\\cdot\\text{s}\\). Its kinematic viscosity, in m²/s, is most nearly:",
  (nu, "ν = μ/ρ = 0.29/900."),
  [(mu * sg2 * RHO_W, "This multiplies μ by ρ; kinematic viscosity divides μ by ρ."),
   (mu / RHO_W, "This uses the density of water (1000 kg/m³) instead of the oil's 900 kg/m³."),
   (mu / sg2, "This divides by SG instead of by the density in kg/m³.")],
  f"""Kinematic viscosity is dynamic viscosity divided by density:

\\[\\nu = \\frac{{\\mu}}{{\\rho}} = \\frac{{0.29\\ \\text{{Pa}}\\cdot\\text{{s}}}}{{0.90(1000\\ \\text{{kg/m}}^3)}} = {sci(nu)[2:-2]}\\ \\text{{m}}^2/\\text{{s}}\\]

Units check: Pa·s = N·s/m² = kg/(m·s), so (kg/(m·s)) / (kg/m³) = m²/s.""",
  fmt=sci)

# 3. Shear force on a moving plate (Newton's law of viscosity)
U, gap, mu3, area = 2.0, 0.002, 0.05, 0.5
tau = mu3 * U / gap
force = tau * area
FIGURES["flm-plates.svg"] = svg(
    500, 210,
    hatch(40, 160, 380, 18), line(40, 160, 420, 160),
    fill(40, 70, 380, 90, WATER),
    rect(150, 52, 160, 18, STEEL), arrow(320, 61, 395, 61), text(405, 66, "U = 2 m/s", "start"),
    text(230, 45, "Plate, A = 0.5 m²"),
    # linear velocity profile
    line(80, 160, 80, 70, "thin"), line(80, 160, 150, 70, "thin"),
    arrow(80, 137, 97, 137, 1.1), arrow(80, 115, 114, 115, 1.1), arrow(80, 93, 132, 93, 1.1),
    text(250, 120, "Oil, μ = 0.05 Pa·s"),
    vdim(445, 70, 160, "", ext=420), text(432, 120, "2 mm", "end"),
    text(230, 200, "Fixed surface", cls="s"),
)
q(3, "Fluid properties", 3,
  "A thin plate with an area of \\(0.5\\ \\text{m}^2\\) slides at a constant 2 m/s over a 2-mm-thick film of oil (μ = 0.05 Pa·s) on a fixed surface, as shown. Assuming a linear velocity profile, the force needed to move the plate is most nearly:",
  (force, "F = τA = (μU/h)A = (0.05 × 2/0.002)(0.5) = 25 N."),
  [(mu3 * U / 2 * area, "This uses the gap as 2 m instead of 0.002 m (a units error)."),
   (tau, "This is the shear stress in Pa; it still has to be multiplied by the plate area."),
   (tau / area, "This divides the shear stress by the area instead of multiplying.")],
  f"""For a Newtonian fluid with a linear velocity profile, the shear stress is

\\[\\tau = \\mu \\frac{{dv}}{{dy}} = \\mu \\frac{{U}}{{h}} = (0.05)\\frac{{2}}{{0.002}} = {tau:.0f}\\ \\text{{Pa}}\\]

The force on the plate is the shear stress times the wetted area:

\\[F = \\tau A = (50)(0.5) = {force:.0f}\\ \\text{{N}}\\]""",
  unit="N", figure="flm-plates.svg")

# 4. Capillary rise
sigma, d4 = 0.0728, 0.001
h4 = 4 * sigma / (GAMMA_W * 1000 * d4)
FIGURES["flm-capillary.svg"] = svg(
    360, 250,
    rect(60, 150, 240, 80), fill(61, 160, 238, 69, WATER), line(60, 160, 300, 160, "thin"),
    surface(240, 160),
    fill(172, 95, 16, 65, WATER),
    line(170, 40, 170, 205), line(190, 40, 190, 205),
    path("M172,95 Q180,103 188,95", "thin"),
    vdim(215, 95, 160, "h = ?", ext=190),
    hdim(30, 170, 190, "d = 1 mm", ext=40),
    text(110, 200, "Water", cls="s"),
    text(115, 75, "Clean glass tube", cls="s"),
)
q(4, "Fluid properties", 4,
  "A clean glass tube with an inside diameter of 1 mm is placed vertically in water at 20°C (surface tension σ = 0.0728 N/m, contact angle θ = 0°). The capillary rise \\(h\\) is most nearly:",
  (h4 * 1000, "h = 4σ cosθ/(γd) = 4(0.0728)/(9810 × 0.001) = 0.0297 m."),
  [(h4 * 1000 / 2, "This uses 2σ/(γd); the formula with the diameter is 4σ cosθ/(γd) (or 2σ cosθ/(γr) with the radius)."),
   (h4 * 1000 * 2, "This puts the radius (0.5 mm) into the diameter formula 4σ/(γd)."),
   (4 * sigma / (RHO_W * d4) * 1000, "This uses the density (1000 kg/m³) where the specific weight (9810 N/m³) belongs.")],
  f"""A force balance on the raised column (surface tension around the perimeter vs. the column's weight) gives

\\[h = \\frac{{4\\sigma \\cos\\theta}}{{\\gamma d}} = \\frac{{4(0.0728)(1)}}{{(9810)(0.001)}} = {h4:.4f}\\ \\text{{m}} \\approx {h4 * 1000:.1f}\\ \\text{{mm}}\\]

This is why piezometer tubes should be wide (at least ~10 mm): narrow tubes read high because of capillarity.""",
  unit="mm", figure="flm-capillary.svg")

# 5. Bulk modulus
Ev, dp5 = 2.2e9, 10e6
dv = dp5 / Ev * 100
q(5, "Fluid properties", 3,
  "Water has a bulk modulus of elasticity of 2.2 GPa. If the pressure on a volume of water is increased by 10 MPa, the percent decrease in its volume is most nearly:",
  (dv, "ΔV/V = Δp/E_v = 10 MPa/2,200 MPa = 0.00455 = 0.455%."),
  [(dv / 10, "This mixes MPa and GPa by a factor of 10."),
   (dv * 10, "This is ten times too large (a unit slip between MPa and GPa)."),
   (dv / 100, "This is the fraction ΔV/V (0.00455) reported as if it were already a percentage.")],
  f"""The bulk modulus relates a pressure change to the fractional change in volume:

\\[E_v = -\\frac{{\\Delta p}}{{\\Delta V / V}} \\quad\\Rightarrow\\quad \\frac{{\\Delta V}}{{V}} = -\\frac{{\\Delta p}}{{E_v}} = -\\frac{{10 \\times 10^6}}{{2.2 \\times 10^9}} = -0.00455\\]

The volume drops by about **{dv:.3f}%**. Water is nearly incompressible, which is why it is treated as incompressible in most FE problems.""",
  unit="%")


# =====================================================================
# Fluid statics
# =====================================================================

# 6. Pressure at the bottom of a layered tank
h_oil, h_w, sg_oil = 2.0, 3.0, 0.80
p6 = GAMMA_W * (sg_oil * h_oil + h_w)
FIGURES["flm-layered-tank.svg"] = svg(
    360, 270,
    fill(80, 40, 200, 80, OIL), fill(80, 120, 200, 120, WATER),
    line(80, 40, 280, 40, "thin"), line(80, 120, 280, 120, "thin"),
    path("M80,20 L80,240 L280,240 L280,20"),
    surface(240, 40),
    text(180, 85, "Oil, SG = 0.80"), text(180, 185, "Water"),
    vdim(310, 40, 120, "2 m", ext=280), vdim(310, 120, 240, "3 m", ext=280),
    text(180, 260, "Point B (bottom)", cls="s"), line(180, 240, 180, 248, "thin"),
    text(40, 30, "Open to atmosphere", "start", "s"),
)
q(6, "Fluid statics", 3,
  "An open tank contains 2 m of oil (SG = 0.80) floating on 3 m of water, as shown. The gauge pressure at the bottom of the tank (point B) is most nearly:",
  (p6, "p = γ_w(0.80 × 2 + 3) = 9.81(4.6) = 45.1 kPa."),
  [(GAMMA_W * 3, "This counts only the water layer and leaves out the weight of the oil above it."),
   (GAMMA_W * sg_oil * 5, "This treats the whole 5 m as oil."),
   (GAMMA_W * 5, "This treats the whole 5 m as water; the oil is lighter than water.")],
  f"""Pressure increases by \\(\\gamma \\Delta h\\) through each layer, starting from zero gauge pressure at the free surface:

\\[p_B = \\gamma_{{oil}} h_{{oil}} + \\gamma_w h_w = (0.80)(9.81)(2) + (9.81)(3)\\]

\\[p_B = 15.7 + 29.4 = {p6:.1f}\\ \\text{{kPa (gauge)}}\\]""",
  unit="kPa", figure="flm-layered-tank.svg")

# 7. U-tube manometer on a water pipe
h1, h2, sg_hg = 0.25, 0.40, 13.6
pA = GAMMA_W * (sg_hg * h2 - h1)
FIGURES["flm-manometer.svg"] = svg(
    420, 300,
    rect(20, 40, 120, 50, WATER), text(80, 70, "A"), line(20, 65, 140, 65, "dash"),
    text(80, 30, "Water pipe", cls="s"),
    # left leg down from pipe bottom
    fill(66, 90, 28, 120, WATER), fill(66, 210, 28, 45, MERCURY),
    fill(94, 235, 152, 20, MERCURY), fill(226, 120, 28, 115, MERCURY),
    path("M66,90 L66,255 Q66,270 80,270 L240,270 Q254,270 254,255 L254,60"),
    path("M94,90 L94,235 L226,235 L226,60"),
    line(226, 120, 254, 120, "thin"), text(272, 66, "Open", "start", "s"),
    text(160, 290, "Mercury, SG = 13.6", cls="s"),
    line(40, 210, 66, 210, "dim"), line(94, 210, 300, 210, "dim"),
    vdim(40, 65, 210, "0.25 m", side="left"),
    vdim(300, 120, 210, "0.40 m", ext=254),
    left=40,
)
q(7, "Fluid statics", 5,
  "A mercury U-tube manometer (SG = 13.6) is connected to a water pipe as shown. The mercury surface in the open leg is 0.40 m above the mercury–water interface in the left leg, and the center of the pipe (point A) is 0.25 m above that interface. The gauge pressure at A is most nearly:",
  (pA, "p_A + γ_w(0.25) − γ_Hg(0.40) = 0 → p_A = 9.81(13.6 × 0.40 − 0.25) = 50.9 kPa."),
  [(GAMMA_W * (sg_hg - 1) * h2, "This uses (SG_Hg − 1), the differential-manometer form, which applies only when water sits on both sides."),
   (GAMMA_W * sg_hg * h2, "This ignores the 0.25 m column of water between A and the interface."),
   (GAMMA_W * (sg_hg * h2 + h1), "This adds the water column; moving down from A to the interface increases pressure, so it must be subtracted to find p_A.")],
  f"""Start at A and move through the manometer to the open end, adding \\(\\gamma h\\) going down and subtracting going up:

\\[p_A + \\gamma_w (0.25) - \\gamma_{{Hg}}(0.40) = 0\\]

\\[p_A = (9.81)\\left[(13.6)(0.40) - 0.25\\right] = (9.81)(5.19) = {pA:.1f}\\ \\text{{kPa (gauge)}}\\]""",
  unit="kPa", figure="flm-manometer.svg")

# 8. Differential manometer between two pipes
dh8 = 0.15
dp8 = GAMMA_W * (sg_hg - 1) * dh8
FIGURES["flm-diff-manometer.svg"] = svg(
    480, 280,
    rect(20, 30, 130, 44, WATER), text(85, 58, "A"), rect(290, 30, 130, 44, WATER), text(355, 58, "B"),
    text(220, 130, "Both pipes carry water;", cls="s"), text(220, 146, "centers at the same elevation", cls="s"),
    fill(71, 74, 28, 136, WATER), fill(341, 74, 28, 106, WATER),
    fill(71, 210, 28, 30, MERCURY), fill(99, 222, 242, 18, MERCURY), fill(341, 180, 28, 60, MERCURY),
    path("M71,74 L71,240 Q71,254 85,254 L355,254 Q369,254 369,240 L369,74"),
    path("M99,74 L99,222 L341,222 L341,74"),
    line(71, 210, 99, 210, "thin"), line(341, 180, 369, 180, "thin"),
    line(99, 210, 395, 210, "dim"), line(369, 180, 395, 180, "dim"),
    vdim(395, 180, 210, "150 mm"),
    text(220, 272, "Mercury, SG = 13.6", cls="s"),
)
q(8, "Fluid statics", 5,
  "A differential mercury manometer (SG = 13.6) connects two water pipes, A and B, whose centers are at the same elevation. The mercury levels differ by 150 mm, as shown. The pressure difference \\(p_A - p_B\\) is most nearly:",
  (dp8, "p_A − p_B = (γ_Hg − γ_w)Δh = 9.81(13.6 − 1)(0.15) = 18.5 kPa."),
  [(GAMMA_W * dh8, "This uses the specific weight of water only."),
   (GAMMA_W * sg_hg * dh8, "This uses γ_Hg alone; the water above the mercury in the other leg reduces the difference to (γ_Hg − γ_w)."),
   (dp8 * 10, "This is 10 times too large (mm converted to m incorrectly).")],
  f"""Trace from A down the left leg to the lower mercury surface, then up the right leg to B. Because both legs are full of water above the mercury, the water columns cancel except across \\(\\Delta h\\):

\\[p_A - p_B = (\\gamma_{{Hg}} - \\gamma_w)\\,\\Delta h = (9.81)(13.6 - 1)(0.150) = {dp8:.1f}\\ \\text{{kPa}}\\]

The mercury is pushed down on the A side, so A is at the higher pressure.""",
  unit="kPa", figure="flm-diff-manometer.svg")

# 9. Hydrostatic force on a vertical rectangular gate
b9, H9, top9 = 2.0, 3.0, 1.0
hc9 = top9 + H9 / 2
F9 = GAMMA_W * hc9 * b9 * H9
FIGURES["flm-vertical-gate.svg"] = svg(
    380, 280,
    fill(40, 40, 200, 220, WATER), line(40, 40, 240, 40, "thin"), surface(110, 40),
    hatch(240, 20, 18, 60), line(240, 20, 240, 80), hatch(240, 200, 18, 60), line(240, 200, 240, 260),
    rect(240, 80, 10, 120, STEEL), text(200, 145, "Gate", "end"),
    line(40, 260, 258, 260),
    vdim(300, 40, 80, "1 m", ext=258), vdim(300, 80, 200, "3 m", ext=258),
    text(150, 225, "Water", cls="s"), text(255, 275, "Gate width = 2 m (into page)", cls="s"),
)
q(9, "Fluid statics", 4,
  "A vertical rectangular gate 2 m wide and 3 m tall holds back water, as shown. The top of the gate is 1 m below the free surface. The resultant hydrostatic force on the gate is most nearly:",
  (F9, "F = γ h_c A = 9.81(1 + 1.5)(2 × 3) = 147 kN."),
  [(GAMMA_W * 1.0 * 6, "This uses the depth of the top edge (1 m) instead of the depth of the centroid."),
   (GAMMA_W * 1.5 * 6, "This uses half the gate height (1.5 m) as the centroid depth, forgetting the 1 m of water above the gate."),
   (GAMMA_W * 4.0 * 6, "This uses the depth of the bottom edge (4 m); the average pressure acts at the centroid.")],
  f"""The resultant force on a plane surface equals the pressure at its centroid times its area:

\\[h_c = 1 + \\frac{{3}}{{2}} = 2.5\\ \\text{{m}}, \\qquad A = (2)(3) = 6\\ \\text{{m}}^2\\]

\\[F = \\gamma h_c A = (9.81)(2.5)(6) = {F9:.0f}\\ \\text{{kN}}\\]

The force acts below the centroid, at the center of pressure: \\(y_{{cp}} = y_c + \\dfrac{{I_c}}{{y_c A}} = 2.5 + \\dfrac{{(2)(3)^3/12}}{{(2.5)(6)}} = 2.80\\ \\text{{m}}\\) below the surface.""",
  unit="kN", figure="flm-vertical-gate.svg")

# 10. Hinged gate held by a stop at the bottom
b10, H10 = 1.5, 2.0
F10 = GAMMA_W * (H10 / 2) * b10 * H10
arm = 2 * H10 / 3
R10 = F10 * arm / H10
FIGURES["flm-hinged-gate.svg"] = svg(
    400, 260,
    fill(40, 50, 200, 170, WATER), line(40, 50, 240, 50, "thin"), surface(110, 50),
    hatch(240, 20, 40, 30), line(240, 50, 280, 50), line(240, 20, 240, 50),
    '<circle cx="245" cy="50" r="6" class="o" style="fill:#fff"/>', text(258, 40, "Hinge", "start"),
    rect(240, 50, 10, 120, STEEL),
    hatch(240, 190, 40, 30), line(240, 190, 280, 190), line(240, 170, 240, 220),
    poly([(250, 170), (264, 170), (250, 182)], "#111", "thin"), text(268, 182, "Stop", "start"),
    line(40, 220, 240, 220),
    vdim(320, 50, 170, "2 m", ext=280),
    text(140, 150, "Water", cls="s"), text(200, 250, "Gate width = 1.5 m (into page)", cls="s"),
    text(200, 110, "Gate", "end", "s"),
)
q(10, "Fluid statics", 7,
  "A 1.5-m-wide rectangular gate, 2 m tall, is hinged at its top edge, which is level with the free surface of the water. The gate is held closed by a stop at its bottom edge. Neglecting the gate's weight and hinge friction, the force the stop exerts on the gate is most nearly:",
  (R10, "F = 29.4 kN acting 2/3 of the way down (1.33 m); moments about the hinge: R(2) = 29.4(1.33) → R = 19.6 kN."),
  [(F10 / 2, "This places the resultant at the centroid (1 m down) instead of at the center of pressure."),
   (F10 / 3, "This uses the wrong moment arm (1/3 of the height from the hinge)."),
   (F10, "This is the total hydrostatic force; the hinge carries part of it, so the stop carries less.")],
  f"""**Resultant force:** the centroid is 1 m deep and \\(A = (1.5)(2) = 3\\ \\text{{m}}^2\\):

\\[F = \\gamma h_c A = (9.81)(1)(3) = {F10:.2f}\\ \\text{{kN}}\\]

**Location:** for a rectangle starting at the free surface, the pressure is triangular and the resultant acts at \\(2H/3\\) below the surface:

\\[y_{{cp}} = y_c + \\frac{{I_c}}{{y_c A}} = 1 + \\frac{{(1.5)(2)^3/12}}{{(1)(3)}} = 1.333\\ \\text{{m}}\\]

**Moments about the hinge:**

\\[R(2) = F(1.333) \\quad\\Rightarrow\\quad R = \\frac{{({F10:.2f})(1.333)}}{{2}} = {R10:.1f}\\ \\text{{kN}}\\]""",
  unit="kN", figure="flm-hinged-gate.svg")

# 11. Floating block draft
side, sg_wood = 0.30, 0.60
draft = sg_wood * side
q(11, "Fluid statics", 3,
  "A solid wooden cube, 0.30 m on each side, with a specific gravity of 0.60 floats upright in fresh water. The depth of the cube below the water surface is most nearly:",
  (draft, "Weight = buoyancy: 0.60(0.30) = submerged depth = 0.18 m."),
  [((1 - sg_wood) * side, "This is the height above the water (0.40 × 0.30), not the depth below it."),
   (side / 2, "This assumes the cube floats half submerged, which is true only for SG = 0.5."),
   (side * sg_wood ** (1 / 3), "This treats the submerged part as a smaller cube (d³ = SG × 0.30³); only the depth changes, not the plan area.")],
  f"""A floating body displaces its own weight of water:

\\[\\gamma_{{wood}}\\,(0.30)^3 = \\gamma_w\\,(0.30)^2\\,d\\]

\\[d = SG \\times 0.30 = (0.60)(0.30) = {draft:.2f}\\ \\text{{m}}\\]

Shortcut: for a prism floating upright, the submerged fraction of its height equals its specific gravity.""",
  unit="m")

# 12. Specific gravity from weight in air and in water
Wair, Wwater = 500.0, 320.0
sg12 = Wair / (Wair - Wwater)
FIGURES["flm-weighing.svg"] = svg(
    300, 280,
    hatch(70, 10, 160, 14), line(70, 24, 230, 24),
    line(150, 24, 150, 40), rect(135, 40, 30, 46, STEEL), text(175, 66, "Spring scale", "start", "s"),
    line(150, 86, 150, 150, "thin"),
    path("M60,110 L60,260 L240,260 L240,110"), fill(61, 130, 178, 129, WATER), line(60, 130, 240, 130, "thin"),
    surface(210, 130),
    rect(125, 150, 50, 50, "#bdbdbd"), text(150, 230, "Object", cls="s"),
    text(150, 275, "Reads 500 N in air, 320 N in water", cls="s"),
)
q(12, "Fluid statics", 4,
  "An object weighs 500 N in air. When it is fully submerged in water and hung from a spring scale, as shown, the scale reads 320 N. The specific gravity of the object is most nearly:",
  (sg12, "Buoyancy = 500 − 320 = 180 N = weight of displaced water; SG = 500/180 = 2.78."),
  [(Wwater / Wair, "This is the ratio of the two scale readings."),
   ((Wair - Wwater) / Wair, "This is the buoyant force divided by the weight, the inverse of the specific gravity."),
   (Wair / Wwater, "This divides the weight by the submerged reading instead of by the buoyant force.")],
  f"""The loss of weight in water is the buoyant force, which equals the weight of the displaced water:

\\[F_B = 500 - 320 = 180\\ \\text{{N}} = \\gamma_w V\\]

The object's weight is \\(\\gamma_{{obj}} V = 500\\ \\text{{N}}\\). Dividing the two:

\\[SG = \\frac{{\\gamma_{{obj}}}}{{\\gamma_w}} = \\frac{{500}}{{180}} = {sg12:.2f}\\]""",
  figure="flm-weighing.svg")

# 13. Pressure at depth in USCS units
sg_sea, depth = 1.03, 20.0
p13 = GAMMA_W_US * sg_sea * depth / 144
q(13, "Fluid statics", 2,
  "The gauge pressure 20 ft below the surface of seawater (SG = 1.03) is most nearly:",
  (p13, "p = γh = (1.03 × 62.4)(20) = 1,285 lbf/ft², ÷ 144 = 8.93 psi."),
  [(p13 / 12, "This divides by 12 instead of by 144 (in² per ft²)."),
   (GAMMA_W_US * depth / 144, "This uses fresh water (62.4 lbf/ft³) instead of seawater."),
   (GAMMA_W_US * depth / sg_sea / 144, "This divides by the specific gravity instead of multiplying by it.")],
  f"""\\[p = \\gamma h = (1.03)(62.4\\ \\text{{lbf/ft}}^3)(20\\ \\text{{ft}}) = 1{{,}}285\\ \\text{{lbf/ft}}^2\\]

Convert to psi using 144 in²/ft²:

\\[p = \\frac{{1{{,}}285}}{{144}} = {p13:.2f}\\ \\text{{psi (gauge)}}\\]""",
  unit="psi")


# =====================================================================
# Energy, impulse, and momentum
# =====================================================================

# 14. Continuity in a reducer
D1, D2, V1 = 0.300, 0.150, 1.5
V2 = V1 * (D1 / D2) ** 2
FIGURES["flm-reducer.svg"] = svg(
    460, 170,
    fill(20, 40, 180, 90, WATER), poly([(200, 40), (260, 62), (260, 108), (200, 130)], WATER, "thin"), fill(260, 62, 180, 46, WATER),
    path("M20,40 L200,40 L260,62 L440,62"), path("M20,130 L200,130 L260,108 L440,108"),
    line(20, 85, 440, 85, "dash"),
    arrow(60, 85, 120, 85), text(90, 76, "V₁ = 1.5 m/s"),
    arrow(330, 85, 390, 85), text(360, 76, "V₂ = ?"),
    vdim(12, 40, 130, "300 mm", side="left"), vdim(450, 62, 108, "150 mm"),
    text(110, 158, "Section 1", cls="s"), text(350, 158, "Section 2", cls="s"),
    left=60,
)
q(14, "Energy, impulse, and momentum of fluids", 2,
  "Water flows through a pipe that reduces from 300 mm to 150 mm in diameter, as shown. The velocity in the 300-mm pipe is 1.5 m/s. The velocity in the 150-mm pipe is most nearly:",
  (V2, "V₂ = V₁(D₁/D₂)² = 1.5(2)² = 6.0 m/s."),
  [(V1 * D1 / D2, "This scales velocity by the diameter ratio; it scales by the area ratio, the diameter ratio squared."),
   (V1 * (D2 / D1) ** 2, "This inverts the area ratio; the velocity increases where the pipe is smaller."),
   (V1 * (D1 / D2) ** 3, "This uses the cube of the diameter ratio.")],
  f"""Continuity for incompressible flow: \\(Q = A_1 V_1 = A_2 V_2\\). With \\(A = \\pi D^2/4\\):

\\[V_2 = V_1 \\left(\\frac{{D_1}}{{D_2}}\\right)^2 = (1.5)\\left(\\frac{{300}}{{150}}\\right)^2 = {V2:.1f}\\ \\text{{m/s}}\\]

Halving the diameter quarters the area, so the velocity is four times larger.""",
  unit="m/s", figure="flm-reducer.svg")

# 15. Bernoulli across a contraction
Qb, Da, Db, pa = 0.050, 0.200, 0.100, 200.0
Aa, Ab = math.pi * Da**2 / 4, math.pi * Db**2 / 4
Va, Vb = Qb / Aa, Qb / Ab
pb = pa - RHO_W * (Vb**2 - Va**2) / 2 / 1000
FIGURES["flm-contraction.svg"] = svg(
    460, 170,
    fill(20, 40, 190, 90, WATER), poly([(210, 40), (250, 62), (250, 108), (210, 130)], WATER, "thin"), fill(250, 62, 190, 46, WATER),
    path("M20,40 L210,40 L250,62 L440,62"), path("M20,130 L210,130 L250,108 L440,108"),
    line(20, 85, 440, 85, "dash"), arrow(40, 85, 90, 85),
    text(40, 72, "Q = 0.05 m³/s", "start"),
    text(130, 115, "1", cls="i"), text(350, 100, "2", cls="i"),
    text(120, 158, "D₁ = 200 mm, p₁ = 200 kPa", cls="s"), text(345, 158, "D₂ = 100 mm, p₂ = ?", cls="s"),
    text(345, 40, "Horizontal pipe", cls="s"),
)
q(15, "Energy, impulse, and momentum of fluids", 6,
  "Water flows at \\(0.05\\ \\text{m}^3/\\text{s}\\) through a horizontal pipe that contracts from 200 mm to 100 mm in diameter, as shown. The pressure in the 200-mm section is 200 kPa. Neglecting losses, the pressure in the 100-mm section is most nearly:",
  (pb, "V₁ = 1.59 m/s, V₂ = 6.37 m/s; p₂ = 200 − 1000(6.37² − 1.59²)/2 ÷ 1000 = 181 kPa."),
  [(pa - RHO_W * (Vb**2 - Va**2) / 1000, "This leaves out the 1/2 in the kinetic-energy term ρV²/2."),
   (pa - RHO_W * ((Qb / Db**2)**2 - (Qb / Da**2)**2) / 2 / 1000, "This computes the velocities as Q/D², leaving out the π/4 in the area."),
   (pa + RHO_W * (Vb**2 - Va**2) / 2 / 1000, "This has the sign reversed: pressure drops where the velocity rises.")],
  f"""**Velocities** from continuity:

\\[V_1 = \\frac{{Q}}{{A_1}} = \\frac{{0.05}}{{\\pi(0.2)^2/4}} = {Va:.2f}\\ \\text{{m/s}}, \\qquad V_2 = \\frac{{0.05}}{{\\pi(0.1)^2/4}} = {Vb:.2f}\\ \\text{{m/s}}\\]

**Bernoulli** between 1 and 2 (horizontal, so \\(z_1 = z_2\\)):

\\[p_2 = p_1 - \\frac{{\\rho}}{{2}}\\left(V_2^2 - V_1^2\\right) = 200 - \\frac{{1000}}{{2}}\\left({Vb:.2f}^2 - {Va:.2f}^2\\right)\\frac{{1}}{{1000}} = {pb:.0f}\\ \\text{{kPa}}\\]""",
  unit="kPa", figure="flm-contraction.svg")

# 17. Darcy-Weisbach head loss  (numbered 16 in display order below)
L17, D17, V17, f17 = 500.0, 0.30, 2.0, 0.020
hf = f17 * (L17 / D17) * V17**2 / (2 * G)

# 18. Laminar friction factor
nu18, V18, D18 = 1.0e-6, 0.05, 0.025
Re18 = V18 * D18 / nu18
f18 = 64 / Re18

# 19. Pump power
zA, zB, Q19, hL19, eta = 10.0, 60.0, 0.10, 8.0, 0.80
Hp = (zB - zA) + hL19
P19 = GAMMA_W * Q19 * Hp / eta
FIGURES["flm-pump-system.svg"] = svg(
    500, 270,
    # lower reservoir
    path("M20,170 L20,240 L150,240 L150,170"), fill(21, 190, 128, 49, WATER), line(20, 190, 150, 190, "thin"), surface(60, 190),
    text(85, 225, "A", cls="i"), text(85, 262, "El. 10 m", cls="s"),
    # pipe to pump to upper reservoir
    path("M150,215 L230,215"), path("M150,229 L230,229"),
    '<circle cx="250" cy="222" r="20" class="o" style="fill:#fff"/>', text(250, 227, "P"),
    path("M270,215 L330,215 L330,95 L360,95"), path("M270,229 L344,229 L344,109 L360,109"),
    # upper reservoir
    path("M360,40 L360,140 L480,140 L480,40"), fill(361, 60, 118, 79, WATER), line(360, 60, 480, 60, "thin"), surface(440, 60),
    text(420, 110, "B", cls="i"), text(420, 30, "El. 60 m", cls="s"),
    text(250, 170, "Pump, η = 80%", cls="s"),
)
q(19, "Energy, impulse, and momentum of fluids", 7,
  "A pump delivers \\(0.10\\ \\text{m}^3/\\text{s}\\) of water from reservoir A (water surface elevation 10 m) to reservoir B (water surface elevation 60 m), as shown. The total head loss in the pipes is 8 m, and the pump efficiency is 80%. The power that must be supplied to the pump is most nearly:",
  (P19, "h_p = 50 + 8 = 58 m; P = γQh_p/η = 9.81(0.10)(58)/0.80 = 71.1 kW."),
  [(GAMMA_W * Q19 * Hp * eta, "This multiplies by the efficiency; input power is larger than the power given to the water, so divide by η."),
   (GAMMA_W * Q19 * Hp, "This is the power delivered to the water (water power); the input must also cover the pump's 20% losses."),
   (GAMMA_W * Q19 * (zB - zA) / eta, "This leaves out the 8 m of head loss.")],
  f"""**Energy equation** from surface A to surface B (both open, velocities negligible):

\\[z_A + h_p = z_B + h_L \\quad\\Rightarrow\\quad h_p = (60 - 10) + 8 = {Hp:.0f}\\ \\text{{m}}\\]

**Power:** the water receives \\(\\gamma Q h_p\\); the motor must supply that divided by the efficiency:

\\[P = \\frac{{\\gamma Q h_p}}{{\\eta}} = \\frac{{(9.81)(0.10)({Hp:.0f})}}{{0.80}} = {P19:.1f}\\ \\text{{kW}}\\]""",
  unit="kW", figure="flm-pump-system.svg")

q(17, "Energy, impulse, and momentum of fluids", 4,
  "Water flows at 2 m/s through a 500-m-long pipe with a diameter of 0.30 m. The Darcy friction factor is 0.020. The head loss due to friction is most nearly:",
  (hf, "h_f = f(L/D)(V²/2g) = 0.020(500/0.30)(2²/19.62) = 6.80 m."),
  [(f17 * (L17 / D17) * V17 / (2 * G), "This uses V instead of V² in the velocity head."),
   (f17 * (L17 / 300) * V17**2 / (2 * G), "This uses D = 300 (mm) in L/D; both lengths must be in meters (L/D = 1,667)."),
   (f17 * (L17 / D17) * V17**2 / G, "This leaves out the 2 in the velocity head V²/2g.")],
  f"""Darcy–Weisbach equation:

\\[h_f = f \\frac{{L}}{{D}} \\frac{{V^2}}{{2g}} = (0.020)\\left(\\frac{{500}}{{0.30}}\\right)\\left(\\frac{{2^2}}{{2(9.81)}}\\right) = (0.020)(1{{,}}667)(0.204) = {hf:.2f}\\ \\text{{m}}\\]""",
  unit="m")

q(18, "Energy, impulse, and momentum of fluids", 5,
  "Water (kinematic viscosity \\(\\nu = 1.0 \\times 10^{-6}\\ \\text{m}^2/\\text{s}\\)) flows at 0.05 m/s through a tube with a 25-mm inside diameter. The Darcy friction factor is most nearly:",
  (f18, "Re = VD/ν = 0.05(0.025)/10⁻⁶ = 1,250 → laminar, so f = 64/Re = 0.0512."),
  [(32 / Re18, "This uses 32/Re; the Darcy friction factor for laminar flow is 64/Re (16/Re is the Fanning factor)."),
   (16 / Re18, "This is the Fanning friction factor (16/Re), which is one-quarter of the Darcy factor."),
   (64 / (Re18 / 2), "This uses the radius instead of the diameter in the Reynolds number.")],
  f"""**Check the flow regime first:**

\\[Re = \\frac{{VD}}{{\\nu}} = \\frac{{(0.05)(0.025)}}{{1.0 \\times 10^{{-6}}}} = {Re18:,.0f}\\]

\\(Re < 2{{,}}100\\), so the flow is **laminar** and the Moody diagram is not needed:

\\[f = \\frac{{64}}{{Re}} = \\frac{{64}}{{{Re18:,.0f}}} = {f18:.4f}\\]""",
  fmt=lambda x: f"{x:.4f}")

# 20. Jet on a flat plate
dj, Vj = 0.050, 20.0
Qj = math.pi * dj**2 / 4 * Vj
F20 = RHO_W * Qj * Vj
FIGURES["flm-jet-plate.svg"] = svg(
    420, 200,
    rect(20, 80, 60, 40, STEEL), poly([(80, 80), (110, 90), (110, 110), (80, 120)], STEEL),
    fill(110, 90, 160, 20, WATER), line(110, 90, 270, 90, "thin"), line(110, 110, 270, 110, "thin"),
    arrow(150, 100, 210, 100), text(180, 82, "V = 20 m/s"),
    path("M270,90 Q282,88 284,60 L284,30", "thin"), path("M270,110 Q282,112 284,140 L284,170", "thin"),
    fill(272, 30, 12, 140, WATER),
    rect(284, 20, 14, 160, STEEL), hatch(298, 20, 18, 160), line(298, 20, 298, 180),
    text(120, 140, "d = 50 mm", cls="s"), text(360, 105, "Fixed", "start", "s"), text(360, 121, "plate", "start", "s"),
)
q(20, "Energy, impulse, and momentum of fluids", 5,
  "A 50-mm-diameter water jet with a velocity of 20 m/s strikes a fixed flat plate at right angles and spreads out along the plate, as shown. The force of the jet on the plate is most nearly:",
  (F20, "F = ρQV = 1000(0.0393)(20) = 785 N."),
  [(RHO_W * Qj, "This is the mass flow rate ρQ in kg/s; the force is ρQ times the change in velocity."),
   (F20 / 2, "This uses ρQV/2, mixing in the kinetic-energy form."),
   (2 * F20, "This is the force for a cup that turns the jet back 180° (ρQ · 2V), not a flat plate.")],
  f"""**Flow rate:** \\(Q = AV = \\dfrac{{\\pi (0.05)^2}}{{4}}(20) = {Qj:.4f}\\ \\text{{m}}^3/\\text{{s}}\\)

**Momentum in the jet direction:** the water arrives at 20 m/s and leaves along the plate with no velocity component in the jet direction:

\\[F = \\rho Q (V_{{in}} - V_{{out}}) = (1000)({Qj:.4f})(20 - 0) = {F20:.0f}\\ \\text{{N}}\\]""",
  unit="N", figure="flm-jet-plate.svg")

# 21. Jet deflected by a fixed vane
Q21, V21, ang = 0.010, 25.0, 60.0
Fx = RHO_W * Q21 * V21 * (1 - math.cos(math.radians(ang)))
Fy = RHO_W * Q21 * V21 * math.sin(math.radians(ang))
R21 = math.hypot(Fx, Fy)
FIGURES["flm-vane.svg"] = svg(
    420, 240,
    rect(20, 150, 50, 30, STEEL), poly([(70, 150), (95, 158), (95, 172), (70, 180)], STEEL),
    fill(95, 158, 130, 14, WATER), line(95, 158, 225, 158, "thin"), line(95, 172, 225, 172, "thin"),
    arrow(120, 165, 180, 165), text(150, 148, "V = 25 m/s"),
    path("M225,158 Q265,158 290,115", "thin"), path("M225,172 Q275,172 302,122", "thin"),
    path("M225,180 Q285,180 312,128", "o", STEEL), line(290, 115, 312, 128, "thin"),
    path("M290,115 L330,45", "thin"), path("M302,122 L342,52", "thin"),
    arrow(316, 84, 336, 50),
    line(300, 120, 380, 120, "dash"), path("M350,120 A50,50 0 0,0 325,77", "thin"), text(362, 98, "60°", "start"),
    hatch(240, 190, 90, 16), line(240, 190, 330, 190), line(285, 180, 285, 190),
    text(120, 205, "Q = 0.010 m³/s", cls="s"), text(270, 225, "Fixed vane", cls="s"),
)
q(21, "Energy, impulse, and momentum of fluids", 8,
  "A horizontal water jet (\\(Q = 0.010\\ \\text{m}^3/\\text{s}\\), V = 25 m/s) is deflected 60° by a fixed vane, as shown. Neglecting friction and gravity, the magnitude of the resultant force of the water on the vane is most nearly:",
  (R21, "F_x = ρQV(1 − cos 60°) = 125 N, F_y = ρQV sin 60° = 217 N; R = √(125² + 217²) = 250 N."),
  [(Fx, "This is only the horizontal component, ρQV(1 − cos θ)."),
   (Fy, "This is only the vertical component, ρQV sin θ."),
   (RHO_W * Q21 * V21 * (1 + math.cos(math.radians(ang))), "This uses (1 + cos θ), which applies to a jet turned back past 90°, and ignores the vertical component.")],
  f"""With no friction the speed is unchanged, so the jet leaves at 25 m/s at 60° above the horizontal. Mass flow: \\(\\rho Q = (1000)(0.010) = 10\\ \\text{{kg/s}}\\).

\\[F_x = \\rho Q V(1 - \\cos 60^\\circ) = (10)(25)(0.5) = {Fx:.0f}\\ \\text{{N}}\\]

\\[F_y = \\rho Q V \\sin 60^\\circ = (10)(25)(0.866) = {Fy:.0f}\\ \\text{{N}}\\]

\\[R = \\sqrt{{F_x^2 + F_y^2}} = \\sqrt{{{Fx:.0f}^2 + {Fy:.0f}^2}} = {R21:.0f}\\ \\text{{N}}\\]

Shortcut: \\(R = 2\\rho Q V \\sin(\\theta/2) = 2(10)(25)\\sin 30^\\circ = 250\\ \\text{{N}}\\).""",
  unit="N", figure="flm-vane.svg")

# 22. EGL vs HGL (conceptual)
FIGURES["flm-egl-hgl.svg"] = svg(
    500, 250,
    path("M20,40 L20,200 L120,200"), fill(21, 60, 110, 139, WATER), line(20, 60, 130, 60, "thin"), surface(60, 60),
    path("M120,175 L120,140"),
    fill(120, 175, 360, 18, WATER), line(120, 175, 480, 175), line(120, 193, 480, 193),
    arrow(470, 184, 495, 184),
    line(20, 60, 480, 95, "dash"), text(330, 72, "Line 1", "start"),
    line(140, 103, 480, 128, "o"), text(330, 108, "Line 2", "start"),
    vdim(420, 91, 124, "x", ext=None),
    hatch(20, 200, 110, 14), text(300, 230, "Pipe discharging from a reservoir", cls="s"),
)
text_q(22, "Energy, impulse, and momentum of fluids", 3,
  "Water flows from a reservoir through a pipe of constant diameter, as shown. Line 1 is the energy grade line (EGL) and Line 2 is the hydraulic grade line (HGL). The vertical distance \\(x\\) between them equals the:",
  [("pressure head, \\(p/\\gamma\\)", False, "The pressure head is the distance from the pipe up to the HGL."),
   ("velocity head, \\(V^2/2g\\)", True, "EGL = HGL + V²/2g, so the gap between them is the velocity head."),
   ("elevation head, \\(z\\)", False, "The elevation head is the height of the pipe above the datum."),
   ("head loss due to friction, \\(h_f\\)", False, "Friction loss is shown by the downward slope of both lines, not the gap between them.")],
  """The total head along a pipe is

\\[H = z + \\frac{p}{\\gamma} + \\frac{V^2}{2g}\\]

* The **HGL** is at height \\(z + p/\\gamma\\): where the water would rise in a piezometer.
* The **EGL** is at height \\(z + p/\\gamma + V^2/2g\\): where it would rise in a Pitot tube.

So the EGL lies above the HGL by the **velocity head**, \\(V^2/2g\\). In a pipe of constant diameter, V is constant and the two lines are parallel. Both slope down at the friction slope \\(h_f/L\\).""",
  figure="flm-egl-hgl.svg")


# =====================================================================
# Flow measurement
# =====================================================================

# 16. Orifice discharge from a tank
H16, d16, Cd16 = 4.0, 0.050, 0.62
A16 = math.pi * d16**2 / 4
Q16 = Cd16 * A16 * math.sqrt(2 * G * H16)
FIGURES["flm-orifice-tank.svg"] = svg(
    400, 260,
    path("M60,30 L60,220 L260,220 L260,30"), fill(61, 60, 198, 159, WATER), line(60, 60, 260, 60, "thin"), surface(110, 60),
    line(258, 186, 262, 186), line(258, 202, 262, 202),
    path("M262,186 Q310,190 340,240", "thin"), path("M262,202 Q300,206 324,240", "thin"),
    fill(258, 187, 4, 14, WATER),
    vdim(290, 60, 194, "4 m", ext=260), line(240, 194, 300, 194, "dash"),
    text(160, 150, "Water", cls="s"), text(160, 245, "Orifice: d = 50 mm, C = 0.62", cls="s"),
)
q(16, "Flow measurement", 4,
  "Water discharges to the atmosphere through a 50-mm-diameter sharp-edged orifice in the side of a large open tank. The water surface is held 4 m above the center of the orifice, as shown. The orifice discharge coefficient is 0.62. The flow rate is most nearly:",
  (Q16 * 1000, "Q = C A √(2gh) = 0.62(0.001963)√(2 × 9.81 × 4) = 0.0108 m³/s = 10.8 L/s."),
  [(Cd16 * A16 * math.sqrt(G * H16) * 1000, "This uses √(gh) instead of √(2gh)."),
   (A16 * math.sqrt(2 * G * H16) * 1000, "This leaves out the discharge coefficient (ideal flow)."),
   (Cd16 * math.pi * d16**2 * math.sqrt(2 * G * H16) * 1000, "This uses πd² for the area, which is four times too large.")],
  f"""**Torricelli's theorem** gives the ideal jet velocity, and the discharge coefficient accounts for contraction and friction:

\\[Q = C A_0 \\sqrt{{2gh}}, \\qquad A_0 = \\frac{{\\pi (0.05)^2}}{{4}} = 0.001963\\ \\text{{m}}^2\\]

\\[Q = (0.62)(0.001963)\\sqrt{{2(9.81)(4)}} = (0.62)(0.001963)(8.86) = {Q16:.4f}\\ \\text{{m}}^3/\\text{{s}} \\approx {Q16 * 1000:.1f}\\ \\text{{L/s}}\\]""",
  unit="L/s", figure="flm-orifice-tank.svg")

# 23. Pitot-static tube with a mercury manometer
dh23 = 0.080
V23 = math.sqrt(2 * G * dh23 * (sg_hg - 1))
FIGURES["flm-pitot.svg"] = svg(
    520, 260,
    # pipe
    fill(20, 150, 430, 70, WATER), line(20, 150, 450, 150), line(20, 220, 450, 220),
    line(20, 185, 450, 185, "dash"), arrow(40, 185, 95, 185), text(68, 177, "V = ?"),
    # probe: tip facing upstream, stem up through the pipe wall
    path("M200,181 L304,181 L304,40"), path("M200,189 L312,189 L312,48"), line(200, 181, 200, 189),
    text(200, 205, "Pitot-static tube", cls="s"),
    # tubes to the manometer (filled with water)
    path("M304,40 L352,40 L352,128", "thin"), path("M312,48 L340,48 L340,128", "thin"),
    path("M312,48 L404,48"), path("M304,40 L416,40"),
    # U-tube manometer
    fill(353, 40, 14, 72, WATER), fill(405, 48, 14, 44, WATER),
    fill(353, 112, 14, 16, MERCURY), fill(405, 92, 14, 36, MERCURY), fill(353, 122, 66, 14, MERCURY),
    path("M352,40 L352,128 Q352,138 362,138 L410,138 Q420,138 420,128 L420,40"),
    path("M368,52 L368,122 L404,122 L404,52"),
    line(353, 112, 367, 112, "thin"), line(405, 92, 419, 92, "thin"),
    line(420, 112, 450, 112, "dim"), line(420, 92, 450, 92, "dim"),
    vdim(450, 92, 112, "80 mm"),
    text(386, 18, "Mercury manometer, SG = 13.6", cls="s"),
    text(344, 100, "p₀", "end", "s"), text(428, 75, "pₛ", "start", "s"),
)
q(23, "Flow measurement", 6,
  "A Pitot-static tube in a water pipe is connected to a mercury manometer (SG = 13.6), as shown. The manometer reading is 80 mm. The velocity of the water at the tip of the tube is most nearly:",
  (V23, "V = √(2g h (SG_Hg − 1)) = √(2 × 9.81 × 0.080 × 12.6) = 4.45 m/s."),
  [(math.sqrt(2 * G * dh23), "This treats the 80 mm as a column of water; the reading is in mercury."),
   (math.sqrt(2 * G * dh23 * sg_hg), "This uses SG_Hg instead of (SG_Hg − 1); the water above the mercury in both legs must be accounted for."),
   (2 * G * dh23 * (sg_hg - 1), "This forgets to take the square root.")],
  f"""The Pitot-static tube measures the difference between stagnation and static pressure:

\\[\\frac{{p_0 - p_s}}{{\\gamma_w}} = \\frac{{V^2}}{{2g}}\\]

The manometer converts the mercury reading to an equivalent water head:

\\[\\frac{{p_0 - p_s}}{{\\gamma_w}} = h\\left(SG_{{Hg}} - 1\\right) = (0.080)(12.6) = 1.008\\ \\text{{m of water}}\\]

\\[V = \\sqrt{{2g(1.008)}} = \\sqrt{{2(9.81)(1.008)}} = {V23:.2f}\\ \\text{{m/s}}\\]""",
  unit="m/s", figure="flm-pitot.svg")

# 24. Venturi meter
D24a, D24b, dp24, Cv = 0.200, 0.100, 30.0, 0.98
beta4 = (D24b / D24a) ** 4
V24 = Cv * math.sqrt(2 * dp24 * 1000 / RHO_W / (1 - beta4))
A24 = math.pi * D24b**2 / 4
Q24 = V24 * A24
FIGURES["flm-venturi.svg"] = svg(
    480, 210,
    fill(20, 60, 110, 90, WATER), poly([(130, 60), (200, 82), (200, 128), (130, 150)], WATER, "thin"),
    fill(200, 82, 50, 46, WATER), poly([(250, 82), (380, 60), (380, 150), (250, 128)], WATER, "thin"), fill(380, 60, 80, 90, WATER),
    path("M20,60 L130,60 L200,82 L250,82 L380,60 L460,60"), path("M20,150 L130,150 L200,128 L250,128 L380,150 L460,150"),
    line(20, 105, 460, 105, "dash"), arrow(40, 105, 90, 105),
    line(80, 60, 80, 30, "thin"), line(225, 82, 225, 30, "thin"),
    text(80, 22, "p₁"), text(225, 22, "p₂"),
    text(75, 180, "D₁ = 200 mm", cls="s"), text(225, 180, "D₂ = 100 mm", cls="s"),
    text(380, 25, "p₁ − p₂ = 30 kPa", cls="s"), text(380, 42, "C = 0.98", cls="s"),
)
q(24, "Flow measurement", 7,
  "Water flows through a horizontal Venturi meter with a 200-mm inlet and a 100-mm throat, as shown. The pressure difference between the inlet and the throat is 30 kPa, and the meter coefficient is 0.98. The flow rate is most nearly:",
  (Q24, "V₂ = 0.98√(2(30,000)/1000 ÷ (1 − 0.5⁴)) = 7.84 m/s; Q = 7.84 × π(0.1)²/4 = 0.0616 m³/s."),
  [(V24 * math.pi * 0.05**2 / 4, "This uses 50 mm (the throat radius) as the diameter when computing the throat area."),
   (Cv * math.sqrt(2 * dp24 / RHO_W / (1 - beta4)) * A24, "This uses Δp = 30 (kPa) instead of 30,000 Pa, so the velocity is far too small."),
   (V24 * math.pi * D24a**2 / 4, "This multiplies the throat velocity by the inlet area.")],
  f"""Combining Bernoulli and continuity between the inlet (1) and the throat (2):

\\[V_2 = C\\sqrt{{\\frac{{2(p_1 - p_2)/\\rho}}{{1 - (D_2/D_1)^4}}}} = 0.98\\sqrt{{\\frac{{2(30{{,}}000)/1000}}{{1 - (0.5)^4}}}} = 0.98\\sqrt{{64}} = {V24:.2f}\\ \\text{{m/s}}\\]

\\[Q = A_2 V_2 = \\frac{{\\pi(0.10)^2}}{{4}}({V24:.2f}) = {Q24:.4f}\\ \\text{{m}}^3/\\text{{s}}\\]""",
  unit="m³/s", fmt=lambda x: sig(x, 3), figure="flm-venturi.svg")

# 25. Pitot tube in air
rho_air, dp25 = 1.2, 500.0
V25 = math.sqrt(2 * dp25 / rho_air)
q(25, "Flow measurement", 3,
  "A Pitot-static tube in an air duct (air density 1.2 kg/m³) measures a difference of 500 Pa between the stagnation and static pressures. The air velocity is most nearly:",
  (V25, "V = √(2Δp/ρ) = √(2 × 500/1.2) = 28.9 m/s."),
  [(math.sqrt(dp25 / rho_air), "This leaves out the 2 in V = √(2Δp/ρ)."),
   (math.sqrt(2 * dp25 / RHO_W), "This uses the density of water instead of air."),
   (math.sqrt(2 * dp25 / 1000 / rho_air), "This uses Δp = 0.5 (kPa) instead of 500 Pa.")],
  f"""Bernoulli between the free stream and the stagnation point (V = 0 there):

\\[p_0 - p_s = \\frac{{\\rho V^2}}{{2}} \\quad\\Rightarrow\\quad V = \\sqrt{{\\frac{{2(p_0 - p_s)}}{{\\rho}}}} = \\sqrt{{\\frac{{2(500)}}{{1.2}}}} = {V25:.1f}\\ \\text{{m/s}}\\]

Use the density of the **flowing** fluid (air), not of water.""",
  unit="m/s")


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
        print(f'{e["id"]}  {e["skill"][:22]:22}  d={e["difficulty_score"]}  {right["label"]}: {right["text"]}  |  ' +
              "  ".join(c["text"] for c in e["choices"]))


if __name__ == "__main__":
    main()
