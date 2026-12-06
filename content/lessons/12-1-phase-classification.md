---
{"slug": "geotechnical-1-phase-classification", "domain": "GEO", "part": 1,
 "title": "Phase Relations and Soil Classification",
 "summary": "The six-part Geotechnical Engineering module: classification, effective stress, consolidation, shear strength and slopes, retaining structures, and foundations. Part 1 covers phase relations, unit weights, relative density, grain size, Atterberg limits, and USCS and AASHTO classification.",
 "sort_order": 12, "reading_minutes": 22,
 "videos": [
            {"title": "FE Civil Geotechnical - Phase Relationships Concepts & Equations", "url": "https://www.youtube.com/watch?v=s1zU3aJwG8g", "minutes": 4},
            {"title": "FE Civil Geotechnical Engineering - Classify Soil Using USCS", "url": "https://www.youtube.com/watch?v=8b3VUPEkAu8", "minutes": 21}],
 "quiz": {"name": "Geotechnical Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on geotechnical engineering, about 3 minutes each"}}
---
Geotechnical Engineering is worth about **10–15 questions** on the FE Civil exam, one of the largest subjects. The NCEES specification lists eleven topics:
- index properties and soil classification
- phase relations
- laboratory and field tests
- effective stress
- retaining structures
- shear strength
- bearing capacity
- foundation types
- consolidation and settlement
- slope stability
- soil stabilization

Most questions are short calculations with one formula from the *FE Reference Handbook*'s geotechnical section, so the skill is recognizing which relation applies.

This module has **six parts**, followed by a 25-question quiz:

1. **Phase relations and classification** (this part)
2. Lab and field tests, and effective stress
3. Stress distribution and consolidation
4. Shear strength and slope stability
5. Retaining structures and soil stabilization
6. Bearing capacity and foundations

<div class="watch" markdown="1">
**How to study**

1. **Open the *FE Reference Handbook*** to the geotechnical section as you read: the phase relations, the USCS and AASHTO tables, the plasticity chart, and later the consolidation, earth pressure and bearing capacity equations.
2. **Draw the phase diagram for every phase problem.** Fill in what you know, assume Vs = 1 (or V = 1) when no size is given, and the rest follows.
3. **Watch your units.** Water is 62.4 lb/ft³ or 9.81 kN/m³, and water content is always a ratio of weights (or masses).
4. **Try each Check yourself problem** before opening the answer.
</div>

## 1.1 The phase diagram

Soil is three phases: solid grains, water and air. Separate them on paper and label the volumes on one side and the weights on the other:

![Phase diagram: air, water and solids stacked, with volumes Va, Vw, Vs (and Vv = Va + Vw, V) on the left and weights Wa ≈ 0, Ww, Ws (and W) on the right.](/static/figures/geo/les-phase-diagram.svg)

The definitions to know (all in the Handbook):

