---
{"slug": "geotechnical-5-retaining-stabilization", "domain": "GEO", "part": 5,
 "title": "Retaining Structures and Soil Stabilization",
 "summary": "At-rest, active and passive earth pressure (Rankine and Coulomb), pressure diagrams with water and surcharge, retaining wall checks for overturning, sliding and bearing, sheet piles and braced cuts, and soil stabilization methods and geosynthetics.",
 "sort_order": 12, "reading_minutes": 22,
 "videos": [
            {"title": "Civil FE Exam Concepts - Geotechnical Engineering - Lateral Earth Pressure", "url": "https://www.youtube.com/watch?v=IcZHom6tgzI", "minutes": 19},
            {"title": "FE Review - Geotechnical Engineering - Stability of retaining structures", "url": "https://www.youtube.com/watch?v=noffacKjYtQ", "minutes": 13}],
 "quiz": {"name": "Geotechnical Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on geotechnical engineering, about 3 minutes each"}}
---
Retaining-structure questions on the FE exam follow one recipe: find the earth pressure coefficient, draw the pressure diagram, turn it into forces, and check the wall. The *FE Reference Handbook* gives the Rankine coefficients, the at-rest coefficient and the wall stability relations in its geotechnical section. Soil stabilization questions are mostly conceptual: match the method to the soil and the problem.

## 5.1 At-rest, active and passive pressure

The horizontal stress on a wall depends on how the wall moves:

- **At rest** (no movement): a basement wall or a braced wall that cannot yield.
- **Active** (the wall moves *away* from the soil): the soil expands sideways and the pressure drops to its minimum. A movement of about 0.001H to 0.004H is enough.
- **Passive** (the wall is pushed *into* the soil): the pressure rises to its maximum. This needs much more movement, often 0.01H to 0.05H, which is why designers often discount passive resistance.

For a cohesionless soil with a vertical wall and a level backfill:

| State | Coefficient | Typical value (φ′ = 30°) |
|---|---|---|
| At rest | \(K_0 = 1 - \sin\phi'\) | 0.50 |
| Rankine active | \(K_a = \tan^2(45^\circ - \phi'/2) = \dfrac{1 - \sin\phi'}{1 + \sin\phi'}\) | 0.333 |
| Rankine passive | \(K_p = \tan^2(45^\circ + \phi'/2) = 1/K_a\) | 3.00 |

The lateral **effective** stress is \(\sigma'_h = K\sigma'_v\). With a triangular diagram (dry, uniform soil), the resultant per unit length of wall is

\[P = \tfrac12 K\gamma H^2, \quad \text{acting at } H/3 \text{ above the base}\]

**Example 5.1.** A 15 ft wall retains dry sand with γ = 120 pcf and φ′ = 30°.

\[P_a = \tfrac12\left(\tfrac13\right)(120)(15)^2 = 4{,}500\ \text{lb/ft}, \qquad P_0 = \tfrac12(0.50)(120)(15)^2 = 6{,}750\ \text{lb/ft}\]

Both act 5 ft above the base. If the same wall were pushed into the soil, \(P_p = \tfrac12(3.0)(120)(15)^2 = 40{,}500\) lb/ft: nine times the active force.

## 5.2 Pressure diagrams: layers, water and surcharge

Real walls have a water table, more than one soil, or a load on the backfill. Build the diagram in pieces:

1. Compute the **vertical effective stress** \(\sigma'_v\) at the top, at each layer boundary, at the water table and at the base. Below the water table use \(\gamma' = \gamma_{sat} - \gamma_w\).
2. Multiply by K of the soil at that depth: \(\sigma'_h = K\sigma'_v\). At a layer boundary the pressure jumps, because K changes.
3. A uniform **surcharge** q adds \(Kq\) at every depth: a rectangle.
4. Add the **water pressure** \(u = \gamma_w z_w\) separately, with no K. Water pushes equally in all directions.
5. Split the diagram into rectangles and triangles, find each force and its height, and add them.

![Wall with a surcharge and a water table: the effective earth pressure diagram (surcharge rectangle, soil triangles) and the separate water pressure triangle](/static/figures/geo/les-wall-pressure.svg)

**Example 5.2.** A 20 ft wall retains sand with φ′ = 32° (\(K_a\) = 0.307), γ = 115 pcf above the water table and γsat = 125 pcf below it. The water table is 8 ft below the top, and a surcharge of 250 psf acts on the backfill.

Vertical effective stresses:

\[\sigma'_v = 250\ \text{psf (top)}, \quad 250 + 115(8) = 1{,}170\ \text{psf (water table)}, \quad 1{,}170 + (125 - 62.4)(12) = 1{,}921\ \text{psf (base)}\]

| Piece | Force (lb/ft) | Height above base (ft) | Moment (lb-ft/ft) |
|---|---|---|---|
| Surcharge: 0.307(250)(20) | 1,536 | 10.0 | 15,360 |
| Soil above the water table: ½(0.307)(115)(8)² | 1,131 | 12 + 8/3 = 14.67 | 16,580 |
| Same soil, its pressure carried down: 0.307(920)(12) | 3,392 | 6.0 | 20,350 |
| Submerged soil: ½(0.307)(62.6)(12)² | 1,385 | 4.0 | 5,540 |
| Water: ½(62.4)(12)² | 4,493 | 4.0 | 17,970 |
| **Total** | **11,937** | **6.35** | **75,810** |

The resultant is 11,940 lb/ft at 75,810/11,937 = 6.35 ft above the base. The water alone is 38% of it, which is why retaining walls have **drains and weep holes**: keep the water out and the wall sees only the effective earth pressure.

## 5.3 Cohesive soils and Coulomb's theory

With cohesion, Rankine's relations become

\[\sigma_a = K_a\sigma_v - 2c\sqrt{K_a}, \qquad \sigma_p = K_p\sigma_v + 2c\sqrt{K_p}\]

The active pressure is negative (tension) near the top, down to the **tension crack depth**

\[z_c = \frac{2c}{\gamma\sqrt{K_a}} \qquad \left(= \frac{2c}{\gamma}\ \text{when}\ \phi = 0\right)\]

Soil cannot pull on a wall, so ignore the tension zone, and expect the crack to fill with water in a storm.

**Coulomb's theory** adds friction between the wall and the soil (angle δ, often taken as \(\tfrac23\phi'\)), a sloping back face and a sloping backfill. Its \(K_a\) is a little smaller than Rankine's for a rough wall, and the resultant acts at angle δ from the normal to the wall. The Handbook has no Coulomb coefficient, only Rankine's \(K_A\) and \(K_P\) and the at-rest \(K_0\). On the FE exam, use Rankine unless the problem gives δ or a sloping wall and supplies the Coulomb \(K_a\).

## 5.4 Retaining wall stability

A cantilever or gravity wall is checked as a rigid block for three failures:

![Cantilever retaining wall: weights of the stem, base and soil over the heel, the active force at H/3, and the trapezoidal bearing pressure under the base](/static/figures/geo/les-wall-cantilever.svg)

- **Overturning** about the toe: \(FS_{OT} = \dfrac{\Sigma M_R}{\Sigma M_O} \ge 2.0\) (1.5 for some codes). Resisting moments come from the weights (stem, base, soil over the heel); the overturning moment comes from the lateral force.
- **Sliding** along the base: \(FS_{sl} = \dfrac{\mu\Sigma V + P_p}{P_a} \ge 1.5\), with \(\mu = \tan\delta\) (δ is often \(\tfrac23\phi'\) of the foundation soil). Passive resistance at the toe is often ignored or reduced. The Handbook writes it as \(FS_{sliding} = \dfrac{(\Sigma V)\tan\delta + BC_a + P_p}{P_a\cos\alpha}\), with \(\delta = k_1\phi_2\) and \(C_a = k_2C_2\) (\(k_1\), \(k_2\) given, from ½ to ⅔) for the foundation soil; with \(c = 0\) and a horizontal \(P_a\) it is the same check.
- **Bearing** under the base: locate the resultant, then find the eccentricity e from the center of the base.

\[\bar{x} = \frac{\Sigma M_R - \Sigma M_O}{\Sigma V}, \qquad e = \frac{B}{2} - \bar{x}, \qquad q_{max,\,min} = \frac{\Sigma V}{B}\left(1 \pm \frac{6e}{B}\right)\]

Keep \(e \le B/6\) (the **middle third**) so the whole base stays in compression, and compare \(q_{max}\) with the allowable bearing pressure.

**Example 5.3.** A cantilever wall is 16 ft high from the bottom of the base. The stem is 1.5 ft thick; the base is 10 ft wide and 1.5 ft thick, with a 2.5 ft toe and a 6 ft heel. The backfill is level sand, γ = 120 pcf and φ′ = 30° (\(K_a\) = 1/3), and concrete weighs 150 pcf. Use μ = 0.55 and ignore passive pressure. Take moments about the toe, per foot of wall.

| Item | Force (lb/ft) | Arm from toe (ft) | Moment (lb-ft/ft) |
|---|---|---|---|
| Stem: 1.5 × 14.5 × 150 | 3,263 | 2.5 + 0.75 = 3.25 | 10,603 |
| Base: 10 × 1.5 × 150 | 2,250 | 5.00 | 11,250 |
| Soil over heel: 6 × 14.5 × 120 | 10,440 | 2.5 + 1.5 + 3 = 7.00 | 73,080 |
| **ΣV, ΣM_R** | **15,953** | | **94,933** |

The active force on the vertical plane through the heel is \(P_a = \tfrac12(\tfrac13)(120)(16)^2 = 5{,}120\) lb/ft at 16/3 = 5.33 ft, so \(\Sigma M_O = 27{,}307\) lb-ft/ft.

\[FS_{OT} = \frac{94{,}933}{27{,}307} = 3.48 \qquad FS_{sl} = \frac{0.55(15{,}953)}{5{,}120} = 1.71\]

\[\bar{x} = \frac{94{,}933 - 27{,}307}{15{,}953} = 4.24\ \text{ft}, \qquad e = 5.00 - 4.24 = 0.76\ \text{ft} < B/6 = 1.67\ \text{ft}\]

\[q = \frac{15{,}953}{10}\left(1 \pm \frac{6(0.76)}{10}\right) = 2{,}323\ \text{psf at the toe and}\ 867\ \text{psf at the heel}\]

All three checks pass. The heel soil is the biggest stabilizing weight, which is why cantilever walls have long heels.

## 5.5 Sheet piles and braced cuts

- **Cantilever sheet piles** resist the active pressure behind them with passive pressure in front of the embedded length. They suit retained heights up to about 15 ft. **Anchored** (tied-back) sheet piles add a tie rod or anchor near the top and can retain more.
- **Braced cuts** (temporary excavations with struts) don't develop the triangular Rankine diagram, because the struts stop the top from moving. Design uses Peck's **apparent pressure envelopes**: a uniform \(0.65K_a\gamma H\) for sands, and envelopes based on \(\gamma H\) and the undrained strength for clays. Strut loads come from the tributary area of the envelope.

## 5.6 Soil stabilization

Stabilization improves a weak soil in place instead of replacing it. Match the method to the soil:

| Method | Best for | What it does |
|---|---|---|
| Compaction (rollers) | most fill | densifies placed lifts to a specified percent of Proctor density |
| Dynamic compaction | loose sands, old fills | drops a heavy weight to densify deep layers |
| Vibroflotation, stone columns | loose sands (stone columns also in soft clays) | vibrates and densifies; stone columns add stiff drains |
| Lime | plastic clays | lowers plasticity and swelling, dries wet clay, adds strength |
| Portland cement | granular and low-plasticity soils | binds particles into soil-cement |
| Fly ash | many soils, often with lime | pozzolanic binder |
| Preloading with wick (prefabricated vertical) drains | soft clays | consolidates the clay before construction; drains shorten the drainage path |
| Grouting | sands, gravels, fissured rock | fills voids, cuts seepage, adds strength |

**Geosynthetics** serve one or more of these functions:

- **Separation:** a geotextile keeps aggregate from mixing into a soft subgrade.
- **Filtration:** a geotextile lets water pass while holding soil back (behind walls, around drains).
- **Drainage:** geocomposites carry water in their plane.
- **Reinforcement:** geogrids and strong geotextiles carry tension in soil, as in **mechanically stabilized earth (MSE) walls** and reinforced slopes.
- **Containment:** geomembranes are impermeable liners for landfills and ponds.

![MSE wall: facing panels, layers of geogrid reinforcement extending into the backfill, and a drain behind the reinforced zone](/static/figures/geo/les-stab-mse.svg)

<div class="watch" markdown="1">
**Watch for these traps**

- Multiplying the water pressure by K. Only the **effective** stress gets K; add \(\gamma_w z\) separately.
- Using the total unit weight below the water table for the earth pressure. Use \(\gamma' = \gamma_{sat} - \gamma_w\).
- Placing a surcharge resultant at H/3. A surcharge gives a rectangle, so its resultant acts at **H/2**.
- Taking moments about the heel or the center. Overturning is about the **toe**.
- Measuring e from the toe. Eccentricity is measured from the **center** of the base: \(e = B/2 - \bar{x}\).
- Using \(K_p\) where the wall moves away from the soil, or crediting full passive resistance that needs large movement.
</div>

## Check yourself

**5.1** Find the passive resistance in front of a wall with 4 ft of embedment in sand with γ = 110 pcf and φ′ = 34°.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(K_p = \tan^2(45^\circ + 17^\circ) = 3.54\). \(P_p = \tfrac12(3.54)(110)(4)^2 = 3{,}113\) lb/ft, acting 4/3 = 1.33 ft above the bottom of the embedment.
</details>

**5.2** A vertical cut is made in saturated clay with \(s_u\) = 400 psf (φ = 0) and γ = 120 pcf. How deep is the tension crack zone?

<details class="check" markdown="1">
<summary>Show answer</summary>

With φ = 0, \(K_a\) = 1, so \(z_c = 2c/\gamma = 2(400)/120 = 6.67\) ft. (An unsupported vertical cut in this clay stands to about twice that, \(4c/\gamma\) = 13.3 ft, in theory.)
</details>

**5.3** A wall base is 8 ft wide. The vertical load is 12,000 lb/ft, and the resultant crosses the base 3.2 ft from the toe. Find the toe and heel pressures.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(e = 4.0 - 3.2 = 0.80\) ft, less than B/6 = 1.33 ft. \(q = (12{,}000/8)(1 \pm 6(0.80)/8) = 1{,}500(1 \pm 0.60)\): **2,400 psf** at the toe and **600 psf** at the heel.
</details>

## Key points of Part 5

- \(K_0 = 1 - \sin\phi'\); \(K_a = \tan^2(45^\circ - \phi'/2)\); \(K_p = \tan^2(45^\circ + \phi'/2) = 1/K_a\). Active needs little wall movement, passive a lot.
- \(\sigma'_h = K\sigma'_v\); add the water pressure \(\gamma_w z_w\) and the surcharge rectangle \(Kq\) separately. A triangle's resultant is at H/3, a rectangle's at H/2.
- Cohesion lowers the active pressure by \(2c\sqrt{K_a}\); tension crack depth \(z_c = 2c/(\gamma\sqrt{K_a})\).
- Wall checks: \(FS_{OT} = \Sigma M_R/\Sigma M_O\) about the toe; \(FS_{sl} = (\mu\Sigma V + P_p)/P_a\); \(q = (\Sigma V/B)(1 \pm 6e/B)\) with \(e = B/2 - \bar{x} \le B/6\).
- Braced cuts use apparent pressure envelopes (\(0.65K_a\gamma H\) in sand), not the Rankine triangle.
- Stabilization: lime for plastic clays, cement for granular soils, wick drains with preloading for soft clays, dynamic compaction or vibroflotation for loose sands. Geosynthetics separate, filter, drain, reinforce and contain.
