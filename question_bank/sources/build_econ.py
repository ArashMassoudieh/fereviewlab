"""Build the Engineering Economics question bank (question_bank/econ_batch1.json)
and its cash-flow diagrams (static/figures/econ/econ-*.svg).

Interest factors are rounded to 4 decimals, as in the FE Reference Handbook's
tables, and the answers are computed with those rounded factors so a student
using the tables gets the listed answer. Each wrong choice is a named mistake;
numeric choices are listed in increasing order.

    python question_bank/sources/build_econ.py
"""

import json
import math
import re
from pathlib import Path

from svg import arrow, line, svg, text

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "econ"
OUT = ROOT / "question_bank" / "econ_batch1.json"
QUESTIONS = []
FIGURES = {}


# ---------------------------------------------------------------------
# Interest factors, rounded like the Handbook tables
# ---------------------------------------------------------------------

def r4(x):
    return round(x, 4)


def PF(i, n): return r4((1 + i) ** -n)
def FP(i, n): return r4((1 + i) ** n)
def PA(i, n): return r4(((1 + i) ** n - 1) / (i * (1 + i) ** n))
def AP(i, n): return r4(i * (1 + i) ** n / ((1 + i) ** n - 1))
def AF(i, n): return r4(i / ((1 + i) ** n - 1))
def FA(i, n): return r4(((1 + i) ** n - 1) / i)
def PG(i, n): return r4(((1 + i) ** n - 1) / (i ** 2 * (1 + i) ** n) - n / (i * (1 + i) ** n))


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}"


def money(x, n=4):
    return f"${sig(x, n)}"


def _entry(num, skill, score, stem, explanation, figure):
    entry = {
        "id": f"ECON-{num:04d}", "section": "FEC", "domain": "ECON", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"econ/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=money):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"ECON-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


def text_q(num, skill, score, stem, choices, explanation, figure=None):
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)]
    QUESTIONS.append(entry)


def cash_flow(ticks, flows, labels=None, note="", width=540, height=250, scale=70, breaks=()):
    """Cash-flow diagram. ticks: years marked on the axis, in order (equally spaced).
    flows: {year: amount}, + up (receipt), − down (cost); arrow length ∝ |amount|.
    labels: {year: text} written at that arrow's tip. breaks: years after which the axis
    is drawn broken (skipped years)."""
    x0, y0 = 40, height / 2
    step = (width - 90) / (len(ticks) - 1)
    xs = {t: x0 + k * step for k, t in enumerate(ticks)}
    up = any(v > 0 for v in flows.values())
    down = any(v < 0 for v in flows.values())
    parts = [arrow(x0 - 12, y0, xs[ticks[-1]] + 28, y0, 1.2), text(xs[ticks[-1]] + 32, y0 + 4, "Year", "start", "s")]
    biggest = max(abs(v) for v in flows.values())
    for t in ticks:
        x = xs[t]
        below = flows.get(t, 0) >= 0 if (up and down) else not (down and not up)
        parts += [line(x, y0 - 4, x, y0 + 4, "thin"), text(x, y0 + 17 if below else y0 - 8, str(t), cls="s")]
    for t in breaks:
        x = (xs[t] + xs[ticks[ticks.index(t) + 1]]) / 2
        parts += [line(x - 5, y0 + 6, x - 1, y0 - 6, "thin"), line(x + 1, y0 + 6, x + 5, y0 - 6, "thin")]
    for t, v in flows.items():
        x, length = xs[t], max(14, scale * abs(v) / biggest)
        tip = y0 - length if v > 0 else y0 + length
        parts.append(arrow(x, y0, x, tip, 1.4))
        if labels and t in labels:
            parts.append(text(x, tip - 8 if v > 0 else tip + 16, labels[t], cls="s"))
    if note:
        parts.append(text(width / 2, height - 8, note, cls="s"))
    return svg(width + 20, height, *parts)


# =====================================================================
# Time value of money
# =====================================================================

