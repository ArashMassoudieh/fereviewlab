---
{"slug": "statics-3-trusses", "domain": "STAT", "part": 3,
 "title": "Trusses",
 "summary": "Truss assumptions, tension and compression conventions, zero-force members, the method of joints, and the method of sections, which is the fastest route to most FE truss questions.",
 "sort_order": 4, "reading_minutes": 20,
 "videos": [
            {"title": "Civil FE review: force in a truss member by the method of sections", "url": "https://www.youtube.com/watch?v=NYzDPYQ6050", "minutes": 10},
            {"title": "FE exam statics: three truss members by the method of sections", "url": "https://www.youtube.com/watch?v=VVmOwhzkHY8", "minutes": 9}],
 "quiz": {"name": "Statics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on statics, about 3 minutes each"}}
---
Almost every FE exam has a truss question, and it nearly always asks for the force in **one or two members**, not the whole truss. The skill being tested is finding that force in two minutes, so this part focuses on choosing the fastest method.

## 3.1 Truss assumptions

An ideal truss is analyzed with three assumptions:

1. Members are **straight** and connected by **frictionless pins** at their ends (the joints).
2. Loads and reactions are applied **only at joints**.
3. Member weights are neglected, or split half to each end joint.

Together these make every member a **two-force member**: each one carries only an axial force, either **tension** (pulling on the joints) or **compression** (pushing on the joints).

**Sign convention.** Draw every unknown member force as **tension**, pulling away from the joint. A positive answer is tension (T), a negative answer is compression (C). Report the final answer with its label, for example "33.3 kN (C)," because FE answer choices often list both.

**Determinacy.** A plane truss with *m* members, *r* reaction components, and *j* joints is statically determinate (if stable) when

\[m + r = 2j\]

The example truss below has 9 members, 3 reactions, and 6 joints: \(9 + 3 = 12 = 2(6)\). ✓

## 3.2 The example truss

All examples in this part use this truss: three 4 m panels, 3 m deep, pinned at A and on a roller at D. It carries 24 kN at B and 12 kN at C.

![Example truss with loads and a section cut](/static/figures/stat/les-truss-example.svg)

**Reactions first**, treating the whole truss as one rigid body:

\[\sum M_A = 0:\quad D_y(12) - 24(4) - 12(8) = 0 \;\Rightarrow\; D_y = 16\ \text{kN}\]

\[\sum F_y = 0:\quad A_y = 24 + 12 - 16 = 20\ \text{kN} \qquad A_x = 0\]

Each diagonal is the hypotenuse of a 3-4-5 triangle (3 m rise over a 4 m panel, length 5 m). Its force has horizontal and vertical components of \(\tfrac45 F\) and \(\tfrac35 F\).

## 3.3 Zero-force members

Spotting zero-force members first saves time and is itself a common FE question. At an **unloaded joint** (no external load, no support):

- **Rule 1:** if only **two non-collinear members** meet, **both** are zero-force members.
- **Rule 2:** if **three members** meet and **two are collinear**, the **third** is a zero-force member.

![The two zero-force member rules](/static/figures/stat/les-truss-zero.svg)

Zero-force members aren't useless: they brace the truss against buckling and carry load when the loading changes. Under the given loads, though, their force is zero, and you can delete them before you start.

<div class="watch" markdown="1">
**Watch out:** the rules apply only to joints with **no external load or reaction**. In the example truss, joint B has collinear members AB and BC plus vertical BE. But B carries the 24 kN load, so BE is *not* zero-force (it carries 24 kN). If the load were at C only, BE would be a zero-force member.
</div>

## 3.4 Method of joints

Each joint is a concurrent force system with **two** equations, \(\sum F_x = 0\) and \(\sum F_y = 0\). Start at a joint with **at most two unknown** members (usually a support) and work inward.

> **Example 3.1.** Find the forces in AE and AB.
>
> Joint A: \(A_y = 20\) kN up, \(F_{AE}\) along the diagonal toward E (up and right), \(F_{AB}\) to the right. Both are assumed in tension.
>
> \(\sum F_y = 0:\quad 20 + \tfrac35 F_{AE} = 0 \;\Rightarrow\; F_{AE} = -33.3\) kN, so **33.3 kN (C)**
>
> \(\sum F_x = 0:\quad F_{AB} + \tfrac45 F_{AE} = 0 \;\Rightarrow\; F_{AB} = +26.7\) kN, so **26.7 kN (T)**

> **Example 3.2.** Find the force in BE.
>
> Joint B: members BA and BC are horizontal, BE is vertical, and 24 kN acts downward.
>
> \(\sum F_y = 0:\quad F_{BE} - 24 = 0 \;\Rightarrow\; F_{BE} = 24\) kN **(T)**. Also \(F_{BC} = F_{AB} = 26.7\) kN (T).

Use the method of joints when the member asked for is **near a support** or at a simple joint. For members in the middle of a long truss, it means working through several joints in turn, and every step is a chance for an error to carry forward.

