---
{"slug": "structures-5-steel", "domain": "STR", "part": 5,
 "title": "Steel Design",
 "summary": "AISC steel design at FE level: LRFD and ASD, tension members (yielding, rupture, net area, shear lag), beams (Mp, lateral-torsional buckling, shear), columns (KL/r and Fcr), bolts, fillet welds, and the interaction equation.",
 "sort_order": 11, "reading_minutes": 22,
 "videos": [
            {"title": "FE Civil Steel Design - The Design Tensile Strength ØTn", "url": "https://www.youtube.com/watch?v=SwWjOD8aaq0", "minutes": 9},
            {"title": "FE Civil Steel Design - Design Flexural Strength ΦMn", "url": "https://www.youtube.com/watch?v=E_xQhlzK-gQ", "minutes": 11}],
 "quiz": {"name": "Structural Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on structural engineering, about 3 minutes each"}}
---
FE steel questions are short checks of one limit state: the tensile strength of a plate, the moment strength of a W shape, the axial strength of a column, or the number of bolts or the length of weld for a load. The *FE Reference Handbook* reproduces the AISC 360 equations you need, plus selection tables for beams (by \(Z_x\)) and columns (available strength against effective length). It doesn't give bolt or weld strengths, so know those (Section 5.5). Most problems are solved by **finding the right equation or table row**, not by deriving anything.

## 5.1 LRFD, ASD and the materials

Every AISC check compares a required strength with an available strength:

| Method | Check | Loads |
|---|---|---|
| LRFD | \(R_u \le \phi R_n\) | factored (for example 1.2D + 1.6L) |
| ASD | \(R_a \le R_n/\Omega\) | service (for example D + L) |

\(R_n\) is the **nominal strength**, the same in both methods. The resistance factor and safety factor are linked by \(\Omega \approx 1.5/\phi\): φ = 0.90 pairs with Ω = 1.67, and φ = 0.75 with Ω = 2.00. The FE exam mostly uses LRFD.

| Steel | Shapes | \(F_y\) (ksi) | \(F_u\) (ksi) |
|---|---|---|---|
| A992 | W shapes | 50 | 65 |
| A36 | plates, angles, channels | 36 | 58 |

For all structural steel, \(E = 29{,}000\) ksi.

## 5.2 Tension members

A tension member has two limit states, and the smaller strength governs:

\[\text{Yielding (gross area):}\quad \phi_t P_n = 0.90\,F_y A_g\]

\[\text{Rupture (effective net area):}\quad \phi_t P_n = 0.75\,F_u A_e, \qquad A_e = U A_n\]

- **Net area** \(A_n\): subtract the holes across the critical section. For bolt holes, use a hole width of **d + 1/8 in** (1/16 in for the standard hole oversize, plus 1/16 in for damage).
- **Shear lag factor** U: 1.0 when every element of the cross section is connected (a plate). When only part of the section is connected, \(U = 1 - \bar{x}/l\), where \(\bar{x}\) is the distance from the connection plane to the centroid of the connected part and \(l\) is the connection length.

![Bolted tension plate: the gross section away from the holes and the net section through them](/static/figures/str/les-steel-net.svg)

**Example 5.1.** A 3/4 in × 8 in A36 plate is connected with two rows of 7/8 in bolts, two bolts across the width. Find \(\phi_t P_n\).

\[A_g = 0.75(8) = 6.00\ \text{in}^2, \qquad A_n = \left[8 - 2(0.875 + 0.125)\right](0.75) = 4.50\ \text{in}^2, \qquad U = 1.0\]

\[\text{Yielding: } 0.90(36)(6.00) = 194\ \text{kips}, \qquad \text{Rupture: } 0.75(58)(4.50) = 196\ \text{kips}\]

Yielding governs: \(\phi_t P_n = 194\) kips. (In ASD the two values are \(36(6.00)/1.67 = 129\) kips and \(58(4.50)/2.00 = 131\) kips.)

**Example 5.2.** An L4×4×1/2 A36 angle (A = 3.75 in², \(\bar{x}\) = 1.18 in) is bolted through one leg with a single line of 3/4 in bolts. The connection is 6 in long. Find \(\phi_t P_n\).

\[U = 1 - \frac{1.18}{6} = 0.803, \qquad A_n = 3.75 - (0.875)(0.5) = 3.31\ \text{in}^2, \qquad A_e = 0.803(3.31) = 2.66\ \text{in}^2\]

\[\text{Yielding: } 0.90(36)(3.75) = 122\ \text{kips}, \qquad \text{Rupture: } 0.75(58)(2.66) = 116\ \text{kips}\]

