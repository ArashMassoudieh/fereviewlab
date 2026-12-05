---
{"slug": "structures-3-deflection-columns", "domain": "STR", "part": 3,
 "title": "Deflections and Column Analysis",
 "summary": "Deflection of determinate beams by the Handbook tables and superposition, the unit load (virtual work) method for trusses and frames, serviceability limits, and column effective length, slenderness, and the elastic–inelastic limit.",
 "sort_order": 11, "reading_minutes": 22,
 "videos": [{"title": "Civil PE/FE Exam - Structural - How to Find the Deflection and Deflection Angle on a Beam", "url": "https://www.youtube.com/watch?v=8Ft2R0zADwQ", "minutes": 9}],
 "quiz": {"name": "Structural Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on structural engineering, about 3 minutes each"}}
---
Part 2 found the forces in determinate structures. This part asks how far they move and when a compression member buckles. Two spec items are covered here: **deflection of statically determinate beams, trusses, and frames**, and **column analysis (buckling, boundary conditions)**.

[Mechanics of Materials, Part 5](/subjects/mechanics-5-deflection-columns/) already reviewed the elastic curve, the four basic Handbook beam cases and Euler's formula. This part builds on it in three ways. It uses more of the Handbook's beam table, it adds the unit load method for trusses and frames, and it treats columns the way a designer does: effective length, the weak axis, bracing and the elastic–inelastic limit.

## 3.1 Beam deflections from the Handbook table

The *FE Reference Handbook* has a table of simply supported and cantilever beams with deflection, slope and moment formulas. It's in the Mechanics of Materials chapter, not the Civil chapter. On the exam, almost every beam deflection question is one of these cases, or the sum of two of them.

| Case | Maximum deflection | Where |
|---|---|---|
| Simple beam, center load \(P\) | \(\dfrac{PL^3}{48EI}\) | mid-span |
| Simple beam, uniform \(w\) | \(\dfrac{5wL^4}{384EI}\) | mid-span |
| Cantilever, end load \(P\) | \(\dfrac{PL^3}{3EI}\) | free end |
| Cantilever, uniform \(w\) | \(\dfrac{wL^4}{8EI}\) | free end |
| Overhang \(a\) beyond a span \(L\), load \(P\) at the tip | \(\dfrac{Pa^2(L + a)}{3EI}\) down at the tip | free end |
| Same beam, between the supports | \(\dfrac{PaL^2}{9\sqrt{3}\,EI}\) up | \(L/\sqrt{3}\) from the far support |

**Superposition.** For a linear elastic beam, the deflection under several loads is the sum of the deflections under each load alone, **at the same point**. Add the mid-span deflection from a uniform load to the mid-span deflection from a center load, but don't add a mid-span value to an end value.

**Units.** Keep kips and inches (\(E = 29{,}000\) ksi), or N and mm (\(E = 200{,}000\) MPa). Convert kip/ft to kip/in by dividing by 12, and spans to inches.

> **Example 3.1: overhanging beam.** A W14×30 (\(I_x = 291\) in⁴) spans \(L = 20\) ft between supports and overhangs \(a = 6\) ft. A 5 kip load hangs at the tip of the overhang. Find the tip deflection and the largest upward deflection between the supports.
>
> \(L = 240\) in, \(a = 72\) in:
>
> \[\Delta_{tip} = \frac{Pa^2(L + a)}{3EI} = \frac{5(72)^2(312)}{3(29{,}000)(291)} = 0.319\ \text{in (down)}\]
>
> \[\Delta_{up} = \frac{PaL^2}{9\sqrt{3}\,EI} = \frac{5(72)(240)^2}{9\sqrt{3}(29{,}000)(291)} = 0.158\ \text{in (up)}, \text{ at } \frac{240}{\sqrt{3}} = 139\ \text{in} = 11.5\ \text{ft from the far support}\]
>
> The tip load lifts the span between the supports, so the back span rises while the tip drops.

> **Example 3.2: superposition and serviceability.** A W18×35 (\(I = 510\) in⁴) spans 24 ft. It carries a uniform dead load of 1.0 kip/ft and a 10 kip live load at mid-span. Check the live-load deflection against \(L/360\) and the total against \(L/240\).
>
> \(w = 1.0/12 = 0.0833\) kip/in, \(L = 288\) in:
>
> \[\Delta_D = \frac{5wL^4}{384EI} = \frac{5(0.0833)(288)^4}{384(29{,}000)(510)} = 0.505\ \text{in}, \qquad \Delta_L = \frac{PL^3}{48EI} = \frac{10(288)^3}{48(29{,}000)(510)} = 0.336\ \text{in}\]
>
> Live: \(0.336 < L/360 = 0.80\) in, OK. Total: \(0.505 + 0.336 = 0.841 < L/240 = 1.20\) in, OK.

