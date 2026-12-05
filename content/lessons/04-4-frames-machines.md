---
{"slug": "statics-4-frames", "domain": "STAT", "part": 4,
 "title": "Frames, Machines, and Cables",
 "summary": "Structures with multi-force members: finding two-force members first, taking a frame apart at its pins, simple machines such as pliers, and cables carrying concentrated loads.",
 "sort_order": 4, "reading_minutes": 20,
 "videos": [{"title": "FE Exam Review Series | Statics Section - Frames", "url": "https://www.youtube.com/watch?v=Lzq-rgRsE-I", "minutes": 5}],
 "quiz": {"name": "Statics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on statics, about 3 minutes each"}}
---
Part 3 treated trusses, where every member carries only axial force. Many real structures and mechanisms are not like that. A beam with a load in the middle, a crane boom, or the handle of a pair of pliers carries forces at several points, and those forces are not along the member. This part reviews how to solve those structures, which the FE calls **frames** (rigid structures) and **machines** (mechanisms that transmit and multiply force). It ends with cables carrying concentrated loads.

## 4.1 Frames vs. trusses

| | Truss | Frame or machine |
|---|---|---|
| Members | All **two-force members** | At least one **multi-force member** |
| Loads | Applied only at joints | Applied anywhere along members |
| Member forces | Axial (tension or compression) | Axial force, shear, and bending |
| Method | Joints or sections | Take the structure apart, one member at a time |

A **two-force member** has forces at exactly two points (usually pins) and nothing in between: no applied load and no self-weight. For it to be in equilibrium, the two forces must be **equal, opposite, and along the line joining the two points**. That one fact replaces two unknowns (an x and a y component) with one (the force magnitude along a known direction).

A **multi-force member** has forces at three or more points, or a load or couple between its ends. The pin forces on it can point in any direction, so each pin contributes two unknowns, \(C_x\) and \(C_y\).

<div class="watch" markdown="1">
**Watch out:** a member that is pinned at both ends is a two-force member **only if nothing else acts on it**. A load in its middle, or a third pin, makes it a multi-force member, and assuming the force follows the member's line will give a wrong answer.
</div>

## 4.2 The method

