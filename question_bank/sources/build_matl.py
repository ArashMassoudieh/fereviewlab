"""Build the Materials question bank (question_bank/matl_batch1.json) and its figures
(static/figures/matl/matl-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_matl.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import STEEL, arrow, hdim, line, path, rect, svg, text

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "matl"
OUT = ROOT / "question_bank" / "matl_batch1.json"
QUESTIONS = []
FIGURES = {}

MIX = "Mix design of concrete and asphalt"
TEST = "Test methods and specifications"
PROP = "Physical and mechanical properties"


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
        "id": f"MATL-{num:04d}", "section": "FEC", "domain": "MATL", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"matl/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"MATL-{num:04d}: choices must differ after rounding: {texts}"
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
G = 62.4  # unit weight of water, lb/ft³

# =====================================================================
# Mix design of concrete and asphalt
# =====================================================================

# 1. Water-cement ratio from sacks
sacks, water1 = 6.5, 290
c1 = sacks * 94
q(1, MIX, 2,
  "A concrete mix contains 6.5 sacks of portland cement and 290 lb of water per cubic yard. The water–cement ratio is most nearly:",
  (water1 / c1, f"One sack of cement weighs 94 lb, so cement = 6.5(94) = {c1:.0f} lb and w/c = 290/{c1:.0f} = {water1 / c1:.2f}."),
  [(water1 / sacks, "This divides by the number of sacks; w/c uses the cement weight, 94 lb per sack."),
   (c1 / water1, "This is the cement–water ratio, c/w, upside down."),
   (water1 / 8.34 / sacks, "This is gallons of water per sack, an older way of stating the ratio, not w/c by weight.")],
  f"""\\[\\frac{{w}}{{c}} = \\frac{{\\text{{mass of water}}}}{{\\text{{mass of cement}}}} = \\frac{{290}}{{6.5(94)}} = \\frac{{290}}{{{c1:.0f}}} = {water1 / c1:.2f}\\]

The ratio is by **weight** and is dimensionless. Lower w/c gives higher strength and lower permeability (Abrams' law).""",
  fmt=lambda x: f"{x:.2f}")

# 2. Absolute volume: fine aggregate by subtraction
cem2, w2, ca2, air2 = 564, 282, 1800, 0.06
v_c, v_w, v_ca, v_air = cem2 / (3.15 * G), w2 / G, ca2 / (2.68 * G), air2 * 27
v_fa = 27 - (v_c + v_w + v_ca + v_air)
fa2 = v_fa * 2.64 * G
q(2, MIX, 5,
  "A 1 yd³ concrete batch contains 564 lb of cement (SG 3.15), 282 lb of water, 1,800 lb of coarse aggregate (SSD, bulk SG 2.68) and 6% entrained air. Using the absolute-volume method, the SSD weight of fine aggregate (bulk SG 2.64) is most nearly:",
  (fa2, f"Fine aggregate volume = 27 − {27 - v_fa:.2f} = {v_fa:.2f} ft³; weight = {v_fa:.2f}(2.64)(62.4) = {fa2:,.0f} lb."),
  [((27 - (v_c + v_w + v_ca)) * 2.64 * G, "This leaves out the 6% air, 1.62 ft³ of the batch."),
   ((27 - (cem2 / G + v_w + v_ca + v_air)) * 2.64 * G, "This finds the cement volume without its specific gravity of 3.15."),
   (v_fa * G, "This converts the fine aggregate volume to weight without its specific gravity.")],
  f"""Each ingredient's absolute volume is \\(V = W/(SG \\times 62.4)\\):

| Ingredient | Volume (ft³) |
|---|---|
| Cement: 564/(3.15 × 62.4) | {v_c:.2f} |
| Water: 282/62.4 | {v_w:.2f} |
| Coarse aggregate: 1,800/(2.68 × 62.4) | {v_ca:.2f} |
| Air: 0.06 × 27 | {v_air:.2f} |
| **Total** | **{27 - v_fa:.2f}** |

\\[V_{{fa}} = 27 - {27 - v_fa:.2f} = {v_fa:.2f}\\ \\text{{ft}}^3, \\qquad W_{{fa}} = {v_fa:.2f}(2.64)(62.4) = {fa2:,.0f}\\ \\text{{lb (SSD)}}\\]""",
  unit="lb")

