---
{"slug": "structures-1-loads", "domain": "STR", "part": 1,
 "title": "Loads, Load Combinations, and Load Paths",
 "summary": "The six-part Structural Engineering module: loads, determinate analysis, deflections and columns, indeterminate structures, steel design, and concrete design. Part 1 covers design loads, LRFD and ASD load combinations, tributary areas and load paths, live load reduction, and influence lines.",
 "sort_order": 11, "reading_minutes": 22,
 "videos": [
            {"title": "FE Exam Concepts - Structural Engineering - Load Path and Tributary Area", "url": "https://www.youtube.com/watch?v=rUvMwH9Ucqw", "minutes": 3},
            {"title": "FE Exam Review - FE Civil - Structural Engineering - Influence Lines (Beams)", "url": "https://www.youtube.com/watch?v=iCcuwN0kqvw", "minutes": 15}],
 "quiz": {"name": "Structural Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on structural engineering, about 3 minutes each"}}
---
Structural Engineering is worth about **10–15 questions** on the FE Civil exam, one of the largest subjects. The NCEES specification lists eight topics:
- analysis of determinate beams, columns, trusses and frames
- their deflections
- column analysis
- determinacy and stability
- elementary indeterminate structures
- loads, load combinations and load paths
- steel design
- reinforced concrete design

The analysis questions build on [Statics](/subjects/statics-1-forces-moments/) and [Mechanics of Materials](/subjects/mechanics-1-axial/). The design questions use the AISC and ACI material reproduced in the *FE Reference Handbook*.

This module has **six parts**, followed by a 25-question quiz:

1. **Loads and load paths** (this part)
2. Determinacy and analysis of determinate structures
3. Deflections and columns
4. Indeterminate structures
5. Steel design
6. Reinforced concrete design

<div class="watch" markdown="1">
**How to study**

1. **Open the *FE Reference Handbook*** to the Civil Engineering chapter's structural section as you read: load combinations, structural analysis (determinacy, unit load deflections, fixed-end moments), and the steel and concrete design pages. The beam deflection tables are in the Mechanics of Materials chapter. On the exam you look formulas up rather than recall them.
2. **Know which factors go with which method.** LRFD uses factored loads and φ times the nominal strength; ASD uses service loads and the nominal strength divided by Ω. Mixing them is the most common design mistake.
3. **Draw the load path before you calculate.** Most load questions turn on picking the right tributary width or area.
4. **Try each Check yourself problem** before opening the answer.
</div>

## 1.1 Types of load

- **Dead load (D):** the weight of the structure and anything permanently attached to it, such as the slab, beams, finishes, ceilings and mechanical equipment. Compute it from unit weights: normal-weight concrete is about 150 lb/ft³, so a 6 in slab weighs 75 psf.
- **Live load (L):** occupancy loads that move or change. ASCE 7 gives minimum uniform values, for example 40 psf for residential floors, 50 psf for offices, 100 psf for corridors on the first floor and assembly areas, and 20 psf for an ordinary roof (**roof live load, Lr**).
- **Snow (S), rain (R):** roof loads. The flat-roof snow load is a fraction of the ground snow load, adjusted for exposure, thermal condition and importance.
- **Wind (W):** a lateral pressure that grows with height and with the square of the wind speed. The velocity pressure is \(q_z = 0.00256 K_z K_{zt} K_d V^2\) psf (V in mph).
- **Earthquake (E):** a lateral inertia force. At FE level, the base shear is \(V = C_s W\), the seismic response coefficient times the building's effective seismic weight.

Wind and earthquake loads are **reversible**. The structure must resist them acting in either direction, and uplift or overturning often governs with the smallest dead load.

## 1.2 Load combinations: LRFD and ASD

Two design philosophies are in use, and the FE exam uses both:

| | LRFD (strength design) | ASD (allowable stress design) |
|---|---|---|
| Loads | Factored, e.g. 1.2D + 1.6L | Service (unfactored) combinations |
| Resistance | \(\phi R_n\), φ ≤ 1 | \(R_n/\Omega\), Ω > 1 |
| Requirement | \(R_u \le \phi R_n\) | \(R_a \le R_n/\Omega\) |

ACI concrete design uses strength design (LRFD-style). AISC steel design allows either.

The basic **LRFD combinations** of ASCE 7 are:

1. \(1.4D\)
2. \(1.2D + 1.6L + 0.5(L_r \text{ or } S \text{ or } R)\)
3. \(1.2D + 1.6(L_r \text{ or } S \text{ or } R) + (L \text{ or } 0.5W)\)
4. \(1.2D + 1.0W + L + 0.5(L_r \text{ or } S \text{ or } R)\)
5. \(1.2D + 1.0E + L + 0.2S\)
6. \(0.9D + 1.0W\)
7. \(0.9D + 1.0E\)

