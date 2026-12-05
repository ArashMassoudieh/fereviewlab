---
{"slug": "geotechnical-6-foundations", "domain": "GEO", "part": 6,
 "title": "Bearing Capacity and Foundations",
 "summary": "Shallow foundation bearing capacity (factors, shape, water table, net and allowable pressure, undrained clay, eccentric loads), choosing a foundation type, and pile capacity from end bearing and skin friction, with the module summary and exam strategy.",
 "sort_order": 12, "reading_minutes": 22,
 "videos": [
            {"title": "FE Exam Review - FE Civil - Geotechnical Engineering - Bearing Capacity", "url": "https://www.youtube.com/watch?v=1fx03dLbmQc", "minutes": 17},
            {"title": "FE Review - Geotechnical Engineering - Bearing capacity", "url": "https://www.youtube.com/watch?v=OONt3q0VJVg", "minutes": 21}],
 "quiz": {"name": "Geotechnical Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on geotechnical engineering, about 3 minutes each"}}
---
Foundation questions on the FE exam are mostly one calculation: the ultimate bearing capacity of a footing, the allowable load after a factor of safety, or the capacity of a single pile. The *FE Reference Handbook* gives the strip-footing bearing capacity equation in its geotechnical section, but no table of bearing capacity factors (the problem gives them) and no pile relations (know them). The work is choosing the right terms: the right unit weight, the right width and the right factor of safety.

## 6.1 The bearing capacity equation

A footing fails by pushing a wedge of soil down and shoving soil sideways and up (general shear). The ultimate bearing pressure has three terms, from cohesion, from the soil above the footing base and from the soil below it:

\[q_{ult} = cN_c + qN_q + \tfrac12\gamma BN_\gamma \qquad (q = \gamma D_f\ \text{at the footing base})\]

![Footing of width B at depth Df: the soil wedge under the base and the shear zones that push soil up beside it](/static/figures/geo/les-fdn-footing.svg)

The Handbook writes the equation as \(q_{ULT} = cN_c + \gamma' D_fN_q + \tfrac12\gamma' BN_\gamma\), with γ′ in both soil terms: read it as the effective unit weight, the total γ above the water table and \(\gamma - \gamma_w\) below it (Section 6.2).

The factors depend only on φ. These values come from the common Meyerhof–Vesic expressions. The Handbook only defines \(N_c\), \(N_q\) and \(N_\gamma\) and has no table, so an exam problem gives the factors; use the values given:

| φ | \(N_c\) | \(N_q\) | \(N_\gamma\) |
|---|---|---|---|
| 0° | 5.14 | 1.00 | 0.00 |
| 10° | 8.34 | 2.47 | 1.22 |
| 20° | 14.83 | 6.40 | 5.39 |
| 25° | 20.72 | 10.66 | 10.88 |
| 28° | 25.80 | 14.72 | 16.72 |
| 30° | 30.14 | 18.40 | 22.40 |
| 32° | 35.49 | 23.18 | 30.21 |
| 34° | 42.16 | 29.44 | 41.06 |
| 36° | 50.59 | 37.75 | 56.31 |
| 38° | 61.35 | 48.93 | 78.02 |
| 40° | 75.31 | 64.20 | 109.41 |

The factors grow fast with φ, so read the given values carefully. A few degrees changes the answer by 30% or more.

**Footing shape.** The equation above is for a long strip (wall) footing. For square and circular footings the common (Terzaghi) coefficients are (not in the handbook; know them):

| Footing | Equation |
|---|---|
| Strip | \(q_{ult} = cN_c + qN_q + 0.5\gamma BN_\gamma\) |
| Square | \(q_{ult} = 1.3cN_c + qN_q + 0.4\gamma BN_\gamma\) |
| Circular (B = diameter) | \(q_{ult} = 1.3cN_c + qN_q + 0.3\gamma BN_\gamma\) |

**Allowable pressure.** Divide by a factor of safety, usually **3**:

\[q_{all} = \frac{q_{ult}}{FS} \quad \text{(gross)}, \qquad q_{all,\,net} = \frac{q_{ult} - \gamma D_f}{FS} \quad \text{(net)}\]

The net pressure is the increase over the stress that was already there before excavation. Use whichever the problem asks for; if it says only "allowable bearing pressure", the gross value is the usual reading.

**Example 6.1.** A 6 ft × 6 ft square footing sits 4 ft deep in sand with c = 0, φ = 30° and γ = 120 pcf. The water table is deep.

\[q = 120(4) = 480\ \text{psf}, \qquad q_{ult} = 480(18.40) + 0.4(120)(6)(22.40) = 8{,}833 + 6{,}452 = 15{,}280\ \text{psf}\]