# 3. Free water in wet sand
fa3, abs3, mc3 = 1200, 0.025, 0.065
od3 = fa3 / (1 + abs3)
free3 = od3 * (mc3 - abs3)
q(3, MIX, 5,
  "A mix design calls for 1,200 lb of fine aggregate in the saturated surface-dry (SSD) condition. The stockpiled sand has an absorption of 2.5% and a moisture content of 6.5%, both based on oven-dry weight. The mixing water must be reduced by most nearly:",
  (free3, f"Oven-dry sand = 1,200/1.025 = {od3:,.1f} lb; free water = {od3:,.1f}(0.065 − 0.025) = {free3:.1f} lb."),
  [(fa3 * abs3, "This is the absorbed water, which stays inside the aggregate and does not add to the mix."),
   (fa3 * mc3, "This is the total moisture; the absorbed part (2.5%) is not free water."),
   (fa3 * (mc3 + abs3), "This adds the absorption to the moisture content; the free water is their difference.")],
  f"""Only the water **above** the SSD condition is free to join the paste.

\\[W_{{od}} = \\frac{{W_{{SSD}}}}{{1 + \\text{{absorption}}}} = \\frac{{1{{,}}200}}{{1.025}} = {od3:,.1f}\\ \\text{{lb}}\\]

\\[\\text{{free water}} = W_{{od}}(MC - \\text{{absorption}}) = {od3:,.1f}(0.065 - 0.025) = {free3:.1f}\\ \\text{{lb}}\\]

Reduce the mixing water by {free3:.1f} lb and weigh out {od3 * (1 + mc3):,.0f} lb of wet sand.""",
  unit="lb")

# 4. Required average strength
fc4, s4 = 4000, 450
r1, r2 = fc4 + 1.34 * s4, fc4 + 2.33 * s4 - 500
q(4, MIX, 4,
  "A concrete producer has a record of 35 consecutive tests with a standard deviation of 450 psi. For a specified strength f′c = 4,000 psi, the required average compressive strength f′cr under ACI 318 is most nearly:",
  (max(r1, r2), f"f′cr is the larger of 4,000 + 1.34(450) = {r1:,.0f} and 4,000 + 2.33(450) − 500 = {r2:,.0f}: {max(r1, r2):,.0f} psi."),
  [(min(r1, r2), "This takes the smaller of the two equations; ACI requires the larger."),
   (fc4 + 1200, "This is the rule for no test record (f′c + 1,200); a record of 30 or more tests is available."),
   (fc4 + s4, "This adds one standard deviation; ACI uses 1.34s and 2.33s − 500.")],
  f"""With at least 30 tests, ACI 318 (for f′c ≤ 5,000 psi) takes the larger of:

\\[f'_{{cr}} = f'_c + 1.34s = 4{{,}}000 + 1.34(450) = {r1:,.0f}\\ \\text{{psi}}\\]

\\[f'_{{cr}} = f'_c + 2.33s - 500 = 4{{,}}000 + 2.33(450) - 500 = {r2:,.0f}\\ \\text{{psi}}\\]

So f′cr = {max(r1, r2):,.0f} psi. The first keeps the average of three tests below f′c only 1% of the time; the second does the same for a single test below f′c − 500.""",
  unit="psi")

# 5. Air entrainment
text_q(5, MIX, 2,
  "The main reason for specifying air-entrained concrete is to:",
  [("Increase the compressive strength", False, "Entrained air lowers strength, by roughly 5% for each 1% of air."),
   ("Speed up the strength gain", False, "That is the job of an accelerating admixture or Type III cement."),
   ("Reduce the water–cement ratio", False, "A water reducer does that; air entrainment adds tiny bubbles."),
   ("Improve resistance to freezing and thawing", True,
    "The tiny bubbles give freezing water room to expand, which protects the paste.")],
  """Air-entraining admixtures create billions of microscopic bubbles (about 0.01–1 mm). When pore water freezes and expands, the bubbles relieve the pressure, so the paste does not crack. Typical air contents are 4–7% for concrete exposed to freezing.

Side effects: better workability, but lower strength (roughly 5% per 1% air), which the mix design offsets with a lower w/c.""")

