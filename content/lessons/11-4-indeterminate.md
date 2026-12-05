---
{"slug": "structures-4-indeterminate", "domain": "STR", "part": 4,
 "title": "Elementary Indeterminate Structures",
 "summary": "Degree of indeterminacy, the force method and compatibility for propped cantilevers, fixed-end moments, two-span continuous beams, moment distribution at FE level, approximate frame analysis, and why stiffer members attract more load.",
 "sort_order": 11, "reading_minutes": 22,
 "videos": [{"title": "FE Exam Review - FE Civil - Structural Engineering - Indeterminate Structures - Force Method", "url": "https://www.youtube.com/watch?v=xxA4M3Z6yZc", "minutes": 10}],
 "quiz": {"name": "Structural Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on structural engineering, about 3 minutes each"}}
---
The spec item is **elementary statically indeterminate structures**, and "elementary" is the key word. FE questions use one redundant, a Handbook formula, or a single cycle of moment distribution. You won't analyze a multistory frame by hand. Know a few standard results and the idea behind them, **compatibility**: the supports set the deformed shape, and the redundant force is whatever makes the deformations fit.

## 4.1 Degree of indeterminacy

Part 2 covered stability and determinacy in detail. In brief, the degree of indeterminacy is the number of unknowns beyond what equilibrium can find:

| Structure | Degree of indeterminacy |
|---|---|
| Beam | \(r - 3\) (minus 1 for each internal hinge) |
| Plane truss | \(m + r - 2j\) |
| Plane frame | \(3m + r - 3j\) (minus releases) |

Here \(r\) is the number of reaction components, \(m\) the number of members and \(j\) the number of joints. A propped cantilever has \(r = 3 + 1 = 4\), so it is indeterminate to the first degree: one redundant.

## 4.2 The force method and compatibility

The force (flexibility) method works in three steps:

1. **Release** a redundant to get a determinate *primary structure*.
2. Find the deflection at the release point under the real loads, and under the redundant alone, from the Handbook beam table.
3. **Compatibility:** the actual support doesn't move, so the two deflections cancel. Solve for the redundant.

![A propped cantilever with a midspan load P equals a cantilever with the load P, whose tip moves down 5 P L cubed over 48 E I, plus a cantilever with an upward tip force R, whose tip moves up R L cubed over 3 E I. Compatibility makes the tip deflection zero, so R equals 5 P over 16.](/static/figures/str/les-ind-propped.svg)

For a propped cantilever with a load \(P\) at mid-span, remove the roller. The cantilever's tip moves down \(\dfrac{5PL^3}{48EI}\) under \(P\) (the tip deflection for a load at \(L/2\)), and up \(\dfrac{RL^3}{3EI}\) under \(R\):

\[\frac{RL^3}{3EI} = \frac{5PL^3}{48EI} \quad\Rightarrow\quad R = \frac{5P}{16}\]

\(EI\) cancels. In a structure with one redundant and a uniform \(EI\), the reactions don't depend on the stiffness. With a uniform load, the same steps give \(\dfrac{RL^3}{3EI} = \dfrac{wL^4}{8EI}\), so \(R = \dfrac{3wL}{8}\).

| Propped cantilever | Roller reaction | Fixed-end reaction | Fixed-end moment | Maximum positive moment |
|---|---|---|---|---|
| Uniform \(w\) | \(\dfrac{3wL}{8}\) | \(\dfrac{5wL}{8}\) | \(\dfrac{wL^2}{8}\) | \(\dfrac{9wL^2}{128}\) at \(\dfrac{3L}{8}\) from the roller |
| Center load \(P\) | \(\dfrac{5P}{16}\) | \(\dfrac{11P}{16}\) | \(\dfrac{3PL}{16}\) | \(\dfrac{5PL}{32}\) under the load |

> **Example 4.1: propped cantilever, uniform load.** A beam 8 m long is fixed at A and supported on a roller at B. It carries 12 kN/m. Find the reactions and the moments.
>
> \[R_B = \frac{3wL}{8} = \frac{3(12)(8)}{8} = 36\ \text{kN}, \qquad R_A = \frac{5wL}{8} = 60\ \text{kN}, \qquad M_A = \frac{wL^2}{8} = \frac{12(8)^2}{8} = 96\ \text{kN-m (hogging)}\]
>
> The shear is zero \(3L/8 = 3\) m from B, where \(M = 36(3) - 12(3)^2/2 = 54\) kN-m \(= 9wL^2/128\). Check: \(R_A + R_B = 96 = wL\).

> **Example 4.2: propped cantilever, center load.** A 6 m propped cantilever carries 40 kN at mid-span.
>
> \[R_B = \frac{5(40)}{16} = 12.5\ \text{kN}, \qquad R_A = 27.5\ \text{kN}, \qquad M_A = -\frac{3PL}{16} = -45\ \text{kN-m}, \qquad M_{mid} = 12.5(3) = 37.5\ \text{kN-m}\]

