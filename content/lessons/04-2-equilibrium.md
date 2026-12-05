---
{"slug": "statics-2-equilibrium", "domain": "STAT", "part": 2,
 "title": "Equilibrium of Rigid Bodies",
 "summary": "Free-body diagrams, support reactions, the 2D equilibrium equations and how to choose a moment point, two- and three-force members, beams with distributed loads, and a brief look at 3D equilibrium.",
 "sort_order": 4, "reading_minutes": 20,
 "videos": [
            {"title": "FE exam review: equilibrium of rigid bodies", "url": "https://www.youtube.com/watch?v=TT8INnI_Rpw", "minutes": 7},
            {"title": "FE exam review: a classic rigid-body equilibrium problem", "url": "https://www.youtube.com/watch?v=Ls3fvzfiQk4", "minutes": 21}],
 "quiz": {"name": "Statics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on statics, about 3 minutes each"}}
---
Equilibrium problems are the backbone of the Statics section: support reactions, cable tensions, and pin forces all come from the same three equations. The FE versions are short, typically one free-body diagram and one or two equations, but they punish a missing force or a wrong moment arm.

## 2.1 The free-body diagram

A **free-body diagram (FBD)** isolates the body and shows **every** external force on it:

1. **Applied loads**: point loads, distributed loads (or their resultants), and applied couples.
2. **Weight**, at the center of gravity, if it is not negligible.
3. **Reactions** at every support or connection you cut away, drawn with the unknowns each support can provide.

Internal forces between parts of the same body never appear. If you're unsure of a reaction's direction, assume one. A negative answer simply means it acts the other way.

## 2.2 Supports and their reactions

A support provides a reaction in each direction in which it **prevents motion**.

![Roller, pin, and fixed supports with their reactions](/static/figures/stat/les-eq-supports.svg)

| Support | Prevents | Unknowns |
|---|---|---|
| Roller, rocker, smooth surface | Motion perpendicular to the surface | 1 force, perpendicular to the surface |
| Cable or link (two-force member) | Motion along the cable or link | 1 force along it (a cable can only pull) |
| Pin or hinge | Translation in any direction | 2 forces (\(A_x\), \(A_y\)) |
| Fixed (built-in) support | Translation and rotation | 2 forces plus a moment (\(A_x\), \(A_y\), \(M_A\)) |

A 2D rigid body has three independent equilibrium equations, so it can be solved by statics alone if it has **three** reaction unknowns that aren't all parallel or all concurrent. A simply supported beam (pin + roller) and a cantilever (one fixed end) are the two standard statically determinate cases.

## 2.3 The equilibrium equations

For a body in equilibrium in 2D:

\[\sum F_x = 0 \qquad \sum F_y = 0 \qquad \sum M_{\text{any point}} = 0\]

**The trick is choosing the moment point.** Take moments about the point where **two unknown forces intersect**. Both drop out of the equation, leaving one unknown that you solve directly. On a simply supported beam, that point is one of the supports.

You may also use two moment equations and one force equation, or three moment equations about three points that aren't on one line. Often that is faster than solving simultaneous equations.

> **Example 2.1.** A 20 ft simply supported beam (pin at A, roller at B) carries a 10 kip point load 5 ft from A and a uniform load of 2 kips/ft over the right 10 ft. Find the reactions.
>
> Replace the uniform load by its resultant: \(2(10) = 20\) kips at 15 ft from A.
>
> \(\sum M_A = 0:\quad B_y(20) - 10(5) - 20(15) = 0 \;\Rightarrow\; B_y = 17.5\) kips
>
> \(\sum F_y = 0:\quad A_y = 10 + 20 - 17.5 = 12.5\) kips
>
> \(\sum F_x = 0:\quad A_x = 0\) (no horizontal loads).
>
> Check with \(\sum M_B = 0\): \(-A_y(20) + 10(15) + 20(5) = -250 + 150 + 100 = 0\). ✓

![Example 2.1 beam](/static/figures/stat/les-eq-beam.svg)

