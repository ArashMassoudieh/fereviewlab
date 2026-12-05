---
{"slug": "structures-6-concrete", "domain": "STR", "part": 6,
 "title": "Reinforced Concrete Design",
 "summary": "ACI 318 strength design at FE level: load factors and φ, the Whitney stress block, moment strength and design of singly reinforced beams, shear and stirrups, short tied and spiral columns, slabs and development length, with the module summary.",
 "sort_order": 11, "reading_minutes": 22,
 "videos": [
            {"title": "FE Exam - Reinforced Concrete - FREE Flow Chart", "url": "https://www.youtube.com/watch?v=qztRez-J97k", "minutes": 24},
            {"title": "Civil FE Exam - Find the Dimensions of a Reinforced Concrete Column", "url": "https://www.youtube.com/watch?v=mCG-i0FpK9g", "minutes": 8}],
 "quiz": {"name": "Structural Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on structural engineering, about 3 minutes each"}}
---
Concrete questions on the FE are almost always one of four things: the moment strength of a singly reinforced beam, the steel needed for a given moment, a shear or stirrup-spacing check, or the axial strength of a short column. The *FE Reference Handbook* gives the ACI 318 equations, the β₁ rule and the φ factors. It doesn't give the minimum-steel limit, so know that one. Keep units straight: f′c and fy in **psi** inside square roots, and strengths usually reported in kips and kip-ft.

## 6.1 Strength design, load factors and φ

ACI uses strength design: \(\phi S_n \ge U\), where U comes from factored load combinations. The two that govern most FE problems are

\[U = 1.4D \qquad\text{and}\qquad U = 1.2D + 1.6L\]

For example, D = 1.2 kips/ft and L = 1.5 kips/ft give \(1.2(1.2) + 1.6(1.5) = 3.84\) kips/ft, which beats \(1.4(1.2) = 1.68\) kips/ft.

The strength reduction factor φ depends on how the section fails, measured by the net tensile strain \(\varepsilon_t\) in the extreme layer of steel:

| Section | \(\varepsilon_t\) | φ |
|---|---|---|
| Tension-controlled | \(\ge 0.005\) | 0.90 |
| Transition | between \(\varepsilon_{ty}\) and 0.005 | interpolate |
| Compression-controlled, tied | \(\le \varepsilon_{ty}\) (0.002 for Grade 60) | 0.65 |
| Compression-controlled, spiral | \(\le \varepsilon_{ty}\) | 0.75 |
| Shear and torsion | — | 0.75 |

In the transition zone for a tied member with Grade 60 steel, \(\phi = 0.65 + 0.25(\varepsilon_t - 0.002)/0.003\). At \(\varepsilon_t = 0.004\), φ = 0.817. Beams are designed to be tension-controlled so they give warning before failing; ACI requires \(\varepsilon_t \ge 0.004\) for beams.

## 6.2 Singly reinforced beams: moment strength

