---
{"slug": "transportation-1-horizontal-curves", "domain": "TRAN", "part": 1,
 "title": "Horizontal Curves and Superelevation",
 "summary": "The six-part Transportation Engineering module: horizontal curves, vertical curves and sight distance, traffic flow, intersections, pavements, and planning and safety. Part 1 covers circular curve elements, stationing, deflection angles, superelevation, runoff and spirals, and sightline offsets.",
 "sort_order": 13, "reading_minutes": 20,
 "videos": [],
 "quiz": {"name": "Transportation Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on transportation engineering, about 3 minutes each"}}
---
Transportation Engineering is worth about **11–17 questions** on the FE Civil exam. The NCEES specification lists five topics:
- geometric design (horizontal and vertical curves, sight distance, superelevation, intersections and interchanges)
- pavement system design
- traffic capacity and flow theory
- traffic control devices
- transportation planning (travel forecasting, safety, trip generation)

Most questions use one equation from the transportation section of the *FE Reference Handbook*. The skill is choosing the right equation and getting the units right: mph or ft/s, percent or decimal, stations or feet.

This module has **six parts**, followed by a 25-question quiz:

1. **Horizontal curves and superelevation** (this part)
2. Vertical curves and sight distance
3. Traffic flow and capacity
4. Intersections and traffic control
5. Pavement design
6. Planning and safety

<div class="watch" markdown="1">
**How to study**

1. **Open the *FE Reference Handbook*** to the transportation section as you read: the horizontal curve formulas, the superelevation equation and the sight-distance relations are all there.
2. **Sketch the curve** for every geometry problem: PC, PI, PT, the tangents and Δ. Most mistakes come from adding the wrong length to the wrong station.
3. **Watch your units.** In these formulas V is in mph, e and f are decimals, and stations are 100 ft.
4. **Try each Check yourself problem** before opening the answer.
</div>

## 1.1 Elements of a circular curve

A simple horizontal curve is a circular arc joining two tangents. The tangents meet at the **PI** (point of intersection), and the curve runs from the **PC** (point of curvature) to the **PT** (point of tangency). The deflection angle Δ between the tangents equals the central angle of the arc.

![Circular curve: back and ahead tangents meeting at the PI with deflection angle Δ; arc from PC to PT with radius R from center O; tangent length T, arc length L, long chord LC, external distance E from the PI to the arc, and middle ordinate M from the arc to the chord.](/static/figures/tran/les-curve-elements.svg)

| Element | Formula |
|---|---|
| Tangent length | \(T = R\tan\dfrac{\Delta}{2}\) |
| Length of curve | \(L = \dfrac{\pi R\Delta}{180^\circ} = 100\dfrac{\Delta}{D}\) |
| Long chord | \(LC = 2R\sin\dfrac{\Delta}{2}\) |
| External distance | \(E = R\left[\dfrac{1}{\cos(\Delta/2)} - 1\right]\) |
| Middle ordinate | \(M = R\left[1 - \cos\dfrac{\Delta}{2}\right]\) |
| Degree of curve (arc definition) | \(D = \dfrac{5{,}729.58}{R}\), the central angle subtended by a 100 ft arc |

Highway curves use the **arc definition** of D; railroads traditionally use the chord definition, \(\sin(D/2) = 50/R\). A larger D means a sharper curve.

## 1.2 Stationing

Stations measure distance **along the alignment** in units of 100 ft: station 41+86.01 is 4,186.01 ft from the origin. The PI station is measured along the tangents, but the PT station is measured along the curve:

\[\text{PC} = \text{PI} - T, \qquad \text{PT} = \text{PC} + L\]

The PT is **not** PI + T. The two tangents (2T) are longer than the arc (L), so PI + T would overshoot.

> **Example 1.1: Curve elements and stations.** Two tangents intersect at station 45+60.00 with Δ = 28°. The curve has a radius of 1,500 ft. Find T, L, LC, E, M, D and the PC and PT stations.
>
> \[T = 1{,}500\tan 14^\circ = 373.99\ \text{ft}, \qquad L = \frac{\pi(1{,}500)(28^\circ)}{180^\circ} = 733.04\ \text{ft}\]
>
> \[LC = 2(1{,}500)\sin 14^\circ = 725.77\ \text{ft}, \qquad E = 1{,}500\left(\frac{1}{\cos 14^\circ} - 1\right) = 45.92\ \text{ft}, \qquad M = 1{,}500(1 - \cos 14^\circ) = 44.56\ \text{ft}\]
>
> \[D = \frac{5{,}729.58}{1{,}500} = 3.820^\circ\]
>
> \[\text{PC} = 4{,}560.00 - 373.99 = 4{,}186.01 \;(\text{sta } 41{+}86.01), \qquad \text{PT} = 4{,}186.01 + 733.04 = 4{,}919.05 \;(\text{sta } 49{+}19.05)\]