**Check yourself 3.1.** Find the forces in members CD and DF of the example truss.

<details class="check" markdown="1">
<summary>Show answer</summary>

Joint D: \(D_y = 16\) kN up, DF goes up and to the left, DC goes to the left.

\(\sum F_y = 0:\quad 16 + \tfrac35 F_{DF} = 0 \;\Rightarrow\; F_{DF} = -26.7\) kN, so **26.7 kN (C)**.

\(\sum F_x = 0:\quad -F_{DC} - \tfrac45 F_{DF} = 0 \;\Rightarrow\; F_{DC} = +21.3\) kN, so **21.3 kN (T)**.
</details>

## 3.5 Method of sections: the FE favorite

Cut the truss into two pieces through **no more than three members** whose forces are unknown, including the member you want. Then treat either piece as a rigid body with **three** equilibrium equations. The trick, as in Part 2, is the moment point:

- To find a **chord** force, take moments about the joint where the **other two** cut members intersect.
- To find a **diagonal** in a parallel-chord truss, use \(\sum F_y = 0\), because the chords are horizontal and drop out.

Each equation then gives one member force directly, without solving any other joint.

> **Example 3.3.** Find the forces in EF, EC, and BC using the section shown (cutting EF, EC, and BC). Use the left piece (joints A, B, E) with counterclockwise moments positive. The forces on it are \(A_y = 20\) kN at A, 24 kN down at B, and the three member forces, each assumed in tension (pulling away from the left piece).
>
> **BC:** EF and EC intersect at E, so take moments about E (4 m right of A, 3 m above BC):
>
> \(\sum M_E = 0:\quad -20(4) + F_{BC}(3) = 0 \;\Rightarrow\; F_{BC} = 26.7\) kN **(T)**. The 24 kN load at B is directly below E and has no moment about it.
>
> **EF:** BC and EC intersect at C (8 m right of A), so take moments about C:
>
> \(\sum M_C = 0:\quad -20(8) + 24(4) - F_{EF}(3) = 0 \;\Rightarrow\; F_{EF} = -21.3\) kN, so **21.3 kN (C)**
>
> **EC:** the chords are horizontal, so use vertical equilibrium. EC points down and to the right, from E toward C, so its vertical component on the left piece is \(-\tfrac35 F_{EC}\):
>
> \(\sum F_y = 0:\quad 20 - 24 - \tfrac35 F_{EC} = 0 \;\Rightarrow\; F_{EC} = -6.67\) kN, so **6.67 kN (C)**

Three member forces, three one-line equations, and no joint-by-joint chain. Notice the pattern that holds for simply supported trusses under downward loads: the **top chord is in compression** and the **bottom chord is in tension**, like the top and bottom of a beam in positive bending. Use it as a quick check on signs.

<div class="watch" markdown="1">
**Watch out:**

- Include **every** external force on the piece you keep, including the reaction and any loads on it, and nothing from the other piece.
- The moment arm of a horizontal member force is the **vertical** distance (here, the 3 m depth), and vice versa.
- If the cut passes through four unknown members, choose a different cut, or find one of the forces first with the method of joints.
</div>

**Check yourself 3.2.** At an unloaded joint, a top-chord member continues straight through and a vertical member meets it from below. What is the force in the vertical? Would your answer change if a load hung from that joint?

<details class="check" markdown="1">
<summary>Show answer</summary>

Zero (Rule 2: two collinear members plus a third at an unloaded joint). With a vertical load P at the joint, \(\sum F_y = 0\) gives a vertical force equal to P (compression if the vertical is below the joint and the load acts downward), so it is no longer zero-force.
</details>

**Check yourself 3.3.** A parallel-chord truss is 6 ft deep. A section cuts a top-chord member, a diagonal, and a bottom-chord member. The left piece carries the left reaction of 15 kips at x = 0 and a 10 kip downward load at x = 8 ft. The diagonal and the bottom chord intersect at the bottom joint at x = 16 ft. Find the top-chord force.

<details class="check" markdown="1">
<summary>Show answer</summary>

Take moments about the bottom joint at x = 16 ft (counterclockwise positive), with the top-chord force assumed in tension, acting to the right at 6 ft above that joint:

\(\sum M = 0:\quad -15(16) + 10(8) - F_{top}(6) = 0 \;\Rightarrow\; F_{top} = -26.7\) kips, so **26.7 kips (C)**. As expected, the top chord is in compression.
</details>

## Key points of Part 3

- Every truss member is a two-force member: pure **tension or compression**. Assume tension; a negative result means compression.
- Check determinacy with \(m + r = 2j\). Find the **reactions first**.
- Look for **zero-force members** at unloaded joints (two non-collinear members; or two collinear plus a third).
- **Method of joints:** two equations per joint; best for members near a support.
- **Method of sections:** cut at most three unknown members. For a chord, take moments about the joint where the other two cut members meet; for a diagonal in a parallel-chord truss, use \(\sum F_y\).
- Under gravity loads on a simple span, the top chord is in compression and the bottom chord in tension.
