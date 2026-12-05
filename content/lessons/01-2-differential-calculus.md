---
{"slug": "mathematics-statistics-2-derivatives", "domain": "MTH", "part": 2,
 "title": "Differential Calculus",
 "summary": "Derivative rules, tangent lines, maxima and minima, inflection points, related rates, L'Hôpital's rule, partial derivatives, curvature, and Newton's method.",
 "sort_order": 1, "reading_minutes": 20,
 "videos": [
            {"title": "FE problem: differentials", "url": "https://www.youtube.com/watch?v=8ry-zABHqU0", "minutes": 8},
            {"title": "FE problem: partial derivatives", "url": "https://www.youtube.com/watch?v=RkH8yIxb8X0", "minutes": 2}],
 "quiz": {"name": "Mathematics and Statistics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mathematics and statistics, about 3 minutes each"}}
---
A derivative is a rate of change: the slope of a curve, a velocity, the rate a tank fills. On the FE, derivatives show up as slopes, as optimization problems, and inside other subjects (shear is the derivative of moment, for example).

## 2.1 The derivative

The derivative is the limit of the slope of a secant line as the two points merge:

\[f'(x) = \frac{dy}{dx} = \lim_{\Delta x \to 0} \frac{f(x + \Delta x) - f(x)}{\Delta x}\]

You rarely use the limit itself. Instead, use the rules (all in the Handbook's *Differential Calculus* section). Here \(u\) and \(v\) are functions of \(x\), and \(c\) and \(n\) are constants:

| Function | Derivative |
|---|---|
| \(x^n\) | \(nx^{n-1}\) |
| \(cu\) | \(c\,u'\) |
| \(uv\) (product) | \(uv' + vu'\) |
| \(u/v\) (quotient) | \((vu' - uv')/v^2\) |
| \(f(u)\) (chain rule) | \(f'(u)\,u'\) |
| \(e^u\) | \(e^u u'\) |
| \(\ln u\) | \(u'/u\) |
| \(\sin u\), \(\cos u\) | \(\cos u\cdot u'\), \(-\sin u\cdot u'\) |
| \(\tan u\) | \(\sec^2 u\cdot u'\) |

> **Example 2.1.** Differentiate (a) \(y = x^2 e^{3x}\) and (b) \(y = \ln(x^2 + 1)\).
>
> (a) Product rule with the chain rule: \(y' = 2xe^{3x} + x^2(3e^{3x}) = xe^{3x}(2 + 3x)\).
>
> (b) \(y' = 2x/(x^2 + 1)\).

<div class="watch" markdown="1">
**Calculator check:** the TI-36X Pro (d/dx key) and Casio fx-991EX evaluate a derivative numerically at a point. If a question asks for a slope *at* a value, compute it numerically and compare with your algebra.
</div>

## 2.2 Tangent lines

The derivative at \(x_0\) is the slope of the tangent line there, so the tangent line is \(y - y_0 = f'(x_0)(x - x_0)\). The **normal** line is perpendicular, with slope \(-1/f'(x_0)\).

![Tangent line](/static/figures/mth/les-tangent-line.svg)

> **Example 2.2.** Find the line tangent to \(y = x^3 - 2x\) at \(x = 2\).
>
> Point: \(y(2) = 8 - 4 = 4\). Slope: \(y' = 3x^2 - 2\), so \(y'(2) = 10\).
>
> Tangent: \(y - 4 = 10(x - 2)\), or \(y = 10x - 16\).

## 2.3 Maxima, minima, and inflection points

At a smooth maximum or minimum the slope is zero. To find and classify them:

1. Solve \(f'(x) = 0\) for the **critical points**.
2. **Second-derivative test:** \(f''(x) < 0\) means a maximum (concave down), and \(f''(x) > 0\) means a minimum (concave up). If \(f'' = 0\), use the first-derivative test: check whether \(f'\) changes sign.
3. On a closed interval, also check the **endpoints**. The largest value might be there.

An **inflection point** is where the concavity changes, which is where \(f''(x) = 0\) and changes sign.

> **Example 2.3.** Find the extremes and inflection point of \(f(x) = x^3 - 6x^2 + 9x + 1\).
>
> \(f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3) = 0\), so \(x = 1\) or \(x = 3\).
>
> \(f''(x) = 6x - 12\). At \(x = 1\), \(f'' = -6\): a **local maximum**, \(f(1) = 5\). At \(x = 3\), \(f'' = 6\): a **local minimum**, \(f(3) = 1\).
>
> \(f'' = 0\) at \(x = 2\): the **inflection point** is (2, 3).

### Optimization

Most FE optimization problems follow one recipe: write the quantity to optimize, use the constraint to reduce it to one variable, differentiate, and set the derivative to zero.

![Rectangular channel of fixed area](/static/figures/mth/les-optimization.svg)

> **Example 2.4 (best hydraulic section).** A rectangular channel must have a flow area of 8 m². Which depth minimizes the wetted perimeter (and so the lining cost)?
>
> Constraint: \(b = A/y = 8/y\). Objective: \(P = b + 2y = 8/y + 2y\).
>
> \(dP/dy = -8/y^2 + 2 = 0\), so \(y^2 = 4\) and \(y = 2\ \text{m}\), with \(b = 4\ \text{m}\).
>
> \(d^2P/dy^2 = 16/y^3 > 0\), so this is a minimum. The best rectangular section is twice as wide as it is deep, which you'll meet again in Water Resources.

> **Example 2.5.** Equal squares are cut from the corners of a 30 cm × 30 cm sheet, and the sides are folded up to make an open box. What cut size gives the largest volume?
>
> \(V = x(30 - 2x)^2\). Setting \(dV/dx = (30 - 2x)^2 - 4x(30 - 2x) = (30 - 2x)(30 - 6x) = 0\) gives \(x = 5\) (the root \(x = 15\) gives zero volume).
>
> \(V = 5(20)^2 = 2{,}000\ \text{cm}^3\).

**Check yourself 2.1.** The bending moment in a simply supported beam is \(M(x) = 12x - 1.5x^2\) (kN·m, x in m). Where is the moment largest, and what is it?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(dM/dx = 12 - 3x = 0\) at \(x = 4\ \text{m}\). \(M(4) = 48 - 24 = 24\ \text{kN}\cdot\text{m}\). (\(dM/dx\) is the shear, so maximum moment occurs where the shear is zero.)
</details>

## 2.4 Related rates

When two quantities are linked by an equation and both change with time, differentiate the equation with respect to \(t\) (using the chain rule), then substitute values **after** differentiating.

> **Example 2.6.** Water flows into a conical tank (vertex down) at 2 m³/min. The radius at any level is half the depth: \(r = h/2\). How fast is the level rising when \(h = 3\ \text{m}\)?
>
> \(V = \tfrac{1}{3}\pi r^2 h = \tfrac{1}{3}\pi(h/2)^2 h = \pi h^3/12\).
>
> \(dV/dt = (\pi h^2/4)\,dh/dt\), so \(dh/dt = 2/[\pi(3)^2/4] = 0.283\ \text{m/min}\).

**Check yourself 2.2.** An oil slick spreads as a circle whose radius grows at 0.5 m/s. How fast is its area growing when the radius is 4 m?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(A = \pi r^2\), so \(dA/dt = 2\pi r\,dr/dt = 2\pi(4)(0.5) = 12.6\ \text{m}^2/\text{s}\).
</details>

## 2.5 L'Hôpital's rule

If a limit gives \(0/0\) or \(\infty/\infty\), differentiate the top and bottom separately and try again:

\[\lim_{x \to a}\frac{f(x)}{g(x)} = \lim_{x \to a}\frac{f'(x)}{g'(x)}\]

> **Example 2.7.** \(\lim_{x \to 0} \dfrac{\sin 3x}{x} = \lim_{x \to 0}\dfrac{3\cos 3x}{1} = 3\), and \(\lim_{x \to 0}\dfrac{e^x - 1}{x} = \lim_{x \to 0}\dfrac{e^x}{1} = 1\).

It is *not* the quotient rule: you differentiate numerator and denominator independently. And check first that the limit really is indeterminate.

## 2.6 Partial derivatives, curvature, and Newton's method

**Partial derivatives.** For a function of several variables, differentiate with respect to one variable while holding the others constant. For \(f(x, y) = x^2y + 3y^3\): \(\partial f/\partial x = 2xy\) and \(\partial f/\partial y = x^2 + 9y^2\).

**Curvature.** How sharply a curve bends at a point, and its radius of curvature:

\[\kappa = \frac{|y''|}{\left[1 + (y')^2\right]^{3/2}} \qquad R = \frac{1}{\kappa}\]

> **Example 2.8.** For \(y = x^2\) at \(x = 1\): \(y' = 2\) and \(y'' = 2\), so \(\kappa = 2/(1 + 4)^{3/2} = 0.179\) and \(R = 5.59\).

**Newton's method** finds a root of \(f(x) = 0\) by following tangent lines:

\[x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}\]

> **Example 2.9.** Find the root of \(f(x) = x^3 - 2x - 5\) near \(x_0 = 2\).
>
> \(f(2) = -1\) and \(f'(2) = 3(4) - 2 = 10\), so \(x_1 = 2 - (-1)/10 = 2.1\).
>
> A second step gives \(x_2 = 2.0946\), already correct to four digits. On the exam, your calculator's equation solver does the same job.

**Check yourself 2.3.** Find \(dy/dx\) for \(y = \dfrac{x}{x + 1}\).

<details class="check" markdown="1">
<summary>Show answer</summary>

Quotient rule: \(y' = \dfrac{(x + 1)(1) - x(1)}{(x + 1)^2} = \dfrac{1}{(x + 1)^2}\).
</details>

## Key points of Part 2

* Know the product, quotient, and chain rules, and the derivatives of \(e^u\), \(\ln u\), and the trig functions (in radians).
* Tangent line: \(y - y_0 = f'(x_0)(x - x_0)\).
* \(f' = 0\) for critical points; \(f'' < 0\) is a maximum and \(f'' > 0\) a minimum; inflection where \(f''\) changes sign.
* Optimization: one variable via the constraint, then differentiate.
* Related rates: differentiate first, substitute numbers second.
* L'Hôpital for \(0/0\) and \(\infty/\infty\); Newton's method \(x_{n+1} = x_n - f/f'\).
