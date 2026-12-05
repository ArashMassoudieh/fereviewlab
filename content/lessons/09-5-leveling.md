---
{"slug": "surveying-5-leveling", "domain": "SURV", "part": 5,
 "title": "Leveling",
 "summary": "Differential leveling with HI = elev + BS and elev = HI − FS, level notes and the arithmetic check, adjusting a misclosure, curvature and refraction, reciprocal and trigonometric leveling, percent grades, and stadia, with the module summary.",
 "sort_order": 9, "reading_minutes": 24,
 "videos": [
            {"title": "FE Review - Surveying - Differential Leveling", "url": "https://www.youtube.com/watch?v=FfAa88kG8mc", "minutes": 16},
            {"title": "FE Exam: Surveying - Trigonometric Leveling", "url": "https://www.youtube.com/watch?v=b6V6q3ZvNB4", "minutes": 8}],
 "quiz": {"name": "Surveying quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on surveying, about 3 minutes each"}}
---
Leveling finds **differences in elevation**. It's the most frequently tested surveying skill on the FE because the arithmetic is quick and the traps are predictable. Expect a set of rod readings to reduce, a misclosure to distribute, a curvature-and-refraction correction, or an elevation along a grade. The *FE Reference Handbook* (10.6) doesn't give the leveling equations, the curvature-and-refraction formula or the stadia relations, so know them. Most of it is bookkeeping with two equations.

## 5.1 Differential leveling

An automatic level sweeps out a **horizontal line of sight**. A graduated rod is held on a point of known elevation, usually a **benchmark (BM)**, and then on the point to be found.

- **Backsight (BS):** the rod reading on a point of **known** elevation. It is added (+).
- **Foresight (FS):** the rod reading on a point whose elevation you **want**. It is subtracted (−).
- **Height of instrument (HI):** the elevation of the line of sight.

\[HI = \text{elev}_{\text{known}} + BS \qquad \text{elev}_{\text{new}} = HI - FS\]

![A level set up on a rise between a benchmark rod on the left and a rod on a turning point or new point on the right. The horizontal line of sight crosses both rods. The backsight is read on the benchmark rod and the foresight on the other rod; HI equals the benchmark elevation plus the backsight.](/static/figures/surv/les-level-run.svg)

When the points are too far apart, or too different in height, for one setup, the run is carried forward with **turning points (TPs)**. A TP gets a foresight from one setup and then a backsight from the next. Over the whole run:

\[\text{elev}_{\text{end}} = \text{elev}_{\text{start}} + \sum BS - \sum FS\]

This is the **arithmetic check** at the bottom of every page of level notes.

> **Example 5.1: level notes.** Starting from BM A (elevation 100.00 ft), a run to BM B gives:
>
> | Station | BS (+) | HI | FS (−) | Elevation |
> |---|---|---|---|---|
> | BM A | 4.25 | 104.25 | | 100.00 |
> | TP 1 | 3.10 | 100.53 | 6.82 | 97.43 |
> | TP 2 | 5.67 | 98.75 | 7.45 | 93.08 |
> | BM B | | | 2.13 | **96.62** |
> | Σ | 13.02 | | 16.40 | |
>
> Each HI is the elevation on its row plus the BS. Each new elevation is the previous HI minus the FS.
>
> Check: \(\sum BS - \sum FS = 13.02 - 16.40 = -3.38\) ft, and \(96.62 - 100.00 = -3.38\) ft. The arithmetic is right. That proves only that you added correctly, not that the field readings were right; for that you need a closed loop.

**Balance the sight distances.** Keep each setup's BS and FS distances about equal. Then a line of sight that tilts slightly (collimation error), plus curvature and refraction, affects both readings equally and cancels out of the difference.

## 5.2 Closure error and adjustment

A level run should end on a point of **known** elevation: back on the starting BM (a loop) or on another BM. The **misclosure** is

\[E = \text{elev}_{\text{computed}} - \text{elev}_{\text{known}}\]

An allowable misclosure is usually written as \(C\sqrt{K}\), where K is the length of the run in km. For example, third-order leveling allows \(12\text{ mm}\sqrt{K}\). If the misclosure is acceptable, it is **distributed in proportion to distance** (or to the number of setups, when the setups are about equal) from the start:

\[\text{correction}_i = -E \times \frac{\text{cumulative distance to point } i}{\text{total distance}}\]

> **Example 5.2: adjusting a loop.** A loop starts and ends on a BM at 100.00 ft, and the computed closing elevation is 100.12 ft. So \(E = +0.12\) ft over 2,000 ft of leveling.
>
> | Point | Cumulative distance (ft) | Computed elev. | Correction | Adjusted elev. |
> |---|---|---|---|---|
> | TP 1 | 400 | 103.46 | −0.024 | 103.44 |
> | TP 2 | 1,000 | 107.21 | −0.060 | 107.15 |
> | TP 3 | 1,500 | 104.88 | −0.090 | 104.79 |
> | BM | 2,000 | 100.12 | −0.120 | 100.00 |
>
> The sign of the correction is **opposite** to the error. The last point gets the whole correction, which brings it back to the known elevation.

