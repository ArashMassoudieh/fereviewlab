---
{"slug": "transportation-5-pavement", "domain": "TRAN", "part": 5,
 "title": "Pavement Design",
 "summary": "Part 5 of the six-part Transportation Engineering module: flexible and rigid pavements, ESALs from load equivalency factors, growth and lane distribution, the AASHTO structural number and layer-by-layer design, subgrade support, drainage, distresses and rehabilitation.",
 "sort_order": 13, "reading_minutes": 20,
 "videos": [],
 "quiz": {"name": "Transportation Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on transportation engineering, about 3 minutes each"}}
---
This is Part 5 of the six-part Transportation Engineering module. Pavement questions on the FE exam are usually one of three kinds:
- a traffic calculation (ESALs)
- a structural-number calculation for a flexible pavement
- a conceptual question on layers, distresses or rehabilitation

The *FE Reference Handbook*'s transportation section gives the structural number equation and a table of load equivalency factors for single and tandem axles. It has no layer coefficient values (the problem gives them) and no ESAL or growth formulas (know them).

## 5.1 Flexible and rigid pavements

A pavement spreads a wheel load so the subgrade can carry it. The two types do it differently:

- **Flexible (asphalt):** layers of decreasing quality, from asphalt concrete to granular base and subbase to the subgrade. Each layer spreads the load a little more, so the stress reaching the subgrade drops with depth. Thickness depends strongly on subgrade strength.
- **Rigid (portland cement concrete):** a stiff slab carries the load by bending and spreads it over a wide area. The subgrade sees low pressure, and slab thickness is much less sensitive to subgrade support. Joints control cracking.

![Flexible section (asphalt surface over granular base and subbase on the subgrade, with layer coefficients and drainage coefficients) beside a rigid section (PCC slab with a joint, thin base, subgrade with modulus of reaction k)](/static/figures/tran/les-pave-sections.svg)

| | Flexible | Rigid |
|---|---|---|
| Surface | asphalt concrete (HMA) | portland cement concrete slab |
| How the load spreads | layer by layer | slab bending over a wide area |
| Subgrade property | resilient modulus \(M_R\) | modulus of subgrade reaction k |
| Design variable | structural number SN | slab thickness D |
| Typical design life | about 20 years | 30 years or more |
| Main failure modes | fatigue cracking, rutting | slab cracking, faulting, joint damage |

## 5.2 Traffic: ESALs

Pavements are designed for the number of **18-kip equivalent single-axle loads (ESALs)** over the design life. Every axle in the traffic stream is converted to a number of 18-kip single-axle passes that would do the same damage.

**Load equivalency factor (LEF).** The damage of one pass of an axle relative to one pass of the 18-kip single axle. It depends on the axle load, the axle type (single, tandem, tridem) and, slightly, the pavement structure, so take LEFs from the Handbook table (for example, 0.189 for a 12-kip single axle and 0.857 for a 32-kip tandem). As a rule of thumb, damage grows with about the **fourth power** of the load:

\[LEF \approx \left(\frac{P}{P_{std}}\right)^4\]

