---
{"slug": "geotechnical-2-tests-effective-stress", "domain": "GEO", "part": 2,
 "title": "Lab and Field Tests, and Effective Stress",
 "summary": "Compaction (Proctor) and field density tests, permeability by constant- and falling-head tests, Darcy's law and flow nets, SPT and CPT, then effective stress profiles, capillarity, upward seepage and the quick condition.",
 "sort_order": 12, "reading_minutes": 22,
 "videos": [
            {"title": "FE Exam Geotechnical - Relative Compaction (Sand Cone Test)", "url": "https://www.youtube.com/watch?v=ReRxtL9o6R4", "minutes": 10},
            {"title": "FE Exam Geotechnical - Total, Effective and Pore Pressure", "url": "https://www.youtube.com/watch?v=KG3vd6SNvLk", "minutes": 6}],
 "quiz": {"name": "Geotechnical Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on geotechnical engineering, about 3 minutes each"}}
---
This part covers the tests you are expected to recognize and reduce on the FE exam, then the single most important idea in soil mechanics: **effective stress**. Everything after this part (consolidation, shear strength, earth pressure, bearing capacity) is written in terms of effective stress, so make sure the stress profile below is second nature.

## 2.1 Compaction: the Proctor test

Compaction densifies soil by removing air. In the **Proctor test** a soil is compacted in a mold at several water contents, and the dry unit weight of each specimen is plotted against its water content:

- **Standard Proctor** (ASTM D698): 5.5 lb hammer, 12 in drop, 3 layers, 25 blows per layer.
- **Modified Proctor** (ASTM D1557): 10 lb hammer, 18 in drop, 5 layers, 25 blows per layer, about 4.5 times the energy. It gives a **higher** γd,max at a **lower** optimum water content.

![Compaction curve rising to γd,max = 110.8 pcf at an optimum water content of 14%, then falling. The zero-air-voids line lies above it everywhere, and a horizontal line marks 95% of the maximum.](/static/figures/geo/les-test-proctor.svg)

The peak gives the **maximum dry unit weight** γd,max and the **optimum water content** w_opt. Dry of optimum, water lubricates the grains and helps compaction; wet of optimum, water takes up space the grains could fill.

The **zero-air-voids (ZAV) line** is the dry unit weight at 100% saturation:

\[\gamma_{zav} = \frac{G_s\gamma_w}{1 + wG_s}\]

No compaction point can lie above it. At w = 14% and Gs = 2.70, \(\gamma_{zav} = 2.70(62.4)/(1 + 0.14 \times 2.70) = 122.3\) lb/ft³, well above the curve. A test point above the ZAV line means a lab error (often a wrong Gs).

Field compaction is specified as **relative compaction**:

\[RC = \frac{\gamma_{d,field}}{\gamma_{d,max}} \times 100\%\]

typically at least 90–95% of the standard or modified Proctor maximum, within a range of water contents around optimum.

## 2.2 Field density tests

To check the specification, the contractor measures the in-place dry unit weight:

- **Sand cone** (ASTM D1556): dig a hole, weigh the soil removed, and find the hole's volume from the mass of calibrated sand that fills it. Measure the water content of the removed soil.
- **Nuclear gauge** (ASTM D6938): measures density and water content quickly from gamma-ray and neutron counts. It is fast but needs calibration and a licensed operator.
- Rubber balloon and drive cylinder methods follow the same idea as the sand cone.

> **Example 2.1: Sand cone.** Soil removed from a test hole weighs 4.10 lb and has a water content of 12%. The sand cone shows the hole's volume is 0.0340 ft³. The lab γd,max is 110.8 lb/ft³. Find the relative compaction.
>
> \[\gamma = \frac{4.10}{0.0340} = 120.6\ \text{lb/ft}^3, \qquad \gamma_d = \frac{120.6}{1.12} = 107.7\ \text{lb/ft}^3\]
>
> \[RC = \frac{107.7}{110.8} = 97.2\% \quad \text{(meets a 95\% specification)}\]

## 2.3 Permeability and Darcy's law

Water flows through soil from high total head to low. **Darcy's law**:

\[v = ki, \qquad q = kiA, \qquad i = \frac{\Delta h}{L}\]

where k is the hydraulic conductivity (coefficient of permeability), i the hydraulic gradient and A the **total** cross-sectional area. The water actually moves through the pores only, so the **seepage velocity** is faster:

\[v_s = \frac{v}{n}\]

> **Example 2.2.** With k = 0.01 cm/s, i = 0.2 and n = 0.35: \(v = 0.01(0.2) = 0.002\) cm/s, and \(v_s = 0.002/0.35 = 0.0057\) cm/s.

Typical k values span many orders of magnitude: clean gravel above 1 cm/s, clean sand about \(10^{-3}\) to 1 cm/s, silt about \(10^{-6}\) to \(10^{-3}\) cm/s, and clay below \(10^{-7}\) cm/s.