| Quantity | Definition |
|---|---|
| Void ratio | \(e = V_v/V_s\) |
| Porosity | \(n = V_v/V = e/(1 + e)\) |
| Water content | \(w = W_w/W_s\) (by weight, as a decimal or percent) |
| Degree of saturation | \(S = V_w/V_v\) |
| Specific gravity of solids | \(G_s = \gamma_s/\gamma_w\), typically 2.65–2.75 |
| Total (moist) unit weight | \(\gamma = W/V\) |
| Dry unit weight | \(\gamma_d = W_s/V\) |
| Saturated unit weight | \(\gamma_{sat}\), with S = 1 |
| Buoyant (submerged) unit weight | \(\gamma' = \gamma_{sat} - \gamma_w\) |

Notice that **w is based on the weight of solids**, not the total weight; it can exceed 100% in soft clays.

## 1.2 The key identities

Assuming \(V_s = 1\) turns the definitions into a handful of identities that solve almost every FE phase problem:

\[S e = w G_s\]

\[\gamma_d = \frac{\gamma}{1 + w} = \frac{G_s \gamma_w}{1 + e}\]

\[\gamma = \frac{(G_s + Se)\gamma_w}{1 + e} = \frac{G_s(1 + w)\gamma_w}{1 + e}\]

\[\gamma_{sat} = \frac{(G_s + e)\gamma_w}{1 + e}, \qquad \gamma' = \frac{(G_s - 1)\gamma_w}{1 + e}\]

\[n = \frac{e}{1 + e}, \qquad e = \frac{n}{1 - n}\]

**Strategy:** decide which two or three quantities are given, pick the identity that links them to the one asked for, and check that the answer is reasonable (e between about 0.3 and 1.5, γ between about 100 and 135 lb/ft³ or 16 and 21 kN/m³).

> **Example 1.1: Unit weights and void ratio.** A soil has a moist unit weight of 120 lb/ft³, a water content of 15% and Gs = 2.68. Find γd, e, n, S and γsat.
>
> \[\gamma_d = \frac{\gamma}{1 + w} = \frac{120}{1.15} = 104.3\ \text{lb/ft}^3\]
>
> \[e = \frac{G_s\gamma_w}{\gamma_d} - 1 = \frac{2.68(62.4)}{104.3} - 1 = 0.603, \qquad n = \frac{0.603}{1.603} = 0.376\]
>
> \[S = \frac{wG_s}{e} = \frac{0.15(2.68)}{0.603} = 0.667 = 66.7\%\]
>
> \[\gamma_{sat} = \frac{(2.68 + 0.603)(62.4)}{1.603} = 127.8\ \text{lb/ft}^3, \qquad \gamma' = 127.8 - 62.4 = 65.4\ \text{lb/ft}^3\]

> **Example 1.2: From lab masses.** A 950 cm³ sample has a wet mass of 1,780 g and an oven-dry mass of 1,520 g. Gs = 2.70. Find w, γ, γd, e and S.
>
> \[w = \frac{1{,}780 - 1{,}520}{1{,}520} = 0.171 = 17.1\%\]
>
> \[\rho = \frac{1{,}780}{950} = 1.874\ \text{g/cm}^3 \Rightarrow \gamma = 1.874(9.81) = 18.38\ \text{kN/m}^3, \qquad \gamma_d = \frac{1{,}520}{950}(9.81) = 15.70\ \text{kN/m}^3\]
>
> Volume of solids \(V_s = 1{,}520/2.70 = 563.0\) cm³, so \(V_v = 950 - 563.0 = 387.0\) cm³ and \(e = 387.0/563.0 = 0.687\).
>
> Water volume \(V_w = 260\) cm³ (1 g/cm³), so \(S = 260/387.0 = 67.2\%\). Check: \(wG_s/e = 0.171(2.70)/0.687 = 0.672\). ✓

## 1.3 Relative density

For sands and gravels, how dense the soil is matters more than its water content. Relative density compares the in-place void ratio with the loosest and densest states the soil can reach:

\[D_r = \frac{e_{max} - e}{e_{max} - e_{min}} \times 100\% = \frac{\gamma_{d,max}(\gamma_d - \gamma_{d,min})}{\gamma_d(\gamma_{d,max} - \gamma_{d,min})} \times 100\%\]

| Dr | Description |
|---|---|
| 0–15% | Very loose |
| 15–35% | Loose |
| 35–65% | Medium dense |
| 65–85% | Dense |
| 85–100% | Very dense |

> **Example 1.3.** A sand has \(e_{max} = 0.85\), \(e_{min} = 0.45\) and an in-place e = 0.60. Then \(D_r = (0.85 - 0.60)/(0.85 - 0.45) = 62.5\%\): medium dense.

Use the void-ratio form when e values are given and the unit-weight form when γd values are given. Note that the unit-weight form is **not** a simple linear ratio of unit weights.

## 1.4 Grain size

A **sieve analysis** gives the percent finer by weight for each sieve; a hydrometer test extends the curve below the No. 200 sieve (0.075 mm). The sieves that matter for classification:

| Sieve | Opening | Boundary |
|---|---|---|
| 3 in | 75 mm | Cobbles / gravel |
| No. 4 | 4.75 mm | Gravel / sand |
| No. 200 | 0.075 mm | Sand / fines (silt and clay) |

From the grain-size curve read \(D_{10}\), \(D_{30}\) and \(D_{60}\), the sizes for which 10%, 30% and 60% of the soil is finer. Then:

\[C_u = \frac{D_{60}}{D_{10}}, \qquad C_c = \frac{D_{30}^2}{D_{10} D_{60}}\]

A soil is **well graded** when it has a good spread of sizes: \(C_u \ge 4\) for gravels or \(C_u \ge 6\) for sands, **and** \(1 \le C_c \le 3\). Otherwise it is poorly graded (uniform or gap-graded). \(D_{10}\) is also called the effective size; it controls permeability.

> **Example 1.4.** A sand has \(D_{10} = 0.12\) mm, \(D_{30} = 0.45\) mm and \(D_{60} = 1.8\) mm. Then \(C_u = 1.8/0.12 = 15\) and \(C_c = 0.45^2/(0.12 \times 1.8) = 0.94\). Cu passes, but Cc < 1, so the sand is **poorly graded** (gap-graded): SP if it has under 5% fines.

## 1.5 Atterberg limits and the plasticity chart

As a fine-grained soil dries it passes from liquid to plastic to semisolid to solid. The water contents at the boundaries are the **Atterberg limits**:

- **Liquid limit (LL):** from the Casagrande cup (25 blows) or fall cone.
- **Plastic limit (PL):** the water content at which a 3 mm thread crumbles.
- **Shrinkage limit (SL):** below it, drying causes no further volume change.

\[PI = LL - PL, \qquad LI = \frac{w - PL}{PI}\]

The plasticity index PI is the range over which the soil is plastic. The liquidity index LI tells where the natural water content sits: LI near 0 means near the plastic limit (stiff); LI near 1 means near the liquid limit (soft, sensitive).

The **plasticity chart** separates clays from silts with the A-line:

![Plasticity chart: PI against LL with the A-line PI = 0.73(LL − 20), the U-line, and LL = 50 separating low (L) from high (H) plasticity. CL lies above the A-line left of LL = 50, CH above it to the right, ML/OL and MH/OH below it; a hatched CL-ML band lies at PI 4–7.](/static/figures/geo/les-class-plasticity.svg)

\[\text{A-line: } PI = 0.73(LL - 20), \qquad \text{U-line (upper limit): } PI = 0.9(LL - 8)\]

- Above the A-line: **clay (C)**; below it: **silt (M)** or organic soil (O).
- LL < 50: low plasticity (**L**); LL ≥ 50: high plasticity (**H**).
- A point above the A-line with PI between 4 and 7 is the dual symbol **CL-ML**.

## 1.6 USCS classification step by step

The **Unified Soil Classification System** gives every soil a two-letter symbol. Work through it in order:

1. **Fines content.** If 50% or more passes the No. 200 sieve, the soil is **fine-grained**: go to step 4. Otherwise it is **coarse-grained**.
2. **Gravel or sand.** Of the coarse fraction (retained on No. 200), if more than half is retained on the No. 4 sieve the soil is a **gravel (G)**; otherwise a **sand (S)**.
3. **Second letter for coarse soils**, from the percent passing No. 200:
   - Less than 5% fines: **W** (well graded) or **P** (poorly graded), from Cu and Cc.
   - More than 12% fines: **M** (silty) or **C** (clayey), from where the fines plot on the plasticity chart.
   - 5–12% fines: a **dual symbol** such as SW-SM or GP-GC.
4. **Fine-grained soils:** plot LL and PI on the plasticity chart and read **CL, CH, ML, MH** (or OL, OH if organic). Highly organic soil is **Pt** (peat).

> **Example 1.5: A fine-grained soil.** 62% passes the No. 200 sieve, LL = 48 and PL = 22.
>
> Fine-grained (62% ≥ 50%). \(PI = 48 - 22 = 26\). A-line at LL = 48: \(0.73(48 - 20) = 20.4\). The PI of 26 is above the A-line and LL < 50, so the soil is **CL**, a lean clay. (This is the point plotted on the chart.)

> **Example 1.6: A coarse-grained soil.** 3% passes the No. 200 sieve and 70% passes the No. 4 sieve; Cu = 7.5 and Cc = 1.4.
>
> Coarse-grained (3% < 50%). The coarse fraction is 97%; the gravel (retained on No. 4) is 30%, less than half of 97%, so it is a **sand**. Fines are under 5%, Cu = 7.5 ≥ 6 and 1 ≤ Cc = 1.4 ≤ 3, so it is **SW**, well-graded sand.

The full name adds modifiers ("lean clay with sand", "well-graded sand with gravel") when 15% or more of another fraction is present. On the FE exam the symbol is usually enough.

## 1.7 AASHTO and the group index

Highway work uses the **AASHTO system**, which rates soils as subgrade from A-1 (best: well-graded gravel and sand) to A-7 (worst: plastic clays). Granular soils (35% or less passing No. 200) are A-1 to A-3; silt-clay soils (more than 35% passing) are A-4 to A-7. Read the group from the Handbook table left to right; the first group whose limits the soil meets is its classification.

The **group index** refines the rating within a group (higher is worse):

\[GI = (F_{200} - 35)\left[0.2 + 0.005(LL - 40)\right] + 0.01(F_{200} - 15)(PI - 10)\]

where \(F_{200}\) is the percent passing No. 200. Round to the nearest whole number; negative values are taken as 0.

> **Example 1.7.** The soil of Example 1.5 (F = 62%, LL = 48, PI = 26): \(GI = 27(0.2 + 0.04) + 0.01(47)(16) = 6.5 + 7.5 = 14\). With LL > 40 and PI > 10 it is A-7; since PI = 26 > LL − 30 = 18 it is **A-7-6(14)**.

## Check yourself

**1.** A saturated soil has a water content of 20% and Gs = 2.70. What are its void ratio and saturated unit weight (lb/ft³)?

<details class="check" markdown="1">
<summary>Show answer</summary>

With S = 1, \(e = wG_s = 0.20(2.70) = \) **0.54**. Then \(\gamma_{sat} = (2.70 + 0.54)(62.4)/1.54 = \) **131.3 lb/ft³**.
</details>

**2.** A soil has a dry unit weight of 16.5 kN/m³ and Gs = 2.65. What are its void ratio and porosity?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(e = G_s\gamma_w/\gamma_d - 1 = 2.65(9.81)/16.5 - 1 = \) **0.576**, and \(n = 0.576/1.576 = \) **0.365**.
</details>

**3.** A soil has 75% passing the No. 200 sieve, LL = 35 and PL = 25. What is its USCS symbol?

<details class="check" markdown="1">
<summary>Show answer</summary>

Fine-grained. \(PI = 10\); the A-line at LL = 35 is \(0.73(15) = 10.95\). PI is just below the A-line and LL < 50, so the soil is **ML**, a silt.
</details>

## Key points of Part 1

- Draw the phase diagram and assume \(V_s = 1\). The workhorse identities are \(Se = wG_s\), \(\gamma_d = \gamma/(1 + w) = G_s\gamma_w/(1 + e)\) and \(n = e/(1 + e)\).
- Water content is \(W_w/W_s\), based on the dry weight. \(\gamma' = \gamma_{sat} - \gamma_w\).
- Relative density \(D_r = (e_{max} - e)/(e_{max} - e_{min})\) describes how dense a sand is.
- \(C_u = D_{60}/D_{10}\), \(C_c = D_{30}^2/(D_{10}D_{60})\). Well graded needs Cu ≥ 4 (gravel) or 6 (sand) and 1 ≤ Cc ≤ 3.
- \(PI = LL - PL\). Above the A-line, \(PI = 0.73(LL - 20)\), is clay; LL = 50 splits low from high plasticity.
- USCS: ≥ 50% passing No. 200 is fine-grained (use the chart); otherwise G or S, then W/P (< 5% fines), M/C (> 12%) or a dual symbol (5–12%).
- AASHTO runs A-1 (best) to A-7 (worst); the group index rates a soil within its group.

Next: [Part 2, Lab and field tests, and effective stress](/subjects/geotechnical-2-tests-effective-stress/).
