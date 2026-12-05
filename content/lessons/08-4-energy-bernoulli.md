---
{"slug": "fluid-mechanics-4-energy", "domain": "FLM", "part": 4,
 "title": "Continuity, Energy, and Bernoulli",
 "summary": "Flow rate and continuity, the energy equation and Bernoulli's equation, pumps and turbines, siphons, and the energy and hydraulic grade lines.",
 "sort_order": 8, "reading_minutes": 20,
 "videos": [
            {"title": "FE review: continuity, Bernoulli, momentum", "url": "https://www.youtube.com/watch?v=zPbzTUBiVTE", "minutes": 10},
            {"title": "FE problem: energy equation in head form", "url": "https://www.youtube.com/watch?v=yNcCaSc7qvo", "minutes": 3}],
 "quiz": {"name": "Fluid Mechanics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on fluid mechanics, about 3 minutes each"}}
---
Now the fluid moves. Two equations solve most flow problems: **continuity** (mass is conserved) and the **energy equation** (energy is conserved, minus losses).

## 4.1 Flow rate

* **Volumetric flow rate** \(Q = AV\), where \(V\) is the mean velocity over the cross-section (m³/s, cfs, gpm, MGD).
* **Mass flow rate** \(\dot m = \rho Q\) (kg/s or slug/s).
* **Weight flow rate** \(\dot W = \gamma Q\) (N/s or lbf/s).

For a circular pipe, \(A = \pi D^2/4\). Many wrong answers come from using \(\pi D^2\) or \(\pi r^2\) with the diameter.

## 4.2 Continuity

For steady flow of an incompressible fluid, what goes in comes out:

\[Q = A_1 V_1 = A_2 V_2 \qquad \text{and at a junction:} \quad \sum Q_{in} = \sum Q_{out}\]

Because \(A \propto D^2\), \(V_2 = V_1 (D_1/D_2)^2\): halve the diameter and the velocity goes up four times.

> **Example 4.1.** A 400-mm main carrying 0.25 m³/s splits into a 300-mm branch carrying 0.15 m³/s and a 200-mm branch. Find the three velocities.
>
> Main: \(V = 0.25/[\pi(0.4)^2/4] = 1.99\ \text{m/s}\).
>
> 300-mm branch: \(V = 0.15/0.0707 = 2.12\ \text{m/s}\).
>
> 200-mm branch: \(Q = 0.25 - 0.15 = 0.10\ \text{m}^3/\text{s}\), so \(V = 0.10/0.0314 = 3.18\ \text{m/s}\).

**Check yourself 4.1 (USCS).** A 6-in. pipe carries 500 gpm. Find the velocity.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(Q = 500/448.8 = 1.114\ \text{cfs}\) and \(A = \pi(0.5)^2/4 = 0.196\ \text{ft}^2\), so \(V = 5.67\ \text{ft/s}\).
</details>

## 4.3 The energy equation

Between two points on a flow path (1 upstream, 2 downstream), in units of **head** (energy per unit weight, in m or ft):

\[\frac{p_1}{\gamma} + \frac{V_1^2}{2g} + z_1 + h_p = \frac{p_2}{\gamma} + \frac{V_2^2}{2g} + z_2 + h_t + h_L\]

| Term | Name | Meaning |
|---|---|---|
| \(p/\gamma\) | pressure head | flow work done by pressure |
| \(V^2/2g\) | velocity head | kinetic energy |
| \(z\) | elevation head | potential energy above a datum |
| \(h_p\), \(h_t\) | pump head, turbine head | energy added or removed by machines |
| \(h_L\) | head loss | friction and fittings (Part 5) |

With no machines and no losses, this is **Bernoulli's equation**. It assumes steady, incompressible, frictionless flow along a streamline.

How to choose points 1 and 2: pick points where you know the most.

* At a **reservoir surface**, \(p = 0\) (gauge) and \(V \approx 0\).
* At a **free jet** discharging to the air, \(p = 0\) (gauge).
* Choose the **datum** at the lowest point to keep elevations positive.

## 4.4 Torricelli's theorem and the siphon

From a large tank's surface to a free jet a depth \(h\) below it, Bernoulli gives \(V = \sqrt{2gh}\). That's **Torricelli's theorem**, the basis for orifice flow in Part 6.

A **siphon** lifts water over a high point and discharges it lower down. It flows by the same energy balance, but the pressure at the crest is *below atmospheric*.

![Siphon](/static/figures/flm/les-siphon.svg)

> **Example 4.2.** The 50-mm siphon shown crests 1.5 m above the reservoir surface and discharges as a free jet 4 m below it. Neglecting losses, find the flow rate and the pressure at the crest.
>
> From 1 (surface) to 3 (jet): \(0 + 0 + 4 = 0 + V^2/2g + 0\), so \(V = \sqrt{2(9.81)(4)} = 8.86\ \text{m/s}\).
>
> \(Q = [\pi(0.05)^2/4](8.86) = 0.0174\ \text{m}^3/\text{s} = 17.4\ \text{L/s}\).
>
> From 1 to 2 (crest), with the datum at the reservoir surface: \(0 = p_2/\gamma + V^2/2g + 1.5 = p_2/\gamma + 4 + 1.5\).
>
> So \(p_2/\gamma = -5.5\ \text{m}\), or \(p_2 = -54.0\ \text{kPa (gauge)} = 47.3\ \text{kPa (absolute)}\).

