---
{"slug": "water-resources-6-water-quality-treatment", "domain": "WRE", "part": 6,
 "title": "Water Quality and Treatment",
 "summary": "Mixing at outfalls, BOD and the oxygen sag curve, hardness, the water treatment train (flocculation, sedimentation, filtration, disinfection), and activated-sludge wastewater treatment. Ends with an equation summary and exam strategy.",
 "sort_order": 10, "reading_minutes": 25,
 "videos": [
            {"title": "FE review: water quality and dissolved oxygen", "url": "https://www.youtube.com/watch?v=t4iVOVI4FwU", "minutes": 20},
            {"title": "FE review: BOD testing", "url": "https://www.youtube.com/watch?v=HEjcHESqYkM", "minutes": 12}],
 "quiz": {"name": "Water Resources quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on water resources and environmental engineering, about 3 minutes each"}}
---
The last part turns from quantity to **quality**: what happens when wastewater enters a river, and how water and wastewater are treated. Almost every calculation here is a **mass balance** or a **loading rate** (a flow divided by an area or a volume).

Two federal laws frame the field. The **Safe Drinking Water Act** sets **maximum contaminant levels (MCLs)** for drinking water (for example, nitrate 10 mg/L as N, and turbidity limits for filtered water). The **Clean Water Act** regulates discharges to surface waters through NPDES permits, which set effluent limits for BOD, suspended solids, and other pollutants.

## 6.1 Mixing: the mass balance

When a wastewater or tributary joins a river and mixes completely, mass is conserved:

\[C_{mix} = \frac{Q_1 C_1 + Q_2 C_2}{Q_1 + Q_2}\]

The same weighted average works for **temperature** (heat balance with equal heat capacity) and for any conservative substance. Units of Q just have to match each other.

> **Example 6.1.** A treatment plant discharges 0.5 m³/s with BOD 40 mg/L at 25°C into a river carrying 5 m³/s with BOD 2 mg/L at 15°C. Find the BOD and temperature just downstream.
>
> \(BOD = \dfrac{0.5(40) + 5(2)}{5.5} = 5.45\ \text{mg/L}\). \(T = \dfrac{0.5(25) + 5(15)}{5.5} = 15.9°\text{C}\).

## 6.2 Biochemical oxygen demand (BOD)

BOD is the oxygen that microorganisms use to decompose the organic matter in water. It is exerted gradually, following first-order kinetics:

\[BOD_t = L_0\left(1 - e^{-kt}\right)\]

\(L_0\) is the **ultimate** BOD (the total oxygen demand), \(BOD_t\) is what's been exerted after \(t\) days, and \(k\) is the rate constant (base e, per day). The standard lab test reports \(BOD_5\) at 20°C.

The rate constant rises with temperature:

\[k_T = k_{20}\,\theta^{\,T - 20}\]

The *FE Reference Handbook* (Environmental Engineering › Fate and Transport › Microbial Kinetics, Temperature Corrections) gives \(\theta = 1.135\) for BOD between 4°C and 20°C and \(\theta = 1.056\) between 21°C and 30°C. Many textbooks use a single \(\theta \approx 1.047\). If a problem states θ, use the value given.

> **Example 6.2.** A wastewater has \(BOD_5 = 200\) mg/L with k = 0.23/day at 20°C. Find the ultimate BOD and the rate constant at 15°C.
>
> \(L_0 = \dfrac{200}{1 - e^{-0.23(5)}} = \dfrac{200}{0.683} = 293\ \text{mg/L}\).
>
> With the handbook's θ for 4–20°C: \(k_{15} = 0.23(1.135)^{-5} = 0.122/\text{day}\). Colder water, slower decay. (With θ = 1.047 you'd get 0.183/day.)

<div class="watch" markdown="1">
**Watch out:** some references give \(k\) as a **base-10** constant (\(BOD_t = L_0(1 - 10^{-Kt})\)), with \(k = 2.303K\). If a problem's numbers look odd, check which base it uses.
</div>

**Check yourself 6.1.** A sample's ultimate BOD is 250 mg/L and k = 0.20/day. What is its 5-day BOD?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(BOD_5 = 250(1 - e^{-1.0}) = 250(0.632) = 158\ \text{mg/L}\).
</details>

