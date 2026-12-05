---
{"slug": "mathematics-statistics-3-integrals", "domain": "MTH", "part": 3,
 "title": "Integral Calculus and Differential Equations",
 "summary": "Integrals and areas, average values, centroids, volumes of revolution, the trapezoidal and Simpson's rules, and first- and second-order differential equations.",
 "sort_order": 1, "reading_minutes": 25,
 "videos": [
            {"title": "FE review: integrals", "url": "https://www.youtube.com/watch?v=6FP8XegxgBc", "minutes": 11},
            {"title": "FE problem: separable differential equation", "url": "https://www.youtube.com/watch?v=VyipD_xGSDs", "minutes": 7}],
 "quiz": {"name": "Mathematics and Statistics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mathematics and statistics, about 3 minutes each"}}
---
Integration adds up small pieces: area under a curve, volume, the centroid of a shape, or the total flow through a river section. Differential equations then describe how things change over time, from decay of a pollutant to vibration of a structure.

## 3.1 Antiderivatives

Integration reverses differentiation. A short table (the Handbook has a longer one under *Integral Calculus*):

| \(f(x)\) | \(\int f(x)\,dx\) |
|---|---|
| \(x^n\) (\(n \neq -1\)) | \(x^{n+1}/(n + 1) + C\) |
| \(1/x\) | \(\ln\lvert x\rvert + C\) |
| \(e^{ax}\) | \(e^{ax}/a + C\) |
| \(\sin ax\) | \(-\cos(ax)/a + C\) |
| \(\cos ax\) | \(\sin(ax)/a + C\) |
| \(\ln x\) | \(x\ln x - x + C\) |

A **definite integral** has limits and gives a number: \(\int_a^b f(x)\,dx = F(b) - F(a)\).

**Two techniques worth knowing:**

* **Substitution:** let \(u\) be an inner function whose derivative also appears. For \(\int_0^2 2x(x^2 + 1)^3\,dx\), let \(u = x^2 + 1\), \(du = 2x\,dx\). The limits become 1 and 5: \(\int_1^5 u^3\,du = (5^4 - 1)/4 = 156\).
* **By parts:** \(\int u\,dv = uv - \int v\,du\). For \(\int x e^x dx\), take \(u = x\) and \(dv = e^x dx\): the result is \(xe^x - e^x + C = (x - 1)e^x + C\).

<div class="watch" markdown="1">
**Calculator check:** both the TI-36X Pro and Casio fx-991EX evaluate definite integrals numerically. For a definite integral on the exam, it is often faster to integrate numerically than by hand. Use radians for any trig.
</div>

## 3.2 Areas

The area between two curves from \(x = a\) to \(x = b\) is the integral of the top curve minus the bottom one:

\[A = \int_a^b \left[y_{top}(x) - y_{bottom}(x)\right] dx\]

Find the limits by setting the curves equal.

![Area between two curves](/static/figures/mth/les-area-between.svg)

> **Example 3.1.** Find the area enclosed by \(y = 4 - x^2\) and \(y = x + 2\).
>
> Intersections: \(4 - x^2 = x + 2\), so \(x^2 + x - 2 = 0\) and \(x = -2\) or \(x = 1\). The parabola is on top between them.
>
> \[A = \int_{-2}^{1}\left(2 - x - x^2\right)dx = \left[2x - \frac{x^2}{2} - \frac{x^3}{3}\right]_{-2}^{1} = 1.167 - (-3.333) = 4.5\]

The **average value** of \(f\) over \([a, b]\) is \(\bar f = \dfrac{1}{b - a}\int_a^b f(x)\,dx\). For example, \(f(x) = 3x^2\) on \([0, 2]\) averages \(\tfrac{1}{2}(8) = 4\).

## 3.3 Centroids

The centroid of an area is its balance point:

\[\bar x = \frac{\int x\,dA}{A} \qquad \bar y = \frac{\int y_c\,dA}{A}\]

For a region under a curve \(y = f(x)\), use vertical strips: \(dA = y\,dx\), and each strip's own centroid is at height \(y_c = y/2\).

> **Example 3.2.** Find the centroid of the area under \(y = x^2\) from \(x = 0\) to \(x = 2\).
>
> \(A = \int_0^2 x^2 dx = 8/3\).
>
> \(\bar x = \dfrac{1}{A}\int_0^2 x \cdot x^2 dx = \dfrac{4}{8/3} = 1.5\).
>
> \(\bar y = \dfrac{1}{A}\int_0^2 \dfrac{x^2}{2}\,x^2\,dx = \dfrac{1}{A}\cdot\dfrac{1}{2}\cdot\dfrac{32}{5} = \dfrac{3.2}{8/3} = 1.2\).

The Handbook's statics tables give centroids of standard shapes (triangle at one-third of the height, semicircle at \(4r/3\pi\)). Integrate only for shapes that aren't in the table.

## 3.4 Volumes of revolution

Rotating a region about the x-axis sweeps out a solid. Slice it into **disks** of radius \(y\):

\[V = \pi\int_a^b y^2\,dx \qquad \text{(washers: } V = \pi\int_a^b \left(y_{outer}^2 - y_{inner}^2\right)dx\text{)}\]

> **Example 3.3.** The region under \(y = \sqrt{x}\) from 0 to 4 is rotated about the x-axis. Find the volume.
>
> \(V = \pi\int_0^4 x\,dx = \pi(16/2) = 8\pi = 25.1\) cubic units.

**Check yourself 3.1.** Evaluate \(\int_0^1 x e^x\,dx\).

<details class="check" markdown="1">
<summary>Show answer</summary>

Using \((x - 1)e^x\) from above: \((1 - 1)e - (0 - 1)e^0 = 0 + 1 = 1\).
</details>

