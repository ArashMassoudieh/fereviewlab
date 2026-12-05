---
{"slug": "surveying-4-coordinates", "domain": "SURV", "part": 4,
 "title": "Coordinate Systems",
 "summary": "Northings and eastings, the inverse and forward computations, latitude and longitude, datums and the three heights (H = h − N), state plane zones, and turning a ground distance into a grid distance with the combined factor.",
 "sort_order": 9, "reading_minutes": 24,
 "videos": [
            {"title": "What Is the State Plane Coordinate System? | FE Exam Tips and Tricks", "url": "https://www.youtube.com/watch?v=_rlF0VPZy6k", "minutes": 3}],
 "quiz": {"name": "Surveying quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on surveying, about 3 minutes each"}}
---
Parts 1–3 worked in a local frame: bearings, distances, traverse areas and earthwork volumes. This part ties that work to the Earth. FE questions on coordinate systems are short. You might be asked to find a distance and bearing from two coordinates, convert degrees-minutes-seconds, find a height from a GNSS reading, or turn a measured ground distance into a state plane grid distance. The *FE Reference Handbook*'s surveying pages in the Civil chapter give only the signs of latitudes and departures and the area by coordinates. Know the other plane-coordinate relations (\(\Delta N = L\cos\text{Az}\), \(\Delta E = L\sin\text{Az}\), the inverse). The geodetic ideas are mostly concepts you should recognize.

## 4.1 Plane rectangular coordinates

A survey coordinate system has a **northing** N (the y axis, positive north) and an **easting** E (the x axis, positive east). Surveyors list N first. Angles are measured from **north**, not from the x axis as in mathematics, which is why the sine and cosine trade places:

\[\Delta N = L\cos(\text{Az}) \qquad \Delta E = L\sin(\text{Az})\]

Here Az is the **azimuth**, measured clockwise from north (0° to 360°). A **bearing** gives the same direction as an acute angle from north or south toward east or west, such as N 51°47′ E or S 27°30′ E.

| Azimuth range | Bearing | Sign of ΔN, ΔE |
|---|---|---|
| 0°–90° | N θ E, θ = Az | +, + |
| 90°–180° | S θ E, θ = 180° − Az | −, + |
| 180°–270° | S θ W, θ = Az − 180° | −, − |
| 270°–360° | N θ W, θ = 360° − Az | +, − |

![A line from point A to point B on a north–east grid. The east difference ΔE runs horizontally and the north difference ΔN vertically, forming a right triangle with the line of length L as its hypotenuse. The bearing or azimuth is measured from the north line through A.](/static/figures/surv/les-coord-inverse.svg)

### The inverse computation

Given the coordinates of two points, the **inverse** finds the distance and direction between them:

\[L = \sqrt{\Delta N^2 + \Delta E^2} \qquad \theta = \tan^{-1}\left|\frac{\Delta E}{\Delta N}\right|\]

The calculator's arctangent only returns the acute angle. **Use the signs of ΔN and ΔE to pick the quadrant**, then convert to an azimuth with the table above. This is the step most wrong answers come from.

