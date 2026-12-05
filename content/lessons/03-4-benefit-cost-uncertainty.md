---
{"slug": "economics-4-benefit-cost", "domain": "ECON", "part": 4,
 "title": "Benefit-Cost Analysis and Uncertainty",
 "summary": "Benefit-cost ratios for public projects, incremental B/C for choosing among alternatives, expected value and decision trees, and sensitivity. Ends with the module summary and exam strategy.",
 "sort_order": 3, "reading_minutes": 15,
 "videos": [{"title": "FE Review - Engineering Economics - Benefit Cost Analysis", "url": "https://www.youtube.com/watch?v=juZozrdrrOQ", "minutes": 3}],
 "quiz": {"name": "Engineering Economics quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on engineering economics, about 2.5 minutes each"}}
---
Public works such as levees, highways, and treatment plants are justified by their benefits to the public, not by profit. This part covers the benefit-cost ratio, how to choose among competing projects with it, and how to handle uncertain outcomes with expected value.

## 4.1 The benefit-cost ratio

Express every quantity as a **present worth or an annual worth at the same interest rate**, then compare:

* **Benefits (B):** advantages to the public, such as reduced flood damage or travel-time savings.
* **Disbenefits (D):** disadvantages to the public, such as lost farmland or noise.
* **Costs (C):** the owner's (government's) costs: first cost, operation and maintenance (O&M), less salvage.

\[\text{Conventional: } \frac{B}{C} = \frac{B - D}{C} \qquad\qquad \text{Modified: } \frac{B}{C} = \frac{B - D - \text{O\&M}}{\text{first cost (annualized)}}\]

**Accept a single project if B/C ≥ 1.** Both versions always agree on whether B/C is above or below 1, although their values differ.

> **Example 4.1.** A flood-control project costs $2,000,000, with O&M of $50,000 per year. It prevents $300,000 per year of damage but causes $40,000 per year of disbenefits (lost grazing land). Life is 30 years and i = 6%. Is it justified?
>
> Annualize the first cost: \(2{,}000{,}000(A/P, 6\%, 30) = 2{,}000{,}000(0.07265) = \$145{,}300\) per year.
>
> Conventional: \(B/C = (300{,}000 - 40{,}000)/(145{,}300 + 50{,}000) = 1.33\).
>
> Modified: \(B/C = (300{,}000 - 40{,}000 - 50{,}000)/145{,}300 = 1.45\).
>
> Both exceed 1, so the project is justified.

<div class="watch" markdown="1">
**Watch out:** disbenefits are **subtracted from benefits**, not added to costs. Adding them to costs gives a different ratio and can change the answer when B/C is close to 1.
</div>

**Check yourself 4.1.** A project has a PW of benefits of $900,000 and a PW of costs of $1,200,000. Should it be built?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(B/C = 0.90/1.20 = 0.75 < 1\). **No.**
</details>

## 4.2 Incremental B/C: choosing among alternatives

When alternatives are **mutually exclusive** (only one can be built), the one with the highest B/C is **not** necessarily best. Use increments, just as with incremental rate of return in Part 2:

1. Drop any alternative with B/C < 1.
2. Rank the rest by increasing cost.
3. Compare the next more expensive alternative with the current best: compute \(\Delta B/\Delta C\).
4. If \(\Delta B/\Delta C \ge 1\), the extra spending is justified and the more expensive one becomes the current best. Repeat until all are compared.

> **Example 4.2.** Two highway alignments (present worths, $ millions):
>
> | | Cost | Benefits | B/C |
> |---|---|---|---|
> | A | 1.0 | 1.5 | 1.50 |
> | B | 1.8 | 2.4 | 1.33 |
>
> Both exceed 1. Increment B − A: \(\Delta B/\Delta C = (2.4 - 1.5)/(1.8 - 1.0) = 0.9/0.8 = 1.13 \ge 1\).
>
> The extra $0.8 million buys $0.9 million of benefits, so **choose B**, even though A has the higher B/C.

## 4.3 Expected value

When outcomes are uncertain, weight each by its probability:

\[E[X] = \sum_i p_i X_i \qquad \text{with} \quad \sum_i p_i = 1\]

The usual decision rule is to choose the alternative with the best expected value (the lowest expected cost or the highest expected profit).

