---
{"slug": "mathematics-statistics-6-regression", "domain": "MTH", "part": 6,
 "title": "Distributions, Confidence Intervals, and Regression",
 "summary": "The normal distribution and unit normal table, the central limit theorem, confidence intervals with z and t, hypothesis-test basics, and least-squares regression with r, R², and curve fitting. Ends with an equation summary and exam strategy.",
 "sort_order": 1, "reading_minutes": 25,
 "videos": [
            {"title": "FE problem: normal distribution probability", "url": "https://www.youtube.com/watch?v=fZoIpPukGOc", "minutes": 3},
            {"title": "FE problem: least-squares regression", "url": "https://www.youtube.com/watch?v=81T7g-ktSFo", "minutes": 6}],
 "quiz": {"name": "Mathematics and Statistics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mathematics and statistics, about 3 minutes each"}}
---
Part 5 described data. This part makes inferences from it: how likely a result is, how precisely a sample pins down a mean, and how to fit a line through scattered points. Keep the Handbook's **unit normal distribution** and **Student's t** tables open as you read.

## 6.1 The normal distribution

Many measured quantities (concrete strengths, survey errors, steel yield stresses) follow the bell-shaped **normal distribution**, described completely by its mean \(\mu\) and standard deviation \(\sigma\). To find probabilities, convert to the **standard normal variable** \(z\), which has mean 0 and standard deviation 1:

\[z = \frac{x - \mu}{\sigma}\]

Then read the probability from the unit normal table. In the Handbook, \(F(z)\) is the area to the **left** of \(z\), \(R(z) = 1 - F(z)\) is the area to the right, and the table also lists the central area \(W(z)\) between \(-z\) and \(+z\). For negative \(z\), use symmetry: \(F(-z) = R(z) = 1 - F(z)\).

![Normal distribution](/static/figures/mth/les-normal-curve.svg)

> **Example 6.1.** A concrete mix has a mean strength of 35 MPa with a standard deviation of 3.5 MPa. What fraction of cylinders will test below 30 MPa?
>
> \(z = (30 - 35)/3.5 = -1.43\).
>
> From the table, \(F(1.43) = 0.9236\), so \(F(-1.43) = 1 - 0.9236 = 0.0764\). About **7.6%** of cylinders will fall below 30 MPa.

Working backward from a probability is just as common: find \(z\) from the table, then \(x = \mu + z\sigma\).

> **Example 6.2.** For the same mix (\(\sigma = 3.5\) MPa), what mean strength is needed so that only 10% of tests fall below a specified 28 MPa?
>
> The \(z\) with 10% to its left is \(-1.282\). So \(28 = \mu - 1.282(3.5)\), giving \(\mu = 32.5\ \text{MPa}\).
>
> This is the idea behind the "required average strength" in concrete mix design: aim above the specified strength by a multiple of the standard deviation.

**The 68–95–99.7 rule.** About 68% of values lie within \(\pm 1\sigma\) of the mean, 95% within \(\pm 2\sigma\), and 99.7% within \(\pm 3\sigma\). Useful for quick estimates and for spotting wrong answer choices.

![The 68–95–99.7 rule](/static/figures/mth/les-normal-rule.svg)

Critical values worth memorizing:

| Confidence (two-sided) | 90% | 95% | 99% |
|---|---|---|---|
| \(z_{\alpha/2}\) | 1.645 | 1.960 | 2.576 |

For a **one-sided** 95% bound, the critical value is 1.645 (all 5% in one tail).

**Check yourself 6.1.** For the mix in Example 6.1, what fraction of cylinders will exceed 40 MPa?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(z = (40 - 35)/3.5 = +1.43\), so \(R(1.43) = 1 - 0.9236 = 0.0764\), or about 7.6%. It matches Example 6.1 by symmetry, because 40 is as far above the mean as 30 is below.
</details>

## 6.2 Sampling and the central limit theorem

The mean of a sample is itself a random variable. The **central limit theorem** says that for samples of size \(n\), the sample mean \(\bar x\) is approximately normal (for \(n \gtrsim 30\), or for any \(n\) if the population is normal), with mean \(\mu\) and **standard error**