# 6. Asphalt air voids
gmb, gmm = 2.35, 2.45
vtm = 100 * (1 - gmb / gmm)
q(6, MIX, 3,
  "A compacted asphalt specimen has a bulk specific gravity Gmb = 2.35. The theoretical maximum specific gravity of the mix is Gmm = 2.45. The air voids (VTM) are most nearly:",
  (vtm, f"VTM = 100(1 − 2.35/2.45) = {vtm:.1f}%."),
  [(100 * (gmm / gmb - 1), "This divides by Gmb instead of Gmm."),
   (100 * (gmm - gmb), "This multiplies the difference in specific gravities by 100 without dividing by Gmm."),
   (100 * gmb / gmm, "This is the percent of the volume that is solid, not the air voids.")],
  f"""\\[VTM = 100\\left(1 - \\frac{{G_{{mb}}}}{{G_{{mm}}}}\\right) = 100\\left(1 - \\frac{{2.35}}{{2.45}}\\right) = {vtm:.1f}\\%\\]

Superpave and Marshall designs target about 4% air voids at the design compaction.""",
  fmt=pct)

# 7. VMA
gsb, ps = 2.65, 95
vma = 100 - gmb * ps / gsb
q(7, MIX, 4,
  "For the asphalt mix of the earlier problem (Gmb = 2.35), the aggregate makes up 95% of the mix by weight and has a bulk specific gravity Gsb = 2.65. The voids in the mineral aggregate (VMA) are most nearly:",
  (vma, f"VMA = 100 − 2.35(95)/2.65 = {vma:.1f}%."),
  [(100 - gmb * 100 / gsb, "This leaves out Ps, treating the whole mix as aggregate."),
   (100 - gmb * ps / gmm, "This uses Gmm in place of the aggregate's bulk specific gravity."),
   (100 - gmb * 5 / gsb, "This uses the binder content (5%) where the aggregate content (95%) belongs.")],
  f"""\\[VMA = 100 - \\frac{{G_{{mb}} P_s}}{{G_{{sb}}}} = 100 - \\frac{{2.35(95)}}{{2.65}} = {vma:.1f}\\%\\]

VMA is the space between aggregate particles, filled with binder and air. With VTM = {vtm:.1f}%, the voids filled with asphalt are \\(VFA = (VMA - VTM)/VMA = {100 * (vma - vtm) / vma:.0f}\\%\\).""",
  fmt=pct)

# =====================================================================
# Test methods and specifications
# =====================================================================

# 8. Cylinder strength
P8, d8, L8 = 113_000, 6, 12
A8 = math.pi * d8 ** 2 / 4
q(8, TEST, 2,
  "A standard 6 in × 12 in concrete cylinder fails at a load of 113,000 lb in a compression test (ASTM C39). The compressive strength is most nearly:",
  (P8 / A8, f"A = π(6)²/4 = {A8:.2f} in²; f = 113,000/{A8:.2f} = {P8 / A8:,.0f} psi."),
  [(P8 / d8 ** 2, "This divides by d² and leaves out π/4."),
   (P8 / (math.pi * d8 ** 2), "This uses πd² for the area; with the diameter, the area is πd²/4."),
   (P8 / (d8 * L8), "This divides by the side profile, d × L; the load acts on the circular end.")],
  f"""\\[f'_c = \\frac{{P}}{{A}} = \\frac{{113{{,}}000}}{{\\pi(6)^2/4}} = \\frac{{113{{,}}000}}{{{A8:.2f}}} = {P8 / A8:,.0f}\\ \\text{{psi}}\\]

A strength test is normally the average of two 6 × 12 in (or three 4 × 8 in) cylinders tested at 28 days.""",
  unit="psi")

# 9. Split tension
P9, L9, D9 = 180_000, 300, 150
T9 = 2 * P9 / (math.pi * L9 * D9)
s = 1.0
FIGURES["matl-split.svg"] = svg(380, 230,
    rect(70, 30, 240, 14, STEEL), rect(70, 186, 240, 14, STEEL),
    f'<ellipse cx="190" cy="115" rx="70" ry="70" class="o" style="fill:#f4f4f4"/>',
    line(190, 45, 190, 185, "dash"),
    arrow(190, 6, 190, 28, 1.8), arrow(190, 224, 190, 202, 1.8),
    text(200, 18, "P", "start"), text(200, 222, "P", "start"),
    text(270, 120, "D = 150 mm", "start"), text(12, 112, "length into page", "start", "s"), text(12, 128, "L = 300 mm", "start", "s"),
    text(197, 160, "split plane", "start", "s"))
