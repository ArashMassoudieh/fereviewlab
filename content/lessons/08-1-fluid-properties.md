---
{"slug": "fluid-mechanics-1-properties", "domain": "FLM", "part": 1,
 "title": "Fluid Properties and Units",
 "summary": "The six-part Fluid Mechanics module: properties, pressure, hydrostatic forces, energy, pipe flow, and momentum and flow measurement. Part 1 covers units and the fluid properties every later calculation depends on.",
 "sort_order": 8, "reading_minutes": 20,
 "videos": [
            {"title": "FE review: fluid properties", "url": "https://www.youtube.com/watch?v=XLJxeNvjyhI", "minutes": 6},
            {"title": "FE fluid mechanics review session (whole module, optional)", "url": "https://www.youtube.com/watch?v=XqjfnpqGWS0", "minutes": 115}],
 "quiz": {"name": "Fluid Mechanics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on fluid mechanics, about 3 minutes each"}}
---
Fluid Mechanics is worth about **6–9 questions** on the FE Civil exam. It is also the foundation for the hydraulics and hydrology questions in Water Resources and Environmental Engineering, so it pays off twice.

This module has **six parts**, each about 20 minutes, followed by a 25-question quiz:

1. **Fluid properties and units** (this part)
2. Pressure and manometers
3. Hydrostatic forces and buoyancy
4. Continuity, energy, and Bernoulli
5. Pipe flow, friction, and minor losses
6. Momentum and flow measurement

> **How to study.** Keep the *FE Reference Handbook* open (Fluid Mechanics chapter) and find every equation in it as you go. On exam day you'll search that PDF, so practice finding things in it now. Try each **Check yourself** problem before opening the answer.

## 1.1 Units: the source of most wrong answers

The FE uses both SI and U.S. customary (USCS) units. Most wrong answer choices on the exam come from unit slips, not wrong theory.

| Quantity | SI | USCS |
|---|---|---|
| Force | newton, N = kg·m/s² | pound-force, lbf |
| Mass | kilogram, kg | slug = lbf·s²/ft (1 slug = 32.2 lbm) |
| Pressure | pascal, Pa = N/m² | lbf/ft² (psf) or lbf/in² (psi) |
| Gravity, \(g\) | 9.81 m/s² | 32.2 ft/s² |

Conversions you will use constantly:

* 1 psi = 144 psf. 1 ft³ = 7.48 gal. 1 cfs = 448.8 gpm. 1 MGD = 1.547 cfs.
* 1 m³ = 1,000 L. 1 kPa = 1,000 Pa. 1 MPa = 1,000 kPa.
* Standard atmosphere: 101.3 kPa = 14.7 psi = 760 mm Hg = 10.33 m of water = 33.9 ft of water.

<div class="watch" markdown="1">
**Watch out:** the pound-mass (lbm) is not the slug. If you use slugs, \(F = ma\) works directly with no \(g_c\). FE problems in fluids are almost always set up to use slugs or weights (lbf).
</div>

## 1.2 Density, specific weight, and specific gravity

\[\rho = \frac{m}{V} \qquad \gamma = \rho g \qquad SG = \frac{\rho}{\rho_w} = \frac{\gamma}{\gamma_w}\]

For water at about 4–20°C use \(\rho_w = 1000\ \text{kg/m}^3\), \(\gamma_w = 9.81\ \text{kN/m}^3\) (SI), or \(\rho_w = 1.94\ \text{slug/ft}^3\), \(\gamma_w = 62.4\ \text{lbf/ft}^3\) (USCS). The Handbook has a table of water properties against temperature if a problem gives a temperature.

> **Example 1.1.** Mercury has SG = 13.6. Find its density and specific weight in both unit systems.
>
> SI: \(\rho = 13.6(1000) = 13{,}600\ \text{kg/m}^3\), and \(\gamma = 13.6(9.81) = 133.4\ \text{kN/m}^3\).
>
> USCS: \(\gamma = 13.6(62.4) = 848.6\ \text{lbf/ft}^3\), and \(\rho = 13.6(1.94) = 26.4\ \text{slug/ft}^3\).