# 1. Present worth of a future amount
F1, i1, n1 = 50_000, 0.06, 8
P1 = F1 * PF(i1, n1)
q(1, "Time value of money", 2,
  "How much must be invested today at 6% per year, compounded annually, to have $50,000 in 8 years?",
  (P1, f"P = F(P/F, 6%, 8) = 50,000({PF(i1, n1)}) = $31,370."),
  [(F1 * (1 - i1 * n1), "This subtracts 6% simple interest for 8 years from the future amount (a discount, not compounding)."),
   (F1 / (1 + i1 * n1), "This uses simple interest: 50,000/(1 + 0.06 × 8)."),
   (F1 * FP(i1, n1), "This uses (F/P) instead of (P/F), which compounds the $50,000 forward 8 more years.")],
  f"""Draw the cash-flow diagram: one unknown P at year 0, one $50,000 at year 8.

\\[P = F(P/F, 6\\%, 8) = 50{{,}}000({PF(i1, n1)}) = \\${P1:,.0f}\\]

\\((P/F, i, n) = (1 + i)^{{-n}}\\); the value comes straight from the 6% table.""")

# 2. Loan payment
P2, i2, n2 = 200_000, 0.05, 15
A2 = P2 * AP(i2, n2)
q(2, "Time value of money", 3,
  "A $200,000 loan is to be repaid in 15 equal end-of-year payments at 5% interest. The annual payment is most nearly:",
  (A2, f"A = P(A/P, 5%, 15) = 200,000({AP(i2, n2)}) = ${A2:,.0f}."),
  [(P2 * AF(i2, n2), "This uses (A/F), which finds deposits toward a future amount, not payments on a present loan."),
   (P2 * i2, "This is the interest alone; it never repays the principal."),
   (P2 / n2, "This divides the principal by 15, ignoring interest.")],
  f"""\\[A = P(A/P, 5\\%, 15) = 200{{,}}000({AP(i2, n2)}) = \\${A2:,.0f}\\]

Check: \\((A/P) = (A/F) + i\\), so \\({AF(i2, n2)} + 0.05 = {AP(i2, n2)}\\).""")

# 3. Effective annual rate
r3, m3 = 0.12, 12
ie = (1 + r3 / m3) ** m3 - 1
q(3, "Time value of money", 3,
  "A credit line charges 12% per year, compounded monthly. The effective annual interest rate is most nearly:",
  (ie * 100, "i_eff = (1 + 0.12/12)¹² − 1 = 12.68%."),
  [(r3 / m3 * 100, "This is the monthly rate, 1% per month."),
   (r3 * 100, "This is the nominal rate; with monthly compounding the effective rate is higher."),
   ((math.exp(r3) - 1) * 100, "This is the effective rate for continuous compounding, e^0.12 − 1.")],
  f"""\\[i_{{eff}} = \\left(1 + \\frac{{r}}{{m}}\\right)^m - 1 = \\left(1 + \\frac{{0.12}}{{12}}\\right)^{{12}} - 1 = {ie:.4f} = {ie * 100:.2f}\\%\\]

The more often interest compounds, the higher the effective rate; continuous compounding gives the upper limit, \\(e^{{0.12}} - 1 = 12.75\\%\\).""",
  unit="%", fmt=lambda x: f"{x:.2f}")

# 4. Deferred annuity
A4, i4 = 10_000, 0.08
P4 = A4 * PA(i4, 7) * PF(i4, 3)
FIGURES["econ-deferred.svg"] = cash_flow(
    list(range(11)), {0: -1, **{k: 1 for k in range(4, 11)}},
    labels={0: "P = ?", 4: "$10,000", 10: "$10,000"}, note="$10,000 at the end of each year 4 through 10; i = 8% per year")
