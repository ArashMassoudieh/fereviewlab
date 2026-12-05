---
{"slug": "mechanics-4-bending", "domain": "MOM", "part": 4,
 "title": "Bending and Shear Stresses in Beams",
 "summary": "The flexure formula and section modulus, the neutral axis of unsymmetric sections, transverse shear VQ/Ib step by step, maximum shear in rectangles, circles and I-beam webs, and choosing a beam from the required section modulus.",
 "sort_order": 6, "reading_minutes": 20,
 "videos": [{"title": "FE Exam Review - Mechanics of Materials - Maximum Bending Stress", "url": "https://www.youtube.com/watch?v=Z5FIvfvko6M", "minutes": 10},
            {"title": "FE Exam Review - Mechanics of Materials - Transverse Shear Stress", "url": "https://www.youtube.com/watch?v=PSABS8rXbJw", "minutes": 21}],
 "quiz": {"name": "Mechanics of Materials quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mechanics of materials, about 3 minutes each"}}
---
Part 3 gave you the shear \(V\) and moment \(M\) at every section of a beam. This part turns them into stresses. On the FE exam the usual question is short: find \(M_{max}\) from a diagram or a standard formula, then compute \(\sigma = Mc/I\) or \(\tau = VQ/Ib\). Most lost points come from using the wrong \(c\), the wrong \(b\), or forgetting a unit conversion between ft and in.

## 4.1 The flexure formula

A moment bends the beam so that fibers on one side shorten and fibers on the other side lengthen. Strain, and therefore stress, varies linearly with the distance \(y\) from the **neutral axis**, where it is zero:

\[\sigma = -\frac{My}{I}, \qquad \sigma_{max} = \frac{Mc}{I} = \frac{M}{S}, \qquad S = \frac{I}{c}\]

* \(I\) is the area moment of inertia of the cross-section about the neutral axis.
* \(c\) is the distance from the neutral axis to the outermost fiber.
* \(S\) is the **elastic section modulus**. For a rectangle \(S = bh^2/6\). For a solid circle \(S = \pi d^3/32\).
* The minus sign is a sign convention: a positive (sagging) moment puts the top in compression. On the exam you usually just need the magnitude and which face is in tension.

![A rectangular cross-section beside its bending stress profile: compression at the top, zero at the neutral axis, tension at the bottom, maximum at the outer fibers.](/static/figures/mom/les-bend-stress.svg)

> **Example 4.1: timber beam.** A simply supported 12 ft beam carries a uniform load of 0.5 kip/ft. Its section is a 6 in × 12 in rectangle (actual dimensions). Find the maximum bending stress.
>
> \[M_{max} = \frac{wL^2}{8} = \frac{0.5(12)^2}{8} = 9\ \text{kip-ft} = 108\ \text{kip-in}\]
>
> \[S = \frac{bh^2}{6} = \frac{6(12)^2}{6} = 144\ \text{in}^3, \qquad \sigma_{max} = \frac{108}{144} = 0.75\ \text{ksi} = 750\ \text{psi}\]
>
> The trap is leaving \(M\) in kip-ft while \(S\) is in in³. That gives an answer 12 times too small.

## 4.2 Unsymmetric sections

The neutral axis passes through the **centroid** of the cross-section. For a symmetric section (rectangle, circle, W-shape) that is mid-depth and \(c\) is the same top and bottom. For a T or channel the centroid is closer to the wide flange, so there are two values of \(c\) and two different extreme stresses.

The method is the composite-area method from Statics:

1. Split the section into rectangles and find the centroid: \(\bar y = \sum A_i y_i / \sum A_i\).
2. Find \(I\) about that centroid with the parallel-axis theorem: \(I = \sum \left(I_{c,i} + A_i d_i^2\right)\).
3. Compute \(\sigma = Mc/I\) separately with \(c_{top}\) and \(c_{bot}\).

![A T-section with a 120 by 20 millimeter flange and a 20 by 100 millimeter web. The neutral axis lies 37.3 millimeters below the top and 82.7 millimeters above the bottom.](/static/figures/mom/les-bend-tee.svg)

