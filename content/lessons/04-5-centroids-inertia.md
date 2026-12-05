---
{"slug": "statics-5-centroids-inertia", "domain": "STAT", "part": 5,
 "title": "Centroids and Area Moments of Inertia",
 "summary": "Centroids of composite areas by the tabular method (holes as negative areas), the Handbook's table of shapes, the parallel-axis theorem and its classic misuse, composite moments of inertia, polar moment, and radius of gyration.",
 "sort_order": 4, "reading_minutes": 20,
 "videos": [{"title": "Moment of Inertia about x'-axis | FE Review Series", "url": "https://www.youtube.com/watch?v=H8Ce9DjFLwk", "minutes": 7},
            {"title": "Mastering Moment of Inertia for FE Exam Prep", "url": "https://www.youtube.com/watch?v=Sm3sqPZvfPQ", "minutes": 14}],
 "quiz": {"name": "Statics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on statics, about 3 minutes each"}}
---
Centroids and moments of inertia of areas show up twice on the FE Civil exam: directly in Statics, and again in Mechanics of Materials, where bending stress \(\sigma = Mc/I\) needs both the centroid (for \(c\)) and \(I\). The calculations are mechanical. Almost every wrong answer comes from one of three slips: forgetting to subtract a hole, measuring a distance from the wrong reference, or using the parallel-axis theorem from an axis that isn't centroidal.

## 5.1 Centroid of a composite area

The centroid is the area-weighted average position:

\[\bar{x} = \frac{\sum A_i \bar{x}_i}{\sum A_i} \qquad \bar{y} = \frac{\sum A_i \bar{y}_i}{\sum A_i}\]

Break the shape into simple pieces (rectangles, triangles, circles) whose centroids you know, and set up a table. **Holes and cut-outs are negative areas.** Pick one reference axis and measure every \(\bar{y}_i\) from it.

* **Symmetry saves work.** If a shape is symmetric about an axis, the centroid lies on that axis.
* The centroid can lie **outside** the material (an L-shape, a channel, a ring).

![A T-section: a 200 mm by 20 mm flange on top of a 20 mm by 180 mm web. The centroidal axis is 142.6 mm above the bottom of the web.](/static/figures/stat/les-centroid-tee.svg)

> **Example 5.1.** Find the centroid of the T-section, measured from the bottom of the web.
>
> | Piece | \(A_i\) (mm²) | \(\bar{y}_i\) (mm) | \(A_i\bar{y}_i\) (mm³) |
> |---|---|---|---|
> | 1: flange 200 × 20 | 4,000 | 180 + 10 = 190 | 760,000 |
> | 2: web 20 × 180 | 3,600 | 90 | 324,000 |
> | Total | 7,600 | | 1,084,000 |
>
> \[\bar{y} = \frac{1{,}084{,}000}{7{,}600} = 142.6\ \text{mm}\]
>
> By symmetry, \(\bar{x}\) is on the web's centerline.

![A 6 in by 4 in plate with a 2 in diameter hole centered 4.5 in from the left edge and 2 in from the bottom.](/static/figures/stat/les-centroid-hole.svg)

> **Example 5.2.** Find \(\bar{x}\) for the plate with the hole.
>
> | Piece | \(A_i\) (in²) | \(\bar{x}_i\) (in) | \(A_i\bar{x}_i\) (in³) |
> |---|---|---|---|
> | Plate 6 × 4 | 24.00 | 3.0 | 72.00 |
> | Hole, d = 2 | −3.14 | 4.5 | −14.14 |
> | Total | 20.86 | | 57.86 |
>
> \(\bar{x} = 57.86/20.86 = 2.77\) in. Removing material on the right shifts the centroid left of 3 in, as expected. \(\bar{y} = 2.0\) in by symmetry.

## 5.2 The Handbook's table of shapes

The *FE Reference Handbook* (Statics chapter) tabulates area, centroid, and moments of inertia for standard shapes. Find this table in the PDF before exam day. The most-used entries (\(b\) = width, \(h\) = height, \(a\) = radius):

