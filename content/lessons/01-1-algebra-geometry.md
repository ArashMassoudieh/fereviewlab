---
{"slug": "mathematics-statistics-1-geometry", "domain": "MTH", "part": 1,
 "title": "Algebra, Trigonometry, and Analytic Geometry",
 "summary": "The six-part Mathematics and Statistics module: algebra and geometry, calculus, differential equations, linear algebra, probability, and regression. Part 1 covers the quadratic formula, logarithms, triangle trigonometry, lines, conic sections, and the areas and volumes used in every other subject.",
 "sort_order": 1, "reading_minutes": 20,
 "videos": [
            {"title": "FE practice: straight-line analytic geometry (10 problems)", "url": "https://www.youtube.com/watch?v=VXe9MKN9v58", "minutes": 21},
            {"title": "FE math review session (whole module, optional)", "url": "https://www.youtube.com/watch?v=hnXVcDEmUbs", "minutes": 103}],
 "quiz": {"name": "Mathematics and Statistics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mathematics and statistics, about 3 minutes each"}}
---
Mathematics and Statistics is worth about **8–12 questions** on the FE Civil exam. It is also the toolkit for every other subject: you'll use these skills in structures, hydraulics, surveying, and economics, so time spent here pays off across the whole exam.

This module has **six parts**, each about 20–25 minutes, followed by a 25-question quiz:

1. **Algebra, trigonometry, and analytic geometry** (this part)
2. Differential calculus
3. Integral calculus and differential equations
4. Vectors and linear algebra
5. Descriptive statistics and probability
6. Distributions, confidence intervals, and regression

> **How to study.** Keep the *FE Reference Handbook* open to its **Mathematics** and **Probability and Statistics** chapters, and find every formula as you go. On exam day you'll search that PDF, so practice finding things in it now. Bring an NCEES-approved calculator (the TI-36X Pro and Casio fx-991EX are popular) and learn its equation solver, numerical derivative, and numerical integral. Many questions in this subject can be checked in seconds that way. Try each **Check yourself** problem before opening the answer.

## 1.1 Quadratic equations

For \(ax^2 + bx + c = 0\):

\[x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}\]

The **discriminant** \(b^2 - 4ac\) tells you what kind of roots to expect: two real roots if it is positive, one repeated root if it is zero, and a complex pair if it is negative.

> **Example 1.1.** Solve \(2x^2 - 5x - 3 = 0\).
>
> \(b^2 - 4ac = 25 + 24 = 49\), so \(x = (5 \pm 7)/4\): \(x = 3\) or \(x = -0.5\).
>
> Check: \(2(9) - 15 - 3 = 0\). Plugging a root back in takes five seconds and catches sign slips.

## 1.2 Logarithms and exponentials

\(\log\) means base 10 and \(\ln\) means base \(e\) (2.71828…). The rules you need:

| Rule | Example |
|---|---|
| \(\log(ab) = \log a + \log b\) | \(\log 2000 = \log 2 + \log 1000 = 3.301\) |
| \(\log(a/b) = \log a - \log b\) | \(\log 500 = \log 1000 - \log 2 = 2.699\) |
| \(\log(a^n) = n\log a\) | \(\log 2^{10} = 10\log 2 = 3.010\) |
| Change of base: \(\log_b x = \ln x / \ln b\) | \(\log_3 50 = \ln 50/\ln 3 = 3.56\) |
| \(e^{\ln x} = x\) and \(\ln(e^x) = x\) | Solve \(e^{2t} = 5\): \(t = \ln 5/2 = 0.805\) |

To solve for an unknown exponent, isolate the exponential and take the log of both sides.

> **Example 1.2.** A concentration decays as \(C = 500e^{-0.2t}\). When does it reach 100?
>
> \(e^{-0.2t} = 100/500 = 0.2\), so \(-0.2t = \ln 0.2\) and \(t = \ln 5/0.2 = 8.05\).

<div class="watch" markdown="1">
**Watch out:** \(\ln 2000 = 7.60\) but \(\log 2000 = 3.30\). Using the wrong log button is one of the most common ways to pick a wrong answer choice that looks perfectly reasonable.
</div>

