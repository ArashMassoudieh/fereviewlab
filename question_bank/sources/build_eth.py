"""Build the Ethics and Professional Practice question bank (question_bank/eth_batch1.json).

Twenty original FE-style scenarios, five per NCEES subtopic. The rules they test
follow the NCEES Model Rules of Professional Conduct (paraphrased); state boards'
own rules govern in practice. Every choice has a rationale, and the correct
answers are spread evenly over A-D.

    python question_bank/sources/build_eth.py
"""

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "question_bank" / "eth_batch1.json"
QUESTIONS = []


def text_q(num, skill, score, stem, choices, explanation):
    """Word choices in display order: [(text, correct, rationale)]."""
    assert sum(c for _, c, _ in choices) == 1 and len(choices) == 4, num
    QUESTIONS.append({
        "id": f"ETH-{num:04d}", "section": "FEC", "domain": "ETH", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
        "choices": [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)],
    })


# =====================================================================
# Codes of ethics
# =====================================================================

text_q(1, "Codes of ethics", 3,
  "Dana, a PE, concludes that a retaining wall in her firm's design will not be safe. Her supervisor, also a PE, disagrees and tells her to release the drawings for construction. What should Dana do?",
  [("Release the drawings, because her supervisor is responsible for the final design.", False,
    "Being overruled doesn't end her obligation; public safety comes first, ahead of loyalty to the employer."),
   ("Resign immediately without explanation.", False,
    "Resigning silently leaves the hazard in place. She must first make the danger known."),
   ("Explain the safety concern and its consequences to her employer and, if overruled while the public is endangered, notify the appropriate authority.", True,
    "This is the sequence the Model Rules expect: raise it with the employer or client, then report to the proper authority if the danger remains."),
   ("Post her concerns anonymously on social media.", False,
    "Going public is not the proper channel. Reports go to the employer or client and then to the appropriate authority.")],
  """The first obligation is to **hold paramount the safety, health, and welfare of the public**. When a licensee's judgment is overruled in a way that endangers the public, the Model Rules expect the licensee to:

1. Notify the employer or client of the possible consequences, and
2. If the danger is not resolved, notify the **appropriate authority** (for example, the building official or the state board).

Silence, quiet resignation, and going to the press all skip this sequence.""")

text_q(2, "Codes of ethics", 2,
  "A contractor whose submittals Raj reviews for a city project offers him two season tickets worth $1,500. What should Raj do?",
  [("Accept, as long as he tells his supervisor afterward.", False,
    "Disclosure after the fact doesn't cure it; the gift is offered by a party whose work he judges."),
   ("Decline the tickets.", True,
    "Licensees must not accept gifts or other valuable consideration from parties dealing with their employer or client in connection with work for which they are responsible."),
   ("Accept, because the tickets won't affect his engineering judgment.", False,
    "The rule doesn't depend on whether the gift actually sways him; even the appearance compromises his independence."),
   ("Accept and share the tickets with his team.", False,
    "Sharing a gift doesn't change who gave it or why.")],
  """The Model Rules bar licensees from **soliciting or accepting** gifts or other valuable consideration from contractors, suppliers, or others dealing with their client or employer in connection with work for which the licensee is responsible.

Raj reviews this contractor's submittals, so he must decline. (Small courtesies such as a working lunch may be allowed by employer policy; $1,500 tickets are not a courtesy.)""")

text_q(3, "Codes of ethics", 4,
  "While designing an addition to a building, Maya, a PE, reviews the original structural drawings sealed by another engineer and finds an error that may make part of the existing roof unsafe. Under the NCEES Model Rules, Maya should:",
  [("Say nothing about the other engineer's work, since criticizing another licensee is prohibited.", False,
    "The rule bars malicious or indiscriminate criticism. A specific error that may affect public safety must be raised."),
   ("Tell the client the other engineer is incompetent and should not be hired again.", False,
    "That injures the other licensee's reputation, which the Model Rules prohibit; the issue is the error, not the person."),
   ("Correct the original drawings herself and reissue them under the other engineer's seal.", False,
    "A licensee may seal only work done under their own responsible charge; she can't alter and reissue another engineer's sealed work."),
   ("Make a reasonable effort to inform the other engineer of the error.", True,
    "The Model Rules require a reasonable effort to inform another licensee whose work is believed to contain an error that may affect public health, safety or welfare.")],
  """Licensees owe obligations to **other licensees**. They may not injure another licensee's reputation maliciously or falsely, or criticize their work indiscriminately. But when a licensee believes another's work contains a material error that may affect public health, safety or welfare, the Model Rules require a **reasonable effort to inform that licensee** (unless that's legally prohibited).

So Maya should tell the other engineer. If the danger is real and isn't addressed, her duty to the public comes first, and she would notify the client and, as appropriate, the authorities.""")