q(4, "Time value of money", 6,
  "At 8% interest, the present worth of the cash flows shown ($10,000 per year at the end of years 4 through 10) is most nearly:",
  (P4, f"(P/A, 8%, 7) moves the seven payments to year 3; (P/F, 8%, 3) moves that to year 0: 10,000({PA(i4, 7)})({PF(i4, 3)}) = $41,330."),
  [(A4 * (PA(i4, 10) - PA(i4, 4)), "This subtracts (P/A, 8%, 4) from (P/A, 8%, 10), removing four years instead of the three empty ones."),
   (A4 * PA(i4, 7) * PF(i4, 4), "This discounts from year 4 instead of year 3. (P/A) puts the value one period before the first payment."),
   (A4 * PA(i4, 7), "This finds the series value at year 3 but never discounts it to year 0.")],
  f"""There are 7 payments (years 4–10). The \\((P/A)\\) factor gives their value **one period before the first payment**, at year 3:

\\[P_3 = 10{{,}}000(P/A, 8\\%, 7) = 10{{,}}000({PA(i4, 7)}) = \\${A4 * PA(i4, 7):,.0f}\\]

Then bring it to year 0:

\\[P_0 = P_3(P/F, 8\\%, 3) = {A4 * PA(i4, 7):,.0f}({PF(i4, 3)}) = \\${P4:,.0f}\\]

Alternatively, \\(10{{,}}000[(P/A, 8\\%, 10) - (P/A, 8\\%, 3)]\\) gives the same result.""",
  figure="econ-deferred.svg")

# 5. Arithmetic gradient
A5, G5, i5, n5 = 2_000, 500, 0.06, 10
P5 = A5 * PA(i5, n5) + G5 * PG(i5, n5)
FIGURES["econ-gradient.svg"] = cash_flow(
    list(range(11)), {k: -(2000 + 500 * (k - 1)) for k in range(1, 11)}, scale=85,
    labels={1: "$2,000", 2: "$2,500", 10: "$6,500"}, note="Costs rise by $500 per year; i = 6%")
q(5, "Time value of money", 6,
  "Maintenance on a pump station will cost $2,000 at the end of year 1 and increase by $500 each year through year 10, as shown. At 6%, the present worth of these costs is most nearly:",
  (P5, f"P = 2,000(P/A, 6%, 10) + 500(P/G, 6%, 10) = 2,000({PA(i5, n5)}) + 500({PG(i5, n5)}) = $29,520."),
  [(A5 * PA(i5, n5), "This includes only the $2,000 base series and leaves out the gradient."),
   ((A5 + G5) * PA(i5, n5), "This treats the $500 gradient as a uniform series, but the increase grows each year."),
   (A5 * n5 + G5 * n5 * (n5 - 1) / 2, "This adds the costs without discounting them.")],
  f"""Split the costs into a **uniform series** of $2,000 plus an **arithmetic gradient** of $500 (which starts at year 2: zero at year 1, $500 at year 2, …, $4,500 at year 10):

\\[P = 2{{,}}000(P/A, 6\\%, 10) + 500(P/G, 6\\%, 10)\\]

\\[P = 2{{,}}000({PA(i5, n5)}) + 500({PG(i5, n5)}) = {A5 * PA(i5, n5):,.0f} + {G5 * PG(i5, n5):,.0f} = \\${P5:,.0f}\\]""",
  figure="econ-gradient.svg")

# 6. Future worth of a uniform series
A6, i6, n6 = 5_000, 0.04, 20
F6 = A6 * FA(i6, n6)
q(6, "Time value of money", 2,
  "An engineer deposits $5,000 at the end of each year for 20 years in an account earning 4% per year. The balance just after the last deposit is most nearly:",
  (F6, f"F = A(F/A, 4%, 20) = 5,000({FA(i6, n6)}) = $148,900."),
  [(A6 * PA(i6, n6), "This uses (P/A), which gives the present worth, not the future balance."),
   (A6 * n6, "This adds the deposits without interest."),
   (A6 * FP(i6, n6), "This compounds a single $5,000 deposit for 20 years instead of the whole series.")],
  f"""\\[F = A(F/A, 4\\%, 20) = 5{{,}}000({FA(i6, n6)}) = \\${F6:,.0f}\\]

With end-of-year deposits, the \\((F/A)\\) factor gives the balance at the time of the last deposit.""")