The basic **ASD combinations** are D; D + L; D + (Lr or S or R); D + 0.75L + 0.75(Lr or S or R); D + (0.6W or 0.7E); and 0.6D + 0.6W for uplift. The handbook (ASCE 7-16) also lists D + 0.75L + 0.75(0.6W) + 0.75(Lr or S or R), D + 0.75L + 0.75(0.7E) + 0.75S, and 0.6D + 0.7E. Editions of ASCE 7 differ in small details (for example, the snow term in combination 5), so use the set printed in your Handbook.

Compute **every** combination that applies and design for the largest. With wind or earthquake, also check the 0.9D (or 0.6D) combinations for uplift and overturning, where dead load helps.

> **Example 1.1: Governing combination.** A beam's moments are \(M_D = 40\) kip-ft, \(M_L = 60\) kip-ft, \(M_{Lr} = 10\) kip-ft and \(M_W = \pm 30\) kip-ft. Find the LRFD design moment.
>
> | Combination | Mu (kip-ft) |
> |---|---|
> | 1.4D | 56 |
> | 1.2D + 1.6L + 0.5Lr | 48 + 96 + 5 = **149** |
> | 1.2D + 1.6Lr + L | 48 + 16 + 60 = 124 |
> | 1.2D + 1.0W + L + 0.5Lr | 48 + 30 + 60 + 5 = 143 |
> | 0.9D − 1.0W | 36 − 30 = 6 |
>
> \(M_u = 149\) kip-ft, from combination 2. The 0.9D − W case shows the beam stays in positive bending even with wind reversed.

## 1.3 Tributary areas and the load path

Gravity load flows **slab → beams → girders → columns → foundation**. Each member collects load from its **tributary area**: the area closer to it than to the neighboring parallel members.

![Floor framing plan with girders spanning 30 ft between columns and beams spanning 25 ft at 10 ft spacing. A beam's tributary strip is 10 ft wide; an interior column's tributary area is 30 ft × 25 ft = 750 ft².](/static/figures/str/les-load-plan.svg)

- **Beam:** tributary width = half the spacing on each side. For beams at 10 ft, it is 10 ft, so the uniform load is \(w = (\text{pressure})(10\ \text{ft})\).
- **Girder:** carries the beam reactions as point loads, plus its own small strip if the slab bears on it.
- **Interior column:** tributary area = (half the span each way) × (half the span each way) = one full bay area. For an **edge** column it is half that, and for a **corner** column a quarter.

> **Example 1.2: Beam, girder and column loads.** In the plan above, D = 80 psf and L = 50 psf. Find the factored beam moment, the girder's point loads and the interior column load for one floor.
>
> Factored pressure: \(1.2(80) + 1.6(50) = 176\) psf.
>
> Beam (10 ft wide, 25 ft span): \(w_u = 176(10) = 1{,}760\) lb/ft = 1.76 kips/ft, so
> \[M_u = \frac{w_u L^2}{8} = \frac{1.76(25)^2}{8} = 137.5\ \text{kip-ft}, \qquad R = \frac{1.76(25)}{2} = 22\ \text{kips}\]
>
> Girder: at each interior beam it picks up a reaction from both sides, \(2(22) = 44\) kips, at the third points of its 30 ft span.
>
> Interior column: \(A_T = 30 \times 25 = 750\) ft², so \(P_u = 750(176) = 132{,}000\) lb = **132 kips** per floor.

**Live load reduction.** Members with large tributary areas are unlikely to see full live load everywhere at once. ASCE 7 allows

\[L = L_o\left(0.25 + \frac{15}{\sqrt{K_{LL} A_T}}\right)\]

when \(K_{LL}A_T \ge 400\) ft². \(K_{LL} = 4\) for interior columns and 2 for interior beams. L may not be less than 0.50L₀ for members supporting one floor, or 0.40L₀ for two or more. It is not allowed for live loads above 100 psf or for assembly uses. For the column above: \(K_{LL}A_T = 3{,}000\) ft², factor = 0.25 + 15/54.8 = 0.524, so L = 26.2 psf.

## 1.4 Influence lines and moving loads

An **influence line** shows how one response (a reaction, or the shear or moment at one point) changes as a **unit load** moves across the structure. It answers two questions: where to put a live load to get the maximum effect, and what that maximum is.

- **Concentrated load P:** effect = P × the ordinate under the load. Put it at the peak.
- **Uniform load w:** effect = w × the area under the influence line where the load is placed. For the maximum positive effect, load only the positive parts.