| Shape | Area | Centroid | \(I\) about centroidal axis | \(I\) about base or edge |
|---|---|---|---|---|
| Rectangle | \(bh\) | \(h/2\) | \(bh^3/12\) | \(bh^3/3\) |
| Triangle | \(bh/2\) | \(h/3\) from base | \(bh^3/36\) | \(bh^3/12\) |
| Circle | \(\pi a^2\) | center | \(\pi a^4/4\) | — |
| Semicircle | \(\pi a^2/2\) | \(4a/(3\pi)\) from diameter | \(0.1098a^4\) | \(\pi a^4/8\) (about diameter) |
| Quarter circle* | \(\pi a^2/4\) | \(4a/(3\pi)\) from each edge | \(0.0549a^4\) | \(\pi a^4/16\) (about an edge) |

\*The Handbook has no quarter-circle entry; take half the semicircle values (or use its circular-sector entry). The semicircle's centroidal value appears there as \(I_{x_c} = a^4(9\pi^2 - 64)/(72\pi) = 0.1098a^4\).

<div class="watch" markdown="1">
**Watch out:** read the axis labels on every Handbook entry. The table gives some moments of inertia about the centroid and some about a base or edge. Using \(bh^3/12\) for a triangle as if it were centroidal is a very common error; for a triangle, \(bh^3/12\) is about the **base** and \(bh^3/36\) is centroidal.
</div>

## 5.3 The parallel-axis theorem

To move a moment of inertia to a parallel axis a distance \(d\) away:

\[I = \bar{I} + A d^2\]

where \(\bar{I}\) must be about the **centroidal** axis. The theorem says the centroidal axis has the **smallest** moment of inertia of all parallel axes, and every other axis adds \(Ad^2\).

**The classic mistake:** going from a non-centroidal axis to another non-centroidal axis by adding \(Ad^2\). That is wrong. Always go **through the centroid**: subtract \(Ad^2\) to get to the centroid, then add \(Ad^2\) to get to the new axis.

![A triangle with base 6 in and height 9 in, showing the base axis, the centroidal axis 3 in above the base, and an axis through the apex 6 in above the centroid.](/static/figures/stat/les-inertia-parallel.svg)

> **Example 5.3.** The triangle has \(b = 6\) in and \(h = 9\) in. Find \(I\) about the axis through the apex, parallel to the base.
>
> \(A = 27\) in². Centroidal: \(\bar{I} = bh^3/36 = 121.5\) in⁴. The apex is \(2h/3 = 6\) in from the centroid:
>
> \[I_{apex} = 121.5 + 27(6)^2 = 1{,}093.5\ \text{in}^4\]
>
> **Wrong way:** starting from \(I_{base} = bh^3/12 = 364.5\) and adding \(A h^2 = 27(81)\) gives 2,551.5 in⁴, more than twice too large. The base axis isn't centroidal, so you can't transfer from it directly.

## 5.4 Composite moments of inertia

For a built-up section, find the centroid first, then sum the pieces using the parallel-axis theorem for each one, with \(d_i\) measured from the **composite** centroid:

\[\bar{I}_{total} = \sum \left(\bar{I}_i + A_i d_i^2\right)\]

Holes are subtracted, including their \(A d^2\) term.

> **Example 5.4.** Find \(\bar{I}_x\) of the T-section in Example 5.1 (\(\bar{y} = 142.6\) mm).
>
> | Piece | \(\bar{I}_i\) (mm⁴) | \(d_i\) (mm) | \(A_i d_i^2\) (mm⁴) | Sum (mm⁴) |
> |---|---|---|---|---|
> | Flange | \(200(20)^3/12 = 0.133 \times 10^6\) | 190 − 142.6 = 47.4 | \(8.97 \times 10^6\) | \(9.11 \times 10^6\) |
> | Web | \(20(180)^3/12 = 9.72 \times 10^6\) | 142.6 − 90 = 52.6 | \(9.97 \times 10^6\) | \(19.69 \times 10^6\) |
>
> \[\bar{I}_x = 9.11 \times 10^6 + 19.69 \times 10^6 = 28.8 \times 10^6\ \text{mm}^4\]
>
> Notice that the flange's own \(\bar{I}\) is tiny. Its contribution comes almost entirely from \(Ad^2\). That is why I-beams put their material far from the neutral axis.

