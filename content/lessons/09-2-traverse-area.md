---
{"slug": "surveying-2-traverse-area", "domain": "SURV", "part": 2,
 "title": "Traverses and Area Computations",
 "summary": "Latitudes and departures, the linear error of closure and relative precision, compass-rule adjustment, area by coordinates and by DMD, irregular boundaries by the trapezoidal and Simpson's rules, and circular segments.",
 "sort_order": 9, "reading_minutes": 24,
 "videos": [
            {"title": "FE Review - Surveying - Area by Coordinates", "url": "https://www.youtube.com/watch?v=4q3Ds8mryQg", "minutes": 14}],
 "quiz": {"name": "Surveying quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on surveying, about 3 minutes each"}}
---
A closed traverse lets you check your own work: the figure must close on itself. This part turns the bearings and distances of Part 1 into **latitudes and departures**, measures how well the traverse closes, adjusts it, and then finds the enclosed **area**. Area computations are one of the five NCEES surveying topics, and the coordinate method below is the one to know cold.

## 2.1 Latitudes and departures

Every course of a traverse can be broken into a north–south part and an east–west part.

- **Latitude** = the north–south component: \(\text{Lat} = L\cos(Az)\). North is positive.
- **Departure** = the east–west component: \(\text{Dep} = L\sin(Az)\). East is positive.

![A course of length L at azimuth Az. Its latitude is L cos(Az) and its departure is L sin(Az).](/static/figures/surv/les-trav-latdep.svg)

Using the **azimuth** gives the signs automatically. With a bearing, compute \(L\cos\theta\) and \(L\sin\theta\) and attach the signs from the letters: N +, S −, E +, W −.

## 2.2 Closure and precision

Around a closed traverse you end where you started, so the latitudes must sum to zero and so must the departures. Measurement errors leave small sums \(\sum \text{Lat}\) and \(\sum \text{Dep}\). Together they give the **linear error of closure**:

\[e_c = \sqrt{\left(\sum \text{Lat}\right)^2 + \left(\sum \text{Dep}\right)^2}\]

The **relative precision** compares it with the perimeter \(P\) and is written as 1 part in so many:

\[\text{precision} = \frac{e_c}{P} = \frac{1}{P/e_c}\]

A precision of 1:5,000 or better is typical for property surveys; 1:10,000 or better for control work.

