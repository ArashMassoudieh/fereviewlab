---
{"slug": "mechanics-2-torsion", "domain": "MOM", "part": 2,
 "title": "Torsion",
 "summary": "Shear stress and angle of twist in solid and hollow circular shafts, multi-segment and stepped shafts, power transmission and shaft sizing, and thin-walled closed sections.",
 "sort_order": 6, "reading_minutes": 20,
 "videos": [
            {"title": "FE exam review: angle of twist", "url": "https://www.youtube.com/watch?v=cSfx-2ZEb_E", "minutes": 4}],
 "quiz": {"name": "Mechanics of Materials quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mechanics of materials, about 3 minutes each"}}
---
A **torque** \(T\) twists a shaft about its axis. On the FE, torsion questions ask for the maximum shear stress, the angle of twist, the torque from a given power and speed, or the smallest diameter that keeps the stress within an allowable value. The stress and twist formulas are in the Handbook's Mechanics of Materials chapter (Torsion, Torsional Strain, and For Hollow, Thin-Walled Shafts), and \(J\) for a circle is in the Statics area-property tables. The power relation \(P = T\omega\) is not in the Mechanics of Materials chapter (it appears only under Electrical › AC Machines), and the horsepower forms are not in the Handbook at all, so know them.

## 2.1 Shear stress in circular shafts

In a circular shaft, plane sections stay plane and the shear strain grows linearly with distance from the center. So does the shear stress:

\[\tau = \frac{T\rho}{J} \qquad \tau_{max} = \frac{Tc}{J}\]

where \(\rho\) is the distance from the center, \(c\) is the outer radius, and \(J\) is the **polar moment of inertia**.

![Shaft under torque and the linear shear stress distribution](/static/figures/mom/les-torsion-shaft.svg)

\[J_{solid} = \frac{\pi c^4}{2} = \frac{\pi d^4}{32} \qquad J_{hollow} = \frac{\pi}{2}\left(c_o^4 - c_i^4\right) = \frac{\pi}{32}\left(d_o^4 - d_i^4\right)\]

For a solid shaft these combine into a handy form:

\[\tau_{max} = \frac{16T}{\pi d^3}\]

> **Example 2.1.** A solid 50 mm shaft carries a torque of 1.5 kN·m. Find the maximum shear stress.
>
> \(J = \pi(50)^4/32 = 613{,}600\) mm⁴. \(\tau_{max} = \dfrac{1.5\times10^6(25)}{613{,}600} = 61.1\) MPa.

> **Example 2.2.** A hollow shaft has \(d_o = 60\) mm and \(d_i = 40\) mm and carries 2 kN·m. Find the shear stress at the outer and inner surfaces.
>
> \(J = \dfrac{\pi}{32}(60^4 - 40^4) = 1{,}021{,}000\) mm⁴.
>
> Outer: \(\tau = \dfrac{2\times10^6(30)}{1{,}021{,}000} = 58.8\) MPa. Inner: \(\tau = 58.8(20/30) = 39.2\) MPa.

A hollow shaft puts material where the stress is high, so it is lighter for the same strength. Note that \(\tau\) is **not** zero at the inner surface of a hollow shaft; only at the center of a solid one.

<div class="watch" markdown="1">
**Watch out:** use the **radius** \(c\) in \(Tc/J\), not the diameter. With \(d\) in the formula, use \(16T/(\pi d^3)\) instead.
</div>

## 2.2 Angle of twist

The angle of twist of a shaft of length \(L\), in radians:

\[\phi = \frac{TL}{GJ}\]

This is the torsion version of \(\delta = PL/(AE)\). The product \(GJ\) is the **torsional stiffness**.

> **Example 2.3.** A solid steel shaft (\(G = 11{,}500\) ksi) 2 in. in diameter and 4 ft long carries 15 kip·in. Find the angle of twist.
>
> \(J = \pi(2)^4/32 = 1.571\) in⁴ and \(L = 48\) in.
>
> \(\phi = \dfrac{15(48)}{11{,}500(1.571)} = 0.0399\) rad \(= 2.28^\circ\).

Two scaling facts are worth remembering: \(\tau \propto 1/d^3\) and \(\phi \propto 1/d^4\).

### Multi-segment and stepped shafts

When the torque, diameter or material changes along the shaft, find the internal torque in each segment with a free body, then add the twists:

\[\phi = \sum \frac{T_i L_i}{G_i J_i}\]

![Stepped shaft fixed at A with torques at B and C](/static/figures/mom/les-torsion-stepped.svg)

> **Example 2.4.** The steel shaft above (\(G = 80\) GPa) is fixed at A. Segment AB has \(d = 40\) mm and \(L = 0.8\) m; BC has \(d = 30\) mm and \(L = 0.6\) m. Torques of 1.0 kN·m at B and 0.5 kN·m at C act in the same direction. Find the angle of twist at C and the largest shear stress.
>
> Internal torques: \(T_{BC} = 0.5\) kN·m and \(T_{AB} = 1.0 + 0.5 = 1.5\) kN·m.
>
> \(J_{AB} = \pi(40)^4/32 = 251{,}300\) mm⁴ and \(J_{BC} = \pi(30)^4/32 = 79{,}520\) mm⁴.
>
> \(\phi_{AB} = \dfrac{1.5\times10^6(800)}{80{,}000(251{,}300)} = 0.0597\) rad and \(\phi_{BC} = \dfrac{0.5\times10^6(600)}{80{,}000(79{,}520)} = 0.0472\) rad.
>
> \(\phi_C = 0.1068\) rad \(= 6.12^\circ\).
>
> Stresses: \(\tau_{AB} = 16(1.5\times10^6)/(\pi\,40^3) = 119.4\) MPa and \(\tau_{BC} = 16(0.5\times10^6)/(\pi\,30^3) = 94.3\) MPa. The larger stress is in AB, even though BC is thinner, because AB carries three times the torque.

