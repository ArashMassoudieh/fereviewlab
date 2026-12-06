---
{"slug": "materials-1-concrete", "domain": "MATL", "part": 1,
 "title": "Concrete: Properties and Mix Design",
 "summary": "The four-part Materials module: concrete, aggregates and asphalt, metals and wood, and test methods. Part 1 covers concrete constituents, w/c ratio and strength, air entrainment, curing and strength gain, modulus and tensile strength, required average strength, and ACI 211 mix design.",
 "sort_order": 7, "reading_minutes": 22,
 "videos": [
            {"title": "FE Civil concrete: modulus of elasticity (worked problem)", "url": "https://www.youtube.com/watch?v=LOnECWu44gg", "minutes": 6},
            {"title": "FE Civil materials review: SSD condition in a concrete mix design question", "url": "https://www.youtube.com/watch?v=KJ3-aiT6mCI", "minutes": 8}],
 "quiz": {"name": "Materials quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on civil engineering materials, about 2.5 minutes each"}}
---
Materials is worth about **5–8 questions** on the FE Civil exam. The NCEES specification lists three topics: **mix design** of concrete and asphalt, **test methods and specifications** for metals, concrete, aggregates, asphalt and wood, and the **physical and mechanical properties** of those same materials. Expect a mix of short calculations (a mix proportion, a specific gravity, an air-void content) and conceptual questions (what a test measures, what raises strength).

This module has **four parts**, followed by a 20-question quiz:

1. **Concrete: properties and mix design** (this part)
2. Aggregates and asphalt
3. Metals and wood
4. Test methods and specifications

<div class="watch" markdown="1">
**How to study**

1. **Open the *FE Reference Handbook*** to its Materials Science chapter (stress–strain, hardness, the Charpy impact test, and a chart of concrete strength against water-cement ratio) and the reinforced concrete part of its Civil Engineering chapter (\(E_c\) and the ACI design equations). The Handbook has **no** mix-design, aggregate or asphalt relations, so learn those in this module; find the rest as you read.
2. **Keep track of the moisture state.** Most mix-design mistakes come from mixing oven-dry, SSD and wet weights. Decide which state each number is in before you use it.
3. **Try each Check yourself problem** before opening the answer.
</div>

## 1.1 What concrete is made of

Portland cement concrete is **cement + water + fine aggregate (sand) + coarse aggregate**, usually with **entrained air** and often with admixtures or supplementary materials.

| Constituent | Typical share of volume | Role |
|---|---|---|
| Coarse aggregate | 40–50% | Stiffness, volume stability, low cost |
| Fine aggregate | 25–30% | Fills voids between coarse particles |
| Water | 15–20% | Hydration and workability |
| Cement | 7–15% | Binder: reacts with water to form calcium silicate hydrate |
| Air | 1–8% | Entrapped (1–3%) or entrained (4–8%) |

Aggregates fill 60–75% of the volume, so their properties (Part 2) control much of the concrete's behavior.

**Supplementary cementitious materials** (fly ash, slag cement, silica fume) replace part of the cement. They usually slow early strength gain, raise later strength and reduce permeability. **Admixtures** you should recognize:

- **Water reducers** and **superplasticizers**: same slump with less water, so higher strength.
- **Air-entraining agents**: microscopic bubbles for freeze–thaw resistance.
- **Accelerators** (for example calcium chloride, which corrodes steel) and **retarders**: change the setting time.

Cement types (ASTM C150): **Type I** normal, **Type II** moderate sulfate resistance, **Type III** high early strength, **Type IV** low heat of hydration, **Type V** high sulfate resistance.

## 1.2 Water–cement ratio and strength

The single most important number in a mix is the **water–cement ratio**, by mass:

\[\frac{w}{c} = \frac{\text{mass of water}}{\text{mass of cement}}\]

**Abrams' law:** for workable, fully compacted concrete, strength depends mainly on w/c. Lower w/c means less capillary porosity, so higher strength and lower permeability. Strength falls steadily as w/c rises.

