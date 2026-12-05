---
{"slug": "structures-2-determinacy-analysis", "domain": "STR", "part": 2,
 "title": "Determinacy and Analysis of Determinate Structures",
 "summary": "Determinacy and stability of beams, trusses and frames; beams with internal hinges; reactions and moment diagrams of determinate frames, including corner moments; three-hinged frames; and truss forces by the method of sections, with zero-force members.",
 "sort_order": 11, "reading_minutes": 26,
 "videos": [
            {"title": "Truss Analysis (FE Exam Review)", "url": "https://www.youtube.com/watch?v=-K-yXDLIWSs", "minutes": 3},
            {"title": "FE Exam: Structural Engineering - Frames Determinacy", "url": "https://www.youtube.com/watch?v=RnVMd1Qe8bY", "minutes": 5}],
 "quiz": {"name": "Structural Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on structural engineering, about 3 minutes each"}}
---
Before analyzing a structure, decide whether statics alone can solve it. A **statically determinate** structure has exactly as many unknown forces as independent equilibrium equations. An **indeterminate** one has more, and needs the compatibility methods of [Part 4](/subjects/structures-4-indeterminate/). An **unstable** one cannot carry load at all. FE questions ask for this classification directly, then use determinate structures for reactions, member forces and moment diagrams. The basic equilibrium and truss methods are reviewed in [Statics](/subjects/statics-3-trusses/), and the shear and moment diagram rules in [Mechanics of Materials](/subjects/mechanics-3-shear-moment/).

## 2.1 Determinacy and stability

Count the unknowns and compare them with the equations available. In each formula, **r** is the number of support reactions (a pin = 2, a roller = 1, a fixed support = 3), and **c** is the number of extra equations from internal hinges or releases.

| Structure | Unknowns | Equations | Determinate if |
|---|---|---|---|
| Beam | r | 3 + c | r = 3 + c |
| Truss | m + r (m = members) | 2j (j = joints) | m + r = 2j |
| Frame | 3m + r | 3j + c | 3m + r = 3j + c |

- Unknowns **less** than equations: **unstable**. The structure is a mechanism.
- Unknowns **equal** to equations: **determinate**, *if* it is also geometrically stable.
- Unknowns **greater** than equations: **indeterminate**, to a degree equal to the difference.

### Where the frame count comes from

The frame formula is easiest to trust if you take the frame apart, as in the figure. Cut every member free at both ends. Each support point counts as a joint too, so the fixed-base portal frame has **m = 3** members (AB, BC, CD) and **j = 4** joints (A, B, C, D).

![Counting the unknowns of a fixed-base portal frame. (a) As built: members 1, 2 and 3, joints A to D, and six reactions, Ax, Ay and MA at A and Dx, Dy and MD at D. (b) Taken apart: each member end carries an axial force N, a shear V and a moment M, so each member has six end forces; the reactions act on joints A and D.](/static/figures/str/les-det-frame-count.svg)

- **Unknowns.** Each member end carries three internal forces: an axial force N, a shear V and a moment M. That gives **6 end forces per member**, plus the **r** support reactions. A fixed support gives 3 (two forces and a moment), a pin 2 and a roller 1. The forces a member puts on a joint are the same forces reversed, so they are not new unknowns.
- **Equations.** Every free body gives three equations: ΣFx = 0, ΣFy = 0 and ΣM = 0. There are m member free bodies and j joint free bodies, so **3m + 3j** equations, plus **c**, one for each moment released by a hinge.

For the fixed-base portal frame:

| Count | Unknowns | Equations |
|---|---|---|
| Members | 6 end forces × 3 members = 18 | 3 per member × 3 = 9 |
| Supports and joints | r = 3 + 3 = 6 | 3 per joint × 4 = 12 |
| Total | **24** | **21** |

There are 24 − 21 = 3 more unknowns than equations, so the frame is **indeterminate to the third degree**.