> **Example 4.3 (expected flood damage).** Without a levee, a town has a 10% chance each year of a flood causing $200,000 of damage and a 2% chance of one causing $1,000,000. Otherwise there is no damage. A levee would cost $25,000 per year (annualized) and reduce the expected damage to $8,000 per year. Is it worth building?
>
> Without the levee: \(E = 0.10(200{,}000) + 0.02(1{,}000{,}000) = \$40{,}000\) per year.
>
> With the levee: \(25{,}000 + 8{,}000 = \$33{,}000\) per year. **Build it**: it saves $7,000 per year in expected terms.

**Check yourself 4.2.** An investment returns $10,000 with probability 0.5, $20,000 with probability 0.3, and loses $15,000 with probability 0.2. Find the expected value.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(0.5(10{,}000) + 0.3(20{,}000) + 0.2(-15{,}000) = \$8{,}000\).
</details>

## 4.4 Decision trees

A decision tree lays out choices (squares) and chance events (circles). Work **from right to left**: compute the expected value at each chance node, then pick the best branch at each decision node.

![Decision tree for whether to bid](/static/figures/econ/les-decision-tree.svg)

> **Example 4.4.** Preparing a bid costs a contractor $5,000. It has a 30% chance of winning, and winning brings a $40,000 profit (before the bid cost). Should it bid?
>
> EV of bidding: \(0.30(40{,}000) + 0.70(0) - 5{,}000 = \$7{,}000\). Not bidding: $0. **Bid.**

## 4.5 Sensitivity analysis

Estimates of interest rates, lives, and benefits are uncertain. **Sensitivity analysis** changes one input at a time (say ±20%) and checks whether the decision changes. A decision that holds over the plausible range is robust. If it flips, the estimate deserves more study. On the FE, this appears as "at what value of X would the choice change?", which is a breakeven question (Part 3).

## Key points of Part 4

* B/C uses PW or AW at the same rate. Disbenefits reduce benefits. Accept if B/C ≥ 1.
* For mutually exclusive projects, use incremental \(\Delta B/\Delta C\), not the highest B/C.
* \(E[X] = \sum p_i X_i\). Choose the best expected value.
* Decision trees: solve from right to left.

## Module summary: the equations to find in the Handbook

| Topic | Equation |
|---|---|
| Single payment | \(F = P(1 + i)^n\), \((P/F) = (1 + i)^{-n}\) |
| Uniform series | \((P/A) = \dfrac{(1 + i)^n - 1}{i(1 + i)^n}\), \((A/P) = 1/(P/A)\), \((F/A) = \dfrac{(1 + i)^n - 1}{i}\) |
| Effective rate | \(i_e = (1 + r/m)^m - 1\) (Non-Annual Compounding); continuous: \(e^r - 1\) (not in the handbook; know it) |
| Comparing alternatives | PW, AW (EUAC), or FW at the MARR; unequal lives → AW |
| Capitalized cost | \(P = A/i\) for a perpetual series |
| Rate of return | i at which PW = 0; mutually exclusive → incremental ROR ≥ MARR |
| Breakeven | \(Q = F/(p - v)\) (not in the handbook, which describes breakeven analysis only in words; know it), or equal total costs |
| Depreciation | SL: \(D = (C - S)/n\). MACRS: \(D_j = C r_j\), salvage ignored |
| Inflation | \(1 + i_f = (1 + i)(1 + f)\); the handbook writes the same thing as \(d = i + f + (i \times f)\) |
| Benefit-cost | \(B/C = (B - D)/C \ge 1\); mutually exclusive → incremental \(\Delta B/\Delta C\). The handbook gives only \(B - C \ge 0\) or \(B/C \ge 1\); subtracting disbenefits \(D\) from benefits is the usual convention (know it) |
| Expected value | \(E = \sum p_i X_i\) |

## Exam strategy for Engineering Economics

1. **Draw the cash-flow diagram first.** Mark the time zero, the arrows' directions, and where each series starts. A series that starts at year 1 fits (P/A) directly; one that starts later needs a (P/F) shift.
2. **Use the factor tables** in the Handbook for standard rates; use the formulas for odd rates. Table lookups are faster and avoid rounding slips.
3. **Keep a sign convention** (receipts +, costs −) or say "cost" consistently. Many wrong choices are sign errors.
4. **Unequal lives:** compare annual worths, which automatically assumes repeated replacement.
5. **Don't choose by the highest ROR or the highest B/C alone** among mutually exclusive alternatives. Do the incremental comparison.
6. **Pace yourself at about 2.5 minutes per question.** Most economics questions are one or two factor lookups once the diagram is right.

You've finished the module. **Take the 20-question quiz**, which allows 50 minutes. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