# 7. Solving for the interest rate
P7, F7, n7 = 10_000, 16_105, 5
i7 = (F7 / P7) ** (1 / n7) - 1
q(7, "Time value of money", 4,
  "A $10,000 investment grows to $16,105 in 5 years. The annual compound interest rate earned is most nearly:",
  (i7 * 100, "(F/P, i, 5) = 1.6105, so i = 1.6105^(1/5) − 1 = 10.0%."),
  [(math.log(F7 / P7) / n7 * 100, "This takes ln(1.6105)/5, the continuous-compounding rate."),
   ((F7 / P7 - 1) / n7 * 100, "This is the simple-interest rate: 61.05% spread over 5 years."),
   ((F7 / P7 - 1) * 100, "This is the total return over all 5 years, not an annual rate.")],
  f"""\\[(F/P, i, 5) = \\frac{{16{{,}}105}}{{10{{,}}000}} = 1.6105 \\quad\\Rightarrow\\quad i = 1.6105^{{1/5}} - 1 = {i7:.4f}\\]

So \\(i = 10.0\\%\\). The 10% table confirms it: \\((F/P, 10\\%, 5) = {FP(0.10, 5)}\\).""",
  unit="%", fmt=lambda x: f"{x:.1f}")

# =====================================================================
# Cost
# =====================================================================

# 8. Sunk cost in replacement analysis
q(8, "Cost", 3,
  "A grader bought 3 years ago for $80,000 has a book value of $40,000 and could be sold today for $25,000. In an analysis of whether to replace it now, the first cost assigned to keeping the grader is:",
  (25_000, "The relevant value is what the firm gives up by keeping it: its current market value."),
  [(40_000, "Book value is an accounting figure; it doesn't measure what the grader is worth today."),
   (55_000, "This is the loss compared with the purchase price ($80,000 − $25,000), which is a sunk cost."),
   (80_000, "The original price is a sunk cost; it can't be recovered by any decision made now.")],
  """In a replacement study, the existing asset ("defender") is valued at its **current market value**: that's the cash the firm gives up by keeping it (an opportunity cost).

The original cost and the difference between it and the sale price are **sunk costs**: already spent, and the same whichever alternative is chosen, so they are ignored. Book value matters only for taxes.""")

# 9. Straight-line depreciation
B9, S9, n9, t9 = 120_000, 20_000, 8, 5
D9 = (B9 - S9) / n9
BV9 = B9 - t9 * D9
q(9, "Cost", 3,
  "Equipment costs $120,000, has an 8-year life, and has an estimated salvage value of $20,000. With straight-line depreciation, its book value at the end of year 5 is most nearly:",
  (BV9, f"D = (120,000 − 20,000)/8 = $12,500 per year; BV₅ = 120,000 − 5(12,500) = $57,500."),
  [(BV9 - S9, "This subtracts the salvage value again after depreciating down toward it."),
   (B9 - (t9 - 1) * D9, "This is the book value at the end of year 4; five years of depreciation have been taken by the end of year 5."),
   (t9 * D9, "This is the accumulated depreciation after 5 years, not the book value.")],
  f"""**Straight-line depreciation:**

\\[D = \\frac{{B - S}}{{n}} = \\frac{{120{{,}}000 - 20{{,}}000}}{{8}} = \\$12{{,}}500\\ \\text{{per year}}\\]

**Book value** = cost − accumulated depreciation:

\\[BV_5 = 120{{,}}000 - 5(12{{,}}500) = \\${BV9:,.0f}\\]""")

# 10. MACRS
B10 = 50_000
q(10, "Cost", 4,
  "A $50,000 piece of 5-year MACRS property is placed in service. Using the Handbook's MACRS rates (20%, 32%, 19.2%, 11.52%, 11.52%, 5.76%), the depreciation in year 2 is:",
  (B10 * 0.32, "MACRS applies the year-2 rate to the full cost basis: 0.32 × 50,000 = $16,000."),
  [(B10 * 0.192, "This uses the year-3 rate (19.2%)."),
   (B10 / 5, "This is straight-line over 5 years (or the year-1 MACRS amount), not the year-2 MACRS amount."),
   (0.40 * (B10 - 0.40 * B10), "This is plain double-declining balance (40% of the remaining $30,000), without the MACRS half-year convention.")],
  """MACRS depreciation = **rate for that year × original cost basis**. Salvage value is ignored.

\\[D_2 = 0.32(50{,}000) = \\$16{,}000\\]

The six rates sum to 100%. There are six years for "5-year" property because of the half-year convention in years 1 and 6.""")

