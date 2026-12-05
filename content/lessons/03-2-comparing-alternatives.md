---
{"slug": "economics-2-comparing", "domain": "ECON", "part": 2,
 "title": "Comparing Alternatives",
 "summary": "How to choose between alternatives on the FE: MARR, present worth, annual worth (EUAC) for unequal lives, future worth, capitalized cost, rate of return and incremental analysis, and payback.",
 "sort_order": 3, "reading_minutes": 25,
 "videos": [
            {"title": "FE Review - Engineering Economics - Present Worth (PW) & Equivalent Uniform Annual Cost (EUAC)", "url": "https://www.youtube.com/watch?v=ddPhItXXdXo", "minutes": 16},
            {"title": "Daily Carrot - Engineering Economics (Rate of Return) FE Exam Review", "url": "https://www.youtube.com/watch?v=FKfty1rMj60", "minutes": 7}],
 "quiz": {"name": "Engineering Economics quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on engineering economics, about 2.5 minutes each"}}
---
Part 1 moved single amounts and series through time. This part uses those factors to answer the question the FE actually asks: **which alternative should we choose?** Every method below gives the same decision when it is applied correctly. The skill is picking the fastest method for the problem in front of you.

## 2.1 The MARR and the decision rule

The **minimum attractive rate of return (MARR)** is the lowest rate the owner will accept. It is the interest rate you use in all the factors. A project with a positive net present worth at the MARR earns **more** than the MARR; a negative one earns less.

- **Mutually exclusive** alternatives: choose exactly one (pump A *or* pump B). Pick the best worth.
- **Revenue** problems: pick the **largest** net worth. **Cost-only** problems (same service, different costs): pick the **smallest** cost.
- **"Do nothing"** is an alternative whenever the problem allows it. A project with negative PW at the MARR loses to doing nothing.

## 2.2 Present worth for equal lives

When the alternatives have the **same life**, convert every cash flow to year 0 and compare.

> **Example 2.1.** Two pumps provide the same service for 10 years at a MARR of 8%.
>
> | | Pump A | Pump B |
> |---|---|---|
> | First cost | $15,000 | $22,000 |
> | Operating cost per year | $3,000 | $1,800 |
> | Salvage value at year 10 | $1,000 | $3,000 |
>
> Factors: \((P/A, 8\%, 10) = 6.7101\) and \((P/F, 8\%, 10) = 0.4632\).
>
> \(PW_A = -15{,}000 - 3000(6.7101) + 1000(0.4632) = -\$34{,}667\)
>
> \(PW_B = -22{,}000 - 1800(6.7101) + 3000(0.4632) = -\$32{,}689\)
>
> Pump B costs less in present-worth terms. **Choose B**, even though its first cost is higher.

<div class="watch" markdown="1">
**Watch out:** salvage value is a **receipt**, so it reduces cost. Adding it as a cost is the most common sign error. Keep one sign convention (costs negative) all the way through.
</div>

## 2.3 Annual worth (EUAC) for unequal lives

Present worth needs a **common study period**. When lives differ, the easy route is **annual worth (AW)**, called **equivalent uniform annual cost (EUAC)** for cost-only problems. Convert each alternative's cash flows over **one life** to an equivalent annual amount:

\[
EUAC = P(A/P, i\%, n) + \text{annual cost} - S(A/F, i\%, n)
\]

This works because of the **repeatability assumption**: each alternative is replaced by an identical one at the end of its life, so its annual cost is the same in every cycle. Comparing one 5-year cycle with one 10-year cycle gives the same answer as a 10-year study with A repeated twice.

![Unequal lives](/static/figures/econ/les-unequal-lives.svg)

> **Example 2.2.** At 8%, compare:
>
> | | Pump A | Pump B |
> |---|---|---|
> | First cost | $20,000 | $32,000 |
> | Operating cost per year | $4,000 | $2,500 |
> | Life | 5 years | 10 years |
> | Salvage value | $2,000 | $4,000 |
>
> Factors: \((A/P, 8\%, 5) = 0.2505\), \((A/F, 8\%, 5) = 0.1705\), \((A/P, 8\%, 10) = 0.1490\), \((A/F, 8\%, 10) = 0.0690\).
>
> \(EUAC_A = 20{,}000(0.2505) + 4000 - 2000(0.1705) = 5010 + 4000 - 341 = \$8{,}669\)
>
> \(EUAC_B = 32{,}000(0.1490) + 2500 - 4000(0.0690) = 4768 + 2500 - 276 = \$6{,}992\)
>
> **Choose B**, the lower annual cost.

<div class="watch" markdown="1">
**Watch out:** never compare present worths over **different** lives (A's 5-year PW against B's 10-year PW). That counts only half of A's service. Use AW, or a PW over the least common multiple of the lives.
</div>

**Future worth** is the third equivalent method: move everything to the end of a common study period with \((F/P)\) and \((F/A)\). It always ranks alternatives the same way as PW and AW; use it only when the question asks for a future amount.

**Check yourself 2.1.** A $100,000 machine lasts 20 years with no salvage. At 6%, what is its equivalent annual capital cost?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(A = 100{,}000(A/P, 6\%, 20) = 100{,}000(0.0872) = \$8{,}720\) per year.
</details>

## 2.4 Capitalized cost