## 3.5 Numerical integration

Field data, such as depths across a river or areas along a highway cut, come as values at equal spacing \(h\), not as a formula. Two rules integrate them:

**Trapezoidal rule** (any number of intervals):

\[\int y\,dx \approx h\left[\frac{y_0}{2} + y_1 + y_2 + \dots + y_{n-1} + \frac{y_n}{2}\right]\]

**Simpson's 1/3 rule** (an **even** number of intervals), which fits parabolas through the points and is usually more accurate:

\[\int y\,dx \approx \frac{h}{3}\left[y_0 + 4(y_1 + y_3 + \dots) + 2(y_2 + y_4 + \dots) + y_n\right]\]

![River cross-section with depth soundings](/static/figures/mth/les-simpson.svg)

> **Example 3.4.** Depths across a river, taken every 5 m, are 0, 1.8, 2.6, 3.1, 2.4, 1.2, and 0 m. Estimate the cross-sectional area.
>
> Trapezoidal: \(5\left[0 + 1.8 + 2.6 + 3.1 + 2.4 + 1.2 + 0\right] = 5(11.1) = 55.5\ \text{m}^2\).
>
> Simpson's (6 intervals, even): \(\tfrac{5}{3}\left[0 + 4(1.8 + 3.1 + 1.2) + 2(2.6 + 2.4) + 0\right] = \tfrac{5}{3}(34.4) = 57.3\ \text{m}^2\).
>
> The trapezoidal rule cuts corners on a curved bed, so it usually comes out slightly lower here.

**Check yourself 3.2.** Estimate \(\int_0^2 e^x\,dx\) with Simpson's rule using two intervals (\(h = 1\)). The exact value is \(e^2 - 1 = 6.389\).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\tfrac{1}{3}\left[e^0 + 4e^1 + e^2\right] = \tfrac{1}{3}(1 + 10.873 + 7.389) = 6.421\), within 0.5%. The trapezoidal rule with the same two intervals gives 6.913, an 8% error.
</details>

## 3.6 First-order differential equations

**Separable** equations can be written as \(g(y)\,dy = f(x)\,dx\) and integrated on each side. The most important one in engineering is first-order decay or growth:

\[\frac{dC}{dt} = -kC \quad\Rightarrow\quad C = C_0 e^{-kt}\]

It describes pollutant decay, BOD exertion, radioactive decay, and cooling. The **half-life** is \(t_{1/2} = \ln 2/k\). With \(+k\), the same equation gives exponential growth, with doubling time \(\ln 2/k\).

> **Example 3.5.** A pollutant decays with \(k = 0.3\ \text{day}^{-1}\) from 100 mg/L. Find the concentration after 5 days and the half-life.
>
> \(C = 100e^{-0.3(5)} = 100e^{-1.5} = 22.3\ \text{mg/L}\). \(t_{1/2} = 0.693/0.3 = 2.31\ \text{days}\).

**Linear** first-order equations \(y' + ay = b\) (constants \(a\), \(b\)) approach a steady value \(b/a\) exponentially:

\[y = \frac{b}{a} + \left(y_0 - \frac{b}{a}\right)e^{-at}\]

For \(y' + 2y = 4\) with \(y(0) = 0\): \(y = 2(1 - e^{-2t})\), so \(y(1) = 1.73\) on the way to 2. The same form describes a mixing tank approaching its inflow concentration.

**Check yourself 3.3.** A population grows continuously at 2% per year. How long does it take to double?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(t = \ln 2/0.02 = 34.7\) years.
</details>

## 3.7 Second-order linear equations

For \(y'' + ay' + by = 0\) with constant coefficients, try \(y = e^{rt}\). This gives the **characteristic equation** \(r^2 + ar + b = 0\), and its roots set the form of the solution:

| Roots | Behavior | Solution |
|---|---|---|
| Real and distinct, \(r_1, r_2\) | Overdamped | \(y = C_1e^{r_1t} + C_2e^{r_2t}\) |
| Real and repeated, \(r\) | Critically damped | \(y = (C_1 + C_2t)e^{rt}\) |
| Complex, \(\alpha \pm \beta i\) | Underdamped (oscillates) | \(y = e^{\alpha t}(C_1\cos\beta t + C_2\sin\beta t)\) |

> **Example 3.6.** Classify each equation.
>
> \(y'' + 5y' + 6y = 0\): \(r^2 + 5r + 6 = 0\) gives \(r = -2, -3\). **Overdamped.**
>
> \(y'' + 4y' + 4y = 0\): \(r = -2\) (repeated). **Critically damped.**
>
> \(y'' + 4y' + 13y = 0\): \(r = -2 \pm 3i\). **Underdamped**, oscillating at \(\beta = 3\) rad/s while decaying as \(e^{-2t}\).

These are the free-vibration equations you'll meet in Dynamics. The Handbook also has a short table of **Laplace transforms**, which turn such equations into algebra. FE questions on them are rare and usually just ask you to look up a transform pair.

## Key points of Part 3

* \(\int_a^b f\,dx = F(b) - F(a)\). Area between curves: top minus bottom, limits where the curves cross.
* Average value \(= \frac{1}{b - a}\int f\,dx\). Centroid \(\bar x = \int x\,dA/A\).
* Disk volume \(= \pi\int y^2\,dx\).
* Trapezoidal rule for any data; Simpson's 1/3 rule needs an even number of intervals and is usually more accurate.
* \(dC/dt = -kC\) gives \(C_0e^{-kt}\), with half-life \(\ln 2/k\).
* Second order: the roots of \(r^2 + ar + b = 0\) decide overdamped, critically damped, or underdamped.
