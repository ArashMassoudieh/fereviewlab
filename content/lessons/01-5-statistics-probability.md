---
{"slug": "mathematics-statistics-5-probability", "domain": "MTH", "part": 5,
 "title": "Descriptive Statistics and Probability",
 "summary": "Mean, median, mode, standard deviation (sample and population), coefficient of variation and weighted means; probability rules, conditional probability and Bayes; permutations and combinations; binomial and Poisson distributions; expected value.",
 "sort_order": 1, "reading_minutes": 25,
 "videos": [
            {"title": "FE problem: standard deviation", "url": "https://www.youtube.com/watch?v=S-v4KvKHxq0", "minutes": 4},
            {"title": "FE Civil statistics practice problems", "url": "https://www.youtube.com/watch?v=TYc-Uz5XGI0", "minutes": 18}],
 "quiz": {"name": "Mathematics and Statistics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mathematics and statistics, about 3 minutes each"}}
---
Statistics is the largest single slice of the Mathematics and Statistics questions. The good news: most of it is a short list of formulas, nearly all in the *FE Reference Handbook*, and your calculator's statistics mode does the arithmetic. This part covers describing data and computing probabilities; Part 6 covers the normal distribution, confidence intervals, and regression.

## 5.1 Measures of central tendency

For a data set \(x_1, x_2, \dots, x_n\):

* **Mean** (arithmetic average): \(\bar x = \dfrac{1}{n}\sum x_i\).
* **Median:** the middle value once the data are sorted. With an even \(n\), average the two middle values. It resists outliers better than the mean.
* **Mode:** the most frequent value. A set can have none, one, or several.
* **Weighted mean:** \(\bar x_w = \dfrac{\sum w_i x_i}{\sum w_i}\), used when observations count unequally.

> **Example 5.1 (weighted mean).** A soil profile has 2 m of soil at 18.0 kN/m³, 3 m at 19.5 kN/m³, and 1 m at 21.0 kN/m³. Find the average unit weight.
>
> \(\bar\gamma = \dfrac{2(18.0) + 3(19.5) + 1(21.0)}{2 + 3 + 1} = \dfrac{115.5}{6} = 19.25\ \text{kN/m}^3\).
>
> The simple average of the three values (19.5) would be wrong, because the layers have different thicknesses.

## 5.2 Measures of spread

* **Range:** largest minus smallest value.
* **Variance and standard deviation.** There are two versions, and the FE expects you to pick the right one:

\[\text{Population: } \sigma = \sqrt{\frac{\sum (x_i - \mu)^2}{N}} \qquad \text{Sample: } s = \sqrt{\frac{\sum (x_i - \bar x)^2}{n - 1}}\]

Use the **sample** form (divide by \(n - 1\)) when the data are a sample used to estimate a larger population, which is almost always the case with test results. Use the population form only when the data are the whole population. The variance is the square of the standard deviation.

* **Coefficient of variation:** \(CV = s/\bar x\), the spread relative to the mean, often quoted as a percentage. It lets you compare variability between data sets with different units or magnitudes.

> **Example 5.2.** Seven concrete cylinders break at 32, 35, 29, 38, 34, 31, and 36 MPa. Find the mean, median, range, sample standard deviation, and coefficient of variation.
>
> Mean: \(\bar x = 235/7 = 33.57\ \text{MPa}\). Sorted: 29, 31, 32, **34**, 35, 36, 38, so the median is 34 MPa. Range: \(38 - 29 = 9\ \text{MPa}\).
>
> Sum of squared deviations: \(\sum (x_i - \bar x)^2 = 57.71\). Sample variance: \(57.71/6 = 9.62\ \text{MPa}^2\), so \(s = 3.10\ \text{MPa}\).
>
> \(CV = 3.10/33.57 = 0.092 = 9.2\%\).
>
> The population formula would give \(\sigma = \sqrt{57.71/7} = 2.87\ \text{MPa}\), and that value would be among the answer choices.