Check every segment: the largest stress can be in the thick part if it carries more torque.

## 2.3 Power transmission

A shaft turning at angular speed \(\omega\) transmits power

\[P = T\omega\]

with \(\omega\) in rad/s. Since \(\omega = 2\pi n/60\) for \(n\) in rpm, in SI units \(P\,(\text{W}) = 2\pi n T/60\) with \(T\) in N·m.

In US units, with power in horsepower (1 hp = 550 ft-lb/s = 6,600 in-lb/s):

\[\text{hp} = \frac{T\,n}{63{,}025}\;(T \text{ in lb-in}) \qquad \text{hp} = \frac{T\,n}{5{,}252}\;(T \text{ in lb-ft})\]

> **Example 2.5.** A motor delivers 50 hp at 1,750 rpm. Find the torque, and the smallest solid shaft diameter for an allowable shear stress of 8,000 psi.
>
> \(T = \dfrac{50(63{,}025)}{1{,}750} = 1{,}801\) lb-in.
>
> From \(\tau = 16T/(\pi d^3)\): \(d = \left[\dfrac{16(1{,}801)}{\pi(8{,}000)}\right]^{1/3} = 1.05\) in.
>
> In SI: a 30 kW motor at 1,200 rpm has \(\omega = 125.7\) rad/s and \(T = 30{,}000/125.7 = 238.7\) N·m.

For a given power, torque is inversely proportional to speed. That is why high-speed shafts can be slender and low-speed shafts must be thick.

### Sizing a shaft

A design may set both an allowable stress and an allowable twist (for example, degrees per meter). Compute the diameter needed for each, and use the **larger** one.

> **Example 2.6.** A solid steel shaft (\(G = 80\) GPa) carries 1.0 kN·m. The shear stress may not exceed 60 MPa, and the twist may not exceed 1° per meter. Find the required diameter.
>
> Stress: \(d = \left[\dfrac{16(1\times10^6)}{\pi(60)}\right]^{1/3} = 43.9\) mm.
>
> Twist: 1°/m \(= 0.01745\) rad per 1,000 mm. From \(\phi/L = 32T/(\pi G d^4)\): \(d = \left[\dfrac{32(1\times10^6)}{\pi(80{,}000)(1.745\times10^{-5})}\right]^{1/4} = 52.0\) mm.
>
> The twist limit governs: use \(d = 52\) mm (or the next standard size up).

Stiffness limits often govern long shafts, and stress limits govern short, heavily loaded ones. Converting degrees to radians is the step most often skipped.

<div class="watch" markdown="1">
**Watch out:** in \(\phi = TL/(GJ)\) every length must be in the same unit. With \(T\) in N·mm, use \(L\) in mm, \(G\) in MPa (N/mm²) and \(J\) in mm⁴. With kip·in, use inches and ksi.
</div>

## 2.4 Thin-walled closed sections

For a closed thin-walled tube of any shape (a box or an oval), the **shear flow** \(q = \tau t\) is constant around the wall:

\[\tau = \frac{T}{2A_m t}\]

where \(A_m\) is the area enclosed by the **centerline** of the wall (not the material area), and \(t\) is the wall thickness at the point of interest. The stress is largest where the wall is thinnest.

> **Example 2.7.** A rectangular box tube measures 100 mm by 50 mm to the wall centerline, with a uniform 4 mm wall, and carries 2 kN·m. Find the shear stress.
>
> \(A_m = 100(50) = 5{,}000\) mm². \(\tau = \dfrac{2\times10^6}{2(5{,}000)(4)} = 50\) MPa.

The formula applies only to **closed** sections. An open section (a slit tube or a channel) is far weaker in torsion.

## Check yourself

**1.** A solid steel shaft 1.5 in. in diameter carries 5 kip·in of torque. What is the maximum shear stress?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\tau = \dfrac{16(5)}{\pi(1.5)^3} = 7.55\) ksi.
</details>

**2.** A shaft transmits 100 kW at 600 rpm. What torque does it carry?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\omega = 2\pi(600)/60 = 62.83\) rad/s, so \(T = 100{,}000/62.83 = 1{,}592\) N·m.
</details>

**3.** A solid shaft's diameter is cut in half while the torque and length stay the same. By what factors do the maximum shear stress and the angle of twist change?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\tau \propto 1/d^3\), so the stress rises by \(2^3 = 8\). \(\phi \propto 1/J \propto 1/d^4\), so the twist rises by \(2^4 = 16\).
</details>

## Key points of Part 2

- \(\tau = T\rho/J\), largest at the outer surface: \(\tau_{max} = Tc/J = 16T/(\pi d^3)\) for a solid shaft.
- \(J = \pi d^4/32\) (solid) and \(\pi(d_o^4 - d_i^4)/32\) (hollow).
- \(\phi = TL/(GJ)\) in radians; for stepped shafts sum \(T_iL_i/(G_iJ_i)\) using each segment's internal torque.
- \(P = T\omega\) with \(\omega\) in rad/s; hp \(= Tn/63{,}025\) (lb-in) or \(Tn/5{,}252\) (lb-ft).
- Sizing: find \(d\) for the stress limit and the twist limit, and take the larger.
- Thin-walled closed tubes: \(\tau = T/(2A_mt)\) with \(A_m\) enclosed by the wall centerline.
