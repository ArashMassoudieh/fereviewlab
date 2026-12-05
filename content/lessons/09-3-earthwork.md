---
{"slug": "surveying-3-earthwork", "domain": "SURV", "part": 3,
 "title": "Earthwork and Volumes",
 "summary": "Cross-section areas, average end area and prismoidal volumes, sections that run out to zero, borrow-pit volumes from a grid, swell and shrinkage (bank, loose, compacted), and reading a mass diagram for haul and overhaul.",
 "sort_order": 9, "reading_minutes": 24,
 "videos": [
            {"title": "FE Review - Surveying - Earthwork and Volume Computations", "url": "https://www.youtube.com/watch?v=hwOB0euQZzs", "minutes": 20},
            {"title": "FE Exam #50: Earthwork Volume Problem (Prismoidal Formula)", "url": "https://www.youtube.com/watch?v=riPKCYNqCME", "minutes": 4}],
 "quiz": {"name": "Surveying quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on surveying, about 3 minutes each"}}
---
Roads, channels and site grading all need **earthwork quantities**: how many cubic yards to cut, how many to fill, and how far to haul them. The FE exam asks for cross-section areas, volumes between sections, borrow-pit volumes and soil-volume conversions, and occasionally for a reading of a mass diagram. The *FE Reference Handbook*'s Earthwork formulas give the average end area, prismoidal and pyramid (cone) formulas and a mass haul diagram. Borrow-pit volumes and swell factors aren't there, so know them. Most of the rest is the area work of Part 2 applied to a cross section.

**Units:** volumes come out in ft³ when areas are in ft² and lengths in ft. Divide by **27** to get cubic yards. A **station** is 100 ft, so station 12+50 is 1,250 ft from the start.

## 3.1 Cross sections and their areas

A cross section is a cut perpendicular to the centerline showing the original ground, the finished roadway and the side slopes. Each point is located by its **offset** from the centerline (left negative, right positive) and its **height** above (cut) or below (fill) grade. The points where the side slopes meet the ground are the **catch points** (slope stakes).

![A roadway section in cut. Points are given as (offset, height above grade); the 30 ft roadway has 2:1 side slopes.](/static/figures/surv/les-earth-section.svg)

With every point as (offset, height), the area is the same coordinate formula as Part 2:

\[A = \frac{1}{2}\left|\sum \left(x_i y_{i+1} - x_{i+1} y_i\right)\right|\]

> **Example 3.1.** For the section shown, the roadway is 30 ft wide with 2:1 side slopes. The cut is 8.0 ft at the left catch point, 6.0 ft at the centerline and 4.4 ft at the right catch point. Find the cut area.
>
> Catch-point offsets: left \(15 + 2(8.0) = 31.0\) ft, right \(15 + 2(4.4) = 23.8\) ft.
>
> Points in order: (−31, 8.0), (0, 6.0), (23.8, 4.4), (15, 0), (−15, 0).
>
> \(\sum x_i y_{i+1} = (-31)(6.0) + 0(4.4) + 23.8(0) + 15(0) + (-15)(8.0) = -306.0\)
>
> \(\sum x_{i+1} y_i = 0(8.0) + 23.8(6.0) + 15(4.4) + (-15)(0) + (-31)(0) = 208.8\)
>
> \(A = \tfrac{1}{2}|-306.0 - 208.8| = 257.4\ \text{ft}^2\).

Simple sections can also be split into triangles and trapezoids; the coordinate method is quicker and harder to get wrong for irregular ones.

## 3.2 Volume between two sections

**Average end area** (the standard method):

\[V = \frac{L\,(A_1 + A_2)}{2}\]

It treats the solid as if its area changed linearly, which is exact only for a true prism. It usually **overestimates** the volume slightly.

**Prismoidal formula** (more accurate):

\[V = \frac{L}{6}\left(A_1 + 4A_m + A_2\right)\]

where \(A_m\) is the area of a section **halfway between**, computed from the averaged dimensions of the end sections. It is **not** the average of \(A_1\) and \(A_2\); using that just gives back the average end area. The difference between the two methods is the **prismoidal correction**, subtracted from the average end area volume when greater accuracy is needed.