text_q(4, "Codes of ethics", 3,
  "Luis, a PE, is selecting pipe for a county water project. He owns a significant amount of stock in one of the pipe manufacturers. What should he do?",
  [("Disclose his ownership to the county before specifying, and let the county decide how to proceed.", True,
    "Known or potential conflicts of interest must be disclosed to the employer or client, who can then decide."),
   ("Specify that manufacturer's pipe if it is the best product, without mentioning the stock.", False,
    "Even a sound choice must be accompanied by disclosure; the client is entitled to know about the conflict."),
   ("Sell the stock after the project is finished.", False,
    "Selling later does nothing about the conflict while he is making the decision."),
   ("Specify a competitor's pipe to avoid any appearance of favoritism.", False,
    "Avoiding the best product to dodge appearances shortchanges the client, and he still hasn't disclosed the conflict.")],
  """Licensees must **disclose to their employers or clients all known or potential conflicts of interest** that could influence, or appear to influence, their judgment or the quality of their services.

Disclosure lets the client decide (for example, by having someone else make the selection). It doesn't necessarily disqualify Luis.""")

text_q(5, "Codes of ethics", 3,
  "Priya is a PE whose experience is entirely in geotechnical engineering. A client asks her to design and seal the structural steel for a 40-m communications tower as well as its foundation. She should:",
  [("Accept the whole job, because her PE license covers all engineering.", False,
    "Licensure isn't the limit; competence is. Licensees may practice only in areas where they are qualified by education or experience."),
   ("Accept and learn structural steel design as the project proceeds.", False,
    "Learning on a client's safety-critical project is practicing outside her competence."),
   ("Design and seal the foundation, and have a qualified structural engineer design and seal the tower.", True,
    "She may take on a project and coordinate it, as long as each technical part is done and sealed by a licensee competent in that area."),
   ("Decline the entire project.", False,
    "Declining is allowed but not required: she can do the part within her competence and bring in a qualified engineer for the rest.")],
  """Licensees **perform services only in areas of their competence**, meaning where they are qualified by education or experience.

A licensee may accept a larger assignment and coordinate it, provided each technical segment is prepared and sealed by a licensee qualified in that area. Priya should seal only the foundation work.""")

# =====================================================================
# Licensure
# =====================================================================

text_q(6, "Licensure", 2,
  "Which of the following may a PE properly seal?",
  [("Drawings prepared by an engineer intern working under her direct supervision.", True,
    "Work prepared under the licensee's responsible charge (direct control and personal supervision) may be sealed by that licensee."),
   ("Drawings prepared by an outside designer she has never worked with, after a quick review.", False,
    "Sealing work not done under one's responsible charge is 'plan stamping', which the rules prohibit."),
   ("Drawings a client prepared himself, if she agrees with them.", False,
    "Agreement isn't supervision. She didn't prepare or control the work."),
   ("Drawings in a discipline she is not competent in, prepared by her staff.", False,
    "Responsible charge doesn't override competence; she may seal only work within her areas of competence.")],
  """A licensee may seal only documents **prepared by the licensee or under the licensee's responsible charge** (direct control and personal supervision), and only in areas of the licensee's competence.

Unlicensed staff can do much of the work, provided the sealing PE actually directs and supervises it. Reviewing someone else's finished work and sealing it is **plan stamping**, a common ground for discipline.""")

text_q(7, "Licensure", 2,
  "Ken graduated from an ABET-accredited civil engineering program and has just passed the FE exam. Which statement is true?",
  [("He may now offer engineering services to the public on his own.", False,
    "Offering engineering services to the public requires a PE license."),
   ("He may work under the supervision of a PE, but he may not seal documents or practice independently.", True,
    "Passing the FE leads to engineer intern (EI or EIT) status: a step toward licensure, not a license to practice."),
   ("He may seal drawings for projects of limited size.", False,
    "Only licensed professional engineers may seal engineering documents."),
   ("He may use the title 'Professional Engineer' once he has two years of experience.", False,
    "'Professional Engineer' is a protected title that requires licensure, which typically follows about four years of experience and passing the PE exam.")],
  """The usual path to licensure:

**Accredited degree → FE exam → engineer intern (EI/EIT) → about 4 years of qualifying experience → PE exam → PE license**

An EI works under a PE's responsible charge. Only a licensed PE may seal documents, offer engineering services to the public, or use the title "Professional Engineer".""")