<div class="watch" markdown="1">
**Watch out:** on most calculators, the statistics mode shows both \(s_x\) (or \(\sigma_{n-1}\)), the sample value, and \(\sigma_x\) (or \(\sigma_n\)), the population value. Learn which key is which on *your* calculator before exam day. Read the problem for "sample" or "population"; for test data, the sample form is the default.
</div>

**Percentiles and quartiles.** The \(p\)th percentile has \(p\%\) of the data below it. The quartiles \(Q_1\), \(Q_2\) (the median), and \(Q_3\) are the 25th, 50th, and 75th percentiles, and the **interquartile range** \(Q_3 - Q_1\) is a spread measure that ignores outliers.

**Check yourself 5.1.** For the data 4, 7, 7, 9, 13, find the mean, median, mode, and sample standard deviation.

<details class="check" markdown="1">
<summary>Show answer</summary>

Mean \(= 40/5 = 8\). Median = 7. Mode = 7. Squared deviations: 16, 1, 1, 1, 25, totaling 44, so \(s = \sqrt{44/4} = 3.32\).
</details>

## 5.3 Probability rules

A probability is a number from 0 (impossible) to 1 (certain).

| Rule | Formula |
|---|---|
| Complement | \(P(\text{not } A) = 1 - P(A)\) |
| Addition ("or") | \(P(A \cup B) = P(A) + P(B) - P(A \cap B)\) |
| Mutually exclusive events | \(P(A \cap B) = 0\), so \(P(A \cup B) = P(A) + P(B)\) |
| Multiplication ("and") | \(P(A \cap B) = P(A)\,P(B \mid A)\) |
| Independent events | \(P(A \cap B) = P(A)\,P(B)\) |
| Conditional | \(P(B \mid A) = P(A \cap B)/P(A)\) |

> **Example 5.3.** On a given day, the chance of rain is 0.30 and the chance that a key piece of equipment breaks down is 0.20, independently. Find the probability of (a) both, (b) at least one, and (c) neither.
>
> (a) \(P(R \cap E) = 0.30(0.20) = 0.06\).
>
> (b) \(P(R \cup E) = 0.30 + 0.20 - 0.06 = 0.44\).
>
> (c) \(P(\text{neither}) = (1 - 0.30)(1 - 0.20) = 0.56\), which is \(1 - 0.44\), as it must be.

"At least one" problems are almost always fastest through the complement: \(P(\text{at least one}) = 1 - P(\text{none})\). That's the same logic as the flood-risk formula \(1 - (1 - 1/T)^n\) from Water Resources.

**Bayes' theorem** reverses a conditional probability:

\[P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}\]

> **Example 5.4.** A site receives 120 steel bars from supplier X (6 are defective) and 80 from supplier Y (8 are defective). A bar picked at random is defective. What is the probability it came from X?
>
> \(P(\text{defective}) = 14/200 = 0.07\).
>
> \(P(X \mid D) = \dfrac{P(D \mid X)\,P(X)}{P(D)} = \dfrac{(6/120)(120/200)}{0.07} = \dfrac{0.03}{0.07} = 0.429\).
>
> More simply: 6 of the 14 defective bars came from X, and \(6/14 = 0.429\). A table of counts often makes Bayes problems obvious.

## 5.4 Counting: permutations and combinations

