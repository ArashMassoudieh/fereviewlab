---
{"slug": "ethics-3-liability", "domain": "ETH", "part": 3,
 "title": "Professional Liability and Intellectual Property",
 "summary": "Negligence and the standard of care, tort vs. contract claims, limitation periods, insurance and risk-allocation clauses, and the four kinds of intellectual property, including what you may take from a former employer.",
 "sort_order": 2, "reading_minutes": 15,
 "videos": [],
 "quiz": {"name": "Ethics and Professional Practice quiz", "num_questions": 20, "time_limit_minutes": 40,
          "description": "20 FE-style questions on ethics and professional practice, about 2 minutes each"}}
---
Ethics questions ask what you *should* do. Liability questions ask what happens when something goes wrong: who can be held responsible, for how long, and who pays. The FE tests the vocabulary and the basic logic, not case law. Details vary by state, so the exam sticks to the general principles below.

## 3.1 Negligence and the standard of care

Most claims against engineers are for **professional negligence**, a kind of *tort* (a civil wrong). A claimant must show all four elements:

1. **Duty:** the engineer owed a duty of care to the claimant (to a client, and often to the public who use the work).
2. **Breach:** the engineer failed to meet the **standard of care**.
3. **Causation:** that failure actually caused the harm.
4. **Damages:** real loss occurred (injury, property damage, financial loss).

The **standard of care** is what a reasonably prudent engineer, with similar training, would have done in similar circumstances at the same time and place. It is *not* perfection. An honest error that a competent peer could also have made is not negligence. Courts usually establish the standard through **expert testimony** from other engineers.

<div class="watch" markdown="1">
**Watch out:** an engineer does not guarantee results. A design that fails is not automatically negligent, and a design that happens to work can still have been negligent. The question is always whether the engineer met the standard of care.
</div>

Two other routes to liability:

* **Breach of contract:** the engineer failed to do what the contract promised (missed a deliverable, skipped a required service). The claim is limited to the contract's parties. A contract can also *raise* the standard of care (for example, by promising a "best" or "perfect" design), which is why careful engineers avoid warranties and guarantees.
* **Vicarious liability:** a firm is responsible for negligence its employees commit within the scope of their work. The individual engineer who sealed the work can also be named personally.

> **Scenario 3.1.** A retaining wall designed by a licensed engineer cracks after an unusually severe storm. The design used the soil data in the geotechnical report and met the code in force at the time. The owner sues for negligence.
>
> The engineer did what a reasonably prudent engineer would have done: used appropriate data and the applicable code. Without a breach of the standard of care, the negligence claim should fail, even though there was damage. **Meeting the standard of care is the defense; the bad outcome alone does not prove negligence.**

## 3.2 How long can someone sue?

* **Statute of limitations:** the time limit to file a claim, counted from when the injury occurs or is *discovered* (often a few years).
* **Statute of repose:** an absolute cutoff counted from **substantial completion** of the project (often 6–12 years, depending on the state). After it expires, no claim can be brought, even for a defect discovered later.

The repose period protects designers from open-ended liability for old projects. The limitations period protects defendants from stale claims.

**Check yourself 3.1.** A building's hidden design defect is discovered 15 years after completion, in a state with a 10-year statute of repose. Can the owner sue the designer?

<details class="check" markdown="1">
<summary>Show answer</summary>

Generally **no**. The statute of repose runs from substantial completion and bars the claim after 10 years, regardless of when the defect was discovered. (Exceptions such as fraud vary by state.)
</details>

## 3.3 Insurance and risk-allocation clauses

* **Professional liability insurance** (also called *errors and omissions*, E&O) covers claims that arise from professional services: design errors and negligent advice. Policies are usually *claims-made*: they cover claims reported while the policy is in force.
* **Commercial general liability (CGL)** insurance covers bodily injury and property damage from ordinary business operations, such as a visitor slipping in the office. It typically excludes professional errors.

Contracts also shift risk between the parties:

* **Indemnification (hold-harmless) clause:** one party agrees to cover the other's losses from certain claims. Engineers should agree to indemnify only for losses caused by *their own* negligence, not anyone's.
* **Limitation of liability:** caps the engineer's total liability, often at the fee or a fixed amount. Enforceability varies by state, and it usually cannot shield gross negligence or intentional misconduct.