**Müller-Breslau principle.** The influence line for a response has the shape of the structure's deflected shape when that response's restraint is removed and given a unit displacement. For determinate structures the result is made of straight lines, so you can sketch it quickly:

- **Reaction at A:** lift support A by 1. It is a line from 1 at A to 0 at the other support.
- **Shear at C:** cut the beam at C and slide the two sides apart by a total of 1, keeping them parallel. The line drops to \(-a/L\) just left of C and jumps to \(+b/L\) just right of it.
- **Moment at C:** put a hinge at C and rotate it. The result is a triangle with peak \(ab/L\) at C.

![Influence lines for a 40 ft simple beam: the moment at midspan is a triangle with a 10 ft peak; the shear at C, 10 ft from A, runs from −0.25 just left of C to +0.75 just right of it.](/static/figures/str/les-load-il.svg)

> **Example 1.3: Maximum moment and shear from moving loads.** For the 40 ft simple beam above, find (a) the maximum midspan moment from a 20-kip moving load and from a 1.5 kips/ft uniform live load of any length, and (b) the maximum positive shear at C from the uniform load.
>
> (a) The midspan ordinate is \(ab/L = 20(20)/40 = 10\) ft.
> \[M_{max} = 20(10) = 200\ \text{kip-ft}, \qquad M_{max} = 1.5 \times \tfrac12(40)(10) = 300\ \text{kip-ft}\]
>
> (b) Load only the positive part of the shear influence line, from C to B:
> \[V_{max} = 1.5 \times \tfrac12(30)(0.75) = 16.9\ \text{kips}\]
> A load on AC would subtract \(1.5 \times \tfrac12(10)(0.25) = 1.9\) kips, so leave it unloaded.

For **two or more moving loads** (a truck), try each axle at the peak and add the other axles' loads × their ordinates. A 20-kip and a 10-kip axle 10 ft apart at midspan of the 40 ft beam give \(20(10) + 10(5) = 250\) kip-ft with the heavier axle at the peak.

## Check yourself

**1.** A column carries \(P_D = 120\) kips, \(P_L = 80\) kips and \(P_S = 30\) kips. What is the governing LRFD axial load?

<details class="check" markdown="1">
<summary>Show answer</summary>

1.4D = 168; 1.2D + 1.6L + 0.5S = 144 + 128 + 15 = **287 kips**; 1.2D + 1.6S + L = 144 + 48 + 80 = 272. Combination 2 governs: \(P_u = 287\) kips.
</details>

**2.** An interior column supports a floor with bays of 24 ft × 30 ft, a dead load of 90 psf and a live load of 40 psf. Without live load reduction, what is the factored column load from that floor?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(A_T = 24 \times 30 = 720\) ft². Factored pressure = 1.2(90) + 1.6(40) = 172 psf. \(P_u = 720(172) = 123{,}840\) lb ≈ **124 kips**.
</details>

**3.** On a 30 ft simple span, what is the maximum moment at a point 10 ft from the left support from (a) a 15-kip moving load and (b) a 2 kips/ft uniform live load?

<details class="check" markdown="1">
<summary>Show answer</summary>

The influence line peak is \(ab/L = 10(20)/30 = 6.67\) ft. (a) \(15(6.67) = \) **100 kip-ft**. (b) \(2 \times \tfrac12(30)(6.67) = \) **200 kip-ft**, with the whole span loaded.
</details>

## Key points of Part 1

- Dead load is permanent (concrete ≈ 150 lb/ft³); live loads come from ASCE 7 tables (offices 50 psf, residential 40 psf, roofs 20 psf). Wind and earthquake act in either direction.
- **LRFD:** \(R_u \le \phi R_n\) with factored loads. **ASD:** \(R_a \le R_n/\Omega\) with service loads. Do not mix them.
- Check every combination. 1.2D + 1.6L + 0.5(Lr or S or R) usually governs gravity design; 0.9D + W checks uplift.
- Tributary width of a beam = its spacing (half on each side). An interior column's tributary area is one bay; an edge column's is half a bay, a corner column's a quarter.
- Live load reduction: \(L = L_o(0.25 + 15/\sqrt{K_{LL}A_T})\), at least 0.50L₀ (one floor) or 0.40L₀ (more floors).
- Influence lines: point load × ordinate, uniform load × area. Moment at C peaks at \(ab/L\); shear at C jumps from \(-a/L\) to \(+b/L\).

Next: [Part 2, Determinacy and analysis of determinate structures](/subjects/structures-2-determinacy-analysis/).
