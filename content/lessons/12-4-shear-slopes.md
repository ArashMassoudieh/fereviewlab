---
{"slug": "geotechnical-4-shear-slopes", "domain": "GEO", "part": 4,
 "title": "Shear Strength and Slope Stability",
 "summary": "Mohr–Coulomb strength, the failure plane, direct shear and triaxial tests (CD, CU, UU), unconfined compression and sensitivity, then slope stability: infinite slopes with and without seepage, the φ = 0 circle, wedges, and the method of slices.",
 "sort_order": 12, "reading_minutes": 22,
 "videos": [{"title": "FE Exam Review - FE Civil - Geotechnical Engineering - Shear Strength", "url": "https://www.youtube.com/watch?v=gpxtcxxo8rA", "minutes": 11}],
 "quiz": {"name": "Geotechnical Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on geotechnical engineering, about 3 minutes each"}}
---
Soil fails in shear. The strength parameters \(c\) and \(\phi\) feed bearing capacity (Part 6), earth pressure (Part 5) and slope stability (this part). FE questions here are short: read strength parameters from test results, decide which test or which strength (drained or undrained) applies, or compute a factor of safety for a simple slope. The *FE Reference Handbook*'s geotechnical section has the Mohr–Coulomb relations, the Mohr circle at failure, and one slope equation, for a planar slip surface (Section 4.6). Infinite slopes, the φ = 0 circle and the method of slices are not in the handbook, so know them.

## 4.1 Mohr–Coulomb strength

The shear strength on a plane depends on the effective normal stress on it:

