---
{"slug": "mechanics-3-shear-moment", "domain": "MOM", "part": 3,
 "title": "Shear and Moment Diagrams",
 "summary": "Sign conventions, reactions, the load–shear–moment relations, diagram shapes for point, uniform, triangular and couple loads, finding the maximum moment, standard Handbook cases, and overhangs with negative moment.",
 "sort_order": 6, "reading_minutes": 20,
 "videos": [
            {"title": "FE exam practice: shear and moment diagrams", "url": "https://www.youtube.com/watch?v=ITW1II6WlU0", "minutes": 14},
            {"title": "FE exam review: shear and moment diagrams", "url": "https://www.youtube.com/watch?v=alsocOfyH3I", "minutes": 20}],
 "quiz": {"name": "Mechanics of Materials quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mechanics of materials, about 3 minutes each"}}
---
Shear and moment diagrams show the internal shear \(V\) and bending moment \(M\) along a beam. On the FE you will rarely draw a full diagram. Instead you will be asked for the **maximum moment**, its **location**, or the shear or moment at one point, or to pick which sketch matches a loading. The bending stress in Part 4 and the deflection in Part 5 both start from \(M\), so this part is the foundation for both.

## 3.1 Sign convention

Cut the beam and look at a small element between two cuts. The usual convention (the one in the Handbook) is:

![Positive shear and positive moment on a beam element](/static/figures/mom/les-vm-sign.svg)

- **Positive shear:** the internal force acts up on the left face and down on the right face. It tends to turn the element clockwise.
- **Positive moment:** the beam bends concave up (it sags), with compression on top and tension on the bottom.

A simply supported beam under downward loads has positive moment everywhere. A cantilever under downward loads has negative moment (it hogs, with tension on top).

## 3.2 Reactions first

Always find the support reactions before drawing anything. Use \(\Sigma M = 0\) about one support to get the other reaction, then \(\Sigma F_y = 0\), and check with a second moment sum. Replace a distributed load by its resultant (the area under the load) acting at the centroid of that area: the middle for a uniform load, one-third of the way from the large end for a triangle.

## 3.3 Load, shear, and moment relations

With \(w\) the distributed load (downward positive):

\[\frac{dV}{dx} = -w \qquad \frac{dM}{dx} = V\]

In integrated form, these give the fastest way to draw a diagram:

\[V_2 - V_1 = -(\text{load area between 1 and 2}) \qquad M_2 - M_1 = \text{area of the shear diagram between 1 and 2}\]

At a **point load** the shear jumps by the load (down for a downward load). At an **applied couple** the moment jumps by the couple: up for a clockwise couple, moving left to right.

| Load on the segment | Shear diagram | Moment diagram |
|---|---|---|
| None | Constant (horizontal) | Linear |
| Point load \(P\) | Jumps by \(P\) | Kink (change of slope) |
| Uniform \(w\) | Linear, slope \(-w\) | Parabola (2nd degree) |
| Triangular (linearly varying) | Parabola | Cubic |
| Couple \(M_0\) | No change | Jumps by \(M_0\) |

**The maximum moment occurs where the shear crosses zero** (or at a point load or couple where it jumps through zero), because \(dM/dx = V = 0\) there. Check the ends of overhangs and cantilevers too.

## 3.4 Point loads

> **Example 3.1.** A simply supported beam spans 6 m and carries a 30 kN load 2 m from the left support A. Draw the diagrams and find the maximum moment.
>
> \(\Sigma M_A = 0\): \(6R_B = 30(2)\), so \(R_B = 10\) kN and \(R_A = 20\) kN.
>
> The shear is +20 kN from A to the load, then drops by 30 to −10 kN until B.
>
> The moment rises linearly from 0 to \(M = 20(2) = 40\) kN·m under the load (the area of the first shear block), then falls linearly back to 0 at B.

![Load, shear and moment diagrams for a single point load](/static/figures/mom/les-vm-point.svg)

For a load \(P\) at midspan, \(M_{max} = PL/4\). In general, for a load at distance \(a\) from one end and \(b\) from the other, \(M_{max} = Pab/L\).

## 3.5 Uniform loads

> **Example 3.2.** A simply supported beam spans 20 ft and carries 4 kips/ft over its whole length. Find the maximum shear and moment.
>
> Total load 80 kips, so each reaction is 40 kips.
>
> The shear falls linearly from +40 to −40 kips, crossing zero at midspan.
>
> \(M_{max}\) = area of the shear triangle from the support to midspan \(= \tfrac12(10)(40) = 200\) kip·ft, which equals \(wL^2/8 = 4(20)^2/8\).

![Load, shear and moment diagrams for a uniform load](/static/figures/mom/les-vm-uniform.svg)

