---
{"slug": "economics-1-time-value", "domain": "ECON", "part": 1,
 "title": "Time Value of Money",
 "summary": "The four-part Engineering Economics module: time value of money, comparing alternatives, costs and depreciation, and benefit-cost analysis. Part 1 covers interest, cash-flow diagrams, the Handbook factors and tables, effective rates, and deferred series.",
 "sort_order": 3, "reading_minutes": 25,
 "videos": [
            {"title": "FE Exam Review - Engineering Economics - Time Value of Money", "url": "https://www.youtube.com/watch?v=Hnlj8wLpsAE", "minutes": 10},
            {"title": "Time Equivalence of Money - Fundamentals of Engineering Exam Economic Review", "url": "https://www.youtube.com/watch?v=3Qwb2ihGiHI", "minutes": 26}],
 "quiz": {"name": "Engineering Economics quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on engineering economics, about 2.5 minutes each"}}
---
Engineering Economics is worth about **5–8 questions** on the FE Civil exam. Almost every one is a short calculation that you can answer in two minutes with the right factor from the *FE Reference Handbook*. The Handbook's Engineering Economics chapter has every formula and a full set of factor tables, so your job is to recognize the problem type and look up the number.

This module has **four parts**, followed by a 20-question quiz:

1. **Time value of money** (this part)
2. Comparing alternatives
3. Costs, depreciation, and breakeven
4. Benefit-cost analysis and uncertainty

<div class="watch" markdown="1">
**How to study**

1. **Draw a cash-flow diagram for every problem**, even a 10-second sketch. Most wrong answers come from a payment placed in the wrong year.
2. **Find the factor table for the given interest rate** and read across the row for *n*. Using the table is faster than the formula and avoids keying errors.
3. **Use the end-of-period convention.** Unless the problem says otherwise, every payment happens at the *end* of its year, and "year 0" means today.
</div>

## 1.1 Simple and compound interest

With **simple interest**, interest is earned only on the original principal: \(F = P(1 + ni)\). With **compound interest**, interest earns interest: \(F = P(1+i)^n\). Engineering economics, and the FE, use compound interest unless the problem says "simple."

> **Example 1.1.** $10,000 is invested at 6% for 10 years. Find the final amount with simple and with compound interest.
>
> Simple: \(F = 10{,}000[1 + 10(0.06)] = \$16{,}000\).
>
> Compound: \(F = 10{,}000(F/P, 6\%, 10) = 10{,}000(1.7908) = \$17{,}908\).

A handy check: money doubles in about \(72/i\) years (the **rule of 72**). At 8%, \(72/8 = 9\) years; the exact answer is \(n = \ln 2/\ln 1.08 = 9.01\) years.

## 1.2 Cash-flow diagrams

