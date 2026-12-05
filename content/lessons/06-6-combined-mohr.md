---
{"slug": "mechanics-6-combined-mohr", "domain": "MOM", "part": 6,
 "title": "Combined Stresses and Mohr's Circle",
 "summary": "Eccentric loads and the kern, thin-walled pressure vessels, plane stress transformation, principal stresses and maximum shear, Mohr's circle step by step, combined torsion and bending in shafts, and the Tresca and von Mises criteria. Ends with the module summary and exam strategy for Mechanics of Materials.",
 "sort_order": 6, "reading_minutes": 22,
 "videos": [{"title": "FE Exam Review - Mechanics Of Materials - Mohr's Circle", "url": "https://www.youtube.com/watch?v=FCjTeG6mhSM", "minutes": 5},
            {"title": "FE Review - Mechanics of Materials - Combined stresses, principal stresses, and Mohr's circle", "url": "https://www.youtube.com/watch?v=ueSXW9UDe3U", "minutes": 32}],
 "quiz": {"name": "Mechanics of Materials quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mechanics of materials, about 3 minutes each"}}
---
Real members rarely carry one kind of load. A column is loaded off center, a shaft is twisted and bent at once, a tank wall is stretched in two directions. This part combines the stresses from Parts 1–4 and then finds the **largest** normal and shear stresses at a point, which may act on planes other than the ones you started with.

## 6.1 Eccentric axial loads

A load \(P\) applied at a distance \(e\) from the centroid is equivalent to a centric load \(P\) plus a moment \(M = Pe\). Superpose the two stresses:

\[\sigma = \frac{P}{A} \pm \frac{Mc}{I} = \frac{P}{A} \pm \frac{M}{S}\]

With a compressive load, the face nearer the load gets the larger compression. The far face may go into tension if \(M/S > P/A\).

> **Example 6.1: eccentric post.** A short 200 mm × 300 mm post carries a 600 kN compressive load placed 50 mm from the centroid, along the 300 mm direction. Find the stresses on the two faces.
>
> \[\frac{P}{A} = \frac{600{,}000}{200(300)} = 10\ \text{MPa}, \qquad \frac{M}{S} = \frac{600{,}000(50)}{200(300)^2/6} = 10\ \text{MPa}\]
>
> Near face: \(10 + 10 = 20\) MPa (C). Far face: \(10 - 10 = 0\).

**The kern.** For a rectangle, the far face stays in compression as long as the load lies within the middle third, \(e \le h/6\) in each direction. That diamond-shaped zone is the **kern** (core). In Example 6.1, \(e = 300/6 = 50\) mm puts the load exactly on the kern boundary, which is why the far face is at zero. For a solid circle, the kern is a circle of radius \(d/8\). This matters for masonry, concrete footings and retaining walls that can't take tension.

## 6.2 Thin-walled pressure vessels

When the wall thickness is small compared with the radius (the usual rule is \(t \le r/10\)), the stress is nearly uniform through the wall:

| Vessel | Hoop (circumferential) stress | Longitudinal stress |
|---|---|---|
| Cylinder | \(\sigma_t = \dfrac{pr}{t}\) | \(\sigma_a = \dfrac{pr}{2t}\) |
| Sphere | \(\sigma = \dfrac{pr}{2t}\) in every direction | |

The hoop stress in a cylinder is **twice** the longitudinal stress, which is why pipes split lengthwise. The Handbook takes \(r\) as the mean radius; with a thin wall, using the inside radius changes the answer only slightly.

> **Example 6.2: storage tank.** A cylindrical tank 6 ft in diameter has 0.5 in walls and an internal pressure of 200 psi.
>
> \(r = 36\) in and \(t/r = 0.014\), so it is thin-walled:
>
> \[\sigma_t = \frac{200(36)}{0.5} = 14{,}400\ \text{psi}, \qquad \sigma_a = \frac{200(36)}{2(0.5)} = 7{,}200\ \text{psi}\]

## 6.3 Plane stress transformation

A small element in plane stress carries \(\sigma_x\), \(\sigma_y\) and \(\tau_{xy}\). Rotated by \(\theta\), the same state of stress shows different values. The extremes are what fail a member:

\[\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}\]

\[\tau_{max} = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}, \qquad \tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}\]

* \(\sigma_1\) and \(\sigma_2\) are the **principal stresses**. They act on planes where the shear is zero.
* The planes of maximum in-plane shear are at 45° to the principal planes, and carry the normal stress \((\sigma_x + \sigma_y)/2\).
* The sum \(\sigma_x + \sigma_y = \sigma_1 + \sigma_2\) doesn't change with rotation. Use it to check your answer.

**Absolute maximum shear.** If \(\sigma_1\) and \(\sigma_2\) have the **same** sign, the out-of-plane shear \(\sigma_1/2\) (with \(\sigma_3 = 0\)) is larger than the in-plane value. The overall maximum is \((\sigma_{max} - \sigma_{min})/2\) among \(\sigma_1\), \(\sigma_2\) and 0.

## 6.4 Mohr's circle, step by step

