---
{"slug": "materials-3-metals-wood", "domain": "MATL", "part": 3,
 "title": "Metals and Wood",
 "summary": "Reading the stress–strain curve (yield, ultimate, ductility, resilience, toughness), typical metal properties, hardness, fatigue and the endurance limit, impact and corrosion, then wood moisture, shrinkage and strength, and engineered wood and FRP.",
 "sort_order": 7, "reading_minutes": 22,
 "videos": [
            {"title": "Materials Problem - Ductility | FE Exam Review", "url": "https://www.youtube.com/watch?v=GNZh8c5vZCE", "minutes": 4.5},
            {"title": "Civil FE/PE Exam - Materials - How to Label a Stress vs Strain Diagram", "url": "https://www.youtube.com/watch?v=rwlx2pU7c1Y", "minutes": 3}],
 "quiz": {"name": "Materials quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on civil engineering materials, about 2.5 minutes each"}}
---
Parts 1 and 2 covered the materials you proportion: concrete, aggregates and asphalt. This part covers the materials you **select**: structural metals and wood. FE questions here are mostly about reading a **stress–strain curve**, computing a property from a tension test, and knowing how temperature, moisture, repeated loading and corrosion change behavior. The *FE Reference Handbook* has the relations in its Materials Science chapter and a table of typical properties in its Mechanics of Materials chapter.

## 3.1 The engineering stress–strain curve

A **tension test** pulls a standard specimen (for example 0.505 in diameter, 2 in gage length) to failure while recording load and elongation. Engineering stress and strain use the **original** dimensions:

\[\sigma = \frac{P}{A_0} \qquad \varepsilon = \frac{\delta}{L_0}\]

![Engineering stress–strain curve for a ductile steel: a straight elastic line of slope E up to the proportional limit, yield found by a line parallel to the elastic line through 0.002 strain, strain hardening up to the ultimate strength, then necking to fracture. An unloading line from a point past yield runs parallel to the elastic line, dividing the strain into permanent set and elastic recovery.](/static/figures/matl/les-metal-stress-strain.svg)

| Point or region | What it means |
|---|---|
| **Proportional limit** | End of the straight line; Hooke's law \(\sigma = E\varepsilon\) holds below it |
| **Elastic limit** | Highest stress with no permanent deformation (just above the proportional limit) |
| **Yield strength** \(\sigma_y\) | Onset of plastic flow. If there is no sharp yield point, use the **0.2% offset**: draw a line of slope \(E\) from \(\varepsilon = 0.002\) and read where it meets the curve |
| **Strain hardening** | Stress rises with plastic strain as the metal work-hardens |
| **Ultimate (tensile) strength** \(S_u\) | The maximum engineering stress, at the top of the curve |
| **Necking and fracture** | Deformation concentrates in one spot; engineering stress drops because \(A_0\) is used, although the true stress keeps rising |

**Unloading.** If you unload from a point past yield, the curve comes down **parallel to the original elastic line**. The strain splits into an **elastic recovery** \(\sigma/E\), which disappears, and a **permanent set**, which stays. Reloading follows the same line back up, so the metal now behaves as if its yield strength were higher; that is the basis of cold working.

**Ductility** is measured two ways, both from the broken specimen:

\[\%\,\text{elongation} = 100\,\frac{L_f - L_0}{L_0} \qquad \%\,\text{reduction of area} = 100\,\frac{A_0 - A_f}{A_0}\]

A material with more than about **5% elongation** is called ductile; brittle materials (cast iron, concrete, glass) fracture with little plastic strain and no necking.

**Energy measures** are areas under the curve, per unit volume:

- **Modulus of resilience**, the elastic energy up to yield: \(u_r = \dfrac{\sigma_y^2}{2E}\)
- **Toughness**, the total energy to fracture, the whole area. A quick estimate for a ductile metal is \(\dfrac{\sigma_y + S_u}{2}\,\varepsilon_f\).

> **Example 3.1: tension test.** A steel specimen, \(d_0 = 0.505\) in and \(L_0 = 2.000\) in, reaches 7,250 lb at the 0.2% offset and a maximum load of 13,000 lb. After fracture, the gage length is 2.480 in and the neck diameter is 0.320 in. Find the yield strength, ultimate strength, elongation and reduction of area.
>
> \(A_0 = \pi(0.505)^2/4 = 0.2003\) in².
>
> \(\sigma_y = 7{,}250/0.2003 = 36{,}200\) psi and \(S_u = 13{,}000/0.2003 = 64{,}900\) psi.
>
> Elongation \(= 100(2.480 - 2.000)/2.000 = 24.0\%\).
>
> Reduction of area \(= 100\left[1 - (0.320/0.505)^2\right] = 59.8\%\). This is a ductile, A36-like steel.