![The four-sided traverse of Example 2.1. Because of measurement errors, the computed end point A′ doesn't land exactly on A; the gap is the linear error of closure.](/static/figures/surv/les-trav-closure.svg)

## 2.3 Adjusting the traverse: the compass (Bowditch) rule

The **compass rule** spreads the misclosure in proportion to each course's length:

\[C_{\text{Lat},i} = -\left(\sum \text{Lat}\right)\frac{L_i}{P}, \qquad C_{\text{Dep},i} = -\left(\sum \text{Dep}\right)\frac{L_i}{P}\]

The minus sign makes the corrections cancel the error. After adjusting, the latitudes and departures each sum to exactly zero, and you can compute **coordinates** by adding them station to station:

\[N_{i+1} = N_i + \text{Lat}_{i}, \qquad E_{i+1} = E_i + \text{Dep}_{i}\]

> **Example 2.1.** Balance this closed traverse with the compass rule and find the coordinates of B, C and D. Start from A (N 1,000.00, E 1,000.00).
>
> | Course | Bearing | Length (ft) | Latitude | Departure |
> |---|---|---|---|---|
> | AB | N 53°55′ E | 529.75 | +312.00 | +428.12 |
> | BC | N 26°43′ W | 484.66 | +432.92 | −217.89 |
> | CD | S 59°21′ W | 465.09 | −237.10 | −400.12 |
> | DA | S 20°30′ E | 542.45 | −508.10 | +189.97 |
> | **Sum** | | **2,021.95** | **−0.277** | **+0.085** |
>
> Closure: \(e_c = \sqrt{0.277^2 + 0.085^2} = 0.290\) ft. Precision \(= 1/(2{,}021.95/0.290) = 1{:}6{,}980\), about 1:7,000.
>
> Corrections for AB: \(C_{\text{Lat}} = -(-0.277)(529.75/2{,}021.95) = +0.073\) and \(C_{\text{Dep}} = -(0.085)(529.75/2{,}021.95) = -0.022\). The others follow the same way:
>
> | Course | C Lat | C Dep | Adj. Lat | Adj. Dep | Station | N | E |
> |---|---|---|---|---|---|---|---|
> | | | | | | A | 1,000.00 | 1,000.00 |
> | AB | +0.073 | −0.022 | +312.08 | +428.10 | B | 1,312.08 | 1,428.10 |
> | BC | +0.066 | −0.020 | +432.98 | −217.91 | C | 1,745.06 | 1,210.19 |
> | CD | +0.064 | −0.019 | −237.04 | −400.14 | D | 1,508.02 | 810.05 |
> | DA | +0.074 | −0.023 | −508.02 | +189.95 | A | 1,000.00 | 1,000.00 |
>
> The adjusted latitudes and departures each sum to zero, and the coordinates return to A.

The **transit rule** is an alternative that weights corrections by the size of each latitude or departure rather than the course length. The compass rule is the one the FE exam expects unless a problem says otherwise.

## 2.4 Area by coordinates

Once every corner has coordinates, the area of the polygon is

\[A = \frac{1}{2}\left|\sum_{i=1}^{n}\left(X_i Y_{i+1} - X_{i+1} Y_i\right)\right|\]

with the corners taken in order around the figure and the first point repeated at the end. Here X is the easting and Y the northing. A convenient layout is the **cross-multiplication** pattern: list the coordinates in two columns, repeat the first row at the bottom, multiply diagonally down-right and sum, multiply diagonally down-left and sum, then take half the difference.

> **Example 2.2.** Find the area enclosed by the adjusted traverse of Example 2.1.
>
> | Station | E (X) | N (Y) | \(X_i Y_{i+1}\) | \(X_{i+1} Y_i\) |
> |---|---|---|---|---|
> | A | 1,000.00 | 1,000.00 | 1,312,080.0 | 1,428,100.0 |
> | B | 1,428.10 | 1,312.08 | 2,492,120.2 | 1,587,866.1 |
> | C | 1,210.19 | 1,745.06 | 1,824,990.7 | 1,413,585.9 |
> | D | 810.05 | 1,508.02 | 810,050.0 | 1,508,020.0 |
> | A | 1,000.00 | 1,000.00 | | |
> | **Sum** | | | **6,439,240.9** | **5,937,572.0** |
>
> \(A = \tfrac{1}{2}|6{,}439{,}240.9 - 5{,}937{,}572.0| = 250{,}834\ \text{ft}^2 = 250{,}834/43{,}560 = 5.758\) acres.

The sign of the sum depends only on the direction you went around; the absolute value removes it. One acre is 43,560 ft²; one hectare is 10,000 m².

## 2.5 Area by double meridian distance (DMD)

The DMD method uses the adjusted latitudes and departures directly, without coordinates. The **meridian distance** of a course is the east–west distance from a reference meridian to the course's midpoint; the DMD is twice that.

1. The DMD of the first course equals its departure.
2. Each following DMD = previous DMD + previous departure + this departure.
3. The DMD of the last course equals its departure with the sign reversed (a built-in check).
4. Double area of each course = DMD × latitude. The area is half the absolute value of the sum.

> **Example 2.3.** Find the area of the traverse of Example 2.1 by DMD.
>
> | Course | Adj. Lat | Adj. Dep | DMD | DMD × Lat |
> |---|---|---|---|---|
> | AB | +312.08 | +428.10 | 428.10 | +133,601.4 |
> | BC | +432.98 | −217.91 | 428.10 + 428.10 − 217.91 = 638.29 | +276,366.8 |
> | CD | −237.04 | −400.14 | 638.29 − 217.91 − 400.14 = 20.24 | −4,797.7 |
> | DA | −508.02 | +189.95 | 20.24 − 400.14 + 189.95 = −189.95 | +96,498.4 |
> | **Sum** | | | | **501,668.9** |
>
> The last DMD equals the last departure with its sign reversed, so the work checks. Area = 501,668.9/2 = **250,834 ft²**, the same as by coordinates.

## 2.6 Irregular boundaries: trapezoidal and Simpson's rules

When one side of a parcel follows a stream or a curved fence, measure **offsets** \(h_0, h_1, \ldots, h_n\) from a straight traverse line at a constant spacing \(d\).

![Offsets measured every 20 ft from a straight traverse line to an irregular boundary.](/static/figures/surv/les-trav-offsets.svg)

**Trapezoidal rule** (any number of intervals):

\[A = d\left(\frac{h_0 + h_n}{2} + h_1 + h_2 + \cdots + h_{n-1}\right)\]

**Simpson's 1/3 rule** (an **even** number of intervals, so an odd number of offsets):

\[A = \frac{d}{3}\left[h_0 + h_n + 4\left(h_1 + h_3 + \cdots\right) + 2\left(h_2 + h_4 + \cdots\right)\right]\]

The trapezoidal rule joins the offsets with straight lines. Simpson's rule fits parabolas through each group of three, which is usually closer for a curved boundary.

> **Example 2.4.** The offsets in the figure, every 20 ft, are 12.4, 18.6, 21.3, 19.8, 23.5, 17.2 and 14.0 ft. Find the area between the traverse line and the boundary by both rules.
>
> Trapezoidal: \(A = 20\left(\dfrac{12.4 + 14.0}{2} + 18.6 + 21.3 + 19.8 + 23.5 + 17.2\right) = 20(113.6) = 2{,}272\ \text{ft}^2\).
>
> Simpson's (6 intervals, so it applies): \(A = \dfrac{20}{3}\left[12.4 + 14.0 + 4(18.6 + 19.8 + 17.2) + 2(21.3 + 23.5)\right] = \dfrac{20}{3}(338.4) = 2{,}256\ \text{ft}^2\).

## 2.7 Areas along curves

Parcels that front a curved road need the area of a circular **sector** or **segment**. With radius \(R\) and central angle \(\Delta\) (in radians for these formulas):

\[A_{\text{sector}} = \frac{R^2\Delta}{2}, \qquad A_{\text{segment}} = \frac{R^2}{2}\left(\Delta - \sin\Delta\right)\]

The segment is the sliver between the arc and its chord: the sector minus the triangle.

> **Example 2.5.** A lot line follows a curve of radius 200 ft through a central angle of 60°. Find the area between the arc and its chord.
>
> \(\Delta = 60^\circ = 1.0472\) rad. \(A_{\text{segment}} = \dfrac{200^2}{2}(1.0472 - \sin 60^\circ) = 20{,}000(0.18117) = 3{,}623\ \text{ft}^2\). The full sector is 20,944 ft².

## Check yourself

**1.** A course is 250.00 ft long with a bearing of N 32°15′ E. Find its latitude and departure.

<details class="check" markdown="1">
<summary>Show answer</summary>

Lat = \(250.00\cos 32^\circ15' = +211.43\) ft (north). Dep = \(250.00\sin 32^\circ15' = +133.40\) ft (east).
</details>

**2.** A traverse with a perimeter of 1,840 ft has a linear error of closure of 0.42 ft. What is its relative precision?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(P/e_c = 1{,}840/0.42 = 4{,}381\), so the precision is **1:4,380**, about 1:4,400, which would fall short of a 1:5,000 standard.
</details>

**3.** Find the area of the triangle with corners (E, N) = (0, 0), (240, 80) and (60, 310), in feet.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\sum X_i Y_{i+1} = 0(80) + 240(310) + 60(0) = 74{,}400\). \(\sum X_{i+1} Y_i = 240(0) + 60(80) + 0(310) = 4{,}800\).