# 11. Breakeven quantity
FC, VC, price = 45_000, 12, 30
Q11 = FC / (price - VC)
q(11, "Cost", 3,
  "A precast plant has fixed costs of $45,000 per year and variable costs of $12 per unit. Units sell for $30. The breakeven production is most nearly:",
  (Q11, "Q = FC/(price − VC) = 45,000/(30 − 12) = 2,500 units per year."),
  [(FC / (price + VC), "This adds the variable cost to the price instead of subtracting it."),
   (FC / price, "This divides by the price, ignoring the variable cost of each unit."),
   (FC / VC, "This divides by the variable cost instead of the profit per unit.")],
  f"""At breakeven, revenue equals total cost:

\\[pQ = FC + vQ \\quad\\Rightarrow\\quad Q = \\frac{{FC}}{{p - v}} = \\frac{{45{{,}}000}}{{30 - 12}} = {Q11:,.0f}\\ \\text{{units}}\\]

Each unit contributes $18 (its *contribution margin*) toward covering the fixed costs.""",
  unit="units", fmt=lambda x: sig(x, 4) if x >= 1000 else sig(x))

# =====================================================================
# Analyses
# =====================================================================

# 12. Annual worth with unequal lives
iA = 0.10
EUAC_B = 45_000 * AP(iA, 9) + 2_500
EUAC_A = 30_000 * AP(iA, 6) + 4_000
q(12, "Analyses", 5,
  "Two pumps are being compared at 10% interest. Pump A costs $30,000, costs $4,000 per year to operate, and lasts 6 years. Pump B costs $45,000, costs $2,500 per year to operate, and lasts 9 years. Neither has a salvage value. The equivalent uniform annual cost (EUAC) of Pump B is most nearly:",
  (EUAC_B, f"EUAC_B = 45,000(A/P, 10%, 9) + 2,500 = 45,000({AP(iA, 9)}) + 2,500 = $10,310. (Pump A: $10,890, so B is cheaper.)"),
  [(45_000 * AF(iA, 9) + 2_500, "This uses (A/F) instead of (A/P) to annualize the first cost."),
   (45_000 / 9 + 2_500, "This spreads the first cost over 9 years without interest."),
   (45_000 * AP(iA, 6) + 2_500, "This uses Pump A's 6-year life for Pump B.")],
  f"""With **unequal lives**, compare annual worths: each alternative's EUAC repeats over every cycle, so no common study period is needed.

\\[EUAC_B = 45{{,}}000(A/P, 10\\%, 9) + 2{{,}}500 = 45{{,}}000({AP(iA, 9)}) + 2{{,}}500 = \\${EUAC_B:,.0f}\\]

\\[EUAC_A = 30{{,}}000(A/P, 10\\%, 6) + 4{{,}}000 = 30{{,}}000({AP(iA, 6)}) + 4{{,}}000 = \\${EUAC_A:,.0f}\\]

Pump B has the lower annual cost.""")

# 13. Capitalized cost
first, maint, resurf, i13 = 5_000_000, 100_000, 500_000, 0.05
CC = first + maint / i13 + resurf * AF(i13, 10) / i13
ticks13 = [0, 1, 2, 3, 9, 10, 11, 19, 20, 21]
FIGURES["econ-capitalized.svg"] = cash_flow(
    ticks13, {0: -5, **{k: -0.4 for k in ticks13[1:]}, 10: -1.0, 20: -1.0}, scale=85, breaks=(3, 11), width=560,
    labels={0: "$5,000,000", 1: "$100k", 10: "$600k", 20: "$600k"},
    note="$100,000 every year, plus $500,000 more every 10 years, forever; i = 5%")