## 1.3 Trigonometry

**Right triangles** (hypotenuse \(h\), angle \(\theta\)):

\[\sin\theta = \frac{\text{opposite}}{h} \qquad \cos\theta = \frac{\text{adjacent}}{h} \qquad \tan\theta = \frac{\text{opposite}}{\text{adjacent}}\]

Useful identities: \(\sin^2\theta + \cos^2\theta = 1\), \(\sin 2\theta = 2\sin\theta\cos\theta\), and \(\cos 2\theta = \cos^2\theta - \sin^2\theta\).

**Radians.** \(\pi\) radians = 180°. Arc length and sector area need radians: \(s = r\theta\) and \(A = \tfrac{1}{2}r^2\theta\). Calculus formulas (the derivative of \(\sin x\) is \(\cos x\)) are also true only in radians. **Check your calculator's angle mode** before every trig question.

**Oblique triangles.** For any triangle with side \(a\) opposite angle \(A\), and so on:

![Oblique triangle](/static/figures/mth/les-triangle-laws.svg)

\[\text{Law of sines:} \quad \frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}\]

\[\text{Law of cosines:} \quad c^2 = a^2 + b^2 - 2ab\cos C\]

Use the law of cosines when you know two sides and the angle between them (or all three sides). Use the law of sines when you know a side and its opposite angle.

> **Example 1.3.** Two sides of a triangular lot are 8 m and 11 m, with a 40° angle between them. Find the third side and the angle opposite the 8-m side.
>
> \(c^2 = 8^2 + 11^2 - 2(8)(11)\cos 40° = 50.2\), so \(c = 7.08\ \text{m}\).
>
> Law of sines: \(\sin A = 8\sin 40°/7.08 = 0.726\), so \(A = 46.5°\). The third angle is \(180° - 40° - 46.5° = 93.5°\).
>
> \(\sin^{-1}\) returns only angles up to 90°. Here the 8-m side isn't the longest, so its angle must be acute and 46.5° is correct. When the unknown angle could be obtuse, find the angle opposite the shortest side first.

**Check yourself 1.1.** A survey instrument 50 m from the base of a tower measures an angle of elevation to its top. The tower is 30 m tall (ignore instrument height). What is the angle?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\theta = \tan^{-1}(30/50) = 31.0°\).
</details>

## 1.4 Straight lines

* **Slope** between two points: \(m = (y_2 - y_1)/(x_2 - x_1)\).
* **Point-slope form:** \(y - y_1 = m(x - x_1)\). **Slope-intercept form:** \(y = mx + b\).
* **Parallel** lines have equal slopes. **Perpendicular** lines have slopes that are negative reciprocals: \(m_1 m_2 = -1\).
* **Distance:** \(d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}\). **Midpoint:** \(\left(\tfrac{x_1 + x_2}{2}, \tfrac{y_1 + y_2}{2}\right)\).
* Distance from a point \((x_0, y_0)\) to the line \(Ax + By + C = 0\): \(d = |Ax_0 + By_0 + C|/\sqrt{A^2 + B^2}\).

> **Example 1.4.** A line passes through (2, 3) and (6, 11). Find its equation, the distance between the points, the midpoint, and the line perpendicular to it through (6, 11).
>
> \(m = (11 - 3)/(6 - 2) = 2\), so \(y - 3 = 2(x - 2)\), or \(y = 2x - 1\).
>
> \(d = \sqrt{4^2 + 8^2} = 8.94\). Midpoint: (4, 7).
>
> Perpendicular slope \(= -1/2\): \(y - 11 = -\tfrac{1}{2}(x - 6)\), or \(y = -0.5x + 14\).

**Check yourself 1.2.** What is the slope of a line perpendicular to \(3x - 4y = 12\)?

<details class="check" markdown="1">
<summary>Show answer</summary>

Rewrite as \(y = 0.75x - 3\): slope 3/4. The perpendicular slope is **−4/3**.
</details>

## 1.5 Conic sections

![The four conic sections](/static/figures/mth/les-conics.svg)