> **Example 4.2: T-beam.** The T-section above carries a positive moment of 5 kN·m. Find the stresses at the top and bottom.
>
> Measure \(y\) from the bottom. Flange: \(A = 2{,}400\) mm² at \(y = 110\) mm. Web: \(A = 2{,}000\) mm² at \(y = 50\) mm.
>
> \[\bar y = \frac{2{,}400(110) + 2{,}000(50)}{4{,}400} = 82.7\ \text{mm}, \qquad c_{top} = 120 - 82.7 = 37.3\ \text{mm}\]
>
> \[I = \frac{120(20)^3}{12} + 2{,}400(27.3)^2 + \frac{20(100)^3}{12} + 2{,}000(32.7)^2 = 5.67\times10^6\ \text{mm}^4\]
>
> \[\sigma_{top} = \frac{(5\times10^6)(37.3)}{5.67\times10^6} = 32.8\ \text{MPa (C)}, \qquad \sigma_{bot} = \frac{(5\times10^6)(82.7)}{5.67\times10^6} = 72.9\ \text{MPa (T)}\]
>
> The larger stress is always at the fiber **farther** from the neutral axis, here the tip of the web. If the material is weaker in tension (concrete, cast iron), check the tension side first.

## 4.3 Transverse shear: \(\tau = VQ/Ib\)

The shear force \(V\) produces shear stresses that are **not** uniform over the section. They are zero at the top and bottom surfaces and largest at the neutral axis (for most shapes):

\[\tau = \frac{VQ}{Ib}\]

* \(I\) is the moment of inertia of the **whole** section about the neutral axis.
* \(b\) is the width of the section **at the cut** where you want \(\tau\).
* \(Q\) is the first moment, about the neutral axis, of the area on one side of the cut.

**Finding \(Q\), step by step:**