The formula in the table is the same count, shortened. Each member's own three equations always pair off against three of its six end forces: once three are known, the member's equilibrium gives the other three. Cancel them from both sides and 6m + r against 3m + 3j + c becomes **3m + r against 3j + c**. For the portal frame that is 15 against 12, the same three extra unknowns.

Supports and hinges change the count like this:
- **Pinned bases:** each base gives 2 reactions instead of 3, so r = 4. 3(3) + 4 = 13 against 12: first degree.
- **A pin and a roller:** r = 2 + 1 = 3. 12 against 12: determinate, and stable, because the three reactions are neither parallel nor concurrent.
- **An internal hinge** sets M = 0 at that point, which is one extra equation, so c = 1. Where n members meet at one hinge, c = n − 1. A hinge partway along a member counts as a joint, which splits that member in two. That is why the three-hinged frame in Example 2.1 has m = 4 and j = 5.

A quick cross-check: each **closed loop** of members, counting the ground as one member, is indeterminate to the third degree. Subtract one for each released force or moment. A pinned base releases 1 (the moment), a roller releases 2 and a hinge releases 1. The fixed-base portal frame is one closed loop, so it is 3rd degree. With pinned bases it is 3 − 2 = 1st degree. The three-hinged frame is 3 − 3 = 0: determinate.

Counting is necessary but not sufficient. A structure is also **geometrically unstable** if:
- all its reactions are **parallel**, so it can slide sideways
- all its reactions are **concurrent**, meeting at one point, so it can rotate about that point
- part of it can move as a mechanism (for example, a truss panel without a diagonal)

![Four determinacy cases: (a) a pin and a roller, determinate; (b) a propped cantilever with 4 reactions, indeterminate to the first degree; (c) three rollers with parallel reactions, unstable; (d) a portal frame with fixed bases, indeterminate to the third degree.](/static/figures/str/les-det-cases.svg)

> **Example 2.1: Classifying structures.**
>
> - **Propped cantilever** (fixed end plus roller): r = 4, c = 0. 4 > 3, so it is indeterminate to the **first degree**.
> - **Pratt truss** (shown in Section 2.5): j = 8, m = 13, r = 3. m + r = 16 = 2j, so it is **determinate**. Adding a second diagonal in one panel makes m = 14 and the truss indeterminate to the first degree.
> - **Portal frame with fixed bases** (counted in full above): m = 3, j = 4, r = 6. 3m + r = 15 against 3j = 12, so it is indeterminate to the **third degree**. With pinned bases, r = 4 gives the first degree. With a pin and a roller, r = 3 gives a determinate frame.
> - **Three-hinged frame** (pinned bases, hinge at the crown): m = 4, j = 5, r = 4, c = 1. 3(4) + 4 = 16 = 3(5) + 1, so it is **determinate**.

## 2.2 Beams with internal hinges

An internal hinge carries shear but **no moment**, which gives one extra equation (c = 1). A beam broken into pieces by hinges, called a **Gerber beam** or compound beam, is solved piece by piece. Start with the piece that is simply supported (often one end of the beam is held up by the hinge), then pass its hinge force to the next piece as a point load.

![Gerber beam: pin at A, roller at B (20 ft), hinge at C (25 ft) and roller at D (40 ft), with 2 kips/ft over the whole length. Its moment diagram is zero at the hinge, −100 kip-ft at B and +56.3 kip-ft in each span.](/static/figures/str/les-det-gerber.svg)