**Capitalized cost** is the present worth of a project that lasts **forever**: bridges, dams, tunnels, endowments. As *n* goes to infinity, \((P/A)\) becomes \(1/i\), so

\[
P = \frac{A}{i}
\]

A cost that repeats every *k* years (repainting, resurfacing) is first converted to an equivalent annual amount with \((A/F, i\%, k)\), then divided by *i*.

> **Example 2.3.** A bridge costs $8 million to build and $150,000 per year to maintain, and it is repainted for $600,000 every 10 years. At 5%, find the capitalized cost.
>
> Repainting as an annual cost: \(600{,}000(A/F, 5\%, 10) = 600{,}000(0.0795) = \$47{,}700\) per year.
>
> \(CC = 8{,}000{,}000 + \dfrac{150{,}000}{0.05} + \dfrac{47{,}700}{0.05} = 8{,}000{,}000 + 3{,}000{,}000 + 954{,}000 = \$11{,}954{,}000\)

<div class="watch" markdown="1">
**Watch out:** use \((A/F)\), not \((A/P)\), for the periodic cost when the first repainting is at year 10 and the bridge's first cost is already counted separately. Using \((A/P)\) would charge a repainting at year 0 too.
</div>

**Check yourself 2.2.** How much must be invested today at 4% to pay $50,000 per year forever?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(P = A/i = 50{,}000/0.04 = \$1{,}250{,}000\).
</details>

## 2.5 Rate of return (IRR)

The **rate of return (ROR)**, or **internal rate of return (IRR)**, is the interest rate that makes the net present worth **zero**. A project is acceptable if its ROR is at least the MARR.

To find it by hand: write the PW equation, try two rates from the tables that bracket zero, and **interpolate**.

> **Example 2.4.** Invest $50,000 now to receive $12,000 per year for 6 years. Find the ROR.
>
> At 10%: \(PW = -50{,}000 + 12{,}000(4.3553) = +\$2{,}264\)
>
> At 12%: \(PW = -50{,}000 + 12{,}000(4.1114) = -\$663\)
>
> \(i \approx 10\% + 2\% \times \dfrac{2264}{2264 + 663} = 11.55\%\). The exact answer is 11.53%.

<div class="watch" markdown="1">
**Calculator tip:** with a single uniform series, you need only \((P/A, i, 6) = 50{,}000/12{,}000 = 4.1667\); scan the \(n = 6\) row of the tables for that value. For anything messier, use the calculator's **equation solver**: enter \(0 = -50000 + 12000(1 - (1+X)^{-6})/X\), give a starting guess of 0.1, and solve. Check that answer choices actually make PW close to zero.
</div>

## 2.6 Incremental rate of return

For mutually exclusive alternatives, **never pick the one with the highest ROR**. A small project can have a high ROR on a small investment while a larger project earns more money in total. Instead, analyze the **increment**:

1. Rank alternatives by first cost, lowest first.
2. Check that the cheapest one beats the MARR (otherwise do nothing is the defender).
3. Find the ROR of the **difference** in cash flows between the next larger alternative and the current best. If \(\Delta ROR \ge MARR\), the larger one wins; otherwise keep the smaller.

> **Example 2.5.** MARR = 12%, 5-year life, \((P/A, 12\%, 5) = 3.6048\).
>
> | | X | Y | Y − X |
> |---|---|---|---|
> | First cost | $10,000 | $20,000 | $10,000 |
> | Net income per year | $3,200 | $6,200 | $3,000 |
> | ROR | 18.0% | 16.6% | 15.2% |
> | PW at 12% | $1,535 | $2,350 | $815 |
>
> X has the higher ROR, but the extra $10,000 in Y earns 15.2%, which beats the 12% MARR. **Choose Y.** The PW at the MARR agrees: Y has the larger PW.

The quickest check on the exam is often the PW at the MARR: the alternative with the largest PW is always the one incremental analysis would choose.

## 2.7 Simple payback

The **payback period** is how long it takes for cumulative net receipts to equal the first cost, **ignoring interest**:

\[
\text{Payback} = \frac{\text{first cost}}{\text{net annual receipt}}
\]

For Example 2.4: \(50{,}000/12{,}000 = 4.17\) years.

Payback is easy to explain but has two serious flaws: it **ignores the time value of money**, and it **ignores everything after the payback year**. A project that pays back quickly and then stops can lose to one that pays back slowly but earns for 30 years. On the FE, payback is a screening measure, never the deciding criterion when PW, AW, or ROR is available.

**Check yourself 2.3.** A $40,000 energy retrofit saves $9,000 per year. What is the simple payback period?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(40{,}000/9{,}000 = 4.44\) years.
</details>

## Key points of Part 2

- Use the **MARR** as the interest rate. Positive PW at the MARR means the project earns more than the MARR.
- **Equal lives:** compare present worths. **Unequal lives:** compare annual worths (EUAC); the repeatability assumption makes one life cycle enough.
- Salvage value **reduces** cost: subtract \(S(P/F)\) or \(S(A/F)\).
- **Capitalized cost** for perpetual projects: \(P = A/i\). Convert periodic costs to annual with \((A/F, i\%, k)\) first.
- **ROR** makes PW zero: bracket with two tables and interpolate, or use the equation solver.
- **Never choose by highest ROR alone.** Use incremental ROR, or simply the largest PW at the MARR.
- **Payback** ignores interest and later cash flows: a screening tool only.
