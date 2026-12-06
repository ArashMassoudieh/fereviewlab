---
{"slug": "construction-1-administration-drawings", "domain": "CONS", "part": 1,
 "title": "Project Administration and Drawings",
 "summary": "The four-part Construction Engineering module: project administration, scheduling, estimating and earned value, and operations and safety. Part 1 covers delivery methods, contract types, bidding, contract documents, bonds, retainage, changes and delays, liquidated damages, and drawings.",
 "sort_order": 14, "reading_minutes": 19,
 "videos": [],
 "quiz": {"name": "Construction Engineering quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on construction engineering, about 2.5 minutes each"}}
---
Construction Engineering is worth about **4–6 questions** on the FE Civil exam. The NCEES specification lists five topics:

- **project administration:** documents, management, procurement, project delivery methods
- **construction operations and methods:** safety, equipment, productivity analysis, temporary erosion control
- **project controls:** earned value, scheduling, allocation of resources, activity identification and sequencing
- **construction estimating**
- **interpretation of engineering drawings**

Expect a mix of definitions (which bond, which delivery method) and short calculations: a scale reading, a critical path, an earned value index, a truck count.

This module has **four parts**, followed by a 20-question quiz:

1. **Project administration and drawings** (this part)
2. Scheduling and resource allocation
3. Estimating and earned value
4. Operations, equipment and safety

<div class="watch" markdown="1">
**How to study**

1. **Open the *FE Reference Handbook*** to its construction section as you read: CPM scheduling and earned value, with the earthwork and area formulas just before it and the injury incidence rate in the Safety chapter. Productivity, formwork pressure, equipment and the administration topics are not in the Handbook, so learn them here.
2. **Learn who holds which contract.** Most delivery-method and bond questions reduce to drawing the contract lines between owner, designer, contractor and surety.
3. **Read every scale twice.** Engineering and architectural scales are easy to confuse, and the drawing scale is often different for each view.
4. **Try each Check yourself problem** before opening the answer.
</div>

## 1.1 Project delivery methods

A delivery method defines **who contracts with whom** and **when the builder joins** the project.

![Contract lines for design-bid-build, design-build and construction manager at risk: who holds a contract with the owner.](/static/figures/cons/les-admin-delivery.svg)

| Method | Contracts held by owner | Key features |
|---|---|---|
| **Design-bid-build (DBB)** | designer; general contractor | Design is completed, then bid. Award to the lowest responsive, responsible bidder. Sequential, so slowest; the owner warrants the design to the contractor. |
| **Design-build (DB)** | one design-builder | Single point of responsibility for design and construction; allows fast-tracking; less owner control over design details. |
| **CM at risk (CMAR)** | designer; construction manager | The CM advises on cost, schedule and constructability during design, then builds under a **guaranteed maximum price (GMP)**, holding the trade contracts. |
| **CM as agent (CMa)** | designer; CM (advisor); trade contractors | The CM is the owner's paid advisor and carries no cost risk; the owner holds the trade contracts. |
| **Integrated project delivery (IPD)** | one multiparty agreement | Owner, designer and builder share risk and reward under a single contract. |

**Fast-tracking** means starting construction before design is complete. It shortens the schedule but raises the risk of changes. DB and CMAR suit fast-tracking; DBB does not.

## 1.2 Contract types (how the contractor is paid)

| Type | Pay | Best when | Who carries quantity risk |
|---|---|---|---|
| **Lump sum (stipulated sum)** | one fixed price | scope fully defined | contractor |
| **Unit price** | bid unit price × measured quantity | work type known, quantity uncertain (earthwork, paving, piles) | owner |
| **Cost-plus fixed fee** | actual cost + fixed fee | scope unclear, fast-tracked | owner |
| **Cost-plus percentage fee** | actual cost + % of cost | rarely used; no incentive to save | owner |
| **GMP** | cost + fee, capped | CMAR and negotiated work | shared; savings often split |

Under a unit-price contract, bids are compared on the **engineer's estimated quantities**, but payment follows the **actual measured quantities**.

> **Example 1.1: Comparing unit-price bids.** The estimated quantities are 8,000 yd³ of excavation and 900 yd³ of concrete. Bidder X offers $9/yd³ and $420/yd³; bidder Y offers $12/yd³ and $380/yd³.
>
> \[X: 8{,}000(9) + 900(420) = \$450{,}000, \qquad Y: 8{,}000(12) + 900(380) = \$438{,}000\]
>
> Y is the low bidder, even though its excavation price is higher.