Mohr's circle is the same equations drawn as a picture. It is the fastest way to see every answer at once.

1. **Plot point x** at \((\sigma_x, \tau_{xy})\) and **point y** at \((\sigma_y, \tau_{xy})\), using the Handbook convention: shear that would rotate the element **clockwise is plotted above** the σ axis. A positive \(\tau_{xy}\) turns the x face counterclockwise, so x goes **below** the axis and y goes **above**.
2. **Center:** \(C = (\sigma_x + \sigma_y)/2\), on the σ axis where the line from x to y crosses it.
3. **Radius:** \(R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}\).
4. **Principal stresses:** \(\sigma_1 = C + R\), \(\sigma_2 = C - R\), where the circle crosses the axis.
5. **Maximum in-plane shear:** \(\tau_{max} = R\), at the top and bottom of the circle.
6. **Angles:** an angle \(2\theta\) on the circle is a rotation \(\theta\) of the element, **in the same direction**.

![Mohr's circle for sigma x of 80, sigma y of minus 20 and tau x y of 30 megapascals. Center at 30, radius 58.3, principal stresses 88.3 and minus 28.3, maximum shear 58.3, and 2 theta p of 31 degrees from point x to sigma 1.](/static/figures/mom/les-mohr-circle.svg)

> **Example 6.3: Mohr's circle.** \(\sigma_x = 80\) MPa, \(\sigma_y = -20\) MPa, \(\tau_{xy} = 30\) MPa. Find the principal stresses, their orientation, and the maximum in-plane shear.
>
> \[C = \frac{80 + (-20)}{2} = 30\ \text{MPa}, \qquad R = \sqrt{50^2 + 30^2} = 58.3\ \text{MPa}\]
>
> \[\sigma_1 = 30 + 58.3 = 88.3\ \text{MPa}, \qquad \sigma_2 = 30 - 58.3 = -28.3\ \text{MPa}, \qquad \tau_{max} = 58.3\ \text{MPa}\]
>
> \[\tan 2\theta_p = \frac{2(30)}{80 - (-20)} = 0.6 \quad\Rightarrow\quad \theta_p = 15.5^\circ\]
>
> \(\sigma_1\) acts on a plane rotated 15.5° counterclockwise from the x face. Check: \(88.3 + (-28.3) = 60 = 80 + (-20)\).

## 6.5 Combined torsion and bending in a shaft

A shaft carrying a pulley or gear is bent and twisted at once. At the top or bottom surface of the critical section:

\[\sigma = \frac{Mc}{I} = \frac{32M}{\pi d^3}, \qquad \tau = \frac{Tc}{J} = \frac{16T}{\pi d^3}\]

This is plane stress with \(\sigma_y = 0\), so

\[\sigma_{1,2} = \frac{\sigma}{2} \pm \sqrt{\left(\frac{\sigma}{2}\right)^2 + \tau^2}, \qquad \tau_{max} = \sqrt{\left(\frac{\sigma}{2}\right)^2 + \tau^2} = \frac{16}{\pi d^3}\sqrt{M^2 + T^2}\]

> **Example 6.4: shaft.** A 50 mm solid shaft carries \(M = 1.0\) kN·m and \(T = 1.5\) kN·m.
>
> \[\sigma = \frac{32(1.0\times10^6)}{\pi(50)^3} = 81.5\ \text{MPa}, \qquad \tau = \frac{16(1.5\times10^6)}{\pi(50)^3} = 61.1\ \text{MPa}\]
>
> \[\tau_{max} = \sqrt{40.7^2 + 61.1^2} = 73.5\ \text{MPa}, \qquad \sigma_{1,2} = 40.7 \pm 73.5 = 114.2,\ -32.7\ \text{MPa}\]

## 6.6 Failure theories, briefly

For ductile materials, yielding is predicted by comparing a combination of the principal stresses with the yield strength \(S_y\) from a tension test:

* **Maximum shear stress (Tresca):** yield when \(\tau_{max} = S_y/2\). In plane stress with \(\sigma_1\) and \(\sigma_2\) of opposite sign, that is \(\sigma_1 - \sigma_2 = S_y\).
* **Distortion energy (von Mises):** yield when \(\sigma' = S_y\), where \(\sigma' = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2}\). For a shaft or beam with only \(\sigma\) and \(\tau\), \(\sigma' = \sqrt{\sigma^2 + 3\tau^2}\).

The factor of safety is \(S_y/\sigma'\) (von Mises) or \(S_y/(2\tau_{max})\) (Tresca). Tresca is slightly more conservative. In Example 6.4, \(\sigma' = \sqrt{81.5^2 + 3(61.1)^2} = 134\) MPa, while Tresca's equivalent \(2\tau_{max} = 147\) MPa. Brittle materials fail on the **maximum normal stress**: compare \(\sigma_1\) with the ultimate tensile strength.

## Check yourself

**Check yourself 6.1.** A pipe with a 24 in diameter and 0.25 in walls carries water at 150 psi. Find the hoop and longitudinal stresses.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(r = 12\) in. Hoop: \(150(12)/0.25 = 7{,}200\) psi. Longitudinal: half of that, \(3{,}600\) psi.
</details>

**Check yourself 6.2.** \(\sigma_x = 50\) ksi, \(\sigma_y = 10\) ksi, \(\tau_{xy} = 15\) ksi. Find \(\sigma_1\), \(\sigma_2\) and the maximum in-plane shear.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(C = 30\), \(R = \sqrt{20^2 + 15^2} = 25\) ksi, so \(\sigma_1 = 55\) ksi, \(\sigma_2 = 5\) ksi, \(\tau_{max,\,in\text{-}plane} = 25\) ksi. Both principal stresses are tensile, so the absolute maximum shear is \(55/2 = 27.5\) ksi.
</details>

**Check yourself 6.3.** An element is in pure shear, \(\tau_{xy} = 40\) MPa. Find the principal stresses and their planes.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(C = 0\) and \(R = 40\), so \(\sigma_1 = 40\) MPa and \(\sigma_2 = -40\) MPa, on planes at 45°. This is why a brittle shaft in torsion breaks along a 45° helix.
</details>

## Key points of Part 6

* Eccentric load: \(\sigma = P/A \pm Pe/S\). A rectangle stays in compression if \(e \le h/6\) (the kern).
* Thin-walled cylinder: hoop \(pr/t\), longitudinal \(pr/2t\). Sphere: \(pr/2t\).
* \(\sigma_{1,2} = C \pm R\), \(\tau_{max} = R\), \(C = (\sigma_x + \sigma_y)/2\), \(R = \sqrt{((\sigma_x - \sigma_y)/2)^2 + \tau_{xy}^2}\).
* On Mohr's circle, \(2\theta\) on the circle is \(\theta\) on the element, in the same direction.
* Shaft: \(\sigma = 32M/\pi d^3\), \(\tau = 16T/\pi d^3\), \(\tau_{max} = (16/\pi d^3)\sqrt{M^2 + T^2}\).
* Tresca: \(\tau_{max} = S_y/2\). von Mises: \(\sqrt{\sigma^2 + 3\tau^2} = S_y\).

## Module summary: what to find in the Handbook

| Part | Topic | Key relations |
|---|---|---|
| 1 | Stress, strain and axial loading | \(\sigma = P/A\), \(\varepsilon = \delta/L\), \(\sigma = E\varepsilon\), \(\delta = PL/AE\), \(\delta_T = \alpha L\Delta T\), \(\nu\) |
| 2 | Torsion | \(\tau = Tr/J\), \(\phi = TL/GJ\), \(J = \pi d^4/32\), \(P = T\omega\) |
| 3 | Shear and moment diagrams | \(dV/dx = -w\), \(dM/dx = V\); \(M_{max}\) where \(V = 0\) |
| 4 | Bending and shear stresses in beams | \(\sigma = Mc/I = M/S\), \(\tau = VQ/Ib\), \(1.5V/A\), \(4V/3A\), \(S_{req} = M/\sigma_{allow}\) |
| 5 | Beam deflection and columns | \(PL^3/48EI\), \(5wL^4/384EI\), \(PL^3/3EI\), \(wL^4/8EI\); \(P_{cr} = \pi^2EI/(KL)^2\) |
| 6 | Combined stresses and Mohr's circle | \(P/A \pm Mc/I\), \(pr/t\), \(pr/2t\), \(\sigma_{1,2} = C \pm R\), \(\tau_{max} = R\) |

## Exam strategy for Mechanics of Materials

1. **Get the internal force first.** Every stress formula needs \(P\), \(T\), \(V\) or \(M\) at the right section. Draw the free-body diagram or the shear and moment diagram before reaching for \(\sigma\) or \(\tau\).
2. **Units, units.** Convert kip-ft to kip-in before dividing by in³, kip/ft to kip/in in deflection formulas, and keep N and mm together in SI (N/mm² = MPa).
3. **Use the right geometry.** \(c\) is to the farthest fiber, \(b\) in \(VQ/Ib\) is the width at the cut, and \(r\) for buckling is the smallest one.
4. **Know the shortcuts.** \(1.5V/A\), \(4V/3A\), \(V/(d t_w)\), \(16T/\pi d^3\), \(R = 3wL/8\) and the four deflection cases answer many questions in one line.
5. **Use the Handbook tables** for section properties, beam formulas and K factors rather than deriving them. Know where they are before exam day.
6. **Check the reasonableness.** Hoop stress is twice longitudinal, \(\sigma_1 + \sigma_2 = \sigma_x + \sigma_y\), and doubling the span multiplies a uniform-load deflection by 16.
7. **Watch for the distractors**: \(V/A\) instead of \(1.5V/A\), the wrong K, the strong-axis \(r\) for buckling, and \(\tau_{max}\) on Mohr's circle forgotten when both principal stresses have the same sign.
8. **Pace yourself** at about 3 minutes per question. If a question needs more than three equations, look for a Handbook formula that does it in one.

You've finished the module. **Take the 25-question quiz**, which allows 75 minutes. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