**Example 5.1.** A 20-kip single axle does \((20/18)^4 = 1.52\) times the damage of the standard axle. A 30-kip single axle does \((30/18)^4 = 7.72\) times. (The Handbook's table gives 1.51 and 6.97 for these axles; use the table when you have it.) A load 11% heavier does 52% more damage, and one 67% heavier does nearly eight times as much. That is why truck weight limits matter so much for pavements, and why passenger cars (LEF around 0.0002) are ignored.

The standard for a **tandem** axle is heavier: a 33 to 34 kip tandem does about the same damage as an 18-kip single, because its load is spread over two closely spaced axles.

**Truck factor.** Add the LEFs of a truck's axles to get the ESALs per truck (the truck factor, TF). Sum the truck classes:

\[ESAL = \sum_i (\text{trucks/day})_i(TF_i) \times 365 \times n\]

**Distribution and growth.** Counts usually start as a **two-way ADT**, so apply:

- **Percent trucks:** the share of the ADT that is trucks.
- **Directional distribution D:** usually 0.5. It gives the trucks in one direction.
- **Lane distribution L:** the share of one direction's trucks in the design lane. It is 1.0 for one lane per direction, and roughly 0.8 to 0.9 for two lanes.
- **Growth factor:** for traffic growing at rate g per year over n years, multiply the first-year ESALs by

\[G = \frac{(1 + g)^n - 1}{g} \qquad (\text{in place of } n \text{ for no growth})\]

**Example 5.2.** A four-lane highway (two lanes each way) has a two-way ADT of 12,000 with 15% trucks and an average truck factor of 1.35. Use D = 0.5, a lane factor of 0.9, and 3% annual growth over 20 years.

\[ESAL_1 = 12{,}000(0.15)(1.35)(0.5)(0.9)(365) = 399{,}000\ \text{in the first year}\]

\[G = \frac{1.03^{20} - 1}{0.03} = 26.87, \qquad ESAL = 399{,}000(26.87) = 1.07 \times 10^7\]

Without growth the total would be \(399{,}000(20) = 7.98 \times 10^6\). Ignoring growth undersizes the pavement by about a quarter.

<div class="watch" markdown="1">
**Watch for these traps**

- Don't apply both a two-way ADT and a design-lane count. Read whether the given volume is already in the design lane.
- Multiply by 365 if traffic is given per day.
- Count every axle of a truck. A truck with two tandem axles gets two tandem LEFs.
- The growth factor replaces n; don't multiply by both.
</div>

## 5.3 The AASHTO flexible pavement: structural number

The AASHTO design equation relates the required **structural number** SN to:
- the ESALs
- the reliability (through \(Z_R\) and \(S_0\))
- the allowable loss of serviceability (ΔPSI)
- the subgrade resilient modulus \(M_R\)

On the FE exam, the required SN is usually given or read from a chart. The work is then to provide it with layers:

\[SN = a_1D_1 + a_2D_2m_2 + a_3D_3m_3\]

| Symbol | Meaning | Typical values |
|---|---|---|
| \(a_1\) | layer coefficient of the asphalt surface (per inch) | 0.40–0.44 |
| \(a_2\) | layer coefficient of the granular base | 0.10–0.14 |
| \(a_3\) | layer coefficient of the subbase | 0.08–0.11 |
| \(D_i\) | layer thickness (in) | |
| \(m_2, m_3\) | drainage coefficients of the unbound layers | 0.4–1.4 |

The **drainage coefficient** adjusts the unbound layers for how quickly water leaves them and how often they are near saturation. A value above 1.0 means excellent drainage, and below 1.0 means poor drainage. The asphalt layer has no m: it is not weakened by water the same way.

**Layer-by-layer design.** Each layer must protect the one below it. Find the SN needed above each layer by using that layer's modulus in the design equation, then build up from the top:

![Layer-by-layer design: the surface alone must supply the SN required on the base modulus; surface plus base, the SN on the subbase modulus; all three layers, the SN on the subgrade modulus](/static/figures/tran/les-pave-layers.svg)

1. \(D_1 \ge SN_1/a_1\), using the SN required on the **base** modulus. Round up, then use the actual \(SN_1^* = a_1D_1^*\).
2. \(D_2 \ge (SN_2 - SN_1^*)/(a_2m_2)\), using the SN required on the **subbase** modulus. Round up, and \(SN_2^* = a_2m_2D_2^*\).
3. \(D_3 \ge (SN_3 - SN_1^* - SN_2^*)/(a_3m_3)\), using the SN required on the **subgrade** modulus.

**Example 5.3.** The required structural numbers are 2.6 over the base, 3.4 over the subbase and 4.6 over the subgrade. Use \(a_1\) = 0.42, \(a_2\) = 0.13 with \(m_2\) = 1.1, and \(a_3\) = 0.10 with \(m_3\) = 1.0. Use a minimum base thickness of 6 in.

**Surface:** \(D_1 = 2.6/0.42 = 6.19\) in. Use 6.5 in, so \(SN_1^* = 0.42(6.5) = 2.73\).

**Base:** \(D_2 = (3.4 - 2.73)/[0.13(1.1)] = 4.69\) in. That is less than the 6 in minimum, so use 6 in: \(SN_2^* = 0.13(1.1)(6) = 0.858\).

**Subbase:** \(D_3 = (4.6 - 2.73 - 0.858)/[0.10(1.0)] = 10.1\) in. Use 10.5 in.

The section is 6.5 in of asphalt, 6 in of base and 10.5 in of subbase, with a total SN of \(2.73 + 0.858 + 1.05 = 4.64 \ge 4.6\).

**Subgrade support.** The resilient modulus comes from repeated-load triaxial tests. It is often estimated from the California Bearing Ratio:

\[M_R \approx 1{,}500 \times CBR\ \text{(psi)}\]

A subgrade with CBR = 5 gives \(M_R \approx 7{,}500\) psi. The CBR is the load to push a piston 0.1 in into the soil, as a percentage of the load for a standard crushed rock. A weak subgrade is the usual reason for a thick section. Improving it, by lime or cement stabilization or by replacement, can be cheaper than adding base.

## 5.4 Rigid pavements

For a rigid pavement, AASHTO solves for the slab thickness D from the ESALs, the concrete's modulus of rupture, its elastic modulus, the drainage coefficient \(C_d\), the load transfer coefficient J, and the **modulus of subgrade reaction k**. The k value comes from a plate load test: the pressure per unit deflection, in pci. Points to know:

- Slab thickness is **insensitive to k**. Doubling k changes D by only a fraction of an inch, so a granular base under concrete is mainly for drainage and preventing pumping, not for strength.
- The **concrete flexural strength** (modulus of rupture) and the ESALs control the thickness.
- **Joints:**
  - Transverse contraction joints control where shrinkage cracks form. Jointed plain concrete pavement typically uses about 15 ft spacing, or roughly 24 times the slab thickness.
  - **Dowel bars** at transverse joints transfer load across the joint without restraining movement.
  - **Tie bars** at longitudinal joints hold lanes together.
- **Continuously reinforced concrete pavement (CRCP)** has no transverse joints. Its steel holds many fine cracks tightly closed.

## 5.5 Asphalt mixtures in brief

The surface layer is a mix of aggregate and asphalt binder. Mix design (Superpave or Marshall) is covered in the Materials module. The volumetric terms to recognize are:

- **Air voids** \(V_a\): typically designed for 4%.
- **Voids in mineral aggregate (VMA):** the space between the aggregate particles, which holds the binder and the air.
- **Voids filled with asphalt:** \(VFA = (VMA - V_a)/VMA\).

With VMA = 15% and \(V_a\) = 4%, \(VFA = 11/15 = 73\%\). Too little air leads to bleeding and rutting, and too much leads to raveling, oxidation and moisture damage.

## 5.6 Distresses and rehabilitation

Know what causes each distress, because the cause decides the fix.

| Distress | Look | Cause |
|---|---|---|
| Fatigue (alligator) cracking | interconnected cracks in the wheel paths | repeated **tensile strain at the bottom** of the asphalt; structure too thin for the traffic |
| Rutting | depressions in the wheel paths | permanent deformation in the asphalt mix, base or subgrade (vertical compressive strain) |
| Transverse (thermal) cracking | cracks across the lane at intervals | asphalt shrinking in cold weather; binder too stiff |
| Longitudinal cracking | cracks along the lane | poor joint construction, or top-down fatigue |
| Bleeding | shiny, sticky surface | too much binder or too few air voids |
| Raveling | aggregate loosening from the surface | aging binder, poor compaction |
| Potholes | holes through the surface | water entering cracks, plus traffic |
| Faulting (rigid) | step at a joint | loss of load transfer, pumping of fines |
| Pumping (rigid) | water and fines ejected at joints | water under the slab, erodible base |
| Punchouts (CRCP) | broken blocks between close cracks | loss of support, steel failure |

**Drainage** is the best prevention. Most pavement damage happens when the base or subgrade is wet. Use crowned and cross-sloped surfaces, edge drains, permeable bases and daylighted base layers.

**Rehabilitation**, from light to heavy:

1. **Preventive maintenance** on a structurally sound pavement: crack sealing, fog seal, chip seal, slurry seal or microsurfacing. These seal the surface and restore friction but add no structure.
2. **Mill and overlay:** remove the distressed surface and replace it. A structural overlay thickness is found from the SN deficiency: \(SN_{OL} = SN_{required} - SN_{effective}\), with \(D_{OL} = SN_{OL}/a_{OL}\).
3. **Full-depth reclamation:** pulverize the asphalt and base together, stabilize, and resurface.
4. **Reconstruction**, when the structure or subgrade has failed.

For rigid pavements:
- **Diamond grinding** restores smoothness after faulting.
- **Dowel bar retrofit** restores load transfer.
- **Slab replacement** and **undersealing** fix local failures.

Matching treatment to cause is a typical FE conceptual question. For example, alligator cracking is structural, so a seal coat does not fix it.

## Check yourself

**5.1** A truck has a steering axle (LEF 0.08) and two tandem axles (LEF 1.10 each). If 250 of these trucks use the design lane each day, find the ESALs over 15 years with no growth.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(TF = 0.08 + 2(1.10) = 2.28\). \(ESAL = 250(2.28)(365)(15) = 3.12 \times 10^6\).
</details>

**5.2** A pavement needs SN = 3.8. It will have a 10 in base (\(a_2\) = 0.14, \(m_2\) = 0.9) and no subbase, under an asphalt surface with \(a_1\) = 0.40. Find the minimum asphalt thickness.

<details class="check" markdown="1">
<summary>Show answer</summary>

The base supplies \(0.14(10)(0.9) = 1.26\). \(D_1 = (3.8 - 1.26)/0.40 = 6.35\) in, so use 6.5 in.
</details>

**5.3** Truck traffic grows 2% per year. What growth factor multiplies the first-year ESALs for a 25-year design?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(G = (1.02^{25} - 1)/0.02 = 32.0\), compared with 25 for no growth.
</details>

## Key points of Part 5

- **ESALs** convert mixed traffic to 18-kip single-axle passes.
  - LEFs come from tables, roughly \((P/18)^4\).
  - The truck factor is the sum of a truck's axle LEFs.
  - \(ESAL = (\text{trucks/day})(TF)(365)(n \text{ or } G)\), after the directional and lane factors.
- The growth factor is \(G = [(1 + g)^n - 1]/g\).
- **Flexible pavements:** \(SN = a_1D_1 + a_2D_2m_2 + a_3D_3m_3\).
  - Design layer by layer from the top, rounding each layer up and carrying the actual SN downward.
  - m adjusts only the unbound layers.
- The subgrade modulus is \(M_R \approx 1{,}500\,CBR\) psi. A weak subgrade drives the thickness of a flexible pavement.
- **Rigid pavements:**
  - Thickness is controlled by the concrete's flexural strength and the traffic; k has little effect.
  - Dowels at transverse joints transfer load; tie bars hold longitudinal joints.
- **Distresses:**
  - fatigue (alligator) cracking: tensile strain at the bottom of the asphalt
  - rutting: compressive strain
  - thermal cracking: cold
  - faulting and pumping: water under concrete slabs
- **Rehabilitation:** match the treatment to the cause. Seals for a surface in sound condition, overlays for structural deficiency, reconstruction for subgrade failure.

Next: [Part 6, Transportation planning and safety](/subjects/transportation-6-planning-safety/).