* **Arrangements of n distinct items:** \(n!\)
* **Permutations** (order matters), choosing \(r\) of \(n\): \(P(n, r) = \dfrac{n!}{(n - r)!}\)
* **Combinations** (order doesn't matter): \(C(n, r) = \dbinom{n}{r} = \dfrac{n!}{r!\,(n - r)!}\)

> **Example 5.5.** An inspector must visit 3 of 10 bridge sites.
>
> In how many ways can the 3 sites be chosen? \(C(10, 3) = 120\).
>
> In how many ways can they be chosen *and* put in visiting order? \(P(10, 3) = 10 \cdot 9 \cdot 8 = 720\). That is \(3! = 6\) times as many, one for each ordering of the same three sites.

**Check yourself 5.2.** How many different pairs of test specimens can be selected from 8?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(C(8, 2) = 8 \cdot 7/2 = 28\).
</details>

## 5.5 Discrete random variables and expected value

A discrete random variable \(X\) takes values \(x_i\) with probabilities \(p_i\) that sum to 1.

\[E[X] = \mu = \sum x_i p_i \qquad \text{Var}(X) = \sigma^2 = \sum (x_i - \mu)^2 p_i = E[X^2] - \mu^2\]

> **Example 5.6.** The number of days a delivery is late, X, has the distribution shown. Find the expected delay and its standard deviation.
>
> | X (days) | 0 | 1 | 2 | 3 |
> |---|---|---|---|---|
> | P(X) | 0.50 | 0.30 | 0.15 | 0.05 |
>
> \(E[X] = 0(0.50) + 1(0.30) + 2(0.15) + 3(0.05) = 0.75\ \text{day}\).
>
> \(E[X^2] = 0 + 1(0.30) + 4(0.15) + 9(0.05) = 1.35\), so \(\sigma^2 = 1.35 - 0.75^2 = 0.7875\) and \(\sigma = 0.887\ \text{day}\).

Expected value also drives decision problems in Engineering Economics: expected cost = Σ (cost × probability).

## 5.6 The binomial distribution

Use the binomial distribution when there are \(n\) independent trials, each a "success" with the same probability \(p\). The probability of exactly \(x\) successes is

\[P(x) = \binom{n}{x} p^x (1 - p)^{n - x} \qquad \mu = np \qquad \sigma^2 = np(1 - p)\]

![Binomial distribution](/static/figures/mth/les-binomial-bars.svg)

> **Example 5.7.** Of the precast units from a plant, 5% are defective. In a random sample of 10, find the probability of (a) exactly 2 defective and (b) at least 1 defective.
>
> (a) \(P(2) = \dbinom{10}{2}(0.05)^2(0.95)^8 = 45(0.0025)(0.6634) = 0.0746\).
>
> (b) \(P(\ge 1) = 1 - P(0) = 1 - (0.95)^{10} = 1 - 0.599 = 0.401\).
>
> The expected number defective is \(np = 0.5\), with \(\sigma = \sqrt{10(0.05)(0.95)} = 0.689\).

## 5.7 The Poisson distribution

Use the Poisson distribution for the number of **events in a fixed interval** of time or space (accidents per year, flaws per km of weld, vehicles per minute) when events occur independently at an average rate \(\lambda\):

\[P(x) = \frac{\lambda^x e^{-\lambda}}{x!} \qquad \mu = \sigma^2 = \lambda\]

> **Example 5.8.** An intersection averages 3 crashes per year. Find the probability of (a) no crashes next year and (b) more than 2.
>
> (a) \(P(0) = e^{-3} = 0.0498\).
>
> (b) \(P(\le 2) = e^{-3}\left(1 + 3 + \dfrac{3^2}{2}\right) = 0.0498(8.5) = 0.423\), so \(P(> 2) = 1 - 0.423 = 0.577\).

If the rate is given per year and the question asks about 6 months, scale \(\lambda\) first (here, \(\lambda = 1.5\)).

**Check yourself 5.3.** Vehicles arrive at a toll booth at an average of 2 per minute. What is the probability that exactly 1 arrives in a given minute?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(P(1) = 2^1 e^{-2}/1! = 2(0.1353) = 0.271\).
</details>

## Key points of Part 5

* Mean, median, mode. Use a **weighted** mean when the items count unequally.
* Sample standard deviation divides by \(n - 1\); population divides by \(N\). Know your calculator's keys.
* \(CV = s/\bar x\). "At least one" = 1 − P(none).
* Independent: \(P(A \cap B) = P(A)P(B)\). Bayes: reverse a conditional, or use a table of counts.
* \(C(n, r)\) when order doesn't matter; \(P(n, r)\) when it does.
* Binomial: \(n\) trials with fixed \(p\), \(\mu = np\). Poisson: events at rate \(\lambda\) in an interval, \(\mu = \sigma^2 = \lambda\).