> **Example 3.2: permanent set.** A steel bar (\(E = 29{,}000\) ksi) is loaded to 50 ksi, past yield, where the total strain is 0.0100. What strain remains after unloading?
>
> Elastic recovery \(= 50/29{,}000 = 0.00172\).
>
> Permanent set \(= 0.0100 - 0.00172 = 0.00828\).

> **Example 3.3: resilience.** Compare the modulus of resilience of A36 (\(\sigma_y = 36\) ksi) and A992 (\(\sigma_y = 50\) ksi) steel.
>
> A36: \(u_r = 36^2/(2 \times 29{,}000) = 0.0223\) ksi = 22.3 in-lb/in³.
>
> A992: \(u_r = 50^2/(2 \times 29{,}000) = 0.0431\) ksi = 43.1 in-lb/in³. With the same \(E\), resilience goes with \(\sigma_y^2\), so it nearly doubles.

## 3.2 Typical properties of metals

Use the Handbook's table of typical material properties (Mechanics of Materials › Material Properties, Table 1 - Typical Material Properties) rather than memorized values. Some values that come up often:

| Material | E (ksi) | E (GPa) | Poisson's ratio | α (10⁻⁶/°F) | α (10⁻⁶/°C) |
|---|---|---|---|---|---|
| Steel | 29,000 | 200 | 0.30 | 6.5 | 11.7 |
| Aluminum | 10,000 | 69 | 0.33 | 13.1 | 23.6 |
| Cast iron | 14,500 | 100 | 0.21 | 6.7 | 12.1 |
| Copper | 17,000 | 117 | 0.36 | 9.3 | 16.6 |
| Wood (fir) | 1,600 | 11 | 0.33 | 1.7 | 3.0 |

Steel's thermal coefficient is close to concrete's (about 5.5–6.5 × 10⁻⁶/°F), which is one reason reinforced concrete works. Aluminum moves twice as much as steel for the same temperature change and is a third as stiff.

> **Example 3.4: thermal movement.** A 100 ft steel rail warms by 60°F. How much does it lengthen if free?
>
> \(\delta = \alpha L \Delta T = (6.5 \times 10^{-6})(1{,}200\ \text{in})(60) = 0.468\) in. An aluminum member of the same length would move 0.943 in.

**Steel grades and composition.**

- **ASTM A36**: \(F_y = 36\) ksi, \(F_u = 58\)–80 ksi; plates, angles and older shapes.
- **ASTM A992**: \(F_y = 50\) ksi, \(F_u = 65\) ksi; the standard grade for W-shapes today.
- More **carbon** raises strength and hardness but lowers ductility and weldability. Structural steels are low-carbon (about 0.25% C or less).
- **Heat treatment**: annealing softens and restores ductility; quenching makes steel hard and brittle; tempering after quenching trades some hardness back for toughness. **Cold working** raises yield strength and lowers ductility.
- **Stainless steel** has at least about 11% chromium, which forms a protective oxide film.

## 3.3 Hardness, fatigue, impact, creep, and corrosion

**Hardness** is resistance to indentation. Brinell (a hardened ball), Rockwell (a cone or ball, read directly from depth) and Vickers (a diamond pyramid) are the common scales; Part 4 covers the tests. For steels, hardness tracks tensile strength, and the Handbook gives the estimate:

\[S_u\ (\text{psi}) \approx 500\,\text{BHN} \qquad S_u\ (\text{MPa}) \approx 3.5\,\text{BHN}\]

**Fatigue** is failure under **repeated** stress well below the static strength. Cracks start at stress concentrations (holes, notches, weld toes, rough surfaces) and grow a little with each cycle. Test results are plotted as an **S–N curve**: stress amplitude against cycles to failure on a log scale.

![S–N curves on a log scale from 10 to the 3 to 10 to the 8 cycles: the steel curve falls and then levels off at about 10 to the 6 cycles at the endurance limit, while the dashed aluminum curve keeps falling.](/static/figures/matl/les-metal-sn.svg)