q(13, "Analyses", 7,
  "A bridge costs $5,000,000 to build, $100,000 per year to maintain, and $500,000 to resurface every 10 years, forever. At 5% interest, its capitalized cost is most nearly:",
  (CC, f"CC = 5,000,000 + 100,000/0.05 + 500,000(A/F, 5%, 10)/0.05 = 5,000,000 + 2,000,000 + {resurf * AF(i13, 10) / i13:,.0f} = ${CC:,.0f}."),
  [(first + maint / i13, "This leaves out the resurfacing."),
   (first + maint / i13 + resurf * PF(i13, 10), "This counts only the first resurfacing, at year 10, but it recurs every 10 years forever."),
   (maint / i13 + resurf * AF(i13, 10) / i13, "This leaves out the $5,000,000 construction cost, which is part of the capitalized cost.")],
  f"""**Capitalized cost** is the present worth of a perpetual project: for a uniform annual amount, \\(P = A/i\\).

* Construction: $5,000,000
* Maintenance: \\(100{{,}}000/0.05 = \\$2{{,}}000{{,}}000\\)
* Resurfacing every 10 years, starting at year 10: first convert to an annual amount with \\((A/F, 5\\%, 10) = {AF(i13, 10)}\\): \\(500{{,}}000({AF(i13, 10)}) = \\${resurf * AF(i13, 10):,.0f}\\) per year, so its capitalized cost is \\({resurf * AF(i13, 10):,.0f}/0.05 = \\${resurf * AF(i13, 10) / i13:,.0f}\\).

\\[CC = 5{{,}}000{{,}}000 + 2{{,}}000{{,}}000 + {resurf * AF(i13, 10) / i13:,.0f} = \\${CC:,.0f}\\]""",
  figure="econ-capitalized.svg")

# 14. Rate of return
P14, A14, n14 = 20_000, 5_000, 6
target = P14 / A14
lo, hi = 0.12, 0.15
i14 = lo + (PA(lo, n14) - target) / (PA(lo, n14) - PA(hi, n14)) * (hi - lo)
q(14, "Analyses", 6,
  "An investment of $20,000 returns $5,000 at the end of each year for 6 years, with no salvage value. Its rate of return is most nearly:",
  (i14 * 100, f"(P/A, i, 6) = 20,000/5,000 = 4.000; between 12% ({PA(lo, n14)}) and 15% ({PA(hi, n14)}), interpolation gives about 13.0%."),
  [(((A14 * n14 - P14) / P14) / n14 * 100, "This is the average simple return: $10,000 profit over 6 years on $20,000, about 8.3% per year."),
   (A14 / P14 * 100, "This divides one year's return by the investment, which ignores that the investment must also be recovered."),
   ((A14 * n14 - P14) / P14 * 100, "This is the total profit as a percentage of the investment, not an annual rate.")],
  f"""The rate of return is the rate that makes the present worth zero:

\\[20{{,}}000 = 5{{,}}000(P/A, i, 6) \\quad\\Rightarrow\\quad (P/A, i, 6) = 4.000\\]

From the tables, \\((P/A, 12\\%, 6) = {PA(lo, n14)}\\) and \\((P/A, 15\\%, 6) = {PA(hi, n14)}\\). Interpolating:

\\[i \\approx 12\\% + \\frac{{{PA(lo, n14)} - 4.000}}{{{PA(lo, n14)} - {PA(hi, n14)}}}(3\\%) = {i14 * 100:.1f}\\%\\]

A calculator's equation solver gives 12.98%.""",
  unit="%", fmt=lambda x: f"{x:.1f}")

# 15. Present worth with salvage
P15, A15, S15, n15, i15 = 100_000, 18_000, 20_000, 10, 0.08
PW15 = -P15 + A15 * PA(i15, n15) + S15 * PF(i15, n15)
q(15, "Analyses", 4,
  "A treatment-plant upgrade costs $100,000 now, saves $18,000 per year for 10 years, and has a $20,000 salvage value at year 10. At 8%, its net present worth is most nearly:",
  (PW15, f"PW = −100,000 + 18,000({PA(i15, n15)}) + 20,000({PF(i15, n15)}) = $30,050."),
  [(-P15 + A15 * PA(i15, n15) + S15 * FP(i15, n15), "This compounds the salvage value with (F/P) instead of discounting it with (P/F)."),
   (-P15 + A15 * PA(i15, n15) + S15, "This adds the salvage value without discounting it from year 10."),
   (-P15 + A15 * n15 + S15, "This adds the cash flows without discounting any of them.")],
  f"""\\[PW = -100{{,}}000 + 18{{,}}000(P/A, 8\\%, 10) + 20{{,}}000(P/F, 8\\%, 10)\\]

\\[PW = -100{{,}}000 + 18{{,}}000({PA(i15, n15)}) + 20{{,}}000({PF(i15, n15)}) = \\${PW15:,.0f}\\]

PW > 0 at the MARR, so the upgrade is economically justified.""")