## 5.3 Curvature and refraction

A horizontal line of sight leaves the level surface because the Earth curves away beneath it (**curvature**, c). The atmosphere bends the line of sight slightly back toward the Earth (**refraction**, r), cancelling about one-seventh of the curvature. The combined effect makes a distant rod read **too high**:

\[h_{cr} = 0.0206\,F^2 \text{ ft} \quad (F \text{ in thousands of feet}) \qquad h_{cr} = 0.0675\,K^2 \text{ m} \quad (K \text{ in km})\]

This is not in the handbook; know it, and watch the units of the sight distance. In miles, the same relation is \(0.574M^2\) ft.

![An instrument on the left sends a horizontal line of sight to the right. The level surface curves down away from it. The refracted line of sight bends down slightly between them. The curvature c is the gap between the horizontal line and the level surface.](/static/figures/surv/les-level-curvature.svg)

> **Example 5.3: correction.** For a 1,500 ft sight, \(h_{cr} = 0.0206(1.5)^2 = 0.046\) ft. For a 2 km sight, \(h_{cr} = 0.0675(2)^2 = 0.270\) m.

In ordinary differential leveling with sights of 100–300 ft, the correction is a few thousandths of a foot and cancels when BS and FS are balanced. It matters for long, one-way sights: trigonometric leveling and reciprocal leveling across rivers.

## 5.4 Reciprocal leveling

When a river or canyon prevents balanced sights, set up near point A and read rods on both A and B, then set up near B and read both again. Averaging the two differences cancels curvature, refraction and collimation error:

\[\text{elev}_A - \text{elev}_B = \frac{(b_1 - a_1) + (b_2 - a_2)}{2}\]

Here a and b are the rod readings on A and B at setup 1 (near A) and setup 2 (near B).

> **Example 5.4: across a river.** Near A: rod A reads 3.42 ft and rod B reads 7.86 ft. Near B: rod A reads 2.15 ft and rod B reads 6.53 ft.
>
> \(\text{elev}_A - \text{elev}_B = [(7.86 - 3.42) + (6.53 - 2.15)]/2 = (4.44 + 4.38)/2 = 4.41\) ft. B is 4.41 ft **lower** than A, because the rod on B reads higher.

## 5.5 Trigonometric leveling

A total station measures a **slope distance** S and a **zenith angle** z (0° straight up, 90° horizontal). Then

\[V = S\cos z \qquad H = S\sin z\]

and the elevation of the target point is

\[\text{elev}_B = \text{elev}_A + h_i + V - h_t \;(+\,h_{cr})\]

where \(h_i\) is the instrument height above A and \(h_t\) is the target (prism) height above B. With a vertical angle α measured from horizontal, use \(V = S\sin\alpha\).

> **Example 5.5: trigonometric leveling.** From station A (elevation 512.30 ft), with the instrument 5.20 ft above the station, a prism 6.00 ft above B gives S = 850.00 ft at z = 86°15′00″.
>
> \(V = 850.00\cos 86.25° = 55.59\) ft and \(H = 850.00\sin 86.25° = 848.18\) ft.
>
> \(\text{elev}_B = 512.30 + 5.20 + 55.59 - 6.00 = 567.09\) ft.
>
> For an 848 ft sight, curvature and refraction add \(0.0206(0.848)^2 = 0.015\) ft, giving 567.11 ft. At FE level, include it only if the problem asks or the sight is long.

## 5.6 Profiles and percent grades

**Profile leveling** reads ground elevations at regular **stations** along a centerline. A station is 100 ft, so 12+50 is 1,250 ft from the start. The **grade** (slope) of a line is

\[G = \frac{\Delta \text{elev}}{\Delta \text{distance}} \times 100\%\]

It's positive uphill in the direction of stationing. An elevation along a grade is

\[\text{elev}_2 = \text{elev}_1 + \frac{G}{100}(\text{sta}_2 - \text{sta}_1)\]

> **Example 5.6: grades.** A pipe invert at station 12+00 is at elevation 245.60 ft and slopes at −2.5%. At station 16+50, 450 ft farther, the invert is \(245.60 - 0.025(450) = 234.35\) ft.
>
> Between station 4+00 (elevation 312.40 ft) and 7+75 (318.85 ft), the grade is \((318.85 - 312.40)/375 \times 100 = +1.72\%\).

## 5.7 Stadia

Stadia is an older method that reads a rod intercept s between the two stadia hairs of a telescope. It is not in the handbook, so know the relations. With the stadia constant K = 100 and a vertical angle α:

\[H = K s\cos^2\alpha \qquad V = K s\sin\alpha\cos\alpha = \tfrac{1}{2}K s\sin 2\alpha\]