\[q_{all} = \frac{15{,}280}{3} = 5{,}090\ \text{psf}, \qquad Q_{all} = 5{,}090(6)(6) = 183\ \text{kips}\]

## 6.2 The effect of the water table

Water lowers the effective unit weight of the soil. Use the **effective** unit weight in each term the water reaches:

| Water table location | q (second term) | γ in the third term |
|---|---|---|
| Case 1: above the footing base (depth \(D_w < D_f\)) | \(\gamma D_w + \gamma'(D_f - D_w)\) | \(\gamma'\) |
| Case 2: a distance d below the base, \(0 \le d \le B\) | \(\gamma D_f\) | \(\bar{\gamma} = \gamma' + \dfrac{d}{B}(\gamma - \gamma')\) |
| Case 3: deeper than B below the base | \(\gamma D_f\) | \(\gamma\) (no effect) |

![The three water table cases: above the footing base, within B below it, and deeper than B](/static/figures/geo/les-fdn-water.svg)

**Example 6.2.** Repeat Example 6.1 with the water table at the footing base (d = 0), and γ′ = 120 − 62.4 = 57.6 pcf.

\[q_{ult} = 480(18.40) + 0.4(57.6)(6)(22.40) = 8{,}833 + 3{,}097 = 11{,}930\ \text{psf}\]

That is 22% less than the dry case. With the water table 3 ft below the base (case 2), \(\bar{\gamma} = 57.6 + (3/6)(62.4) = 88.8\) pcf and \(q_{ult}\) = 13,610 psf.

## 6.3 Undrained clay

For a saturated clay loaded quickly (short term), use φ = 0 and \(c = s_u\) (the undrained shear strength, half the unconfined compressive strength). Then \(N_q\) = 1 and \(N_\gamma\) = 0:

\[q_{ult} = 5.14s_u + q \quad \text{(strip, Meyerhof–Vesic)}, \qquad q_{ult} = 5.7s_u + q \quad \text{(strip, Terzaghi)}\]

For a square or circular footing, multiply the cohesion term by about 1.2 to 1.3 (Terzaghi: \(1.3 \times 5.7 = 7.4\)). The width of the footing doesn't matter in clay; only \(s_u\) and the depth do.

**Example 6.3.** A 4 ft wide strip footing is 3 ft deep in clay with \(s_u\) = 1,200 psf and γ = 115 pcf.

\[q_{ult} = 5.14(1{,}200) + 115(3) = 6{,}168 + 345 = 6{,}513\ \text{psf}\]

\[q_{all} = \frac{6{,}513}{3} = 2{,}171\ \text{psf (gross)}, \qquad q_{all,\,net} = \frac{6{,}513 - 345}{3} = 2{,}056\ \text{psf}\]

With Terzaghi's 5.7, \(q_{ult}\) would be 7,185 psf. The Handbook gives no factor values, so use the factor the problem gives.

## 6.4 Eccentric loads

