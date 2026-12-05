---
{"slug": "construction-3-estimating-controls", "domain": "CONS", "part": 3,
 "title": "Estimating and Earned Value",
 "summary": "Part 3 of the four-part Construction Engineering module: estimate types and accuracy, quantity takeoff, unit costs from crews and productivity, markups, cost indexes, earned value (SV, CV, SPI, CPI, EAC, TCPI), S-curves, progress payments and retainage.",
 "sort_order": 14, "reading_minutes": 19,
 "videos": [],
 "quiz": {"name": "Construction Engineering quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on construction engineering, about 2.5 minutes each"}}
---
This is Part 3 of the four-part Construction Engineering module. Parts 1 and 2 covered how a project is contracted and scheduled; this part covers what it **costs** and how cost and progress are **tracked**. The NCEES specification lists construction estimating and project controls (earned value) as separate topics, but they share one skill: keeping units and time bases straight. Expect short calculations: a volume in cubic yards, a unit cost, a duration from labor-hours, an earned value index.

## 3.1 Types of estimates

Estimates get more accurate as the design develops and more information is available:

| Estimate | When | Based on | Typical accuracy |
|---|---|---|---|
| **Conceptual** (order of magnitude) | feasibility, before design | cost per unit of capacity: $/ft², $/bed, $/lane-mile | −30% to +50% or worse |
| **Preliminary / parametric** | schematic design | major systems and parameters (cost per ft² of wall, per ton of steel) | about ±15–30% |
| **Detailed** (definitive, bid) | completed drawings | quantity takeoff of every item × unit cost, plus markups | about ±5–10% |

![Bar chart of the typical range of actual cost relative to the estimate: conceptual from about −40% to +75%, preliminary from about −20% to +30%, detailed from about −7% to +10%.](/static/figures/cons/les-est-accuracy.svg)

A detailed estimate is built from **direct costs** (labor, material, equipment and subcontracts for each work item) and **indirect costs** (job overhead such as supervision, the field office, temporary utilities, bonds and insurance, then home-office overhead, profit and contingency).

## 3.2 Quantity takeoff

Take off each item in the unit it is bought and paid in. The conversions to know:

| Item | Unit | Notes |
|---|---|---|
| Concrete | yd³ | 27 ft³ per yd³; add 2–5% waste; order in ½ yd³ increments |
| Formwork | ft² of contact area (SFCA) | the area of form touching the concrete; edges of slabs on grade are small |
| Reinforcing steel | lb or tons | bar length × unit weight; #n bar has diameter n/8 in |
| Masonry | units | 8 × 8 × 16 in CMU: 1.125 units per ft² of wall; modular brick about 6.75 per ft² |
| Earthwork | yd³ (bank, loose or compacted) | see Part 4 for swell and shrinkage |
| Paving, drywall, roofing | ft², yd² or "squares" | 1 roofing square = 100 ft² |

Rebar unit weights (ASTM A615) are not in the *FE Reference Handbook*, so know them or take them from the problem: #3 = 0.376, #4 = 0.668, #5 = 1.043, #6 = 1.502 lb/ft. A quick check: weight ≈ 2.67 × (bar number/8)² lb/ft.

> **Example 3.1: footings.** A building has 180 ft of continuous footing, 2 ft wide and 1 ft deep, plus 8 column footings, each 5 ft × 5 ft × 1.5 ft deep. Find the concrete to order with 3% waste and the formwork contact area (side forms only).
>
> \[V = 2(1)(180) + 8(5)(5)(1.5) = 360 + 300 = 660\ \text{ft}^3 = \frac{660}{27} = 24.4\ \text{yd}^3\]
>
> With 3% waste: \(24.4(1.03) = 25.2\) yd³, so **order 25.5 yd³**.
>
> Formwork: the continuous footing has two 1 ft high sides, \(2(180)(1) = 360\) ft² (ends ignored); each column footing has four 5 ft × 1.5 ft sides, \(8(4)(5)(1.5) = 240\) ft². Total **600 SFCA**.

> **Example 3.2: rebar and masonry.** (a) A slab uses 140 #4 bars, each 22 ft long. (b) A wall 120 ft long and 10 ft high is built of 8 × 8 × 16 in CMU, with 5% waste.
>
> (a) \(140(22) = 3{,}080\) ft; \(3{,}080(0.668) = 2{,}057\) lb ≈ **1.03 tons**.
>
> (b) \(120(10) = 1{,}200\) ft²; \(1{,}200(1.125) = 1{,}350\) units; with waste \(1{,}350(1.05) = 1{,}418\), say **1,420 blocks**.