**Unbalanced bids** load high unit prices on items expected to overrun (or on early items, to collect cash sooner) and low prices on the rest. A **materially unbalanced** bid, one that may not give the owner the lowest final cost, can be rejected.

## 1.3 Procurement and bidding

- **Competitive bidding** (required for most public work): advertise, issue bid documents, open sealed bids publicly, award to the **lowest responsive, responsible bidder**.
  - *Responsive:* the bid follows the bid documents (signed, bid bond attached, all items priced, addenda acknowledged).
  - *Responsible:* the bidder can do the work (experience, financial capacity, bonding, equipment).
- **Prequalification** screens bidders before bidding; **qualifications-based selection** (QBS) is used to hire designers, with fee negotiated after ranking.
- **Addenda** change the bid documents before bid opening; bidders must acknowledge them.
- **Negotiated contracts** and **best-value** selection weigh price with qualifications and technical proposals.

## 1.4 Contract documents

The contract is the **agreement** plus the documents it incorporates: general and supplementary conditions, specifications, drawings and addenda. When they conflict, the usual **order of precedence** is:

1. Agreement and modifications (change orders)
2. Supplementary (special) conditions
3. General conditions
4. Specifications
5. Drawings (large-scale details over small-scale plans; **written dimensions over scaled ones**)

**Specifications** may be *prescriptive* (method: how to do it) or *performance* (result: what it must achieve). The CSI **MasterFormat** organizes specifications by division (for example, Division 03 Concrete, Division 31 Earthwork).

## 1.5 Bonds, insurance and retainage

| Bond | Guarantees |
|---|---|
| **Bid** | the low bidder will sign the contract and furnish the other bonds (often 5–10% of the bid) |
| **Performance** | the work will be completed according to the contract |
| **Payment** | subcontractors, laborers and suppliers will be paid |
| **Maintenance (warranty)** | defects found during the warranty period will be repaired |

A bond is a **three-party** agreement: the **surety** guarantees the **principal's** (contractor's) obligation to the **obligee** (owner). Insurance, by contrast, is two-party: builder's risk (damage to the work), commercial general liability, workers' compensation and professional liability for designers.

**Retainage** is a percentage of each progress payment (commonly 5–10%) withheld until substantial completion to secure the contractor's performance.

> **Example 1.2: Progress payment.** Work completed to date is worth $640,000. Retainage is 10%, and previous payments total $450,000. The payment due is
>
> \[0.90(640{,}000) - 450{,}000 = \$126{,}000\]

## 1.6 Changes, delays and claims

- **Change order:** a written modification of scope, price or time signed by owner and contractor. A **construction change directive** orders the work before the price is agreed.
- **Differing site conditions:** Type I, conditions differ from those shown in the contract documents; Type II, unusual conditions differ from those normally encountered. The clause lets the contractor recover cost and time instead of pricing every unknown into the bid.
- **Delays:**

| Delay | Cause | Time extension | Extra money |
|---|---|---|---|
| Excusable, **compensable** | owner (late drawings, site access, changes) | yes | yes |
| Excusable, **non-compensable** | neither party (unusually severe weather, strikes) | yes | no |
| **Non-excusable** | contractor | no | no; owes liquidated damages |

**Concurrent delays** (owner and contractor at the same time) usually earn time but no money.

- **Liquidated damages (LD):** a daily amount, agreed in the contract, that estimates the owner's loss for late completion. Courts enforce LDs that are a reasonable pre-estimate, not penalties.

> **Example 1.3: Liquidated damages.** A contract allows 300 days with LDs of $2,000/day. The owner granted a 6-day extension for late design approvals, and the work was finished on day 318.
>
> \[\text{days late} = 318 - (300 + 6) = 12, \qquad LD = 12(\$2{,}000) = \$24{,}000\]
>
> The 6 days of owner delay are compensable, so the contractor can also claim its extra costs for them.

- **Claims** are requests for time or money the parties have not agreed; disputes go to negotiation, mediation, a dispute review board, arbitration and finally litigation.

**Submittals** (shop drawings, product data, samples) show how the contractor will meet the specifications; the designer reviews them for general conformance. **RFIs** (requests for information) ask the designer to clarify the documents. **Closeout** includes the punch list, **substantial completion** (the owner can use the work; retainage reduced and LDs stop), as-built drawings, warranties, O&M manuals and final payment.

## 1.7 Reading engineering drawings

A drawing set is organized by discipline: G (general), C (civil), S (structural), A (architectural), M/E/P (mechanical, electrical, plumbing). Each sheet has a **title block** with the project, sheet number, scale, revision and seal.

**Views:**