**Constant-head test** (for sands and gravels): hold the head difference h across a sample of length L and area A, and collect a volume Q in time t:

\[k = \frac{QL}{Aht}\]

> **Example 2.3.** A 10 cm diameter sample (A = 78.54 cm²) is 30 cm long. Under a constant head of 50 cm, 360 cm³ flows through in 300 s.
>
> \[k = \frac{QL}{Aht} = \frac{360(30)}{78.54(50)(300)} = 9.17 \times 10^{-3}\ \text{cm/s}\]

**Falling-head test** (for silts and fine sands): water in a standpipe of area a falls from \(h_1\) to \(h_2\) in time t:

![Falling-head permeameter: a standpipe of area a above a soil sample of area A and length L; the water level falls from h₁ to h₂, both measured above the outlet water level.](/static/figures/geo/les-test-falling.svg)

\[k = \frac{aL}{At}\ln\frac{h_1}{h_2}\]

> **Example 2.4.** a = 0.5 cm², A = 78.54 cm², L = 15 cm. The head falls from 100 cm to 60 cm in 420 s.
>
> \[k = \frac{0.5(15)}{78.54(420)}\ln\frac{100}{60} = 1.16 \times 10^{-4}\ \text{cm/s}\]

Use the natural log, and measure both heads from the same datum (the outlet water level).

## 2.4 Flow nets

For two-dimensional seepage under a dam or around a sheet pile, a **flow net** of flow lines and equipotential lines forming curvilinear squares gives the seepage rate per unit width:

\[q = kH\frac{N_f}{N_d}\]

where H is the total head loss, \(N_f\) the number of flow channels and \(N_d\) the number of equipotential drops. The head lost across each drop is \(H/N_d\), which gives the pore pressure at any point.

> **Example 2.5.** Under a dam with k = 5 × 10⁻⁶ m/s, H = 6 m, \(N_f = 4\) and \(N_d = 12\):
>
> \[q = 5 \times 10^{-6}(6)\frac{4}{12} = 1.0 \times 10^{-5}\ \text{m}^3\text{/s per m} = 0.86\ \text{m}^3\text{/day per meter of dam}\]

## 2.5 Field tests: SPT, CPT and vane shear

**Standard penetration test (SPT, ASTM D1586).** A 140 lb hammer falling 30 in drives a split-spoon sampler 18 in. The blow counts for the last two 6 in increments add to the **N-value**. Because hammers deliver different energies, N is corrected to 60% energy:

\[N_{60} = N\frac{E_R}{60}\]

times small correction factors for borehole diameter, sampler and rod length when given. In sands N is also normalized to an effective overburden of one atmosphere:

\[(N_1)_{60} = C_N N_{60}, \qquad C_N = \sqrt{\frac{p_a}{\sigma'_v}} \le 2\]

> **Example 2.6.** N = 18 with a hammer of 75% energy ratio at a depth where \(\sigma'_v = 80\) kPa: \(N_{60} = 18(75/60) = 22.5\), \(C_N = \sqrt{100/80} = 1.12\), and \((N_1)_{60} = 25\). The SPT corrections are not in the Handbook (know them), so use any factors the problem gives.

N-values correlate with relative density and friction angle in sands and, roughly, with consistency in clays (N < 2 very soft, N > 30 hard).

**Cone penetration test (CPT).** A cone is pushed at a steady rate, recording tip resistance \(q_c\) and sleeve friction \(f_s\). The friction ratio \(f_s/q_c\) indicates soil type (high in clays, low in sands). It gives a continuous profile but no sample.

**Vane shear test.** A four-bladed vane is pushed into soft clay and rotated; the torque at failure gives the **undrained shear strength** \(s_u\) of soft, sensitive clays.

## 2.6 Effective stress

At any depth the **total vertical stress** is the weight of everything above:

\[\sigma = \sum \gamma_i H_i\]

Part of it is carried by the pore water as pore pressure, \(u = \gamma_w h_w\), where \(h_w\) is the depth below the water table (for still water). The rest, carried grain to grain, is the **effective stress**:

\[\sigma' = \sigma - u\]

Effective stress controls strength and compressibility. Use moist γ above the water table and γsat below it; equivalently, below the water table \(\sigma'\) increases at the buoyant rate \(\gamma' = \gamma_{sat} - \gamma_w\).

> **Example 2.7: A stress profile.** Sand (γ = 17.0 kN/m³) from 0 to 3 m, the water table at 3 m, sand (γsat = 19.5 kN/m³) from 3 to 7 m, and clay (γsat = 18.0 kN/m³) from 7 to 12 m.
>
> | Depth (m) | σ (kPa) | u (kPa) | σ′ (kPa) |
> |---|---|---|---|
> | 0 | 0 | 0 | 0 |
> | 3 | 17.0(3) = 51.0 | 0 | 51.0 |
> | 7 | 51.0 + 19.5(4) = 129.0 | 9.81(4) = 39.2 | 89.8 |
> | 12 | 129.0 + 18.0(5) = 219.0 | 9.81(9) = 88.3 | 130.7 |
>
> Check at 12 m with buoyant weights: \(51.0 + (19.5 - 9.81)(4) + (18.0 - 9.81)(5) = 130.7\) kPa. ✓

![Soil profile with the water table at 3 m and diagrams of σ, u and σ′ with depth: σ reaches 219 kPa at 12 m, u starts at the water table and reaches 88 kPa, and σ′ reaches 131 kPa, with a kink at the water table.](/static/figures/geo/les-eff-profile.svg)

**Effects to recognize:**

- **Lowering the water table** removes pore pressure and increases σ′, which can cause settlement of clay layers.
- **Raising it** reduces σ′ (and strength).
- **Capillary rise:** in the capillary zone just above the water table the soil may be saturated with *negative* pore pressure, \(u = -\gamma_w h\), which **increases** σ′. Use γsat in that zone for the total stress.
- A surface load q spread over a wide area adds q to σ (and, once drained, to σ′) at every depth.

## 2.7 Seepage forces and the quick condition

When water flows **downward**, the seepage force pushes the grains together and σ′ increases. When it flows **upward**, σ′ decreases:

\[\sigma' = \gamma' z - i\gamma_w z \quad \text{(upward flow)}\]

When \(i\gamma_w\) reaches \(\gamma'\), the effective stress drops to zero, sand loses all its strength and "boils": the **quick condition**. The critical hydraulic gradient is

\[i_{cr} = \frac{\gamma'}{\gamma_w} = \frac{G_s - 1}{1 + e}\]

which is about 1 for most soils. The factor of safety against heave (boiling) at the toe of a cofferdam or sheet pile is

\[FS = \frac{i_{cr}}{i_{exit}}\]

> **Example 2.8.** Inside a cofferdam, water flows upward through 3.0 m of sand (Gs = 2.65, e = 0.60) with a head loss of 2.0 m.
>
> \[i_{cr} = \frac{2.65 - 1}{1 + 0.60} = 1.03, \qquad i = \frac{2.0}{3.0} = 0.667, \qquad FS = \frac{1.03}{0.667} = 1.55\]
>
> At the bottom of the sand, \(\sigma' = 3.0(10.12) - 0.667(9.81)(3.0) = 30.3 - 19.6 = 10.7\) kPa, much less than the 30.3 kPa it would be without seepage.

## Check yourself

**1.** In a falling-head test, a = 1.0 cm², A = 50 cm² and L = 10 cm. The head falls from 80 cm to 40 cm in 600 s. What is k?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(k = \dfrac{aL}{At}\ln\dfrac{h_1}{h_2} = \dfrac{1.0(10)}{50(600)}\ln 2 = \) **2.31 × 10⁻⁴ cm/s**.
</details>

**2.** The water table is 2 m below the ground. The soil weighs 18 kN/m³ above it and 20 kN/m³ (saturated) below it. What is the effective vertical stress at a depth of 6 m?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\sigma = 18(2) + 20(4) = 116\) kPa; \(u = 9.81(4) = 39.2\) kPa; \(\sigma' = 116 - 39.2 = \) **76.8 kPa**.
</details>

**3.** A fill specification requires 95% relative compaction. The lab γd,max is 19.0 kN/m³ and a field test gives γd = 17.8 kN/m³. Does the fill pass?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(RC = 17.8/19.0 = 93.7\%\), less than 95%, so **it fails**. The fill needs more compaction (or a water content closer to optimum).
</details>

## Key points of Part 2

- Proctor: γd,max at w_opt. Modified Proctor gives a higher γd,max at a lower w_opt. \(\gamma_{zav} = G_s\gamma_w/(1 + wG_s)\) bounds the curve.
- Relative compaction \(RC = \gamma_{d,field}/\gamma_{d,max}\); the sand cone gives the field γ, and dividing by 1 + w gives γd.
- Darcy: \(q = kiA\); seepage velocity \(v_s = v/n\).
- Constant head: \(k = QL/(Aht)\). Falling head: \(k = (aL/At)\ln(h_1/h_2)\).
- Flow net: \(q = kHN_f/N_d\) per unit width.
- SPT: \(N_{60} = N E_R/60\); \((N_1)_{60} = C_N N_{60}\). CPT gives \(q_c\) and \(f_s\); the vane gives \(s_u\) of soft clay.
- \(\sigma' = \sigma - u\). Use γ above the water table, γsat below it, and \(u = \gamma_w h_w\).
- Upward seepage reduces σ′. \(i_{cr} = (G_s - 1)/(1 + e) \approx 1\); \(FS_{heave} = i_{cr}/i\).

Next: [Part 3, Stress distribution and consolidation](/subjects/geotechnical-3-consolidation/).