> **Example 5.7: stadia.** An intercept of 3.42 ft at α = +4°30′ gives \(H = 100(3.42)\cos^2 4.5° = 339.9\) ft and \(V = 100(3.42)\sin 4.5°\cos 4.5° = 26.75\) ft.

<div class="watch" markdown="1">
**Common traps**

1. **Adding the FS** or subtracting the BS. BS is always on the known point.
2. **Treating a positive misclosure** as a positive correction. The correction has the opposite sign.
3. **Units in curvature and refraction.** F is in thousands of feet, so 1,500 ft is 1.5, not 1,500.
4. **Zenith versus vertical angle.** \(V = S\cos z\) for a zenith angle, \(V = S\sin\alpha\) for an angle from horizontal.
5. **Grades in percent.** Divide by 100 before multiplying by a distance.
</div>

**Check yourself 5.1.** A level is set up between BM 12 (elevation 250.00 ft) and point P. The BS on the BM is 5.43 ft and the FS on P is 8.21 ft. Find the HI and P's elevation.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(HI = 250.00 + 5.43 = 255.43\) ft. Elevation of P \(= 255.43 - 8.21 = 247.22\) ft. P is lower than the BM because its rod reading is larger.
</details>

**Check yourself 5.2.** What is the combined curvature-and-refraction correction for a single 3,000 ft sight?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(h_{cr} = 0.0206(3.0)^2 = 0.185\) ft. Doubling the sight distance multiplies the correction by four.
</details>

**Check yourself 5.3.** A road centerline at station 8+20 has elevation 104.36 ft and a grade of −1.8%. What is the elevation at station 11+45?

<details class="check" markdown="1">
<summary>Show answer</summary>

The distance is 1,145 − 820 = 325 ft. Elevation \(= 104.36 - 0.018(325) = 98.51\) ft.
</details>

## Key points of Part 5

* \(HI = \text{elev} + BS\); \(\text{elev} = HI - FS\). Check with \(\sum BS - \sum FS\).
* Balance BS and FS distances to cancel collimation, curvature and refraction.
* Distribute a misclosure in proportion to distance or setups, with the opposite sign.
* \(h_{cr} = 0.0206F^2\) ft (F in 1,000 ft) or \(0.0675K^2\) m (K in km); it makes rods read too high.
* Reciprocal leveling averages two setups to cancel the errors across a long sight.
* Trigonometric: \(V = S\cos z\); elev = elev + \(h_i\) + V − \(h_t\).
* Grade = rise/run × 100%; a station is 100 ft.

## Module summary: key relations

The *FE Reference Handbook* covers only part of this module. Its Civil Engineering chapter gives Latitudes and Departures (signs), Earthwork formulas (average end area, prismoidal, pyramid or cone, the mass haul diagram, and a note on shrinkage) and Area formulas (area by coordinates, trapezoidal rule, Simpson's 1/3 rule). The laws of sines and cosines are under Mathematics › Trigonometry. Know the rest of the table.

| Part | Topic | Key relations |
|---|---|---|
| 1 | Angles, distances and trigonometry | Bearings and azimuths, interior and deflection angles, horizontal distance from slope distance, the laws of sines and cosines |
| 2 | Traverses and area computations | Latitudes and departures, linear misclosure and precision, compass (Bowditch) rule, area by coordinates, trapezoidal and Simpson's rules |
| 3 | Earthwork and volumes | Average end area, prismoidal formula, borrow-pit (grid) volumes, mass diagram, shrinkage and swell |
| 4 | Coordinate systems | \(\Delta N = L\cos\text{Az}\), \(\Delta E = L\sin\text{Az}\), the inverse, D + M/60 + S/3,600, \(H = h - N\), grid = ground × EF × k |
| 5 | Leveling | \(HI = \text{elev} + BS\), \(\text{elev} = HI - FS\), misclosure adjustment, \(0.0206F^2\), \(V = S\cos z\), percent grade |

## Exam strategy for Surveying

1. **Sketch every problem.** A 10-second sketch of the bearing, the traverse or the level run catches most sign and quadrant errors.
2. **Keep the north convention.** ΔN uses cosine and ΔE uses sine, because angles start from north.
3. **Pick the quadrant from the signs** of ΔN and ΔE, never from the calculator's arctangent alone.
4. **Close the figure.** Interior angles of an n-sided traverse sum to (n − 2) × 180°, and latitudes and departures should each sum to zero.
5. **Use the right volume formula.** Average end area unless the problem asks for the prismoidal volume. Convert ft³ to yd³ by dividing by 27.
6. **In leveling, BS is plus and FS is minus.** Check with ΣBS − ΣFS.
7. **Watch units** in curvature and refraction (thousands of feet or km), in DMS conversions and in percent grades.
8. **Pace yourself** at about 3 minutes per question. Leveling and conversion questions take a minute; save the time for traverses and earthwork.

You've finished the module. **Take the 25-question quiz**, which allows 75 minutes. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
