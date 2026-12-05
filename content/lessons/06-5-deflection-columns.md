---
{"slug": "mechanics-5-deflection-columns", "domain": "MOM", "part": 5,
 "title": "Beam Deflection and Columns",
 "summary": "The elastic curve, the Handbook deflection formulas for simply supported and cantilever beams, superposition, the propped cantilever, and Euler buckling with effective length factors and slenderness.",
 "sort_order": 6, "reading_minutes": 20,
 "videos": [{"title": "Simply Supported Beam Deflection - FE Exam Review", "url": "https://www.youtube.com/watch?v=qZSdLgt7AuM", "minutes": 4},
            {"title": "Civil FE/PE Exam - Structures - How to Solve for Critical Buckling Stress in a Column", "url": "https://www.youtube.com/watch?v=ZbEodsaJRQA", "minutes": 4}],
 "quiz": {"name": "Mechanics of Materials quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mechanics of materials, about 3 minutes each"}}
---
A beam can be strong enough and still sag too much. A column can be strong enough and still buckle. Both questions depend on stiffness, \(EI\), rather than strength alone. On the FE exam you will almost never integrate an elastic curve. You will look up a deflection formula, maybe add two of them, or plug numbers into Euler's equation. The skill is choosing the right case and keeping units consistent.

## 5.1 The elastic curve

For small slopes, the curvature of the beam's deflected shape \(y(x)\) is proportional to the bending moment:

\[EI\,\frac{d^2y}{dx^2} = M(x)\]

Integrating once gives the slope \(\theta = dy/dx\); integrating twice gives the deflection. The two constants come from the supports: \(y = 0\) at a pin or roller, and \(y = 0\) and \(\theta = 0\) at a fixed end. Three consequences matter on the exam:

* Deflection is inversely proportional to \(E\) and \(I\). Double \(I\) and the deflection halves.
* Deflection grows with \(L^3\) for point loads and \(L^4\) for distributed loads. Double the span and a uniformly loaded beam deflects **16 times** as much.
* Maximum deflection occurs where the slope is zero (mid-span for symmetric simple beams, the free end for cantilevers).

## 5.2 The four Handbook cases

The Handbook's beam table lists deflection, slope and moment for standard cases. Memorize where these four are; they cover most exam questions.

| Beam and load | Max deflection | Location | Max moment |
|---|---|---|---|
| Simply supported, center load \(P\) | \(\dfrac{PL^3}{48EI}\) | Mid-span | \(\dfrac{PL}{4}\) |
| Simply supported, uniform \(w\) | \(\dfrac{5wL^4}{384EI}\) | Mid-span | \(\dfrac{wL^2}{8}\) |
| Cantilever, end load \(P\) | \(\dfrac{PL^3}{3EI}\) | Free end | \(PL\) at the wall |
| Cantilever, uniform \(w\) | \(\dfrac{wL^4}{8EI}\) | Free end | \(\dfrac{wL^2}{2}\) at the wall |

**Units.** Work in kips and inches, or N and mm. With \(E = 29{,}000\) ksi, convert \(w\) from kip/ft to kip/in (divide by 12) and \(L\) to inches. In SI, \(E = 200\) GPa = 200{,}000 N/mm² (MPa), and N/mm for \(w\) is the same number as kN/m.

> **Example 5.1: simply supported floor beam.** A W12×26 (\(I = 204\) in⁴) spans 20 ft and carries \(w = 1.2\) kip/ft. \(E = 29{,}000\) ksi. Find the mid-span deflection and compare it with \(L/360\).
>
> \(w = 1.2/12 = 0.1\) kip/in, \(L = 240\) in:
>
> \[\delta = \frac{5wL^4}{384EI} = \frac{5(0.1)(240)^4}{384(29{,}000)(204)} = 0.730\ \text{in}\]
>
> \(L/360 = 240/360 = 0.667\) in, so the beam **fails** the live-load deflection limit even if it passes in bending.