Compare with a simple span: the same load would give a mid-span moment of \(PL/4 = 60\) kN-m. The fixed end takes some moment and reduces the positive moment.

## 4.3 Fixed-end moments

A fixed-fixed beam is indeterminate to the second degree for vertical loads, but its end moments are tabulated in the Handbook. They are also the starting point for moment distribution.

| Load on a fixed-fixed span \(L\) | Fixed-end moments | Mid-span moment |
|---|---|---|
| Uniform \(w\) | \(\dfrac{wL^2}{12}\) at each end | \(\dfrac{wL^2}{24}\) |
| Center load \(P\) | \(\dfrac{PL}{8}\) at each end | \(\dfrac{PL}{8}\) |
| Load \(P\) at \(a\) from A, \(b\) from B | \(M_A = \dfrac{Pab^2}{L^2}\), \(M_B = \dfrac{Pa^2b}{L^2}\) | |

> **Example 4.3: fixed-fixed beam.** A 30 ft beam fixed at both ends carries 2 kip/ft.
>
> \[M_{ends} = \frac{wL^2}{12} = \frac{2(30)^2}{12} = 150\ \text{kip-ft (hogging)}, \qquad M_{mid} = \frac{wL^2}{24} = 75\ \text{kip-ft}\]
>
> The total moment range is still \(wL^2/8 = 225\) kip-ft (150 + 75). Fixing the ends only moves the diagram's baseline.

That last point holds for any span. The "free" moment diagram (\(wL^2/8\) or \(PL/4\) for a simple span) is shifted by the end moments; it is never reduced in total depth.

## 4.4 Two equal continuous spans

![A beam continuous over two equal spans L with a uniform load w. The end reactions are 3 w L over 8 and the middle reaction is 10 w L over 8. The moment diagram has positive peaks of 9 w L squared over 128 in each span and a negative moment of w L squared over 8 over the middle support.](/static/figures/str/les-ind-twospan.svg)

A beam continuous over two equal spans with a uniform load on both is the most common indeterminate case on the exam. By symmetry the slope over the middle support is zero, so each span acts like a propped cantilever:

- End reactions \(\dfrac{3wL}{8}\); middle reaction \(2 \times \dfrac{5wL}{8} = \dfrac{10wL}{8} = 1.25wL\).
- Moment over the middle support \(-\dfrac{wL^2}{8}\); maximum positive moment \(\dfrac{9wL^2}{128}\), \(3L/8\) from each end.

> **Example 4.4: two-span floor beam.** A beam is continuous over two 20 ft spans and carries 1.5 kip/ft.
>
> End reactions \(3(1.5)(20)/8 = 11.25\) kips; middle reaction \(1.25(1.5)(20) = 37.5\) kips (total 60 = 1.5 × 40 ✓).
>
> \[M_B = -\frac{1.5(20)^2}{8} = -75\ \text{kip-ft}, \qquad M^+ = \frac{9(1.5)(20)^2}{128} = 42.2\ \text{kip-ft at 7.5 ft from each end}\]
>
> The middle support carries 25% more than the 30 kips it would carry if the beam were two simple spans. Interior supports of continuous beams attract load.

## 4.5 Moment distribution at FE level

Moment distribution (the Hardy Cross method) solves continuous beams and frames without sway by iteration. On the FE exam you'll set up the factors or do one balancing step.

**Member stiffness** (moment needed to rotate the near end by one radian):

\[k = \frac{4EI}{L} \ \text{(far end fixed)}, \qquad k = \frac{3EI}{L} \ \text{(far end pinned)}\]

**Distribution factor** at a joint: each member takes its share of the stiffness,

\[DF_i = \frac{k_i}{\sum k}\]

A fixed support has DF = 0 (the wall takes everything); a pinned end has DF = 1.

**Carryover factor:** \(\tfrac12\) toward a fixed far end; 0 toward a pinned far end (already accounted for by using \(3EI/L\)).

**Steps:**

1. Lock every joint and write the fixed-end moments (FEM). Use clockwise-positive end moments.
2. Unlock a joint: the unbalanced moment is the sum of the end moments there. Distribute its **negative** to the members by DF.
3. Carry half of each distributed moment to the far end.
4. Repeat until the corrections are small, then add each column.

> **Example 4.5: two spans, one cycle.** Beam ABC is fixed at A and C and continuous over a roller at B. Span AB = 6 m with 20 kN/m; span BC = 8 m with a 50 kN load at its center. \(EI\) is constant.
>
> FEMs (clockwise positive): \(M_{AB} = -\dfrac{20(6)^2}{12} = -60\), \(M_{BA} = +60\), \(M_{BC} = -\dfrac{50(8)}{8} = -50\), \(M_{CB} = +50\) kN-m.
>
> Stiffness at B: \(k_{BA} = 4EI/6\), \(k_{BC} = 4EI/8\). \(DF_{BA} = \dfrac{1/6}{1/6 + 1/8} = 0.571\), \(DF_{BC} = 0.429\).
>
> | | AB | BA | BC | CB |
> |---|---|---|---|---|
> | DF | 0 | 0.571 | 0.429 | 0 |
> | FEM | −60.00 | +60.00 | −50.00 | +50.00 |
> | Balance B (unbalance +10) | | −5.71 | −4.29 | |
> | Carryover | −2.86 | | | −2.14 |
> | **Final** | **−62.86** | **+54.29** | **−54.29** | **+47.86** |
>
> A and C are fixed, so nothing needs balancing there, and one cycle finishes the job. Joint B is in equilibrium: \(+54.29 - 54.29 = 0\). The hogging moment over B is 54.3 kN-m.

