"""Build Practice Exam 1, part B (question_bank/px1_batch2.json): PX1-0026 to PX1-0050.

Surveying, water resources, structural, geotechnical, transportation and construction
questions for the first 50-question practice exam. Every answer is computed here; each
wrong choice is a named mistake, and numeric choices are listed in increasing order.

    python question_bank/sources/build_px1b.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "question_bank" / "px1_batch2.json"
SET = "PX1"
QUESTIONS = []


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}"


def _entry(num, domain, skill, score, stem, explanation):
    return {
        "id": f"{SET}-{num:04d}", "question_set": SET, "section": "FEC", "domain": domain, "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }


def q(num, domain, skill, score, stem, correct, wrong, explanation, unit="", fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"{SET}-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, domain, skill, score, stem, explanation)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


def text_q(num, domain, skill, score, stem, choices, explanation):
    entry = _entry(num, domain, skill, score, stem, explanation)
    entry["choices"] = [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)]
    assert sum(c for _, c, _ in choices) == 1
    QUESTIONS.append(entry)


money = lambda x: f"${x:,.0f}"

# =====================================================================
# Surveying
# =====================================================================

A1, A2, A3, L12, L23 = 145, 260, 190, 100, 75
V26 = ((A1 + A2) / 2 * L12 + (A2 + A3) / 2 * L23) / 27
q(26, "SURV", "Earthwork and volume computations", 4,
  "Cut cross sections along a roadway have end areas of 145 ft² at station 22+00, 260 ft² at station 23+00 and 190 ft² at station 23+75. By the average end area method, the volume of cut from 22+00 to 23+75 is most nearly:",
  (V26, f"V = [(145 + 260)/2](100) + [(260 + 190)/2](75) = 37,125 ft³ = {V26:,.0f} yd³."),
  [(((A1 + A2) / 2 * 100 + (A2 + A3) / 2 * 100) / 27, "This uses 100 ft for the second interval; 23+00 to 23+75 is only 75 ft."),
   (((A1 + A2) / 2 * 100 + (A2 + A3) / 2 * 175) / 27, "This measures the second interval from 22+00 (175 ft) instead of from 23+00."),
   (((A1 + A2) * 100 + (A2 + A3) * 75) / 27, "This leaves out the 1/2 in the average of the end areas.")],
  f"""Apply the average end area formula to each interval, then add:

\\[V = \\frac{{A_1 + A_2}}{{2}}L_{{12}} + \\frac{{A_2 + A_3}}{{2}}L_{{23}} = \\frac{{145 + 260}}{{2}}(100) + \\frac{{260 + 190}}{{2}}(75)\\]

\\[V = 20,250 + 16,875 = 37,125\\ \\text{{ft}}^3 \\div 27 = {V26:,.0f}\\ \\text{{yd}}^3\\]

Read the station spacing from the stations themselves: 23+00 to 23+75 is 75 ft, not a full station.""",
  unit="yd³", fmt=lambda x: f"{x:,.0f}")

# =====================================================================
# Water resources and environmental
# =====================================================================

Ai, Ci, Ag, Cg, i27, i60 = 10, 0.85, 25, 0.25, 3.2, 1.9
C27 = (Ai * Ci + Ag * Cg) / (Ai + Ag)
Q27 = C27 * i27 * (Ai + Ag)
q(27, "WRE", "Basic hydrology", 3,
  "A 35-acre drainage area is 10 acres of roofs and pavement (C = 0.85) and 25 acres of lawn (C = 0.25). Its time of concentration is 25 min. The local IDF curve gives 3.2 in./h for a 25-min duration and 1.9 in./h for a 60-min duration. By the rational method, the peak runoff is most nearly:",
  (Q27, f"C = [10(0.85) + 25(0.25)]/35 = {C27:.3f}; Q = CiA = {C27:.3f}(3.2)(35) = {Q27:.1f} cfs."),
  [(C27 * i60 * 35, "This uses the 60-min intensity; the design storm duration equals the time of concentration, 25 min."),
   ((Ci + Cg) / 2 * i27 * 35, "This takes a simple average of the two C values instead of weighting them by area."),
   (Ci * i27 * 35, "This applies the pavement C to the whole area.")],
  f"""Area-weight the runoff coefficient, then use the intensity for a duration equal to \\(t_c\\):

\\[C = \\frac{{10(0.85) + 25(0.25)}}{{35}} = \\frac{{14.75}}{{35}} = {C27:.3f}\\]

\\[Q = CiA = {C27:.3f}(3.2\\ \\text{{in./h}})(35\\ \\text{{ac}}) = {Q27:.1f}\\ \\text{{cfs}}\\]

