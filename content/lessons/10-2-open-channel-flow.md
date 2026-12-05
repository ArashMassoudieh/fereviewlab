---
{"slug": "water-resources-2-open-channels", "domain": "WRE", "part": 2,
 "title": "Open-Channel Flow",
 "summary": "Channel geometry and the hydraulic radius, Manning's equation and normal depth, specific energy and critical depth, the Froude number, hydraulic jumps, and weirs.",
 "sort_order": 10, "reading_minutes": 25,
 "videos": [
            {"title": "FE problem: open-channel flow with Manning", "url": "https://www.youtube.com/watch?v=lJQEtcaWgP8", "minutes": 6},
            {"title": "FE review: Manning, sewer design, critical depth", "url": "https://www.youtube.com/watch?v=g47LRUNLuu8", "minutes": 13}],
 "quiz": {"name": "Water Resources quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on water resources and environmental engineering, about 3 minutes each"}}
---
In an open channel (a river, ditch, gutter, or a sewer flowing partly full) the water surface is at atmospheric pressure. Gravity drives the flow, and the depth adjusts to carry it. This part gives you the geometry, Manning's equation, and the energy ideas (specific energy, critical depth, the Froude number) that explain jumps and weirs.

## 2.1 Channel geometry

Every open-channel equation uses a few section properties:

* **Flow area** \(A\).
* **Wetted perimeter** \(P\): the length of channel boundary in contact with water. The free surface does *not* count.
* **Hydraulic radius** \(R_h = A/P\).
* **Top width** \(T\) and **hydraulic depth** \(D = A/T\) (used in the Froude number).

![Channel cross-sections](/static/figures/wre/les-channel-sections.svg)

| Section | Area \(A\) | Wetted perimeter \(P\) |
|---|---|---|
| Rectangle, width \(b\), depth \(y\) | \(by\) | \(b + 2y\) |
| Trapezoid, bottom \(b\), side slopes \(z\):1 (H:V) | \((b + zy)y\) | \(b + 2y\sqrt{1 + z^2}\) |
| Circle, full or half full | \(\pi D^2/4\) or \(\pi D^2/8\) | \(\pi D\) or \(\pi D/2\) |

A circular pipe flowing full **or** half full has \(R_h = D/4\). (Don't confuse \(R_h\) with the pipe's radius \(D/2\).) For other partly full depths, the Handbook has a chart of the hydraulic elements.

For example, a 3-m-wide rectangular channel flowing 1.2 m deep has \(A = 3.6\ \text{m}^2\), \(P = 3 + 2.4 = 5.4\ \text{m}\), and \(R_h = 0.667\ \text{m}\).

## 2.2 Manning's equation

For **uniform flow** (constant depth, the water surface parallel to the bed), the velocity is

\[V = \frac{K}{n} R_h^{2/3} S^{1/2} \qquad Q = VA\]

with \(K = 1.0\) in SI (m, m/s) and \(K = 1.486\) in USCS (ft, ft/s). \(S\) is the channel slope (and the energy slope, in uniform flow), and \(n\) is Manning's roughness coefficient:

| Surface | Typical n |
|---|---|
| PVC, smooth plastic | 0.009–0.011 |
| Finished concrete | 0.012–0.013 |
| Corrugated metal pipe | 0.024 |
| Earth channel, clean | 0.022–0.030 |
| Natural stream with weeds or stones | 0.030–0.050 |

The same \(n\) works in both unit systems. Only \(K\) changes.

> **Example 2.1 (SI).** A trapezoidal channel has a 2-m bottom width and 2:1 (H:V) side slopes. It flows 1.0 m deep on a slope of 0.001, with n = 0.015. Find the flow rate.
>
> \(A = (2 + 2 \times 1)(1) = 4.0\ \text{m}^2\) and \(P = 2 + 2(1)\sqrt{1 + 4} = 6.47\ \text{m}\), so \(R_h = 0.618\ \text{m}\).
>
> \(V = (1/0.015)(0.618)^{2/3}(0.001)^{1/2} = 1.53\ \text{m/s}\), and \(Q = 1.53(4.0) = 6.12\ \text{m}^3/\text{s}\).

> **Example 2.2 (USCS).** A 4-ft-wide concrete rectangular channel (n = 0.013) on a slope of 0.002 flows 2 ft deep. Find the velocity and the flow rate.
>
> \(A = 8\ \text{ft}^2\), \(P = 8\ \text{ft}\), so \(R_h = 1.0\ \text{ft}\).
>
> \(V = (1.486/0.013)(1.0)^{2/3}(0.002)^{1/2} = 5.11\ \text{ft/s}\), and \(Q = 5.11(8) = 40.9\ \text{cfs}\).

### Normal depth