## 6.3 Dissolved oxygen and the oxygen sag

Water holds only a little oxygen: about 9.1 mg/L at saturation at 20°C, less in warmer water. The **deficit** is \(D = DO_{sat} - DO\). Below an outfall, two processes compete:

* **Deoxygenation** by BOD decay (rate constant \(k_d\)) uses oxygen.
* **Reaeration** from the atmosphere (rate constant \(k_r\)) restores it, faster when the deficit is larger.

The result is the **Streeter–Phelps oxygen sag curve**: DO drops, reaches a minimum at the **critical time** \(t_c\), then recovers.

![Dissolved oxygen sag curve](/static/figures/wre/les-do-sag.svg)

\[D_t = \frac{k_d L_0}{k_r - k_d}\left(e^{-k_d t} - e^{-k_r t}\right) + D_0 e^{-k_r t}\]

\[t_c = \frac{1}{k_r - k_d}\ln\left[\frac{k_r}{k_d}\left(1 - \frac{D_0(k_r - k_d)}{k_d L_0}\right)\right] \qquad D_c = \frac{k_d}{k_r}L_0\,e^{-k_d t_c}\]

\(L_0\) and \(D_0\) are the ultimate BOD and deficit **just below the outfall, after mixing**. Distance downstream is time × river velocity.

> **Example 6.3.** Just below an outfall, the mixed river has \(L_0 = 10\) mg/L and DO 1.5 mg/L below saturation (9.1 mg/L). Take \(k_d = 0.30\)/day, \(k_r = 0.70\)/day, and a velocity of 0.2 m/s. Find the minimum DO and where it occurs.
>
> \(t_c = \dfrac{1}{0.40}\ln\left[\dfrac{0.70}{0.30}\left(1 - \dfrac{1.5(0.40)}{0.30(10)}\right)\right] = 2.5\ln(1.867) = 1.56\ \text{days}\).
>
> \(D_c = \dfrac{0.30}{0.70}(10)e^{-0.30(1.56)} = 2.68\ \text{mg/L}\), so the minimum DO \(= 9.1 - 2.68 = 6.42\ \text{mg/L}\).
>
> Location: \(1.56\ \text{d} \times 86{,}400\ \text{s/d} \times 0.2\ \text{m/s} = 27\ \text{km}\) downstream.

Most fish need at least about 5 mg/L, so this river is fine. Raising \(L_0\) (more BOD) or the temperature (faster \(k_d\), lower saturation) deepens the sag.

## 6.4 Hardness

Hardness is caused by multivalent cations, mainly **calcium and magnesium**. It is reported as **mg/L as CaCO₃**. Convert each ion by multiplying by the ratio of equivalent weights:

\[\text{mg/L as CaCO}_3 = (\text{mg/L of ion}) \times \frac{50}{\text{equivalent weight of ion}}\]

Equivalent weight = molecular weight / charge: Ca²⁺ 40.08/2 = 20.04, Mg²⁺ 24.31/2 = 12.15, CaCO₃ 100/2 = 50.

> **Example 6.4.** A groundwater has 60 mg/L Ca²⁺ and 18 mg/L Mg²⁺. Find the total hardness.
>
> Ca: \(60(50/20.04) = 149.7\). Mg: \(18(50/12.15) = 74.1\). Total \(= 224\ \text{mg/L as CaCO}_3\).
>
> On the usual scale (soft < 75, moderately hard 75–150, hard 150–300, very hard > 300), this water is **hard**.

Hardness equal to the alkalinity (up to the total hardness) is **carbonate** hardness, removable by lime softening. The rest is noncarbonate hardness.

## 6.5 The water treatment train

![Conventional surface-water treatment](/static/figures/wre/les-treatment-train.svg)

**Coagulation and flocculation.** A coagulant (alum or ferric chloride) neutralizes the charge on fine particles in a rapid mix. Gentle stirring then grows them into settleable floc. Mixing intensity is the **velocity gradient**:

\[G = \sqrt{\frac{P}{\mu V}}\]

\(P\) is the power input (W), \(\mu\) the dynamic viscosity (Pa·s), and \(V\) the basin volume (m³). Flocculators use G of about 20–80 s⁻¹ and \(Gt\) of about \(10^4\)–\(10^5\).