\[\tau_f = c' + \sigma'\tan\phi'\]

\(c'\) is the effective cohesion and \(\phi'\) the effective friction angle. Clean sands and normally consolidated clays have \(c' \approx 0\). Plotted on a Mohr diagram, the strength is a straight **failure envelope**, and a soil element fails when its Mohr circle touches it.

![A Mohr diagram with shear stress up and effective normal stress to the right. A straight failure envelope starts at intercept c prime and rises at angle phi prime. Two Mohr circles from two tests each just touch the envelope.](/static/figures/geo/les-shear-mohr.svg)

From the geometry of a circle touching the envelope:

\[\sigma'_1 = \sigma'_3\tan^2\!\left(45^\circ + \frac{\phi'}{2}\right) + 2c'\tan\!\left(45^\circ + \frac{\phi'}{2}\right), \qquad \sin\phi' = \frac{\sigma'_1 - \sigma'_3}{\sigma'_1 + \sigma'_3}\ (c' = 0)\]

The **failure plane** is inclined at \(\theta = 45^\circ + \phi'/2\) from the plane on which \(\sigma_1\) acts (the horizontal plane in a triaxial test).

> **Example 4.1: strength on a plane.** A soil has \(c' = 10\) kPa and \(\phi' = 30^\circ\). Find the shear strength on a plane with \(\sigma' = 150\) kPa, and the failure plane angle.
>
> \[\tau_f = 10 + 150\tan 30^\circ = 10 + 86.6 = 96.6\ \text{kPa}, \qquad \theta = 45^\circ + 15^\circ = 60^\circ\]

Use **effective** stresses. Pore water carries no shear, so the strength depends on \(\sigma' = \sigma - u\). Higher pore pressure means lower strength, which is why slopes fail after rain.

## 4.2 Laboratory shear tests

### Direct shear

A box split horizontally is sheared along a forced horizontal plane under a normal stress. Each test gives one point \((\sigma'_n, \tau_f)\); two or three tests define the envelope. It is drained, quick and simple, and best for sands.

> **Example 4.2: direct shear.** Two tests on a soil give \(\tau_f = 40\) kPa at \(\sigma'_n = 50\) kPa, and \(\tau_f = 95\) kPa at \(\sigma'_n = 150\) kPa.
>
> \[\tan\phi' = \frac{95 - 40}{150 - 50} = 0.55 \Rightarrow \phi' = 28.8^\circ, \qquad c' = 40 - 50(0.55) = 12.5\ \text{kPa}\]

### Triaxial tests

A cylindrical sample is confined by cell pressure \(\sigma_3\), then loaded axially until it fails at \(\sigma_1 = \sigma_3 + \Delta\sigma_d\) (the deviator stress). The three standard types differ in drainage:

| Test | Consolidation | Shearing | Gives | Use it for |
|---|---|---|---|---|
| **CD** (consolidated drained) | drained | drained, slow, \(u = 0\) | \(c'\), \(\phi'\) | long-term stability of clays; sands |
| **CU** (consolidated undrained) | drained | undrained, pore pressure measured | \(c'\), \(\phi'\) (with \(u\)) and total-stress \(c\), \(\phi\) | staged loading, rapid drawdown |
| **UU** (unconsolidated undrained) | undrained | undrained | \(s_u\) (\(\phi_u = 0\) for saturated clay) | short-term (end-of-construction) stability of clays |

The key judgment: in saturated clay, a fast load (a footing, an embankment just built) is **undrained**, so use \(s_u\) with \(\phi = 0\). Long after construction, the pore pressures have dissipated, so use the **drained** \(c'\), \(\phi'\). For a cut slope in clay, the long-term condition is usually critical; for an embankment on soft clay, the end of construction is.

> **Example 4.3: CD test on sand.** A dry sand fails at a deviator stress of 200 kPa under \(\sigma_3 = 100\) kPa. So \(\sigma_1 = 300\) kPa and
>
> \[\sin\phi' = \frac{300 - 100}{300 + 100} = 0.5 \Rightarrow \phi' = 30^\circ\]

> **Example 4.4: CU test with pore pressure.** A normally consolidated clay (\(c' = 0\)) fails at \(\sigma_3 = 200\) kPa and \(\sigma_1 = 400\) kPa, with \(u = 80\) kPa at failure. Effective stresses are \(\sigma'_3 = 120\) and \(\sigma'_1 = 320\) kPa:
>
> \[\sin\phi' = \frac{320 - 120}{320 + 120} = 0.455 \Rightarrow \phi' = 27.0^\circ\]
>
> The total-stress angle is only \(\sin^{-1}(200/600) = 19.5^\circ\). The deviator stress is the same in total and effective terms; the pore pressure just shifts the circle left.

### Unconfined compression

An unconfined compression test is a UU test with \(\sigma_3 = 0\). For saturated clay:

\[s_u = c_u = \frac{q_u}{2}\]

**Sensitivity** compares undisturbed and remolded strength, \(S_t = q_{u,\text{undisturbed}}/q_{u,\text{remolded}}\). Most clays have \(S_t\) of 2–4; above 8 is very sensitive, and "quick" clays can liquefy when disturbed. A clay with \(q_u = 120\) kPa undisturbed and 30 kPa remolded has \(s_u = 60\) kPa and \(S_t = 4\).

### Typical values

| Soil | Typical strength |
|---|---|
| Loose sand | \(\phi' \approx 28\text{–}32^\circ\) |
| Dense sand | \(\phi' \approx 35\text{–}45^\circ\) |
| Gravel | \(\phi' \approx 35\text{–}45^\circ\) |
| NC clay (drained) | \(\phi' \approx 20\text{–}30^\circ\), \(c' \approx 0\) |
| Soft clay | \(s_u \approx 12\text{–}25\) kPa (250–500 psf) |
| Medium clay | \(s_u \approx 25\text{–}50\) kPa |
| Stiff clay | \(s_u \approx 50\text{–}100\) kPa |
| Very stiff to hard clay | \(s_u > 100\) kPa |

## 4.3 Slope stability: the factor of safety

\[FS = \frac{\text{shear strength available}}{\text{shear stress required for equilibrium}}\]

computed along a trial slip surface; the lowest FS over all trial surfaces is the slope's FS. Typical minimums are 1.5 for long-term static conditions and 1.3 for end of construction. The FE exam uses closed-form cases.

## 4.4 Infinite slopes

When the slip surface is shallow and parallel to a long slope, the slope can be analyzed as a block on an incline (not in the handbook; know it):

![A long slope at angle beta with a slip plane parallel to the surface at vertical depth H. A slice of soil between the surface and the slip plane has weight W acting down. Arrows inside the soil show seepage parallel to the slope.](/static/figures/geo/les-shear-infinite.svg)

| Case | Factor of safety |
|---|---|
| Dry cohesionless soil | \(FS = \dfrac{\tan\phi'}{\tan\beta}\) |
| Cohesionless, seepage parallel to the slope (water table at the surface) | \(FS = \dfrac{\gamma'}{\gamma_{sat}}\dfrac{\tan\phi'}{\tan\beta}\) |
| Soil with \(c'\) and \(\phi'\), dry | \(FS = \dfrac{c'}{\gamma H\cos^2\beta\tan\beta} + \dfrac{\tan\phi'}{\tan\beta}\) |

The dry sand result doesn't depend on depth: a dry sand slope is stable at any height as long as \(\beta < \phi'\). Seepage parallel to the slope cuts the FS roughly in half, because \(\gamma'/\gamma_{sat} \approx 0.5\).

> **Example 4.5: infinite sand slope.** A long slope at \(\beta = 25^\circ\) is in sand with \(\phi' = 34^\circ\) and \(\gamma_{sat} = 20\) kN/m³.
>
> Dry: \(FS = \tan 34^\circ/\tan 25^\circ = 0.675/0.466 = 1.45\).
>
> With seepage parallel to the surface: \(\gamma' = 20 - 9.81 = 10.19\) kN/m³, so
>
> \[FS = \frac{10.19}{20}(1.45) = 0.74 \quad \text{(fails)}\]

> **Example 4.6: infinite slope with cohesion.** A dry slope at \(20^\circ\) has \(c' = 5\) kPa, \(\phi' = 28^\circ\) and \(\gamma = 18\) kN/m³. Check a slip plane 3 m deep.
>
> \[FS = \frac{5}{18(3)\cos^2 20^\circ\tan 20^\circ} + \frac{\tan 28^\circ}{\tan 20^\circ} = 0.29 + 1.46 = 1.75\]
>
> Cohesion helps most for shallow surfaces; its share shrinks as \(H\) grows.

## 4.5 Circular failure in clay (φ = 0)

For a slope in saturated clay just after construction, use the undrained strength \(c_u\) with \(\phi = 0\) and a circular slip surface. Take moments about the circle's center:

![A slope cross-section with a circular slip surface from below the toe to the crest. The circle's center O is above the slope at radius R. The sliding mass has weight W acting down at horizontal distance d from O.](/static/figures/geo/les-shear-circle.svg)

\[FS = \frac{\text{resisting moment}}{\text{driving moment}} = \frac{c_u L R}{W d}\]

where \(L\) is the arc length, \(R\) the radius, \(W\) the weight of the sliding mass (per unit length of slope), and \(d\) the horizontal distance from the center to the line of action of \(W\).

> **Example 4.7: φ = 0 circle.** A trial circle has \(R = 15\) m and arc length \(L = 25\) m. The sliding mass weighs 1,200 kN/m, acting 6 m from the center, and \(c_u = 40\) kPa.
>
> \[FS = \frac{40(25)(15)}{1{,}200(6)} = \frac{15{,}000}{7{,}200} = 2.08\]

**Taylor's stability chart** gives the FS for simple homogeneous clay slopes without trial circles: \(FS = c_u/(N_s\gamma H)\), where the stability number \(N_s\) comes from the chart for the slope angle (\(N_s \approx 0.18\) for steep slopes in \(\phi = 0\) clay). For an 8 m cut in clay with \(\gamma = 18\) kN/m³, \(c_u = 40\) kPa and \(N_s = 0.181\): \(FS = 40/(0.181 \times 18 \times 8) = 1.53\).

## 4.6 Planar wedges and the method of slices

**Culmann's method** assumes a single planar slip surface through the toe at angle \(\theta\). For a wedge of weight \(W\) on a plane of length \(L\):

\[FS = \frac{cL + W\cos\theta\tan\phi}{W\sin\theta}\]

It suits steep slopes and rock joints. This is the Handbook's slope equation, written there as \(FS = T_{FF}/T_{MOB}\) with \(T_{FF} = cL_S + W_M\cos\alpha_S\tan\phi\) and \(T_{MOB} = W_M\sin\alpha_S\).

The **method of slices** handles soil with both \(c'\) and \(\phi'\) on a circular surface. The sliding mass is cut into vertical slices; slice \(i\) has weight \(W_i\), base length \(\Delta l_i\) and base angle \(\alpha_i\). The **ordinary (Fellenius) method** ignores the forces between slices:

\[FS = \frac{\sum\left[c'\Delta l_i + (W_i\cos\alpha_i - u_i\Delta l_i)\tan\phi'\right]}{\sum W_i\sin\alpha_i}\]

> **Example 4.8: ordinary method of slices.** A dry slope (\(u = 0\)) with \(c' = 10\) kPa and \(\phi' = 25^\circ\) is divided into three slices:
>
> | Slice | \(W\) (kN/m) | \(\alpha\) | \(\Delta l\) (m) | \(c'\Delta l\) | \(W\cos\alpha\tan\phi'\) | \(W\sin\alpha\) |
> |---|---|---|---|---|---|---|
> | 1 | 150 | −5° | 4.0 | 40.0 | 69.7 | −13.1 |
> | 2 | 300 | 15° | 4.1 | 41.0 | 135.1 | 77.6 |
> | 3 | 220 | 35° | 4.9 | 49.0 | 84.0 | 126.2 |
> | Σ | | | | 130.0 | 288.8 | 190.8 |
>
> \[FS = \frac{130.0 + 288.8}{190.8} = 2.20\]
>
> The slice near the toe has a negative \(\alpha\), so its weight *resists* sliding. Keep its sign.

Bishop's simplified method includes the side forces and gives a slightly higher (and more accurate) FS; on the FE exam, you'll use the ordinary method or a given formula.

---

**Check yourself 4.1.** A long slope at \(20^\circ\) is in sand with \(\phi' = 32^\circ\) and \(\gamma_{sat} = 19.5\) kN/m³. Find the factor of safety dry, and with the water table at the surface and seepage parallel to the slope.

<details class="check" markdown="1">
<summary>Show answer</summary>

Dry: \(FS = \tan 32^\circ/\tan 20^\circ = 0.625/0.364 = 1.72\). With seepage: \(\gamma' = 19.5 - 9.81 = 9.69\) kN/m³, so \(FS = (9.69/19.5)(1.72) = 0.85\). The slope would fail.
</details>

**Check yourself 4.2.** A UU test on a saturated clay at \(\sigma_3 = 100\) kPa fails at a deviator stress of 90 kPa. What is \(s_u\)? What deviator stress would a second UU test at \(\sigma_3 = 200\) kPa give?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(s_u = 90/2 = 45\) kPa. In a UU test on saturated clay the extra cell pressure goes entirely into pore pressure, so the effective stresses, and the strength, don't change: the deviator stress is again 90 kPa (\(\phi_u = 0\)).
</details>

**Check yourself 4.3.** A sand has \(c' = 0\) and \(\phi' = 35^\circ\). In a CD triaxial test at \(\sigma_3 = 150\) kPa, what major principal stress and deviator stress will cause failure?

<details class="check" markdown="1">
<summary>Show answer</summary>

\[\sigma'_1 = 150\tan^2(45^\circ + 17.5^\circ) = 150\tan^2 62.5^\circ = 150(3.69) = 554\ \text{kPa}\]

The deviator stress at failure is \(554 - 150 = 404\) kPa.
</details>

## Key points of Part 4

* Mohr–Coulomb: \(\tau_f = c' + \sigma'\tan\phi'\), always in effective stress. Failure plane at \(45^\circ + \phi'/2\) from the major principal plane.
* With \(c' = 0\): \(\sin\phi' = (\sigma'_1 - \sigma'_3)/(\sigma'_1 + \sigma'_3)\) and \(\sigma'_1 = \sigma'_3\tan^2(45^\circ + \phi'/2)\).
* Direct shear: two points give \(\tan\phi'\) (the slope) and \(c'\) (the intercept).
* CD gives drained (long-term) strength; UU gives \(s_u\) with \(\phi = 0\) for short-term loading of saturated clay; CU with pore pressures gives both. Unconfined: \(s_u = q_u/2\).
* Infinite slope: \(FS = \tan\phi'/\tan\beta\) dry; multiply by \(\gamma'/\gamma_{sat}\) (about ½) for seepage parallel to the slope.
* φ = 0 circle: \(FS = c_uLR/(Wd)\). Taylor: \(FS = c_u/(N_s\gamma H)\).
* Ordinary method of slices: \(FS = \sum[c'\Delta l + (W\cos\alpha - u\Delta l)\tan\phi']/\sum W\sin\alpha\); keep the sign of negative \(\alpha\).
