---
{"slug": "water-resources-1-hydrology", "domain": "WRE", "part": 1,
 "title": "Hydrology: Rainfall and Runoff",
 "summary": "The six-part Water Resources module: hydrology, open-channel flow, pumps and distribution, stormwater, groundwater, and water treatment. Part 1 covers the water budget, rainfall averaging, return periods and IDF curves, infiltration, the Rational Method, SCS curve numbers, and unit hydrographs.",
 "sort_order": 10, "reading_minutes": 25,
 "videos": [
            {"title": "FE problem: Rational Method peak runoff", "url": "https://www.youtube.com/watch?v=tu9ZaqiAiss", "minutes": 5},
            {"title": "FE problem: runoff depth from the SCS curve number", "url": "https://www.youtube.com/watch?v=iMQBmiakjrk", "minutes": 4},
            {"title": "FE water resources review session (whole module, optional)", "url": "https://www.youtube.com/watch?v=-M2hNo1RC98", "minutes": 116}],
 "quiz": {"name": "Water Resources quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on water resources and environmental engineering, about 3 minutes each"}}
---
Water Resources and Environmental Engineering is worth about **10–15 questions** on the FE Civil exam, more than almost any other subject. It builds directly on Fluid Mechanics: Manning's equation, pump power, and pipe losses all reuse the energy equation you already know.

This module has **six parts**, each about 20–25 minutes, followed by a 25-question quiz:

1. **Hydrology: rainfall and runoff** (this part)
2. Open-channel flow
3. Pumps and water distribution
4. Stormwater, culverts, and flood control
5. Groundwater and wells
6. Water quality and treatment

> **How to study.** Keep the *FE Reference Handbook* open to the Civil Engineering chapter (Hydrology/Water Resources) and the Environmental Engineering chapter, and find every equation in it as you go. Try each **Check yourself** problem before opening the answer.

## 1.1 The hydrologic cycle and the water budget

Water evaporates, falls as precipitation, soaks in (infiltration), runs off over land into streams, and returns to the sea or atmosphere. For any area over any period, mass is conserved:

\[P - R - G - E - T = \Delta S\]

\(P\) is precipitation, \(R\) surface runoff, \(G\) groundwater outflow, \(E\) evaporation, \(T\) transpiration (often combined as evapotranspiration, ET), and \(\Delta S\) the change in storage. Over a long period (a year or more), \(\Delta S \approx 0\).

Hydrologists often express every term as a **depth** over the watershed (mm or in.). To turn a depth into a volume, multiply by the area.

> **Example 1.1.** A 50-km² watershed receives 900 mm of precipitation a year and loses 550 mm to evapotranspiration. Groundwater outflow and storage change are negligible. Find the annual runoff volume and the average streamflow.
>
> Runoff depth: \(900 - 550 = 350\ \text{mm} = 0.35\ \text{m}\).
>
> Volume: \(0.35(50 \times 10^6\ \text{m}^2) = 17.5 \times 10^6\ \text{m}^3\).
>
> Average flow: \(17.5 \times 10^6/(365 \times 86{,}400\ \text{s}) = 0.555\ \text{m}^3/\text{s}\).

## 1.2 Average rainfall over an area

Rain gauges measure points, but runoff depends on the average depth over the whole watershed.

* **Arithmetic mean:** average the gauges. Fine for flat terrain with evenly spaced gauges.
* **Thiessen polygons:** draw perpendicular bisectors between neighboring gauges. Each gauge "owns" the area closest to it, and the average is weighted by those areas: \(\bar P = \sum P_i A_i / \sum A_i\).
* **Isohyetal method:** draw contours of equal rainfall and weight each band's average depth by its area. It's the most accurate, and it requires judgment.

> **Example 1.2.** Three gauges record 40, 55, and 70 mm. Their Thiessen polygons cover 20, 30, and 50 km² of the watershed. Find the average rainfall both ways.
>
> Arithmetic: \((40 + 55 + 70)/3 = 55.0\ \text{mm}\).
>
> Thiessen: \([40(20) + 55(30) + 70(50)]/100 = 59.5\ \text{mm}\). The wettest gauge covers half the area, so the weighted average is higher.

## 1.3 Return period and risk

A storm (or flood) with a **return period** \(T\) years has a probability \(1/T\) of being equaled or exceeded in **any one year**. A "100-year storm" is a storm with a 1% annual chance. It is not one that comes once a century on schedule.

The chance that it happens **at least once** in \(n\) years is

\[P = 1 - \left(1 - \frac{1}{T}\right)^n\]

> **Example 1.3.** What is the chance that a 100-year flood occurs at least once during a 30-year mortgage?
>
> \(P = 1 - (0.99)^{30} = 1 - 0.740 = 0.260\), or about **26%**.