## 1.3 Deflection angles for layout

A curve is staked from the PC by turning **deflection angles** from the back tangent. The deflection to any point on the curve is half the central angle to that point:

\[\delta = \frac{\ell}{L}\cdot\frac{\Delta}{2} = \frac{\ell D}{200} \quad (\text{degrees, } \ell \text{ in ft from the PC})\]

The deflection to the PT is Δ/2. In Example 1.1 the first full station, 42+00, is ℓ = 13.99 ft past the PC, so \(\delta = 13.99(3.820)/200 = 0.267^\circ\) (0°16′). Each full 100 ft station after that adds D/2 = 1.910°.

## 1.4 Superelevation and side friction

A vehicle on a curve needs a centripetal force toward the center. Banking the pavement (**superelevation**, e) and tire–pavement **side friction** (f) supply it together.

![A vehicle on a pavement banked at angle θ toward the center of the curve. The weight W acts down and mV²/R acts outward; side friction acts along the pavement, and e = tan θ.](/static/figures/tran/les-superelevation.svg)

For small angles the force balance reduces to the Handbook equation:

\[e + f = \frac{V^2}{15R} \qquad (V \text{ in mph, } R \text{ in ft})\]

\[e + f = \frac{V^2}{127R} \qquad (V \text{ in km/h, } R \text{ in m; not in the handbook})\]

Here e is a decimal. The Handbook writes the same relation as \(R = \dfrac{V^2}{15(0.01e + f)}\) with e in **percent**, so 8% superelevation goes in as e = 8 there and as 0.08 here.

The minimum radius for a design speed uses the maximum superelevation and the maximum design side friction factor:

\[R_{min} = \frac{V^2}{15(e_{max} + f_{max})}\]

Typical values:
- **emax:** 0.04–0.06 in urban areas, 0.08 in most rural areas, up to 0.12 where there is no snow and ice.
- **fmax:** falls with speed, from about 0.20 at 30 mph to 0.14 at 50 mph and 0.10 at 70 mph.

The 15 comes from \(v^2/(gR)\) with v in ft/s: \((1.467V)^2/(32.2R) = V^2/(15.0R)\). Don't mix it up with the 30 in the braking-distance formula.

> **Example 1.2: Is the curve adequate?** A rural highway with a 55 mph design speed has a curve of radius 900 ft. Use emax = 0.08 and f = 0.13.
>
> The superelevation needed is
>
> \[e = \frac{V^2}{15R} - f = \frac{55^2}{15(900)} - 0.13 = 0.224 - 0.13 = 0.094\]
>
> This is more than emax = 0.08, so the curve is too sharp. The minimum radius is
>
> \[R_{min} = \frac{55^2}{15(0.08 + 0.13)} = 960\ \text{ft}\]

> **Example 1.3: Safe speed.** A curve has R = 700 ft and e = 0.06. With f = 0.15:
>
> \[V = \sqrt{15R(e + f)} = \sqrt{15(700)(0.21)} = 47.0\ \text{mph}\]

In SI, a 100 km/h curve with e = 0.08 and f = 0.12 needs \(R = 100^2/[127(0.20)] = 394\) m.

## 1.5 Superelevation transition and spirals

The cross section changes from the normal crown to full superelevation over two lengths:
- **Tangent runout** \(L_t\): removes the adverse crown, from \(-e_{NC}\) to 0 on the outside lane.
- **Superelevation runoff** \(L_r\): rotates the pavement from 0 to full e.

AASHTO limits the **relative gradient** Δ, the slope of the pavement edge relative to the centerline, to about 0.50% at 50 mph and 0.45% at 60 mph:

\[L_r = \frac{(w n_1)e_d}{\Delta}b_w, \qquad L_t = \frac{e_{NC}}{e_d}L_r\]

Here w is the lane width, \(n_1\) the number of lanes rotated, and \(b_w\) an adjustment factor (1.0 for one lane). For one 12 ft lane rotated to \(e_d\) = 6% at Δ = 0.50%:

\[L_r = \frac{12(1)(6)}{0.50} = 144\ \text{ft}, \qquad L_t = \frac{2}{6}(144) = 48\ \text{ft}\]

Normally about two-thirds of the runoff is on the tangent and one-third on the curve.

**Spiral (transition) curves** replace that compromise. The radius changes gradually from infinity to R, so the centripetal acceleration builds up smoothly and the runoff fits within the spiral. A common minimum length is

