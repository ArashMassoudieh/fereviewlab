---
{"slug": "surveying-1-angles-distances", "domain": "SURV", "part": 1,
 "title": "Angles, Distances, and Trigonometry",
 "summary": "The five-part Surveying module: angles and distances, traverses and areas, earthwork, coordinate systems, and leveling. Part 1 covers bearings and azimuths, interior and deflection angles and angle closure, slope distance and zenith angles, tape corrections, and the laws of sines and cosines.",
 "sort_order": 9, "reading_minutes": 24,
 "videos": [
            {"title": "FE Review - Surveying - Angles, Distances and Trigonometry", "url": "https://www.youtube.com/watch?v=TNkSbm4C4SU", "minutes": 10},
            {"title": "FE Exam: Surveying - Open Traverse; Azimuth, Bearing and Deflection Angles", "url": "https://www.youtube.com/watch?v=3Hbxo8DGaCY", "minutes": 7}],
 "quiz": {"name": "Surveying quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on surveying, about 3 minutes each"}}
---
Surveying is worth about **6–9 questions** on the FE Civil exam. The NCEES specification lists five topics: **angles, distances, and trigonometry**; **area computations**; **earthwork and volume computations**; **coordinate systems** (state plane, latitude/longitude); and **leveling** (differential leveling, elevations, percent grades). Almost every question is a short calculation built on right-triangle trigonometry, so the skills in this part carry through the whole module.

This module has **five parts**, followed by a 25-question quiz:

1. **Angles, distances, and trigonometry** (this part)
2. Traverses and area computations
3. Earthwork and volumes
4. Coordinate systems
5. Leveling

<div class="watch" markdown="1">
**How to study**

1. **Open the *FE Reference Handbook*** to the Civil Engineering chapter's surveying pages: Latitudes and Departures (a sign diagram), Earthwork formulas and Area formulas. The laws of sines and cosines are under Trigonometry in the Mathematics chapter. Find each of these as you read. The handbook doesn't give bearings and azimuths, tape corrections or leveling, so know those relations.
2. **Sketch every problem.** A ten-second sketch of north, the line and its angle prevents most sign and quadrant mistakes.
3. **Set your calculator to degrees** and learn its degrees–minutes–seconds key. Converting by hand wastes time and invites slips.
4. **Try each Check yourself problem** before opening the answer.
</div>

## 1.1 Bearings and azimuths

A survey line's direction is given one of two ways.

- **Azimuth:** the angle measured **clockwise from north**, 0° to 360°. Azimuths need no letters, which makes them the better choice for calculations.
- **Bearing:** the acute angle (0° to 90°) from **north or south**, toward **east or west**, written N 35°20′ E or S 18°30′ W.

![Bearings and azimuths of four lines, one in each quadrant. The azimuth of the southwest line is measured clockwise from north; its bearing is measured from south toward west.](/static/figures/surv/les-angle-bearing.svg)

Converting between them depends only on the quadrant:

| Quadrant | Bearing | Azimuth |
|---|---|---|
| NE | N θ E | \(Az = \theta\) |
| SE | S θ E | \(Az = 180^\circ - \theta\) |
| SW | S θ W | \(Az = 180^\circ + \theta\) |
| NW | N θ W | \(Az = 360^\circ - \theta\) |

The **back azimuth** (the same line run the other way) is \(Az \pm 180^\circ\). The **back bearing** keeps the angle and swaps both letters: the back bearing of N 35°20′ E is S 35°20′ W.