q(9, TEST, 3,
  "A 150 mm × 300 mm concrete cylinder is tested on its side in a splitting tensile test (ASTM C496), as shown, and splits at a load of 180 kN. The splitting tensile strength is most nearly:",
  (T9, f"T = 2P/(πLD) = 2(180,000)/(π × 300 × 150) = {T9:.2f} MPa."),
  [(P9 / (math.pi * L9 * D9), "This leaves out the 2 in T = 2P/(πLD)."),
   (2 * P9 / (L9 * D9), "This leaves out π."),
   (P9 / (math.pi * D9 ** 2 / 4), "This is P over the end area, the compression-test formula.")],
  f"""\\[T = \\frac{{2P}}{{\\pi L D}} = \\frac{{2(180{{,}}000)}}{{\\pi(300)(150)}} = {T9:.2f}\\ \\text{{MPa}}\\]

The line load produces nearly uniform tension across the vertical diameter. Splitting strength is roughly 10% of the compressive strength.""",
  unit="MPa", figure="matl-split.svg", fmt=lambda x: f"{x:.2f}")

# 10. Third-point flexure
P10, L10, b10, d10 = 7000, 18, 6, 6
R10 = P10 * L10 / (b10 * d10 ** 2)
FIGURES["matl-flexure.svg"] = svg(480, 210,
    rect(40, 90, 360, 40, STEEL),
    f'<circle cx="70" cy="138" r="8" class="o" style="fill:#fff"/>', f'<circle cx="370" cy="138" r="8" class="o" style="fill:#fff"/>',
    line(40, 146, 100, 146), line(340, 146, 400, 146),
    f'<circle cx="170" cy="82" r="8" class="o" style="fill:#fff"/>', f'<circle cx="270" cy="82" r="8" class="o" style="fill:#fff"/>',
    rect(150, 50, 140, 12, "#fff"), line(170, 62, 170, 74), line(270, 62, 270, 74),
    arrow(220, 14, 220, 48, 1.8), text(230, 26, "P = 7,000 lb", "start"),
    hdim(172, 70, 170, "6 in", below=True), hdim(172, 170, 270, "6 in", below=True), hdim(172, 270, 370, "6 in", below=True),
    text(410, 114, "6 × 6 in", "start", "s"), left=0)
q(10, TEST, 4,
  "A 6 in × 6 in concrete beam is tested in flexure over an 18 in span with third-point loading (ASTM C78), as shown. It fails in the middle third at a total load of 7,000 lb. The modulus of rupture is most nearly:",
  (R10, f"R = PL/(bd²) = 7,000(18)/(6 × 6²) = {R10:.0f} psi."),
  [(P10 * L10 / (b10 * d10 ** 3), "This uses bd³ in place of bd²."),
   (P10 * 21 / (b10 * d10 ** 2), "This uses a 21 in beam length; L is the 18 in span between supports."),
   (3 * P10 * L10 / (2 * b10 * d10 ** 2), "This is the center-point loading formula, 3PL/(2bd²).")],
  f"""For third-point loading, the moment in the middle third is \\(M = PL/6\\), so

\\[R = \\frac{{Mc}}{{I}} = \\frac{{(PL/6)(d/2)}}{{bd^3/12}} = \\frac{{PL}}{{bd^2}} = \\frac{{7{{,}}000(18)}}{{6(6)^2}} = {R10:.0f}\\ \\text{{psi}}\\]

The modulus of rupture is about \\(7.5\\sqrt{{f'_c}}\\) psi, used for cracking and pavement design.""",
  unit="psi", figure="matl-flexure.svg")

