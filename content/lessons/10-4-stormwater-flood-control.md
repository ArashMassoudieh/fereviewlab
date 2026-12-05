---
{"slug": "water-resources-4-stormwater-flood", "domain": "WRE", "part": 4,
 "title": "Stormwater, Culverts, and Flood Control",
 "summary": "Sizing storm sewers with the Rational Method and Manning's equation, culverts in inlet and outlet control, detention ponds and routing, spillways, and flood risk over a design life.",
 "sort_order": 10, "reading_minutes": 20,
 "videos": [
            {"title": "FE problem: culvert flow", "url": "https://www.youtube.com/watch?v=zPEb5pJTOA8", "minutes": 18},
            {"title": "FE/PE: choosing a method for pond storage", "url": "https://www.youtube.com/watch?v=-Vn37socO8Q", "minutes": 3}],
 "quiz": {"name": "Water Resources quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on water resources and environmental engineering, about 3 minutes each"}}
---
Parts 1 and 2 gave you the runoff (how much water) and the hydraulics (how a channel or pipe carries it). This part puts them together to design the structures that move and store stormwater: storm sewers, culverts, detention ponds, and spillways.

## 4.1 Storm sewer design

A storm sewer is designed to flow **just full** (gravity flow, not pressurized) at the design peak flow. Design follows three steps:

1. **Peak flow** from the Rational Method (Part 1): \(Q = CiA\), where \(i\) is read from the IDF curve at a duration equal to the **time of concentration** \(t_c\).
2. **Time of concentration** at a pipe = inlet time (overland flow to the first inlet, often 5–15 min) + travel time through the upstream pipes (length ÷ velocity).
3. **Pipe size** from Manning's equation for a full circular pipe:

\[Q_{full} = \frac{k}{n}\,D^{8/3}\,S^{1/2} \qquad k = 0.312 \text{ (SI: m, m}^3\text{/s)} \quad k = 0.463 \text{ (USCS: ft, cfs)}\]

This is just \(Q = (1.0\text{ or }1.49/n)AR^{2/3}S^{1/2}\) with \(A = \pi D^2/4\) and \(R = D/4\) for a full pipe. Choose the **next larger standard size**, then check the velocity: at least about **0.6 m/s (2 ft/s)** when full so solids don't settle, and not so fast that the pipe scours (above about 3–4.5 m/s, or 10–15 ft/s).

> **Example 4.1 (USCS).** A 20-acre residential area has C = 0.6. For the design time of concentration, the IDF curve gives \(i = 3\) in./hr. Size a concrete storm sewer (n = 0.013) laid at 0.5%.
>
> Peak flow: \(Q = CiA = 0.6(3)(20) = 36\ \text{cfs}\). (With \(i\) in in./hr and \(A\) in acres, \(Q\) comes out in cfs.)
>
> Required diameter: \(D = \left[\dfrac{Qn}{0.463\,S^{1/2}}\right]^{3/8} = \left[\dfrac{36(0.013)}{0.463(0.005)^{1/2}}\right]^{3/8} = 2.71\ \text{ft} = 32.5\ \text{in.}\)
>
> Use the next standard size, **36 in.** Its full capacity is \(0.463/0.013\,(3)^{8/3}(0.005)^{1/2} = 47.1\ \text{cfs}\), and the full velocity is \(47.1/7.07 = 6.67\ \text{ft/s}\): above 2 ft/s, so it self-cleans.

<div class="watch" markdown="1">
**Watch out:** the exam may give the Rational Method in SI as \(Q = CiA/360\), with \(i\) in mm/h, \(A\) in hectares, and \(Q\) in m³/s. Forgetting the 360 gives an answer 360 times too large.
</div>

**Check yourself 4.1.** What does a 600-mm concrete pipe (n = 0.013) on a 1% slope carry when flowing full, and at what velocity?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(Q = (0.312/0.013)(0.6)^{8/3}(0.01)^{1/2} = 0.615\ \text{m}^3/\text{s}\). Area \(= \pi(0.6)^2/4 = 0.283\ \text{m}^2\), so \(V = 2.17\ \text{m/s}\).
</details>

**Check yourself 4.2.** The inlet time to the first inlet is 10 min, and water then travels 600 m through upstream pipes at 1.5 m/s. What duration do you read from the IDF curve for the next pipe?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(t_c = 10 + 600/(1.5 \times 60) = 10 + 6.7 = 16.7\ \text{min}\). Use the **longest** path time to that point.
</details>

## 4.2 Culverts

A culvert carries a stream or ditch under a road. The design question is: what **headwater** (HW, the depth of water upstream, measured from the inlet invert) is needed to push the design flow through? It must stay below the road, with freeboard.

![Culvert in outlet control](/static/figures/wre/les-culvert.svg)

A culvert works in one of two modes:

* **Inlet control:** the entrance is the bottleneck. The barrel flows partly full, and HW depends only on the inlet's shape and size (read from charts). Barrel roughness, length, and tailwater don't matter. This is typical of short, steep culverts with a free outlet.
* **Outlet control:** the barrel flows full, and HW depends on the losses through the barrel and on the tailwater (TW). This is typical of long, flat, or rough culverts, or ones with high tailwater.

In outlet control, the energy equation gives the head needed to drive the flow through the barrel:

\[H = \left(1 + K_e + \frac{2g\,n^2 L}{R^{4/3}}\right)\frac{V^2}{2g} \qquad (\text{SI; use } 29\,n^2L/R^{1.33} \text{ in USCS})\]

The 1 is the exit loss, \(K_e\) is the entrance loss (about 0.5 for a square edge, 0.2 for a beveled edge), and the third term is Manning friction. Then \(HW = H + TW - LS\), where \(LS\) is the drop in the barrel from inlet to outlet.

