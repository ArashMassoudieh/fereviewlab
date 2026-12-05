---
{"slug": "fluid-mechanics-3-hydrostatic-forces", "domain": "FLM", "part": 3,
 "title": "Hydrostatic Forces and Buoyancy",
 "summary": "Forces on plane and curved submerged surfaces, the center of pressure, hinged gates, buoyancy, and floating stability.",
 "sort_order": 8, "reading_minutes": 25,
 "videos": [
            {"title": "FE problem: force on a submerged slanted gate", "url": "https://www.youtube.com/watch?v=uyCvfg23Jk0", "minutes": 16},
            {"title": "FE review: buoyancy and Archimedes' principle", "url": "https://www.youtube.com/watch?v=C8oGVRwmDJA", "minutes": 18}],
 "quiz": {"name": "Fluid Mechanics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on fluid mechanics, about 3 minutes each"}}
---
Gates, dam faces, tank walls, and floating structures are classic civil engineering problems. This part gives you two ways to find hydrostatic forces (formula and pressure prism) and the rules for curved surfaces and buoyancy.

## 3.1 Force on a plane surface

The pressure on a submerged flat surface grows linearly with depth. The resultant force equals the **pressure at the centroid** times the area, whatever the surface's orientation:

\[F = p_c A = \gamma h_c A\]

Here \(h_c\) is the *vertical depth* of the centroid below the free surface. If there is gas pressure \(p_0\) above the liquid, use \(F = (p_0 + \gamma h_c)A\).

The force does **not** act at the centroid. Because the deeper part is pushed harder, it acts lower, at the **center of pressure**. Measured *along the plane* (the \(y\)-direction, from where the plane meets the free surface):

\[y_{cp} = y_c + \frac{I_c}{y_c A}\]

\(I_c\) is the second moment of area about the horizontal axis through the centroid. The Handbook lists it for common shapes:

| Shape | Area | \(I_c\) (about the horizontal centroidal axis) |
|---|---|---|
| Rectangle, width \(b\), height \(h\) | \(bh\) | \(bh^3/12\) |
| Circle, diameter \(d\) | \(\pi d^2/4\) | \(\pi d^4/64\) |
| Triangle, base \(b\), height \(h\) | \(bh/2\) | \(bh^3/36\) |

For a **vertical** surface, \(y\) and \(h\) are the same thing. For an **inclined** surface at angle \(\theta\) to the horizontal, \(h_c = y_c \sin\theta\).

<div class="watch" markdown="1">
**Watch out:** the center-of-pressure formula needs \(y\) measured from the line where the plane, extended, cuts the free surface. It is not measured from the top of the gate.
</div>

> **Example 3.1 (circular hatch).** A vertical circular hatch 1 m in diameter has its center 3 m below the water surface. Find the force and its location.
>
> \(A = \pi(1)^2/4 = 0.785\ \text{m}^2\), so \(F = 9.81(3)(0.785) = 23.1\ \text{kN}\).
>
> \(I_c = \pi(1)^4/64 = 0.0491\ \text{m}^4\), so \(y_{cp} = 3 + 0.0491/[(3)(0.785)] = 3.021\ \text{m}\) below the surface.
>
> The deeper and smaller the surface, the closer \(y_{cp}\) is to \(y_c\).

## 3.2 The pressure prism

For rectangles (the most common gate shape), it is often faster to draw the pressure distribution. The force is the volume of the **pressure prism** (the area of the pressure diagram times the gate width), and it acts through the prism's centroid.

![Pressure prism](/static/figures/flm/les-pressure-prism.svg)

* A gate starting at the free surface has a **triangular** pressure diagram: \(F = \tfrac{1}{2}\gamma H \cdot H \cdot b\), acting \(2H/3\) below the surface.
* A gate entirely below the surface has a **trapezoidal** diagram. Split it into a rectangle and a triangle, and take moments to locate the resultant.

