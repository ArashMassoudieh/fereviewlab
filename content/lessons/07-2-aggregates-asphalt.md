---
{"slug": "materials-2-aggregates-asphalt", "domain": "MATL", "part": 2,
 "title": "Aggregates and Asphalt",
 "summary": "Aggregate specific gravities, absorption and moisture, gradation and fineness modulus, unit weight and voids; asphalt binder grades, mix volumetrics (air voids, VMA, VFA), and Marshall and Superpave mix design.",
 "sort_order": 7, "reading_minutes": 22,
 "videos": [],
 "quiz": {"name": "Materials quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on civil engineering materials, about 2.5 minutes each"}}
---
Aggregates make up 60–75% of concrete and about 95% of asphalt concrete by mass, so their weight–volume relations come up in both mix designs. This part reviews the aggregate relations first, then asphalt binders and the volumetric analysis of a compacted asphalt mix.

## 2.1 Moisture states of an aggregate

An aggregate particle has **permeable pores** that can hold water. Four moisture states matter:

| State | Pores | Surface |
|---|---|---|
| **Oven-dry (OD)** | Empty | Dry |
| **Air-dry** | Partly filled | Dry |
| **Saturated surface-dry (SSD)** | Full | Dry |
| **Wet (moist)** | Full | Film of free water |

**SSD is the reference state.** An SSD aggregate neither adds water to a mix nor takes any from it.

**Absorption** is the water an oven-dry aggregate takes up to reach SSD. **Moisture content** is the total water present. Both are expressed as a percent of the **oven-dry** mass:

\[ABS = \frac{W_{SSD} - W_{OD}}{W_{OD}} \times 100\% \qquad MC = \frac{W_{wet} - W_{OD}}{W_{OD}} \times 100\%\]

**Free (surface) moisture** = MC − ABS. If it is positive, the aggregate brings water into the mix; if negative, it soaks water out of the mix.

## 2.2 Specific gravities

Coarse aggregate is tested (ASTM C127 / AASHTO T 85) by weighing it oven-dry (A), SSD in air (B) and SSD submerged in water (C). The difference B − C is the mass of water displaced, which equals the particle volume including the permeable pores.

\[G_{sb} = \frac{A}{B - C}\ \ \text{(bulk, oven-dry)} \qquad G_{SSD} = \frac{B}{B - C}\ \ \text{(bulk SSD)} \qquad G_{sa} = \frac{A}{A - C}\ \ \text{(apparent)}\]

- **Bulk** gravities use the volume of solids plus permeable pores.
- **Apparent** gravity excludes the permeable pores, so it is always the largest: \(G_{sb} < G_{SSD} < G_{sa}\).
- Use \(G_{sb}\) with oven-dry weights and \(G_{SSD}\) with SSD weights in absolute-volume calculations.

> **Example 2.1.** A coarse aggregate sample weighs 2,000 g oven-dry, 2,030 g SSD and 1,260 g submerged. Find the three specific gravities and the absorption.
>
> \(B - C = 770\) g.
>
> \(G_{sb} = 2{,}000/770 = 2.597\), \(G_{SSD} = 2{,}030/770 = 2.636\), \(G_{sa} = 2{,}000/740 = 2.703\).
>
> Absorption \(= 30/2{,}000 = 1.5\%\).

> **Example 2.2.** A stockpile sample of that aggregate weighs 520 g wet and 500 g after oven drying. How much free water does it carry?
>
> MC \(= 20/500 = 4.0\%\). Free moisture \(= 4.0 - 1.5 = 2.5\%\) of the dry weight. Each 1,000 lb of dry aggregate brings 25 lb of free water into the mix.

## 2.3 Gradation and fineness modulus

**Gradation** is the particle-size distribution, found by **sieve analysis** (ASTM C136): shake an oven-dry sample through a stack of sieves, weigh what stays on each, and compute the **cumulative percent retained** and the **percent passing** (100 minus cumulative retained). Plot percent passing against sieve size on a log scale.

![Gradation curves: well graded, uniform (one size), and gap graded](/static/figures/matl/les-agg-gradation.svg)

- **Well graded (dense graded):** a smooth range of sizes; small particles fill the voids between large ones, giving high density and low paste or binder demand.
- **Uniform (one-sized, open graded):** most particles near one size; many voids, which is good for drainage layers and porous pavement.
- **Gap graded:** some intermediate sizes missing (the flat part of the curve).

**Maximum size** is the smallest sieve that 100% passes. **Nominal maximum size** is one sieve larger than the first sieve to retain more than 10% (Superpave definition).

The **fineness modulus** of a fine aggregate is the sum of the cumulative percents retained on the standard sieves **No. 100, 50, 30, 16, 8, 4 and 3/8 in**, divided by 100. It typically runs from 2.3 (fine sand) to 3.1 (coarse sand); a higher FM means a coarser sand. FM is used in ACI 211 to choose the coarse-aggregate volume (Part 1).