In US units the rational formula gives cfs directly from in./h and acres (1 ac·in./h ≈ 1.008 cfs).""",
  unit="cfs", fmt=lambda x: f"{x:.1f}")

b28, y28, n28, S28 = 8.0, 2.5, 0.013, 0.002
A28, P28 = b28 * y28, b28 + 2 * y28
Q28 = 1.49 / n28 * A28 * (A28 / P28) ** (2 / 3) * math.sqrt(S28)
q(28, "WRE", "Basic hydraulics", 5,
  "A rectangular concrete channel 8.0 ft wide flows uniformly 2.5 ft deep. Manning's n is 0.013, and the slope is 0.002 ft/ft. The flow rate is most nearly:",
  (Q28, f"A = 20 ft², P = 8 + 2(2.5) = 13 ft, R = 1.538 ft; Q = (1.49/0.013)(20)(1.538)^(2/3)(0.002)^(1/2) = {Q28:.0f} cfs."),
  [(1.0 / n28 * A28 * (A28 / P28) ** (2 / 3) * math.sqrt(S28), "This uses the SI form of Manning's equation (1.0) with US units; use 1.49."),
   (1.49 / n28 * A28 * (A28 / (2 * b28 + 2 * y28)) ** (2 / 3) * math.sqrt(S28), "This counts all four sides in the wetted perimeter; the free surface is not wetted."),
   (1.49 / n28 * A28 * (A28 / b28) ** (2 / 3) * math.sqrt(S28), "This uses only the bottom width as the wetted perimeter and leaves out the two walls.")],
  f"""\\[A = 8.0(2.5) = 20.0\\ \\text{{ft}}^2, \\quad P = 8.0 + 2(2.5) = 13.0\\ \\text{{ft}}, \\quad R = A/P = 1.538\\ \\text{{ft}}\\]

\\[Q = \\frac{{1.49}}{{n}}AR^{{2/3}}S^{{1/2}} = \\frac{{1.49}}{{0.013}}(20.0)(1.538)^{{2/3}}(0.002)^{{1/2}} = {Q28:.0f}\\ \\text{{cfs}}\\]

The wetted perimeter is the bottom plus the two walls, not the free surface.""",
  unit="cfs", fmt=lambda x: f"{x:.0f}")

Q29, H29, e29 = 0.08, 35, 0.72
P29 = 9.81 * Q29 * H29 / e29
q(29, "WRE", "Pumps", 2,
  "A pump lifts 0.08 m³/s of water against a total dynamic head of 35 m. The pump efficiency is 72%. The power the pump draws from its motor is most nearly:",
  (P29, f"P = γQH/η = 9.81(0.08)(35)/0.72 = {P29:.1f} kW."),
  [(1.0 * Q29 * H29 / e29, "This uses ρ = 1,000 kg/m³ without g; γ = ρg = 9.81 kN/m³."),
   (9.81 * Q29 * H29 * e29, "This multiplies by the efficiency; the input power is larger than the water power, so divide."),
   (9.81 * Q29 * H29, "This is the water (hydraulic) power, before the efficiency is applied.")],
  f"""\\[P_{{water}} = \\gamma QH = 9.81(0.08)(35) = {9.81 * Q29 * H29:.2f}\\ \\text{{kW}}\\]

\\[P_{{input}} = \\frac{{P_{{water}}}}{{\\eta}} = \\frac{{{9.81 * Q29 * H29:.2f}}}{{0.72}} = {P29:.1f}\\ \\text{{kW}}\\]

With γ in kN/m³, Q in m³/s and H in m, γQH comes out in kW.""",
  unit="kW", fmt=lambda x: f"{x:.3g}")

K30, b30, h1, h2, L30, W30, n30 = 25, 15, 48.6, 46.2, 800, 1200, 0.20
i30 = (h1 - h2) / L30
Q30 = K30 * i30 * b30 * W30
q(30, "WRE", "Groundwater", 5,
  "A confined sand aquifer is 15 m thick, with a hydraulic conductivity of 25 m/day and an effective porosity of 0.20. Piezometric heads in two wells 800 m apart along the flow direction are 48.6 m and 46.2 m. The flow through a 1.2-km-wide section of the aquifer is most nearly:",
  (Q30, f"i = (48.6 − 46.2)/800 = 0.003; Q = KiA = 25(0.003)(15 × 1,200) = {Q30:,.0f} m³/day."),
  [(K30 * i30 * W30, "This leaves out the aquifer thickness; the flow area is thickness × width."),
   (K30 * i30 * (h1 + h2) / 2 * W30, "This uses the average head as the flow depth; a confined aquifer flows through its full thickness, 15 m."),
   (K30 * i30 * b30 * W30 / n30, "Dividing by porosity gives the seepage velocity, not the flow; Q = KiA uses the full area.")],
  f"""Darcy's law with the gradient between the two wells:

\\[i = \\frac{{48.6 - 46.2}}{{800}} = 0.0030\\]

\\[Q = KiA = 25(0.0030)(15 \\times 1,200) = {Q30:,.0f}\\ \\text{{m}}^3/\\text{{day}}\\]

Porosity matters only for travel time: \\(v_s = Ki/n_e = 25(0.003)/0.20 = 0.375\\) m/day.""",
  unit="m³/day", fmt=lambda x: f"{x:,.0f}")

L31, W31, D31, Q31 = 30, 8, 3.5, 6000
OR31 = Q31 / (L31 * W31)
q(31, "WRE", "Water and wastewater treatment", 3,
  "A rectangular sedimentation basin is 30 m long, 8 m wide and 3.5 m deep and treats 6,000 m³/day. Its surface overflow rate is most nearly:",
  (OR31, f"v₀ = Q/A_s = 6,000/(30 × 8) = {OR31:.1f} m³/m²·day."),
  [(Q31 / (L31 * D31), "This divides by the side-wall area (L × depth); the overflow rate uses the plan (surface) area."),
   (Q31 / (W31 * D31), "Dividing by the cross section (W × depth) gives the horizontal flow-through velocity, in m/day."),
   (Q31 / W31, "This is the flow per meter of the 8 m outlet end, a weir loading rate.")],
  f"""The overflow rate is the flow divided by the basin's surface (plan) area:

