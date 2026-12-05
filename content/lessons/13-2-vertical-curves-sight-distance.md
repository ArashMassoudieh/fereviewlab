---
{"slug": "transportation-2-vertical-curves-sight-distance", "domain": "TRAN", "part": 2,
 "title": "Vertical Curves and Sight Distance",
 "summary": "Stopping sight distance on level roads and grades, decision and passing sight distance, the parabolic vertical curve from the BVC, high and low points, crest and sag curve lengths, K values, and intersection sight distance.",
 "sort_order": 13, "reading_minutes": 20,
 "videos": [],
 "quiz": {"name": "Transportation Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on transportation engineering, about 3 minutes each"}}
---
Sight distance drives most of geometric design. A crest curve must be long enough for a driver to see an object in time to stop. A sag curve must let the headlights light up that distance at night. A horizontal curve must keep obstructions out of the sightline (Part 1). This part covers the sight distances first, then the vertical curve that has to provide them.

## 2.1 Stopping sight distance

Stopping sight distance (SSD) is the distance traveled during perception-reaction plus the braking distance:

\[SSD = 1.47Vt + \frac{V^2}{30\left(\dfrac{a}{g} \pm G\right)}\]

- **V:** design speed in mph. 1.47 converts mph to ft/s.
- **t:** perception-reaction time; AASHTO uses 2.5 s.
- **a:** deceleration rate; AASHTO uses 11.2 ft/s², so a/g = 0.348.
- **G:** grade as a decimal, + for an upgrade and − for a downgrade.

On a level road the braking term is often written \(1.075V^2/a\), which is the same thing. A downgrade **lengthens** the braking distance and an upgrade shortens it.

> **Example 2.1: SSD on level ground and on an upgrade.** Design speed 60 mph, t = 2.5 s, a = 11.2 ft/s².
>
> Level:
>
> \[SSD = 1.47(60)(2.5) + \frac{60^2}{30(0.348)} = 220.5 + 345.0 = 565.5\ \text{ft}\]
>
> AASHTO rounds this to 570 ft. On a 4% **upgrade**:
>
> \[SSD = 220.5 + \frac{60^2}{30(0.348 + 0.04)} = 220.5 + 309.4 = 529.9\ \text{ft}\]

For a two-way road on a grade, the downgrade direction governs.

## 2.2 Decision and passing sight distance

- **Decision sight distance:** longer than SSD, for places where drivers must detect something unexpected and choose a maneuver. Examples are lane drops, toll plazas and complex interchanges. AASHTO tabulates it by avoidance maneuver, at roughly 1.5 to 3 times SSD.
- **Passing sight distance (PSD):** for two-lane, two-way highways. It covers the distance a driver needs to pass and return before meeting an oncoming vehicle, about 1,000 ft at 60 mph. Crest curves designed for PSD must be very long, so passing zones are usually limited to flat sections. Crest curve design for PSD uses \(h_1 = h_2 = 3.5\) ft.

## 2.3 The vertical curve equation

Vertical curves are **parabolas**, because the grade then changes at a constant rate. Lengths are measured horizontally.

![Vertical curve elements: the back tangent at grade G₁ and ahead tangent at G₂ meet at the PVI. The curve runs from the BVC to the EVC, L/2 on each side of the PVI. The point at distance x from the BVC has elevation y, and the vertical offset at the PVI is e = AL/800.](/static/figures/tran/les-vcurve.svg)

With x measured from the BVC (in stations, if G is in percent and L in stations):

\[y = y_{BVC} + G_1x + \frac{r}{2}x^2, \qquad r = \frac{G_2 - G_1}{L}\]

| Quantity | Formula |
|---|---|
| Rate of change of grade | \(r = (G_2 - G_1)/L\); negative for a crest, positive for a sag |
| Grade at x | \(G = G_1 + rx\) |
| High or low point | \(x = -G_1/r = G_1L/(G_1 - G_2)\) from the BVC |
| Offset at the PVI | \(e = AL/800\) (ft, with A in percent and L in ft) |
| Algebraic difference | \(A = \lvert G_2 - G_1 \rvert\) in percent |
| Rate of vertical curvature | \(K = L/A\), the horizontal distance in ft for a 1% change in grade |