Rupture governs: 116 kips. Only one leg is connected, so the shear lag factor matters.

**Block shear** is a third check at the connection: a block of the plate tears out along a shear plane and a tension plane together. Know that it exists and that the Handbook gives \(R_n = 0.60F_uA_{nv} + U_{bs}F_uA_{nt} \le 0.60F_yA_{gv} + U_{bs}F_uA_{nt}\) with φ = 0.75. A full block shear calculation is rare on the FE.

## 5.3 Beams

### Flexure

When a beam is braced against lateral-torsional buckling and its section is **compact**, it reaches its plastic moment:

\[M_n = M_p = F_y Z_x, \qquad \phi_b = 0.90\]

Almost every W shape is compact in flexure for \(F_y = 50\) ksi; the Handbook's table footnotes flag the few that are not.

The **unbraced length** \(L_b\) decides how much of \(M_p\) the beam can use:

![Nominal moment strength against unbraced length, with the plastic, inelastic and elastic lateral-torsional buckling zones](/static/figures/str/les-steel-ltb.svg)

| Zone | Condition | \(M_n\) |
|---|---|---|
| Plastic | \(L_b \le L_p\) | \(M_p\) |
| Inelastic LTB | \(L_p < L_b \le L_r\) | \(C_b\left[M_p - (M_p - 0.7F_yS_x)\dfrac{L_b - L_p}{L_r - L_p}\right] \le M_p\) |
| Elastic LTB | \(L_b > L_r\) | \(F_{cr}S_x \le M_p\) |

\(L_p\) and \(L_r\) are listed in the Handbook's \(Z_x\) table for each shape. In the inelastic zone the table's **BF** value makes this linear: \(\phi_b M_n = C_b\left[\phi_b M_p - \phi_b BF(L_b - L_p)\right] \le \phi_b M_p\).

The moment gradient factor \(C_b \ge 1.0\) rewards a moment diagram that is not uniform:

\[C_b = \frac{12.5M_{max}}{2.5M_{max} + 3M_A + 4M_B + 3M_C}\]

where \(M_A\), \(M_B\), \(M_C\) are the moments at the quarter points of the unbraced segment. Use \(C_b = 1.0\) (conservative) unless the problem gives it or asks for it. For a simple span with a uniform load and no intermediate bracing, \(C_b = 1.14\).

**Example 5.3.** A W18×35 of A992 steel (\(Z_x\) = 66.5 in³, \(S_x\) = 57.6 in³, \(L_p\) = 4.31 ft, \(L_r\) = 12.3 ft) carries gravity load.

(a) Continuous lateral bracing:

\[\phi_b M_n = 0.90(50)(66.5)/12 = 249\ \text{kip-ft}\]

(b) Braced only at its ends, 8 ft apart, with \(C_b = 1.0\):

\[M_p = 50(66.5) = 3{,}325\ \text{kip-in}, \qquad 0.7F_yS_x = 0.7(50)(57.6) = 2{,}016\ \text{kip-in}\]

\[M_n = 3{,}325 - (3{,}325 - 2{,}016)\frac{8 - 4.31}{12.3 - 4.31} = 2{,}720\ \text{kip-in} = 227\ \text{kip-ft}, \qquad \phi_b M_n = 204\ \text{kip-ft}\]

With \(C_b = 1.14\), \(\phi_bM_n = 1.14(204) = 233\) kip-ft, still below \(\phi_bM_p = 249\) kip-ft.

**Selecting a beam.** Compute \(M_u\), find \(Z_{x,req} = M_u/(\phi_b F_y)\), and go to the Handbook's \(Z_x\) table. Shapes are grouped, with the **lightest adequate shape in bold** at the top of each group. Pick the bold shape whose \(\phi_bM_{px}\) is at least \(M_u\), then check \(L_b\) and shear.

### Shear

For rolled W shapes with \(F_y = 50\) ksi, the web almost always yields in shear before it buckles, so \(C_v = 1.0\) and \(\phi_v = 1.0\):

\[\phi_v V_n = 1.0(0.6F_y A_w C_v), \qquad A_w = d\,t_w\]

For the W18×35 (d = 17.7 in, \(t_w\) = 0.300 in): \(\phi_vV_n = 0.6(50)(17.7)(0.300) = 159\) kips, as the Handbook's table lists.

## 5.4 Columns

Column strength depends on the slenderness ratio \(KL/r\), using the **larger** of \(K_xL_x/r_x\) and \(K_yL_y/r_y\). For a W shape braced equally in both directions, the weak axis (\(r_y\)) controls.

