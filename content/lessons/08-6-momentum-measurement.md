---
{"slug": "fluid-mechanics-6-momentum-measurement", "domain": "FLM", "part": 6,
 "title": "Momentum and Flow Measurement",
 "summary": "The momentum equation for jets, vanes, and pipe bends, then Pitot tubes, Venturi meters, and orifices. Ends with an equation summary and exam strategy.",
 "sort_order": 8, "reading_minutes": 20,
 "videos": [
            {"title": "FE problem: momentum force on a moving vane", "url": "https://www.youtube.com/watch?v=rTQ1tMnLe5w", "minutes": 6},
            {"title": "FE problem: velocity from a Pitot tube", "url": "https://www.youtube.com/watch?v=X8-AUp01ZM8", "minutes": 3}],
 "quiz": {"name": "Fluid Mechanics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on fluid mechanics, about 3 minutes each"}}
---
The energy equation tells you about pressures and velocities. To find the **forces** that moving water exerts on plates, vanes, bends, and nozzles, you need the momentum equation. The second half of this part uses Bernoulli to **measure** flow.

## 6.1 The momentum equation

For steady flow through a **control volume** (CV) with one inlet and one outlet:

\[\sum \vec F = \rho Q\,(\vec V_{out} - \vec V_{in})\]

\(\sum \vec F\) is the net force **on the fluid** in the CV. The force the fluid exerts on the structure is equal and opposite.

A reliable procedure:

1. Draw the CV around the fluid, cutting through inlets and outlets at right angles to the flow.
2. Pick x and y axes, and write velocity components with their signs.
3. List the forces on the fluid: the pressure force \(pA\) at each cut (always pushing **into** the CV), the unknown reaction \(R\) from the structure, and the weight if the flow is vertical.
4. Write \(\sum F_x = \rho Q(V_{out,x} - V_{in,x})\), and the same for \(y\). Solve for \(R\), then reverse its sign to get the force on the structure.

Free jets are at atmospheric pressure, so they have no pressure force at the cuts.

## 6.2 Jets on plates and vanes

| Situation (fixed surface unless noted) | Force on the surface, in the jet direction |
|---|---|
| Jet normal to a flat plate | \(\rho Q V\) |
| Jet turned through angle \(\theta\) by a vane | \(\rho Q V(1 - \cos\theta)\), plus \(\rho Q V \sin\theta\) perpendicular to the jet |
| Jet reversed 180° (cup) | \(2\rho Q V\) |
| Single vane moving away at speed \(u\) | Use the **relative** velocity \((V - u)\), and the flow reaching the vane is \(A(V - u)\) |

![Jet on a vane](/static/figures/flm/flm-vane.svg)

> **Example 6.1 (moving vane).** A 50-mm jet at 30 m/s strikes a single cup that turns it through 180°. The cup moves away from the nozzle at 10 m/s. Find the force on the cup and the power transferred.
>
> Relative velocity: \(30 - 10 = 20\ \text{m/s}\). Flow reaching the cup: \(Q_r = [\pi(0.05)^2/4](20) = 0.0393\ \text{m}^3/\text{s}\).
>
> The cup reverses the relative velocity (from +20 to −20 m/s): \(F = \rho Q_r(2)(20) = 1000(0.0393)(40) = 1{,}570\ \text{N}\).
>
> Power: \(F u = 1{,}570(10) = 15.7\ \text{kW}\).

A Pelton wheel has many buckets, so *all* of the jet's flow is used (\(Q\) instead of \(Q_r\)). Its power peaks when the bucket speed is half the jet speed.

**Check yourself 6.1.** A jet of 0.02 m³/s at 15 m/s hits a fixed flat plate at right angles. Find the force.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(F = \rho Q V = 1000(0.02)(15) = 300\ \text{N}\).
</details>

## 6.3 Forces on pipe bends

Thrust blocks at pipe bends exist because of this calculation. Both **pressure forces** and **momentum change** push on the bend, and in pressurized water mains the pressure part usually dominates.

![Pipe bend control volume](/static/figures/flm/les-bend.svg)

