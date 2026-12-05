---
{"slug": "mechanics-1-axial", "domain": "MOM", "part": 1,
 "title": "Stress, Strain, and Axial Loading",
 "summary": "The six-part Mechanics of Materials module: axial loading, torsion, shear and moment diagrams, beam stresses, deflection and columns, and combined stresses. Part 1 reviews normal, shear and bearing stress, strain and Hooke's law, axial deformation, thermal stress, and statically indeterminate bars.",
 "sort_order": 6, "reading_minutes": 20,
 "videos": [
            {"title": "FE exam review: uniaxial loading and deformation", "url": "https://www.youtube.com/watch?v=fejtn_KZIVg", "minutes": 8},
            {"title": "FE Civil review: stress-strain curves (one exam-style question)", "url": "https://www.youtube.com/watch?v=gnJl_LfQQxg", "minutes": 2}],
 "quiz": {"name": "Mechanics of Materials quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mechanics of materials, about 3 minutes each"}}
---
Mechanics of Materials is worth about **7–11 questions** on the FE Civil exam, one of the larger subjects. The NCEES specification covers shear and moment diagrams, stresses and strains (axial, torsion, bending, shear, combined), deformations, and columns. Most questions take one Handbook equation and careful units.

This module has **six parts**, each about 20 minutes, followed by a 25-question quiz:

1. **Stress, strain, and axial loading** (this part)
2. Torsion
3. Shear and moment diagrams
4. Bending and shear stresses in beams
5. Beam deflection and columns
6. Combined stresses and Mohr's circle

<div class="watch" markdown="1">
**How to study**

1. **Keep the *FE Reference Handbook* open** to its Mechanics of Materials chapter. It has the stress and strain definitions, Hooke's law, axial and thermal deformation, torsion, beam formulas, the beam deflection tables, Euler buckling, and Mohr's circle. Find each one as you read.
2. **Units cause most wrong answers here.** Work in N and mm (giving MPa) or in kips and inches (giving ksi), and convert lengths before you substitute.
3. **Try each Check yourself problem** before opening the answer.
</div>

## 1.1 Normal, shear, and bearing stress

**Normal stress** acts perpendicular to a cut and is the axial force over the area:

\[\sigma = \frac{P}{A}\]

Tension is positive and compression negative. The formula assumes the load passes through the centroid, so the stress is uniform across the section.

**Average shear stress** acts parallel to the cut:

\[\tau = \frac{V}{A}\]

For bolts and pins the key question is **how many shear planes** carry the load. In a lap joint the bolt is cut once (**single shear**, \(V = P\)). In a clevis the pin is cut twice (**double shear**, \(V = P/2\) on each plane).

![Single shear in a lap joint and double shear in a clevis](/static/figures/mom/les-axial-shear.svg)

**Bearing stress** is the contact pressure between a bolt and the plate it presses on. It is computed on the projected area, the bolt diameter times the plate thickness:

\[\sigma_b = \frac{P}{d\,t}\]

> **Example 1.1.** A clevis carries 30 kN through a 16 mm pin. The middle plate is 12 mm thick. Find the shear stress in the pin and the bearing stress on the middle plate.
>
> Pin area \(A = \pi(16)^2/4 = 201.1\) mm². Double shear: \(\tau = \dfrac{30{,}000}{2(201.1)} = 74.6\) MPa.
>
> The middle plate carries the full 30 kN: \(\sigma_b = \dfrac{30{,}000}{16(12)} = 156\) MPa.

<div class="watch" markdown="1">
**Watch out:** N/mm² is the same as MPa. Using N with m² gives Pa, so the answer comes out a million times smaller.
</div>

## 1.2 Strain and the stress–strain diagram

**Normal strain** is the change in length over the original length, and it has no units:

\[\varepsilon = \frac{\delta}{L}\]

**Shear strain** \(\gamma\) is the change in a right angle, in radians.

A tension test gives the stress–strain diagram. For mild steel the main points are:

![Stress–strain diagram for mild steel](/static/figures/mom/les-axial-stress-strain.svg)

- **Proportional limit:** the end of the straight line. Below it, stress is proportional to strain.
- **Yield point:** permanent (plastic) deformation begins. Design usually limits stress to some fraction of yield.
- **Ultimate strength:** the highest engineering stress the material reaches.
- **Fracture:** after necking, the bar breaks.

Unloading from the plastic region follows a line parallel to the elastic slope, leaving a permanent set. Brittle materials such as cast iron and concrete have no clear yield and fail at small strains. For them a 0.2% offset line defines a yield strength.

## 1.3 Hooke's law and Poisson's ratio

In the linear region:

\[\sigma = E\varepsilon \qquad \tau = G\gamma\]

where \(E\) is the modulus of elasticity and \(G\) is the shear modulus. A bar stretched in one direction contracts sideways. **Poisson's ratio** compares the two strains:

\[\nu = -\frac{\varepsilon_{lateral}}{\varepsilon_{axial}}\]

For steel \(\nu \approx 0.3\), and \(\nu\) is always between 0 and 0.5. For an isotropic material the three constants are linked:

\[G = \frac{E}{2(1+\nu)}\]

Typical values: steel has \(E = 29{,}000\) ksi (200 GPa) and \(G = 11{,}500\) ksi (about 77 GPa); aluminum has \(E = 10{,}000\) ksi (70 GPa).

## 1.4 Axial deformation

Combine \(\sigma = P/A\), \(\varepsilon = \delta/L\) and \(\sigma = E\varepsilon\):

\[\delta = \frac{PL}{AE}\]

