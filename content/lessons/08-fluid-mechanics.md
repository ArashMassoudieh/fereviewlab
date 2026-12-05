---
{"slug": "fluid-mechanics", "domain": "FLM", "title": "Fluid Mechanics",
 "summary": "Fluid properties, pressure and hydrostatic forces, buoyancy, continuity and the energy equation, pipe friction, momentum, and flow measurement.",
 "sort_order": 8, "reading_minutes": 40,
 "videos": [],
 "quiz": {"name": "Fluid Mechanics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on fluid mechanics, about 3 minutes each"}}
---
Fluid Mechanics is worth about **6–9 questions** on the FE Civil exam. It also underpins Hydraulics and Hydrologic Systems in the Water Resources area, so time spent here counts twice. Every equation below is in the *FE Reference Handbook* (Fluid Mechanics chapter). Practice finding each one there: on exam day you'll search the PDF, not recall from memory.

> **How to use this lesson.** Read a section, work its example without looking at the solution, then check. When you finish, take the 25-question quiz. You'll see a full solution for every question, and the wrong choices show the mistake that leads to each one.

## 1. Fluid properties

| Property | Symbol | Definition | Water at ~20°C |
|---|---|---|---|
| Density | \(\rho\) | mass / volume | 1000 kg/m³ (1.94 slug/ft³) |
| Specific weight | \(\gamma = \rho g\) | weight / volume | 9.81 kN/m³ (62.4 lbf/ft³) |
| Specific gravity | \(SG = \rho/\rho_w\) | compared with water at 4°C | 1.0 |
| Dynamic viscosity | \(\mu\) | resistance to shear | \(1.0 \times 10^{-3}\) Pa·s |
| Kinematic viscosity | \(\nu = \mu/\rho\) | | \(1.0 \times 10^{-6}\) m²/s |
| Surface tension | \(\sigma\) | force per unit length | 0.0728 N/m |
| Bulk modulus | \(E_v\) | \(-\Delta p / (\Delta V/V)\) | 2.2 GPa |

**Newton's law of viscosity.** For a Newtonian fluid the shear stress is proportional to the velocity gradient. With a thin film and a linear profile:

\[\tau = \mu \frac{dv}{dy} \approx \mu \frac{U}{h}\]

**Capillary rise** in a tube of diameter \(d\):

\[h = \frac{4\sigma\cos\theta}{\gamma d}\]

> **Example 1.1.** Oil with SG = 0.90 and \(\mu = 0.29\) Pa·s. Find \(\nu\).
>
> \(\rho = 0.90(1000) = 900\) kg/m³, so \(\nu = 0.29/900 = 3.22 \times 10^{-4}\ \text{m}^2/\text{s}\).

**Watch out:** \(\mu\) (Pa·s) and \(\nu\) (m²/s) are easy to mix up. Check the units the problem gives you.

## 2. Fluid statics

### Pressure at a depth

In a fluid at rest, pressure increases linearly with depth:

\[p = p_0 + \gamma h\]

Use **gauge pressure** (atmosphere = 0) unless the problem asks for absolute. Through layered fluids, add \(\gamma_i h_i\) for each layer.

![Layered tank](/static/figures/flm/flm-layered-tank.svg)

> **Example 2.1.** In the tank above, \(p_B = (0.80)(9.81)(2) + (9.81)(3) = 15.7 + 29.4 = 45.1\) kPa (gauge).

### Manometers

Walk through the manometer from one point to another. **Add** \(\gamma h\) going **down** and **subtract** going **up**. Pressures at the same elevation in the same continuous fluid are equal.

![U-tube manometer](/static/figures/flm/flm-manometer.svg)

For the U-tube above: \(p_A + \gamma_w(0.25) - \gamma_{Hg}(0.40) = 0\).

For a **differential manometer** with the same fluid (density \(\rho\)) above the gauge fluid (\(\rho_m\)) on both sides:

\[p_1 - p_2 = (\gamma_m - \gamma)\,\Delta h = \gamma (SG_m - SG)\,\Delta h\]

### Forces on submerged plane surfaces

The resultant force equals the pressure at the **centroid** times the area:

\[F = \gamma h_c A\]

It acts at the **center of pressure**, below the centroid (measured along the plane from the free surface):

\[y_{cp} = y_c + \frac{I_c}{y_c A}\]

For a rectangle \(b\) wide and \(h\) tall, \(I_c = bh^3/12\). If the rectangle starts at the free surface, the pressure diagram is a triangle and the force acts at \(2h/3\) below the surface.

![Vertical gate](/static/figures/flm/flm-vertical-gate.svg)

> **Example 2.2.** The gate above is 2 m wide: \(h_c = 2.5\) m, \(A = 6\) m², so \(F = 9.81(2.5)(6) = 147\) kN. It acts at \(y_{cp} = 2.5 + (2 \cdot 3^3/12)/(2.5 \cdot 6) = 2.80\) m below the surface.

For **hinged gates**, find \(F\) and \(y_{cp}\) first, then take moments about the hinge.

### Buoyancy

**Archimedes:** the buoyant force equals the weight of the fluid displaced, \(F_B = \gamma_{fluid} V_{displaced}\).

* A **floating** body displaces its own weight. For an upright prism, the submerged fraction of its height equals \(SG_{body}/SG_{fluid}\).
* Weighing a body in air and in water gives \(F_B = W_{air} - W_{water}\), so \(SG = W_{air}/F_B\).