> **Example 2.3.** A sand sieve analysis gives these individual percents retained: 3/8 in 0, No. 4 2, No. 8 13, No. 16 20, No. 30 22, No. 50 23, No. 100 15, pan 5. Find the fineness modulus.
>
> Cumulative retained: 0, 2, 15, 35, 57, 80, 95.
>
> \(FM = (0 + 2 + 15 + 35 + 57 + 80 + 95)/100 = 2.84\). Note that the pan is **not** included.

## 2.4 Unit weight and voids

The **dry-rodded unit weight** (ASTM C29) is the oven-dry mass of aggregate that fills a container of known volume when rodded in three layers. The **voids** between particles are the part of the container not occupied by solid particles:

\[\text{Voids} = \frac{G_{sb}\,\gamma_w - \gamma_{rodded}}{G_{sb}\,\gamma_w} \times 100\%\]

> **Example 2.4.** A coarse aggregate with \(G_{sb} = 2.65\) has a dry-rodded unit weight of 100 lb/ft³. Find the percent voids.
>
> \(G_{sb}\gamma_w = 2.65(62.4) = 165.4\) lb/ft³. Voids \(= (165.4 - 100)/165.4 = 39.5\%\).

Other aggregate properties appear mainly as concepts: **toughness and abrasion resistance** (Los Angeles abrasion test), **soundness** against freeze–thaw (sodium or magnesium sulfate test), **particle shape** (angular crushed stone gives better interlock in asphalt; rounded gravel gives better workability in concrete), and **deleterious substances** such as clay lumps or reactive silica (alkali–silica reaction).

## 2.5 Asphalt binders

Asphalt binder is a **viscoelastic** material: stiff and brittle when cold or loaded quickly, soft and fluid when hot or loaded slowly. Binder grades describe this temperature behavior.

**Performance Grade (PG)**, the Superpave system (AASHTO M 320), is written as **PG HH−LL**:

- **HH**: the high pavement temperature (°C), the average 7-day maximum, for which the binder resists **rutting**.
- **LL**: the low pavement temperature (°C) for which it resists **thermal cracking**.

PG 64−22 suits pavements that reach 64°C in summer and −22°C in winter. Grades step in 6°C increments. Bumping the high grade (to PG 70 or 76) is common for heavy, slow traffic; those binders are usually polymer modified.

Older systems you may still see:

- **Penetration grade** (for example 60–70): the depth in 0.1 mm that a standard needle sinks into the binder at 25°C under 100 g for 5 s. Higher penetration means softer binder.
- **Viscosity grade** (for example AC-20): absolute viscosity at 60°C, in hundreds of poises (AC-20 ≈ 2,000 poise). Higher number means stiffer binder.

## 2.6 Volumetrics of a compacted asphalt mix

The mix design and quality control of hot-mix asphalt rest on its volumes. Some binder soaks into the aggregate pores (**absorbed binder**); the rest coats the particles (**effective binder**).

![Phase diagram of a compacted asphalt mix: air, effective binder, absorbed binder and aggregate](/static/figures/matl/les-agg-phase.svg)

**The measured quantities:**

- \(G_{mb}\): **bulk specific gravity of the compacted mix**, from a specimen weighed dry, SSD and submerged: \(G_{mb} = A/(B - C)\), as for aggregate.
- \(G_{mm}\): **theoretical maximum specific gravity**, the loose mix with no air (Rice test).
- \(G_{sb}\): bulk specific gravity of the combined aggregate; \(G_b\): specific gravity of the binder.
- \(P_b\): binder content, percent by **total mix** mass; \(P_s = 100 - P_b\).

**The volumetric relations** (not in the Handbook; know them):

\[VTM = 100\,\frac{G_{mm} - G_{mb}}{G_{mm}} \qquad VMA = 100 - \frac{G_{mb}\,P_s}{G_{sb}} \qquad VFA = 100\,\frac{VMA - VTM}{VMA}\]

- **VTM** (also \(V_a\)): **air voids**, percent of total volume.
- **VMA**: **voids in the mineral aggregate**, the space between aggregate particles: air plus effective binder.
- **VFA**: **voids filled with asphalt**, the percent of VMA filled with effective binder.

**Absorption of binder:**

\[G_{se} = \frac{100 - P_b}{\dfrac{100}{G_{mm}} - \dfrac{P_b}{G_b}} \qquad P_{ba} = 100\,G_b\,\frac{G_{se} - G_{sb}}{G_{sb}\,G_{se}} \qquad P_{be} = P_b - \frac{P_{ba}\,P_s}{100}\]

\(G_{se}\) is the **effective specific gravity** of the aggregate (between \(G_{sb}\) and \(G_{sa}\)). \(P_{ba}\) is absorbed binder as a percent of aggregate mass, and \(P_{be}\) is effective binder as a percent of total mix mass.