text_q(8, "Licensure", 3,
  "Ana is a PE licensed only in Virginia. A client asks her to design a culvert for a site in Maryland. Before offering or performing the work, she must:",
  [("Do nothing extra, because a PE license is valid in every state.", False,
    "Licenses are issued by each state and are valid only in that state."),
   ("Have the Virginia board approve the Maryland project.", False,
    "Virginia's board has no authority over practice in Maryland."),
   ("Have a Maryland contractor co-sign the drawings.", False,
    "A contractor's signature has no bearing on engineering licensure."),
   ("Obtain a Maryland license, typically by comity (endorsement) based on her existing license.", True,
    "Licensure is required in the jurisdiction where the work is done; comity lets a licensee in good standing get licensed in another state without retaking the exams.")],
  """Engineering is licensed **state by state**, under each state's authority to protect its public. A licensee must hold a license in the state where the project is located before offering or practicing engineering there.

Most states grant licenses by **comity** (also called endorsement) to licensees in good standing elsewhere, especially NCEES Record holders.""")

text_q(9, "Licensure", 1,
  "The primary purpose of engineering licensure is to:",
  [("Protect the health, safety, and welfare of the public.", True,
    "States license engineers under their police power, to protect the public from unqualified practice."),
   ("Guarantee engineers higher salaries.", False,
    "Better pay may follow, but that isn't why states license engineers."),
   ("Require membership in a professional society.", False,
    "Licensure is a state function and doesn't depend on society membership."),
   ("Limit competition among engineering firms.", False,
    "Licensure sets minimum qualifications to protect the public, not to restrict competition.")],
  """States regulate engineering under their **police power** to protect the **health, safety, and welfare of the public**. Licensure ensures that people offering engineering services meet minimum standards of education, examination, and experience, and it gives boards a way to discipline those who don't follow the rules.""")

text_q(10, "Licensure", 3,
  "Which of the following is generally NOT a ground for disciplinary action by a state licensing board?",
  [("Negligence or incompetence in the practice of engineering.", False,
    "Negligence and incompetence are standard grounds for discipline."),
   ("Fraud or misrepresentation in obtaining a license.", False,
    "Lying on an application is grounds for revocation."),
   ("Conviction of a felony.", False,
    "Most state laws list a felony conviction as grounds for discipline."),
   ("Charging lower fees than other engineers in the area.", True,
    "Fee levels are a business decision, not a licensing violation. (Lowering fees can't come at the expense of public safety or competence, though.)")],
  """Typical grounds for discipline include **negligence, incompetence, misconduct, fraud or deceit** (including in obtaining a license), **felony convictions**, plan stamping, and practicing on an expired license.

Board actions range from a reprimand or fine to **suspension** or **revocation** of the license. Charging low fees is not a violation in itself.""")

# =====================================================================
# Professional liability (and intellectual property)
# =====================================================================

text_q(11, "Professional liability", 3,
  "In a negligence claim against an engineer, the standard of care is best described as:",
  [("A guarantee that the design contains no errors.", False,
    "Engineers don't guarantee perfection; an error is not automatically negligence."),
   ("The care and skill a reasonably prudent engineer would use in similar circumstances at the same time and place.", True,
    "This is the professional standard of care; breaching it is one element of negligence."),
   ("The highest level of care any engineer could possibly provide.", False,
    "The standard is reasonable, ordinary professional care, not the best conceivable."),
   ("Whatever level of care satisfies the client.", False,
    "Client satisfaction is not a legal standard.")],
  """To prove **negligence**, a plaintiff must show four things:

1. A **duty** owed by the engineer,
2. A **breach** of the standard of care,
3. **Causation**: the breach caused the harm, and
4. **Damages**.

The **standard of care** is what a reasonably prudent engineer would have done under similar circumstances, not perfection.""")