**Check yourself 1.1.** Glycerin has a density of 1,260 kg/m³. What are its specific gravity and specific weight?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(SG = 1260/1000 = 1.26\), and \(\gamma = \rho g = 1260(9.81) = 12{,}360\ \text{N/m}^3 = 12.4\ \text{kN/m}^3\).
</details>

**Check yourself 1.2.** An oil has SG = 0.85. Find its specific weight (lbf/ft³) and density (slug/ft³).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\gamma = 0.85(62.4) = 53.0\ \text{lbf/ft}^3\), and \(\rho = 0.85(1.94) = 1.65\ \text{slug/ft}^3\).
</details>

## 1.3 Viscosity

Viscosity is a fluid's resistance to shearing. A fluid sticks to every solid surface it touches (the **no-slip condition**), so a velocity gradient forms near walls. For a **Newtonian fluid** (water, air, oils), shear stress is proportional to that gradient:

\[\tau = \mu \frac{dv}{dy}\]

For a thin film between a fixed surface and a plate moving at speed \(U\), the profile is linear and \(\tau = \mu U / h\).

| | Symbol | SI units | Other units |
|---|---|---|---|
| Dynamic (absolute) viscosity | \(\mu\) | Pa·s = N·s/m² | poise: 1 P = 0.1 Pa·s; USCS lbf·s/ft² |
| Kinematic viscosity | \(\nu = \mu / \rho\) | m²/s | stokes: 1 St = 10⁻⁴ m²/s; USCS ft²/s |

Water at 20°C: \(\mu \approx 1.0 \times 10^{-3}\ \text{Pa}\cdot\text{s}\) and \(\nu \approx 1.0 \times 10^{-6}\ \text{m}^2/\text{s}\).

**Temperature matters, in opposite ways.** A liquid's viscosity *decreases* as it warms (warm honey flows easily). A gas's viscosity *increases* as it warms.

**Non-Newtonian fluids** don't follow \(\tau = \mu\,dv/dy\). A *Bingham plastic* (thick sludge, drilling mud, toothpaste) does not flow until the shear stress exceeds a yield stress. Treatment-plant sludges behave this way.

> **Example 1.2 (USCS).** A plate with an area of 2 ft² slides at 3 ft/s over a 0.02-in. oil film with \(\mu = 0.002\ \text{lbf}\cdot\text{s/ft}^2\). Find the force.
>
> Convert the gap: \(h = 0.02/12 = 0.001667\ \text{ft}\).
>
> \(\tau = \mu U/h = 0.002(3)/0.001667 = 3.6\ \text{lbf/ft}^2\), so \(F = \tau A = 3.6(2) = 7.2\ \text{lbf}\).

**Check yourself 1.3.** An oil has \(\mu = 1.5\) poise and SG = 0.90. Find \(\mu\) in Pa·s and \(\nu\) in m²/s and in stokes.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\mu = 1.5(0.1) = 0.15\ \text{Pa}\cdot\text{s}\). Then \(\nu = \mu/\rho = 0.15/900 = 1.67 \times 10^{-4}\ \text{m}^2/\text{s} = 1.67\ \text{St}\).
</details>

## 1.4 Surface tension and capillarity

Molecules at a liquid surface are pulled inward, so the surface behaves like a stretched membrane with tension \(\sigma\) (force per unit length, N/m). Water at 20°C has \(\sigma \approx 0.0728\ \text{N/m}\).

**Capillary rise** in a tube of diameter \(d\). The vertical surface tension force around the perimeter, \(\sigma \cos\theta\,(\pi d)\), holds up the weight of the raised column, \(\gamma (\pi d^2/4) h\):

\[h = \frac{4\sigma\cos\theta}{\gamma d}\]

For clean glass and water, the contact angle \(\theta \approx 0°\). For mercury on glass, \(\theta \approx 130°\), so \(\cos\theta < 0\) and the mercury is *depressed* below the outside level.