> **Example 6.5.** A 100-m³ flocculation basin receives 500 W of mixing power. Water is at 20°C (\(\mu = 0.001\) Pa·s), and the detention time is 30 min. Find G and Gt.
>
> \(G = \sqrt{500/(0.001 \times 100)} = 70.7\ \text{s}^{-1}\), and \(Gt = 70.7(1{,}800) = 1.27 \times 10^5\).

**Sedimentation.** An ideal settling basin removes every particle whose settling velocity is at least the **overflow rate** (surface loading rate):

\[v_0 = \frac{Q}{A_{surface}}\]

Remarkably, depth doesn't appear: a particle with \(v_s < v_0\) is removed in the fraction \(v_s/v_0\). Settling velocities of small discrete particles follow **Stokes' law**:

\[v_s = \frac{g\,(\rho_p - \rho_w)\,d^2}{18\,\mu}\]

The **detention time** is \(t = V/Q\).

> **Example 6.6.** A plant treats 10,000 m³/day with an overflow rate of 30 m³/m²·day and a basin depth of 3.5 m. Find the surface area and detention time. Will sand particles (SG 2.65) of 0.05 mm settle out?
>
> \(A = 10{,}000/30 = 333\ \text{m}^2\). \(V = 333(3.5) = 1{,}167\ \text{m}^3\), so \(t = 1{,}167/10{,}000 = 0.117\ \text{day} = 2.8\ \text{h}\).
>
> \(v_s = \dfrac{9.81(2{,}650 - 1{,}000)(5 \times 10^{-5})^2}{18(0.001)} = 2.25 \times 10^{-3}\ \text{m/s} = 194\ \text{m/day}\).
>
> 194 > 30, so they are **completely removed**. A 0.01-mm particle settles at only 7.8 m/day, so just \(7.8/30 = 26\%\) of those are removed.

**Filtration.** Rapid sand or dual-media filters remove the remaining floc. The design parameter is again a **loading rate**: Q divided by the filter area, typically about 5–15 m/h (2–6 gpm/ft²).

**Disinfection.** Chlorine, chloramine, ozone, or UV inactivate pathogens. Credit is based on **CT**: the disinfectant residual \(C\) (mg/L) times the contact time \(t\) (min), with the required CT set by regulation for the target organism, temperature, and pH.

**Check yourself 6.2.** Two filters, each 5 m × 8 m, treat 10,000 m³/day. What is the filtration rate?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(10{,}000/80 = 125\ \text{m/day} = 5.2\ \text{m/h}\).
</details>

**Check yourself 6.3.** The required CT is 60 mg·min/L, and the chlorine residual is 1.5 mg/L. What contact time is needed?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(t = 60/1.5 = 40\ \text{min}\).
</details>

## 6.6 Wastewater treatment

* **Preliminary and primary** treatment (screens, grit removal, primary clarifiers) settle out solids, removing about 50–70% of suspended solids and 25–40% of BOD.
* **Secondary** (biological) treatment uses microorganisms to consume the dissolved BOD. The most common process is **activated sludge**: an aeration tank followed by a secondary clarifier, with settled sludge returned to the tank and the excess wasted.

Activated-sludge design parameters (\(V\) = aeration tank volume, \(X\) = mixed-liquor suspended solids, \(S_0\) = influent BOD):

| Parameter | Formula | Typical (conventional) |
|---|---|---|
| Hydraulic retention time | \(\theta = V/Q\) | 4–8 h |
| Food-to-microorganism ratio | \(F/M = QS_0/(VX)\) | 0.2–0.4 /day |
| Solids retention time (sludge age) | \(\theta_c = VX/(\text{solids wasted per day})\) | 5–15 days |
| Removal efficiency | \(E = (S_0 - S)/S_0\) | 85–95% |

The SRT, not the HRT, controls the biology: a longer sludge age means more complete treatment and less excess sludge, but a bigger tank.

> **Example 6.7.** An aeration tank of 5,000 m³ treats 20,000 m³/day with an influent BOD of 200 mg/L, MLSS of 2,500 mg/L, and an effluent BOD of 15 mg/L. Find θ, F/M, and the BOD removal efficiency.
>
> \(\theta = 5{,}000/20{,}000 = 0.25\ \text{day} = 6\ \text{h}\).
>
> \(F/M = \dfrac{20{,}000(200)}{5{,}000(2{,}500)} = 0.32/\text{day}\) (the concentration units cancel).
>
> \(E = (200 - 15)/200 = 92.5\%\).

