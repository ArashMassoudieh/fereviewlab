---
{"slug": "economics-3-costs", "domain": "ECON", "part": 3,
 "title": "Costs, Depreciation, and Breakeven",
 "summary": "Cost terms the FE uses (fixed, variable, sunk, opportunity, life-cycle), breakeven analysis, straight-line and MACRS depreciation, the depreciation tax shield, inflation, and bond value.",
 "sort_order": 3, "reading_minutes": 20,
 "videos": [{"title": "Modified Accelerated Cost Recovery System Depreciation MACRS FE Exam Review", "url": "https://www.youtube.com/watch?v=HcBwHij2SbI", "minutes": 7}],
 "quiz": {"name": "Engineering Economics quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on engineering economics, about 2.5 minutes each"}}
---
Parts 1 and 2 moved money through time. This part covers the vocabulary of cost, the quantity at which a choice pays off, and how assets lose value on paper. These are quick points on the FE if you know the definitions and can find the MACRS table in the Handbook.

## 3.1 Cost terms

| Term | Meaning | FE example |
|---|---|---|
| **Fixed cost** | Doesn't change with output | Plant lease, salaried staff, insurance |
| **Variable cost** | Proportional to output | Concrete per cubic meter, fuel per hour |
| **Direct cost** | Traceable to one product or project | Labor and materials on a job |
| **Indirect cost (overhead)** | Shared by many projects | Office rent, accounting, utilities |
| **Marginal (incremental) cost** | Cost of one more unit, or the difference between alternatives | Extra cost of a second shift |
| **Sunk cost** | Already spent and unrecoverable | Money already paid for a study |
| **Opportunity cost** | Value of the best alternative given up | Rent you forgo by using your own building |
| **Life-cycle cost** | All costs over the asset's life: first cost, O&M, repairs, disposal, less salvage | Comparing a cheap roof that needs early replacement with a durable one |

<div class="watch" markdown="1">
**Watch out:** sunk costs are **ignored** in any decision about the future. If an exam question says "the company has already spent $200,000 on the old design", that money is gone whichever alternative is chosen, so leave it out of the comparison.
</div>

## 3.2 Breakeven analysis

**Breakeven** is the value of a variable (usually quantity or hours of use) at which two options are equally attractive.

**Revenue vs. cost.** With fixed cost \(F\), variable cost \(v\) per unit, and price \(p\) per unit, profit is zero when

\[pQ = F + vQ \quad\Rightarrow\quad Q_{BE} = \frac{F}{p - v}\]

Above \(Q_{BE}\) the operation makes money; below it, it loses money. The term \(p - v\) is the **contribution margin** per unit.

![Breakeven chart](/static/figures/econ/les-breakeven.svg)

> **Example 3.1.** A precast plant has fixed costs of $120,000 per year. Each unit costs $45 in materials and labor and sells for $75. How many units per year must it sell to break even?
>
> \(Q_{BE} = 120{,}000/(75 - 45) = 4{,}000\) units per year.

**Two alternatives.** Write each total cost as a function of the variable and set them equal.

> **Example 3.2.** Equipment A costs $20,000 per year to own plus $8 per operating hour. Equipment B costs $35,000 per year plus $5 per hour. At what annual use do they cost the same?
>
> \(20{,}000 + 8h = 35{,}000 + 5h\), so \(h = 15{,}000/3 = 5{,}000\) hours per year.
>
> Above 5,000 hours, B (higher fixed, lower variable cost) is cheaper. Below it, A is cheaper.

The fixed costs in these problems are often annual worths from Part 2: first cost × (A/P, i%, n), less salvage × (A/F, i%, n).

**Check yourself 3.1.** A firm spent $80,000 last year developing a design that now looks inferior. Option X (continue the old design) costs $150,000 more to finish; option Y (start over) costs $190,000. Which is cheaper going forward?

<details class="check" markdown="1">
<summary>Show answer</summary>

**X**, at $150,000 versus $190,000. The $80,000 is a sunk cost and is ignored, so don't add it to X.
</details>

## 3.3 Depreciation

Depreciation spreads an asset's cost over its life for accounting and taxes. It is **not a cash flow** itself, but it reduces taxable income (Section 3.4).

**Book value** at the end of year \(j\):

\[BV_j = \text{Initial cost} - \sum_{k=1}^{j} D_k\]

**Straight line (SL).** Equal amounts each year, from the cost \(C\) down to the salvage value \(S\) over \(n\) years:

\[D = \frac{C - S}{n}\]

> **Example 3.3.** A $50,000 loader has a 5-year life and a $5,000 salvage value. Find the annual straight-line depreciation and the book value after 3 years.
>
> \(D = (50{,}000 - 5{,}000)/5 = \$9{,}000\) per year. \(BV_3 = 50{,}000 - 3(9{,}000) = \$23{,}000\).