> **Example 6.2.** A horizontal 90° bend in a 300-mm pipe carries 0.30 m³/s at 150 kPa. Neglecting losses (so \(p_2 = p_1\)), find the force of the water on the bend.
>
> \(A = 0.0707\ \text{m}^2\), \(V = 0.30/0.0707 = 4.24\ \text{m/s}\), \(pA = 150{,}000(0.0707) = 10{,}600\ \text{N}\), and \(\rho Q V = 1000(0.30)(4.24) = 1{,}270\ \text{N}\).
>
> The flow enters in +x and leaves in +y.
>
> x: \(p_1A + R_x = \rho Q(0 - V)\), so \(R_x = -10{,}600 - 1{,}270 = -11{,}900\ \text{N}\).
>
> y: \(-p_2A + R_y = \rho Q(V - 0)\), so \(R_y = +11{,}900\ \text{N}\).
>
> The water pushes on the bend with the reversed force: 11.9 kN in +x and 11.9 kN in −y. That totals \(\sqrt{2}(11.9) = 16.8\ \text{kN}\), pointing outward at 45° to both legs. The thrust block must resist it.

## 6.4 Pitot tubes

A Pitot tube faces into the flow and brings the fluid at its tip to rest. Bernoulli from the free stream to the tip gives the **stagnation pressure** \(p_0 = p + \rho V^2/2\), so

\[V = \sqrt{\frac{2(p_0 - p)}{\rho}}\]

* **Open channel or river:** a bent tube facing upstream rises a height \(h\) above the water surface, and \(V = \sqrt{2gh}\).
* **Pitot-static tube with a manometer:** \(V = \sqrt{2g\,\Delta h\,(SG_m/SG - 1)}\).
* **Gases:** use the gas's own density (air is about 1.2 kg/m³), not water's.

![Pitot-static tube](/static/figures/flm/flm-pitot.svg)

> **Example 6.3.** A Pitot tube in a river rises 0.15 m above the water surface. Find the velocity.
>
> \(V = \sqrt{2(9.81)(0.15)} = 1.72\ \text{m/s}\).

**Check yourself 6.2.** A Pitot tube in an open channel shows a rise of 0.20 m. Find the velocity.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(V = \sqrt{2(9.81)(0.20)} = 1.98\ \text{m/s}\).
</details>

## 6.5 Venturi meters

A Venturi meter narrows the pipe to a throat and measures the pressure drop between the inlet (1) and the throat (2). Combining Bernoulli and continuity:

\[Q = \frac{C_v A_2}{\sqrt{1 - (A_2/A_1)^2}}\sqrt{2g\left(\frac{p_1}{\gamma} + z_1 - \frac{p_2}{\gamma} - z_2\right)}\]

\(C_v \approx 0.98\)–0.99, because Venturis lose very little energy. With a differential manometer, the term under the square root is \(2g\,\Delta h\,(SG_m/SG - 1)\).

![Venturi meter](/static/figures/flm/flm-venturi.svg)

> **Example 6.4 (USCS).** A 12-in. × 6-in. Venturi meter carries water. A mercury manometer reads 10 in., and \(C_v = 0.98\). Find Q.
>
> Head difference: \((10/12)(13.6 - 1) = 10.5\ \text{ft of water}\). Area ratio: \((6/12)^2 = 0.25\), so \(1 - 0.25^2 = 0.9375\).
>
> \(V_2 = 0.98\sqrt{2(32.2)(10.5)/0.9375} = 26.3\ \text{ft/s}\), and \(Q = [\pi(0.5)^2/4](26.3) = 5.17\ \text{cfs}\).

**Orifice meters** (a thin plate with a hole, clamped in the pipe) lose much more energy; use them when cost matters more than head loss. The Handbook (Fluid Flow Measurement › Orifices) writes them without the area-ratio denominator:

\[Q = CA_0\sqrt{2g\left(\frac{p_1}{\gamma} + z_1 - \frac{p_2}{\gamma} - z_2\right)} \qquad\text{or, horizontal,}\qquad Q = CA_0\sqrt{\frac{2(p_1 - p_2)}{\rho}}\]

Here the meter coefficient \(C = C_vC_c/\sqrt{1 - C_c^2(A_0/A_1)^2}\) already includes the approach-velocity effect, so don't also divide by \(\sqrt{1 - (A_0/A_1)^2}\). For a sharp-edged orifice the Handbook lists \(C = 0.61\).

## 6.6 Orifices and draining tanks

For flow from a tank through a small orifice under head \(h\):

\[Q = C_d A_0\sqrt{2gh} \qquad C_d = C_c\,C_v\]