> **Example 3.2.** A vertical rectangular gate 1.2 m wide extends from 2 m to 4 m below the surface. Find the force and its location.
>
> Pressures: \(p_{top} = 9.81(2) = 19.6\ \text{kPa}\) and \(p_{bottom} = 9.81(4) = 39.2\ \text{kPa}\).
>
> \(F = \tfrac{1}{2}(19.6 + 39.2)(2)(1.2) = 70.6\ \text{kN}\).
>
> Check with the formula: \(y_{cp} = 3 + (1.2 \cdot 2^3/12)/[(3)(2.4)] = 3.11\ \text{m}\) deep. The trapezoid centroid gives the same answer.

## 3.3 Inclined surfaces

![Inclined gate](/static/figures/flm/les-inclined-gate.svg)

> **Example 3.3.** A rectangular gate 1 m wide and 3 m long (along the slope) is inclined at 60° to the horizontal, with its top edge at the free surface. Find the force and its location.
>
> Along the slope, \(y_c = 1.5\ \text{m}\). Vertically, \(h_c = 1.5\sin 60° = 1.30\ \text{m}\).
>
> \(F = \gamma h_c A = 9.81(1.30)(3 \times 1) = 38.2\ \text{kN}\).
>
> \(y_{cp} = 1.5 + (1 \cdot 3^3/12)/[(1.5)(3)] = 2.0\ \text{m}\) along the slope, which is \(2L/3\), as expected for a triangular distribution.

## 3.4 Hinged gates

Most gate problems ask for a holding force, not the water force. The procedure is always the same:

1. Find \(F\) and its line of action, \(y_{cp}\).
2. Draw the gate as a free body: water force, hinge reactions, stop or support force, and the gate's weight if it's given.
3. **Take moments about the hinge.** This eliminates the unknown hinge reactions.

The quiz has a hinged-gate question. Use exactly this approach.

**Check yourself 3.1.** A vertical square gate 1.5 m × 1.5 m has its top edge 2 m below the water surface. Find the force and the depth of the center of pressure.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(h_c = 2 + 0.75 = 2.75\ \text{m}\) and \(A = 2.25\ \text{m}^2\), so \(F = 9.81(2.75)(2.25) = 60.7\ \text{kN}\).

\(y_{cp} = 2.75 + (1.5 \cdot 1.5^3/12)/[(2.75)(2.25)] = 2.75 + 0.068 = 2.82\ \text{m}\).
</details>

**Check yourself 3.2 (USCS).** A vertical rectangular gate 4 ft wide and 6 ft tall has its top edge at the water surface. Find the force and where it acts.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(F = \gamma h_c A = 62.4(3)(24) = 4{,}490\ \text{lbf}\), acting \(2(6)/3 = 4\ \text{ft}\) below the surface.
</details>

## 3.5 Curved surfaces

On a curved surface the pressures point in different directions, so work with components:

* **Horizontal component** \(F_H\) = the force on the surface's **vertical projection**. Use the plane-surface formula on that projected rectangle, and it acts at that rectangle's center of pressure.
* **Vertical component** \(F_V\) = the **weight of the fluid directly above** the curved surface, up to the free surface. It acts through that volume's centroid. If the fluid is below the surface instead, \(F_V\) equals the weight of the *imaginary* fluid that would fill the space above, and it points upward.

Because pressure is always normal to the surface, the resultant on a circular surface passes through the **center of the circle**.

![Quarter-circle gate](/static/figures/flm/les-curved-gate.svg)

> **Example 3.4.** The quarter-circle gate shown has radius 2 m and width 3 m. Its center O is at the free surface, and water sits above the gate. Find the resultant force.
>
> Horizontal: the vertical projection is 2 m tall and 3 m wide, with its centroid 1 m deep. \(F_H = 9.81(1)(2 \times 3) = 58.9\ \text{kN}\).
>
> Vertical: the water above the gate is a quarter cylinder. \(F_V = 9.81\left[\pi(2)^2/4\right](3) = 92.5\ \text{kN}\), acting downward.
>
> Resultant: \(R = \sqrt{58.9^2 + 92.5^2} = 110\ \text{kN}\), at \(\tan^{-1}(92.5/58.9) = 57.5°\) below the horizontal. It passes through O.