**MACRS** (Modified Accelerated Cost Recovery System) is the U.S. tax method. It takes larger amounts early. Two rules matter on the exam:

1. \(D_j = C \times r_j\), where \(r_j\) is the rate from the Handbook's MACRS table for the property's recovery period.
2. **Salvage value is ignored**, and the schedule runs **one year longer** than the recovery period (because of the half-year convention).

| Year | 3-year | 5-year | 7-year | 10-year |
|---|---|---|---|---|
| 1 | 33.33% | 20.00% | 14.29% | 10.00% |
| 2 | 44.45 | 32.00 | 24.49 | 18.00 |
| 3 | 14.81 | 19.20 | 17.49 | 14.40 |
| 4 | 7.41 | 11.52 | 12.49 | 11.52 |
| 5 | | 11.52 | 8.93 | 9.22 |
| 6 | | 5.76 | 8.92 | 7.37 |
| 7 | | | 8.93 | 6.55 |
| 8 | | | 4.46 | 6.55 |
| 9–11 | | | | 6.56, 6.55, 3.28 |

> **Example 3.4.** The same $50,000 loader is 5-year MACRS property. Find the year-2 depreciation and the book value at the end of year 3.
>
> \(D_2 = 0.32(50{,}000) = \$16{,}000\).
>
> \(BV_3 = 50{,}000(1 - 0.20 - 0.32 - 0.192) = 50{,}000(0.288) = \$14{,}400\). The $5,000 salvage value plays no part.

![Book value under straight-line and MACRS depreciation](/static/figures/econ/les-depreciation.svg)

**Sum-of-years'-digits** occasionally appears: \(D_j = \dfrac{n - j + 1}{n(n+1)/2}(C - S)\). For the loader, year 1 is \((5/15)(45{,}000) = \$15{,}000\).

<div class="watch" markdown="1">
**Watch out:** the MACRS table gives **percentages of the original cost**, not of the remaining book value, and the 5-year schedule has **six** entries. Using salvage value with MACRS is the most common wrong answer.
</div>

## 3.4 Depreciation and taxes

Depreciation is deducted from taxable income, so it saves tax:

\[\text{Tax saving in year } j = t \times D_j\]

where \(t\) is the tax rate. After-tax cash flow = before-tax cash flow − taxes, with taxes = \(t\)(before-tax cash flow − \(D\)).

**Check yourself 3.2.** In Example 3.4, the firm's tax rate is 25%. How much tax does the year-2 depreciation save?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(0.25(16{,}000) = \$4{,}000\).
</details>

## 3.5 Inflation

With general inflation \(f\), the interest rate observed in the market, \(i_f\), combines the real rate \(i\) and inflation:

\[1 + i_f = (1 + i)(1 + f) \qquad\Rightarrow\qquad i_f = i + f + i f\]

* **Constant (today's) dollars:** discount at the real rate \(i\).
* **Actual (inflated) dollars:** discount at the market rate \(i_f\).

Either way gives the same present worth, as long as you don't mix them.

> **Example 3.5.** The real interest rate is 6% and inflation is 3%. Find the market (inflation-adjusted) rate.
>
> \(i_f = (1.06)(1.03) - 1 = 0.0918 = 9.18\%\). Simply adding gives 9%, which is close but not exact.

**Check yourself 3.3.** The market rate is 8% and inflation is 3%. What is the real rate?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(i = 1.08/1.03 - 1 = 0.0485 = 4.85\%\).
</details>

## 3.6 Bond value

A bond pays a coupon (face value × coupon rate) each period and returns the face value at maturity. Its value to a buyer is the PW of those payments **at the buyer's required rate**:

\[P = (\text{coupon})(P/A,\ i\%,\ n) + (\text{face})(P/F,\ i\%,\ n)\]

> **Example 3.6.** A $10,000 bond pays 5% annually and matures in 10 years. What should a buyer who wants 6% pay?
>
> \(P = 500(P/A, 6\%, 10) + 10{,}000(P/F, 6\%, 10) = 500(7.3601) + 10{,}000(0.5584) = \$9{,}264\).
>
> The buyer's rate is higher than the coupon rate, so the bond sells at a discount.

## Key points of Part 3

* Ignore sunk costs. Opportunity costs count. Life-cycle cost includes everything over the asset's life.
* Breakeven: \(Q = F/(p - v)\), or set the two alternatives' total costs equal.
* Straight line: \(D = (C - S)/n\). MACRS: \(D_j = C \times r_j\), salvage ignored, one extra year.
* Depreciation saves \(t \times D\) in tax.
* \(1 + i_f = (1 + i)(1 + f)\). Bond value = PW of coupons + PW of face value at the buyer's rate.