> **Example 2.2.** A 3 m cantilever carries a uniform load of 4 kN/m along its full length and a 6 kN point load at the free end. Find the reactions at the fixed support.
>
> \(\sum F_y = 0:\quad A_y = 4(3) + 6 = 18\) kN upward
>
> \(\sum M_A = 0:\quad M_A = 12(1.5) + 6(3) = 18 + 18 = 36\) kN·m (counterclockwise on the beam, resisting the loads' clockwise tendency).

<div class="watch" markdown="1">
**Watch out:** the **fixed-end moment** is a reaction just like a force. Forgetting \(M_A\) on a cantilever, or reporting the reaction force when the question asks for the moment, are both common wrong answers.
</div>

**Check yourself 2.1.** A 12 ft simply supported beam (pin at A, roller at B) carries a load that increases linearly from 0 at A to 300 lb/ft at B. Find the reactions.

<details class="check" markdown="1">
<summary>Show answer</summary>

Resultant: \(\tfrac12(300)(12) = 1{,}800\) lb, at \(\tfrac23(12) = 8\) ft from A.

\(\sum M_A = 0:\quad B_y = 1800(8)/12 = 1{,}200\) lb. Then \(A_y = 1800 - 1200 = 600\) lb.

The support nearer the heavy end carries more: two-thirds of the total.
</details>

## 2.4 Two-force and three-force members

A **two-force member** has forces applied at only two points and no loads in between. For equilibrium, the two forces must be **equal, opposite, and collinear**: they act along the line joining the two points. Straight links, struts, cables, and every truss member are two-force members. Recognizing one gives you the force's **direction** for free and removes an unknown.

A **three-force member** in equilibrium has three forces that are either **concurrent** (their lines of action meet at one point) or all **parallel**. That fact often fixes the direction of a pin reaction without any algebra.

> **Example 2.3.** A horizontal 4 m beam AB is pinned to a wall at A and held up by a cable from B to point C on the wall, 3 m above A. A 10 kN load hangs at B. Ignore the beam's weight. Find the cable tension and the pin reaction at A.
>
> The cable runs along a 3-4-5 triangle. Its vertical component is \(\tfrac35 T\) and its horizontal component is \(\tfrac45 T\).
>
> \(\sum M_A = 0:\quad \tfrac35 T(4) - 10(4) = 0 \;\Rightarrow\; T = 16.67\) kN
>
> \(\sum F_x = 0:\quad A_x = \tfrac45(16.67) = 13.33\) kN (pushing away from the wall)
>
> \(\sum F_y = 0:\quad A_y = 10 - \tfrac35(16.67) = 0\)
>
> The three-force rule predicted this: the load and the cable both pass through B, so the pin force at A must also point at B, along the beam, with no vertical component.

![Example 2.3 beam and cable](/static/figures/stat/les-eq-boom.svg)

## 2.5 Overhangs and negative reactions

When a load sits beyond a support (an **overhang**), the far support may have to pull **down**. Solve with the usual equations. A negative result means the reaction acts opposite to your assumed direction, and that is a correct answer, not an error.

**Check yourself 2.2.** An 8 m beam has a pin at A (x = 0) and a roller at B (x = 6 m). A 12 kN load acts at the free end (x = 8 m). Find both reactions.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\sum M_A = 0:\quad B_y(6) - 12(8) = 0 \;\Rightarrow\; B_y = 16\) kN upward.

\(\sum F_y = 0:\quad A_y = 12 - 16 = -4\) kN, so **4 kN downward**. The pin at A holds the beam down while B acts as the fulcrum.
</details>

## 2.6 Equilibrium in 3D

In 3D there are **six** equations:

\[\sum F_x = \sum F_y = \sum F_z = 0 \qquad \sum M_x = \sum M_y = \sum M_z = 0\]

Supports supply more unknowns: a ball-and-socket gives three forces, and a fixed support gives three forces and three moments. FE 3D problems are usually limited to:

- A point (particle) held by **three cables**: write each tension as \(T\mathbf{u}\) and solve \(\sum\mathbf{F} = 0\).
- A body where moments about **one axis** eliminate most unknowns. Moments about an axis that passes through several unknown forces remove all of them.

Treat these as you would 2D problems: choose the axis that cuts through the most unknowns.

## 2.7 A routine for every equilibrium problem

1. Draw the FBD. Replace distributed loads with resultants.
2. Count unknowns: three or fewer in 2D means statics alone will do.
3. Take moments about the point where two unknowns meet.
4. Use \(\sum F_x\) and \(\sum F_y\) for the rest.
5. Check with one equation you didn't use.

**Check yourself 2.3.** A uniform 5 m ladder weighing 200 N leans against a smooth (frictionless) wall, with its base on the floor 3 m from the wall, so the top touches the wall 4 m up. Find the wall reaction and the friction force the floor must supply.

<details class="check" markdown="1">
<summary>Show answer</summary>

The smooth wall pushes horizontally (\(N_w\)). The weight acts at the ladder's midpoint, 1.5 m horizontally from the base.

\(\sum M_{base} = 0:\quad N_w(4) - 200(1.5) = 0 \;\Rightarrow\; N_w = 75\) N.

\(\sum F_x = 0\): the floor friction is **75 N** toward the wall. \(\sum F_y = 0\): the floor normal force is 200 N. (Part 6 asks whether friction can actually provide 75 N.)
</details>

## Key points of Part 2

- The FBD shows **every external** force: loads, weight, and the reactions of each removed support.
- Roller: 1 unknown. Pin: 2. Fixed: 3, including a **moment**.
- Three equations in 2D; take moments where **two unknowns intersect** to solve one unknown at a time.
- Replace distributed loads with their resultants for reactions.
- Two-force members carry force **along the line between their ends**; three forces in equilibrium are **concurrent or parallel**.
- A negative reaction just means the opposite direction.
- In 3D, six equations; pick moment axes that cut through the unknowns.