| Conic | Standard form (center or vertex at \((h, k)\)) |
|---|---|
| Circle | \((x - h)^2 + (y - k)^2 = r^2\) |
| Parabola | \((x - h)^2 = 4p(y - k)\): opens up for \(p > 0\); focus at distance \(p\) from the vertex |
| Ellipse | \((x - h)^2/a^2 + (y - k)^2/b^2 = 1\) |
| Hyperbola | \((x - h)^2/a^2 - (y - k)^2/b^2 = 1\) |

**Identifying a conic** from the general form \(Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0\), use the discriminant \(B^2 - 4AC\):

* Negative: an **ellipse** (a **circle** if \(A = C\) and \(B = 0\)).
* Zero: a **parabola**.
* Positive: a **hyperbola**.

To find the center and size, **complete the square** in \(x\) and in \(y\).

> **Example 1.5.** Find the center and radius of \(x^2 + y^2 - 6x + 8y - 11 = 0\).
>
> Group and complete the squares: \((x^2 - 6x + 9) + (y^2 + 8y + 16) = 11 + 9 + 16\).
>
> \((x - 3)^2 + (y + 4)^2 = 36\): center **(3, −4)**, radius **6**.
>
> Watch the signs: \((y + 4)\) means \(k = -4\).

> **Example 1.6.** Identify \(4x^2 + 9y^2 - 16x + 18y - 11 = 0\).
>
> \(B^2 - 4AC = 0 - 4(4)(9) < 0\) and \(A \neq C\): an ellipse. Completing the squares gives \(4(x - 2)^2 + 9(y + 1)^2 = 36\), or \((x - 2)^2/9 + (y + 1)^2/4 = 1\): center (2, −1), with semi-axes \(a = 3\) and \(b = 2\).

## 1.6 Areas and volumes

The Handbook lists these under *Mensuration*. The ones that come up most:

| Shape | Area or volume |
|---|---|
| Circle sector (angle \(\theta\) in radians) | \(A = \tfrac{1}{2}r^2\theta\), arc \(s = r\theta\) |
| Trapezoid (parallel sides \(a\), \(b\), height \(h\)) | \(A = \tfrac{1}{2}(a + b)h\) |
| Ellipse | \(A = \pi ab\) |
| Parabolic segment (base \(b\), height \(h\)) | \(A = \tfrac{2}{3}bh\) |
| Cylinder | \(V = \pi r^2 h\) |
| Cone or pyramid | \(V = \tfrac{1}{3}(\text{base area})h\) |
| Sphere | \(V = \tfrac{4}{3}\pi r^3\), surface \(A = 4\pi r^2\) |

> **Example 1.7.** Find (a) the area of a 60° sector of radius 5 m, (b) the volume of a cone 3 m in diameter and 4 m tall, and (c) the area of a trapezoidal channel with a 3-m bottom, 1.5-m depth, and 2H:1V side slopes.
>
> (a) \(\theta = \pi/3\): \(A = \tfrac{1}{2}(25)(\pi/3) = 13.1\ \text{m}^2\).
>
> (b) \(V = \tfrac{1}{3}\pi(1.5)^2(4) = 9.42\ \text{m}^3\).
>
> (c) Top width \(= 3 + 2(2)(1.5) = 9\ \text{m}\), so \(A = \tfrac{1}{2}(3 + 9)(1.5) = 9.0\ \text{m}^2\).

**Check yourself 1.3.** A curve on a highway has a radius of 12 m and turns through 75°. What is its arc length?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(s = r\theta = 12(75° \times \pi/180°) = 12(1.309) = 15.7\ \text{m}\). Using 75 instead of 1.309 is the classic slip.
</details>

## Key points of Part 1

* Quadratic formula, and check your roots by substitution.
* \(\log\) is base 10, \(\ln\) is base \(e\). Isolate an exponential, then take logs.
* Law of cosines for two sides and the included angle; law of sines for a side and its opposite angle. Arc length and sector area need radians.
* Perpendicular slopes multiply to −1.
* Complete the square to find a conic's center. \(B^2 - 4AC\) negative: ellipse; zero: parabola; positive: hyperbola.