# 16. Benefit-cost ratio
B16, D16, OM16, C16, i16, n16 = 450_000, 50_000, 80_000, 3_000_000, 0.06, 50
AWcap = C16 * AP(i16, n16)
BC = (B16 - D16) / (AWcap + OM16)
q(16, "Analyses", 6,
  "A levee costs $3,000,000 to build and $80,000 per year to maintain over its 50-year life. It provides $450,000 per year in benefits and causes $50,000 per year in disbenefits (lost farmland). At 6%, the conventional benefit-cost ratio is most nearly:",
  (BC, f"Annual capital cost = 3,000,000({AP(i16, n16)}) = $190,200; B/C = (450,000 − 50,000)/(190,200 + 80,000) = 1.48."),
  [((B16) / (AWcap + OM16 + D16), "This puts the disbenefits in the denominator with the costs; the conventional ratio subtracts them from the benefits."),
   (B16 / (AWcap + OM16), "This leaves out the disbenefits."),
   ((B16 - D16) / AWcap, "This leaves out the annual maintenance cost.")],
  f"""Put everything on the same basis (annual worth at 6%).

**Annual capital cost:** \\(3{{,}}000{{,}}000(A/P, 6\\%, 50) = 3{{,}}000{{,}}000({AP(i16, n16)}) = \\${AWcap:,.0f}\\)

**Conventional B/C:**

\\[\\frac{{B - D}}{{C + O\\&M}} = \\frac{{450{{,}}000 - 50{{,}}000}}{{{AWcap:,.0f} + 80{{,}}000}} = {BC:.2f}\\]

B/C ≥ 1, so the levee is justified. (The *modified* ratio subtracts O&M from the numerator instead; it gives a different number but the same accept/reject decision.)""",
  fmt=lambda x: f"{x:.2f}")

# 17. Incremental rate of return
text_q(17, "Analyses", 6,
  "Two mutually exclusive projects are evaluated with a MARR of 10%. Project A costs $50,000 and has a rate of return of 20%. Project B costs $80,000 and has a rate of return of 16%. The incremental rate of return on the extra $30,000 for B is 12%. Which project should be chosen?",
  [("Project A, because it has the higher rate of return.", False,
    "Ranking by individual ROR can pick the wrong project. The question is whether the extra investment in B earns at least the MARR."),
   ("Neither, because the incremental rate of return is below both projects' rates.", False,
    "Both projects beat the MARR on their own; the incremental ROR only decides between them."),
   ("Project B, because it costs more and so produces more benefit.", False,
    "A larger investment is justified only if the increment earns at least the MARR, not just because it's bigger."),
   ("Project B, because its incremental rate of return (12%) exceeds the MARR (10%).", True,
    "The extra $30,000 earns 12%, more than the 10% available elsewhere, so the larger project is worth it.")],
  """For mutually exclusive alternatives, use **incremental analysis**:

1. Check that the cheaper alternative (A) is acceptable on its own: 20% ≥ 10%. ✓
2. Evaluate the increment (B − A): does the extra $30,000 earn at least the MARR? 12% ≥ 10%. ✓
3. If so, choose the more expensive alternative.

Choose **B**. Its total PW at 10% is higher than A's, even though A has the higher ROR. The same logic applies to incremental B/C ratios.""")

# =====================================================================
# Uncertainty
# =====================================================================

# 18. Expected annual damage
q(18, "Uncertainty", 3,
  "In any year, a town has a 20% chance of a minor flood causing $100,000 in damage and a 5% chance of a major flood causing $1,000,000 in damage. Otherwise there is no flood damage. The expected annual flood damage is:",
  (0.20 * 100_000 + 0.05 * 1_000_000, "E = 0.20(100,000) + 0.05(1,000,000) + 0.75(0) = $70,000."),
  [(0.25 * (100_000 + 1_000_000), "This multiplies the 25% chance of any flood by both damages added together."),
   ((100_000 + 1_000_000) / 2, "This averages the two damage amounts without weighting by probability."),
   (100_000 + 1_000_000, "This adds the damages as if both floods happened every year.")],
  """The **expected value** is the probability-weighted sum of all outcomes:

\\[E[\\text{damage}] = \\sum p_i x_i = 0.20(100{,}000) + 0.05(1{,}000{,}000) + 0.75(0) = \\$70{,}000\\ \\text{per year}\\]

Flood-control benefits are often measured as the reduction in this expected annual damage.""")