> **Example 2.2: Gerber beam.** For the beam above, find the reactions and the moment at B.
>
> Determinacy: r = 4 (A has 2, B and D have 1 each), c = 1, so 4 = 3 + 1 and the beam is determinate.
>
> **Piece CD** (15 ft, held by the hinge and roller D): it is a simple beam, so \(C_y = D_y = 2(15)/2 = 15\) kips.
>
> **Piece ABC** carries 2 kips/ft over 25 ft plus the 15-kip hinge force at C:
> \[\Sigma M_A = 0: \quad 20B_y = 2(25)(12.5) + 15(25) \;\Rightarrow\; B_y = 50\ \text{kips}, \qquad A_y = 50 + 15 - 50 = 15\ \text{kips}\]
>
> Moment at B, from the overhang BC: \(M_B = -[2(5)(2.5) + 15(5)] = -100\) kip-ft. The maximum positive moment in AB is where V = 0, at x = 15/2 = 7.5 ft: \(M = 15(7.5) - 7.5^2 = 56.3\) kip-ft. The moment at the hinge is zero, which is a quick check.

## 2.3 Determinate frames

Find the reactions from the three equilibrium equations for the whole frame, then cut each member and draw its moment diagram as for a beam. At a **rigid corner** with no external moment applied, the moment is continuous: the moment at the top of the column equals the moment at the end of the beam. The diagram simply turns the corner.

![Frame ABCD: pin at A, roller at D, columns 12 ft high, beam 20 ft long, with 1.5 kips/ft on the beam and 10 kips horizontally at B. The beam moment is 120 kip-ft at the corner B, peaks at 147 kip-ft 6 ft from B and is zero at C.](/static/figures/str/les-det-frame.svg)

> **Example 2.3: Pin-and-roller frame.** For the frame above, find the reactions and the moment diagram.
>
> \[\Sigma F_x = 0: \quad A_x = 10\ \text{kips (to the left)}\]
> \[\Sigma M_A = 0: \quad 20D_y = 1.5(20)(10) + 10(12) = 420 \;\Rightarrow\; D_y = 21\ \text{kips}, \qquad A_y = 30 - 21 = 9\ \text{kips}\]
>
> - **Column AB:** only the 10-kip horizontal reaction bends it, so the moment grows linearly from 0 at A to \(10(12) = 120\) kip-ft at B.
> - **Column CD:** the roller gives no horizontal force, so CD carries axial load only and no moment.
> - **Beam BC:** it starts with the corner moment and acts like a simple beam with an end moment: \(M(x) = 120 + 9x - 0.75x^2\). The maximum is where \(dM/dx = 9 - 1.5x = 0\), at x = 6 ft: \(M_{max} = 120 + 54 - 27 = 147\) kip-ft. At C, \(M = 120 + 180 - 300 = 0\), as it must be.

## 2.4 Three-hinged frames and arches

A three-hinged frame or arch has pins at both supports and a hinge at the crown. The four reactions (two at each base) are found from three equilibrium equations plus **M = 0 at the crown hinge**. The horizontal **thrust** H at the bases is what makes arches efficient: it reduces the bending in the members.

> **Example 2.4: Three-hinged frame.** A symmetric frame spans 30 ft with columns 15 ft high, pinned bases and a hinge at midspan of the roof beam. It carries 2 kips/ft over the beam. Find the reactions and the corner moment.
>
> By symmetry, \(A_y = E_y = 2(30)/2 = 30\) kips. Take moments about the crown hinge for the left half (horizontal distance 15 ft, height 15 ft):
> \[30(15) - H(15) - 2(15)(7.5) = 0 \;\Rightarrow\; H = 15\ \text{kips}\]
>
> The corner moment is \(H \times h = 15(15) = 225\) kip-ft, hogging (tension on the outside of the corner). Without the thrust, a simply supported 30 ft beam would carry \(wL^2/8 = 225\) kip-ft at midspan. The thrust moves that moment to the corners and makes it zero at the crown.

## 2.5 Truss member forces

Trusses are pin-connected, loaded only at joints, so every member is a **two-force member** in pure tension or compression.

- **Method of joints:** equilibrium of each joint (ΣFx = 0, ΣFy = 0). Use it when you need many member forces, starting at a joint with only two unknowns.
- **Method of sections:** cut through no more than three members whose forces are unknown, and use the three equilibrium equations on one side. Take moments about the point where two of the cut members meet to find the third directly. This is the fastest way to get one member force, which is what FE questions usually ask for.