\[L_s = \frac{3.15V^3}{RC}\]

where C is the rate of increase of centripetal acceleration, 1–3 ft/s³ (the Handbook says to use 1 ft/s³ unless a problem states otherwise). At 60 mph, R = 1,200 ft and C = 2, \(L_s = 3.15(60)^3/[1{,}200(2)] = 284\) ft.

## 1.6 Horizontal sightline offset

Buildings, cut slopes or trees on the inside of a curve can block the driver's view. The **horizontal sightline offset** (HSO) is the clear distance needed from the center of the inside lane to the obstruction, so that the stopping sight distance S is available around the curve:

![Plan view of a curve: the sightline is a chord from the driver to the object, both on the center of the inside lane (radius R). The middle ordinate M from the lane centerline to the chord is the clear distance needed; an obstruction must lie outside it.](/static/figures/tran/les-sightline.svg)

\[HSO = R\left[1 - \cos\left(\frac{28.65S}{R}\right)\right]\]

Here R is the radius to the **center of the inside lane**, and 28.65S/R is in **degrees**: half the central angle subtended by an arc of length S. This is the middle-ordinate formula with \(\Delta/2 = 28.65S/R\).

> **Example 1.4.** A curve has R = 1,100 ft to the center of the inside lane, and the stopping sight distance is 450 ft.
>
> \[HSO = 1{,}100\left[1 - \cos\left(\frac{28.65(450)}{1{,}100}\right)\right] = 1{,}100(1 - \cos 11.72^\circ) = 22.9\ \text{ft}\]
>
> Nothing taller than about 2 ft may stand within 22.9 ft of the inside-lane center. If a building is closer, lower the speed, flatten the curve or move the obstruction.

If the sightline is longer than the curve, the formula no longer applies; FE problems almost always have S < L.

## 1.7 Intersections and interchanges

These are mostly conceptual on the exam.
- **Intersections:** keep the crossing angle near 90° (at least 60°), give drivers enough intersection sight distance (Part 2), and use turning lanes and channelization to separate conflicts.
- **Diamond interchange:** compact and cheap. Left turns on the crossroad need signals or stop control.
- **Partial cloverleaf:** loops in some quadrants remove some left turns.
- **Full cloverleaf:** needs no signals, but causes **weaving** between the loops. Collector-distributor roads take that weaving off the freeway.
- **Directional and single-point (SPUI):** these handle heavy turning volumes, at higher cost.

## Check yourself

**1.** Two tangents meet at station 18+75.40 with Δ = 24°. The curve radius is 2,000 ft. Find the PC and PT stations.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(T = 2{,}000\tan 12^\circ = 425.11\) ft and \(L = \pi(2{,}000)(24)/180 = 837.76\) ft.

PC = 1,875.40 − 425.11 = **14+50.29**. PT = 1,450.29 + 837.76 = **22+88.05**.
</details>

**2.** A curve has D = 4° (arc definition), e = 0.08 and a side friction factor of 0.12. What is the highest speed it can handle?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(R = 5{,}729.58/4 = 1{,}432.4\) ft, so \(V = \sqrt{15(1{,}432.4)(0.20)} = \) **65.6 mph**.
</details>

**3.** An obstruction is near the inside of a curve with R = 650 ft to the inside-lane center. The required stopping sight distance is 300 ft. How far from the inside-lane center must the obstruction be?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(28.65(300)/650 = 13.22^\circ\), so \(HSO = 650(1 - \cos 13.22^\circ) = \) **17.2 ft**.
</details>

## Key points of Part 1

- \(T = R\tan(\Delta/2)\), \(L = \pi R\Delta/180\), \(LC = 2R\sin(\Delta/2)\), \(E = R[\sec(\Delta/2) - 1]\), \(M = R[1 - \cos(\Delta/2)]\). Arc definition: \(D = 5{,}729.58/R\).
- PC = PI − T; **PT = PC + L**, not PI + T.
- Deflection angle from the PC = \(\ell D/200\); to the PT it is Δ/2.
- \(e + f = V^2/(15R)\) with V in mph (\(V^2/127R\) in SI). Use \(e_{max}\) and \(f_{max}\) for \(R_{min}\). e and f are decimals.
- Runoff \(L_r = (wn_1)e_d b_w/\Delta\); spirals \(L_s = 3.15V^3/(RC)\).
- \(HSO = R[1 - \cos(28.65S/R)]\), with R to the center of the inside lane and the angle in degrees.

Next: [Part 2, Vertical curves and sight distance](/subjects/transportation-2-vertical-curves-sight-distance/).