# 19. Expected present worth
outcomes = [(0.5, 200_000), (0.3, 50_000), (0.2, -150_000)]
EPW = sum(p * x for p, x in outcomes)
q(19, "Uncertainty", 4,
  "A development project's net present worth depends on demand: $200,000 with probability 0.5, $50,000 with probability 0.3, and −$150,000 with probability 0.2. Its expected present worth is:",
  (EPW, "E[PW] = 0.5(200,000) + 0.3(50,000) + 0.2(−150,000) = $85,000."),
  [(0.5 * 200_000 + 0.3 * 50_000 + 0.2 * 150_000, "This treats the −$150,000 loss as a gain (the sign was dropped)."),
   (sum(x for _, x in outcomes), "This adds the outcomes without probabilities."),
   (0.5 * 200_000 + 0.3 * 50_000, "This leaves out the loss scenario.")],
  f"""\\[E[PW] = 0.5(200{{,}}000) + 0.3(50{{,}}000) + 0.2(-150{{,}}000) = 100{{,}}000 + 15{{,}}000 - 30{{,}}000 = \\$85{{,}}000\\]

Expected PW > 0, so the project is attractive on average, though there is a 20% chance of losing money. That risk is what sensitivity and risk analysis examine.""",
  fmt=lambda x: money(x))

# 20. Minimum expected total cost
options20 = {"No levee": (0, 90_000), "Low levee": (20_000, 40_000), "High levee": (45_000, 10_000)}
totals = {k: c + d for k, (c, d) in options20.items()}
best = min(totals.values())
q(20, "Uncertainty", 5,
  "A city is considering three flood protection options. Their equivalent annual costs and the expected annual flood damage remaining with each are: no levee, $0 cost and $90,000 damage; low levee, $20,000 cost and $40,000 damage; high levee, $45,000 cost and $10,000 damage. The minimum expected total annual cost (cost + expected damage) is:",
  (best, "Totals: none $90,000; low $60,000; high $55,000. The high levee has the minimum expected total, $55,000."),
  [(45_000 + 90_000, "This adds the high levee's cost to the damage expected with no levee; the levee reduces the damage to $10,000."),
   (totals["Low levee"], "This is the low levee's total. The high levee's extra $25,000 of cost avoids $30,000 of expected damage, so it is cheaper overall."),
   (totals["No levee"], "This is the expected damage with no protection, the most expensive option.")],
  f"""Compare **expected total annual cost** = annual cost + expected annual damage:

| Option | Cost | Expected damage | Total |
|---|---|---|---|
| No levee | $0 | $90,000 | $90,000 |
| Low levee | $20,000 | $40,000 | $60,000 |
| High levee | $45,000 | $10,000 | **$55,000** |

Thinking incrementally gives the same answer: going from low to high costs $25,000 more per year but cuts expected damage by $30,000.""")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0))
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    for e in QUESTIONS:
        e["explanation"] = tidy_math(e["explanation"])
    assert len(QUESTIONS) == 20, len(QUESTIONS)
    from collections import Counter
    letters = Counter(next(c["label"] for c in e["choices"] if c["correct"]) for e in QUESTIONS)
    assert all(letters[x] == 5 for x in "ABCD"), letters
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (FIG_DIR / name).write_text(content, encoding="utf-8")
    for e in QUESTIONS:
        if "figure" in e:
            assert (FIG_DIR / e["figure"].split("/", 1)[1]).exists(), e["id"]
    OUT.write_text(json.dumps({"questions": QUESTIONS}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(QUESTIONS)} questions and {len(FIGURES)} figures")
    for e in QUESTIONS:
        right = next(c for c in e["choices"] if c["correct"])
        print(f'{e["id"]}  {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"]}  |  ' +
              "  ".join(c["text"] for c in e["choices"]))


if __name__ == "__main__":
    main()