# 11. ACI acceptance
tests11 = [4400, 4200, 3450, 4500, 4300]
avgs = [sum(tests11[i:i + 3]) / 3 for i in range(3)]
assert min(avgs) >= 4000 and min(tests11) < 3500
text_q(11, TEST, 4,
  "Concrete with f′c = 4,000 psi has five consecutive strength tests (each the average of two cylinders): 4,400, 4,200, 3,450, 4,500 and 4,300 psi. Under ACI 318 acceptance criteria, the concrete is:",
  [("Not acceptable, because one test is more than 500 psi below f′c", True,
    "3,450 psi is below f′c − 500 = 3,500 psi, which fails the individual-test criterion."),
   ("Acceptable, because every average of three consecutive tests is at least 4,000 psi", False,
    "That is only one of the two criteria; a single test also may not fall more than 500 psi below f′c."),
   ("Not acceptable, because one test is below f′c", False,
    "A single test may fall below f′c; the limit is f′c − 500 psi for f′c ≤ 5,000 psi."),
   ("Acceptable, because the average of all five tests exceeds f′c", False,
    "ACI uses averages of three consecutive tests plus a limit on each test, not the overall average.")],
  f"""ACI 318 accepts the strength level when **both** hold:

1. Every average of three consecutive tests is at least f′c. Here the averages are {", ".join(f"{a:,.0f}" for a in avgs)} psi, so this passes.
2. No single test falls below f′c − 500 psi = 3,500 psi (for f′c ≤ 5,000 psi; above that, below 0.90f′c). The 3,450 psi test fails.

So the concrete is not acceptable, and the low result calls for investigation (for example, cores).""")

# 12. Asphalt binder tests
text_q(12, TEST, 2,
  "Which test measures the consistency (hardness) of an asphalt binder by the depth a standard needle sinks into it at 25°C?",
  [("Ductility", False, "Ductility measures how far a binder specimen stretches before breaking."),
   ("Flash point", False, "Flash point is a safety test: the temperature at which vapors ignite."),
   ("Penetration", True, "The penetration test reports the needle depth in 0.1 mm units; softer binders penetrate more."),
   ("Los Angeles abrasion", False, "LA abrasion measures an aggregate's resistance to wear, not a binder property.")],
  """In the penetration test, a 100 g needle rests on the binder for 5 s at 25°C. The depth, in units of 0.1 mm, is the penetration grade (for example, 60–70). Higher penetration means a softer binder.

The newer Performance Grade (PG) system replaces it with tests at the actual service temperatures: the dynamic shear rheometer (DSR) and the bending beam rheometer (BBR).""")

# 13. Charpy
text_q(13, TEST, 2,
  "The Charpy V-notch test is used to measure a steel's:",
  [("Impact toughness, the energy absorbed in fracture", True,
    "A swinging pendulum breaks a notched bar, and the energy it absorbs is the toughness."),
   ("Hardness", False, "Hardness is measured by indentation tests such as Brinell or Rockwell."),
   ("Fatigue endurance limit", False, "Fatigue needs many load cycles, plotted as an S-N curve."),
   ("Yield strength", False, "Yield strength comes from a tension test.")],
  """A pendulum strikes a notched bar, and the drop in the pendulum's swing gives the energy absorbed (ft-lb or J). Tests over a range of temperatures show the **ductile-to-brittle transition**: below it, steel absorbs little energy and fractures in a brittle way. That is why bridge steels have Charpy requirements at a specified service temperature.""")

# =====================================================================
# Physical and mechanical properties
# =====================================================================

# 14. Modulus of elasticity of concrete
fc14 = 6000
Ec = 57_000 * math.sqrt(fc14) / 1000
q(14, PROP, 2,
  "Using the ACI expression for normal-weight concrete, the modulus of elasticity of concrete with f′c = 6,000 psi is most nearly:",
  (Ec, f"Ec = 57,000√6,000 = {Ec * 1000:,.0f} psi ≈ {Ec:,.0f} ksi."),
  [(57_000 * math.sqrt(fc14 / 1000) / 1000, "This uses f′c in ksi inside the square root; the formula needs psi."),
   (4700 * math.sqrt(fc14) / 1000, "This is the SI form, 4,700√f′c, which needs f′c in MPa and gives MPa."),
   (7.5 * math.sqrt(fc14) / 1000, "This is the modulus of rupture, 7.5√f′c, not the modulus of elasticity.")],
  f"""\\[E_c = 57{{,}}000\\sqrt{{f'_c}} = 57{{,}}000\\sqrt{{6{{,}}000}} = {Ec * 1000:,.0f}\\ \\text{{psi}} \\approx {Ec:,.0f}\\ \\text{{ksi}}\\]

(f′c in psi.) In SI, \\(E_c = 4{{,}}700\\sqrt{{f'_c}}\\) with f′c in MPa. Concrete's modulus is roughly one-eighth of steel's 29,000 ksi.""",
  unit="ksi")