**Units:** with G in percent and x in stations, the terms \(G_1x\) and \((r/2)x^2\) come out in feet. With G as a decimal, use x in feet. Don't mix the two.

**Procedure:**
1. Find the BVC station and elevation from the PVI: BVC station = PVI station − L/2, and BVC elevation = PVI elevation − \(G_1(L/2)\).
2. Compute r.
3. Find x for the point you want and substitute into the equation.

For the high or low point, set the grade to zero. It lies on the curve only if \(0 < x < L\), which requires \(G_1\) and \(G_2\) to have opposite signs.

> **Example 2.2: Sag curve elevations.** A −3.0% grade meets a +2.0% grade at a PVI at station 50+00, elevation 420.00 ft. The curve is 800 ft long. Find the low point and the curve elevation at station 48+00.
>
> \[\text{BVC: sta } 46{+}00, \qquad y_{BVC} = 420.00 + 0.03(400) = 432.00\ \text{ft}\]
>
> \[r = \frac{2.0 - (-3.0)}{8\ \text{sta}} = 0.625\ \%/\text{sta}\]
>
> Low point:
>
> \[x = \frac{3.0}{0.625} = 4.80\ \text{sta} \;(\text{sta } 50{+}80), \qquad y = 432.00 - 3.0(4.80) + \frac{0.625}{2}(4.80)^2 = 424.80\ \text{ft}\]
>
> At station 48+00, x = 2.00 sta:
>
> \[y = 432.00 - 3.0(2.00) + 0.3125(2.00)^2 = 427.25\ \text{ft}\]
>
> Check at the PVI: the curve elevation should be 420.00 + AL/800 = 420.00 + 5(800)/800 = 425.00 ft, and \(432.00 - 3.0(4) + 0.3125(16) = 425.00\). ✓

The low point is not under the PVI. It shifts toward the flatter grade, here past the PVI on the +2% side. It matters for drainage: put the inlet there, and avoid a sag curve with K over 167, which is too flat to drain.

## 2.4 Length of crest vertical curves

On a crest, the curve itself blocks the view. The driver's eye is at \(h_1\) = 3.5 ft and the object at \(h_2\) = 2.0 ft (a taillight-height object):