Time runs left to right in periods. Money **received** points **up**; money **spent** points **down**. Pick one point of view (the owner's, usually) and keep it for the whole problem.

![Cash-flow diagram](/static/figures/econ/les-cash-flow.svg)

Three standard patterns appear on almost every problem:

- **P**, a single amount at time 0 (present worth).
- **F**, a single amount at the end of year *n* (future worth).
- **A**, a uniform series of equal amounts at the end of years 1 through *n*. The first A comes **one period after** P, and the last A falls **at the same time** as F.

## 1.3 The interest factors

Each factor is written \((X/Y, i\%, n)\) and read "find X given Y." Multiply the known amount by the factor: \(P = F(P/F, i\%, n)\). The units cancel like fractions, which is a good memory aid.

| Factor | Notation | Formula |
|---|---|---|
| Single payment compound amount | \((F/P, i\%, n)\) | \((1+i)^n\) |
| Single payment present worth | \((P/F, i\%, n)\) | \((1+i)^{-n}\) |
| Uniform series sinking fund | \((A/F, i\%, n)\) | \(\dfrac{i}{(1+i)^n - 1}\) |
| Capital recovery | \((A/P, i\%, n)\) | \(\dfrac{i(1+i)^n}{(1+i)^n - 1}\) |
| Uniform series compound amount | \((F/A, i\%, n)\) | \(\dfrac{(1+i)^n - 1}{i}\) |
| Uniform series present worth | \((P/A, i\%, n)\) | \(\dfrac{(1+i)^n - 1}{i(1+i)^n}\) |
| Uniform gradient present worth | \((P/G, i\%, n)\) | \(\dfrac{(1+i)^n - 1}{i^2(1+i)^n} - \dfrac{n}{i(1+i)^n}\) |
| Uniform gradient to annual series | \((A/G, i\%, n)\) | \(\dfrac{1}{i} - \dfrac{n}{(1+i)^n - 1}\) |

Pairs are reciprocals: \((P/F) = 1/(F/P)\), \((A/P) = 1/(P/A)\), \((A/F) = 1/(F/A)\). Also \((A/P) = (A/F) + i\), which is a quick way to check a table value.

> **Example 1.2.** How much must be deposited today at 5% to have $50,000 in 8 years?
>
> \(P = 50{,}000(P/F, 5\%, 8) = 50{,}000(0.6768) = \$33{,}840\).

> **Example 1.3.** A $200,000 loan is repaid in 20 equal annual payments at 7%. Find the payment.
>
> \(A = 200{,}000(A/P, 7\%, 20) = 200{,}000(0.0944) = \$18{,}880\) per year. (The unrounded factor gives $18,879; the answer choices will be far enough apart that table rounding never matters.)

### Gradients

An **arithmetic gradient** increases by G each year. The Handbook's gradient factors assume the gradient is **zero in year 1**, G in year 2, 2G in year 3, and so on. A series that starts at $2,000 and grows by $500 is a uniform series of $2,000 *plus* a gradient of $500.

![Arithmetic gradient](/static/figures/econ/les-gradient.svg)

> **Example 1.4.** Maintenance costs $2,000 in year 1 and rises by $500 per year for 10 years. At 8%, find the present worth.
>
> \(P = 2000(P/A, 8\%, 10) + 500(P/G, 8\%, 10) = 2000(6.7101) + 500(25.9768) = 13{,}420 + 12{,}988 = \$26{,}409\).
>
> The equivalent annual cost is \(2000 + 500(A/G, 8\%, 10) = 2000 + 500(3.8713) = \$3{,}936\).

<div class="watch" markdown="1">
**Watch out:** if you use the whole first-year amount as G, or start the gradient in year 1, you will land on a wrong answer choice. Split the series into base A plus gradient G every time.
</div>

**Check yourself 1.1.** $5,000 is deposited at the end of each year for 15 years at 6%. How much is in the account right after the last deposit?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(F = 5000(F/A, 6\%, 15) = 5000(23.2760) = \$116{,}380\).
</details>

## 1.4 Using and interpolating the tables

The Handbook has one table per interest rate, with rows for *n*. When the rate is not tabulated, either use the formula or **interpolate linearly** between two tables. Interpolation is approximate because the factors are not linear in *i*, but it is usually close enough to pick the right answer.

> **Example.** Estimate \((P/A, 7\%, 10)\) from the 6% and 8% tables.
>
> \((P/A, 6\%, 10) = 7.3601\) and \((P/A, 8\%, 10) = 6.7101\). Halfway: \((7.3601 + 6.7101)/2 = 7.0351\). The exact value is 7.0236, about 0.2% lower.

<div class="watch" markdown="1">
**Calculator tip:** for an untabulated rate, the formula is faster than interpolating. Store \(1.07^{10}\) in memory once, then \((P/A) = (M - 1)/(0.07M)\). On the TI-36X Pro or Casio fx-115, type the whole expression on one line and let the calculator handle the parentheses.
</div>

## 1.5 Nominal and effective interest

A **nominal** annual rate *r* compounded *m* times a year has a period rate \(r/m\). The **effective** annual rate is the rate that, compounded once a year, gives the same result:

\[
i_{eff} = \left(1 + \frac{r}{m}\right)^m - 1
\]

As *m* goes to infinity this becomes **continuous compounding**: \(i_{eff} = e^r - 1\).

> **Example 1.5.** A loan charges 12% compounded monthly. Find the effective annual rate, and the rate with continuous compounding.
>
> Monthly: \(i_{eff} = (1 + 0.12/12)^{12} - 1 = 0.1268 = 12.68\%\).
>
> Continuous: \(i_{eff} = e^{0.12} - 1 = 12.75\%\).

Two ways to handle a non-annual rate: convert to the effective annual rate and use years, or use the **period rate with the number of periods**. Monthly payments on a 30-year mortgage at 6% nominal use \(i = 0.5\%\) and \(n = 360\). Never mix a monthly rate with years.

**Check yourself 1.2.** What is the effective annual rate for 8% compounded quarterly?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(i_{eff} = (1 + 0.08/4)^4 - 1 = 1.02^4 - 1 = 0.0824 = 8.24\%\).
</details>

## 1.6 Deferred annuities

A **deferred** series starts later than year 1. Because \((P/A)\) puts the present worth **one period before the first payment**, a series that starts in year 5 is brought back to year 4, then to year 0 with \((P/F)\).

![Deferred annuity](/static/figures/econ/les-deferred-annuity.svg)

> **Example 1.6.** A dam produces $10,000 per year in years 5 through 14. At 6%, what is the present worth?
>
> There are 10 payments. \(P_4 = 10{,}000(P/A, 6\%, 10) = 10{,}000(7.3601) = \$73{,}601\).
>
> \(P_0 = 73{,}601(P/F, 6\%, 4) = 73{,}601(0.7921) = \$58{,}299\).

<div class="watch" markdown="1">
**Watch out:** the classic slip is discounting by 5 years instead of 4. Count the payments (14 − 5 + 1 = 10), then discount from one year before the first payment.
</div>

## 1.7 Mixed problems

Real FE questions combine patterns. Convert each piece to the same point in time, then add.

> **Example 1.7.** A machine costs $10,000, returns $2,500 per year for 5 years, and is sold for $2,000 at the end of year 6 (the diagram in Section 1.2). Find the net present worth at 8%.
>
> \(PW = -10{,}000 + 2500(P/A, 8\%, 5) + 2000(P/F, 8\%, 6)\)
>
> \(= -10{,}000 + 2500(3.9927) + 2000(0.6302) = -10{,}000 + 9{,}982 + 1{,}260 = +\$1{,}242\).
>
> A positive PW means the machine earns more than 8%.

**Check yourself 1.3.** A city needs $100,000 in 10 years to replace a pump. How much must it set aside each year at 5%?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(A = 100{,}000(A/F, 5\%, 10) = 100{,}000(0.0795) = \$7{,}950\) per year.
</details>

## Key points of Part 1

- Use **compound interest** and the **end-of-period convention** unless told otherwise.
- Write every factor as \((X/Y, i\%, n)\) and multiply: the "units" cancel.
- \((P/A)\) puts P **one period before** the first payment; \((F/A)\) puts F **at** the last payment.
- Gradient factors assume **zero in year 1**: split a growing series into base A plus G.
- \(i_{eff} = (1 + r/m)^m - 1\); continuous \(i_{eff} = e^r - 1\). Match the period rate with the number of periods.
- For a **deferred** series, discount from one year before the first payment.
- Draw the cash-flow diagram first, every time.