## 3.3 Unit costs, labor-hours and durations

A **unit cost** is the cost per unit of work, built up from the resources:

\[\text{unit cost} = \text{material per unit} + \frac{\text{crew cost per day}}{\text{crew production per day}} + \frac{\text{equipment cost per day}}{\text{production per day}}\]

Productivity is given in one of two forms, and they are reciprocals:

- **Production rate:** units per crew-day or per hour (e.g., 600 blocks per crew-day).
- **Labor (unit) rate:** labor-hours per unit (e.g., 0.15 labor-hours per block).

From a labor rate, the duration of an activity is

\[\text{duration (days)} = \frac{\text{quantity} \times \text{labor-hours per unit}}{\text{crew size} \times \text{hours per day}}\]

The most common error is mixing time bases: an hourly crew cost divided by a daily production, or a total of labor-hours reported as days. Write the units on every number.

> **Example 3.3: masonry duration and labor cost.** The 1,420 blocks of Example 3.2 take 0.15 labor-hours each. A crew of 5 (masons and tenders) works 8-hour days at an average wage of $48/h, including burden.
>
> \[\text{labor-hours} = 1{,}420(0.15) = 213, \qquad \text{duration} = \frac{213}{5(8)} = 5.3\ \text{days} \;\to\; 6\ \text{working days}\]
>
> \[\text{labor cost} = 213(\$48) = \$10{,}224, \qquad \text{or } \frac{10{,}224}{1{,}420} = \$7.20\ \text{per block}\]

## 3.4 Markups and cost indexes

**Markups.** Overhead and profit are usually applied as percentages, and the order matters when they compound:

\[\text{bid} = \text{direct cost} \times (1 + \text{overhead}) \times (1 + \text{profit})\]

if profit is taken on direct cost plus overhead. Contingency covers known unknowns (design growth, quantity uncertainty) and shrinks as the design matures; it is not profit.

> **Example 3.4: bid price.** Direct costs are $1,250,000. Overhead is 10% of direct cost, and profit is 8% of the cost including overhead.
>
> \[\text{bid} = 1{,}250{,}000(1.10)(1.08) = \$1{,}485{,}000\]
>
> Adding 10% + 8% = 18% to the direct cost gives $1,475,000, which leaves out the profit on overhead.

**Cost indexes** (ENR Construction Cost Index, Building Cost Index, RSMeans city indexes) adjust a known cost to another time or place:

\[C_{now} = C_{then}\left(\frac{I_{now}}{I_{then}}\right)\]

> **Example 3.5: escalation.** A similar pump station cost $2.6 million when the index was 10,900. The index is now 13,250.
>
> \[C = 2.6\left(\frac{13{,}250}{10{,}900}\right) = \$3.16\ \text{million}\]

A location index works the same way: multiply a national-average cost by (city index/100).

## 3.5 Earned value

Earned value management compares three cumulative dollar amounts at a status date:

| Term | Meaning |
|---|---|
| **PV** (planned value, BCWS) | budgeted cost of the work **scheduled** to date |
| **EV** (earned value, BCWP) | budgeted cost of the work **performed** to date = % complete × budget |
| **AC** (actual cost, ACWP) | actual cost of the work performed to date |
| **BAC** | budget at completion, the total budget |

Everything is compared with **EV**:

\[SV = EV - PV, \quad SPI = \frac{EV}{PV} \qquad\qquad CV = EV - AC, \quad CPI = \frac{EV}{AC}\]

Positive variances and indexes above 1 are favorable: ahead of schedule, under budget.

![Cumulative cost versus time: the planned value S-curve rises to BAC; at the status date the actual cost curve lies below PV and the earned value curve lies lower still. The gap from PV down to EV is the schedule variance, and the gap from AC down to EV is the cost variance.](/static/figures/cons/les-ev-scurve.svg)

**Forecasting.** The estimate at completion (EAC) depends on what you assume about the remaining work:

| Assumption | EAC |
|---|---|
| Current cost performance continues (the usual FE default) | \(BAC/CPI\) |
| Remaining work will be done at the budgeted rate | \(AC + (BAC - EV)\) |
| Both cost and schedule performance affect the rest | \(AC + \dfrac{BAC - EV}{CPI \times SPI}\) |