## 3.6 Buoyancy

**Archimedes' principle:** a body in a fluid is pushed up by a force equal to the weight of the fluid it displaces, acting through the centroid of the displaced volume (the **center of buoyancy**):

\[F_B = \gamma_{fluid} V_{displaced}\]

* **Floating body:** buoyancy equals the body's weight. For an upright prism, the submerged fraction of its height is \(SG_{body}/SG_{fluid}\).
* **Weighed in water:** the apparent loss of weight is the buoyant force, so \(SG = W_{air}/(W_{air} - W_{water})\).
* **Anchored or tethered body:** add the cable tension to the force balance.

> **Example 3.5.** An open box 2 m long, 1 m wide, and 0.5 m deep weighs 6 kN. How deep does it float in fresh water, and what extra load would leave only 0.1 m of freeboard?
>
> Draft: \(d = W/(\gamma L B) = 6/[(9.81)(2)(1)] = 0.306\ \text{m}\).
>
> At 0.1 m freeboard, \(d = 0.4\ \text{m}\) and \(F_B = 9.81(2)(1)(0.4) = 7.85\ \text{kN}\), so the extra load is \(7.85 - 6 = 1.85\ \text{kN}\).

> **Example 3.6.** A spherical buoy 1 m in diameter weighs 1.5 kN and is held fully under seawater (SG = 1.025) by a vertical cable. Find the cable tension.
>
> \(F_B = (1.025)(9.81)(\pi/6)(1)^3 = 5.26\ \text{kN}\), so \(T = F_B - W = 5.26 - 1.5 = 3.76\ \text{kN}\).

## 3.7 Stability of floating bodies

* A fully **submerged** body is stable if its center of gravity G is **below** its center of buoyancy B.
* A **floating** body can be stable even with G above B, because B shifts sideways when it tilts. The test is the **metacentric height**:

\[GM = \frac{I}{V_{displaced}} - BG > 0 \quad \text{(stable)}\]

\(I\) is the second moment of the *waterline area* about the tilt axis, and \(BG\) is the distance from B up to G.

> **Example 3.7.** For the box in Example 3.5 (draft 0.306 m), with G 0.25 m above the bottom, check its stability about its long axis.
>
> \(I = (2)(1)^3/12 = 0.167\ \text{m}^4\) and \(V = (2)(1)(0.306) = 0.612\ \text{m}^3\), so \(I/V = 0.272\ \text{m}\).
>
> B is at mid-draft, 0.153 m above the bottom, so \(BG = 0.25 - 0.153 = 0.097\ \text{m}\).
>
> \(GM = 0.272 - 0.097 = 0.175\ \text{m} > 0\): stable.

**Check yourself 3.3.** A wooden log with SG = 0.70 floats in fresh water. What fraction of its volume is above the water?

<details class="check" markdown="1">
<summary>Show answer</summary>

The submerged fraction is 0.70, so **30%** is above the water.
</details>

**Check yourself 3.4.** A solid object with a volume of 0.020 m³ weighs 400 N in air. What would a scale read with the object fully submerged in water?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(F_B = 9.81(0.020) = 0.196\ \text{kN} = 196\ \text{N}\), so the scale reads \(400 - 196 = 204\ \text{N}\).
</details>

## Key points of Part 3

* \(F = \gamma h_c A\). It acts deeper, at \(y_{cp} = y_c + I_c/(y_c A)\), with \(y\) measured along the plane.
* A gate starting at the surface: triangular pressure diagram, force at \(2H/3\).
* Hinged gates: take moments about the hinge.
* Curved surfaces: \(F_H\) from the vertical projection, \(F_V\) = weight of fluid above.
* Buoyancy = weight of the displaced fluid. Floating stability needs \(GM > 0\).