![Compressive strength versus water–cement ratio for non-air-entrained and air-entrained concrete (ACI 211.1 values)](/static/figures/matl/les-conc-wc.svg)

The ACI 211.1 values in the figure are the ones used in mix design:

| f′c (psi) | 7,000 | 6,000 | 5,000 | 4,000 | 3,000 | 2,000 |
|---|---|---|---|---|---|---|
| w/c, non-air-entrained | 0.33 | 0.41 | 0.48 | 0.57 | 0.68 | 0.82 |
| w/c, air-entrained | — | 0.32 | 0.40 | 0.48 | 0.59 | 0.74 |

Hydration needs only about w/c ≈ 0.25; extra water is for workability, and it leaves pores when it evaporates. For a given w/c, **air entrainment lowers strength**, roughly 5% for each 1% of air, which is why the air-entrained curve sits lower.

**Durability limits** may control instead of strength. Concrete exposed to freezing and deicing salts, for example, is limited to a maximum w/c around 0.45 and must be air-entrained. Use the **lower** of the strength and durability w/c values.

## 1.3 Workability, air, and curing

**Workability** is measured by the **slump test** (Part 4): fill a 12 in cone in three layers, rod each 25 times, lift the cone and measure how far the concrete drops. Typical slumps are 1–4 in for footings and slabs and up to 6 in or more for congested sections. Adding water raises slump but lowers strength; a water reducer raises slump without that cost.

**Air entrainment** puts in billions of tiny bubbles (10–1,000 μm). Water freezing in the capillary pores expands into these bubbles instead of cracking the paste. Entrained air also improves workability, so less water is needed, which partly offsets the strength loss.

**Curing** keeps the concrete moist and warm so hydration continues. Concrete that dries out early stops gaining strength and never recovers it fully.

![Typical strength gain of moist-cured concrete with age](/static/figures/matl/les-conc-age.svg)

Rules of thumb for Type I cement, moist cured:

- **7 days ≈ 65–70%** of the 28-day strength.
- **28 days = f′c by definition**. The specified compressive strength is the 28-day strength of standard 6 × 12 in (or 4 × 8 in) cylinders.
- Strength keeps rising slowly after 28 days if moisture is available.

Type III cement and accelerators shift the curve up at early ages; fly ash and slag shift it down early and up later. Cold weather slows the whole curve.

## 1.4 Stiffness and tensile strength

**Modulus of elasticity** (ACI 318), normal-weight concrete:

\[E_c = 57{,}000\sqrt{f'_c}\ \text{psi} \qquad\text{or}\qquad E_c = 4{,}700\sqrt{f'_c}\ \text{MPa}\]