Then \(ETC = EAC - AC\) (estimate to complete) and \(VAC = BAC - EAC\) (variance at completion). The **to-complete performance index**, the CPI needed on the remaining work to finish on budget, is

\[TCPI = \frac{BAC - EV}{BAC - AC}\]

> **Example 3.6: monthly status.** A project has BAC = $1,200,000. At month 6, PV = $540,000, EV = $480,000 and AC = $510,000.
>
> \[SV = 480{,}000 - 540{,}000 = -\$60{,}000, \quad SPI = 0.889 \qquad CV = 480{,}000 - 510{,}000 = -\$30{,}000, \quad CPI = 0.941\]
>
> The project is **behind schedule and over budget**.
>
> \[EAC = \frac{1{,}200{,}000}{0.941} = \$1{,}275{,}000, \qquad ETC = 1{,}275{,}000 - 510{,}000 = \$765{,}000, \qquad VAC = -\$75{,}000\]
>
> If the overrun is a one-time event, \(EAC = 510{,}000 + 720{,}000 = \$1{,}230{,}000\). To still finish on budget, the remaining work needs \(TCPI = 720{,}000/690{,}000 = 1.04\).

## 3.6 Cash flow, progress payments and retainage

The **S-curve** of cumulative cost (slow start, steep middle, slow finish) is also the owner's cash-flow forecast. The contractor's cash position lags it, because the contractor pays labor and suppliers before the owner pays the monthly invoice, and because of retainage.

**Progress payments.** Each month the contractor bills the value of work in place (often by percent complete on a schedule of values), plus materials stored on site if the contract allows. The owner withholds **retainage**, typically 5–10%, until substantial completion as security for completing punch-list items:

\[\text{payment due} = (\text{work in place} + \text{stored materials})(1 - \text{retainage}) - \text{previous payments}\]

> **Example 3.7: pay application.** To date: work in place $640,000 and stored materials $40,000. Retainage is 10%, and $430,000 has already been paid.
>
> Earned to date \(= 680{,}000\); retainage \(= 68{,}000\); earned less retainage \(= \$612{,}000\).
>
> Payment due \(= 612{,}000 - 430{,}000 =\) **$182,000**.

## Check yourself

**Check yourself 3.1.** A cast-in-place wall is 90 ft long, 12 ft high and 10 in thick. Find the concrete to order with 4% waste and the formwork contact area for both faces.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(V = 90(12)(10/12) = 900\) ft³ = 33.3 yd³; with waste \(33.3(1.04) = 34.7\), order **35 yd³**. Formwork for both faces: \(2(90)(12) = 2{,}160\) SFCA.
</details>

**Check yourself 3.2.** A project with BAC = $500,000 reports PV = $260,000, EV = $240,000 and AC = $225,000. Is it ahead or behind schedule, over or under budget? Find the EAC if cost performance continues.

<details class="check" markdown="1">
<summary>Show answer</summary>

SV = 240,000 − 260,000 = −$20,000 (SPI = 0.923): **behind schedule**. CV = 240,000 − 225,000 = +$15,000 (CPI = 1.067): **under budget**. \(EAC = 500{,}000/1.067 = \$468{,}750\).
</details>

**Check yourself 3.3.** An estimate of $850,000 was prepared when the cost index was 1,040. The index is now 1,190. What is the updated estimate?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(850{,}000(1{,}190/1{,}040) = \$972{,}600\). Multiply by the ratio new/old, not old/new: costs rise with the index.
</details>

## Key points of Part 3

* Conceptual → preliminary → detailed estimates; accuracy improves from roughly −30/+50% to ±5–10%.
* Concrete in yd³ (27 ft³ each) plus waste; formwork in SFCA; rebar by length × lb/ft; CMU 1.125 per ft².
* Unit cost = material + crew cost/production + equipment cost/production, all on the same time basis.
* Duration = quantity × labor-hours per unit ÷ (crew size × hours per day).
* Markups compound: direct × (1 + OH) × (1 + profit). Cost index: \(C_{now} = C_{then}(I_{now}/I_{then})\).
* SV = EV − PV, CV = EV − AC; SPI = EV/PV, CPI = EV/AC; above 1 is good.
* EAC = BAC/CPI by default; ETC = EAC − AC; VAC = BAC − EAC; TCPI = (BAC − EV)/(BAC − AC).
* Payment due = earned to date × (1 − retainage) − previous payments.

Next: [Part 4, Operations, equipment and safety](/subjects/construction-4-operations-safety/).