1. Draw a horizontal line at the level where you want \(\tau\).
2. Take the area \(A'\) between that line and the outer edge (above or below; both give the same \(Q\)).
3. Find the distance \(\bar y'\) from the neutral axis to the centroid of \(A'\).
4. \(Q = A'\bar y'\). If \(A'\) is made of several rectangles, add \(A_i\bar y_i'\) for each.

![A rectangular section with the area above a horizontal cut shaded and the distance from the neutral axis to its centroid marked. Beside it, a parabolic shear stress profile that is zero at the top and bottom and maximum, 1.5 V over A, at the neutral axis.](/static/figures/mom/les-bend-shear.svg)

For the common shapes the maximum (at the neutral axis) reduces to:

| Section | \(\tau_{max}\) | Where |
|---|---|---|
| Rectangle | \(\dfrac{3V}{2A} = 1.5\dfrac{V}{A}\) | Neutral axis |
| Solid circle | \(\dfrac{4V}{3A}\) | Neutral axis |
| Thin-walled tube | \(\dfrac{2V}{A}\) | Neutral axis |
| I-beam (W-shape) | \(\approx \dfrac{V}{d\,t_w}\) | Web; flanges carry little shear |

> **Example 4.3: rectangular beam.** A 100 mm × 300 mm rectangle carries \(V = 60\) kN. Find \(\tau_{max}\) and \(\tau\) at 50 mm above the neutral axis.
>
> \[\tau_{max} = 1.5\frac{V}{A} = 1.5\frac{60{,}000}{100(300)} = 3.0\ \text{MPa}\]
>
> At 50 mm above the NA, the area above the cut is 100 mm wide × 100 mm tall, and its centroid is \(50 + 50 = 100\) mm from the NA:
>
> \[Q = (100)(100)(100) = 1.0\times10^6\ \text{mm}^3, \qquad I = \frac{100(300)^3}{12} = 2.25\times10^8\ \text{mm}^4\]
>
> \[\tau = \frac{(60{,}000)(1.0\times10^6)}{(2.25\times10^8)(100)} = 2.67\ \text{MPa}\]

For the T-section of Example 4.2 with \(V = 20\) kN, the same steps give \(Q = 68{,}400\) mm³ at the neutral axis, with \(b = 20\) mm (the web), so \(\tau_{max} = 12.1\) MPa. Just under the flange, \(Q\) is almost the same, but \(b\) jumps from 20 mm to 120 mm, so \(\tau\) drops by a factor of six. That jump is why the **web** of a T or I carries nearly all the shear.

## 4.4 Shear in I-beam webs

For a W-shape, the exam accepts the average web shear:

\[\tau_{avg} \approx \frac{V}{d\,t_w}\]

where \(d\) is the overall depth and \(t_w\) the web thickness, both from the AISC shape table that the Handbook reproduces.

> **Example 4.4: W16×40 web.** \(V = 50\) kips, \(d = 16.0\) in, \(t_w = 0.305\) in.
>
> \[\tau_{avg} = \frac{50}{16.0(0.305)} = 10.2\ \text{ksi}\]
>
> The exact \(VQ/Ib\) at the neutral axis is a little higher, but the FE exam answer choices are built around \(V/(d t_w)\) unless the question asks for \(Q\).

## 4.5 Choosing a beam from the required \(S\)

Design questions turn the flexure formula around:

\[S_{req} = \frac{M_{max}}{\sigma_{allow}}\]

Then scan the shape table for the **lightest** section with \(S_x \ge S_{req}\). The weight per foot is the second number in the designation (W16×40 weighs 40 lb/ft).

> **Example 4.5: selecting a W-shape.** \(M_{max} = 128\) kip-ft and \(\sigma_{allow} = 24\) ksi.
>
> \[S_{req} = \frac{128(12)}{24} = 64.0\ \text{in}^3\]
>
> | Shape | \(S_x\) (in³) | OK? |
> |---|---|---|
> | W18×35 | 57.6 | No |
> | W14×43 | 62.6 | No |
> | W16×40 | 64.7 | Yes, 40 lb/ft |
> | W12×50 | 64.2 | Yes, but 50 lb/ft |
>
> Choose the **W16×40**. Deeper sections are usually more efficient in bending. A full design would also check shear and deflection (Part 5).

## Check yourself

**Check yourself 4.1.** A W12×26 (\(S_x = 33.4\) in³) carries \(M = 50\) kip-ft. Find the maximum bending stress.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\sigma = M/S = 50(12)/33.4 = 18.0\) ksi. Convert kip-ft to kip-in first.
</details>

**Check yourself 4.2.** A solid circular pin, 50 mm in diameter, carries a shear force of 10 kN. Find the maximum transverse shear stress.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(A = \pi(25)^2 = 1{,}963\) mm², so \(\tau_{max} = \dfrac{4V}{3A} = \dfrac{4(10{,}000)}{3(1{,}963)} = 6.79\) MPa. The average \(V/A = 5.09\) MPa is a distractor.
</details>

**Check yourself 4.3.** A 2 in × 8 in rectangular plank (actual dimensions, 8 in vertical) has an allowable bending stress of 1{,}200 psi. Find the largest moment it can carry.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(S = 2(8)^2/6 = 21.3\) in³, so \(M = \sigma S = 1{,}200(21.3) = 25{,}600\) lb-in = 2{,}130 lb-ft. Laid flat (2 in vertical), \(S\) would be only 5.33 in³.
</details>

## Key points of Part 4

* \(\sigma = Mc/I = M/S\). Rectangle \(S = bh^2/6\), circle \(S = \pi d^3/32\). Keep \(M\) and \(S\) in the same length unit.
* The neutral axis is at the centroid. Unsymmetric sections have two values of \(c\); the larger stress is at the farther fiber.
* \(\tau = VQ/Ib\): \(Q = A'\bar y'\) for the area beyond the cut, \(b\) is the width at the cut, \(I\) is for the whole section.
* \(\tau_{max}\) = \(1.5V/A\) for a rectangle, \(4V/3A\) for a circle, about \(V/(d t_w)\) for a W-shape web.
* Beam selection: \(S_{req} = M/\sigma_{allow}\), then pick the lightest shape with \(S_x \ge S_{req}\).