> **Example 2.5.** A compacted specimen has \(G_{mb} = 2.360\). The mix has \(G_{mm} = 2.470\), \(P_b = 5.0\%\), \(G_b = 1.030\) and \(G_{sb} = 2.650\). Find VTM, VMA, VFA and the effective binder content.
>
> \(VTM = 100(2.470 - 2.360)/2.470 = 4.45\%\).
>
> \(VMA = 100 - 2.360(95.0)/2.650 = 15.40\%\).
>
> \(VFA = 100(15.40 - 4.45)/15.40 = 71.1\%\).
>
> \(G_{se} = \dfrac{95.0}{100/2.470 - 5.0/1.030} = 2.666\).
>
> \(P_{ba} = 100(1.030)\dfrac{2.666 - 2.650}{2.650(2.666)} = 0.24\%\) of the aggregate.
>
> \(P_{be} = 5.0 - 0.24(95.0)/100 = 4.78\%\) of the mix.

A quick check: \(G_{mb} < G_{mm}\) always, and \(G_{sb} \le G_{se} \le G_{sa}\). If your \(G_{se}\) is below \(G_{sb}\), the absorbed binder comes out negative, so recheck the inputs.

## 2.7 Marshall and Superpave mix design

Both methods compact trial specimens at several binder contents and choose the **binder content that gives 4% air voids**, then check the other criteria.

**Marshall method** (older; still used for airports and smaller projects):

- 4 in diameter specimens compacted with a drop hammer: **75 blows per side** for heavy traffic, 50 for medium, 35 for light.
- **Stability**: the maximum load (lb) when a specimen at 140°F is loaded on its side. **Flow**: the deformation at that load (0.01 in units).
- Plot unit weight, stability, flow, VTM, VMA and VFA against binder content; pick the binder content at 4% air voids and confirm the others meet the criteria.

**Superpave method** (current standard in most states):

- Specimens compacted in a **gyratory compactor**, which kneads the mix like rollers and traffic do. The number of gyrations depends on the traffic level.
- Three points are checked: \(N_{initial}\) (\(\%G_{mm} \le 89\%\), so the mix is not too tender), \(N_{design}\) (**96% of \(G_{mm}\), that is 4% air voids**), and \(N_{max}\) (\(\le 98\%\), so it will not over-densify under traffic).
- Minimum VMA depends on the nominal maximum aggregate size: about **13% for 19 mm, 14% for 12.5 mm and 15% for 9.5 mm**. VFA is typically 65–75% for heavy traffic. The dust-to-binder ratio is limited to about 0.6–1.2.

**Why these targets:** too few air voids (under about 3%) leads to bleeding and rutting; too many (over about 5%) lets water and air in, causing stripping, aging and cracking. Too little VMA leaves no room for enough binder, so the mix is dry and not durable.

## Check yourself

**1.** A coarse aggregate weighs 1,500 g oven-dry, 1,522 g SSD and 950 g submerged. Find its bulk (oven-dry) specific gravity and absorption.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(G_{sb} = 1{,}500/(1{,}522 - 950) = 1{,}500/572 = 2.622\).

Absorption \(= (1{,}522 - 1{,}500)/1{,}500 = 1.47\%\).
</details>

**2.** A compacted asphalt specimen has \(G_{mb} = 2.400\). The mix has \(G_{mm} = 2.500\), \(P_b = 5.5\%\) and \(G_{sb} = 2.680\). Find VTM, VMA and VFA.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(VTM = 100(2.500 - 2.400)/2.500 = 4.0\%\).

\(VMA = 100 - 2.400(94.5)/2.680 = 15.4\%\).

\(VFA = 100(15.4 - 4.0)/15.4 = 74\%\).
</details>

**3.** A load of wet sand weighs 1,000 lb. Its moisture content is 6% and its absorption is 1%. How much free water does it add to the mix?

<details class="check" markdown="1">
<summary>Show answer</summary>

Dry weight \(= 1{,}000/1.06 = 943\) lb. Free water \(= 943(0.06 - 0.01) = 47\) lb.

Divide the wet weight by (1 + MC) first: MC and absorption are fractions of the **dry** weight.
</details>

## Key points of Part 2

- SSD is the reference state. ABS and MC are percents of the **oven-dry** mass; free moisture = MC − ABS.
- \(G_{sb} = A/(B - C)\), \(G_{SSD} = B/(B - C)\), \(G_{sa} = A/(A - C)\), and \(G_{sb} < G_{SSD} < G_{sa}\).
- Fineness modulus = sum of cumulative percents retained on No. 100 through 3/8 in, ÷ 100 (pan excluded); higher FM means coarser sand.
- Voids in rodded aggregate \(= (G_{sb}\gamma_w - \gamma_{rodded})/(G_{sb}\gamma_w)\).
- PG HH−LL: high pavement temperature for rutting, low temperature for thermal cracking, both in °C.
- \(VTM = 100(G_{mm} - G_{mb})/G_{mm}\), \(VMA = 100 - G_{mb}P_s/G_{sb}\), \(VFA = 100(VMA - VTM)/VMA\).
- Marshall and Superpave both choose the binder content at **4% air voids**, then check VMA, VFA and the other criteria.