text_q(12, "Professional liability", 4,
  "A state law bars lawsuits over a construction defect filed more than 10 years after the project's substantial completion, even if the defect is not discovered until later. This kind of law is a:",
  [("Statute of limitations.", False,
    "A statute of limitations runs from when the claim arises or is discovered, not from a fixed project date."),
   ("Statute of frauds.", False,
    "The statute of frauds requires certain contracts to be in writing."),
   ("Statute of repose.", True,
    "A statute of repose sets an outside deadline measured from a fixed event (such as substantial completion), regardless of when the injury is discovered."),
   ("Good Samaritan law.", False,
    "Good Samaritan laws protect volunteers who give emergency help.")],
  """Two deadlines limit claims:

* **Statute of limitations:** a period that starts when the injury occurs or is discovered.
* **Statute of repose:** an absolute cutoff measured from a fixed event (typically substantial completion), **whatever** the discovery date.

Repose statutes protect designers and builders from claims decades after a project is finished. The periods vary by state.""")

text_q(13, "Professional liability", 3,
  "An engineering firm designs a pedestrian bridge for a city. The contract says nothing about intellectual property. Who generally owns the copyright in the design drawings?",
  [("The engineering firm that created them.", True,
    "Copyright belongs to the creator (here, the firm whose employees produced the drawings) unless a contract transfers it."),
   ("The city, because it paid for them.", False,
    "Paying for a design gives the client the right to use it for that project, but not ownership of the copyright, unless the contract says so."),
   ("The contractor that builds the bridge.", False,
    "The contractor has no claim to the design's copyright."),
   ("No one; engineering drawings can't be copyrighted.", False,
    "Drawings are original works and are protected by copyright.")],
  """Engineering drawings and specifications are **original works of authorship** protected by copyright, which belongs to the creator (for employees' work, the employer).

Typical contracts grant the client a **license** to use the documents for the project. Clients who want ownership must negotiate it in the contract. Reusing the drawings on another project without permission can infringe the copyright.""")

text_q(14, "Professional liability", 4,
  "Which form of intellectual property is protected only as long as it is kept confidential, and has no fixed expiration?",
  [("Patent.", False,
    "Patents require public disclosure and last a fixed term (about 20 years from filing for a utility patent)."),
   ("Copyright.", False,
    "Copyright protects published and unpublished works for a fixed, long term; secrecy is not required."),
   ("Trademark.", False,
    "Trademarks protect names and logos in public use and last as long as they are used."),
   ("Trade secret.", True,
    "A trade secret (such as a firm's proprietary design method or cost database) is protected as long as reasonable steps keep it secret.")],
  """| Type | Protects | Term |
|---|---|---|
| Patent | Inventions (publicly disclosed) | About 20 years from filing (utility) |
| Copyright | Original works, including drawings and software | Long fixed term |
| Trademark | Names, logos, brands | As long as in use |
| **Trade secret** | **Confidential business information** | **As long as it stays secret** |

Engineers who change jobs may not take or use a former employer's trade secrets.""")

text_q(15, "Professional liability", 2,
  "Professional liability (errors and omissions) insurance for an engineering firm primarily covers:",
  [("Injuries to visitors who slip and fall in the firm's office.", False,
    "That is covered by commercial general liability insurance."),
   ("Claims that the firm's negligent errors or omissions in professional services caused a client or third party a loss.", True,
    "This is exactly what professional liability (E&O) insurance is for."),
   ("Injuries to the firm's own employees on the job.", False,
    "Workers' compensation insurance covers employee injuries."),
   ("A contractor's failure to finish construction.", False,
    "That risk is covered by a performance bond, not the engineer's insurance.")],
  """Firms carry several kinds of coverage:

* **Professional liability (errors and omissions):** negligence in professional services, such as design errors.
* **Commercial general liability:** bodily injury or property damage from the firm's premises and operations.
* **Workers' compensation:** employees' work injuries.

Construction **bonds** (bid, performance, payment) are guarantees the contractor provides, not insurance for the engineer.""")

# =====================================================================
# Contracts and contract law
# =====================================================================

text_q(16, "Contracts and contract law", 3,
  "Which of the following is NOT an essential element of a valid contract?",
  [("An offer and an acceptance.", False,
    "Mutual agreement (an offer and its acceptance) is essential."),
   ("Consideration: something of value exchanged by each party.", False,
    "Consideration is essential."),
   ("A lawful purpose.", False,
    "A contract to do something illegal is void."),
   ("A written document sealed by a professional engineer.", True,
    "Many contracts are valid without any writing, and no contract needs an engineer's seal. Some contracts must be written under the statute of frauds, but a seal is never required.")],
  """A valid contract requires:

1. **Offer and acceptance** (mutual agreement),
2. **Consideration** (each side gives something of value),
3. **Competent parties** (legal capacity), and
4. A **lawful purpose**.

Written contracts are strongly recommended, and some (such as those involving real estate or lasting over a year) must be written under the **statute of frauds**. An engineer's seal belongs on engineering documents, not on contracts.""")