For the plate with a hole (Example 5.2), about the horizontal axis through both centroids (\(d = 0\) for both pieces):

\[\bar{I}_x = \frac{6(4)^3}{12} - \frac{\pi(1)^4}{4} = 32.0 - 0.79 = 31.2\ \text{in}^4\]

## 5.5 Polar moment and radius of gyration

The **polar moment of inertia** about a point is the sum of the moments of inertia about any two perpendicular axes through that point:

\[J = I_x + I_y\]

For a solid circle, \(J = \pi a^4/2 = \pi d^4/32\). It is used for shafts in torsion (\(\tau = Tr/J\)).

The **radius of gyration** is the distance at which the whole area could be concentrated to give the same moment of inertia:

\[k = \sqrt{I/A}\]

It appears in column buckling (the slenderness ratio \(L/k\) in Mechanics of Materials).

> **Example 5.5.** A hollow circular section has an outside diameter of 100 mm and an inside diameter of 80 mm. Find \(J\), \(\bar{I}\), and \(k\).
>
> \[J = \frac{\pi(100^4 - 80^4)}{32} = 5.80 \times 10^6\ \text{mm}^4 \qquad \bar{I} = J/2 = 2.90 \times 10^6\ \text{mm}^4\]
>
> \(A = \pi(100^2 - 80^2)/4 = 2{,}827\) mm², so \(k = \sqrt{2.90 \times 10^6 / 2{,}827} = 32.0\) mm.

## Check yourself

**Check yourself 5.1.** An L-shape consists of a 6 in × 1 in horizontal leg along the bottom and a 1 in × 5 in vertical leg standing on its left end (total height 6 in). Find the centroid from the bottom-left corner.

<details class="check" markdown="1">
<summary>Show answer</summary>

Horizontal leg: \(A = 6\), centroid (3, 0.5). Vertical leg: \(A = 5\), centroid (0.5, 3.5).

\(\bar{x} = (6 \cdot 3 + 5 \cdot 0.5)/11 = 1.86\) in and \(\bar{y} = (6 \cdot 0.5 + 5 \cdot 3.5)/11 = 1.86\) in. The two coordinates match because the shape is symmetric about the 45° line. The centroid lies outside the material.
</details>

**Check yourself 5.2.** A rectangular beam is 300 mm wide and 500 mm deep. Find \(I\) about its centroidal horizontal axis and about its base.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\bar{I} = 300(500)^3/12 = 3.125 \times 10^9\) mm⁴.

About the base: \(bh^3/3 = 1.25 \times 10^{10}\) mm⁴. Check with the parallel-axis theorem: \(3.125 \times 10^9 + 150{,}000(250)^2 = 1.25 \times 10^{10}\). ✓
</details>

**Check yourself 5.3.** Find the radius of gyration of a solid 100-mm-diameter circle about a diameter.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(k = \sqrt{(\pi d^4/64)/(\pi d^2/4)} = d/4 = 25\) mm.
</details>

## Key points of Part 5

* Composite centroid: \(\bar{y} = \sum A_i\bar{y}_i / \sum A_i\). Holes are negative areas. Use one reference axis throughout.
* Read the axis of every Handbook entry. For a triangle, \(bh^3/36\) is centroidal and \(bh^3/12\) is about the base.
* Parallel axis: \(I = \bar{I} + Ad^2\), **only from the centroidal axis**. Go through the centroid between two other axes.
* Composite \(\bar{I} = \sum(\bar{I}_i + A_i d_i^2)\), with \(d_i\) from the composite centroid.
* \(J = I_x + I_y\). \(k = \sqrt{I/A}\).