> **Example 5.2: cantilever in SI.** A 3 m steel cantilever (\(E = 200\) GPa, \(I = 8\times10^6\) mm⁴) carries 5 kN at its tip.
>
> \[\delta = \frac{PL^3}{3EI} = \frac{(5{,}000)(3{,}000)^3}{3(200{,}000)(8\times10^6)} = 28.1\ \text{mm}\]

## 5.3 Superposition

Because the elastic curve equation is linear, the deflection under several loads is the **sum** of the deflections under each load acting alone, provided each is taken at the same point. Look up each case, compute, add.

> **Example 5.3: two loads.** The beam of Example 5.1 also carries a 10 kip load at mid-span. Both maximums occur at mid-span, so they add directly:
>
> \[\delta_P = \frac{PL^3}{48EI} = \frac{10(240)^3}{48(29{,}000)(204)} = 0.487\ \text{in}\]
>
> \[\delta_{total} = 0.730 + 0.487 = 1.22\ \text{in}\]

If the maximums occur at different points (a load off center, for example), adding the two maximums overestimates the total. Use the Handbook's general formula for \(y(x)\) at one common point instead.

## 5.4 The propped cantilever, by superposition

A cantilever with a roller under its free end is **statically indeterminate**: four unknown reactions and only three equilibrium equations. Superposition supplies the extra equation. Remove the roller, let the uniform load deflect the free end down, then apply the unknown roller force \(R\) to push it back up. The roller doesn't move, so the two deflections must cancel.

![A propped cantilever under uniform load equals a cantilever with the uniform load, deflecting w L to the fourth over 8 E I down, plus a cantilever with an upward end force R, deflecting R L cubed over 3 E I up. Setting them equal gives R equals 3 w L over 8.](/static/figures/mom/les-defl-propped.svg)

\[\frac{wL^4}{8EI} = \frac{RL^3}{3EI} \quad\Rightarrow\quad R = \frac{3wL}{8}\]

The \(EI\) cancels, so the reaction doesn't depend on the material.

> **Example 5.4: propped cantilever.** \(L = 6\) m, \(w = 10\) kN/m. Find the roller reaction and the moment at the fixed end.
>
> \[R = \frac{3(10)(6)}{8} = 22.5\ \text{kN}, \qquad V_{wall} = 60 - 22.5 = 37.5\ \text{kN}\]
>
> \[M_{wall} = \frac{wL^2}{2} - RL = 180 - 135 = 45\ \text{kN}\cdot\text{m} = \frac{wL^2}{8}\]
>
> The largest positive moment is where the shear is zero, 2.25 m from the roller: \(M = 22.5^2/(2 \times 10) = 25.3\) kN·m. The fixed-end moment governs.

## 5.5 Euler buckling of columns

A slender column under axial compression fails by bending sideways at a load far below the crushing load. Euler's critical load is:

\[P_{cr} = \frac{\pi^2 EI}{(KL)^2}, \qquad \sigma_{cr} = \frac{P_{cr}}{A} = \frac{\pi^2 E}{(KL/r)^2}, \qquad r = \sqrt{\frac{I}{A}}\]

* \(KL\) is the **effective length**: the distance between inflection points of the buckled shape.
* \(KL/r\) is the **slenderness ratio**. Use the **smallest** \(I\) (or \(r\)), normally about the weak axis \(y\), unless the column is braced differently in each direction; then check both \(KL_x/r_x\) and \(KL_y/r_y\) and use the larger.

![Four buckled columns: pinned at both ends, K equals 1.0; fixed at both ends, K equals 0.5 with a recommended design value of 0.65; fixed and pinned, K equals 0.7 with 0.80 recommended; fixed and free, K equals 2.0 with 2.1 recommended.](/static/figures/mom/les-column-k.svg)

Use the **theoretical** K unless the question says to use the recommended design values (the numbers in parentheses, from the AISC table in the Handbook).