### Serviceability limits

Deflection limits protect finishes and keep floors from feeling bouncy. They are checked with **service** (unfactored) loads, not the factored loads used for strength. Typical building code limits:

| Member | Live load | Total load |
|---|---|---|
| Floor beams | \(L/360\) | \(L/240\) |
| Roof beams, no plaster ceiling | \(L/240\) | \(L/180\) |
| Cantilevers | use \(2L\) (twice the overhang) as the span | |

## 3.2 The unit load method (virtual work)

The unit load method finds the deflection at **one point in one direction** in any determinate truss, beam or frame. It is in the handbook under Civil Engineering › Structural Analysis, as Truss Deflection by Unit Load Method and Frame Deflection by Unit Load Method.

1. Find the member forces (or moments) under the **real** loads: \(N\) or \(M\).
2. Remove the real loads. Apply a **unit load** (1 kip or 1 kN) at the point, in the direction of the deflection you want, and find the forces under it: \(n\) or \(m\).
3. Combine them:

\[\text{Truss:}\quad 1 \cdot \Delta = \sum \frac{nNL}{AE} \qquad\qquad \text{Beam or frame:}\quad 1 \cdot \Delta = \int \frac{mM}{EI}\,dx\]

A positive result means the point moves in the direction of the unit load. For a rotation, apply a unit **moment** instead of a unit force.

**Sign discipline.** Use the same sign convention for \(N\) and \(n\) (tension positive). Members with \(n = 0\) drop out, so you only need the real force in members that the unit load uses.

### Trusses

![A triangular truss with a pin at A, a roller at C and an apex B. Panel (a) shows a 60 kN load at B, with member forces minus 50 kN in AB and BC and plus 40 kN in AC. Panel (b) shows the same truss with a unit load at B, with forces minus 0.833 in AB and BC and plus 0.667 in AC.](/static/figures/str/les-defl-truss.svg)

> **Example 3.3: vertical deflection of a truss joint.** The truss above has members AB = BC = 5 m and AC = 8 m, each with \(A = 2{,}000\) mm² and \(E = 200\) GPa. A 60 kN load acts at B. Find the vertical deflection of B.
>
> The reactions are 30 kN each. At joint A, \(N_{AB}(3/5) = -30\), so \(N_{AB} = -50\) kN, and \(N_{AC} = +40\) kN. By symmetry \(N_{BC} = -50\) kN. The unit load at B gives forces 1/60 as large.
>
> | Member | \(N\) (N) | \(n\) | \(L\) (mm) | \(nNL\) (N·mm) |
> |---|---|---|---|---|
> | AB | −50,000 | −0.833 | 5,000 | 208.3 × 10⁶ |
> | BC | −50,000 | −0.833 | 5,000 | 208.3 × 10⁶ |
> | AC | +40,000 | +0.667 | 8,000 | 213.3 × 10⁶ |
> | **Sum** | | | | **630.0 × 10⁶** |
>
> \[\Delta_B = \frac{\sum nNL}{AE} = \frac{630.0 \times 10^6}{2{,}000(200{,}000)} = 1.58\ \text{mm (down)}\]
>
> When every member has the same \(AE\), add \(nNL\) first and divide once. When the areas differ, divide each row by its own \(AE\).

### Beams and frames

For bending members, write \(M(x)\) and \(m(x)\) for each segment with its own \(x\), multiply, and integrate. Axial and shear deformations are small and are ignored.

![An L-shaped frame: a column 4 m tall fixed at its base, with a beam 3 m long cantilevering from its top. A 10 kN load acts down at the tip of the beam. Along the beam the moment is P times x; in the column it is constant, P times L.](/static/figures/str/les-defl-frame.svg)

> **Example 3.4: vertical deflection of a frame tip.** The frame above has \(EI = 200{,}000\) MPa × 50 × 10⁶ mm⁴ = 1.0 × 10¹³ N·mm², the same in both members. Find the vertical deflection of the tip.
>
> The unit load is a 1 N downward force at the tip, so \(m = M/P\) everywhere.
>
> - Beam, \(x\) from the tip: \(M = Px\), \(m = x\).
> - Column: \(M = PL\) (constant), \(m = L\).
>
> \[\Delta_v = \int_0^L \frac{Px^2}{EI}\,dx + \int_0^h \frac{PL^2}{EI}\,dy = \frac{PL^3}{3EI} + \frac{PL^2 h}{EI}\]
>
> \[\Delta_v = \frac{10{,}000(3{,}000)^3}{3(10^{13})} + \frac{10{,}000(3{,}000)^2(4{,}000)}{10^{13}} = 9.0 + 36.0 = 45.0\ \text{mm}\]
>
> The column contributes four times as much as the beam: its constant moment rotates the whole beam like a rigid arm.