> **Example 1.1.** Convert these bearings to azimuths: N 35°20′ E, S 42°15′ E, S 18°30′ W, N 72°10′ W.
>
> NE: \(Az = 35^\circ20'\). SE: \(Az = 180^\circ - 42^\circ15' = 137^\circ45'\).
>
> SW: \(Az = 180^\circ + 18^\circ30' = 198^\circ30'\). NW: \(Az = 360^\circ - 72^\circ10' = 287^\circ50'\).

## 1.2 Angles at traverse stations

A **traverse** is a series of connected lines whose lengths and angles are measured. At each station you measure one of two angles.

- **Interior angle:** the angle inside the closed figure, between the back line and the forward line.
- **Deflection angle:** the angle from the **prolongation** of the back line to the forward line, marked right (R, clockwise) or left (L).

![At a traverse station P, the interior angle lies between the back and forward lines; the deflection angle is measured from the prolongation of the back line.](/static/figures/surv/les-angle-deflection.svg)

The two are supplementary at each station: \(\text{deflection} = 180^\circ - \text{interior}\).

**Angle closure.** The interior angles of a closed polygon with \(n\) sides must sum to

\[\sum \text{interior angles} = (n - 2)\,180^\circ\]

For deflection angles, the algebraic sum (right positive, left negative) is \(\pm 360^\circ\). The difference between the measured sum and the required sum is the **angular misclosure**. With equal care at every station, spread it **equally** among the angles.

**Carrying azimuths around.** For a traverse run **clockwise**, the line turns right at each station by the deflection angle, so

\[Az_{\text{next}} = Az_{\text{previous}} + 180^\circ - \text{interior angle}\]

Add or subtract 360° to keep the result between 0° and 360°. Run counterclockwise, the sign flips: \(Az_{\text{next}} = Az_{\text{previous}} + \text{interior angle} - 180^\circ\). A good check: after working around the figure you must get back the starting azimuth.

> **Example 1.2.** A five-sided closed traverse ABCDE is run clockwise. The measured interior angles are A = 101°24′30″, B = 149°13′15″, C = 80°58′45″, D = 116°19′00″ and E = 92°05′30″. Balance the angles, then find the azimuth of every line if the azimuth of AB is 48°30′00″.
>
> Required sum: \((5 - 2)180^\circ = 540^\circ\). Measured sum: \(540^\circ01'00''\). The misclosure is +60″, so subtract 60″/5 = 12″ from each angle:
>
> A = 101°24′18″, B = 149°13′03″, C = 80°58′33″, D = 116°18′48″, E = 92°05′18″.
>
> | Line | Computation | Azimuth | Bearing |
> |---|---|---|---|
> | AB | given | 48°30′00″ | N 48°30′00″ E |
> | BC | 48°30′00″ + 180° − 149°13′03″ | 79°16′57″ | N 79°16′57″ E |
> | CD | 79°16′57″ + 180° − 80°58′33″ | 178°18′24″ | S 1°41′36″ E |
> | DE | 178°18′24″ + 180° − 116°18′48″ | 241°59′36″ | S 61°59′36″ W |
> | EA | 241°59′36″ + 180° − 92°05′18″ | 329°54′18″ | N 30°05′42″ W |
>
> Check: \(329^\circ54'18'' + 180^\circ - 101^\circ24'18'' = 408^\circ30'00''\), which is 48°30′00″ after subtracting 360°, the starting azimuth of AB.

**DMS arithmetic.** Most exam calculators convert degrees–minutes–seconds to decimal degrees with one key. If yours doesn't, convert with \(\theta = d + m/60 + s/3600\), work in decimal degrees, and convert back only for the answer. When you add angles by hand, carry 60″ into 1′ and 60′ into 1°.

## 1.3 Slope distance, zenith angles, and vertical angles

A total station measures the **slope distance** \(S\) along the line of sight and the angle of that line. The angle is given either as a **zenith angle** \(z\), measured down from vertical, or a **vertical angle** \(\alpha\), measured up (+) or down (−) from horizontal. They are related by \(\alpha = 90^\circ - z\).

![Slope distance S from the instrument to the target on the rod, with the zenith angle z measured from vertical. H = S sin z and V = S cos z.](/static/figures/surv/les-angle-zenith.svg)

\[H = S\sin z = S\cos\alpha, \qquad V = S\cos z = S\sin\alpha\]

The elevation of the ground point B follows from the instrument height HI above A and the rod (target) reading \(r\) at B:

\[\text{Elev}_B = \text{Elev}_A + HI + V - r\]

> **Example 1.3.** From station A (elevation 812.37 ft), a total station with HI = 5.12 ft sights a prism held 6.40 ft above point B. The slope distance is 425.62 ft and the zenith angle is 86°14′20″. Find the horizontal distance and the elevation of B.
>
> \(H = 425.62\sin 86^\circ14'20'' = 424.70\) ft. \(V = 425.62\cos 86^\circ14'20'' = 27.92\) ft (up, since z < 90°).
>
> \(\text{Elev}_B = 812.37 + 5.12 + 27.92 - 6.40 = 839.01\) ft.

A zenith angle less than 90° means the line slopes **up**; more than 90° means **down**. With a vertical angle, the sign tells you directly.

## 1.4 Tape corrections

Steel tapes are still on the exam. A tape reads correctly only at its standard conditions (usually 68°F, a standard pull, and fully supported). Each correction below is **added** to the measured length; the sign of the correction does the work.

| Correction | Formula | Sign |
|---|---|---|
| Temperature | \(C_t = 6.45 \times 10^{-6}\,(T - 68^\circ\text{F})\,L\) | + when hotter than 68°F |
| Tension (pull) | \(C_p = \dfrac{(P - P_s)\,L}{AE}\) | + when the pull exceeds standard |
| Sag | \(C_s = -\dfrac{w^2 L^3}{24 P^2}\) | always − |
| Slope | \(C_h \approx -\dfrac{h^2}{2L}\) | always − |
| Standardization | \(C = \dfrac{\text{actual} - \text{nominal}}{\text{nominal}}\,L\) | + when the tape is long |

Here \(L\) is the measured length (for sag, the unsupported span), \(T\) is the field temperature in °F, \(P\) and \(P_s\) are the field and standard pulls (lb), \(A\) is the tape's cross-sectional area (in²), \(E = 29 \times 10^6\) psi for steel, \(w\) is the tape's weight per foot, and \(h\) is the height difference between the tape ends. The coefficient \(6.45 \times 10^{-6}\) per °F is the thermal expansion of steel (\(11.6 \times 10^{-6}\) per °C).

**The sign rule that catches people:** when you are **measuring** an unknown distance, add the corrections to the measured length. When you are **laying out** a required distance, subtract them, so you set the tape short when the tape itself reads long.

> **Example 1.4.** A distance measured with a 100 ft steel tape is 487.32 ft. The tape was used fully supported at the standard pull but at 38°F. It was standardized at 68°F and is actually 99.985 ft long. Find the corrected distance.
>
> Temperature: \(C_t = 6.45 \times 10^{-6}(38 - 68)(487.32) = -0.094\) ft.
>
> Standardization: \(C = \dfrac{99.985 - 100}{100}(487.32) = -0.073\) ft.
>
> Corrected distance: \(487.32 - 0.094 - 0.073 = 487.15\) ft.

> **Example 1.5.** The same tape (\(w\) = 0.02 lb/ft, \(A\) = 0.005 in²) is used suspended over a 100 ft span. Find the sag correction at 10 lb and at 20 lb, and the tension correction for pulling 20 lb instead of the standard 10 lb.
>
> Sag at 10 lb: \(C_s = -\dfrac{(0.02)^2(100)^3}{24(10)^2} = -0.167\) ft. At 20 lb: \(-0.042\) ft. Doubling the pull cuts the sag correction by four.
>
> Tension: \(C_p = \dfrac{(20 - 10)(100)}{0.005(29 \times 10^6)} = +0.0069\) ft. Tension and sag work in opposite directions; at the **normal tension** they cancel.

## 1.5 Inaccessible distances: laws of sines and cosines

When a line can't be measured directly (across a river or a pond), measure a baseline and angles, then solve the triangle. With sides \(a, b, c\) opposite angles \(A, B, C\):

\[\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}, \qquad a^2 = b^2 + c^2 - 2bc\cos A\]

Use the **law of sines** when you know a side and two angles (or two sides and the angle opposite one of them). Use the **law of cosines** when you know two sides and the angle between them, or all three sides.

![A river crossing, as in Example 1.7. Baseline AB (side c, 250.00 ft) is measured on the near bank, and angles A and B are turned to point C on the far bank. Sides b = AC and a = BC cross the river and are found with the law of sines. Each side is named for the angle opposite it.](/static/figures/surv/les-angle-river.svg)

> **Example 1.6.** Points B and C are on opposite sides of a pond. From A, AB = 312.40 ft, AC = 278.15 ft and the angle BAC = 64°22′. Find BC.
>
> \(BC^2 = 312.40^2 + 278.15^2 - 2(312.40)(278.15)\cos 64^\circ22'\), so \(BC = 315.88\) ft.

> **Example 1.7.** A baseline AB = 250.00 ft is laid out along one bank of a river. The angles to point C on the far bank are A = 58°40′ and B = 71°15′. Find AC and BC.
>
> \(C = 180^\circ - 58^\circ40' - 71^\circ15' = 50^\circ05'\).
>
> \(AC = \dfrac{250.00\sin 71^\circ15'}{\sin 50^\circ05'} = 308.66\) ft. \(BC = \dfrac{250.00\sin 58^\circ40'}{\sin 50^\circ05'} = 278.42\) ft.

## Check yourself

**1.** A line has an azimuth of 236°40′. What are its bearing and its back bearing?

<details class="check" markdown="1">
<summary>Show answer</summary>

236°40′ is in the SW quadrant: bearing = S (236°40′ − 180°) W = **S 56°40′ W**. The back bearing swaps both letters: **N 56°40′ E** (back azimuth 56°40′).
</details>

**2.** A 350.00 ft distance is measured with a steel tape at 95°F. The tape is correct at 68°F. What is the corrected distance?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(C_t = 6.45 \times 10^{-6}(95 - 68)(350.00) = +0.061\) ft. The tape expanded, so it read short: corrected distance = **350.06 ft**.
</details>

**3.** A slope distance of 318.44 ft is measured at a vertical angle of +5°12′. Find the horizontal and vertical distances.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(H = 318.44\cos 5^\circ12' = 317.13\) ft and \(V = 318.44\sin 5^\circ12' = 28.86\) ft (up). With a zenith angle, the same line would have z = 84°48′.
</details>

## Key points of Part 1

- **Azimuth** is clockwise from north (0–360°); a **bearing** is 0–90° from N or S toward E or W. Convert by quadrant: θ, 180° − θ, 180° + θ, 360° − θ.
- Back azimuth = Az ± 180°; a back bearing swaps both letters.
- Interior angles of a closed traverse sum to \((n - 2)180^\circ\); deflection angles sum to ±360°. Spread the misclosure equally.
- Clockwise traverse: \(Az_{\text{next}} = Az_{\text{prev}} + 180^\circ - \text{interior}\); always check that you return to the starting azimuth.
- \(H = S\sin z\), \(V = S\cos z\) (zenith angle); \(\text{Elev}_B = \text{Elev}_A + HI + V - r\).
- Tape corrections are added to measured lengths: temperature \(6.45 \times 10^{-6}(T - 68)L\), tension \((P - P_s)L/AE\), sag \(-w^2L^3/(24P^2)\), slope \(-h^2/(2L)\). Reverse the sign when laying out.
- Inaccessible distances: law of sines for a side and two angles, law of cosines for two sides and the included angle.