\[F_e = \frac{\pi^2E}{(KL/r)^2}\]

| Range | Critical stress |
|---|---|
| \(\dfrac{KL}{r} \le 4.71\sqrt{E/F_y}\) (inelastic) | \(F_{cr} = 0.658^{F_y/F_e}F_y\) |
| \(\dfrac{KL}{r} > 4.71\sqrt{E/F_y}\) (elastic) | \(F_{cr} = 0.877F_e\) |

\[\phi_c P_n = 0.90\,F_{cr}A_g\]

The limit \(4.71\sqrt{E/F_y}\) is 113 for \(F_y\) = 50 ksi and 134 for \(F_y\) = 36 ksi. The 0.877 in the elastic equation allows for out-of-straightness. K values are the same as in Part 3: 1.0 for pinned–pinned, 0.5 for fixed–fixed, 2.0 for a flagpole. The AISC recommended design values (0.65, 0.80, 2.1) are slightly larger than the theoretical ones.

**Example 5.4.** A W12×65 A992 column (A = 19.1 in², \(r_y\) = 3.02 in) is 15 ft long, pinned at both ends.

\[\frac{KL}{r} = \frac{1.0(15)(12)}{3.02} = 59.6 < 113 \quad\Rightarrow\quad \text{inelastic}\]

\[F_e = \frac{\pi^2(29{,}000)}{59.6^2} = 80.6\ \text{ksi}, \qquad F_{cr} = 0.658^{50/80.6}(50) = 38.6\ \text{ksi}\]

\[\phi_cP_n = 0.90(38.6)(19.1) = 663\ \text{kips}\]

The handbook's column table (AISC Table 4–1) stops at W12×58, so W12×65 isn't in it. Its AISC Table 4-14 gives \(\phi_cF_{cr}\) against KL/r instead: at KL/r = 60, \(\phi_cF_{cr} = 34.6\) ksi, and \(34.6(19.1) = 661\) kips, the same answer within rounding.

**Example 5.5.** A W8×31 A992 column (A = 9.13 in², \(r_y\) = 2.02 in) is 20 ft long, pinned at both ends.

\[\frac{KL}{r} = \frac{240}{2.02} = 119 > 113, \quad F_e = \frac{\pi^2(29{,}000)}{119^2} = 20.3\ \text{ksi}, \quad F_{cr} = 0.877(20.3) = 17.8\ \text{ksi}\]

\[\phi_cP_n = 0.90(17.8)(9.13) = 146\ \text{kips}\]

## 5.5 Bolted and welded connections

None of the bolt and weld strengths in this section are in the handbook (10.6); know them.

### Bolts in shear

\[\phi R_n = \phi F_{nv}A_b \ \text{per shear plane}, \qquad \phi = 0.75\]

For Group A bolts (A325, now F3125 Grade A325), \(F_{nv}\) = 54 ksi with threads **included** in the shear plane (N) and 68 ksi with threads **excluded** (X). A bolt in **double shear** (two shear planes, such as a plate between two splice plates) has twice the single-shear strength.

**Example 5.6.** How many 3/4 in A325-N bolts in double shear are needed for \(P_u\) = 120 kips?

\[A_b = \frac{\pi(0.75)^2}{4} = 0.442\ \text{in}^2, \qquad \phi R_n = 0.75(54)(0.442) = 17.9\ \text{kips per plane}\]

Double shear gives 35.8 kips per bolt, and 120/35.8 = 3.4, so use **4 bolts**. Always round up.

**Bearing and tearout at holes** limit the bolt force from the plate's side: \(\phi R_n = 0.75(2.4\,d\,t\,F_u)\) for bearing, and \(0.75(1.2\,l_c\,t\,F_u)\) for tearout, where \(l_c\) is the clear distance to the edge or the next hole. Check bearing when the plate is thin.

### Fillet welds

A fillet weld fails through its **throat**, the shortest distance from the root to the face: \(0.707w\) for an equal-leg weld of size w.

![Fillet weld with equal legs w and throat 0.707w](/static/figures/str/les-steel-weld.svg)

\[\phi R_n = \phi(0.60F_{EXX})(0.707\,w)\,L, \qquad \phi = 0.75\]

For E70 electrodes (\(F_{EXX}\) = 70 ksi), each sixteenth of an inch of weld size gives

\[0.75(0.60)(70)(0.707)\left(\tfrac{1}{16}\right) = 1.392\ \text{kips per inch}\]

**Example 5.7.** Find the length of 5/16 in E70 fillet weld needed for \(P_u\) = 150 kips.