![A crest vertical curve with the driver's eye 3.5 ft above the road and an object 2.0 ft high; the sightline of length S just grazes the top of the curve.](/static/figures/tran/les-crest-sight.svg)

| Case | Minimum length |
|---|---|
| S < L | \(L = \dfrac{AS^2}{2{,}158}\) |
| S > L | \(L = 2S - \dfrac{2{,}158}{A}\) |

The general constant is \(200(\sqrt{h_1} + \sqrt{h_2})^2\), which gives 2,158 for 3.5 ft and 2.0 ft. **Assume S < L first.** If the result is shorter than S, switch to the second formula.

> **Example 2.3: Crest length.** A +4.0% grade meets a −1.5% grade, and SSD = 570 ft (60 mph).
>
> \[A = |-1.5 - 4.0| = 5.5, \qquad L = \frac{5.5(570)^2}{2{,}158} = 828\ \text{ft}\]
>
> 828 > 570, so the assumption holds. K = 828/5.5 = 151, which matches the AASHTO crest K for 60 mph.
>
> For a gentler crest with A = 3.0: \(AS^2/2{,}158 = 452\) ft, which is less than S, so use the S > L case. That gives \(L = 2(570) - 2{,}158/3.0 = 421\) ft, and 421 < 570 ✓.

## 2.5 Length of sag vertical curves

In daylight a sag curve doesn't block the view. At night the **headlight** beam does: the headlights are 2.0 ft high with a 1° upward divergence. That gives:

| Case | Minimum length (headlight sight distance) |
|---|---|
| S < L | \(L = \dfrac{AS^2}{400 + 3.5S}\) |
| S > L | \(L = 2S - \dfrac{400 + 3.5S}{A}\) |

Other sag criteria:
- **Comfort:** \(L = AV^2/46.5\), used where the road is lit, for example. This gives about half the headlight length.
- **Clearance under an overpass:** the structure can block the sightline.
- **Appearance:** a minimum of about 3V (ft).

> **Example 2.4: Sag length.** A −2.5% grade meets a +2.5% grade, and SSD = 495 ft (55 mph).
>
> \[A = 5.0, \qquad L = \frac{5.0(495)^2}{400 + 3.5(495)} = \frac{1{,}225{,}125}{2{,}132.5} = 575\ \text{ft}\]
>
> 575 > 495, so the S < L case holds. K = 575/5.0 = 115, the AASHTO sag K for 55 mph. For comfort alone, \(L = 5.0(55)^2/46.5 = 325\) ft.

**K values** turn this into one step: \(L_{min} = KA\), with K from the AASHTO table for the design speed (S < L). At 60 mph, for example, K = 151 for a crest and 136 for a sag. If an FE problem gives K, multiply.

## 2.6 Intersection sight distance

At a stop-controlled approach, the driver on the minor road must see far enough along the major road to cross or turn before a major-road vehicle arrives. The **departure sight triangle** leg along the major road is:

\[ISD = 1.47V_{major}t_g\]

Here \(t_g\) is the time gap. For a passenger car it is 7.5 s to turn left from a stop, and 6.5 s to turn right or cross. Add time for extra lanes crossed and for trucks.

For a 45 mph major road and a left turn from a stop, \(ISD = 1.47(45)(7.5) = 496\) ft. Anything inside the sight triangle taller than about 3.5 ft above the road blocks the view: parked cars, hedges, signs.

## Check yourself

**1.** What is the stopping sight distance at 40 mph on a 5% downgrade (t = 2.5 s, a = 11.2 ft/s²)?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(SSD = 1.47(40)(2.5) + 40^2/[30(0.348 - 0.05)] = 147 + 179 = \) **326 ft**.
</details>

**2.** A +2.0% grade meets a −3.0% grade at a PVI at station 30+00, elevation 600.00 ft. The curve is 500 ft long. Find the station and elevation of the high point.

<details class="check" markdown="1">
<summary>Show answer</summary>

The BVC is at 27+50, elevation 600.00 − 0.02(250) = 595.00 ft, and \(r = (-3 - 2)/5 = -1.0\) %/sta.

\(x = 2.0/1.0 = 2.00\) sta, so the high point is at station **29+50**.

\(y = 595.00 + 2.0(2.00) - 0.5(2.00)^2 = \) **597.00 ft**.
</details>

**3.** A sag curve joins a −1.5% grade to a +2.5% grade. The design SSD is 360 ft. What is the minimum length for headlight sight distance?

<details class="check" markdown="1">
<summary>Show answer</summary>

A = 4.0. Assuming S < L: \(L = 4(360)^2/[400 + 3.5(360)] = 312\) ft. That is less than S, so the assumption fails.

Use S > L: \(L = 2(360) - 1{,}660/4.0 = \) **305 ft**. This is less than 360 ✓.
</details>

## Key points of Part 2

- \(SSD = 1.47Vt + V^2/[30(a/g \pm G)]\) with t = 2.5 s and a = 11.2 ft/s². G is negative for downgrades, which lengthen SSD.
- Vertical curve: \(y = y_{BVC} + G_1x + (r/2)x^2\), with \(r = (G_2 - G_1)/L\). The high or low point is at \(x = -G_1/r\), and the offset at the PVI is AL/800.
- Crest (h₁ = 3.5 ft, h₂ = 2.0 ft): \(L = AS^2/2{,}158\) if S < L, otherwise \(L = 2S - 2{,}158/A\).
- Sag (headlights): \(L = AS^2/(400 + 3.5S)\) if S < L, otherwise \(L = 2S - (400 + 3.5S)/A\). Comfort: \(AV^2/46.5\).
- Always check the S < L assumption. \(L = KA\) with tabulated K.
- \(ISD = 1.47V_{major}t_g\), with \(t_g\) = 7.5 s for a left turn from a stop.

Next: [Part 3, Traffic flow and capacity](/subjects/transportation-3-traffic-flow/).