**Good Samaritan laws** in some states protect engineers who volunteer to inspect structures after a declared emergency, such as an earthquake, from liability for ordinary negligence, as long as they act in good faith and without pay.

**Check yourself 3.2.** Which insurance would respond to a claim that an engineer's culvert design was undersized and caused flooding?

<details class="check" markdown="1">
<summary>Show answer</summary>

**Professional liability (errors and omissions)** insurance. The claim arises from a professional design service, which general liability policies normally exclude.
</details>

## 3.4 Intellectual property

| Type | Protects | How long (U.S., general) | How you get it |
|---|---|---|---|
| **Patent** (utility) | A new, useful, non-obvious invention or process | 20 years from filing | Granted by the Patent and Trademark Office after examination |
| **Patent** (design) | The ornamental appearance of an object | 15 years from grant | Granted after examination |
| **Copyright** | Original works of authorship: reports, drawings, software, photos | Life of the author + 70 years (works for hire: 95 years from publication) | Automatic when the work is fixed in a tangible form; registration helps enforcement |
| **Trademark** | Names, logos, and symbols that identify a source of goods or services | Indefinitely, while used and renewed | Use in commerce; registration strengthens it |
| **Trade secret** | Valuable information kept confidential (formulas, methods, client lists) | As long as it stays secret | Reasonable efforts to keep it secret (NDAs, access limits) |

For engineering work:

* **Drawings and specifications** are instruments of the engineer's service. By default the engineer keeps the copyright, and the client gets a license to use them *for that project*. The contract can change this, and clients sometimes negotiate ownership. Reusing plans on another site without permission or the engineer's review raises both copyright and liability issues.
* **Work for hire:** what an employee creates within the job belongs to the employer.
* A patent requires public disclosure in exchange for protection. A trade secret is the opposite: protection lasts only while the information stays confidential.

> **Scenario 3.2.** An engineer leaves Firm A for Firm B. She takes a copy of Firm A's in-house spreadsheet for pump-station design and its client contact list, and plans to use both at Firm B.
>
> The spreadsheet and the client list are Firm A's proprietary information, likely trade secrets, and the spreadsheet is also copyrighted work for hire. Taking and using them is unethical, and it may be illegal. The Model Rules also require licensees not to disclose an employer's or client's confidential information without consent. She may use her own general knowledge, skill, and experience. **She may not take her former employer's documents, files, or confidential data.**

> **Scenario 3.3.** A client asks its engineer to reuse the sealed plans from a completed warehouse for a second warehouse on a different site, without paying for any new design.
>
> The plans were licensed for the first project, and the second site has different soils, loads, and codes. The engineer should not let sealed documents be reused unreviewed. Reuse needs the engineer's agreement, and the engineer must review and adapt the design for the new site, in responsible charge of the new work. **Reusing sealed plans on a new site requires the design engineer's permission and site-specific review.**

**Check yourself 3.3.** A firm develops a new method for grouting tunnel joints and wants to keep it protected indefinitely. Should it patent the method or keep it as a trade secret?

<details class="check" markdown="1">
<summary>Show answer</summary>

A **trade secret** can last indefinitely, as long as the firm keeps the method confidential, but it gives no protection if a competitor independently develops or reverse-engineers it. A **patent** gives strong protection but lasts only 20 years from filing and requires publishing the method. "Indefinitely" points to a trade secret.
</details>

## Key points of Part 3

* Negligence needs duty, breach of the standard of care, causation, and damages.
* The standard of care is what a reasonably prudent engineer would do, not perfection. Avoid warranties that raise it.
* Statute of limitations: from discovery of the injury. Statute of repose: an absolute cutoff from substantial completion.
* E&O insurance covers professional errors; general liability covers ordinary operations.
* Indemnify only for your own negligence. Limitation-of-liability clauses cap exposure but vary by state.
* Patents last 20 years and require disclosure, copyrights are automatic, trademarks protect brands, and trade secrets last while kept secret. Never take a former employer's proprietary files.