> **Example 3.2.** Two cut sections 100 ft apart have areas 420 ft² and 310 ft². The area of the middle section, built from averaged dimensions, is 360 ft². Find the volume by both methods.
>
> Average end area: \(V = \dfrac{100(420 + 310)}{2} = 36{,}500\ \text{ft}^3 = 36{,}500/27 = 1{,}352\ \text{yd}^3\).
>
> Prismoidal: \(V = \dfrac{100}{6}\left[420 + 4(360) + 310\right] = 36{,}167\ \text{ft}^3 = 1{,}340\ \text{yd}^3\).
>
> The prismoidal correction is about 12 yd³ (0.9%).

**Sections that run out to zero.** Where cut ends at a point (a cut tapering to grade, or the end of a road), the solid is a **pyramid**, not a prism:

\[V_{\text{pyramid}} = \frac{A\,L}{3}\]

> **Example 3.3.** A 310 ft² cut section tapers to nothing 60 ft away. Find the volume.
>
> \(V = \dfrac{310(60)}{3} = 6{,}200\ \text{ft}^3 = 230\ \text{yd}^3\). The average end area would give \(310(60)/2 = 9{,}300\ \text{ft}^3 = 344\ \text{yd}^3\), 50% too high.

**Cut-to-fill transitions.** Where a road passes from cut to fill, the section areas go through zero at a grade point. Find the transition location, then compute the cut volume and the fill volume separately on each side; never add a cut area and a fill area together.

## 3.3 Borrow pits: the unit-area (grid) method

For a borrow pit or a building pad, the site is laid out in a grid of equal squares (or rectangles) of area \(A\), and the cut or fill depth is measured at every corner. Each corner depth counts once for every square that shares it:

\[V = \frac{A}{4}\left(\sum h_1 + 2\sum h_2 + 3\sum h_3 + 4\sum h_4\right)\]

\(h_1\) are corners used by one square (the outside corners), \(h_2\) by two (the edges), \(h_3\) by three (the inside corner of an L-shaped grid), and \(h_4\) by four (the interior points).

![A borrow pit laid out in six 20 ft squares, with the cut depth at each corner and the number of squares that share it.](/static/figures/surv/les-earth-borrow.svg)

> **Example 3.4.** Find the volume excavated from the borrow pit shown (six 20 × 20 ft squares).
>
> \(\sum h_1 = 4.2 + 6.1 + 3.0 + 4.9 = 18.2\)
>
> \(\sum h_2 = 5.0 + 5.8 + 3.8 + 4.6 + 3.6 + 5.5 = 28.3\)
>
> \(\sum h_4 = 4.4 + 5.2 = 9.6\) (no \(h_3\) corners in a rectangle)
>
> \(V = \dfrac{400}{4}\left[18.2 + 2(28.3) + 4(9.6)\right] = 100(113.2) = 11{,}320\ \text{ft}^3 = 419\ \text{yd}^3\).

A quick check: the average depth is 11,320/2,400 = 4.72 ft, which is reasonable for corner depths of 3.0 to 6.1 ft.

## 3.4 Swell and shrinkage

The same soil occupies different volumes in three states:

- **Bank** (in place, before excavation): bank cubic yards, BCY.
- **Loose** (after excavation, in the truck): loose cubic yards, LCY. Always larger.
- **Compacted** (in the fill): compacted cubic yards, CCY. Usually smaller than bank.

\[\text{swell} = \frac{V_{\text{loose}} - V_{\text{bank}}}{V_{\text{bank}}}, \qquad \text{shrinkage} = \frac{V_{\text{bank}} - V_{\text{compacted}}}{V_{\text{bank}}}\]

So \(V_{\text{loose}} = V_{\text{bank}}(1 + \text{swell})\) and \(V_{\text{compacted}} = V_{\text{bank}}(1 - \text{shrinkage})\). Both percentages are based on the **bank** volume, so always convert through bank yards. The **load factor** \(1/(1 + \text{swell})\) converts loose back to bank.

> **Example 3.5.** A clay has a swell of 25% and a shrinkage of 10%. (a) What do 10,000 bank yd³ become when loose and when compacted? (b) A fill needs 20,000 compacted yd³. How many bank yards must be excavated, and how many 12 yd³ truckloads will it take?
>
> (a) Loose: \(10{,}000(1.25) = 12{,}500\ \text{yd}^3\). Compacted: \(10{,}000(0.90) = 9{,}000\ \text{yd}^3\).
>
> (b) Bank: \(20{,}000/0.90 = 22{,}222\ \text{yd}^3\). Loose: \(22{,}222(1.25) = 27{,}778\ \text{yd}^3\). Trucks: \(27{,}778/12 = 2{,}315\) loads.

