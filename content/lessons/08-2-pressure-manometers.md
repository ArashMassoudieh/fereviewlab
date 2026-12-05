---
{"slug": "fluid-mechanics-2-pressure", "domain": "FLM", "part": 2,
 "title": "Pressure and Manometers",
 "summary": "Absolute and gauge pressure, the hydrostatic equation, layered fluids, barometers, and how to read any manometer.",
 "sort_order": 8, "reading_minutes": 20,
 "videos": [
            {"title": "FE review: fluid statics and manometers", "url": "https://www.youtube.com/watch?v=ErfW-5eHFYU", "minutes": 9},
            {"title": "FE problem: manometer pressure at a pipe", "url": "https://www.youtube.com/watch?v=ZqDGI9qNHZs", "minutes": 6}],
 "quiz": {"name": "Fluid Mechanics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on fluid mechanics, about 3 minutes each"}}
---
Manometer and tank-pressure problems are among the most reliable points on the FE: one rule, applied carefully, solves all of them.

## 2.1 What pressure is

Pressure is a normal force per unit area. In a fluid at rest it acts **equally in all directions** at a point (Pascal's law) and always **perpendicular** to any surface it touches.

Pressure is measured from one of two references:

\[p_{abs} = p_{gauge} + p_{atm}\]

* **Gauge pressure** is measured relative to the local atmosphere. Most gauges read it, and most FE problems use it. "psig" means gauge.
* **Absolute pressure** is measured from a perfect vacuum. Use it for vapor pressure, gas laws, and anything that says "psia".
* **Vacuum** is how far a pressure falls below atmospheric: a "30 kPa vacuum" means \(p_{gauge} = -30\ \text{kPa}\), or \(p_{abs} = 101.3 - 30 = 71.3\ \text{kPa}\).

**Check yourself 2.1.** A gauge reads 45 psi at a site where the barometer reads 14.2 psia. What is the absolute pressure?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(p_{abs} = 45 + 14.2 = 59.2\ \text{psia}\).
</details>

## 2.2 The hydrostatic equation

In a fluid at rest, pressure rises with depth because each layer supports the weight of the fluid above it:

\[\frac{dp}{dz} = -\gamma \qquad\Rightarrow\qquad p_2 - p_1 = -\gamma(z_2 - z_1) \qquad\Rightarrow\qquad p = p_0 + \gamma h\]

Here \(z\) is elevation (measured up) and \(h\) is depth (measured down from the surface, where the pressure is \(p_0\)).

Three consequences:

1. **Same fluid, same elevation, same pressure**, as long as the fluid is continuous and at rest. This is the key to manometers.
2. **Container shape doesn't matter.** Pressure depends only on depth (the "hydrostatic paradox").
3. **Pressure head:** any pressure can be written as an equivalent height of a fluid column, \(h = p/\gamma\).

> **Example 2.1.** Express 250 kPa as a head of water and as a head of oil (SG = 0.80).
>
> Water: \(h = 250/9.81 = 25.5\ \text{m}\). Oil: \(h = 250/[(0.80)(9.81)] = 31.9\ \text{m}\).
>
> A lighter fluid needs a taller column to give the same pressure.

**Check yourself 2.2.** Find the absolute pressure 15 m below the surface of a lake, with \(p_{atm} = 101.3\ \text{kPa}\).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(p_{abs} = 101.3 + (9.81)(15) = 101.3 + 147.2 = 248.5\ \text{kPa}\).
</details>

## 2.3 Layered fluids and pressurized tanks

Through stacked immiscible layers, add \(\gamma_i h_i\) for each layer, starting from the pressure at the top surface.

![Layered tank](/static/figures/flm/flm-layered-tank.svg)

> **Example 2.2 (USCS).** A tank has 3 ft of oil (SG = 0.90) over 5 ft of water and is open to the air. Find the gauge pressure at the bottom.
>
> \(p = 62.4[(0.90)(3) + 5] = 62.4(7.7) = 480\ \text{lbf/ft}^2 = 480/144 = 3.34\ \text{psi}\).

If the tank is **closed** and the air above the liquid is pressurized, start from that air pressure instead of zero.

> **Example 2.3.** Air at 20 kPa (gauge) sits above 2 m of water in a closed tank. Find the pressure at the bottom.
>
> \(p = 20 + (9.81)(2) = 39.6\ \text{kPa (gauge)}\).
>
> The weight of the air column itself is negligible.

## 2.4 Barometers and piezometers

A **mercury barometer** is a tube, sealed at the top, standing in a dish of mercury. The space above the mercury is nearly a vacuum, so the column height measures atmospheric pressure directly:

\[p_{atm} = \gamma_{Hg} h = (13.6)(9.81)(0.760) = 101.4\ \text{kPa}\]

The same atmosphere would hold up a water column 10.3 m tall, which is why barometers use mercury.

A **piezometer** is a simple open tube connected to a pipe or tank. The liquid rises until \(p = \gamma h\). It works only for liquids at modest positive gauge pressures. For gases, high pressures, or vacuums, use a manometer.

## 2.5 The manometer rule

To relate the pressures at two points through a manometer:

1. Start at one point with its pressure.
2. Move through the connected fluids to the other point. **Add** \(\gamma h\) for every step **down**, and **subtract** \(\gamma h\) for every step **up**.
3. Set the result equal to the pressure at the end point (zero gauge pressure if the tube is open).

Horizontal moves within the same continuous fluid don't change pressure. Gas columns weigh almost nothing, so ignore their \(\gamma h\) terms.

![U-tube manometer](/static/figures/flm/flm-manometer.svg)

> **Example 2.4.** A pipe carries oil (SG = 0.85). A mercury U-tube is attached; point A in the pipe is 0.50 m above the mercury interface in the left leg, and the mercury in the open right leg stands 0.30 m above that interface. Find \(p_A\).
>
> Walk from A down to the interface, then up through the mercury to the open surface:
>
> \[p_A + (0.85)(9.81)(0.50) - (13.6)(9.81)(0.30) = 0\]
>
> \[p_A = 9.81\left[(13.6)(0.30) - (0.85)(0.50)\right] = 9.81(3.655) = 35.9\ \text{kPa (gauge)}\]
>
> A negative answer would simply mean the pipe is under a vacuum.

**Check yourself 2.3.** A mercury U-tube connected to an **air** duct shows a 250-mm difference in mercury levels, with the open leg higher. Find the gauge pressure in the duct.

<details class="check" markdown="1">
<summary>Show answer</summary>

The air column's weight is negligible, so \(p = \gamma_{Hg}\,\Delta h = (13.6)(9.81)(0.250) = 33.4\ \text{kPa}\).
</details>

## 2.6 Differential manometers

A differential manometer connects two points, A and B, in the same flowing liquid (specific gravity \(SG\)) through a heavier gauge liquid (\(SG_m\)). Applying the manometer rule and simplifying gives a result worth memorizing in **piezometric head** form:

\[\left(\frac{p_A}{\gamma} + z_A\right) - \left(\frac{p_B}{\gamma} + z_B\right) = \Delta h\left(\frac{SG_m}{SG} - 1\right)\]

Here \(\gamma\) is the flowing liquid's specific weight and \(\Delta h\) is the difference in gauge-liquid levels. When A and B are at the same elevation, this reduces to \(p_A - p_B = (\gamma_m - \gamma)\Delta h\).

![Differential manometer](/static/figures/flm/flm-diff-manometer.svg)

> **Example 2.5.** Water flows in a sloping pipe. B is 1.5 m higher than A, and a mercury differential manometer between them reads \(\Delta h = 0.20\ \text{m}\). Find \(p_A - p_B\).
>
> Piezometric head difference: \(0.20(13.6/1 - 1) = 2.52\ \text{m}\).
>
> \[p_A - p_B = \gamma\left[2.52 + (z_B - z_A)\right] = 9.81(2.52 + 1.5) = 39.4\ \text{kPa}\]

If the gauge fluid is *lighter* than the flowing liquid (an inverted U-tube with air or oil on top), the factor becomes \((1 - SG_m/SG)\).

**Check yourself 2.4.** Two oil pipes (SG = 0.90) at the same elevation are connected by a mercury differential manometer that reads 100 mm. Find \(p_A - p_B\).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(p_A - p_B = (\gamma_m - \gamma)\Delta h = 9.81(13.6 - 0.90)(0.100) = 12.5\ \text{kPa}\).
</details>

## 2.7 Inclined manometers

For small pressure differences, such as air in ducts, the gauge tube is tilted at an angle \(\theta\) to the horizontal. A small vertical change becomes a long, easy-to-read distance \(L\) along the tube: \(\Delta h = L\sin\theta\).

![Inclined manometer](/static/figures/flm/les-inclined-manometer.svg)

> **Example 2.6.** An inclined manometer at 20° uses a gauge liquid of SG = 0.80. The reading is 120 mm along the tube. Find the air pressure (the reservoir level change is negligible).
>
> \(p = \gamma_m L \sin\theta = (0.80)(9810)(0.120)\sin 20° = 322\ \text{Pa}\).

## Key points of Part 2

* \(p_{abs} = p_{gauge} + p_{atm}\). Most FE problems use gauge pressure.
* \(p = p_0 + \gamma h\). Equal elevations in one continuous fluid have equal pressures.
* Manometers: **down adds, up subtracts**. Ignore gas columns.
* Differential manometer: \(\Delta(p/\gamma + z) = \Delta h\,(SG_m/SG - 1)\).