> **Example 4.1: inverse.** Point A is at N 5,000.00 ft, E 3,000.00 ft, and point B is at N 5,642.30 ft, E 3,815.75 ft. Find the length and bearing of AB.
>
> \(\Delta N = +642.30\) and \(\Delta E = +815.75\).
>
> \(L = \sqrt{642.30^2 + 815.75^2} = 1{,}038.27\) ft.
>
> \(\theta = \tan^{-1}(815.75/642.30) = 51.7840° = 51°47'03''\). Both differences are positive, so the line runs northeast: **N 51°47′03″ E**, or azimuth 51°47′03″.

### The forward computation

Given a starting point, an azimuth and a distance, the **forward** computation finds the new coordinates:

\[N_2 = N_1 + L\cos(\text{Az}) \qquad E_2 = E_1 + L\sin(\text{Az})\]

With azimuths, the signs come out automatically. With bearings, compute the sizes with θ and attach the signs by hand.

> **Example 4.2: forward.** From B in Example 4.1, a line runs at azimuth 152°30′00″ for 480.00 ft to point C. Find C's coordinates.
>
> \(\Delta N = 480.00\cos 152.5° = -425.77\) ft and \(\Delta E = 480.00\sin 152.5° = +221.64\) ft.
>
> \(N_C = 5{,}642.30 - 425.77 = 5{,}216.53\) ft and \(E_C = 3{,}815.75 + 221.64 = 4{,}037.39\) ft. The bearing is S 27°30′ E.

## 4.2 Latitude and longitude

**Latitude** φ is the angle north or south of the equator (0° to 90°). **Longitude** λ is the angle east or west of the prime meridian through Greenwich (0° to 180°). In the United States, longitudes are west and are often written as negative numbers in software.

### Degrees, minutes and seconds

One degree has 60 minutes, and one minute has 60 seconds:

\[\text{decimal degrees} = D + \frac{M}{60} + \frac{S}{3{,}600}\]

To go back, multiply the decimal part by 60 for minutes, then multiply the decimal part of the minutes by 60 for seconds.

> **Example 4.3: converting.** A point is at 38°53′23″ N, 77°00′32″ W. In decimal degrees:
>
> \(\varphi = 38 + 53/60 + 23/3{,}600 = 38.88972°\) N.
>
> \(\lambda = 77 + 0/60 + 32/3{,}600 = 77.00889°\) W, often written as −77.00889°.

### How long is a degree?

Meridians run north–south and are all the same length, so a degree of **latitude** is nearly constant. Parallels shrink toward the poles, so a degree of **longitude** gets shorter with the cosine of the latitude:

\[1° \text{ of latitude} \approx 69.1 \text{ mi} \approx 111.1 \text{ km} \qquad 1° \text{ of longitude} \approx 111.32\cos\varphi \text{ km}\]

One second of latitude is about **101 ft (30.9 m)**. That is a handy check: a coordinate rounded to the nearest second is good only to about 100 ft.

> **Example 4.4: a degree of longitude.** At latitude 39° N, a degree of longitude is \(111.32\cos 39° = 86.5\) km (53.8 mi), compared with 111.3 km at the equator.

## 4.3 Datums and the three heights

A **datum** is the reference that coordinates are measured from.

- **Horizontal:** **NAD 83** (North American Datum of 1983) is the U.S. standard for latitude, longitude and state plane coordinates. **WGS 84** is the datum of GPS; for most FE purposes it agrees with NAD 83 to about a meter or two. (NAD 27 is an older datum, with a different ellipsoid, still found on old plans.)
- **Vertical:** **NAVD 88** (North American Vertical Datum of 1988) is the U.S. standard for elevations. It replaced NGVD 29.

The Earth's shape is modeled two ways:

- The **ellipsoid** (GRS 80 for NAD 83, nearly the same as WGS 84) is a smooth mathematical surface. GNSS receivers measure **ellipsoid height** h above it.
- The **geoid** is the level surface that best fits mean sea level. Water flows "downhill" relative to it, so elevations (**orthometric heights** H) are measured from it.
- The **geoid height** (geoid undulation) N is the separation between the two, given by a geoid model such as GEOID18.

\[H = h - N\]

![The terrain surface at the top, the geoid (about mean sea level) dashed in the middle, and the smooth ellipsoid at the bottom. At one point, H is measured from the geoid up to the terrain, h from the ellipsoid up to the terrain, and N from the ellipsoid up to the geoid.](/static/figures/surv/les-coord-heights.svg)

In the conterminous United States, the geoid lies **below** the ellipsoid, so N is **negative** (about −20 to −35 m). An ellipsoid height is therefore lower than the elevation of the same point. Watch the sign: subtracting a negative N **adds** to h.

> **Example 4.5: orthometric height.** A GNSS receiver reports an ellipsoid height h = 45.672 m. The geoid model gives N = −33.105 m. The elevation is
>
> \(H = h - N = 45.672 - (-33.105) = 78.777\) m (NAVD 88).

**GNSS at FE level.** A receiver finds its position from the ranges to four or more satellites, by trilateration. Accuracy depends on the method. A stand-alone receiver is good to a few meters. **Differential** methods (RTK, with a base station or a network, or static post-processing) reach centimeters or better. Vertical accuracy is typically about 1.5–2 times worse than horizontal. Obstructions (trees, buildings) and **multipath** (signals bouncing off surfaces) degrade the results.

## 4.4 State plane coordinates

Latitude and longitude are awkward for everyday engineering. The **State Plane Coordinate System (SPCS)** projects the ellipsoid onto a flat grid in each zone, so surveyors can use plane geometry, while all surveys still tie to one statewide system. Each state has one or more zones, chosen so that the distortion stays small (typically under 1:10,000).

| Projection | Zone shape | Used where |
|---|---|---|
| **Lambert conformal conic** | Wide east–west | States long east to west (e.g., Tennessee, Pennsylvania) |
| **Transverse Mercator** | Long north–south | States long north to south (e.g., Illinois, New Jersey) |
| Oblique Mercator | Diagonal | Alaska's panhandle |

All three are **conformal**: angles and shapes are preserved locally, but distances change by the **scale factor** k, which varies across the zone. On a secant projection, k is less than 1 near the zone's center and greater than 1 near its edges.

**UTM** (Universal Transverse Mercator) uses the same idea worldwide, with 60 zones each 6° of longitude wide, a central scale factor of 0.9996, and coordinates in meters. It is common for mapping and GIS; state plane is common for U.S. engineering surveys.

**Grid north versus true north.** Grid north is the direction of the zone's N axis. It agrees with true (geodetic) north only along the zone's central meridian. The angle between them is the **convergence angle**, which grows away from the central meridian.

## 4.5 Ground distance and grid distance

A tape or total station measures a **ground distance** at the elevation of the job. State plane coordinates are computed on the **grid**. To go between them, apply two factors:

1. **Elevation (sea-level) factor.** Reduces the ground distance to the ellipsoid:
\[EF = \frac{R}{R + h}, \qquad R \approx 20{,}906{,}000 \text{ ft} = 6{,}371{,}000 \text{ m}\]
Strictly, h is the ellipsoid height; at FE level, use the elevation given in the problem.
2. **Grid scale factor** k. Projects the ellipsoid distance onto the grid. It comes from the zone tables or software and is given in a problem.

\[CF = EF \times k \qquad \text{grid distance} = \text{ground distance} \times CF\]

Going the other way, divide: ground = grid ÷ CF.

![A ground distance at the job's elevation, the curved ellipsoid below it, and the flat grid plane below that. Lines from the ends of the ground distance converge toward the Earth's center, so the same line is shorter on the ellipsoid and is then scaled again onto the grid.](/static/figures/surv/les-coord-grid.svg)

> **Example 4.6: grid distance.** A line measures 2,500.00 ft on the ground at an average elevation of 1,200 ft. The grid scale factor is 0.99993. Find the grid distance.
>
> \(EF = \dfrac{20{,}906{,}000}{20{,}906{,}000 + 1{,}200} = 0.99994260\).
>
> \(CF = 0.99994260 \times 0.99993 = 0.99987261\).
>
> Grid distance \(= 2{,}500.00 \times 0.99987261 = 2{,}499.68\) ft.
>
> The difference is 0.32 ft, about 1 part in 7,850. That is too large to ignore on a precise survey, but it would vanish in a rough check, so keep 8 decimal places in the factors.

Angles need no factor at FE level, because the projections are conformal. Areas scale by CF².

<div class="watch" markdown="1">
**Common traps**

1. **Wrong quadrant** in the inverse. Always sketch the signs of ΔN and ΔE.
2. **Swapping sine and cosine.** Survey angles start from north, so ΔN uses cosine.
3. **Sign of N in H = h − N.** In the U.S., N is negative, so H is larger than h.
4. **Multiplying when you should divide.** Ground to grid multiplies by CF; grid to ground divides.
</div>

**Check yourself 4.1.** Point P is at N 2,000.00 ft, E 4,000.00 ft, and point Q is at N 1,650.40 ft, E 3,520.80 ft. Find the length, bearing and azimuth of PQ.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\Delta N = -349.60\) and \(\Delta E = -479.20\). \(L = \sqrt{349.60^2 + 479.20^2} = 593.17\) ft. \(\theta = \tan^{-1}(479.20/349.60) = 53°53'15''\). Both differences are negative, so the line runs southwest: **S 53°53′15″ W**, azimuth \(180° + 53°53'15'' = 233°53'15''\).
</details>

**Check yourself 4.2.** Convert 41.7625° to degrees, minutes and seconds.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(0.7625 \times 60 = 45.75'\), so 45 minutes. \(0.75 \times 60 = 45''\). The angle is **41°45′45″**.
</details>

**Check yourself 4.3.** A 5,000.00 m ground distance is measured at an elevation of 600 m. The grid scale factor is 1.00008. Find the combined factor and the grid distance.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(EF = 6{,}371{,}000/6{,}371{,}600 = 0.99990583\). \(CF = 0.99990583 \times 1.00008 = 0.99998582\). Grid distance \(= 5{,}000.00 \times 0.99998582 = 4{,}999.93\) m. Here the scale factor above 1 nearly cancels the elevation reduction.
</details>

## Key points of Part 4

* Survey angles start from north: \(\Delta N = L\cos \text{Az}\), \(\Delta E = L\sin \text{Az}\).
* Inverse: \(L = \sqrt{\Delta N^2 + \Delta E^2}\), \(\theta = \tan^{-1}|\Delta E/\Delta N|\); pick the quadrant from the signs.
* Decimal degrees = D + M/60 + S/3,600. 1° of latitude ≈ 69 mi (111 km); 1° of longitude ≈ 111.32 cos φ km; 1″ of latitude ≈ 101 ft.
* NAD 83 for horizontal positions, NAVD 88 for elevations, WGS 84 for GPS.
* \(H = h - N\). In the U.S., N is negative, so elevations are larger than ellipsoid heights.
* State plane: Lambert conformal conic for east–west states, transverse Mercator for north–south states.
* Grid = ground × EF × k, with \(EF = R/(R + h)\). Divide by CF to go from grid to ground.