\[\sigma_{\bar x} = \frac{\sigma}{\sqrt n}\]

Averages vary less than individual values: averaging 4 cylinders halves the spread (\(3.5/\sqrt 4 = 1.75\ \text{MPa}\)). To halve the standard error again, you need four times as many samples.

## 6.3 Confidence intervals for a mean

A confidence interval gives a range likely to contain the true mean:

\[\text{σ known:}\quad \bar x \pm z_{\alpha/2}\frac{\sigma}{\sqrt n} \qquad\qquad \text{σ unknown (use s):}\quad \bar x \pm t_{\alpha/2,\,n-1}\frac{s}{\sqrt n}\]

The \(t\) distribution is wider than the normal for small samples, reflecting the extra uncertainty of estimating \(\sigma\) from the data. It approaches the normal as \(n\) grows. Selected values of \(t_{0.025}\) (for 95% two-sided intervals):

| Degrees of freedom, \(n - 1\) | 5 | 7 | 9 | 10 | 20 | 24 | ∞ |
|---|---|---|---|---|---|---|---|
| \(t_{0.025}\) | 2.571 | 2.365 | 2.262 | 2.228 | 2.086 | 2.064 | 1.960 |

> **Example 6.3 (σ known).** Thirty-six dissolved-oxygen readings average 4.2 mg/L. The method's standard deviation is known to be 0.9 mg/L. Find the 95% confidence interval for the mean.
>
> Standard error: \(0.9/\sqrt{36} = 0.15\ \text{mg/L}\). Half-width: \(1.96(0.15) = 0.294\).
>
> Interval: \(4.2 \pm 0.29\), or **3.91 to 4.49 mg/L**.

> **Example 6.4 (σ unknown).** Eight cylinders average 33.6 MPa with a sample standard deviation of 2.4 MPa. Find the 95% confidence interval for the mean strength.
>
> Degrees of freedom: \(8 - 1 = 7\), so \(t_{0.025,7} = 2.365\).
>
> Half-width: \(2.365(2.4)/\sqrt 8 = 2.01\ \text{MPa}\). Interval: **31.6 to 35.6 MPa**.

<div class="watch" markdown="1">
**Watch out:** three classic slips are (1) using \(z = 1.96\) when \(\sigma\) is unknown and \(n\) is small, (2) reading the t table with \(n\) instead of \(n - 1\) degrees of freedom, and (3) dividing by \(n\) instead of \(\sqrt n\). Each one produces a plausible-looking wrong choice.
</div>

**Check yourself 6.2.** A sample of 25 measurements has \(\bar x = 50\) and \(s = 10\). Find the 95% confidence interval for the mean.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(t_{0.025,24} = 2.064\), and \(s/\sqrt n = 10/5 = 2\). Half-width \(= 2.064(2) = 4.13\), so the interval is **45.9 to 54.1**.
</details>

## 6.4 Hypothesis testing (the essentials)

A hypothesis test asks whether the data are strong enough to reject a default claim.

* **Null hypothesis** \(H_0\): the status quo (e.g., \(\mu \le 30\) MPa). **Alternative** \(H_1\): what you hope to show (\(\mu > 30\)).
* **Test statistic:** \(z = \dfrac{\bar x - \mu_0}{\sigma/\sqrt n}\), or \(t\) with \(s\) and \(n - 1\) degrees of freedom.
* **Significance level** \(\alpha\) (often 0.05): reject \(H_0\) if the statistic is beyond the critical value. A **one-tailed** test puts all of \(\alpha\) in one tail; a **two-tailed** test ("is the mean different from…?") splits it.
* **Type I error:** rejecting a true \(H_0\) (probability \(\alpha\)). **Type II error:** failing to reject a false \(H_0\).
* **p-value:** the probability, if \(H_0\) were true, of a result at least as extreme as the one observed. Reject \(H_0\) if \(p < \alpha\).

> **Example 6.5.** Using the eight cylinders of Example 6.4, test at \(\alpha = 0.05\) whether the mean strength exceeds 30 MPa.
>
> \(t = (33.6 - 30)/(2.4/\sqrt 8) = 4.24\). One-tailed critical value: \(t_{0.05,7} = 1.895\).
>
> \(4.24 > 1.895\), so reject \(H_0\): the mean strength exceeds 30 MPa.