text_q(17, "Contracts and contract law", 4,
  "Under which type of construction contract does the owner carry the most cost risk, with the contractor having the least incentive to control costs?",
  [("Lump sum (fixed price).", False,
    "The contractor carries the cost risk: overruns come out of its profit."),
   ("Unit price.", False,
    "Quantity risk falls on the owner, but the contractor carries the cost risk for each unit."),
   ("Cost plus a percentage of cost.", True,
    "The owner pays all costs, and the contractor's fee grows as costs grow, so the contractor has no incentive to save."),
   ("Guaranteed maximum price (GMP).", False,
    "The contractor absorbs costs above the guaranteed maximum, which limits the owner's risk.")],
  """| Contract type | Who carries cost risk |
|---|---|
| Lump sum (fixed price) | Contractor |
| Unit price | Shared: owner carries quantities, contractor carries unit costs |
| Guaranteed maximum price | Mostly the contractor, above the GMP |
| Cost plus fixed fee | Owner, but the fee doesn't grow with cost |
| **Cost plus percentage** | **Owner, and the fee rewards higher cost** |

Cost-plus-percentage contracts are discouraged, and banned on many public projects, for exactly this reason.""")

text_q(18, "Contracts and contract law", 3,
  "A highway contract requires the contractor to pay the state $5,000 for each day it finishes late. This provision is called:",
  [("Liquidated damages.", True,
    "An agreed amount per day of delay, set in advance as a reasonable estimate of the owner's actual losses."),
   ("Consequential damages.", False,
    "Consequential damages are indirect losses (such as lost business) proven after a breach, not a preset daily rate."),
   ("Retainage.", False,
    "Retainage is a percentage of each progress payment the owner withholds until completion."),
   ("A performance bond.", False,
    "A performance bond is a surety's guarantee that the work will be completed.")],
  """**Liquidated damages** are a fixed sum per day of delay, agreed in the contract because actual delay costs are hard to prove. To be enforceable, the amount must be a **reasonable estimate** of the owner's losses, not a penalty.

**Retainage** (often 5–10% of each payment) and **bonds** are other ways owners protect themselves.""")

text_q(19, "Contracts and contract law", 2,
  "Which bond guarantees that a contractor's subcontractors and suppliers will be paid?",
  [("Bid bond.", False,
    "A bid bond guarantees that the low bidder will sign the contract and provide the required bonds."),
   ("Payment bond.", True,
    "A payment bond protects subcontractors, laborers, and suppliers if the contractor fails to pay them."),
   ("Performance bond.", False,
    "A performance bond guarantees that the work will be completed according to the contract."),
   ("Professional liability insurance.", False,
    "That covers an engineer's negligence, not a contractor's unpaid bills.")],
  """Three bonds are common on public projects; each is issued by a **surety** on the contractor's behalf:

* **Bid bond:** the bidder will enter the contract if it is awarded.
* **Performance bond:** the work will be completed as contracted.
* **Payment bond:** subcontractors and suppliers will be paid. (On public land they can't file liens, so this bond protects them.)""")

text_q(20, "Contracts and contract law", 3,
  "Under which project delivery method does the owner hold a single contract with one entity responsible for both design and construction?",
  [("Design-bid-build.", False,
    "The owner holds separate contracts with the designer and the contractor."),
   ("Construction manager as agent.", False,
    "The CM advises the owner, who still contracts separately with the designer and the builders."),
   ("Design-build.", True,
    "One design-builder holds a single contract for both design and construction, giving the owner single-point responsibility."),
   ("Multiple prime contracts.", False,
    "The owner contracts separately with several trade contractors.")],
  """* **Design-bid-build (traditional):** the owner contracts with the engineer for design, then bids the construction to a separate contractor. The engineer often represents the owner during construction.
* **Design-build:** one contract, one entity responsible for design and construction. This often means faster delivery but less owner control over design details.
* **CM at risk / CM agency:** a construction manager joins early; at risk, it also guarantees the price.""")


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 20, len(QUESTIONS)
    letters = [next(c["label"] for c in e["choices"] if c["correct"]) for e in QUESTIONS]
    assert all(letters.count(x) == 5 for x in "ABCD"), letters
    OUT.write_text(json.dumps({"questions": QUESTIONS}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(QUESTIONS)} questions; answers {''.join(letters)}")


if __name__ == "__main__":
    main()