# 15. Modulus of rupture
fc15 = 5000
fr = 7.5 * math.sqrt(fc15)
q(15, PROP, 2,
  "For normal-weight concrete with f′c = 5,000 psi, the modulus of rupture given by ACI 318 is most nearly:",
  (fr, f"fr = 7.5√5,000 = {fr:.0f} psi."),
  [(7.5 * math.sqrt(5), "This takes the square root of f′c in ksi; the formula needs psi."),
   (0.62 * math.sqrt(fc15), "This uses the SI coefficient 0.62, which works only with MPa."),
   (0.1 * fc15, "This uses the rough 10% rule for tensile strength, not the ACI expression.")],
  f"""\\[f_r = 7.5\\lambda\\sqrt{{f'_c}} = 7.5(1.0)\\sqrt{{5{{,}}000}} = {fr:.0f}\\ \\text{{psi}}\\]

(f′c in psi; λ = 1.0 for normal-weight concrete.) In SI, \\(f_r = 0.62\\lambda\\sqrt{{f'_c}}\\) MPa.""",
  unit="psi")

# 16. Bulk specific gravity of coarse aggregate
A16, B16, C16 = 2000, 2030, 1260
q(16, PROP, 3,
  "In a coarse aggregate specific gravity test (ASTM C127), a sample has an oven-dry mass of 2,000 g, an SSD mass of 2,030 g and a mass in water of 1,260 g. The bulk (oven-dry) specific gravity is most nearly:",
  (A16 / (B16 - C16), f"Bulk SG = A/(B − C) = 2,000/(2,030 − 1,260) = {A16 / (B16 - C16):.2f}."),
  [(B16 / (B16 - C16), "This is the bulk SSD specific gravity, B/(B − C)."),
   (A16 / (A16 - C16), "This is the apparent specific gravity, A/(A − C), which excludes the permeable pores."),
   (A16 / C16, "This divides by the mass in water; the volume is B − C.")],
  f"""With A = oven-dry, B = SSD and C = in water (all in grams):

\\[G_{{bulk}} = \\frac{{A}}{{B - C}} = \\frac{{2{{,}}000}}{{770}} = {A16 / (B16 - C16):.2f}, \\quad G_{{SSD}} = \\frac{{B}}{{B - C}} = {B16 / (B16 - C16):.2f}, \\quad G_{{app}} = \\frac{{A}}{{A - C}} = {A16 / (A16 - C16):.2f}\\]

Absorption = (B − A)/A = {100 * (B16 - A16) / A16:.1f}%. Mix design uses the bulk values.""",
  fmt=lambda x: f"{x:.2f}")

# 17. Fineness modulus
ret = [3, 15, 35, 60, 82, 96]
fm = sum(ret) / 100
q(17, PROP, 3,
  "A sieve analysis of sand gives these cumulative percentages retained: No. 4, 3%; No. 8, 15%; No. 16, 35%; No. 30, 60%; No. 50, 82%; No. 100, 96%. The fineness modulus is most nearly:",
  (fm, f"FM = (3 + 15 + 35 + 60 + 82 + 96)/100 = {fm:.2f}."),
  [(sum(100 - r for r in ret) / 100, "This sums the percentages passing; FM uses cumulative percent retained."),
   ((sum(ret) + 100) / 100, "This adds the pan (100%); only the standard sieves No. 100 and coarser count."),
   (sum(ret) / 6, "This averages the six values instead of dividing their sum by 100.")],
  f"""\\[FM = \\frac{{\\sum \\text{{cumulative \\% retained (No. 100 and coarser)}}}}{{100}} = \\frac{{291}}{{100}} = {fm:.2f}\\]

Sand for concrete typically has FM between 2.3 and 3.1; a higher FM means a coarser sand.""",
  fmt=lambda x: f"{x:.2f}")