## 6.5 Least-squares linear regression

To fit a straight line \(\hat y = a + bx\) through \(n\) data points, least squares minimizes the sum of squared vertical distances (the **residuals** \(e_i = y_i - \hat y_i\)). With \(S_{xx} = \sum x_i^2 - (\sum x_i)^2/n\), \(S_{xy} = \sum x_iy_i - (\sum x_i)(\sum y_i)/n\), and \(S_{yy}\) defined like \(S_{xx}\):

\[b = \frac{S_{xy}}{S_{xx}} \qquad a = \bar y - b\bar x \qquad r = \frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}\]

The **correlation coefficient** \(r\) runs from −1 to +1; values near ±1 mean a strong linear relationship. The **coefficient of determination** \(R^2 = r^2\) is the fraction of the variation in \(y\) explained by the line.

![Linear regression](/static/figures/mth/les-regression-scatter.svg)

> **Example 6.6.** A beam load test gives the deflections below. Fit a line and predict the deflection at 35 kN.
>
> | Load x (kN) | 10 | 20 | 30 | 40 | 50 |
> |---|---|---|---|---|---|
> | Deflection y (mm) | 1.2 | 2.3 | 3.5 | 4.4 | 5.8 |
>
> Sums: \(\sum x = 150\), \(\sum y = 17.2\), \(\sum x^2 = 5{,}500\), \(\sum xy = 629\), \(\sum y^2 = 71.98\).
>
> \(S_{xx} = 5500 - 150^2/5 = 1{,}000\). \(S_{xy} = 629 - (150)(17.2)/5 = 113\). \(S_{yy} = 71.98 - 17.2^2/5 = 12.81\).
>
> \(b = 113/1000 = 0.113\ \text{mm/kN}\) and \(a = 3.44 - 0.113(30) = 0.05\ \text{mm}\), so \(\hat y = 0.05 + 0.113x\).
>
> \(r = 113/\sqrt{(1000)(12.81)} = 0.998\) and \(R^2 = 0.997\).
>
> At 35 kN: \(\hat y = 0.05 + 0.113(35) = 4.01\ \text{mm}\).

Residuals should scatter randomly around zero. Here they are 0.02, −0.01, 0.06, −0.17, and 0.10 mm, with no pattern. A curved pattern in the residuals means a straight line is the wrong model.

On the exam, enter the data in the calculator's two-variable statistics mode and read \(a\), \(b\), and \(r\) directly. Do it by hand only to check.

## 6.6 Curve fitting by transformation

Some relationships become straight lines after taking logarithms. Fit the transformed data with linear regression, then transform back.

| Model | Transform | Straight line |
|---|---|---|
| Exponential \(y = ae^{bx}\) | \(\ln y\) vs. \(x\) | \(\ln y = \ln a + bx\) |
| Power \(y = ax^b\) | \(\ln y\) vs. \(\ln x\) | \(\ln y = \ln a + b\ln x\) |

> **Example 6.7.** A pollutant's concentration falls from 100 mg/L at \(t = 0\) to 60 mg/L at \(t = 5\) days. Assuming exponential decay, predict the concentration at 10 days.
>
> \(b = \ln(60/100)/5 = -0.1022\ \text{per day}\), so \(C = 100e^{-0.1022t}\).
>
> At 10 days: \(C = 100e^{-1.022} = 36.0\ \text{mg/L}\). The half-life is \(\ln 2/0.1022 = 6.8\) days.

For a power law through (1, 3) and (4, 24): \(b = \ln(24/3)/\ln(4/1) = 1.5\) and \(a = 3\), so \(y = 3x^{1.5}\).

**Check yourself 6.3.** A regression gives \(r = -0.90\). What does that tell you, and what fraction of the variation in y does the line explain?

<details class="check" markdown="1">
<summary>Show answer</summary>

A strong **negative** linear relationship: y tends to decrease as x increases. \(R^2 = 0.81\), so the line explains **81%** of the variation.
</details>

## Key points of Part 6