\(A = \tfrac{1}{2}|74{,}400 - 4{,}800| = 34{,}800\ \text{ft}^2\).
</details>

## Key points of Part 2

- Latitude = \(L\cos(Az)\) (N +), departure = \(L\sin(Az)\) (E +).
- Linear error of closure \(e_c = \sqrt{(\sum\text{Lat})^2 + (\sum\text{Dep})^2}\); precision = \(1{:}(P/e_c)\).
- Compass rule: correction = −(total error) × (course length / perimeter), separately for latitudes and departures.
- Coordinates: add adjusted latitudes to northings and departures to eastings.
- Area by coordinates: \(A = \tfrac{1}{2}\left|\sum (X_i Y_{i+1} - X_{i+1} Y_i)\right|\), corners in order, first point repeated.
- DMD: first DMD = first departure; next = previous DMD + previous dep + this dep; area = ½|Σ DMD × Lat|.
- Offsets: trapezoidal \(d[(h_0 + h_n)/2 + \Sigma h_{\text{middle}}]\); Simpson's \((d/3)[h_0 + h_n + 4\Sigma h_{\text{odd}} + 2\Sigma h_{\text{even}}]\), even number of intervals only.
- 1 acre = 43,560 ft²; segment area = \((R^2/2)(\Delta - \sin\Delta)\) with Δ in radians.