- **Plan:** looking down on the work (site plan, floor plan, foundation plan).
- **Elevation:** looking horizontally at a face of the structure.
- **Section:** a cut through the work along a **cutting-plane line**, labeled for example A–A with arrows showing the viewing direction.
- **Detail:** an enlarged view of a small area, at a larger scale.
- **Plan and profile:** for roads and pipelines, the plan view with stations on top and the vertical profile (grades, elevations, inverts) below.

![Standard line types: visible, hidden, center, cutting plane, dimension and break lines.](/static/figures/cons/les-dwg-lines.svg)

### Scales

| Scale type | Typical ratios | Used for |
|---|---|---|
| **Engineering** | 1 in = 10, 20, 30, 40, 50, 60 ft (and multiples) | site, civil, highway plans |
| **Architectural** | 1/8, 1/4, 1/2, 1, 3 in = 1 ft-0 in | buildings and details |
| **Metric** | 1:50, 1:100, 1:200, 1:500 | SI drawings |

Convert carefully: at 1 in = 20 ft, multiply drawing inches by 20 to get feet; at 3/8 in = 1 ft-0 in, divide drawing inches by 0.375 to get feet; at 1:200, multiply drawing millimeters by 200.

> **Example 1.4: Scales.**
>
> - 4.6 in on a 1 in = 20 ft plan: \(4.6(20) = 92\) ft.
> - 5-1/4 in on a 3/8 in = 1 ft-0 in plan: \(5.25/0.375 = 14\) ft.
> - 37 mm on a 1:200 drawing: \(37(200) = 7{,}400\) mm = 7.4 m.
> - A rectangle 2.4 in × 1.8 in on a 1 in = 50 ft plan: \(120\ \text{ft} \times 90\ \text{ft} = 10{,}800\ \text{ft}^2\). Areas scale with the **square** of the scale factor.

Never scale a drawing when a dimension is written: written dimensions govern, and prints may be reduced. Look for "NTS" (not to scale) and for a graphic bar scale, which stays correct when the sheet is enlarged or reduced.

**Common symbols and notation:** north arrow; contour lines (existing dashed, proposed solid); spot elevations; a centerline marked CL; section and detail callouts (detail number over sheet number); rebar called out as quantity, size and spacing (for example #5 @ 12 in o.c.); EL (elevation), INV (invert), TYP (typical), EQ (equal), O.C. (on center).

## Check yourself

**1.** A contract allows 150 days with liquidated damages of $850/day. The contractor was granted a 9-day extension for unusually severe weather and finished on day 171. Find the liquidated damages. Is the contractor owed extra money for the weather days?

<details class="check" markdown="1">
<summary>Show answer</summary>

Days late \(= 171 - (150 + 9) = 12\); \(LD = 12(\$850) = \$10{,}200\).

No: unusually severe weather is excusable but **non-compensable**, so it earns time only.
</details>

**2.** A parking lot measures 3.2 in by 1.5 in on a site plan drawn at 1 in = 60 ft. Find its area in square feet and acres (1 acre = 43,560 ft²).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(3.2(60) = 192\) ft and \(1.5(60) = 90\) ft, so \(A = 192(90) = 17{,}280\ \text{ft}^2 = 17{,}280/43{,}560 = 0.397\) acre.
</details>

**3.** An owner wants contractor input on cost and constructability during design, wants to keep its own separate contract with the architect, and wants a cap on construction cost before construction starts. Which delivery method fits?

<details class="check" markdown="1">
<summary>Show answer</summary>

**Construction manager at risk.** The CM joins during design, the owner keeps a separate designer contract, and the CM commits to a guaranteed maximum price. Design-build would combine the designer and builder; CM as agent gives no price guarantee.
</details>

## Key points of Part 1

- DBB: separate designer and contractor, sequential. DB: one contract. CMAR: CM during design, then a GMP. CMa: advisor only, no risk.
- Lump sum for defined scope; **unit price** when quantities are uncertain; cost-plus when scope is unclear.
- Award public work to the lowest **responsive** (follows the documents) and **responsible** (able to perform) bidder.
- Bid, performance, payment and maintenance bonds; surety, principal and obligee.
- Owner delay: time and money. Neutral delay: time only. Contractor delay: neither, plus liquidated damages.
- \(LD = (\text{actual} - \text{allowed} - \text{extensions}) \times \text{daily rate}\).
- Written dimensions govern; engineering scales are ft per inch, architectural scales are inches per foot; areas scale with the square.

Next: [Part 2, Scheduling and resource allocation](/subjects/construction-2-scheduling/).