\\[v_0 = \\frac{{Q}}{{A_s}} = \\frac{{6,000}}{{30 \\times 8}} = {OR31:.1f}\\ \\text{{m}}^3/\\text{{m}}^2\\cdot\\text{{day}}\\]

Any particle settling faster than \\(v_0\\) is removed. For comparison, the detention time is \\(V/Q = 840/6,000 = 0.14\\) day = 3.4 h.""",
  unit="m³/m²·day")

# =====================================================================
# Structural
# =====================================================================

L32, P32, a32 = 24, 18, 8
M32 = P32 * a32 * (L32 - a32) / L32
q(32, "STR", "Analysis of determinate structures", 2,
  "A simply supported beam spans 24 ft and carries a single 18-kip concentrated load 8 ft from the left support. Neglecting self-weight, the maximum bending moment is most nearly:",
  (M32, f"R_left = 18(16)/24 = 12 kips; M_max = 12(8) = {M32:.0f} kip-ft, under the load."),
  [(P32 * L32 / 4, "PL/4 applies only when the load is at midspan."),
   (P32 * a32, "This multiplies the load by its distance from the support; the moment uses the reaction, not the load."),
   (P32 * (L32 - a32) / L32 * (L32 - a32), "This multiplies the left reaction by the 16 ft distance to the far support.")],
  f"""\\[R_L = \\frac{{P b}}{{L}} = \\frac{{18(16)}}{{24}} = 12\\ \\text{{kips}}\\]

The maximum moment is under the load:

\\[M_{{max}} = R_L a = 12(8) = \\frac{{Pab}}{{L}} = {M32:.0f}\\ \\text{{kip-ft}}\\]""",
  unit="kip-ft", fmt=lambda x: f"{x:.0f}")

E33, Iy33, Ix33, L33 = 29000, 36.6, 171, 22 * 12
P33 = math.pi ** 2 * E33 * Iy33 / L33 ** 2
q(33, "STR", "Column analysis", 4,
  "A W10×33 column (Ix = 171 in⁴, Iy = 36.6 in⁴, E = 29,000 ksi) is 22 ft long and pinned at both ends, with no intermediate bracing. Its elastic (Euler) buckling load is most nearly:",
  (P33, f"P_cr = π²EI_y/(KL)² = π²(29,000)(36.6)/(264)² = {P33:.0f} kips, with K = 1.0 and the weak axis."),
  [(math.pi ** 2 * E33 * Iy33 / (2 * L33) ** 2, "This uses K = 2.0, the value for a cantilever (fixed–free) column."),
   (E33 * Iy33 / L33 ** 2, "This leaves out π²."),
   (math.pi * E33 * Iy33 / L33 ** 2, "This uses π instead of π².")],
  f"""Both ends pinned, so K = 1.0, and with no bracing the column buckles about its weak axis (smaller I):

\\[P_{{cr}} = \\frac{{\\pi^2 EI_y}}{{(KL)^2}} = \\frac{{\\pi^2(29,000)(36.6)}}{{[1.0(22)(12)]^2}} = {P33:.0f}\\ \\text{{kips}}\\]

Using \\(I_x\\) would give {math.pi ** 2 * E33 * Ix33 / L33 ** 2:.0f} kips, but the column fails at the lower load. Keep L in inches when E is in ksi.""",
  unit="kips", fmt=lambda x: f"{x:.3g}")

D34, L34, Lr34, W34 = 20, 12, 4, 10
combos = {
    "1.4D": 1.4 * D34,
    "1.2D + 1.6L + 0.5Lr": 1.2 * D34 + 1.6 * L34 + 0.5 * Lr34,
    "1.2D + 1.6Lr + L": 1.2 * D34 + 1.6 * Lr34 + L34,
    "1.2D + 1.0W + L + 0.5Lr": 1.2 * D34 + W34 + L34 + 0.5 * Lr34,
    "0.9D + 1.0W": 0.9 * D34 + W34,
}
U34 = max(combos.values())
q(34, "STR", "Loads and load combinations", 7,
  "A column carries axial service loads of D = 20 kips (dead), L = 12 kips (floor live), Lr = 4 kips (roof live) and W = 10 kips (wind, compression). Using the ASCE 7 strength (LRFD) load combinations, the governing factored axial load is most nearly:",
  (U34, f"1.2D + 1.0W + L + 0.5Lr = 24 + 10 + 12 + 2 = {U34:.0f} kips governs."),
  [(combos["1.4D"], "This is 1.4D, which governs only when the dead load dominates."),
   (combos["1.2D + 1.6L + 0.5Lr"], "This assumes 1.2D + 1.6L + 0.5Lr governs; check the wind combination too."),
   (1.2 * D34 + 1.6 * L34 + 1.6 * W34, "This applies the full 1.6 factor to both live and wind load at once; only one load takes its full factor in a combination.")],
  "Check each combination:\n\n| Combination | Factored load (kips) |\n|---|---|\n" +
  "\n".join(f"| {k} | {v:.1f} |" for k, v in combos.items()) +
  f"\n\nThe largest, **{U34:.0f} kips**, governs. In each combination one load takes its full factor and the others take reduced (companion) factors.",
  unit="kips")

Ag35, An35, U35, Fy35, Fu35 = 7.08, 5.80, 0.85, 50, 65
yld35 = 0.90 * Fy35 * Ag35
rup35 = 0.75 * Fu35 * U35 * An35
q(35, "STR", "Steel design", 7,
  "A W8×24 tension member of A992 steel (Fy = 50 ksi, Fu = 65 ksi, Ag = 7.08 in²) is bolted through its flanges. The net area is An = 5.80 in², and the shear lag factor is U = 0.85. Its LRFD design tensile strength is most nearly:",
  (rup35, f"Yielding: 0.90(50)(7.08) = {yld35:.0f} kips. Rupture: 0.75(65)(0.85)(5.80) = {rup35:.0f} kips. Rupture governs."),
  [(yld35, "This is gross-section yielding only; net-section rupture is smaller and governs."),
   (0.75 * Fu35 * An35, "This leaves out the shear lag factor; the effective net area is Ae = U·An."),
   (0.75 * Fu35 * U35 * Ag35, "This uses the gross area for rupture; rupture is checked on the effective net area.")],
  f"""Check both limit states and take the smaller:

\\[\\phi_tP_n = 0.90F_yA_g = 0.90(50)(7.08) = {yld35:.0f}\\ \\text{{kips}} \\quad \\text{{(yielding)}}\\]

\\[A_e = UA_n = 0.85(5.80) = {U35 * An35:.2f}\\ \\text{{in}}^2, \\qquad \\phi_tP_n = 0.75F_uA_e = 0.75(65)({U35 * An35:.2f}) = {rup35:.0f}\\ \\text{{kips}} \\quad \\text{{(rupture)}}\\]

Rupture governs: \\(\\phi_tP_n = {rup35:.0f}\\) kips.""",
  unit="kips", fmt=lambda x: f"{x:.0f}")

b36, d36, As36, fc36, fy36, beta36 = 14, 22.5, 4.00, 5000, 60000, 0.80
a36 = As36 * fy36 / (0.85 * fc36 * b36)
c36 = a36 / beta36
et36 = 0.003 * (d36 - c36) / c36
Mn36 = As36 * fy36 * (d36 - a36 / 2) / 12000
assert et36 >= 0.005
q(36, "STR", "Reinforced concrete design", 7,
  "A rectangular beam has b = 14 in, d = 22.5 in and four No. 9 bars (As = 4.00 in²) of Grade 60 steel, with f′c = 5,000 psi. Its design moment strength φMn is most nearly:",
  (0.9 * Mn36, f"a = 4.00(60,000)/[0.85(5,000)(14)] = {a36:.2f} in; εt = {et36:.4f} ≥ 0.005, so φ = 0.90; φMn = 0.90(240)({d36} − {a36 / 2:.2f})/12 = {0.9 * Mn36:.0f} kip-ft."),
  [(0.65 * Mn36, "This uses φ = 0.65 for a compression-controlled section; εt exceeds 0.005, so the section is tension-controlled and φ = 0.90."),
   (0.9 * As36 * fy36 * (d36 - a36) / 12000, "This uses d − a for the lever arm; the compression resultant acts at a/2."),
   (Mn36, "This is the nominal strength Mn, without the φ factor.")],
  f"""\\[a = \\frac{{A_sf_y}}{{0.85f'_cb}} = \\frac{{4.00(60,000)}}{{0.85(5,000)(14)}} = {a36:.2f}\\ \\text{{in}}, \\qquad c = \\frac{{a}}{{\\beta_1}} = \\frac{{{a36:.2f}}}{{0.80}} = {c36:.2f}\\ \\text{{in}}\\]

\\[\\varepsilon_t = 0.003\\frac{{d - c}}{{c}} = 0.003\\frac{{22.5 - {c36:.2f}}}{{{c36:.2f}}} = {et36:.4f} \\ge 0.005 \\Rightarrow \\phi = 0.90\\]

\\[\\phi M_n = 0.90A_sf_y\\left(d - \\frac{{a}}{{2}}\\right) = 0.90(240)({d36} - {a36 / 2:.2f})/12 = {0.9 * Mn36:.0f}\\ \\text{{kip-ft}}\\]

For f′c = 5,000 psi, β₁ = 0.85 − 0.05(1) = 0.80.""",
  unit="kip-ft", fmt=lambda x: f"{x:.0f}")

# =====================================================================
# Geotechnical
# =====================================================================

g37, w37, Gs37 = 19.2, 0.21, 2.68
gd37 = g37 / (1 + w37)
e37 = Gs37 * 9.81 / gd37 - 1
q(37, "GEO", "Phase relations", 5,
  "A soil sample has a moist unit weight of 19.2 kN/m³, a water content of 21% and a specific gravity of solids of 2.68. Its void ratio is most nearly:",
  (e37, f"γd = 19.2/1.21 = {gd37:.2f} kN/m³; e = Gsγw/γd − 1 = 2.68(9.81)/{gd37:.2f} − 1 = {e37:.3f}."),
  [(Gs37 * 9.81 / g37 - 1, "This uses the moist unit weight in e = Gsγw/γd − 1; it needs the dry unit weight."),
   (Gs37 * 10 / gd37 - 1, "This takes γw as 10 kN/m³; use 9.81 kN/m³."),
   (Gs37 * 9.81 / (g37 * (1 - w37)) - 1, "This computes γd as γ(1 − w); the correct relation is γd = γ/(1 + w).")],
  f"""\\[\\gamma_d = \\frac{{\\gamma}}{{1 + w}} = \\frac{{19.2}}{{1.21}} = {gd37:.2f}\\ \\text{{kN/m}}^3\\]

\\[e = \\frac{{G_s\\gamma_w}}{{\\gamma_d}} - 1 = \\frac{{2.68(9.81)}}{{{gd37:.2f}}} - 1 = {e37:.3f}\\]

Check: the degree of saturation is \\(S = wG_s/e = 0.21(2.68)/{e37:.3f} = {w37 * Gs37 / e37:.2f}\\), a plausible value.""",
  fmt=lambda x: f"{x:.3f}")

gd38, gs38, gc38, zwt, zs, z38 = 110, 125, 118, 6, 16, 24
tot38 = zwt * gd38 + (zs - zwt) * gs38 + (z38 - zs) * gc38
u38 = (z38 - zwt) * 62.4
eff38 = tot38 - u38
q(38, "GEO", "Effective stress", 5,
  "A soil profile has 16 ft of sand over a thick clay. The water table is 6 ft below the ground surface. The sand above the water table weighs 110 lb/ft³, the sand below it 125 lb/ft³ (saturated), and the clay 118 lb/ft³ (saturated). The vertical effective stress at a depth of 24 ft is most nearly:",
  (eff38, f"σ = 6(110) + 10(125) + 8(118) = {tot38:,.0f} psf; u = 18(62.4) = {u38:,.0f} psf; σ′ = {eff38:,.0f} psf."),
  [(tot38 - z38 * 62.4, "This measures the pore pressure from the ground surface; it starts at the water table, 18 ft above the point."),
   (zwt * gs38 + (zs - zwt) * gs38 + (z38 - zs) * gc38 - u38, "This uses the saturated weight for the sand above the water table, where the 110 lb/ft³ applies."),
   (tot38, "This is the total stress; subtract the pore water pressure.")],
  f"""\\[\\sigma = 6(110) + 10(125) + 8(118) = 660 + 1,250 + 944 = {tot38:,.0f}\\ \\text{{psf}}\\]

\\[u = \\gamma_w(24 - 6) = 62.4(18) = {u38:,.0f}\\ \\text{{psf}}\\]

\\[\\sigma' = \\sigma - u = {tot38:,.0f} - {u38:,.0f} = {eff38:,.0f}\\ \\text{{psf}}\\]

Equivalently, use the buoyant weights below the water table: \\(6(110) + 10(62.6) + 8(55.6) = {eff38:,.0f}\\) psf.""",
  unit="psf", fmt=lambda x: f"{x:,.0f}")

c39, phi39, s39, u39 = 10, 26, 180, 60
t39 = c39 + (s39 - u39) * math.tan(math.radians(phi39))
q(39, "GEO", "Shear strength", 4,
  "A clay has drained strength parameters c′ = 10 kPa and φ′ = 26°. On a plane within the clay, the total normal stress is 180 kPa and the pore water pressure is 60 kPa. The drained shear strength on that plane is most nearly:",
  (t39, f"τf = c′ + σ′tan φ′ = 10 + (180 − 60)tan 26° = {t39:.1f} kPa."),
  [((s39 - u39) * math.tan(math.radians(phi39)), "This leaves out the cohesion intercept c′."),
   (c39 + (s39 - u39) * math.sin(math.radians(phi39)), "This uses sin φ′ instead of tan φ′."),
   (c39 + s39 * math.tan(math.radians(phi39)), "This uses the total normal stress; drained strength depends on the effective stress, σ − u.")],
  f"""Drained strength follows the Mohr–Coulomb envelope in effective stress:

\\[\\sigma' = \\sigma - u = 180 - 60 = 120\\ \\text{{kPa}}\\]

\\[\\tau_f = c' + \\sigma'\\tan\\phi' = 10 + 120\\tan 26^\\circ = 10 + {t39 - c39:.1f} = {t39:.1f}\\ \\text{{kPa}}\\]""",
  unit="kPa", fmt=lambda x: f"{x:.1f}")

B40, Df40, c40, g40, Nc, Nq, Ng, FS40 = 5, 3, 400, 115, 14.83, 6.40, 5.39, 3
q40 = g40 * Df40
qu40 = c40 * Nc + q40 * Nq + 0.5 * g40 * B40 * Ng
qa40 = qu40 / FS40
q(40, "GEO", "Bearing capacity", 7,
  "A strip footing 5 ft wide is founded 3 ft deep in a soil with c = 400 psf, φ = 20° and γ = 115 lb/ft³. The water table is deep. The bearing capacity factors are Nc = 14.83, Nq = 6.40 and Nγ = 5.39. Using a factor of safety of 3, the allowable (gross) bearing pressure is most nearly:",
  (qa40, f"q_ult = 400(14.83) + 345(6.40) + 0.5(115)(5)(5.39) = {qu40:,.0f} psf; q_a = {qu40:,.0f}/3 = {qa40:,.0f} psf."),
  [((q40 * Nq + 0.5 * g40 * B40 * Ng) / FS40, "This drops the cohesion term cNc; the soil has c = 400 psf."),
   ((c40 * Nc + 0.5 * g40 * B40 * Ng) / FS40, "This drops the overburden term qNq, with q = γDf = 345 psf."),
   ((qu40 - q40) / FS40, "This is the net allowable pressure, (q_ult − γDf)/FS; the question asks for the gross value.")],
  f"""For a strip footing:

\\[q_{{ult}} = cN_c + qN_q + \\tfrac12\\gamma BN_\\gamma, \\qquad q = \\gamma D_f = 115(3) = 345\\ \\text{{psf}}\\]

\\[q_{{ult}} = 400(14.83) + 345(6.40) + 0.5(115)(5)(5.39) = {c40 * Nc:,.0f} + {q40 * Nq:,.0f} + {0.5 * g40 * B40 * Ng:,.0f} = {qu40:,.0f}\\ \\text{{psf}}\\]

\\[q_a = \\frac{{q_{{ult}}}}{{FS}} = \\frac{{{qu40:,.0f}}}{{3}} = {qa40:,.0f}\\ \\text{{psf}}\\]""",
  unit="psf", fmt=lambda x: f"{x:,.0f}")

H41, Cc41, e41, s0, ds = 12, 0.42, 0.95, 1400, 900
S41 = Cc41 * H41 * 12 / (1 + e41) * math.log10((s0 + ds) / s0)
q(41, "GEO", "Consolidation and settlement", 6,
  "A 12-ft layer of normally consolidated clay has a compression index of 0.42 and an initial void ratio of 0.95. At the middle of the layer, the initial effective stress is 1,400 psf, and a new fill adds 900 psf. The primary consolidation settlement is most nearly:",
  (S41, f"S = [0.42(144)/1.95]log(2,300/1,400) = {S41:.2f} in."),
  [(Cc41 * H41 * 12 / (1 + e41) * abs(math.log10(ds / s0)), "This takes the log of Δσ/σ′₀ instead of (σ′₀ + Δσ)/σ′₀."),
   (Cc41 * H41 * 12 * math.log10((s0 + ds) / s0), "This leaves out the (1 + e₀) in the denominator."),
   (Cc41 * H41 * 12 / (1 + e41) * math.log((s0 + ds) / s0), "This uses the natural log; the compression index is defined with log base 10.")],
  f"""For a normally consolidated clay:

\\[S_c = \\frac{{C_cH}}{{1 + e_0}}\\log\\frac{{\\sigma'_0 + \\Delta\\sigma}}{{\\sigma'_0}} = \\frac{{0.42(144\\ \\text{{in}})}}{{1.95}}\\log\\frac{{2,300}}{{1,400}}\\]

\\[S_c = {Cc41 * H41 * 12 / (1 + e41):.2f}(0.2156) = {S41:.2f}\\ \\text{{in}}\\]""",
  unit="in")

# =====================================================================
# Transportation
# =====================================================================

D42, Delta42 = 4.5, 38
R42 = 5729.58 / D42
L42 = 100 * Delta42 / D42
q(42, "TRAN", "Geometric design", 4,
  "A horizontal curve has a degree of curve (arc definition) of 4°30′ and an intersection angle of 38°00′. The length of the curve is most nearly:",
  (L42, f"L = 100Δ/D = 100(38)/4.5 = {L42:.1f} ft (R = 5,729.58/4.5 = {R42:,.1f} ft)."),
  [(R42 * math.tan(math.radians(Delta42 / 2)), "This is the tangent length T = R tan(Δ/2), not the curve length."),
   (2 * R42 * math.sin(math.radians(Delta42 / 2)), "This is the long chord, 2R sin(Δ/2), which is shorter than the arc."),
   (100 * Delta42 / 4.30, "This reads 4°30′ as 4.30°; 30′ is 0.5°, so D = 4.5°.")],
  f"""By the arc definition, D is the central angle subtended by a 100 ft arc, so

\\[L = \\frac{{100\\Delta}}{{D}} = \\frac{{100(38.0^\\circ)}}{{4.5^\\circ}} = {L42:.1f}\\ \\text{{ft}}\\]

Check with the radius: \\(R = 5,729.58/D = {R42:,.1f}\\) ft and \\(L = R\\Delta\\pi/180 = {R42 * math.radians(Delta42):.1f}\\) ft. Convert minutes to decimal degrees first: 4°30′ = 4.5°.""",
  unit="ft", fmt=lambda x: f"{x:.0f}")

A43, S43 = 6.0, 570
L43 = A43 * S43 ** 2 / (400 + 3.5 * S43)
assert L43 > S43
q(43, "TRAN", "Geometric design", 6,
  "A sag vertical curve joins a −3.5% grade to a +2.5% grade. The design stopping sight distance is 570 ft. The minimum curve length that satisfies the headlight sight distance criterion is most nearly:",
  (L43, f"A = 6.0; assuming S < L, L = 6.0(570)²/[400 + 3.5(570)] = {L43:.0f} ft, which is longer than 570 ft, so the assumption holds."),
  [(1.0 * S43 ** 2 / (400 + 3.5 * S43), "This takes A as 3.5 − 2.5 = 1.0; A is the algebraic difference, +2.5 − (−3.5) = 6.0."),
   (2 * S43 - (400 + 3.5 * S43) / A43, "This uses the S > L equation; the S < L result (814 ft) is longer than S, so the S < L equation applies."),
   (A43 * S43 ** 2 / (3.5 * S43), "This leaves out the 400 in the denominator (the 2.0 ft headlight height term).")],
  f"""\\[A = |G_2 - G_1| = |2.5 - (-3.5)| = 6.0\\]

Assume S < L:

\\[L = \\frac{{AS^2}}{{400 + 3.5S}} = \\frac{{6.0(570)^2}}{{400 + 3.5(570)}} = \\frac{{1,949,400}}{{2,395}} = {L43:.0f}\\ \\text{{ft}}\\]

L = {L43:.0f} ft > S = 570 ft, so the assumption holds. Had L come out shorter than S, the S > L equation would apply instead.""",
  unit="ft", fmt=lambda x: f"{x:.0f}")

a1, D1, a2, D2, m2, a3, D3, m3 = 0.44, 4, 0.14, 8, 1.2, 0.11, 10, 1.1
SN44 = a1 * D1 + a2 * D2 * m2 + a3 * D3 * m3
q(44, "TRAN", "Pavement system design", 3,
  "A flexible pavement has 4 in. of asphalt concrete (a₁ = 0.44), 8 in. of crushed-stone base (a₂ = 0.14, m₂ = 1.2) and 10 in. of granular subbase (a₃ = 0.11, m₃ = 1.1). Its AASHTO structural number is most nearly:",
  (SN44, f"SN = 0.44(4) + 0.14(8)(1.2) + 0.11(10)(1.1) = 1.76 + 1.344 + 1.21 = {SN44:.2f}."),
  [(a1 * D1 + a2 * D2 * m2, "This leaves out the subbase layer."),
   (a1 * D1 + a2 * D2 / m2 + a3 * D3 / m3, "This divides by the drainage coefficients; they multiply the layer contributions."),
   (a1 * D1 + a2 * D2 + a3 * D3, "This ignores the drainage coefficients m₂ and m₃.")],
  f"""\\[SN = a_1D_1 + a_2D_2m_2 + a_3D_3m_3\\]

\\[SN = 0.44(4) + 0.14(8)(1.2) + 0.11(10)(1.1) = 1.76 + 1.344 + 1.21 = {SN44:.2f}\\]

Drainage coefficients greater than 1.0 reward layers that drain quickly; they apply to the unbound base and subbase, not to the asphalt.""",
  fmt=lambda x: f"{x:.2f}")

V45, n45, vs45, vt45 = 5100, 3, 52, 55
k45 = V45 / vs45
q(45, "TRAN", "Traffic capacity and flow theory", 4,
  "A three-lane directional freeway segment carries 5,100 veh/h. The time-mean speed is 55 mph and the space-mean speed is 52 mph. The density on the segment, for all three lanes together, is most nearly:",
  (k45, f"k = q/v_s = 5,100/52 = {k45:.1f} veh/mi (about {k45 / 3:.1f} veh/mi per lane)."),
  [(V45 / n45 / vs45, "This is the density per lane; the question asks for all three lanes together."),
   (V45 / (vs45 * 1.467), "This converts the speed to ft/s but keeps the flow in veh/h, which mixes units."),
   (V45 / vt45, "This uses the time-mean speed; q = kv holds with the space-mean speed.")],
  f"""The fundamental relation \\(q = kv_s\\) uses the space-mean speed:

\\[k = \\frac{{q}}{{v_s}} = \\frac{{5,100\\ \\text{{veh/h}}}}{{52\\ \\text{{mi/h}}}} = {k45:.1f}\\ \\text{{veh/mi}}\\]

Per lane that is {k45 / 3:.1f} veh/mi/ln. The time-mean speed is always at least the space-mean speed, so using it understates density.""",
  unit="veh/mi", fmt=lambda x: f"{x:.3g}")

N46, Y46, V46 = 27, 3, 18500
R46 = N46 * 1e6 / (365 * Y46 * V46)
q(46, "TRAN", "Transportation planning", 2,
  "A signalized intersection had 27 reported crashes in 3 years. The total entering volume (all approaches) averages 18,500 veh/day. Its crash rate per million entering vehicles is most nearly:",
  (R46, f"R = 27(10⁶)/[365(3)(18,500)] = {R46:.2f} crashes per MEV."),
  [(N46 * 1e6 / (Y46 * V46), "This leaves out the 365 days per year, so it treats the daily volume as the yearly volume."),
   (N46 * 1e6 / (365 * V46), "This leaves out the 3 years in the exposure."),
   (N46 * 1e8 / (365 * Y46 * V46), "This uses 10⁸, the factor for rates per 100 million vehicle-miles; an intersection rate is per million entering vehicles.")],
  f"""For an intersection, exposure is the number of vehicles entering:

\\[R_{{MEV}} = \\frac{{N(10^6)}}{{365\\,T\\,V}} = \\frac{{27(10^6)}}{{365(3)(18,500)}} = {R46:.2f}\\ \\text{{crashes per million entering vehicles}}\\]

Segments use vehicle-miles instead: \\(R = N(10^6)/(365\\,T\\,V\\,L)\\) per million vehicle-miles, as in the FE Reference Handbook.""",
  fmt=sig)

# =====================================================================
# Construction
# =====================================================================

text_q(47, "CONS", "Project administration", 4,
  "While excavating for a foundation, a contractor encounters a layer of rock that the boring logs in the contract documents did not show. The contract clause under which the contractor can seek an equitable adjustment in price and time is the:",
  [("Liquidated damages clause", False, "Liquidated damages set the owner's recovery for late completion; they do not compensate the contractor."),
   ("No-damages-for-delay clause", False, "This clause limits the contractor to a time extension for delays; it works against a cost claim."),
   ("Force majeure clause", False, "Force majeure covers events beyond either party's control, such as war or extreme weather, and usually gives time only."),
   ("Differing site conditions clause", True, "A Type I differing site condition is one that differs materially from what the contract documents indicate, as here.")],
  """A **differing site conditions** clause lets the contractor recover added cost and time when:

- **Type I:** subsurface or latent conditions differ materially from those indicated in the contract documents (the boring logs here), or
- **Type II:** unknown conditions of an unusual nature differ from those ordinarily encountered in such work.

The owner benefits too: bidders don't have to price every unknown into their bids. The contractor must give prompt written notice before disturbing the condition.""")

BCWS, BCWP, ACWP = 420_000, 378_000, 405_000
q(48, "CONS", "Project controls", 2,
  "At a monthly update, a project's budgeted cost of work scheduled (BCWS) is $420,000, its budgeted cost of work performed (BCWP) is $378,000, and its actual cost of work performed (ACWP) is $405,000. The cost performance index (CPI) is most nearly:",
  (BCWP / ACWP, f"CPI = BCWP/ACWP = 378,000/405,000 = {BCWP / ACWP:.3f}: the project is over budget."),
  [(BCWP / BCWS, "This is the schedule performance index, SPI = BCWP/BCWS."),
   (BCWS / ACWP, "This compares the scheduled budget with the actual cost; CPI uses the earned value, BCWP."),
   (ACWP / BCWP, "This is the inverse of the CPI.")],
  f"""\\[CPI = \\frac{{BCWP}}{{ACWP}} = \\frac{{378,000}}{{405,000}} = {BCWP / ACWP:.3f}\\]

CPI < 1 means each dollar spent is earning less than a dollar of budgeted work: over budget. For comparison, \\(SPI = BCWP/BCWS = {BCWP / BCWS:.3f}\\): behind schedule.""",
  fmt=lambda x: f"{x:.3f}")

Lb, Wb, wf, df, waste = 64, 40, 2.5, 1.25, 0.05
V49 = 2 * (Lb + Wb) * wf * df / 27 * (1 + waste)
q(49, "CONS", "Construction estimating", 4,
  "A continuous wall footing 2.5 ft wide and 1.25 ft deep runs around a rectangular building whose footing centerline measures 64 ft × 40 ft. Allowing 5% for waste, the concrete to order is most nearly:",
  (V49, f"V = 2(64 + 40)(2.5)(1.25) = 650 ft³ = 24.07 yd³; × 1.05 = {V49:.1f} yd³."),
  [((Lb + Wb) * wf * df / 27 * (1 + waste), "This uses 64 + 40 = 104 ft, which is half the perimeter."),
   (2 * (Lb + Wb) * wf * df / 27, "This leaves out the 5% waste allowance."),
   (2 * (Lb + Wb) * wf * df / 9 * (1 + waste), "This divides by 9 (ft² per yd²); there are 27 ft³ in a cubic yard.")],
  f"""Using the centerline perimeter counts each corner once:

\\[P = 2(64 + 40) = 208\\ \\text{{ft}}, \\qquad V = 208(2.5)(1.25) = 650\\ \\text{{ft}}^3 = \\frac{{650}}{{27}} = 24.07\\ \\text{{yd}}^3\\]

\\[V_{{order}} = 24.07(1.05) = {V49:.1f}\\ \\text{{yd}}^3\\]""",
  unit="yd³", fmt=lambda x: f"{x:.1f}")

cap, ff, cyc, eff_min, swell = 4.0, 0.90, 0.6, 50, 0.25
P50 = cap * ff * (eff_min / cyc) / (1 + swell)
q(50, "CONS", "Construction operations and methods", 4,
  "A wheel loader with a 4.0 yd³ (loose, heaped) bucket loads trucks with a soil that swells 25%. The bucket fill factor is 0.90, the cycle time is 0.6 min, and the job efficiency is 50 min per hour. The loader's production in bank cubic yards per hour is most nearly:",
  (P50, f"LCY/h = 4.0(0.90)(50/0.6) = 300; BCY/h = 300/1.25 = {P50:.0f}."),
  [(cap * (eff_min / cyc) / (1 + swell), "This leaves out the 0.90 bucket fill factor."),
   (cap * ff * (eff_min / cyc), "This is loose cubic yards; divide by 1.25 to convert to bank measure."),
   (cap * ff * (eff_min / cyc) * (1 + swell), "This multiplies by 1.25; loose volume is larger than bank volume, so divide.")],
  f"""\\[\\text{{Cycles per hour}} = \\frac{{50\\ \\text{{min}}}}{{0.6\\ \\text{{min}}}} = 83.3\\]

\\[\\text{{Loose production}} = 4.0(0.90)(83.3) = 300\\ \\text{{LCY/h}}\\]

\\[\\text{{Bank production}} = \\frac{{300}}{{1 + 0.25}} = {P50:.0f}\\ \\text{{BCY/h}}\\]""",
  unit="BCY/h", fmt=lambda x: f"{x:.0f}")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "")
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 25, len(QUESTIONS)
    assert [e["id"] for e in QUESTIONS] == [f"{SET}-{n:04d}" for n in range(26, 51)]
    for e in QUESTIONS:
        e["explanation"] = tidy_math(e["explanation"])
    letters = Counter(next(c["label"] for c in e["choices"] if c["correct"]) for e in QUESTIONS)
    print(dict(sorted(letters.items())))
    OUT.write_text(json.dumps({"questions": QUESTIONS}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(QUESTIONS)} questions")
    for e in QUESTIONS:
        right = next(c for c in e["choices"] if c["correct"])
        print(f'{e["id"]}  {e["domain"]:4} {e["skill"][:22]:22}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:16]:16}  |  ' +
              "  ".join(c["text"][:12] for c in e["choices"]))
    assert max(letters.values()) <= 7 and min(letters.values()) >= 6, letters


if __name__ == "__main__":
    main()
