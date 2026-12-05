---
{"slug": "ethics-4-contracts", "domain": "ETH", "part": 4,
 "title": "Contracts and Contract Law",
 "summary": "What makes a contract valid, compensation types and who carries the cost risk, project delivery methods, key clauses, breach and remedies, and bonds. Ends with a module summary and exam strategy.",
 "sort_order": 2, "reading_minutes": 15,
 "videos": [
            {"title": "FE problem: contract law", "url": "https://www.youtube.com/watch?v=bYXacSgSxyQ", "minutes": 4}],
 "quiz": {"name": "Ethics and Professional Practice quiz", "num_questions": 20, "time_limit_minutes": 40,
          "description": "20 FE-style questions on ethics and professional practice, about 2 minutes each"}}
---
Every engineering project runs on contracts: owner–engineer, owner–contractor, contractor–subcontractor. The FE asks about the basic elements, the common contract types, and what happens when someone fails to perform. Specific rules vary by jurisdiction; the principles below are the ones the exam uses.

## 4.1 Elements of a valid contract

A contract is a legally enforceable agreement. It needs all five of these:

1. **Offer:** a definite proposal by one party.
2. **Acceptance:** agreement to the offer's terms. A response that changes the terms is a *counteroffer*, not an acceptance.
3. **Consideration:** something of value exchanged by *each* side (money, services, a promise to act or not act). A promise of a gift has no consideration and is not a contract.
4. **Competent parties:** of legal age and sound mind, and with authority to sign for an organization.
5. **Lawful purpose:** a contract to do something illegal is void.

Oral contracts can be binding, but some contracts must be **in writing** to be enforced (the *statute of frauds*), notably contracts for interests in land and contracts that can't be performed within one year. Engineering agreements should always be written, with a clear scope.

**Check yourself 4.1.** An engineer offers to design a parking lot for $20,000. The owner replies, "Agreed, but for $16,000." Is there a contract?

<details class="check" markdown="1">
<summary>Show answer</summary>

**No.** Changing the price makes the reply a counteroffer, which rejects the original offer. A contract forms only if the engineer accepts the $16,000 counteroffer.
</details>

## 4.2 Compensation types