# 18. Percent elongation
L0, Lf = 2.000, 2.48
q(18, PROP, 2,
  "A steel tension specimen with a 2.000 in gauge length measures 2.480 in between the gauge marks after fracture. The percent elongation is most nearly:",
  (100 * (Lf - L0) / L0, f"Elongation = (2.480 − 2.000)/2.000 = 0.24 = {100 * (Lf - L0) / L0:.0f}%."),
  [(100 * (Lf - L0) / Lf, "This divides by the final length; elongation is based on the original gauge length."),
   (100 * Lf / L0, "This is the final length as a percent of the original, not the increase."),
   ((Lf - L0) / L0, "This is the strain as a decimal (0.24), labeled as a percent.")],
  f"""\\[\\%\\ \\text{{elongation}} = \\frac{{L_f - L_0}}{{L_0}} \\times 100 = \\frac{{2.480 - 2.000}}{{2.000}} \\times 100 = {100 * (Lf - L0) / L0:.0f}\\%\\]

Percent elongation and percent reduction of area both measure **ductility**. Structural steels typically elongate 20% or more.""",
  fmt=lambda x: f"{x:.3g}%")

# 19. Toughness on the stress-strain curve
curve = "M 60 200 L 110 60 Q 118 52 130 56 L 150 58 Q 230 18 300 40 Q 330 52 350 80"
FIGURES["matl-curve.svg"] = svg(420, 250,
    f'<path d="{curve} L 350 200 Z" style="fill:#e4e4e4;stroke:none"/>',
    path(curve), line(60, 200, 380, 200), line(60, 200, 60, 20),
    arrow(60, 200, 390, 200, 1), arrow(60, 200, 60, 14, 1),
    line(350, 80, 350, 200, "dash"),
    text(390, 222, "strain ε", "end"), text(68, 22, "stress σ", "start"),
    text(352, 76, "fracture", "start", "s"), text(220, 140, "shaded area", cls="s"))
text_q(19, PROP, 3,
  "The shaded area under the entire engineering stress–strain curve of a steel, from the origin to fracture, as shown, represents the steel's:",
  [("Modulus of elasticity", False, "The modulus is the slope of the straight, elastic part of the curve."),
   ("Modulus of resilience", False, "Resilience is the area under only the elastic part, up to the proportional limit."),
   ("Ductility", False, "Ductility is the strain at fracture, a length along the strain axis, not an area."),
   ("Toughness", True, "The total area is the energy absorbed per unit volume up to fracture.")],
  """Areas under the stress–strain curve are energy per unit volume (in-lb/in³ or J/m³):

- **Modulus of resilience:** area up to the proportional limit, \\(u_r = \\sigma_{pl}^2/(2E)\\), the energy recovered when unloaded.
- **Toughness:** the whole area to fracture, the energy absorbed before breaking.

A tough material needs both strength and ductility.""",
  figure="matl-curve.svg")

# 20. Wood moisture content
wet, dry = 46.0, 38.5
q(20, PROP, 2,
  "A wood specimen weighs 46.0 g as received and 38.5 g after oven drying. Its moisture content is most nearly:",
  (100 * (wet - dry) / dry, f"MC = (46.0 − 38.5)/38.5 = {100 * (wet - dry) / dry:.1f}%, on the oven-dry basis used for wood."),
  [(100 * (wet - dry) / wet, "This divides by the wet weight; wood moisture content is based on the oven-dry weight."),
   (100 * dry / wet, "This is the dry weight as a percent of the wet weight."),
   (100 * wet / dry, "This is the wet weight as a percent of the dry weight, not the water content.")],
  f"""\\[MC = \\frac{{W_{{wet}} - W_{{dry}}}}{{W_{{dry}}}} \\times 100 = \\frac{{46.0 - 38.5}}{{38.5}} \\times 100 = {100 * (wet - dry) / dry:.1f}\\%\\]

Below the fiber saturation point (about 25–30%), wood shrinks and gains strength as it dries. Lumber is called dry at 19% or less.""",
  fmt=pct)


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them,
    and units such as kN·m as kN-m (KaTeX has no middle dot in \text)."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "-")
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
        print(f'{e["id"]}  {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:18]}  |  ' +
              "  ".join(c["text"][:14] for c in e["choices"]))
    assert set(letters.values()) == {5}, letters


if __name__ == "__main__":
    main()