## 3. Continuity and the energy equation

**Continuity** (incompressible, steady):

\[Q = A_1 V_1 = A_2 V_2\]

Since \(A \propto D^2\), halving the diameter makes the velocity four times larger.

**Energy equation** (head form), from point 1 to point 2:

\[\frac{p_1}{\gamma} + \frac{V_1^2}{2g} + z_1 + h_p = \frac{p_2}{\gamma} + \frac{V_2^2}{2g} + z_2 + h_t + h_L\]

With no pump, no turbine, and no losses this is **Bernoulli's equation**. At an open reservoir surface, \(p = 0\) (gauge) and \(V \approx 0\).

![Contraction](/static/figures/flm/flm-contraction.svg)

> **Example 3.1.** \(Q = 0.05\) m³/s, \(D_1 = 200\) mm, \(D_2 = 100\) mm, \(p_1 = 200\) kPa. Then \(V_1 = 1.59\) m/s, \(V_2 = 6.37\) m/s, and
> \(p_2 = 200 - \tfrac{1000}{2}(6.37^2 - 1.59^2)/1000 = 181\) kPa.

**Pumps and turbines:** power delivered to the fluid is \(\gamma Q h_p\). The pump's input power is \(\gamma Q h_p / \eta\). A turbine's output is \(\eta\,\gamma Q h_t\).

**EGL and HGL:** the hydraulic grade line is at \(z + p/\gamma\). The energy grade line is higher by the velocity head \(V^2/2g\). Both slope down in the flow direction at the rate of the head loss.

![EGL and HGL](/static/figures/flm/flm-egl-hgl.svg)

## 4. Pipe flow and friction

**Reynolds number:**

\[Re = \frac{VD}{\nu} = \frac{\rho V D}{\mu}\]

The flow is laminar for \(Re < 2{,}100\) and turbulent above about 4,000.

**Darcy–Weisbach head loss:**

\[h_f = f\,\frac{L}{D}\,\frac{V^2}{2g}\]

* **Laminar:** \(f = 64/Re\). No Moody diagram needed.
* **Turbulent:** read \(f\) from the Moody diagram using \(Re\) and the relative roughness \(\varepsilon/D\).

**Minor losses** (fittings, entrances, exits): \(h_m = K\,V^2/2g\). A sharp-edged entrance has \(K \approx 0.5\), and an exit into a reservoir has \(K = 1.0\).

> **Example 4.1.** \(L = 500\) m, \(D = 0.30\) m, \(V = 2\) m/s, \(f = 0.020\):
> \(h_f = 0.020(500/0.30)(2^2/19.62) = 6.80\) m.

**Watch out:** the Fanning friction factor is one-quarter of the Darcy factor. The FE Handbook's Moody diagram gives the Darcy \(f\).

## 5. Impulse and momentum

For steady flow, the net force on the fluid in a control volume equals the momentum flux out minus the momentum flux in:

\[\sum \vec F = \rho Q\,(\vec V_{out} - \vec V_{in})\]

The force *on the vane or plate* is equal and opposite.

| Situation | Force in the jet direction |
|---|---|
| Jet normal to a fixed flat plate | \(\rho Q V\) |
| Jet turned through angle \(\theta\) by a fixed vane | \(\rho Q V (1 - \cos\theta)\) |
| Jet reversed 180° (cup) | \(2\rho Q V\) |
| Moving vane at speed \(v\) | replace \(V\) with \((V - v)\) |

![Jet on a vane](/static/figures/flm/flm-vane.svg)

For a vane, also find the perpendicular component \(\rho Q V \sin\theta\). The resultant is \(\sqrt{F_x^2 + F_y^2}\).

## 6. Flow measurement

| Device | Equation |
|---|---|
| Pitot-static tube | \(V = \sqrt{2(p_0 - p_s)/\rho}\) |
| Pitot tube with a manometer | \(V = \sqrt{2g\,\Delta h\,(SG_m/SG - 1)}\) |
| Orifice from a tank (Torricelli) | \(Q = C A_0 \sqrt{2gh}\) |
| Venturi meter | \(Q = \dfrac{C_v A_2}{\sqrt{1 - (A_2/A_1)^2}}\sqrt{2g\left(\dfrac{p_1}{\gamma} + z_1 - \dfrac{p_2}{\gamma} - z_2\right)}\) |

![Venturi meter](/static/figures/flm/flm-venturi.svg)

Typical coefficients: a sharp-edged orifice \(C \approx 0.61\)–0.62, a Venturi meter \(C_v \approx 0.98\)–0.99.

## Exam strategy for this topic

1. **Sketch and label** before you write equations: datum, points 1 and 2, known values.
2. **Units first.** Most wrong FE answers come from mm vs. m, kPa vs. Pa, or \(\rho\) vs. \(\gamma\). The quiz's wrong choices are built from exactly these slips.
3. **Check the regime** (Re) before choosing a friction factor.
4. **Use the Handbook search** for "manometer", "center of pressure", "Venturi", and "Moody". Know where each one is.
5. **Budget about 3 minutes per question.** If you're stuck, flag it and move on.

When you're ready, start the quiz. It has 25 questions in 75 minutes, close to real exam pace.