## 4.6 Approximate analysis and stiffness

When a quick estimate is enough, assume where the **inflection points** (zero moment) are and the structure becomes determinate.

- **Gravity loads on frame beams:** the beam ends are partly fixed, so inflection points are assumed about \(0.1L\) from each end. (A fully fixed beam under uniform load has them at \(0.21L\).)
- **Portal method (lateral loads):** inflection points at mid-height of every column and mid-span of every beam. Interior columns carry twice the shear of exterior columns.

> **Example 4.6: portal method.** A one-story, two-bay frame 12 ft tall carries a 30 kip lateral load at the roof. Shares: 1 + 2 + 1 = 4 parts. Exterior columns take \(30/4 = 7.5\) kips; the interior column takes 15 kips. With inflection points at mid-height, each exterior column has moments of \(7.5(6) = 45\) kip-ft at top and bottom, and the interior column \(15(6) = 90\) kip-ft.

### Stiffer members attract more load

In an indeterminate structure, load goes to members in proportion to their **stiffness**, not their strength. Parallel elements that must deflect together share load by stiffness:

- Axial members: \(k = AE/L\).
- Fixed–fixed columns resisting sway: \(k = 12EI/L^3\). A short column is far stiffer than a tall one.

> **Example 4.7: short and tall columns.** Two columns with the same section, fixed at both ends, are 10 ft and 15 ft tall. They support a rigid floor that carries a 20 kip lateral load. Since \(k \propto 1/L^3\):
>
> \[\text{short column share} = \frac{1/10^3}{1/10^3 + 1/15^3} = 0.771 \Rightarrow 15.4\ \text{kips}, \qquad \text{tall column: } 4.6\ \text{kips}\]
>
> The short column carries more than three times the load. This is why short "captive" columns are often the first to fail in earthquakes.

This also explains why the middle support of a continuous beam takes more than its tributary share, and why settlement of a support in an indeterminate structure creates moments (a determinate structure just moves).

## Check yourself

**Check yourself 4.1.** A 24 ft propped cantilever carries 2 kip/ft. Find the roller reaction and the moment at the fixed end.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(R = 3wL/8 = 3(2)(24)/8 = 18\) kips. \(M_{fixed} = wL^2/8 = 2(24)^2/8 = 144\) kip-ft (hogging). The fixed end carries \(5wL/8 = 30\) kips.
</details>

**Check yourself 4.2.** A beam is fixed at A and runs over rollers at B and C (two spans). What is its degree of indeterminacy?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(r = 3 + 1 + 1 = 5\) reaction components, so \(5 - 3 = 2\): indeterminate to the second degree.
</details>

**Check yourself 4.3.** At joint B, span BA is 10 ft long with moment of inertia \(I\), and span BC is 15 ft long with \(2I\). Both far ends are fixed. Find the distribution factors. How do they change if C is pinned instead?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(k_{BA} \propto I/10 = 0.100I\), \(k_{BC} \propto 2I/15 = 0.133I\). \(DF_{BA} = 0.100/0.233 = 0.43\), \(DF_{BC} = 0.57\). With C pinned, use \(3EI/L\): \(k_{BC} \propto 0.75(0.133I) = 0.100I\), so both factors become 0.50.
</details>

## Key points of Part 4

* Degree of indeterminacy: \(r - 3\) for beams, \(m + r - 2j\) for trusses, \(3m + r - 3j\) for frames.
* Force method: release a redundant, use Handbook deflections, and enforce compatibility. Propped cantilever: \(R = 3wL/8\) (uniform), \(5P/16\) (center load).
* Fixed-end moments: \(wL^2/12\), \(PL/8\), \(Pab^2/L^2\). Fixing the ends shifts the free moment diagram; the total depth stays \(wL^2/8\).
* Two equal spans, uniform load: reactions \(3wL/8\), \(1.25wL\), \(3wL/8\); \(M_B = -wL^2/8\); \(M^+ = 9wL^2/128\).
* Moment distribution: \(k = 4EI/L\) (or \(3EI/L\) to a pin), \(DF = k/\sum k\), carryover ½. Distribute the negative of the unbalance.
* Load goes where the stiffness is: \(AE/L\) axially, \(12EI/L^3\) for sway of fixed–fixed columns.