> **Example 3.3.** A cantilever 10 ft long carries a uniform load of 2 kips/ft. Find the shear and moment at the wall.
>
> \(V = wL = 20\) kips. \(M = -wL^2/2 = -2(10)^2/2 = -100\) kip·ft (negative: the beam hogs, with tension on top).

### Triangular loads and couples

For a load that varies linearly from zero to \(w_0\), the shear is a parabola and the moment a cubic. On a simply supported span with the load rising from zero at one end to \(w_0\) at the other, the reactions are \(w_0L/6\) and \(w_0L/3\), and \(M_{max} = w_0L^2/(9\sqrt3) = 0.0642\,w_0L^2\) at \(x = L/\sqrt3\) from the zero end. For a cantilever with \(w_0\) at the wall, \(M = -w_0L^2/6\).

A concentrated **couple** \(M_0\) at midspan of a simply supported span produces reactions \(M_0/L\), one up and one down, and constant shear. For a clockwise 60 kN·m couple at the middle of a 6 m span, \(R_A = 10\) kN down and \(R_B = 10\) kN up. The moment falls to −30 kN·m just left of the couple, jumps up by 60 to +30 kN·m, and returns to zero at B.

## 3.6 Standard cases from the Handbook

The Handbook's beam tables give the maximum moment (and the deflection, used in Part 5) for common cases. Recognize them on sight:

| Beam and load | \(V_{max}\) | \(M_{max}\) |
|---|---|---|
| Simply supported, center load \(P\) | \(P/2\) | \(PL/4\) at midspan |
| Simply supported, uniform \(w\) | \(wL/2\) | \(wL^2/8\) at midspan |
| Cantilever, end load \(P\) | \(P\) | \(-PL\) at the wall |
| Cantilever, uniform \(w\) | \(wL\) | \(-wL^2/2\) at the wall |

Loads combine by **superposition**: the diagrams for several loads are the sums of the diagrams for each one.

## 3.7 Overhangs and negative moment

When a beam extends past a support, the overhang bends the other way, and the moment over the support is negative. The diagram then has a positive maximum in the span and a negative maximum at the support. Design checks **both**.

> **Example 3.4.** A beam is pinned at A and on a roller at B, 8 m to the right. It carries 10 kN/m from A to B and a 20 kN load at the free end C, 2 m past B. Find the reactions and the largest positive and negative moments.
>
> \(\Sigma M_A = 0\): \(8R_B = 80(4) + 20(10)\), so \(R_B = 65\) kN, and \(R_A = 100 - 65 = 35\) kN.
>
> Shear: +35 at A, decreasing at 10 kN/m to \(35 - 80 = -45\) just left of B, jumping up by 65 to +20, constant to C, where the 20 kN load returns it to zero.
>
> \(V = 0\) at \(x = 35/10 = 3.5\) m, where \(M = \tfrac12(3.5)(35) = 61.25\) kN·m (largest positive).
>
> At B: \(M = -20(2) = -40\) kN·m (largest negative). The moment crosses zero at \(x = 7\) m, which is the **inflection point**.

![Load, shear and moment diagrams for a beam with an overhang](/static/figures/mom/les-vm-overhang.svg)

<div class="watch" markdown="1">
**Watch out:** the largest moment **in absolute value** governs the design. In an overhanging beam that may be the negative moment at the support, not the positive moment in the span.
</div>

## Check yourself

**1.** A simply supported beam spans 12 ft and carries an 18 kip load at midspan. What is the maximum moment?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(M = PL/4 = 18(12)/4 = 54\) kip·ft.
</details>

**2.** A simply supported beam spans 8 m and carries 15 kN/m over its full length. Find the maximum shear and moment.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(V_{max} = wL/2 = 15(8)/2 = 60\) kN at the supports. \(M_{max} = wL^2/8 = 15(8)^2/8 = 120\) kN·m at midspan.
</details>

**3.** A 3 m cantilever carries a 12 kN load at its tip plus a uniform 4 kN/m over its full length. Find the shear and moment at the wall.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(V = 12 + 4(3) = 24\) kN. \(M = -[12(3) + 4(3)^2/2] = -(36 + 18) = -54\) kN·m.
</details>

## Key points of Part 3

- Positive shear turns an element clockwise; positive moment sags (concave up).
- Find the reactions first, replacing distributed loads with their resultants at the centroid.
- \(dV/dx = -w\) and \(dM/dx = V\): the change in \(M\) equals the area of the shear diagram.
- Point loads make the shear jump; couples make the moment jump; uniform loads give linear \(V\) and parabolic \(M\).
- \(M_{max}\) is where \(V = 0\) (or changes sign at a jump), and at cantilever walls and overhang supports.
- Memorize \(PL/4\), \(wL^2/8\), \(PL\) and \(wL^2/2\).
- Overhangs create negative moment over the support; check both signs.