**Check yourself 6.4.** For the same tank, 100 m³/day of return sludge at 10,000 mg/L is wasted. Neglecting solids in the effluent, what is the SRT?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\theta_c = \dfrac{VX}{Q_w X_w} = \dfrac{5{,}000(2{,}500)}{100(10{,}000)} = 12.5\ \text{days}\).
</details>

## Module summary: the equations to find in the Handbook

Rows marked "(not in the handbook; know it)" aren't in the *FE Reference Handbook* 10.6.

| Topic | Equation |
|---|---|
| Rational Method | \(Q = CiA\) (USCS: cfs from in./hr and acres; the handbook gives only this form). SI: \(Q = CiA/360\) (not in the handbook; know it) |
| SCS runoff | \(Q = (P - 0.2S)^2/(P + 0.8S)\), \(S = 1000/CN - 10\) (in.) |
| Manning | \(V = (k/n)R^{2/3}S^{1/2}\), \(k = 1.0\) SI or 1.49 USCS. \(R = A/P\) |
| Specific energy, critical flow | \(E = y + V^2/2g\), \(Fr = V/\sqrt{gD}\), rectangular \(y_c = (q^2/g)^{1/3}\) |
| Hydraulic jump | \(y_2/y_1 = \tfrac12\left(-1 + \sqrt{1 + 8Fr_1^2}\right)\) |
| Weirs and spillways | \(Q = CLH^{3/2}\); the handbook's Weir Formulas give C = 3.33 USCS or 1.84 SI (rectangular) and \(Q = CH^{5/2}\) with C = 2.54 or 1.40 (90° V-notch) |
| Pumps | \(P = \gamma Q h/\eta\). Operating point = pump curve ∩ system curve |
| Storm sewers | \(Q_{full} = (k/n)D^{8/3}S^{1/2}\), \(k = 0.312\) SI or 0.463 USCS (Manning's equation with \(R = D/4\); the handbook gives only Manning) |
| Flood risk | \(R = 1 - (1 - 1/T)^n\) (not in the handbook; know it) |
| Darcy | \(Q = KiA\), \(v_s = Ki/n_e\), \(T = Kb\) |
| Wells (Thiem) | confined \(Q = 2\pi T(h_2 - h_1)/\ln(r_2/r_1)\); unconfined \(Q = \pi K(h_2^2 - h_1^2)/\ln(r_2/r_1)\) |
| Flow nets | \(q = KH N_f/N_d\) (not in the handbook; know it) |
| Mixing | \(C = \sum QC/\sum Q\) (not in the handbook; know it) |
| BOD | \(BOD_t = L_0(1 - e^{-kt})\), \(k_T = k_{20}\theta^{T-20}\), θ = 1.135 (4–20°C) or 1.056 (21–30°C) |
| Oxygen sag | \(t_c\) and \(D_c\) (Streeter–Phelps, above) |
| Treatment | \(G = \sqrt{P/\mu V}\), \(v_0 = Q/A\), Stokes' law, \(\theta = V/Q\), \(F/M = QS_0/VX\) |

## Exam strategy for Water Resources

1. **Identify the topic first.** Water Resources is broad: decide whether a problem is hydrology, open channel, pipes, groundwater, or treatment, then go straight to that Handbook section.
2. **Watch the constants that change with units:** Manning's 1.0 vs. 1.49, the storm sewer's 0.312 vs. 0.463, the Rational Method's 1/360 in SI, and weir C values. Wrong answer choices are built from these.
3. **Keep time units consistent.** K in m/day with Q in m³/s, or k per day with t in hours, are the most common slips in groundwater and BOD problems.
4. **Treatment problems are mostly division.** Overflow rate, filtration rate, detention time, and F/M are flows over areas or volumes. Write the units down, and the formula usually falls out.
5. **Pace yourself at about 3 minutes per question.** Flag long problems such as Streeter–Phelps, and come back to them after collecting the quick points.

You've finished the module. **Take the 25-question quiz**: it takes 75 minutes, about the pace of the real exam. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