> **Example 1.2.** A steel rod 0.75 in. in diameter and 10 ft long carries 12 kips in tension. With \(E = 29{,}000\) ksi and \(\nu = 0.3\), find the stress, the elongation and the change in diameter.
>
> \(A = \pi(0.75)^2/4 = 0.4418\) in². \(\sigma = 12/0.4418 = 27.2\) ksi.
>
> \(\delta = \dfrac{12(120)}{0.4418(29{,}000)} = 0.112\) in., using \(L = 120\) in.
>
> \(\varepsilon = 0.112/120 = 0.000937\). The lateral strain is \(-0.3(0.000937)\), so \(\Delta d = -0.000281(0.75) = -0.00021\) in.

### Bars with several segments

When the load, the area or the material changes along the bar, add the segments:

\[\delta = \sum \frac{N_i L_i}{A_i E_i}\]

Find each internal force \(N_i\) with a free body cut through that segment, taking tension as positive.

![Stepped bar with loads at B and C](/static/figures/mom/les-axial-bar.svg)

> **Example 1.3.** The steel bar above (\(E = 200\) GPa) is fixed at A. Segment AB is 1.0 m long with \(A = 500\) mm², and BC is 1.5 m long with \(A = 300\) mm². A 60 kN load acts to the right at B, and 20 kN acts to the left at C. Find the movement of C.
>
> Cut in BC and look right: \(N_{BC} = -20\) kN (compression). Cut in AB: \(N_{AB} = 60 - 20 = +40\) kN (tension).
>
> \(\delta_{AB} = \dfrac{40{,}000(1{,}000)}{500(200{,}000)} = +0.40\) mm and \(\delta_{BC} = \dfrac{-20{,}000(1{,}500)}{300(200{,}000)} = -0.50\) mm.
>
> \(\delta_C = 0.40 - 0.50 = -0.10\) mm. C moves 0.10 mm toward the wall.

## 1.5 Thermal strain and stress

A free bar heated by \(\Delta T\) expands without any stress:

\[\delta_T = \alpha L\,\Delta T \qquad \varepsilon_T = \alpha\,\Delta T\]

If the ends are held so the bar **cannot** expand, the supports push back with whatever force cancels the thermal strain:

\[\sigma = -E\alpha\,\Delta T\]

The stress does not depend on the length or the area. Steel has \(\alpha \approx 6.5\times10^{-6}\)/°F, or \(12\times10^{-6}\)/°C.

> **Example 1.4.** A steel rail is laid with its ends restrained. The temperature rises 80°F. Find the stress. How much would a free 100 ft rail lengthen?
>
> \(\sigma = 29{,}000(6.5\times10^{-6})(80) = 15.1\) ksi in compression.
>
> Free: \(\delta = 6.5\times10^{-6}(1{,}200)(80) = 0.624\) in.

If a gap \(g\) is left, the bar first closes the gap freely, and only the remaining expansion \(\delta_T - g\) is resisted.

## 1.6 Statically indeterminate axial members

When there are more unknown reactions than equilibrium equations, add a **compatibility** condition on the deformations. For a bar fixed at both ends, its total change in length must be zero.

> **Example 1.5.** A uniform bar 3 m long is fixed at both ends. A 90 kN axial load is applied 1 m from the left end. Find the reactions.
>
> Equilibrium: \(R_L + R_R = 90\). Compatibility: the left segment stretches as much as the right one shortens, so \(R_L(1) = R_R(2)\).
>
> \(R_L = 60\) kN and \(R_R = 30\) kN. The nearer support carries more, in proportion to the **far** length: \(R_L = Pb/L\).

The same idea applies to two materials sharing a load side by side, such as a steel rod inside a concrete or aluminum tube. Both shorten the same amount, so \(P_1L/(A_1E_1) = P_2L/(A_2E_2)\), and \(P_1 + P_2 = P\). The stiffer part carries more of the load.

## Check yourself

**1.** An aluminum rod (\(E = 70\) GPa) 20 mm in diameter and 2 m long carries 30 kN in tension. Find the stress and the elongation.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(A = \pi(20)^2/4 = 314.2\) mm², so \(\sigma = 30{,}000/314.2 = 95.5\) MPa.

\(\delta = \dfrac{30{,}000(2{,}000)}{314.2(70{,}000)} = 2.73\) mm.
</details>

**2.** A steel has \(E = 200\) GPa and \(\nu = 0.3\). What is its shear modulus?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(G = \dfrac{200}{2(1.3)} = 76.9\) GPa.
</details>

**3.** A steel bar (\(E = 200\) GPa, \(\alpha = 12\times10^{-6}\)/°C) is fixed between two rigid walls and heated 50°C. What stress develops?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\sigma = E\alpha\,\Delta T = 200{,}000(12\times10^{-6})(50) = 120\) MPa in compression. The length and area don't matter.
</details>

## Key points of Part 1

- \(\sigma = P/A\), \(\tau = V/A\), and bearing \(\sigma_b = P/(dt)\). Count the shear planes: double shear halves the shear stress.
- \(\varepsilon = \delta/L\); Hooke's law \(\sigma = E\varepsilon\) holds only below the proportional limit.
- \(\nu = -\varepsilon_{lat}/\varepsilon_{axial}\) and \(G = E/[2(1+\nu)]\).
- \(\delta = PL/(AE)\); for stepped bars sum \(N_iL_i/(A_iE_i)\) with the sign of each internal force.
- Free thermal growth \(\alpha L\,\Delta T\) causes no stress; fully restrained, \(\sigma = E\alpha\,\Delta T\).
- Indeterminate bars: equilibrium plus a compatibility condition on deformations.
- Keep units consistent: N and mm give MPa; kips and inches give ksi.