**When Euler applies.** Euler assumes the material stays elastic until it buckles, so it holds only for slender columns where \(\sigma_{cr}\) is below the proportional limit. For steel the AISC boundary is \(KL/r = 4.71\sqrt{E/F_y}\), about 113 for \(F_y = 50\) ksi and 134 for 36 ksi. Shorter columns buckle inelastically at a lower stress than Euler predicts, and the Handbook's AISC column equations or design table are used instead. If Euler gives \(\sigma_{cr}\) above \(F_y\), the column yields first, and Euler is the wrong tool.

> **Example 5.5: steel column.** A W8×31 (\(A = 9.13\) in², \(r_y = 2.02\) in) is 25 ft long and pinned at both ends. \(E = 29{,}000\) ksi.
>
> \[\frac{KL}{r} = \frac{1.0(300)}{2.02} = 149 \;>\; 113, \text{ so Euler applies}\]
>
> \[\sigma_{cr} = \frac{\pi^2(29{,}000)}{149^2} = 13.0\ \text{ksi}, \qquad P_{cr} = 13.0(9.13) = 118\ \text{kips}\]

> **Example 5.6: flagpole-type rod.** A solid steel rod, 40 mm in diameter and 2 m long, is fixed at the base and free at the top. \(E = 200\) GPa.
>
> \[I = \frac{\pi(40)^4}{64} = 125{,}700\ \text{mm}^4, \qquad KL = 2.0(2{,}000) = 4{,}000\ \text{mm}\]
>
> \[P_{cr} = \frac{\pi^2(200{,}000)(125{,}700)}{4{,}000^2} = 15{,}500\ \text{N} = 15.5\ \text{kN}\]
>
> With \(r = d/4 = 10\) mm, \(KL/r = 400\): very slender, so Euler is valid.

## Check yourself

**Check yourself 5.1.** A 4 m simply supported beam (\(E = 200\) GPa, \(I = 30\times10^6\) mm⁴) carries 20 kN at mid-span. Find the maximum deflection.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\delta = \dfrac{PL^3}{48EI} = \dfrac{20{,}000(4{,}000)^3}{48(200{,}000)(30\times10^6)} = 4.44\) mm.
</details>

**Check yourself 5.2.** A 10 ft cantilever (\(E = 29{,}000\) ksi, \(I = 100\) in⁴) carries a uniform 0.5 kip/ft. Find the tip deflection.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(w = 0.5/12 = 0.0417\) kip/in, \(L = 120\) in: \(\delta = \dfrac{wL^4}{8EI} = \dfrac{0.0417(120)^4}{8(29{,}000)(100)} = 0.372\) in.
</details>

**Check yourself 5.3.** A pinned–pinned column buckles at 100 kips. Using theoretical K values, what load would buckle the same column with both ends fixed?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(P_{cr} \propto 1/K^2\): \(100 / 0.5^2 = 400\) kips. With the recommended K = 0.65, it would be \(100/0.65^2 = 237\) kips.
</details>

## Key points of Part 5

* \(EI\,y'' = M\). Deflection goes with \(1/EI\), with \(L^3\) for point loads and \(L^4\) for distributed loads.
* The four cases: \(PL^3/48EI\), \(5wL^4/384EI\), \(PL^3/3EI\), \(wL^4/8EI\). Convert kip/ft to kip/in.
* Superposition: add deflections from each load at the same point.
* Propped cantilever with uniform load: \(R = 3wL/8\), fixed-end moment \(wL^2/8\).
* Euler: \(P_{cr} = \pi^2EI/(KL)^2\), \(\sigma_{cr} = \pi^2E/(KL/r)^2\). Use the smallest \(r\). K = 1.0, 0.5, 0.7, 2.0 for pinned–pinned, fixed–fixed, fixed–pinned, fixed–free.
* Euler is valid only for slender columns (steel: \(KL/r > 4.71\sqrt{E/F_y}\)).