At nominal strength the concrete crushes at a strain of 0.003. The real curved stress distribution is replaced by the **Whitney stress block**: a uniform stress of \(0.85f'_c\) over a depth \(a = \beta_1 c\).

![Beam section with tension steel, the linear strain diagram from 0.003 to the steel strain, and the Whitney stress block with the compression and tension forces](/static/figures/str/les-conc-beam.svg)

Setting C = T, with the steel yielding:

\[a = \frac{A_sf_y}{0.85f'_cb}, \qquad c = \frac{a}{\beta_1}, \qquad M_n = A_sf_y\left(d - \frac{a}{2}\right)\]

\[\beta_1 = 0.85 \text{ for } f'_c \le 4{,}000\ \text{psi}; \quad \text{minus 0.05 per 1,000 psi above that}; \quad \beta_1 \ge 0.65\]

So \(\beta_1\) = 0.80 at 5,000 psi, 0.75 at 6,000 psi and 0.65 at 8,000 psi or more. The steel strain comes from similar triangles:

\[\varepsilon_t = 0.003\,\frac{d - c}{c}\]

**Example 6.1.** A beam has b = 12 in, d = 20 in and three #8 bars (\(A_s\) = 2.37 in²), with \(f'_c\) = 4,000 psi and \(f_y\) = 60,000 psi. Find \(\phi M_n\).

\[a = \frac{2.37(60{,}000)}{0.85(4{,}000)(12)} = 3.49\ \text{in}, \qquad c = \frac{3.49}{0.85} = 4.10\ \text{in}\]

\[\varepsilon_t = 0.003\,\frac{20 - 4.10}{4.10} = 0.0116 \ge 0.005 \quad\Rightarrow\quad \phi = 0.90\]

\[M_n = 2.37(60)\left(20 - \frac{3.49}{2}\right) = 2{,}596\ \text{kip-in} = 216\ \text{kip-ft}, \qquad \phi M_n = 195\ \text{kip-ft}\]

**Minimum steel** (not in the handbook; know it). A beam needs at least

\[A_{s,min} = \max\left(\frac{3\sqrt{f'_c}}{f_y},\ \frac{200}{f_y}\right)b_wd\]

For Example 6.1: \(\max(0.00316, 0.00333)(12)(20) = 0.80\) in², well below the 2.37 in² provided. For \(f'_c\) below about 4,440 psi the 200/fy term governs.

## 6.3 Designing for a required moment

To find the steel for a given \(M_u\), assume φ = 0.90 and solve the quadratic in closed form:

\[R_n = \frac{M_u}{\phi bd^2}, \qquad \rho = \frac{0.85f'_c}{f_y}\left[1 - \sqrt{1 - \frac{2R_n}{0.85f'_c}}\right], \qquad A_s = \rho bd\]

**Example 6.2.** Find \(A_s\) for \(M_u\) = 250 kip-ft with b = 14 in, d = 24 in, \(f'_c\) = 4,000 psi and \(f_y\) = 60,000 psi.

\[R_n = \frac{250(12{,}000)}{0.90(14)(24)^2} = 413\ \text{psi}\]

\[\rho = \frac{0.85(4{,}000)}{60{,}000}\left[1 - \sqrt{1 - \frac{2(413)}{0.85(4{,}000)}}\right] = 0.00737, \qquad A_s = 0.00737(14)(24) = 2.48\ \text{in}^2\]

Two #10 bars (2.54 in²) work. Check: a = 3.20 in, c = 3.77 in, \(\varepsilon_t\) = 0.0161 (tension-controlled), and \(\phi M_n\) = 256 kip-ft ≥ 250 kip-ft.

A quick estimate on the exam: \(A_s \approx M_u/(\phi f_y \cdot 0.9d)\) gives \(250(12)/(0.9 \times 60 \times 21.6) = 2.57\) in², close enough to pick an answer choice before you confirm it.

## 6.4 Shear and stirrups

The beam's shear strength is the concrete's share plus the stirrups' share:

\[\phi V_n = \phi(V_c + V_s), \qquad \phi = 0.75\]

\[V_c = 2\lambda\sqrt{f'_c}\,b_wd, \qquad V_s = \frac{A_vf_yd}{s}\]

λ = 1.0 for normal-weight concrete. \(A_v\) is the total area of the stirrup legs: a #3 U-stirrup has two legs, \(A_v = 2(0.11) = 0.22\) in². (ACI 318-19 reduces \(V_c\) for members with less than minimum stirrups; the simple form above applies when at least the minimum is provided.)

**Spacing limits:**

| Condition | Maximum spacing |
|---|---|
| \(V_s \le 4\sqrt{f'_c}\,b_wd\) | smaller of d/2 and 24 in |
| \(4\sqrt{f'_c}\,b_wd < V_s \le 8\sqrt{f'_c}\,b_wd\) | smaller of d/4 and 12 in |
| \(V_s > 8\sqrt{f'_c}\,b_wd\) | not allowed: enlarge the section |

**Minimum stirrups** are required wherever \(V_u > \tfrac12\phi V_c\) (that is, \(V_u > \phi\lambda\sqrt{f'_c}b_wd\)), with \(A_{v,min} = \max(0.75\sqrt{f'_c},\ 50)\,b_ws/f_y\).

**Example 6.3.** The beam of Example 6.1 (b = 12 in, d = 20 in, \(f'_c\) = 4,000 psi) has \(V_u\) = 60 kips. Find the spacing of #3 U-stirrups (Grade 60).

\[V_c = 2\sqrt{4{,}000}(12)(20) = 30{,}360\ \text{lb} = 30.4\ \text{kips}, \qquad \phi V_c = 22.8\ \text{kips} < 60\]

\[V_s = \frac{V_u}{\phi} - V_c = \frac{60}{0.75} - 30.4 = 49.6\ \text{kips}, \qquad s = \frac{0.22(60)(20)}{49.6} = 5.3\ \text{in}\]

Since \(V_s = 49.6 < 4\sqrt{f'_c}b_wd = 60.7\) kips, the limit is d/2 = 10 in, so the 5.3 in requirement governs. Use **#3 at 5 in**.

## 6.5 Short columns

A short column's axial strength is the concrete plus the steel, reduced for accidental eccentricity:

\[\text{Tied: } \phi P_{n,max} = 0.80\,\phi\left[0.85f'_c(A_g - A_{st}) + f_yA_{st}\right], \qquad \phi = 0.65\]

\[\text{Spiral: } \phi P_{n,max} = 0.85\,\phi\left[0.85f'_c(A_g - A_{st}) + f_yA_{st}\right], \qquad \phi = 0.75\]

![Tied column section with eight longitudinal bars, a perimeter tie and a diamond tie](/static/figures/str/les-conc-column.svg)

The longitudinal steel ratio \(\rho_g = A_{st}/A_g\) must be between **1% and 8%** (4% is the practical upper limit where bars are spliced).

**Example 6.4.** A 16 in × 16 in tied column has eight #8 bars (\(A_{st}\) = 6.32 in²), \(f'_c\) = 5,000 psi and \(f_y\) = 60,000 psi.

\[\rho_g = \frac{6.32}{256} = 2.47\%\ \text{(OK)}\]

\[P_o = 0.85(5)(256 - 6.32) + 60(6.32) = 1{,}061 + 379 = 1{,}440\ \text{kips}\]

\[\phi P_{n,max} = 0.80(0.65)(1{,}440) = 749\ \text{kips}\]

With a spiral instead of ties, \(0.85(0.75)(1{,}440) = 918\) kips: spirals earn both a larger φ and a larger eccentricity factor.

## 6.6 One-way slabs and development length

**One-way slabs** are designed as 12 in wide beams. Two FE-level rules:

- Minimum thickness without deflection calculations (normal-weight concrete, Grade 60): L/20 simply supported, L/24 one end continuous, L/28 both ends continuous, L/10 cantilever.
- Shrinkage and temperature steel perpendicular to the main bars: \(0.0018A_g\) for Grade 60.

**Development length** is how far a bar must extend past the point of maximum stress to reach yield. The simplified ACI form, for clear spacing and cover not less than \(d_b\), with uncoated bottom bars:

\[l_d = \frac{f_y\psi_t\psi_e}{20\lambda\sqrt{f'_c}}d_b \ \ (\#7 \text{ and larger}), \qquad l_d = \frac{f_y\psi_t\psi_e}{25\lambda\sqrt{f'_c}}d_b \ \ (\#6 \text{ and smaller})\]

For a #8 bar with \(f'_c\) = 4,000 psi: \(60{,}000/(20\sqrt{4{,}000}) = 47.4\,d_b = 47\) in. The factor \(\psi_t\) = 1.3 for top bars with more than 12 in of fresh concrete below them.

<div class="watch" markdown="1">
**Watch for these traps**

- Taking the square root of f′c in ksi. \(\sqrt{f'_c}\) always uses psi: \(\sqrt{4{,}000} = 63.2\).
- Using \(d\) where \(h\) belongs (column area) or \(h\) where \(d\) belongs (beam moment arm).
- Using a = c. The depth of the stress block is \(a = \beta_1c\).
- Forgetting the 0.80 (tied) or 0.85 (spiral) factor on the column strength.
- Counting one leg of a U-stirrup. \(A_v\) includes every leg crossing the crack.
</div>

## Check yourself

**6.1** A beam with b = 10 in and d = 18 in has \(A_s\) = 2.00 in², \(f'_c\) = 4,000 psi and \(f_y\) = 60,000 psi. Find \(\phi M_n\) and confirm the section is tension-controlled.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(a = 2.00(60)/(0.85 \times 4 \times 10) = 3.53\) in, \(c = 3.53/0.85 = 4.15\) in, \(\varepsilon_t = 0.003(18 - 4.15)/4.15 = 0.0100 \ge 0.005\), so φ = 0.90. \(\phi M_n = 0.90(2.00)(60)(18 - 1.76)/12 = 146\) kip-ft.
</details>

**6.2** For the same beam (b = 10 in, d = 18 in, \(f'_c\) = 4,000 psi), what is \(\phi V_c\), and above what \(V_u\) are minimum stirrups required?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\phi V_c = 0.75(2)\sqrt{4{,}000}(10)(18)/1{,}000 = 17.1\) kips. Minimum stirrups are required where \(V_u > \tfrac12\phi V_c = 8.5\) kips.
</details>

**6.3** A 14 in × 14 in tied column has four #9 bars (\(A_{st}\) = 4.00 in²), \(f'_c\) = 4,000 psi and \(f_y\) = 60,000 psi. Find \(\phi P_{n,max}\) and \(\rho_g\).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\rho_g = 4.00/196 = 2.04\%\). \(\phi P_{n,max} = 0.80(0.65)[0.85(4)(196 - 4.00) + 60(4.00)] = 0.52(652.8 + 240) = 464\) kips.
</details>

## Key points of Part 6

- \(U = 1.2D + 1.6L\) (or 1.4D). φ = 0.90 for tension-controlled flexure (\(\varepsilon_t \ge 0.005\)), 0.65 tied and 0.75 spiral columns, 0.75 shear.
- \(a = A_sf_y/(0.85f'_cb)\), \(c = a/\beta_1\), \(M_n = A_sf_y(d - a/2)\); \(\beta_1\) = 0.85 up to 4,000 psi, down 0.05 per 1,000 psi, not below 0.65.
- \(\varepsilon_t = 0.003(d - c)/c\) tells you φ. \(A_{s,min} = \max(3\sqrt{f'_c}, 200)b_wd/f_y\).
- \(V_c = 2\lambda\sqrt{f'_c}b_wd\), \(V_s = A_vf_yd/s\), spacing ≤ d/2 (or d/4 when \(V_s > 4\sqrt{f'_c}b_wd\)).
- Short columns: \(0.80\phi P_o\) tied, \(0.85\phi P_o\) spiral, with \(P_o = 0.85f'_c(A_g - A_{st}) + f_yA_{st}\) and 1% ≤ ρg ≤ 8%.

## Module summary: what to find in the Handbook

| Part | Topic | Key relations |
|---|---|---|
| 1 | Loads | load combinations (1.2D + 1.6L, 1.4D); tributary areas; load paths from slab to beam to girder to column |
| 2 | Determinacy and analysis | determinacy and stability counts; reactions, shear and moment; truss member forces |
| 3 | Deflections and columns | Handbook beam deflection tables (Mechanics of Materials chapter); unit load method; superposition; Euler buckling \(P_{cr} = \pi^2EI/(KL)^2\) with K values |
| 4 | Indeterminate structures | propped cantilever and fixed-end moments; superposition and compatibility |
| 5 | Steel | \(0.90F_yA_g\), \(0.75F_uA_e\); \(0.90F_yZ_x\) and the Lb zones; \(F_{cr}\) and \(\phi_cP_n\); bolts and welds (not in the handbook; know them); H1-1 |
| 6 | Reinforced concrete | Whitney block, \(M_n = A_sf_y(d - a/2)\), β₁ and φ; \(V_c\), \(V_s\) and spacing; \(0.80\phi P_o\) |

## Exam strategy for Structural Engineering

1. **Start with the Handbook tables.** Beam selection, column strength and many deflections are a table lookup, not a calculation.
2. **Factor the loads first.** Most design questions give service loads; apply 1.2D + 1.6L before anything else.
3. **Check units at the square root.** \(\sqrt{f'_c}\) uses psi; convert the answer to kips at the end.
4. **Name the limit state.** For steel tension, compute both yielding and rupture; for beams, check \(L_b\) against \(L_p\) and \(L_r\) before using \(M_p\).
5. **Use the larger slenderness.** For a column, compare KL/r about both axes; the weak axis usually wins.
6. **Confirm φ for concrete beams.** A quick \(\varepsilon_t\) check tells you whether 0.90 applies.
7. **Round bolts and bars up, spacing down.** A design answer must be at least as strong as required.
8. **Sanity-check the size of the answer.** A W18 beam carries a few hundred kip-ft; a 16 in concrete column carries several hundred kips.

You've finished the Structural Engineering review. Test yourself with the **25-question, 75-minute quiz**: about 3 minutes per question, as on the exam, with a worked solution for every question.
