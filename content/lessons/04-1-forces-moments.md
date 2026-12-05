---
{"slug": "statics-1-forces-moments", "domain": "STAT", "part": 1,
 "title": "Forces, Moments, and Resultants",
 "summary": "The six-part Statics module: forces and moments, equilibrium, trusses, frames, centroids and moments of inertia, and friction. Part 1 reviews force components, moments, couples, equivalent force-couple systems, and the resultants of distributed loads.",
 "sort_order": 4, "reading_minutes": 20,
 "videos": [
            {"title": "FE review: statics, from resultants to trusses (one long session, optional)", "url": "https://www.youtube.com/watch?v=Bj83uAn6b40", "minutes": 52}],
 "quiz": {"name": "Statics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on statics, about 3 minutes each"}}
---
Statics is worth about **8–12 questions** on the FE Civil exam, more than most subjects. It also underlies Mechanics of Materials and Structural Analysis: every shear diagram, beam stress, and truss design starts with a correct free-body diagram and correct reactions. Time spent here pays off three times.

This module has **six parts**, each about 20 minutes, followed by a 25-question quiz:

1. **Forces, moments, and resultants** (this part)
2. Equilibrium of rigid bodies
3. Trusses
4. Frames and machines
5. Centroids and moments of inertia
6. Static friction

<div class="watch" markdown="1">
**How to study**

1. **Keep the *FE Reference Handbook* open** to its Statics chapter. It has the moment and resultant definitions, the centroid and moment-of-inertia table, and the friction relations. Practice finding them now.
2. **Sketch first.** A 15-second free-body diagram prevents most sign and distance errors.
3. **Try each Check yourself problem** before opening the answer. The FE rewards speed, and speed comes from having done the problem type before.
</div>

## 1.1 Force components

A force has magnitude, direction, and a line of action. In 2D, resolve it into rectangular components using the angle from the x-axis:

\[F_x = F\cos\theta \qquad F_y = F\sin\theta \qquad F = \sqrt{F_x^2 + F_y^2} \qquad \theta = \tan^{-1}\frac{F_y}{F_x}\]

![Rectangular components of a force](/static/figures/stat/les-force-components.svg)

When the angle is given from the **y-axis**, or as a slope triangle (for example 3-4-5), the sine and cosine swap or become ratios. With a 3-4-5 slope, the components are \(\tfrac{4}{5}F\) and \(\tfrac{3}{5}F\). Sketch the triangle so you don't swap them.

> **Example 1.1.** A 500 lb force acts at 30° above the +x axis. Find its components.
>
> \(F_x = 500\cos 30° = 433.0\) lb and \(F_y = 500\sin 30° = 250.0\) lb.

### Resultant of concurrent forces

The **resultant** is the vector sum: add the x components and the y components separately.

\[R_x = \sum F_x \qquad R_y = \sum F_y \qquad R = \sqrt{R_x^2 + R_y^2}\]

> **Example 1.2.** Three forces act at a point: 400 N at 0°, 300 N at 90°, and 200 N at 225° (all measured counterclockwise from +x). Find the resultant.
>
> \(R_x = 400 + 200\cos 225° = 400 - 141.4 = 258.6\) N
>
> \(R_y = 300 + 200\sin 225° = 300 - 141.4 = 158.6\) N
>
> \(R = \sqrt{258.6^2 + 158.6^2} = 303.3\) N at \(\theta = \tan^{-1}(158.6/258.6) = 31.5°\).

<div class="watch" markdown="1">
**Watch out:** check the quadrant. A force at 225° has *both* components negative. Your calculator's \(\tan^{-1}\) only returns angles between −90° and +90°, so decide the quadrant from the signs of \(R_x\) and \(R_y\).
</div>

### Forces in 3D

In 3D, write the force as magnitude times a **unit vector** along its line of action. If the force acts from point A toward point B:

\[\mathbf{F} = F\,\mathbf{u}_{AB} = F\,\frac{(x_B - x_A)\mathbf{i} + (y_B - y_A)\mathbf{j} + (z_B - z_A)\mathbf{k}}{\sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}}\]