**Pressure inside a droplet:** \(\Delta p = 4\sigma/d\). A soap bubble has two surfaces, so \(\Delta p = 8\sigma/d\).

> **Example 1.3.** How high does water rise in a clean 2-mm glass tube?
>
> \(h = 4(0.0728)(1)/[(9810)(0.002)] = 0.0148\ \text{m} = 14.8\ \text{mm}\).
>
> This is why piezometer and manometer tubes should be at least about 10 mm across: narrow tubes read high.

## 1.5 Vapor pressure and cavitation

A liquid boils when its pressure falls to its **vapor pressure**, \(p_v\). For water, \(p_v \approx 2.34\ \text{kPa}\) (absolute) at 20°C and 101.3 kPa at 100°C.

In a pipe or pump, pressure can drop below \(p_v\) where velocity is high or elevation is high: at a pump inlet, a siphon crest, or a valve throat. Vapor bubbles form and then collapse violently downstream. This **cavitation** pits metal surfaces and cuts pump performance. You'll see it again as NPSH (net positive suction head) in pump problems.

<div class="watch" markdown="1">
**Watch out:** vapor pressure is an *absolute* pressure. Convert gauge pressures to absolute before comparing: \(p_{abs} = p_{gauge} + p_{atm}\).
</div>

## 1.6 Compressibility

The **bulk modulus** \(E_v\) measures how hard a fluid is to compress:

\[E_v = -\frac{\Delta p}{\Delta V/V}\]

For water, \(E_v \approx 2.2\ \text{GPa}\) (about 320,000 psi), so liquids are treated as incompressible in almost every FE problem. Compressibility does matter in one civil engineering problem: **water hammer**. The speed of a pressure wave in water is

\[c = \sqrt{E_v/\rho} = \sqrt{2.2 \times 10^9/1000} \approx 1{,}480\ \text{m/s}\]

and suddenly stopping flow at velocity \(V\) raises the pressure by about \(\Delta p = \rho c V\) (in a rigid pipe).

> **Example 1.4.** A valve at the end of a long pipeline closes suddenly while water flows at 2 m/s.
>
> \(\Delta p = \rho c V = (1000)(1483)(2) = 2.97 \times 10^6\ \text{Pa} \approx 3.0\ \text{MPa}\).
>
> That is about 30 atmospheres, which is why valves on long mains are closed slowly.

## 1.7 Gases: the ideal gas law

For air and other gases, density depends on pressure and temperature:

\[p = \rho R T\]

Here \(p\) and \(T\) are **absolute**, and \(R = 287\ \text{J/(kg}\cdot\text{K)}\) for air (1,716 ft·lbf/(slug·°R)).

> **Example 1.5.** Find the density of air at 20°C and standard atmospheric pressure.
>
> \(\rho = p/(RT) = 101{,}300/[(287)(293.15)] = 1.20\ \text{kg/m}^3\).
>
> You'll use this value in Pitot-tube problems with air.

**Check yourself 1.4.** A valve stops water flowing at 1.2 m/s in a rigid pipe. Using \(c = 1{,}483\ \text{m/s}\), what is the water hammer pressure rise?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\Delta p = \rho c V = (1000)(1483)(1.2) = 1.78 \times 10^6\ \text{Pa} = 1.78\ \text{MPa}\).
</details>

## Key points of Part 1

* Write units on every number. Watch for mm vs. m, kPa vs. Pa, and \(\rho\) vs. \(\gamma\).
* \(\gamma = \rho g\) and \(SG = \rho/\rho_w\). Water: 9.81 kN/m³ or 62.4 lbf/ft³.
* \(\tau = \mu\,dv/dy\) and \(\nu = \mu/\rho\). Know poise and stokes.
* Capillary rise: \(h = 4\sigma\cos\theta/(\gamma d)\).
* Vapor pressure and the ideal gas law use **absolute** pressure.