A classic error is to convert compacted to loose directly with the two percentages; go compacted → bank → loose.

## 3.5 The mass diagram

A **mass diagram** plots cumulative earthwork volume against station: cut is positive, fill negative (fill volumes are usually first increased for shrinkage, so both are in the same units). The FE exam asks you to read one, not to draw it.

![A mass diagram. The curve rises through cut and falls through fill; points where it returns to the axis are balance points, and any horizontal balance line joins two stations with equal cut and fill between them.](/static/figures/surv/les-earth-mass.svg)

How to read it:

- **Rising curve = cut; falling curve = fill.** A peak marks a change from cut to fill; a low point marks fill to cut.
- **The change in ordinate** between two stations is the net volume (cut minus fill) between them.
- **A horizontal balance line** cuts the curve at two stations with equal cut and fill between them; the material can be moved from one to the other without borrow or waste. Points where the curve crosses the zero axis are **balance points** for the whole job up to there.
- **Haul direction:** where the curve is **above** the balance line, haul is forward (ahead on station); **below**, haul is backward.
- **Free haul** is the distance the contractor moves earth for the basic excavation price. Beyond it, **overhaul** is paid in station-yards: the volume moved times the extra distance in stations.

\[\text{overhaul} = V\,\frac{(\text{average haul distance} - \text{free haul distance})}{100\ \text{ft/sta}}\]

> **Example 3.6.** With a 500 ft free haul, 3,000 yd³ must be moved an average of 1,400 ft. Find the overhaul.
>
> Overhaul = \(3{,}000\dfrac{(1{,}400 - 500)}{100} = 27{,}000\) station-yards (yd³-sta).

## Check yourself

**1.** Two fill sections 50 ft apart have areas of 250 ft² and 180 ft². Find the volume by average end area.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(V = \dfrac{50(250 + 180)}{2} = 10{,}750\ \text{ft}^3 = 10{,}750/27 = 398\ \text{yd}^3\).
</details>

**2.** A fill needs 5,000 compacted yd³. The borrow soil has a shrinkage of 15% and a swell of 20%. How many bank yards must be excavated, and how many loose yards hauled?

<details class="check" markdown="1">
<summary>Show answer</summary>

Bank: \(5{,}000/(1 - 0.15) = 5{,}882\ \text{yd}^3\). Loose: \(5{,}882(1.20) = 7{,}059\ \text{yd}^3\).
</details>

**3.** On the mass diagram above, the ordinate is +8,000 yd³ at station 4+00 and +10,000 yd³ at 6+00. What does that tell you about the earthwork between those stations?

<details class="check" markdown="1">
<summary>Show answer</summary>

The curve rises, so that stretch is in **cut**, and the net cut (cut minus adjusted fill) between 4+00 and 6+00 is \(10{,}000 - 8{,}000 = 2{,}000\ \text{yd}^3\). Since it lies above the balance line, that material is hauled forward.
</details>

## Key points of Part 3

- Volumes in ft³ ÷ 27 = yd³; 1 station = 100 ft.
- Cross-section area: list points as (offset, height) and use the coordinate formula; catch-point offset = half roadway + slope × depth.
- Average end area \(V = L(A_1 + A_2)/2\) (slightly high); prismoidal \(V = (L/6)(A_1 + 4A_m + A_2)\), with \(A_m\) from averaged dimensions.
- A section running out to zero is a pyramid: \(V = AL/3\).
- Borrow pit: \(V = (A/4)(\Sigma h_1 + 2\Sigma h_2 + 3\Sigma h_3 + 4\Sigma h_4)\), each corner counted by the squares that share it.
- Swell and shrinkage are both based on bank volume: loose = bank(1 + swell), compacted = bank(1 − shrinkage). Convert through bank.
- Mass diagram: rising = cut, falling = fill; a horizontal line joins balancing stations; overhaul = volume × (haul − free haul)/100 in station-yards.