* \(z = (x - \mu)/\sigma\). Handbook: \(F(z)\) is the left-tail area; use symmetry for negative \(z\).
* 68–95–99.7. Two-sided critical z: 1.645 (90%), 1.96 (95%), 2.576 (99%).
* Standard error \(\sigma/\sqrt n\). Use \(t\) with \(n - 1\) degrees of freedom when \(\sigma\) is unknown.
* Reject \(H_0\) when the statistic passes the critical value (or \(p < \alpha\)).
* Regression: \(b = S_{xy}/S_{xx}\), \(a = \bar y - b\bar x\), \(R^2 = r^2\). Use logs to fit exponential and power models.

## Module summary: the equations to find in the Handbook

| Topic | Equation |
|---|---|
| Quadratic roots | \(x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}\) |
| Lines and distance | \(y = mx + b\), \(m_1m_2 = -1\) if perpendicular, \(d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}\) |
| Conics | Circle \((x - h)^2 + (y - k)^2 = r^2\); parabola, ellipse, and hyperbola standard forms |
| Triangles | Law of sines \(a/\sin A = b/\sin B\); law of cosines \(c^2 = a^2 + b^2 - 2ab\cos C\) |
| Derivatives | Product, quotient, and chain rules; maximum or minimum where \(f'(x) = 0\) |
| Limits | L'Hôpital: \(\lim f/g = \lim f'/g'\) for \(0/0\) or \(\infty/\infty\) |
| Integrals | Area \(\int_a^b f\,dx\); centroid \(\bar x = \int x\,dA/A\); volume of revolution \(\int \pi y^2\,dx\) (not in the handbook; know it) |
| Numerical integration | Trapezoidal rule; Simpson's rule (even number of intervals) |
| First-order ODE | \(dy/dt = ky \Rightarrow y = y_0e^{kt}\) |
| Vectors | \(\mathbf A \cdot \mathbf B = |\mathbf A||\mathbf B|\cos\theta\); \(\mathbf A \times \mathbf B\) by determinant; \(\mathbf M = \mathbf r \times \mathbf F\) |
| Matrices | 2 × 2 inverse; Cramer's rule \(x_i = |\mathbf A_i|/|\mathbf A|\) (not in the handbook; know it) |
| Descriptive statistics | \(\bar x\), \(s = \sqrt{\sum (x_i - \bar x)^2/(n - 1)}\), \(CV = s/\bar x\) |
| Counting | \(P(n, r) = n!/(n - r)!\), \(C(n, r) = n!/[r!(n - r)!]\) |
| Distributions | Binomial \(\binom{n}{x}p^x(1 - p)^{n - x}\); Poisson \(\lambda^x e^{-\lambda}/x!\); normal \(z = (x - \mu)/\sigma\) |
| Confidence interval | \(\bar x \pm z\sigma/\sqrt n\) or \(\bar x \pm t_{n-1}s/\sqrt n\) |
| Regression | \(b = S_{xy}/S_{xx}\), \(a = \bar y - b\bar x\), \(r = S_{xy}/\sqrt{S_{xx}S_{yy}}\) |

## Exam strategy for Mathematics and Statistics

1. **Let the calculator do the work.** The approved models (TI-36X Pro, Casio fx-115/991) have numerical derivatives and integrals, a polynomial and linear-system solver, and one- and two-variable statistics with regression. Practice each of these until you can use them without thinking.
2. **Plug the answer choices in.** For roots, solutions of equations, and many calculus questions, substituting the four choices is often faster than solving.
3. **Check the mode.** Trigonometry in degrees versus radians causes many wrong answers. Calculus with trig functions needs radians.
4. **Sample or population?** Decide before you press the standard-deviation key.
5. **Use the Handbook tables.** Search the PDF for "unit normal" and "Student's t" and practice reading them, including the left-tail versus right-tail columns. (The Unit Normal Distribution table labels the variable \(x\), not \(z\): its columns are \(f(x)\), \(F(x)\), \(R(x)\), \(2R(x)\) and \(W(x)\).)
6. **Pace yourself at about 3 minutes per question.** Math questions are often quicker than average. Bank the time for longer problems in other subjects.

You've finished the module. **Take the 25-question quiz**: it takes 75 minutes, about the pace of the real exam. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