Raise the crest too far and its absolute pressure falls toward the vapor pressure: the water cavitates and the siphon breaks. In practice, siphon crests are limited to about 7–8 m above the upstream water surface.

## 4.5 Pumps and turbines

A pump adds head \(h_p\) to the water; a turbine extracts head \(h_t\). The power involved is

\[P_{fluid} = \gamma Q h \qquad P_{pump\ input} = \frac{\gamma Q h_p}{\eta_p} \qquad P_{turbine\ output} = \eta_t\, \gamma Q h_t\]

Efficiency always works against you: a pump needs *more* power than it gives the water, and a turbine delivers *less* than it takes. Units: 1 hp = 550 ft·lbf/s = 0.746 kW.

> **Example 4.3 (USCS).** A pump delivers 2 cfs against a total head of 120 ft at 75% efficiency. Find the input power in hp.
>
> \(P = \gamma Q h_p/\eta = 62.4(2)(120)/0.75 = 19{,}970\ \text{ft}\cdot\text{lbf/s}\), and \(19{,}970/550 = 36.3\ \text{hp}\).

> **Example 4.4.** A turbine takes 10 m³/s under a net head of 50 m at 90% efficiency. Find the output.
>
> \(P = \eta\gamma Q h_t = 0.90(9.81)(10)(50) = 4{,}410\ \text{kW} = 4.41\ \text{MW}\).

**Check yourself 4.2.** A pump raises the pressure of 0.05 m³/s of water by 400 kPa (no change in velocity or elevation) at 80% efficiency. What input power does it need?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\gamma h_p = \Delta p\), so \(P = Q\,\Delta p/\eta = (0.05)(400)/0.80 = 25\ \text{kW}\).
</details>

## 4.6 The energy equation with losses

> **Example 4.5.** A reservoir with its surface at El. 50 m feeds a 200-mm pipe that discharges as a free jet at El. 30 m. The total head loss is \(5\,V^2/2g\). Find the flow rate.
>
> From the reservoir surface to the jet: \(50 = 30 + V^2/2g + 5\,V^2/2g\).
>
> So \(V^2/2g = 20/6 = 3.33\ \text{m}\), \(V = 8.09\ \text{m/s}\), and \(Q = [\pi(0.2)^2/4](8.09) = 0.254\ \text{m}^3/\text{s}\).

## 4.7 Energy and hydraulic grade lines

Plotting the heads along a pipeline gives two lines that reveal a lot at a glance:

* **HGL** (hydraulic grade line) at \(z + p/\gamma\): the height water would rise in a piezometer.
* **EGL** (energy grade line) at \(z + p/\gamma + V^2/2g\): the total head, the height in a Pitot tube.

![EGL and HGL with a pump](/static/figures/flm/les-egl-pump.svg)

Rules for sketching and reading them:

1. EGL = HGL **plus the velocity head**. In a pipe of constant diameter, the two lines are parallel.
2. Both slope **down** in the flow direction at the rate of friction loss. They drop abruptly at minor losses (entrances, valves).
3. The EGL **jumps up** at a pump by \(h_p\) and **drops** at a turbine by \(h_t\).
4. At a reservoir surface, EGL = HGL = the water surface. At a free jet, the HGL is at the jet's centerline (because \(p = 0\)).
5. Where the HGL falls **below the pipe**, the pressure there is negative (a vacuum). That's a cavitation and contamination risk.

**Check yourself 4.3.** At a point in a pipe the HGL is 2 m above the pipe centerline and \(V = 3\ \text{m/s}\). Find the gauge pressure, and how far above the HGL the EGL is.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(p = \gamma(2) = 19.6\ \text{kPa}\). The EGL is higher by \(V^2/2g = 9/19.62 = 0.459\ \text{m}\).
</details>

**Check yourself 4.4.** On a profile drawing, the HGL dips below the top of a pipeline as it crosses a hill. What does that tell you?

<details class="check" markdown="1">
<summary>Show answer</summary>

The pressure in that stretch is **below atmospheric** (negative gauge pressure). Air can be drawn in at leaks, and if it falls close to the vapor pressure the water can cavitate. Designers avoid this or add air-release valves.
</details>

## Key points of Part 4

* \(Q = AV\) with \(A = \pi D^2/4\). Continuity: \(A_1V_1 = A_2V_2\).
* Energy equation: \(p/\gamma + V^2/2g + z\), plus \(h_p\), minus \(h_t\) and \(h_L\).
* Reservoir surface: \(p = 0\), \(V = 0\). Free jet: \(p = 0\).
* Pump input \(= \gamma Q h_p/\eta\). Turbine output \(= \eta\gamma Q h_t\).
* EGL − HGL = \(V^2/2g\). An HGL below the pipe means negative pressure.