**Zero-force members.** Spot these first:
- At an unloaded joint with **two non-collinear** members, both are zero-force members.
- At an unloaded joint with **three members, two of them collinear**, the third is a zero-force member.

![Pratt truss with four 10 ft panels, 10 ft high, and 10-kip loads at L1, L2 and L3. A section cut passes through panel 2, between L1 and L2.](/static/figures/str/les-det-truss.svg)

> **Example 2.5: Method of sections.** For the Pratt truss above, find the forces in members U1U2, L1L2 and U1L2. Also find U2L2 and U1L1.
>
> Reactions: by symmetry, 15 kips at each support. Cut through panel 2 and use the left part.
>
> - **Top chord U1U2:** take moments about L2, where the other two cut members meet: \(F(10) = 15(20) - 10(10) = 200\), so \(F_{U1U2} = 20\) kips, **compression**.
> - **Bottom chord L1L2:** take moments about U1: \(F(10) = 15(10) = 150\), so \(F_{L1L2} = 15\) kips, **tension**.
> - **Diagonal U1L2:** the vertical forces must balance. The left part's shear is 15 − 10 = 5 kips, carried by the diagonal's vertical component: \(F \sin 45^\circ = 5\), so \(F_{U1L2} = 7.07\) kips, **tension**. Pratt diagonals are in tension under gravity load.
> - **U2L2:** joint U2 is unloaded and has three members, two of them collinear (the top chord), so U2L2 is a **zero-force member**.
> - **U1L1:** joint L1 has collinear bottom-chord members and a 10-kip load, so the vertical U1L1 carries exactly **10 kips in tension**. It is not a zero-force member, because the joint is loaded.

## Check yourself

**1.** A beam has a fixed support at A, an internal hinge at B and a roller at C. Is it stable and determinate?

<details class="check" markdown="1">
<summary>Show answer</summary>

r = 3 (fixed) + 1 (roller) = 4, and c = 1 for the hinge. r = 3 + c, so the beam is **determinate**. It is also stable: AB is a cantilever, and BC is held by the hinge and the roller.
</details>

**2.** A plane truss has 8 joints, 14 members and a pin and a roller at its supports. Classify it.

<details class="check" markdown="1">
<summary>Show answer</summary>

m + r = 14 + 3 = 17 and 2j = 16. Since 17 > 16, the truss is **indeterminate to the first degree**, as long as it is geometrically stable.
</details>

**3.** A Pratt truss has four panels of 12 ft, a height of 9 ft, and 8-kip loads at the three interior bottom joints. What is the force in the top chord member in the second panel?

<details class="check" markdown="1">
<summary>Show answer</summary>

Each reaction is 12 kips. Cut through the second panel and take moments about the bottom joint at x = 24 ft: \(F(9) = 12(24) - 8(12) = 192\), so \(F = 21.3\) kips, **compression**.
</details>

## Key points of Part 2

- **Beams:** r vs 3 + c. **Trusses:** m + r vs 2j. **Frames:** 3m + r vs 3j + c. Less = unstable; equal = determinate; more = indeterminate by the difference.
- Counting is not enough: parallel or concurrent reactions, or a mechanism, make a structure geometrically unstable.
- An internal hinge has zero moment and adds one equation. Solve a Gerber beam starting with the simply supported piece, and pass its hinge force to the next piece.
- At a rigid corner with no applied moment, the column-top moment equals the beam-end moment.
- Three-hinged frames: use M = 0 at the crown to find the horizontal thrust H. The corner moment is H × h.
- Method of sections: cut three members, then take moments about the intersection of two to find the third. Find zero-force members first; a loaded joint's "lone" member carries the load.

Next: [Part 3, Deflections and columns](/subjects/structures-3-deflection-columns/).