A moment on a footing shifts the resultant by \(e = M/V\). Meyerhof's approach: use an **effective width** \(B' = B - 2e\), centered under the load, in the bearing capacity equation, and multiply by \(B'\) (not B) to get the load capacity.

**Example 6.4.** An 8 ft wide strip footing 3 ft deep in sand (φ = 32°, γ = 120 pcf) carries V = 30 kips/ft and M = 24 kip-ft/ft.

\[e = \frac{24}{30} = 0.80\ \text{ft}, \qquad B' = 8 - 2(0.80) = 6.4\ \text{ft}\]

\[q_{ult} = 360(23.18) + 0.5(120)(6.4)(30.21) = 8{,}344 + 11{,}602 = 19{,}950\ \text{psf}\]

\[Q_{ult} = 19{,}950(6.4) = 127.7\ \text{kips/ft}, \qquad FS = \frac{127.7}{30} = 4.26\]

The pressure-distribution formula \(q = (V/B)(1 \pm 6e/B)\) from Part 5 is for checking the contact pressure under service loads; the effective width is for checking bearing *capacity*.

## 6.5 Choosing a foundation type

| Type | Where it fits |
|---|---|
| Spread (isolated) footing | a column on good soil near the surface |
| Wall (strip) footing | a bearing wall |
| Combined footing | two columns close together, or a column at a property line |
| Mat (raft) | heavy loads or weak soil, where footings would cover more than about half the plan area; also reduces differential settlement |
| Driven piles | weak upper soils over a firm layer; also for uplift and lateral loads |
| Drilled shafts (caissons) | large column loads, rock sockets, where vibration from driving is a problem |

Bearing capacity is only half the design. **Settlement**, especially differential settlement between columns, often controls footing size on sands and clays (Part 3).

## 6.6 Pile capacity

A pile carries load by **end bearing** at the tip and **skin friction** along its shaft:

\[Q_{ult} = Q_p + Q_s, \qquad Q_{all} = \frac{Q_{ult}}{FS}\ \ (FS\ \text{usually 2 to 3})\]

![Pile: skin friction along the shaft and end bearing at the tip](/static/figures/geo/les-fdn-pile.svg)

| Component | Clay (undrained) | Sand |
|---|---|---|
| End bearing \(Q_p\) | \(9c_uA_p\) | \(\sigma'_v N_q^* A_p\) (with a limiting value) |
| Unit skin friction \(f_s\) | \(\alpha c_u\) (α method; α drops as \(c_u\) rises) | \(K\sigma'_v\tan\delta = \beta\sigma'_v\) (β method) |
| Skin friction \(Q_s\) | \(\Sigma f_s\,p\,\Delta L\) | \(\Sigma f_s\,p\,\Delta L\) |

Here p is the pile perimeter, \(A_p\) the tip area, and \(\sigma'_v\) the vertical effective stress at mid-depth of each layer (for skin friction) or at the tip (for end bearing).

**Example 6.5.** A 14 in square concrete pile is driven 50 ft into clay with \(c_u\) = 1,000 psf; take α = 0.70.

\[p = 4(14/12) = 4.667\ \text{ft}, \qquad A_p = (14/12)^2 = 1.361\ \text{ft}^2\]

\[Q_s = 0.70(1{,}000)(4.667)(50) = 163{,}300\ \text{lb}, \qquad Q_p = 9(1{,}000)(1.361) = 12{,}250\ \text{lb}\]

\[Q_{ult} = 175.6\ \text{kips}, \qquad Q_{all} = \frac{175.6}{3} = 58.5\ \text{kips}\]

In clay, almost all the capacity is skin friction (93% here).

**Example 6.6.** An 18 in pipe pile (closed end) is driven 30 ft into dry sand with γ = 115 pcf and φ = 32°. Take K = 1.0, δ = 0.75φ = 24° and \(N_q^*\) = 40.

\[\sigma'_v\ \text{at mid-depth} = 115(15) = 1{,}725\ \text{psf}, \qquad f_s = 1.0(1{,}725)\tan 24^\circ = 768\ \text{psf}\]

\[Q_s = 768\,\pi(1.5)(30) = 108.6\ \text{kips}, \qquad Q_p = 115(30)(40)\frac{\pi(1.5)^2}{4} = 243.9\ \text{kips}\]

\[Q_{ult} = 352.4\ \text{kips}, \qquad Q_{all} = \frac{352.4}{3} = 117\ \text{kips}\]

In sand, end bearing is often the larger part. Field tests show that \(\sigma'_v\) for pile design stops growing below a **critical depth** of about 15 to 20 pile diameters; here L/D = 20, right at the limit. Follow the problem's instructions on limits.

**Groups, downdrag and drilled shafts.**

- **Pile groups:** capacity is the smaller of (number of piles) × (single-pile capacity) × (group efficiency) and the capacity of the **block** of soil enclosing the group. In clay, the block capacity is \(2(B_g + L_g)Lc_u + 9c_uB_gL_g\) (skin friction on the block's sides plus end bearing under it).
- **Negative skin friction (downdrag):** where soft soil or new fill settles around a pile, it drags the pile down and *adds* load instead of resisting it.
- **Drilled shafts** are designed the same way (side resistance plus base resistance), with factors that reflect the drilling: the side resistance in clay uses α ≈ 0.55.

<div class="watch" markdown="1">
**Watch for these traps**

- Using the total unit weight below the water table. Use γ′ in every term the water reaches.
- Using the strip coefficients (1.0 and 0.5) for a square footing, or forgetting that the circular "B" is the diameter.
- Mixing gross and net pressure. Net subtracts \(\gamma D_f\) **before** dividing by FS.
- Using the full width B for an eccentric load. Use \(B' = B - 2e\) in the equation **and** to get the load.
- Using φ for a clay under short-term loading. Undrained clay is φ = 0, \(c = s_u\) = half the unconfined strength.
- Using the tip stress for skin friction. Skin friction uses \(\sigma'_v\) at the **middle** of each layer.
</div>

## Check yourself

**6.1** A strip footing is 2 ft deep in clay with \(s_u\) = 800 psf and γ = 120 pcf. Using the 5.14 factor and FS = 3, what is the allowable (gross) bearing pressure?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(q_{ult} = 5.14(800) + 120(2) = 4{,}112 + 240 = 4{,}352\) psf. \(q_{all} = 4{,}352/3 = 1{,}451\) psf.
</details>

**6.2** A 5 ft strip footing is 3 ft deep in dry sand with φ = 34° and γ = 110 pcf. Find \(q_{ult}\).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(N_q\) = 29.44, \(N_\gamma\) = 41.06. \(q_{ult} = 110(3)(29.44) + 0.5(110)(5)(41.06) = 9{,}715 + 11{,}292 = 21{,}010\) psf.
</details>

**6.3** A 12 in square pile is driven 40 ft into clay with \(c_u\) = 800 psf, α = 0.80. Find the allowable load with FS = 3.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(Q_s = 0.80(800)(4)(40) = 102{,}400\) lb, \(Q_p = 9(800)(1.0) = 7{,}200\) lb. \(Q_{ult}\) = 109.6 kips; \(Q_{all}\) = 109.6/3 = **36.5 kips**.
</details>

## Key points of Part 6

- \(q_{ult} = cN_c + qN_q + \tfrac12\gamma BN_\gamma\); square: \(1.3cN_c + qN_q + 0.4\gamma BN_\gamma\); circular: \(1.3cN_c + qN_q + 0.3\gamma BN_\gamma\).
- \(q_{all} = q_{ult}/FS\) (FS ≈ 3); net subtracts \(\gamma D_f\) first.
- Water table: γ′ in the terms it reaches; within B below the base, interpolate \(\bar{\gamma}\); deeper than B, no effect.
- Undrained clay: \(q_{ult} = 5.14s_u + q\) (or 5.7 with Terzaghi); width doesn't matter.
- Eccentric load: \(e = M/V\), \(B' = B - 2e\), \(Q_{ult} = q_{ult}B'\).
- Piles: \(Q_{ult} = Q_p + Q_s\); clay \(9c_uA_p + \alpha c_u pL\); sand \(\sigma'_vN_q^*A_p + K\sigma'_v\tan\delta\,pL\); check the group block and downdrag.

## Module summary: what to find in the Handbook

Not everything below is in the Handbook. Know these without it: the Proctor test, SPT and CPT corrections, the 2:1 and Boussinesq stress increase, infinite slopes, the bearing capacity factor values (the problem gives them), shape factors, the water table cases, \(B' = B - 2e\) and pile capacity.

| Part | Topic | Key relations |
|---|---|---|
| 1 | Phase relations and classification | \(e\), \(n\), \(w\), \(S\), \(G_s\) and \(Se = wG_s\); unit weights; USCS and AASHTO from gradation and Atterberg limits |
| 2 | Lab and field tests, effective stress | Proctor, permeability, SPT and CPT; \(\sigma' = \sigma - u\); seepage and quick condition |
| 3 | Stress distribution and consolidation | 2:1 and Boussinesq stress increase; \(S = \dfrac{C_cH}{1 + e_0}\log\dfrac{\sigma'_f}{\sigma'_0}\); \(t = T_vH_{dr}^2/c_v\) |
| 4 | Shear strength and slope stability | \(\tau = c + \sigma'\tan\phi\); Mohr–Coulomb and triaxial tests; infinite slope and FS |
| 5 | Retaining structures and stabilization | \(K_0\), \(K_a\), \(K_p\); pressure diagrams with water and surcharge; \(FS_{OT}\), \(FS_{sl}\), \(q = (V/B)(1 \pm 6e/B)\) |
| 6 | Bearing capacity and foundations | \(q_{ult} = cN_c + qN_q + \tfrac12\gamma BN_\gamma\); water table cases; \(B' = B - 2e\); \(Q_p + Q_s\) for piles |

## Exam strategy for Geotechnical Engineering

1. **Start every phase problem with a phase diagram.** Assume \(V_s = 1\) (or a total volume of 1) and fill in masses and volumes; most index-property questions fall out in a few lines.
2. **Find the effective stress first.** Earth pressure, consolidation, shear strength and bearing capacity all use \(\sigma'\), not \(\sigma\). Mark the water table before you start.
3. **Use \(\gamma'\) below the water table** in every term it reaches, and add water pressure separately on walls.
4. **Short term or long term?** Saturated clay loaded quickly is undrained (φ = 0, \(c = s_u\)); sands and long-term clay use drained \(c'\) and \(\phi'\).
5. **Read the bearing capacity factors carefully.** The Handbook has no factor table, so the problem gives them; they grow fast with φ, and one row off changes the answer by a third.
6. **Check the shape and the width.** Strip, square or circular coefficients; B′ for eccentric loads; diameter for circles.
7. **Know which side of the wall moves.** Active behind a wall that yields, passive in front of the toe, at rest for walls that can't move.
8. **Keep units straight.** pcf times ft gives psf; divide by 1,000 for kips.

You've finished the Geotechnical Engineering review. Test yourself with the **25-question, 75-minute quiz**: about 3 minutes per question, as on the exam, with a worked solution for every question.