\[\phi r_n = 5(1.392) = 6.96\ \text{kips/in}, \qquad L = \frac{150}{6.96} = 21.6\ \text{in}\]

Use 22 in of weld, for example 11 in along each side of the member. Also check the base metal next to the weld, which can govern for thin plates.

## 5.6 Combined axial force and bending

A beam-column is checked with the AISC interaction equations (H1-1):

\[\frac{P_r}{P_c} \ge 0.2: \quad \frac{P_r}{P_c} + \frac{8}{9}\left(\frac{M_{rx}}{M_{cx}} + \frac{M_{ry}}{M_{cy}}\right) \le 1.0\]

\[\frac{P_r}{P_c} < 0.2: \quad \frac{P_r}{2P_c} + \left(\frac{M_{rx}}{M_{cx}} + \frac{M_{ry}}{M_{cy}}\right) \le 1.0\]

In LRFD, \(P_r = P_u\), \(P_c = \phi_cP_n\), \(M_r = M_u\) and \(M_c = \phi_bM_n\).

**Example 5.8.** The W12×65 of Example 5.4 (\(\phi_cP_n\) = 663 kips) also has \(\phi_bM_{nx}\) = 363 kip-ft. It carries \(P_u\) = 400 kips and \(M_{ux}\) = 120 kip-ft.

\[\frac{400}{663} = 0.603 \ge 0.2: \qquad 0.603 + \frac{8}{9}\left(\frac{120}{363}\right) = 0.897 \le 1.0 \quad \text{OK}\]

<div class="watch" markdown="1">
**Watch for these traps**

- Using \(F_y\) on the net area or \(F_u\) on the gross area. Yielding pairs with \(A_g\); rupture pairs with \(A_e\).
- Forgetting the extra 1/8 in on the hole width, or the shear lag factor when only one leg of an angle is connected.
- Using \(S_x\) for the plastic moment. \(M_p = F_yZ_x\); \(S_x\) appears only in \(0.7F_yS_x\) and elastic LTB.
- Using the strong-axis \(r_x\) for a column that is free to buckle about its weak axis.
- Counting a bolt in double shear as single shear, or rounding the number of bolts down.
</div>

## Check yourself

**5.1** A 5/8 in × 10 in A36 plate has two 7/8 in bolt holes across its width. Find \(\phi_tP_n\).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(A_g = 0.625(10) = 6.25\) in², \(A_n = (10 - 2 \times 1.0)(0.625) = 5.00\) in². Yielding: \(0.90(36)(6.25) = 203\) kips. Rupture: \(0.75(58)(5.00) = 218\) kips. **Yielding governs: 203 kips.**
</details>

**5.2** A W18×35 (\(\phi_bM_p\) = 249 kip-ft) spans 20 ft, simply supported and braced continuously. What is the largest factored uniform load it can carry in flexure?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(M_u = w_uL^2/8 \le 249\), so \(w_u = 8(249)/20^2 = 4.98\) kips/ft. Then check shear: \(V_u = 4.98(20)/2 = 49.8\) kips, far below \(\phi_vV_n\) = 159 kips.
</details>

**5.3** A 1/4 in E70 fillet weld must carry \(P_u\) = 100 kips. What total weld length is needed?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\phi r_n = 4(1.392) = 5.57\) kips/in, so \(L = 100/5.57 = 18.0\) in.
</details>

## Key points of Part 5

- LRFD checks \(R_u \le \phi R_n\); ASD checks \(R_a \le R_n/\Omega\), with \(\Omega \approx 1.5/\phi\).
- Tension: \(0.90F_yA_g\) or \(0.75F_uA_e\), whichever is smaller. Holes are d + 1/8 in; \(U = 1 - \bar{x}/l\).
- Beams: \(\phi_bM_p = 0.90F_yZ_x\) when \(L_b \le L_p\); the strength drops linearly to \(0.7F_yS_x\) at \(L_r\), times \(C_b\). Shear: \(\phi_vV_n = 0.6F_ydt_w\).
- Columns: the larger KL/r governs; \(F_{cr} = 0.658^{F_y/F_e}F_y\) up to \(4.71\sqrt{E/F_y}\), then \(0.877F_e\); \(\phi_cP_n = 0.90F_{cr}A_g\).
- Bolts: \(0.75F_{nv}A_b\) per shear plane (54 ksi for A325-N). Welds: 1.392 kips/in per sixteenth for E70.
- Beam-columns: the interaction sum must not exceed 1.0, with the 8/9 factor when \(P_r/P_c \ge 0.2\).