| Contract type | How the price is set | Who carries the cost risk | Typical use |
|---|---|---|---|
| **Lump sum (fixed price)** | One agreed price for a defined scope | Contractor or engineer | Well-defined scope |
| **Unit price** | Agreed price per unit × measured quantities | Shared: owner takes quantity risk, contractor takes unit-cost risk | Earthwork, paving, pipe by the foot |
| **Cost plus fixed fee** | Actual costs + a set fee | Owner (but the fee doesn't grow with cost) | Uncertain scope, emergencies |
| **Cost plus percentage of cost** | Actual costs + a percentage of them | Owner, fully | Discouraged, and often prohibited on public work, because the more it costs, the more the contractor earns |
| **Guaranteed maximum price (GMP)** | Cost plus fee, up to a ceiling | Contractor above the cap; savings often shared | CM-at-risk and design-build |
| **Time and materials** | Hourly rates + materials, often with a not-to-exceed limit | Owner | Small or open-ended services |
| **Percentage of construction cost** | Engineer's fee = a percentage of construction cost | Owner | Older fee method; creates a conflict, since a costlier design earns more |

<div class="watch" markdown="1">
**Watch out:** the exam likes "which contract gives the contractor no incentive to control cost?" The answer is **cost plus a percentage of cost**. Cost plus a *fixed* fee is better, because the fee stays the same however high the costs go.
</div>

## 4.3 Project delivery methods

* **Design-bid-build (traditional):** the owner hires an engineer to complete the design, then bids it to contractors, usually awarding to the lowest responsive, responsible bidder. There are two separate contracts, and the engineer often represents the owner during construction. It is clear and competitive, but sequential and therefore slower.
* **Design-build:** the owner signs **one contract** with a design-build entity that both designs and builds. It is faster and gives a single point of responsibility, but the owner has less control over design details. The design engineer works for the design-builder, yet still owes the public the same duty of care.
* **Construction manager at risk (CMAR):** a construction manager joins during design, then guarantees a price (usually a GMP) and holds the trade contracts.
* **Agency CM:** the construction manager is the owner's advisor and holds no construction contracts or cost risk.

## 4.4 Key clauses and changes

* **Scope of services:** what is and isn't included. Most disputes start with an unclear scope.
* **Changes and change orders:** a written modification signed by both parties that adjusts scope, price, and time. Verbal instructions should be confirmed in writing.
* **Differing site conditions:** shifts the risk of unexpected subsurface conditions (such as unforeseen rock) to the owner, so bidders don't pad their prices for unknowns.
* **Schedule, delays, and liquidated damages:** liquidated damages are a pre-agreed amount per day of late completion. They must be a reasonable estimate of the owner's actual loss, not a penalty.
* **Termination:** *for cause* (the other party's default) or *for convenience* (the owner may end the contract, paying for work done plus agreed costs).
* **Dispute resolution**, from least to most formal and costly: **negotiation → mediation** (a neutral helps the parties agree; not binding) **→ arbitration** (a neutral decides; usually binding, private, limited appeal) **→ litigation** (court).

> **Scenario 4.1.** During construction, the contractor hits a large rock ledge not shown in the boring logs. The contract contains a differing-site-conditions clause. The owner refuses any extra payment.
>
> The clause exists exactly for this. If the condition differs materially from what the contract documents indicated, the contractor is entitled to an equitable adjustment in price and time, processed as a **change order**. The engineer, if administering the contract, should evaluate the claim fairly rather than simply side with the owner who pays them. **Differing site conditions entitle the contractor to an adjustment through a change order.**

## 4.5 Breach, remedies, bonds, and privity

A **breach** is a failure to perform a contract obligation without a legal excuse. A *material* breach (one that defeats the contract's purpose) allows the other party to terminate. Remedies:

* **Compensatory damages:** the money needed to put the injured party where performance would have put them (for example, the extra cost to hire another contractor).
* **Consequential damages:** indirect losses such as lost profits or lost rent. They are recoverable only if foreseeable, and are often waived by contract.
* **Liquidated damages:** the pre-agreed daily amount (above).
* **Specific performance:** a court orders the party to actually perform. It is rare, used when money can't fix the harm (such as unique property).
* **Punitive damages** are generally *not* available for an ordinary breach of contract.

**Construction bonds**, provided by a surety on public and many private projects:

* **Bid bond:** guarantees the low bidder will sign the contract and furnish the other bonds.
* **Performance bond:** guarantees the work will be completed according to the contract.
* **Payment bond:** guarantees that subcontractors and suppliers will be paid, which matters on public projects where they can't file liens.

**Retainage** is a percentage of each progress payment (often 5–10%) withheld until completion, to secure performance.

**Privity of contract:** only the parties to a contract can enforce it. A subcontractor contracts with the general contractor, not the owner, so the subcontractor generally claims against the GC. (Negligence claims in tort don't require privity.)

**Check yourself 4.2.** Which bond protects a pipe supplier who was never paid by the general contractor on a city water-main project?

<details class="check" markdown="1">
<summary>Show answer</summary>

The **payment bond**. Suppliers and subcontractors usually can't place liens on public property, so the payment bond is their protection.
</details>

**Check yourself 4.3.** A contract states that the contractor will pay $2,000 per day for each day beyond the completion date. What is this clause called, and what makes it enforceable?

<details class="check" markdown="1">
<summary>Show answer</summary>

**Liquidated damages.** It is enforceable when it is a reasonable pre-estimate of the owner's actual losses from delay, which are hard to calculate precisely. If it is far beyond any likely loss, a court may treat it as an unenforceable penalty.
</details>

## Key points of Part 4

* Valid contract: offer, acceptance, consideration, competent parties, lawful purpose. A changed acceptance is a counteroffer.
* Lump sum puts cost risk on the contractor; cost-plus puts it on the owner. Cost plus a percentage of cost is discouraged.
* Design-bid-build: two contracts, sequential. Design-build: one contract. CM at risk: GMP. Agency CM: advisor only.
* Change orders are written. Differing-site-conditions clauses shift unknown-ground risk to the owner.
* Disputes escalate: negotiation, mediation (non-binding), arbitration (usually binding), litigation.
* Bid, performance, and payment bonds. Privity: only the contract's parties can enforce it.

## Module summary: the key rules and terms

| Part | Topic | Rules and terms to know |
|---|---|---|
| 1 | Codes of ethics | Public health, safety, and welfare come first. Practice only in areas of competence. Disclose conflicts of interest; no undisclosed gifts or payment from more than one party for the same work. Keep client and employer information confidential unless the law or public safety requires otherwise. Be truthful and objective in reports and testimony. Report violations to the board. |
| 2 | Licensure | Licensing protects the public. Path: degree, FE (Engineer Intern), experience, PE exam. Seal only work prepared under your responsible charge. A license is issued by each state; comity eases licensure in another state. Boards discipline violations; continuing education (PDH) maintains the license. |
| 3 | Liability and IP | Negligence: duty, breach, causation, damages. Standard of care: a reasonably prudent engineer, not perfection. Statute of limitations from discovery; statute of repose from completion. E&O vs. general liability insurance. Patents (20 years), copyrights, trademarks, trade secrets. |
| 4 | Contracts | Offer, acceptance, consideration, competent parties, lawful purpose. Lump sum vs. unit price vs. cost-plus (avoid cost plus a percentage). DBB, design-build, CMAR. Change orders, differing site conditions, liquidated damages. Bid, performance, and payment bonds. Privity. |

## Exam strategy for Ethics and Professional Practice

1. **Ask who owes what to whom.** Sort the parties first: the public, the client or employer, other engineers, the licensing board. The NCEES Model Rules in the *FE Reference Handbook* organize the duties exactly this way.
2. **Public safety wins every tie.** When a client's wishes conflict with public health, safety, or welfare, the engineer's duty to the public comes first: advise the client, and notify the authorities if the danger is not addressed.
3. **The Model Rules govern, not company policy or "industry practice".** An answer that is common, convenient, or what the boss wants is still wrong if it breaks a rule.
4. **Eliminate answers that break a rule, even if they sound practical**, such as sealing someone else's unchecked work to meet a deadline, accepting a gift from a contractor you inspect, or quietly fixing a colleague's error without telling anyone. Then choose the most direct ethical action among what's left.
5. **Don't overthink.** These questions take about 1–2 minutes. The first reading of the rule usually gives the answer; don't invent facts the question doesn't state.

You've finished the module. **Take the 20-question quiz**: it takes 40 minutes, about 2 minutes per question. Afterward you'll see a full explanation for every question, including why each wrong choice fails.