The depth at which a channel carries a given \(Q\) in uniform flow is the **normal depth** \(y_n\). Because \(y\) appears inside both \(A\) and \(R_h\), you solve by trial (or with your calculator's solver).

> **Example 2.3.** A 3-m-wide rectangular channel (n = 0.015, S = 0.001) carries 5.0 m³/s. Find the normal depth.
>
> \(Q = (1/0.015)(3y)\left(\dfrac{3y}{3 + 2y}\right)^{2/3}(0.001)^{1/2}\)
>
> Try \(y = 1.0\): \(Q = 4.50\). Too small. Try \(y = 1.1\): \(Q = 5.14\). Try \(y = 1.08\): \(Q = 5.01\).
>
> So \(y_n \approx 1.08\ \text{m}\). On the exam, plug each answer choice in: the one that gives 5.0 m³/s is right.

**Check yourself 2.1.** A 600-mm concrete pipe (n = 0.013) is laid on a slope of 0.005. Find its full-flow capacity. What does it carry half full?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(R_h = D/4 = 0.15\ \text{m}\), so \(V = (1/0.013)(0.15)^{2/3}(0.005)^{1/2} = 1.54\ \text{m/s}\), and \(Q_{full} = 1.54 \times \pi(0.6)^2/4 = 0.434\ \text{m}^3/\text{s}\).

Half full, \(R_h\) is still \(D/4\), so the velocity is the same and the flow is half: 0.217 m³/s.
</details>

## 2.3 Specific energy and critical depth

Measured from the channel bed, the energy per unit weight is the **specific energy**:

\[E = y + \frac{V^2}{2g} = y + \frac{Q^2}{2gA^2}\]

For a rectangular channel, work per unit width with \(q = Q/b\): \(E = y + q^2/(2gy^2)\). Plotting \(y\) against \(E\) for a fixed \(q\) gives the specific energy diagram:

![Specific energy diagram](/static/figures/wre/les-specific-energy.svg)

* \(E\) has a minimum at the **critical depth** \(y_c\). Below that energy, the channel can't carry the flow.
* Any larger \(E\) can be met by two **alternate depths**: a deep, slow (subcritical) one and a shallow, fast (supercritical) one.

For a **rectangular** channel:

\[y_c = \left(\frac{q^2}{g}\right)^{1/3} \qquad E_{min} = \frac{3}{2}y_c \qquad V_c = \sqrt{g y_c}\]

For other shapes, critical flow occurs where \(Q^2T/(gA^3) = 1\).

## 2.4 The Froude number

\[Fr = \frac{V}{\sqrt{gD}}\]

with \(D = A/T\) the hydraulic depth (simply \(y\) for a rectangle).

| \(Fr\) | Flow | Character |
|---|---|---|
| < 1 | **Subcritical** | Deep and slow. Disturbances travel upstream, so downstream controls set the depth. |
| = 1 | **Critical** | Minimum specific energy. Occurs at weirs, free overfalls, and changes in slope. |
| > 1 | **Supercritical** | Shallow and fast, typical of steep chutes and spillways. Upstream controls set the depth. |

A slope is **mild** if \(y_n > y_c\) and **steep** if \(y_n < y_c\).

> **Example 2.4.** A wide rectangular channel carries \(q = 2.0\ \text{m}^2/\text{s}\) per meter of width. Find the critical depth and minimum specific energy. Then classify a flow depth of 1.5 m and find its alternate depth.
>
> \(y_c = (2.0^2/9.81)^{1/3} = 0.742\ \text{m}\), and \(E_{min} = 1.5(0.742) = 1.11\ \text{m}\).
>
> At \(y = 1.5\ \text{m}\): \(V = 2.0/1.5 = 1.33\ \text{m/s}\), \(Fr = 1.33/\sqrt{9.81(1.5)} = 0.35\): subcritical. \(E = 1.5 + 1.33^2/19.62 = 1.59\ \text{m}\).
>
> The alternate depth has the same \(E = 1.59\) on the supercritical branch. By trial, \(y = 0.417\ \text{m}\) (where \(V = 4.80\ \text{m/s}\) and \(Fr = 2.37\)).

**Check yourself 2.2.** Water flows 0.5 m deep at 3.0 m/s in a rectangular channel. Is the flow subcritical or supercritical?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(Fr = 3.0/\sqrt{9.81(0.5)} = 1.35 > 1\): **supercritical**.
</details>

## 2.5 The hydraulic jump

When supercritical flow meets a subcritical reach (below a spillway or a sluice gate, for example), the water surface rises abruptly in a turbulent **hydraulic jump**. Energy is lost in the jump, but **momentum is conserved**, which gives the depth after the jump (the **conjugate** or sequent depth). In a horizontal rectangular channel:

\[\frac{y_2}{y_1} = \frac{1}{2}\left(\sqrt{1 + 8Fr_1^2} - 1\right) \qquad h_L = \frac{(y_2 - y_1)^3}{4y_1y_2}\]

![Hydraulic jump](/static/figures/wre/les-hydraulic-jump.svg)

> **Example 2.5.** Water leaves a spillway 0.40 m deep at 6.0 m/s in a horizontal rectangular channel. Find the depth after the jump and the energy lost.
>
> \(Fr_1 = 6.0/\sqrt{9.81(0.40)} = 3.03\).
>
> \(y_2 = (0.40/2)\left(\sqrt{1 + 8(3.03)^2} - 1\right) = 1.53\ \text{m}\).
>
> \(h_L = (1.53 - 0.40)^3/[4(0.40)(1.53)] = 0.58\ \text{m}\).
>
> Check with energies: \(E_1 = 0.40 + 6^2/19.62 = 2.23\ \text{m}\). With \(V_2 = 2.4/1.53 = 1.57\ \text{m/s}\), \(E_2 = 1.525 + 0.126 = 1.65\ \text{m}\). The difference is 0.58 m.

Engineers use jumps on purpose, in stilling basins, to dissipate a spillway's energy before the water reaches an erodible channel.

<div class="watch" markdown="1">
**Watch out:** the conjugate-depth formula uses the Froude number of the flow **entering** the jump. A jump only forms from supercritical flow (\(Fr_1 > 1\)), and the depth always increases.
</div>

## 2.6 Weirs and flumes

A **weir** is an obstruction that water flows over. Upstream of it, the head \(H\) (the height of the water surface above the crest, measured far enough upstream to avoid the drawdown) fixes the flow, because the flow passes through critical depth at the crest.

**Sharp-crested rectangular weir** (Francis formula), with \(L\) the crest length:

\[Q = C(L - 0.1nH)H^{3/2}\]

\(C = 3.33\) in USCS (ft, cfs) and 1.84 in SI (m, m³/s). \(n\) is the number of **end contractions**: 2 if the crest is narrower than the channel on both sides, 0 for a suppressed weir that spans the full width. The *FE Reference Handbook*'s Weir Formulas give the two cases separately: suppressed \(Q = CLH^{3/2}\) and contracted \(Q = C(L - 0.2H)H^{3/2}\), which is this formula with n = 2.

**90° V-notch (triangular) weir**, accurate for small flows:

\[Q = 2.5H^{5/2}\ \text{(USCS)} \qquad Q = 1.4H^{5/2}\ \text{(SI)}\]

The handbook writes \(Q = CH^{5/2}\) with C = 2.54 (USCS) or 1.40 (SI). Use 2.54 on the exam; it gives about 2% more flow than 2.5.

> **Example 2.6 (USCS).** A sharp-crested rectangular weir with a 6-ft crest and two end contractions operates under 1.2 ft of head. Find the flow. What would a 90° V-notch pass at 0.8 ft of head?
>
> Rectangular: \(Q = 3.33(6 - 0.1 \times 2 \times 1.2)(1.2)^{1.5} = 3.33(5.76)(1.315) = 25.2\ \text{cfs}\).
>
> V-notch: \(Q = 2.54(0.8)^{2.5} = 1.45\ \text{cfs}\).

**Broad-crested weirs** (such as a road embankment overtopped by a flood) use \(Q = CLH^{3/2}\) with a smaller coefficient. A **Parshall flume** is a shaped channel contraction that forces critical flow. It measures flow from a single upstream head reading, with little head loss, and it passes sediment, which is why wastewater plants use it.

**Check yourself 2.3.** A 90° V-notch weir has 0.25 m of head. Find the flow.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(Q = 1.4(0.25)^{2.5} = 1.4(0.03125) = 0.0438\ \text{m}^3/\text{s} = 43.8\ \text{L/s}\).
</details>

## Key points of Part 2

* \(R_h = A/P\). The free surface isn't wetted perimeter. A pipe full or half full has \(R_h = D/4\).
* Manning: \(V = (K/n)R_h^{2/3}S^{1/2}\), with \(K = 1.0\) (SI) or 1.486 (USCS). Solve for normal depth by trial.
* \(E = y + V^2/2g\). Rectangle: \(y_c = (q^2/g)^{1/3}\), \(E_{min} = 1.5y_c\).
* \(Fr = V/\sqrt{gD}\): less than 1 subcritical, greater than 1 supercritical.
* Jump: \(y_2/y_1 = \tfrac{1}{2}(\sqrt{1 + 8Fr_1^2} - 1)\), loss \((y_2 - y_1)^3/(4y_1y_2)\).
* Weirs: rectangular \(Q = C(L - 0.1nH)H^{3/2}\) (3.33 or 1.84). 90° V-notch \(Q = 2.54H^{5/2}\) (handbook; 2.5 in many texts) or \(1.40H^{5/2}\).