The components of \(\mathbf{u}\) are the **direction cosines**, \(\cos\theta_x, \cos\theta_y, \cos\theta_z\).

> **Example 1.3.** A cable pulls with 600 lb from the origin toward point (4, −3, 12) ft. Find the force vector.
>
> Length \(= \sqrt{4^2 + 3^2 + 12^2} = 13\) ft, so \(\mathbf{u} = (4\mathbf{i} - 3\mathbf{j} + 12\mathbf{k})/13\).
>
> \(\mathbf{F} = 600\mathbf{u} = 184.6\mathbf{i} - 138.5\mathbf{j} + 553.8\mathbf{k}\) lb. The angle with the z-axis is \(\cos^{-1}(12/13) = 22.6°\).

## 1.2 Moment of a force

The **moment** of a force about a point measures its tendency to rotate a body about that point.

**Scalar form (2D):** \(M = Fd\), where *d* is the **perpendicular** distance from the point to the force's line of action. Counterclockwise is usually taken as positive.

**Vector form:** \(\mathbf{M}_O = \mathbf{r} \times \mathbf{F}\), where **r** runs from O to *any* point on the line of action. In 2D this reduces to

\[M_O = x F_y - y F_x\]

with (x, y) the coordinates of the force's point of application relative to O.

**Varignon's theorem:** the moment of a force equals the sum of the moments of its components. It is often faster to split a force into components and multiply each by an easy distance than to find the perpendicular distance.

> **Example 1.4.** A 200 N force is applied at the end of a 0.5 m wrench, at 60° to the handle. Find the moment about the bolt.
>
> Perpendicular distance: \(d = 0.5\sin 60° = 0.433\) m, so \(M = 200(0.433) = 86.6\) N·m.
>
> Varignon: only the component perpendicular to the handle, \(200\sin 60° = 173.2\) N, has a moment arm (0.5 m): \(M = 173.2(0.5) = 86.6\) N·m. Same answer.

> **Example 1.5.** A force \(\mathbf{F} = 40\mathbf{i} - 60\mathbf{j}\) N acts at point (3, 2) m. Find its moment about the origin.
>
> \(M_O = xF_y - yF_x = 3(-60) - 2(40) = -260\) N·m, that is, **260 N·m clockwise**.

In 3D, evaluate the cross product as a determinant:

\[\mathbf{M}_O = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ r_x & r_y & r_z \\ F_x & F_y & F_z \end{vmatrix}\]

## 1.3 Couples

A **couple** is two equal, opposite, parallel forces separated by a distance *d*. Its net force is zero, and its moment is

\[M = Fd\]

**about every point.** That's what makes couples special: a couple is a "free vector" and can be moved anywhere on the body without changing its effect.

> **Example 1.6.** Two 50 lb forces form a couple with their lines of action 8 in apart. The couple moment is \(50(8) = 400\) lb-in \(= 33.3\) lb-ft.

<div class="watch" markdown="1">
**Watch out for units.** The FE mixes in, ft, and kip. 400 lb-in is 33.3 lb-ft, not 400 lb-ft. Convert before you compare with the answer choices.
</div>

**Check yourself 1.1.** Find the resultant of 100 lb along +x and 100 lb at 120° from +x.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(R_x = 100 + 100\cos 120° = 50\) lb and \(R_y = 100\sin 120° = 86.6\) lb, so \(R = 100\) lb at 60°. Two equal forces always have a resultant along the bisector of the angle between them.
</details>

## 1.4 Equivalent force-couple systems

Any force can be moved to a new point O **if you add a couple** equal to the moment of the force about O. Any system of forces and couples can be replaced by a single resultant force **R** acting at O plus a single couple \(\mathbf{M}_O\):

\[\mathbf{R} = \sum \mathbf{F} \qquad \mathbf{M}_O = \sum (\mathbf{r} \times \mathbf{F}) + \sum \mathbf{M}_{couples}\]

![A force and its equivalent force-couple system](/static/figures/stat/les-force-couple.svg)

> **Example 1.7.** A 2 kN downward force acts on a beam 1.5 m to the right of point O. Replace it with an equivalent system at O.
>
> At O: a 2 kN downward force plus a couple \(M = 2(1.5) = 3\) kN·m **clockwise** (the original force would turn the beam clockwise about O).