with \(f'_c\) in psi or MPa inside the root. For other unit weights, \(E_c = 33\,w_c^{1.5}\sqrt{f'_c}\) psi, with \(w_c\) in lb/ft³. That general form is the only one in the Handbook (Civil Engineering › Design of Reinforced Concrete Components, Definitions); with \(w_c = 145\) lb/ft³ it gives about \(57{,}600\sqrt{f'_c}\), within 1% of the 57,000 form, which is not in the Handbook.

Concrete is weak in tension, about **10% of its compressive strength**. Two tests measure it:

- **Modulus of rupture** (flexure test on a beam): \(f_r = 7.5\lambda\sqrt{f'_c}\) psi, or \(0.62\lambda\sqrt{f'_c}\) MPa, with λ = 1.0 for normal-weight concrete.
- **Splitting tensile strength** (a cylinder loaded along its side): \(f_{ct} = \dfrac{2P}{\pi L D}\).

> **Example 1.1.** For \(f'_c = 4{,}000\) psi normal-weight concrete, find \(E_c\) and \(f_r\).
>
> \(\sqrt{4{,}000} = 63.25\). \(E_c = 57{,}000(63.25) = 3{,}605{,}000\) psi, about 3,600 ksi.
>
> \(f_r = 7.5(63.25) = 474\) psi.

> **Example 1.2.** A 6 × 12 in cylinder fails at 120,000 lb in compression; a companion cylinder fails at 60,000 lb in the split-tension test. Find both strengths.
>
> Compression: \(A = \pi(6)^2/4 = 28.27\) in², so \(f = 120{,}000/28.27 = 4{,}244\) psi.
>
> Split tension: \(f_{ct} = \dfrac{2(60{,}000)}{\pi(12)(6)} = 531\) psi, 12.5% of the compressive strength.

## 1.5 Required average strength, f′cr

Concrete strength varies from batch to batch, so the mix is designed for a **required average strength** \(f'_{cr}\) higher than the specified \(f'_c\). ACI 318 sets it from the producer's **standard deviation** \(s\) of past tests.

**With at least 30 consecutive tests** (\(f'_c \le 5{,}000\) psi), use the larger of:

\[f'_{cr} = f'_c + 1.34s \qquad f'_{cr} = f'_c + 2.33s - 500\]

For \(f'_c > 5{,}000\) psi the second equation becomes \(f'_{cr} = 0.90f'_c + 2.33s\).

**With 15–29 tests**, multiply \(s\) first by **1.16** (15 tests), **1.08** (20 tests) or **1.03** (25 tests), interpolating between.

**With no usable test record**:

| Specified f′c (psi) | Required f′cr (psi) |
|---|---|
| Less than 3,000 | f′c + 1,000 |
| 3,000 to 5,000 | f′c + 1,200 |
| Over 5,000 | 1.10 f′c + 700 |

> **Example 1.3.** f′c = 4,000 psi and the plant's standard deviation is 500 psi from 20 tests. Find \(f'_{cr}\).
>
> Modified \(s = 1.08(500) = 540\) psi.
>
> \(4{,}000 + 1.34(540) = 4{,}724\) and \(4{,}000 + 2.33(540) - 500 = 4{,}758\). Use the larger: **\(f'_{cr} = 4{,}758\) psi**, say 4,760 psi.

## 1.6 ACI 211 mix design: the absolute-volume method

The goal is the weight of each ingredient in **1 yd³ (27 ft³)** of concrete. The key idea: the absolute volumes of water, cement, coarse aggregate, sand and air add up to 27 ft³.

\[V = \frac{W}{SG \times 62.4}\ \text{ft}^3 \qquad (W \text{ in lb})\]

**The steps:**

1. Choose the **slump** and the **maximum aggregate size**.
2. Read the **mixing water** and **air content** from the ACI table for that slump and size.
3. Find \(f'_{cr}\) (Section 1.5) and read the **w/c** from the strength table; check the durability limit.
4. **Cement** = water ÷ (w/c).
5. **Coarse aggregate**: read the bulk volume of dry-rodded coarse aggregate per unit volume of concrete from the ACI table (it depends on the maximum size and the sand's fineness modulus). Weight = that volume × 27 × dry-rodded unit weight.
6. **Sand by subtraction**: 27 ft³ minus the volumes of water, cement, coarse aggregate and air. Convert that volume to weight.
7. **Adjust for moisture** in the stockpiles.

> **Example 1.4.** Design a non-air-entrained mix for \(f'_c = 4{,}000\) psi with no strength record, 3–4 in slump and 1 in maximum aggregate size. From the ACI tables: mixing water 325 lb/yd³ and 1.5% entrapped air. Coarse aggregate: bulk specific gravity (oven-dry) 2.68, dry-rodded unit weight 100 lb/ft³, and table volume 0.67 for a sand with fineness modulus 2.80. Sand bulk specific gravity 2.64. Cement specific gravity 3.15.
>
> **Strength and w/c.** No record, so \(f'_{cr} = 4{,}000 + 1{,}200 = 5{,}200\) psi. Interpolating between 0.48 (5,000) and 0.41 (6,000): w/c = 0.466, use **0.47**.
>
> **Cement:** \(325/0.47 = 692\) lb.
>
> **Coarse aggregate:** \(0.67(27)(100) = 1{,}809\) lb (oven-dry).
>
> **Absolute volumes:**
>
> | Ingredient | Weight (lb) | Volume (ft³) |
> |---|---|---|
> | Water | 325 | 325/62.4 = 5.21 |
> | Cement | 692 | 692/(3.15 × 62.4) = 3.52 |
> | Coarse aggregate | 1,809 | 1,809/(2.68 × 62.4) = 10.82 |
> | Air | — | 0.015 × 27 = 0.41 |
> | **Subtotal** | | **19.95** |
>
> **Sand:** \(V = 27 - 19.95 = 7.05\) ft³, so \(W = 7.05(2.64)(62.4) = 1{,}162\) lb (oven-dry).

**Moisture correction.** The design weights above are for **oven-dry** aggregates; the stockpiles are wet. For each aggregate with total moisture content MC and absorption ABS (both as fractions of the dry weight):

\[W_{wet} = W_{dry}(1 + MC) \qquad \text{free water} = W_{dry}(MC - ABS)\]

Free water (moisture beyond what the aggregate absorbs) joins the mixing water, so **subtract** it from the batch water. If MC < ABS, the aggregate is dry and will soak up water: **add** water instead.

> **Example 1.4, continued.** The coarse aggregate has MC = 2.0% and absorption 0.5%; the sand has MC = 5.0% and absorption 0.7%. Find the batch weights.
>
> Coarse: \(1{,}809(1.02) = 1{,}845\) lb wet; free water \(1{,}809(0.020 - 0.005) = 27\) lb.
>
> Sand: \(1{,}162(1.05) = 1{,}220\) lb wet; free water \(1{,}162(0.050 - 0.007) = 50\) lb.
>
> Batch water: \(325 - 27 - 50 = 248\) lb.
>
> **Batch per yd³:** cement 692 lb, water 248 lb, coarse aggregate 1,845 lb, sand 1,220 lb. The batch total, 4,005 lb, is 17 lb more than the oven-dry design total of 3,988 lb. That 17 lb is the water held inside the aggregate pores (absorption), which does not count as mixing water.

Some problems give aggregate weights on an **SSD** basis instead. Then use the bulk SSD specific gravity for the volume, and the free water is the moisture above SSD. Read which basis the problem uses, and use the matching specific gravity.

## Check yourself

**1.** A mix uses 300 lb of water per cubic yard and needs w/c = 0.45. How much cement is required?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(c = 300/0.45 = 667\) lb per yd³.
</details>

**2.** Find the modulus of elasticity of normal-weight concrete with \(f'_c = 5{,}000\) psi.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(E_c = 57{,}000\sqrt{5{,}000} = 57{,}000(70.71) = 4{,}030{,}000\) psi, about 4,030 ksi.
</details>

**3.** A specified strength of 6,000 psi is required and the producer has no test record. What required average strength must the mix be designed for?

<details class="check" markdown="1">
<summary>Show answer</summary>

For f′c over 5,000 psi with no record: \(f'_{cr} = 1.10(6{,}000) + 700 = 7{,}300\) psi.
</details>

## Key points of Part 1

- Strength is controlled mainly by **w/c** (Abrams' law): lower w/c, higher strength and lower permeability. Use the lower of the strength and durability w/c limits.
- Entrained air (4–8%) gives freeze–thaw resistance and costs about 5% strength per 1% air.
- f′c is the **28-day** cylinder strength; 7-day strength is roughly 65–70% of it. Curing must keep the concrete moist.
- \(E_c = 57{,}000\sqrt{f'_c}\) psi; \(f_r = 7.5\sqrt{f'_c}\) psi; split tension \(2P/(\pi LD)\).
- Design for \(f'_{cr}\): the larger of \(f'_c + 1.34s\) and \(f'_c + 2.33s - 500\), or \(f'_c + 1{,}200\) with no record (3,000–5,000 psi).
- Absolute volume: volumes of water, cement, coarse aggregate, sand and air sum to 27 ft³; \(V = W/(SG \times 62.4)\).
- Moisture: wet weight = dry × (1 + MC); subtract the free water dry × (MC − ABS) from the batch water.