- **Steel has an endurance limit** \(S_e\): below it, life is effectively infinite. The curve flattens at about 10⁶–10⁷ cycles.
- For a polished steel test specimen, the Handbook estimates \(S'_e \approx 0.5\,S_u\) (for \(S_u \le 1{,}400\) MPa, about 200 ksi; above that, \(S'_e = 700\) MPa). Look for it in the Mechanical Engineering chapter (Endurance Limit for Steels), not in Materials Science. Real parts get lower values after surface, size and other modifying factors.
- **Aluminum and most nonferrous metals have no endurance limit**, so designers quote a fatigue strength at a stated number of cycles (often 5 × 10⁸).

> **Example 3.5: endurance limit.** A polished steel specimen has \(S_u = 80\) ksi. It is cycled at a fully reversed stress of ±30 ksi. Will it fail by fatigue?
>
> \(S'_e \approx 0.5(80) = 40\) ksi. Since 30 ksi < 40 ksi, the specimen should have **infinite life**. An aluminum part would not have this guarantee.

**Impact and the ductile-to-brittle transition.** The **Charpy V-notch** test measures the energy (ft-lb or J) a notched bar absorbs when broken by a swinging pendulum. Body-centered cubic metals such as **carbon steel** have a **transition temperature**: well above it they break in a ductile, high-energy way, and well below it they break in a brittle, low-energy way. Face-centered cubic metals (aluminum, copper, austenitic stainless) have no sharp transition. This is why bridge steels carry a Charpy requirement at a temperature tied to the climate zone.

**Creep** is slow, continuing strain under a **constant** load. It matters for metals at high temperature (roughly above 0.4 of the melting point in kelvin), for concrete (long-term deflection) and for wood (load-duration effects).

**Corrosion** of steel is an electrochemical cell: an **anode** that loses metal, a **cathode**, an electrolyte (moisture), and a metallic path between them. In the **galvanic series**, the more active metal (zinc, magnesium, aluminum) becomes the anode and corrodes, protecting the more noble one (copper, stainless steel). That is how **galvanizing** (a zinc coating) and **sacrificial anodes** protect steel. Joining dissimilar metals in a wet environment, for example a copper fitting on steel pipe, speeds up corrosion of the more active one.

## 3.4 Wood

Wood is **anisotropic**: its properties depend on direction relative to the grain.

- **Parallel to the grain** it is strong and stiff, in both compression and tension.
- **Perpendicular to the grain** its compressive strength is a small fraction of that, and its tensile strength is very low. Avoid tension across the grain.

**Moisture content** is always on an **oven-dry basis**:

\[MC = 100\,\frac{W_{wet} - W_{oven\text{-}dry}}{W_{oven\text{-}dry}}\]

so green wood can have MC above 100%. Water sits in two places:

- **Free water** in the cell cavities. Losing it changes weight only.
- **Bound water** in the cell walls. The **fiber saturation point (FSP)**, about **28–30% MC**, is where the cavities are empty but the walls are still saturated.

![Shrinkage from the green dimension plotted against moisture content: zero above the fiber saturation point at about 28 to 30 percent, then increasing linearly as the wood dries toward zero moisture content.](/static/figures/matl/les-wood-shrink.svg)

Below the FSP, as bound water leaves, wood **shrinks** and **gains strength and stiffness**. Shrinkage is roughly proportional to the drop in MC below the FSP:

\[\text{shrinkage} \approx S_{total}\,\frac{FSP - MC}{FSP}\]

where \(S_{total}\) is the shrinkage from green to oven-dry. Tangential shrinkage (around the growth rings) is about twice radial shrinkage, and longitudinal shrinkage is negligible. That difference is why boards cup and check.

**Specific gravity** of wood is based on the **oven-dry mass** and the **volume at a stated MC**. Higher specific gravity means higher strength, so it is the best single indicator of wood quality.

> **Example 3.6: moisture and shrinkage.** A wood sample weighs 52.0 g as received and 40.0 g after oven-drying. A 10.00 in wide flat-sawn board of the same species is installed green; its total tangential shrinkage is 7.5% and the FSP is 30%. Find the sample's MC and the board's width at 12% MC.
>
> \(MC = 100(52.0 - 40.0)/40.0 = 30.0\%\), right at the FSP.
>
> Shrinkage from green to 12% \(= 7.5(30 - 12)/30 = 4.5\%\), so the width loses \(0.045(10.00) = 0.45\) in, leaving 9.55 in.

**Allowable stresses** for sawn lumber come from the NDS (*National Design Specification for Wood Construction*) as **reference design values** (\(F_b\), \(F_t\), \(F_v\), \(F_c\), \(F_{c\perp}\), \(E\)). They are multiplied by **adjustment factors**:

\[F'_b = F_b\,C_D\,C_M\,C_t\,C_L\,C_F \cdots\]

At FE level, know the two that change most often:

- **Load duration** \(C_D\): wood carries a short load better than a long one. \(C_D\) = 0.9 permanent, 1.0 ten years (occupancy live load), 1.15 two months (snow), 1.25 seven days (construction), **1.6 ten minutes (wind and earthquake)**, 2.0 impact.
- **Wet service** \(C_M\) (below 1.0) when MC in service will exceed 19%.

> **Example 3.7.** A member has \(F_b = 1{,}000\) psi. Find \(F'_b\) for wind load (\(C_D = 1.6\)) in wet service (\(C_M = 0.85\)), with the other factors 1.0.
>
> \(F'_b = 1{,}000(1.6)(0.85) = 1{,}360\) psi.

**Engineered materials.**

- **Glued-laminated timber (glulam)**: dimension lumber laminations glued together, with the best grades placed at the top and bottom where bending stress is highest. Long spans, curved shapes.
- **Laminated veneer lumber (LVL)** and **parallel strand lumber (PSL)**: thin veneers or strands glued with the grain parallel. Uniform, strong and dimensionally stable; used for beams and headers.
- **Cross-laminated timber (CLT)**: layers glued at right angles, for floor and wall panels.
- **Fiber-reinforced polymer (FRP)**: glass, carbon or aramid fibers in a polymer matrix. High strength and corrosion resistance, but linear elastic to a brittle failure with a low modulus (for glass). Used for rebar, strengthening wraps and bridge decks.

## Check yourself

**Check yourself 3.1.** An aluminum tension specimen has a 50 mm gage length and a 12.5 mm diameter. After fracture, the gage length is 56 mm and the neck diameter is 9.0 mm. Find the percent elongation and the reduction of area.

<details class="check" markdown="1">
<summary>Show answer</summary>

Elongation \(= 100(56 - 50)/50 = 12.0\%\). Reduction of area \(= 100[1 - (9.0/12.5)^2] = 48.2\%\). With more than 5% elongation, it is ductile.
</details>

**Check yourself 3.2.** A polished steel specimen has \(S_u = 600\) MPa. Estimate its endurance limit. Will a fully reversed stress amplitude of 250 MPa cause fatigue failure?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(S'_e \approx 0.5(600) = 300\) MPa. Since 250 MPa is below it, the specimen should have infinite life. The same stress on aluminum would eventually cause failure because aluminum has no endurance limit.
</details>

**Check yourself 3.3.** A lumber sample weighs 125.0 g wet and 100.0 g oven-dry. What is its moisture content, and has it started to shrink?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(MC = 100(125.0 - 100.0)/100.0 = 25.0\%\), on the oven-dry basis (not 20%, which would use the wet weight). That is below the FSP of about 28–30%, so it has started to shrink and gain strength.
</details>

## Key points of Part 3

* Engineering \(\sigma = P/A_0\) and \(\varepsilon = \delta/L_0\). Yield by the 0.2% offset; ultimate at the peak of the curve.
* Unloading is parallel to the elastic line: permanent set = total strain − \(\sigma/E\).
* Ductility: % elongation and % reduction of area. Resilience \(\sigma_y^2/2E\); toughness is the whole area.
* Steel \(E\) = 29,000 ksi (200 GPa) for every grade; A36 \(F_y\) = 36 ksi, A992 \(F_y\) = 50 ksi.
* \(S_u \approx 500\) BHN (psi). Steel's endurance limit \(\approx 0.5 S_u\); aluminum has none.
* Carbon steel turns brittle below its transition temperature (Charpy). The more active metal in a galvanic couple corrodes.
* Wood MC is on the oven-dry basis; FSP ≈ 28–30%. Below the FSP, wood shrinks and gets stronger.
* NDS: \(F' = F \times C_D \times C_M \times \cdots\); \(C_D\) = 1.6 for wind and earthquake, 0.9 for permanent load.