> **Example 4.2.** A 1.2-m concrete culvert (n = 0.013) is 30 m long on a 1% slope and carries 2.5 m³/s with a square-edged entrance (\(K_e = 0.5\)). The tailwater is 1.4 m above the outlet invert. Find the headwater in outlet control.
>
> \(A = 1.131\ \text{m}^2\), \(V = 2.5/1.131 = 2.21\ \text{m/s}\), and \(V^2/2g = 0.249\ \text{m}\). With \(R = D/4 = 0.3\ \text{m}\), the friction term is \(2(9.81)(0.013)^2(30)/(0.3)^{4/3} = 0.495\).
>
> \(H = (1 + 0.5 + 0.495)(0.249) = 0.50\ \text{m}\).
>
> \(HW = 0.50 + 1.4 - 30(0.01) = 1.60\ \text{m}\) above the inlet invert.

In practice you compute HW **both** ways and use the larger: whichever mode demands more headwater is the one that controls.

## 4.3 Detention ponds

Development replaces fields with roofs and pavement: C goes up and \(t_c\) goes down, so the peak flow rises. Most jurisdictions require that the **post-development peak not exceed the pre-development peak**. A detention pond does this by storing the difference and releasing it slowly through an outlet structure.

![Inflow and outflow hydrographs for a detention pond](/static/figures/wre/les-detention-hydrograph.svg)

* The **inflow hydrograph** is the developed site's runoff. The **outflow hydrograph** is what leaves through the outlet.
* While inflow exceeds outflow, the pond fills. **The storage needed is the area between the two curves**, up to the point where they cross.
* For a single pond with an uncontrolled outlet, the **outflow peaks exactly where it crosses the falling limb of the inflow**. At that moment storage is at its maximum.

A quick sizing estimate treats both hydrographs as triangles with the same base time \(t_b\):

\[V_s \approx \tfrac{1}{2}\,t_b\,(Q_{p,in} - Q_{p,out})\]

> **Example 4.3.** A developed site's inflow hydrograph is triangular, peaking at 10 m³/s with a base time of 90 min. The allowed release is the pre-development peak of 4 m³/s. Estimate the storage needed.
>
> \(V_s = \tfrac{1}{2}(90 \times 60)(10 - 4) = 16{,}200\ \text{m}^3\).

For a real design, **level-pool (storage-indication) routing** steps through time, applying continuity to the pond, \(I - O = dS/dt\), in finite-difference form:

\[\frac{2S_{2}}{\Delta t} + O_{2} = (I_1 + I_2) + \left(\frac{2S_1}{\Delta t} - O_1\right)\]

Everything on the right is known at each step. The pond's stage–storage and stage–discharge curves give \(O_2\) from the left side. You won't run a full routing on the FE, but know the principle: storage attenuates **and** delays the peak.

## 4.4 Reservoirs and spillways

Reservoirs store water for supply, power, or flood control. Every dam needs a **spillway** to pass floods safely without overtopping the embankment. Spillway crests behave as weirs:

\[Q = C\,L\,H^{3/2}\]

\(L\) is the crest length and \(H\) the head above the crest. Typical C values: ogee (shaped) crest about 2.1 in SI or 3.8–3.9 in USCS; broad-crested weir about 1.7 SI or 3.0 USCS. Always check which unit system a C value assumes.

> **Example 4.4 (USCS).** An ogee spillway 50 ft long with C = 3.8 operates under 4 ft of head. Find the discharge.
>
> \(Q = 3.8(50)(4)^{3/2} = 3.8(50)(8) = 1{,}520\ \text{cfs}\).

**Freeboard** is the vertical distance from the maximum design water surface to the top of the dam (or channel bank, or road). It covers waves, wind setup, settlement, and uncertainty in the design flood.

## 4.5 Flood frequency and risk

The **return period** \(T\) of a flood is the average time between floods of that size or larger. Its exceedance probability in any one year is \(p = 1/T\). The 100-year flood has a 1% chance of occurring every year, whether or not it happened last year.

Over a design life of \(n\) years, the **risk** that the T-year flood is equaled or exceeded **at least once** is

\[R = 1 - \left(1 - \frac{1}{T}\right)^n\]

> **Example 4.5.** A bridge is designed for the 100-year flood and has a 30-year life. What is the chance it sees that flood at least once?
>
> \(R = 1 - (0.99)^{30} = 0.260\), or **26%**. Much higher than most people expect.

**Check yourself 4.3.** What is the probability that a 50-year flood is equaled or exceeded at least once in 25 years?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(R = 1 - (1 - 0.02)^{25} = 1 - 0.603 = 0.397\), about **40%**.
</details>

**Check yourself 4.4.** What is the probability that the 25-year storm occurs next year?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(p = 1/25 = 0.04\), or **4%**. No exponent is needed for a single year.
</details>

## Key points of Part 4

* Storm sewers: \(Q = CiA\) at \(t_c\) (inlet time + pipe travel time), then size for full flow with \(Q = (k/n)D^{8/3}S^{1/2}\) and pick the next standard size. Check \(V \ge 0.6\) m/s (2 ft/s).
* Culverts: inlet control depends only on the entrance. Outlet control depends on barrel losses and tailwater: \(H = (1 + K_e + \text{friction})V^2/2g\). Compute both and use the larger HW.
* Detention storage = area between the inflow and outflow hydrographs. Triangle estimate: \(\tfrac12 t_b(Q_{in} - Q_{out})\).
* Spillways: \(Q = CLH^{3/2}\). Check C's units.
* Risk over \(n\) years: \(1 - (1 - 1/T)^n\).