1. **Spot the two-force members first.** Draw their forces along the member, with a guessed sense (tension or compression).
2. **Try the whole structure.** Draw a free-body diagram (FBD) of everything and write the three equilibrium equations. If there are only three support unknowns, you can find them all now.
3. **Take it apart.** Draw an FBD of each multi-force member. At every pin connecting two members, the forces on the two members are **equal and opposite** (Newton's third law). Use the same symbols, \(C_x\) and \(C_y\), with opposite arrows on the two FBDs.
4. **Choose moment centers cleverly.** Sum moments about a pin that has two unknowns on that FBD, so they drop out and you solve for one unknown at a time.

A frame that is not rigid without its supports, such as an A-frame or a three-hinged arch, can have **four** support unknowns. The whole-structure FBD then gives only three equations, and you need one more from a member FBD.

## 4.3 A wall bracket with a strut

![A horizontal beam ABD pinned to a wall at A and supported at B by a diagonal strut from C on the wall, 1.5 m below A. B is 2 m from the wall, D is 4 m from the wall, and a 6 kN load acts at D.](/static/figures/stat/les-frame-strut.svg)

> **Example 4.1.** Beam ABD is pinned to the wall at A and supported by strut BC, which is pinned at both ends. Find the force in the strut and the reaction at A.
>
> Strut BC has pins at B and C and no load between them, so it is a **two-force member**. Its force acts along BC. The strut runs 2 m horizontally and 1.5 m vertically, so it is 2.5 m long, and its components are \(\tfrac{4}{5}F\) horizontally and \(\tfrac{3}{5}F\) vertically.
>
> FBD of the beam, with moments about A (this eliminates \(A_x\) and \(A_y\)):
>
> \[\textstyle\sum M_A = 0:\quad \tfrac{3}{5}F_{BC}(2) - 6(4) = 0 \quad\Rightarrow\quad F_{BC} = 20\ \text{kN (compression)}\]
>
> The strut pushes B up and away from the wall, with 16 kN horizontal and 12 kN vertical. Then:
>
> \[\textstyle\sum F_x = 0:\ A_x = -16\ \text{kN}\qquad \sum F_y = 0:\ A_y = 6 - 12 = -6\ \text{kN}\]
>
> The negative signs mean A pulls the beam **toward the wall and down**. A force of 20 kN in the strut to support a 6 kN load is typical: shallow struts carry large forces.

## 4.4 Taking a frame apart: the A-frame

![An A-frame: members AC and BC pinned together at the apex C, 4 ft high, with A and B pinned to the ground 6 ft apart. A 900 lb load acts at D, the midpoint of AC.](/static/figures/stat/les-frame-aframe.svg)

> **Example 4.2.** Members AC and BC are pinned at C, and both are pinned to the ground (A and B). A 900-lb load acts at D, the midpoint of AC. Find the force at pin C and the reactions at A and B.
>
> **Two-force member?** BC has pins at B and C and nothing else, so yes, its force is along BC. AC carries the load at D, so it is a multi-force member. (The whole frame has four support unknowns, so it can't be solved from the whole FBD alone.)
>
> BC rises 4 ft over 3 ft (a 3-4-5 triangle). If BC is in compression with force \(F\), it pushes on AC at C with components \(0.6F\) toward A (to the left) and \(0.8F\) upward.
>
> FBD of AC, with moments about A (the moment arm of each component is the perpendicular distance from A):
>
> \[\textstyle\sum M_A = 0:\quad 0.8F(3) + 0.6F(4) - 900(1.5) = 0 \quad\Rightarrow\quad 4.8F = 1{,}350,\ F = 281\ \text{lb}\]
>
> \[\textstyle\sum F_x = 0:\ A_x = 0.6F = 169\ \text{lb (right)}\qquad \sum F_y = 0:\ A_y = 900 - 0.8F = 675\ \text{lb (up)}\]
>
> At B, the strut's force on the ground pin is equal and opposite: \(B_x = 169\) lb to the left and \(B_y = 225\) lb up.
>
> **Check** with the whole frame: \(A_y + B_y = 675 + 225 = 900\) lb, and \(A_x + B_x = 0\). ✓

The check at the end is worth the 20 seconds. The whole-structure equations are independent of the member-by-member work, so they catch sign errors.

## 4.5 Machines

A **machine** transmits an input force (effort) into an output force (load) through multi-force members. The FE favorites are pliers, tongs, clamps, and toggle linkages. The approach is the same: take it apart and sum moments about the pins.

![Pliers: two members cross at pin O. The object is gripped 30 mm from O; the hand applies force P on each handle 90 mm from O.](/static/figures/stat/les-frame-pliers.svg)

> **Example 4.3.** A hand squeezes the pliers with \(P = 100\) N on each handle, 90 mm from the pin. The object is 30 mm from the pin. Find the gripping force and the pin force.
>
> FBD of one member (one jaw plus the opposite handle). Moments about the pin O:
>
> \[Q(30) = 100(90) \quad\Rightarrow\quad Q = 300\ \text{N}\]
>
> The **mechanical advantage** is \(b/a = 3\). Both P and the object's reaction on the jaw act in the same direction on this member, so the pin carries their sum: \(100 + 300 = 400\) N.

The pin force is the one people forget. It isn't the difference of the two forces, because the hand and the object push on opposite sides of the pin.

## 4.6 Cables with concentrated loads

A flexible cable carries only **tension along its length**. Between loads it is straight. Treat each segment as a two-force member, and each load point as a joint. Because the horizontal loads are zero, the **horizontal component of tension, H, is the same in every segment**.

The standard approach:

1. Use the **whole cable** to find the vertical support reactions (moments about one support).
2. Cut the cable at a point whose sag is known, and take moments about that point for one side. This gives H.
3. Use H to find any other sag or segment tension. The tension is largest where the cable is steepest, usually at a support.

![A cable spans 12 m between supports A and D at the same level. Loads of 10 kN at B and 6 kN at C are at the third points. The sag at B is 2 m; the sag at C is unknown.](/static/figures/stat/les-frame-cable.svg)

> **Example 4.4.** Find the sag at C and the maximum tension.
>
> Whole cable, moments about A: \(D_y(12) = 10(4) + 6(8)\), so \(D_y = 7.33\) kN and \(A_y = 16 - 7.33 = 8.67\) kN.
>
> Cut at B, left part, moments about B: \(A_y(4) - H(2) = 0\), so \(H = 17.33\) kN.
>
> Cut at C, right part, moments about C: \(D_y(4) - H\,y_C = 0\), so \(y_C = 29.33/17.33 = 1.69\) m.
>
> Segment AB is steepest, so it carries the maximum tension: \(T_{AB} = \sqrt{17.33^2 + 8.67^2} = 19.4\) kN.

## Check yourself

**Check yourself 4.1.** In the A-frame of Example 4.2, the 900-lb load is moved to the apex pin C. What is the force in each member?

<details class="check" markdown="1">
<summary>Show answer</summary>

Now neither member has a load between its pins, so **both are two-force members** (the frame acts as a two-bar truss). By symmetry the forces are equal, and at C: \(2(0.8F) = 900\), so \(F = 562.5\) lb, **compression** in each.
</details>

**Check yourself 4.2.** A pair of tongs has its handle grip 3.5 in from the pin and its jaws 0.875 in from the pin. A hand applies 25 lb. Find the gripping force and the pin force.

<details class="check" markdown="1">
<summary>Show answer</summary>

Gripping force \(= 25(3.5/0.875) = 100\) lb. Pin force \(= 25 + 100 = 125\) lb.
</details>

**Check yourself 4.3.** A cable spans 12 m with equal 10-kN loads at the third points, and each load point sags 2 m. Find H and the maximum tension.

<details class="check" markdown="1">
<summary>Show answer</summary>

By symmetry each support carries 10 kN vertically. Moments about the first load point for the left part: \(10(4) = H(2)\), so \(H = 20\) kN. The middle segment is horizontal with \(T = 20\) kN. The end segments carry the maximum: \(T = \sqrt{20^2 + 10^2} = 22.4\) kN.
</details>

## Key points of Part 4

* **Find two-force members first.** Their force is along the line joining their two pins.
* Take multi-force structures apart. Pin forces are **equal and opposite** on the two members they connect.
* Sum moments about a point that eliminates two unknowns. Check with the whole-structure equations.
* Machines: output/input = ratio of moment arms. The pin carries the forces from both sides.
* Cables: H is constant. Find it by cutting at a point of known sag. Maximum tension is in the steepest segment.