**Product integrals.** When \(M\) and \(m\) are straight lines or simple curves, a table of \(\int mM\,dx\) products (in many references) saves time: for two triangles over length \(L\) with peaks \(m_1\) and \(M_1\) at the same end, \(\int mM\,dx = \tfrac{1}{3}m_1M_1L\). For a constant times a triangle, it is \(\tfrac{1}{2}m_1M_1L\).

## 3.3 Moment-area, briefly

The moment-area theorems use the \(M/EI\) diagram directly:

1. The change in slope between two points equals the **area** of the \(M/EI\) diagram between them.
2. The vertical distance from one point on the elastic curve to the tangent drawn at another equals the **first moment** of that \(M/EI\) area about the first point.

They are fastest for cantilevers, where the tangent at the fixed end is horizontal. Example: a cantilever with an end load has a triangular \(M/EI\) diagram of area \(PL^2/(2EI)\), with its centroid \(2L/3\) from the tip. The tip deflection is \(\dfrac{PL^2}{2EI} \cdot \dfrac{2L}{3} = \dfrac{PL^3}{3EI}\), matching the table.

## 3.4 Columns: effective length and slenderness

A column's buckling load depends on how its ends are held. The **effective length** \(KL\) is the length of an equivalent pinned–pinned column, the distance between inflection points of the buckled shape.

| End conditions | Theoretical \(K\) | Recommended design \(K\) |
|---|---|---|
| Fixed–fixed | 0.5 | 0.65 |
| Fixed–pinned | 0.7 | 0.80 |
| Pinned–pinned | 1.0 | 1.0 |
| Fixed–fixed, top free to sway (no rotation) | 1.0 | 1.2 |
| Fixed–free (flagpole) | 2.0 | 2.1 |
| Pinned–fixed against rotation, free to sway | 2.0 | 2.0 |

The recommended values are larger because real connections are never perfectly fixed. Use the theoretical values when a problem says "ideal" or "theoretical", and the recommended ones for design (the AISC Commentary table, reproduced in the Handbook).

### Slenderness and the governing axis

\[\frac{KL}{r}, \qquad r = \sqrt{I/A}\]

A column buckles about the axis with the **larger** \(KL/r\). For a wide-flange shape alone that is usually the weak axis (\(r_y < r_x\)). Bracing changes this: a brace at mid-height about the weak axis halves \(L_y\), and then the strong axis may govern. Always compute both.

\[\left(\frac{KL}{r}\right)_x = \frac{K_xL_x}{r_x}, \qquad \left(\frac{KL}{r}\right)_y = \frac{K_yL_y}{r_y}, \qquad \text{use the larger}\]

The Euler (elastic buckling) stress is

\[F_e = \frac{\pi^2 E}{(KL/r)^2}\]

### Braced and unbraced frames

![Two portal frames. In the braced frame, diagonal braces stop the top from moving sideways, and each column bends between its ends, so K is at most 1. In the unbraced frame, a lateral load moves the top sideways by delta, the columns bend in double curvature, and K is greater than 1.](/static/figures/str/les-col-braced.svg)

- **Braced (non-sway) frame:** braces or shear walls stop the column tops from moving sideways. \(0.5 \le K \le 1.0\); \(K = 1.0\) is conservative.
- **Unbraced (sway) frame:** the column tops move sideways with the floor. \(K \ge 1.0\), often 1.2–2.0. A moment frame relies on its columns and beams for lateral stability.

For frames, the Handbook's **alignment charts** give \(K\) from the relative stiffness at each end:

\[G = \frac{\sum (EI/L)_{columns}}{\sum (EI/L)_{beams}}\]

Use \(G = 10\) for a pinned base and \(G = 1.0\) for a fixed base. Read \(K\) by connecting \(G_A\) and \(G_B\) on the chart for sway or non-sway frames.

### Elastic or inelastic: the 4.71 limit

Euler's formula assumes the column stays elastic. Steel columns with low slenderness yield before they buckle elastically. AISC divides columns at