<div class="watch" markdown="1">
**Watch out:** don't multiply \(n/T\) (30/100 = 30% here). That overestimates the risk, and for \(n \ge T\) it gives nonsense above 100%. Always use \(1 - (1 - 1/T)^n\).
</div>

**Check yourself 1.1.** A culvert is designed for the 25-year storm. What is the chance that its design storm is exceeded at least once in 10 years?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(P = 1 - (1 - 0.04)^{10} = 1 - 0.665 = 0.335\), about **34%**.
</details>

## 1.4 Intensity–duration–frequency (IDF) curves

Short storms are intense; long storms are gentler on average. An **IDF curve** gives the average rainfall intensity \(i\) for a storm of a given **duration** and **return period** at a location.

![IDF curves](/static/figures/wre/les-idf-curves.svg)

To read one: choose the curve for your design return period, enter with the duration on the horizontal axis, and read the intensity. For the Rational Method (Section 1.6), the duration is the **time of concentration**, \(t_c\). In the figure, a 30-minute, 25-year storm averages about 2.3 in./h.

A **hyetograph** is a different plot: rainfall intensity (or depth) versus time for a single storm.

## 1.5 Infiltration

Infiltration is the rain that soaks into the soil instead of running off. **Horton's equation** describes how the infiltration *capacity* drops as the soil wets:

\[f(t) = f_c + (f_0 - f_c)e^{-kt}\]

\(f_0\) is the initial capacity, \(f_c\) the final (steady) capacity, and \(k\) a decay constant. Integrating gives the cumulative infiltration:

\[F(t) = f_c t + \frac{f_0 - f_c}{k}\left(1 - e^{-kt}\right)\]

If the rainfall intensity is less than \(f(t)\), all of it soaks in. Runoff begins only when the rain falls faster than the soil can absorb it.

> **Example 1.4.** A soil has \(f_0 = 3.0\ \text{in./h}\), \(f_c = 0.5\ \text{in./h}\), and \(k = 2\ \text{h}^{-1}\). Find the infiltration capacity after 1 hour of ponding, and the total infiltrated in that hour.
>
> \(f = 0.5 + 2.5e^{-2} = 0.5 + 0.338 = 0.84\ \text{in./h}\).
>
> \(F = 0.5(1) + (2.5/2)(1 - e^{-2}) = 0.5 + 1.081 = 1.58\ \text{in.}\)

A simpler model, the **φ-index**, assumes a constant loss rate: everything above φ runs off.

## 1.6 The Rational Method

For **small** watersheds (typically under about 200 acres, or 80 ha), the peak runoff rate is

\[Q = CiA\]

* \(C\) is the runoff coefficient: the fraction of rain that runs off (pavement and roofs 0.70–0.95, lawns 0.05–0.35, woods 0.10–0.25).
* \(i\) is the design intensity for a storm lasting \(t_c\), from the IDF curve.
* \(A\) is the drainage area.

**Units.** In USCS, with \(i\) in in./h and \(A\) in acres, \(Q\) comes out in cfs directly (the exact factor is 1.008, which everyone ignores). In SI, with \(i\) in mm/h and \(A\) in hectares, \(Q = CiA/360\) in m³/s.

**Time of concentration** \(t_c\) is the time for runoff to travel from the hydraulically most remote point to the outlet. Add up the travel times of each segment: overland (sheet) flow, shallow concentrated flow, then channel or pipe flow (length divided by velocity). Using \(t_c\) as the storm duration means the whole watershed is contributing when the peak arrives.

**Mixed land uses:** use an area-weighted \(C = \sum C_i A_i / \sum A_i\).

> **Example 1.5 (SI).** A 12-ha site is 4 ha of roofs and pavement (C = 0.90) and 8 ha of lawn (C = 0.20). The design intensity is 60 mm/h. Find the peak runoff.
>
> \(C = [0.90(4) + 0.20(8)]/12 = 0.433\).
>
> \(Q = CiA/360 = 0.433(60)(12)/360 = 0.867\ \text{m}^3/\text{s}\).

> **Example 1.6 (USCS).** A 25-acre subdivision has C = 0.60. Overland flow takes 15 min, and then the water travels 2,000 ft down a gutter and channel at 3 ft/s. Using the 25-year curve in the IDF figure, \(i = 95/(t + 12)\) in./h with \(t\) in minutes, find the peak flow.
>
> \(t_c = 15 + 2000/[3(60)] = 15 + 11.1 = 26\ \text{min}\).
>
> \(i = 95/(26 + 12) = 2.5\ \text{in./h}\), so \(Q = 0.60(2.5)(25) = 37.5\ \text{cfs}\).

**Check yourself 1.2.** An 8-ha commercial site has C = 0.70. Find the peak runoff for an intensity of 45 mm/h.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(Q = 0.70(45)(8)/360 = 0.70\ \text{m}^3/\text{s}\).
</details>