To go the other way, from a force-couple system to a **single resultant force**, slide R sideways until its moment equals \(M_O\). The required distance is

\[d = \frac{M_O}{R}\]

placed on the side that gives the correct sense of rotation. FE questions often ask "where does the resultant act?" for a set of parallel loads on a beam: take moments of all the loads about one end and divide by the total load.

## 1.5 Resultants of distributed loads

A distributed load *w* (force per length, such as lb/ft or kN/m) can be replaced by a single force for equilibrium calculations. The resultant equals the **area** under the load diagram and acts at the **centroid** of that area.

| Load shape | Resultant | Location |
|---|---|---|
| Uniform, *w* over length *L* | \(W = wL\) | \(L/2\) from either end |
| Triangular, 0 to \(w_0\) over *L* | \(W = \tfrac{1}{2}w_0 L\) | \(2L/3\) from the zero end (\(L/3\) from the large end) |
| Trapezoid | Split into a rectangle and a triangle | Each piece at its own centroid |

![Resultants of uniform and triangular loads](/static/figures/stat/les-force-distributed.svg)

> **Example 1.8.** (a) A beam carries 4 kN/m over 6 m. The resultant is \(4(6) = 24\) kN at 3 m from either end.
>
> (b) A load rises linearly from 0 to 600 lb/ft over 9 ft. The resultant is \(\tfrac12(600)(9) = 2{,}700\) lb, acting \(\tfrac23(9) = 6\) ft from the zero end.

<div class="watch" markdown="1">
**Watch out:** the triangle's resultant sits closer to the **heavy** end, at one-third of the length from it. Putting it at L/3 from the zero end is one of the most common FE distractors.
</div>

The resultant is valid **only for external effects** (reactions, overall equilibrium). For internal shear and moment at a section, use only the part of the load on one side of the cut.

**Check yourself 1.2.** A force \(\mathbf{F} = 50\mathbf{j}\) N acts at point (2, 0, 1) m. Find its moment about the origin and the magnitude of that moment.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\mathbf{M} = \mathbf{r}\times\mathbf{F} = (r_yF_z - r_zF_y)\mathbf{i} + (r_zF_x - r_xF_z)\mathbf{j} + (r_xF_y - r_yF_x)\mathbf{k}\)

\(= (0 - 1(50))\mathbf{i} + (0 - 0)\mathbf{j} + (2(50) - 0)\mathbf{k} = -50\mathbf{i} + 100\mathbf{k}\) N·m.

\(|\mathbf{M}| = \sqrt{50^2 + 100^2} = 111.8\) N·m.
</details>

**Check yourself 1.3.** A distributed load on a 6 m beam increases linearly from 2 kN/m at the left end to 5 kN/m at the right end. Find the resultant and its distance from the left end.

<details class="check" markdown="1">
<summary>Show answer</summary>

Split it into a rectangle (2 kN/m over 6 m) and a triangle (0 to 3 kN/m over 6 m).

Rectangle: \(12\) kN at 3 m. Triangle: \(\tfrac12(3)(6) = 9\) kN at \(\tfrac23(6) = 4\) m.

\(R = 21\) kN, at \(\bar{x} = \dfrac{12(3) + 9(4)}{21} = 3.43\) m from the left end.
</details>

## Key points of Part 1

- Resolve every force into components; add components to get the resultant. Check the **quadrant**.
- In 3D, \(\mathbf{F} = F\mathbf{u}\), with **u** the unit vector from the coordinates of two points.
- \(M = Fd\) with *d* **perpendicular** to the line of action; in 2D, \(M_O = xF_y - yF_x\) (+ is counterclockwise).
- Varignon: the moment of a force = the sum of the moments of its components. Often the fastest route.
- A **couple** has the same moment \(Fd\) about every point and no net force.
- Moving a force requires adding a couple equal to its moment about the new point.
- Distributed load resultant = **area** of the load diagram, acting at its **centroid**: L/2 for uniform, 2L/3 from the zero end for triangular.