\[\frac{KL}{r} = 4.71\sqrt{\frac{E}{F_y}} \qquad (= 113 \text{ for } F_y = 50 \text{ ksi})\]

- \(KL/r \le 4.71\sqrt{E/F_y}\) (or \(F_y/F_e \le 2.25\)): **inelastic** buckling, \(F_{cr} = 0.658^{F_y/F_e}F_y\).
- \(KL/r > 4.71\sqrt{E/F_y}\): **elastic** buckling, \(F_{cr} = 0.877F_e\).

The design strength is \(\phi_c P_n = 0.90\,F_{cr}A_g\). Part 5 uses these equations to design columns; here, know the limit and which side of it you are on.

> **Example 3.5: which axis governs.** A W10×49 (\(A = 14.4\) in², \(r_x = 4.35\) in, \(r_y = 2.54\) in) column is 16 ft tall and pinned at both ends. It is braced about its weak axis at mid-height. \(F_y = 50\) ksi. Find the governing slenderness, \(F_e\), and \(\phi_c P_n\).
>
> \[\left(\frac{KL}{r}\right)_x = \frac{1.0(192)}{4.35} = 44.1, \qquad \left(\frac{KL}{r}\right)_y = \frac{1.0(96)}{2.54} = 37.8\]
>
> The strong axis governs, because the brace halved the weak-axis length.
>
> \[F_e = \frac{\pi^2(29{,}000)}{44.1^2} = 147\ \text{ksi}\]
>
> \(44.1 < 113\): inelastic. \(F_{cr} = 0.658^{50/147}(50) = 43.4\) ksi, and \(\phi_c P_n = 0.90(43.4)(14.4) = 562\) kips.

**A common trap:** an Euler stress above \(F_y\) is not a real strength. It just tells you the column is in the inelastic range, so use the AISC inelastic equation.

## Check yourself

**Check yourself 3.1.** A 12 ft cantilever (\(I = 300\) in⁴, \(E = 29{,}000\) ksi) carries a uniform 0.4 kip/ft and a 3 kip load at its free end. Find the tip deflection.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(w = 0.0333\) kip/in, \(L = 144\) in. Uniform load: \(\dfrac{wL^4}{8EI} = \dfrac{0.0333(144)^4}{8(29{,}000)(300)} = 0.206\) in. End load: \(\dfrac{PL^3}{3EI} = \dfrac{3(144)^3}{3(29{,}000)(300)} = 0.343\) in. Total \(0.549\) in, both at the tip, so they add.
</details>

**Check yourself 3.2.** For the truss of Example 3.3, find the horizontal movement of roller C.

<details class="check" markdown="1">
<summary>Show answer</summary>

A unit horizontal load at C (pointing away from A) puts \(n = +1\) in AC and nothing in AB or BC. \(\Delta_C = \dfrac{(1)(40{,}000)(8{,}000)}{2{,}000(200{,}000)} = 0.80\) mm, away from A: the tension in AC stretches it.
</details>

**Check yourself 3.3.** A W8×31 (\(r_x = 3.47\) in, \(r_y = 2.02\) in) column 14 ft tall is fixed at the base and pinned at the top, with no intermediate bracing. Using the recommended \(K\), find the governing \(KL/r\) and say whether Euler's formula applies for \(F_y = 50\) ksi.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(K = 0.80\), \(KL = 0.80(168) = 134.4\) in. \(KL/r_x = 38.7\), \(KL/r_y = 66.5\): the weak axis governs. \(66.5 < 113\), so the column buckles inelastically. Euler would give \(F_e = 64.7\) ksi, more than \(F_y\); use \(F_{cr} = 0.658^{F_y/F_e}F_y\) instead.
</details>

## Key points of Part 3

* Use the Handbook beam table and superposition. Add deflections only at the same point. Check deflections with **service** loads: \(L/360\) live and \(L/240\) total for floors.
* Overhang with a tip load: the tip drops \(Pa^2(L + a)/3EI\) and the back span rises.
* Unit load method: \(\Delta = \sum nNL/AE\) for trusses, \(\int mM/EI\,dx\) for beams and frames. Put the unit load at the point and in the direction you want.
* Effective length \(KL\): theoretical K = 0.5, 0.7, 1.0, 2.0; recommended 0.65, 0.80, 1.0, 2.1. Sway frames have \(K > 1\).
* Check slenderness about both axes with their own unbraced lengths; the larger \(KL/r\) governs.
* \(KL/r = 4.71\sqrt{E/F_y}\) (113 for 50 ksi steel) separates inelastic from elastic buckling. Euler applies only above it.