## 1.7 The SCS (NRCS) curve number method

For larger watersheds and for runoff **volume**, the NRCS method relates storm rainfall \(P\) to runoff depth \(Q\), both in inches:

\[S = \frac{1000}{CN} - 10 \qquad Q = \frac{(P - 0.2S)^2}{P + 0.8S} \quad \text{for } P > 0.2S\]

\(S\) is the maximum retention after runoff begins, and \(0.2S\) is the **initial abstraction** \(I_a\) (interception, depression storage, early infiltration). If \(P \le 0.2S\), there is no runoff.

The **curve number** CN (30–100) depends on soil group (A sandy, high infiltration, through D clayey) and land cover. Impervious surfaces have CN = 98; water surfaces 100.

> **Example 1.7.** A 200-acre watershed has CN = 80. Find the runoff depth and volume from a 4.0-in. storm.
>
> \(S = 1000/80 - 10 = 2.50\ \text{in.}\) and \(I_a = 0.2(2.5) = 0.50\ \text{in.}\)
>
> \(Q = (4.0 - 0.5)^2/(4.0 + 0.8 \times 2.5) = 12.25/6.0 = 2.04\ \text{in.}\)
>
> Volume: \((2.04/12\ \text{ft})(200\ \text{ac}) = 34.0\ \text{ac-ft}\).

<div class="watch" markdown="1">
**Watch out:** the curve number equations are written for **inches**. With SI data, convert P to inches first, or use \(S = 25{,}400/CN - 254\) in mm.
</div>

**Check yourself 1.3.** Find the runoff depth from 3.0 in. of rain on a watershed with CN = 70.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(S = 1000/70 - 10 = 4.29\ \text{in.}\), \(I_a = 0.86\ \text{in.}\), and \(Q = (3.0 - 0.86)^2/(3.0 + 3.43) = 0.71\ \text{in.}\)
</details>

## 1.8 Hydrographs and the unit hydrograph

A **hydrograph** is a plot of streamflow versus time at a point. After a storm, it rises to a peak and then recedes:

![Storm hydrograph](/static/figures/wre/les-hydrograph.svg)

* **Baseflow** is the groundwater-fed flow that was there before the storm. Subtract it to get **direct runoff**.
* The area under the direct-runoff hydrograph is the **runoff volume**. Divided by the watershed area, it is the runoff depth.
* **Lag time** runs from the center of the rainfall to the peak.

A **unit hydrograph** (UH) is the direct-runoff hydrograph from **1 in. (or 1 cm) of rainfall excess** falling uniformly over the watershed in a specified duration (for example, a 1-hour UH). Two assumptions make it powerful:

1. **Linearity:** \(n\) inches of excess produce ordinates \(n\) times as large, with the same timing.
2. **Superposition:** consecutive blocks of excess each produce a scaled, time-shifted UH, and the results add.

> **Example 1.8.** A 1-hour unit hydrograph has ordinates of 0, 100, 300, 200, 100, 50, and 0 cfs at hourly intervals. A storm produces 1.5 in. of excess in the first hour and 0.5 in. in the second. Find the direct-runoff hydrograph.
>
> | Hour | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
> |---|---|---|---|---|---|---|---|---|
> | 1.5 × UH | 0 | 150 | 450 | 300 | 150 | 75 | 0 | |
> | 0.5 × UH (lagged 1 h) | | 0 | 50 | 150 | 100 | 50 | 25 | 0 |
> | **Total (cfs)** | 0 | 150 | **500** | 450 | 250 | 125 | 25 | 0 |
>
> The peak is 500 cfs at hour 2. Add baseflow if the question asks for total streamflow.

A useful check: the UH must hold exactly 1 in. of runoff. Here the ordinates sum to 750 cfs, so the volume is \(750(3600) = 2.7 \times 10^6\ \text{ft}^3\). Spread 1 in. deep, that covers \(2.7 \times 10^6/(1/12) = 32.4 \times 10^6\ \text{ft}^2 = 744\ \text{acres}\), the watershed area.

## Key points of Part 1

* Water budget: \(P - R - G - ET = \Delta S\). Depth × area = volume.
* Thiessen average: weight each gauge by its polygon area.
* Risk of at least one \(T\)-year event in \(n\) years: \(1 - (1 - 1/T)^n\).
* Rational Method: \(Q = CiA\) (cfs with in./h and acres; \(CiA/360\) in m³/s with mm/h and ha). Use \(i\) for a duration of \(t_c\), and an area-weighted C.
* SCS: \(S = 1000/CN - 10\), \(Q = (P - 0.2S)^2/(P + 0.8S)\), in inches.
* Unit hydrograph: scale by the runoff depth, lag and add for multiple blocks.