The Handbook (Orifice Discharging Freely into Atmosphere) writes \(C\) for \(C_d\), with \(h\) measured to the centroid of the opening.

The jet contracts just past a sharp edge (the *vena contracta*, \(C_c \approx 0.62\)) and loses a little speed to friction (\(C_v \approx 0.98\)), so a sharp-edged orifice has \(C_d \approx 0.61\). A short tube (nozzle) has \(C_d \approx 0.8\)–0.98.

**Time to drain** a tank of constant cross-sectional area \(A_T\) from head \(h_1\) to \(h_2\):

\[t = \frac{2A_T\left(\sqrt{h_1} - \sqrt{h_2}\right)}{C_d A_0\sqrt{2g}}\]

The Handbook's version of this formula has no coefficient (it is the ideal case, \(C_d = 1\)). When a problem gives \(C_d\), divide by it as above.

> **Example 6.5.** A 2-m-diameter tank drains through a 50-mm orifice with \(C_d = 0.62\). How long does the level take to fall from 4 m to 1 m above the orifice?
>
> \(A_T = \pi\ \text{m}^2\) and \(C_d A_0\sqrt{2g} = 0.62(0.001963)(4.43) = 0.00539\).
>
> \(t = 2\pi(\sqrt 4 - \sqrt 1)/0.00539 = 1{,}165\ \text{s} \approx 19.4\ \text{min}\).
>
> Halving the head does not halve the time, because the flow slows as the level drops.

**Check yourself 6.3.** An orifice has a contraction coefficient of 0.63 and a velocity coefficient of 0.97. What is its discharge coefficient?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(C_d = C_c C_v = 0.63(0.97) = 0.611\).
</details>

Weirs and flumes measure flow in *open channels*. They're covered with hydraulics in Water Resources.

## Module summary: the equations to find in the Handbook

| Topic | Equation |
|---|---|
| Properties | \(\gamma = \rho g\), \(SG = \rho/\rho_w\), \(\nu = \mu/\rho\), \(\tau = \mu\,dv/dy\) |
| Capillarity | \(h = 4\sigma\cos\theta/(\gamma d)\) (the Handbook writes the contact angle as \(\beta\)) |
| Hydrostatics | \(p = p_0 + \gamma h\). Manometers: down adds, up subtracts |
| Plane surfaces | \(F = \gamma h_c A\), \(y_{cp} = y_c + I_c/(y_c A)\) |
| Curved surfaces | \(F_H\) on the vertical projection, \(F_V\) = weight of fluid above |
| Buoyancy | \(F_B = \gamma V_{displaced}\), stable if \(GM > 0\) |
| Continuity | \(Q = A_1V_1 = A_2V_2\) |
| Energy | \(p_1/\gamma + V_1^2/2g + z_1 + h_p = p_2/\gamma + V_2^2/2g + z_2 + h_t + h_L\) |
| Power | \(P = \gamma Q h\). Pump: divide by \(\eta\). Turbine: multiply by \(\eta\) |
| Friction | \(h_f = f(L/D)(V^2/2g)\), \(Re = VD/\nu\), laminar \(f = 64/Re\) |
| Minor losses | \(h_m = KV^2/2g\) |
| Momentum | \(\sum F = \rho Q(V_{out} - V_{in})\) |
| Measurement | Pitot \(V = \sqrt{2\Delta p/\rho}\). Tank orifice \(Q = CA_0\sqrt{2gh}\). Orifice meter \(Q = CA_0\sqrt{2\Delta p/\rho}\). Venturi (above) |

## Exam strategy for Fluid Mechanics

1. **Sketch and label first:** datum, points 1 and 2, every known value with units. Thirty seconds of sketching saves minutes of confusion.
2. **Convert units before you calculate.** The wrong answer choices on the exam, and in this site's quiz, are built from exactly the slips you've seen: mm vs. m, kPa vs. Pa, \(\rho\) vs. \(\gamma\), diameter vs. radius, a missing 2 in \(V^2/2g\).
3. **Check the regime** (\(Re\)) before choosing a friction factor.
4. **Search the Handbook** for "manometer", "center of pressure", "Moody", "Venturi", and "Hazen". Know where each one is.
5. **Pace yourself at about 3 minutes per question.** If you're stuck, flag it, guess, and move on. There is no penalty for wrong answers.

You've finished the module. **Take the 25-question quiz**: it takes 75 minutes, about the pace of the real exam. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
