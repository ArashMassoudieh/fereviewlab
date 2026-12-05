---
{"slug": "dynamics-2-rigid-body-inertia", "domain": "DYN", "part": 2,
 "title": "Rigid-Body Kinematics and Mass Moments of Inertia",
 "summary": "Rotation about a fixed axis, belts and gears, rolling without slipping, the instant center, and mass moments of inertia with the parallel-axis theorem.",
 "sort_order": 5, "reading_minutes": 20,
 "videos": [
            {"title": "FE review: kinematics of rigid bodies", "url": "https://www.youtube.com/watch?v=eW0q2kXMo3k", "minutes": 9},
            {"title": "FE review: mass moment of inertia", "url": "https://www.youtube.com/watch?v=Dtx0hMavyek", "minutes": 12}],
 "quiz": {"name": "Dynamics quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on dynamics, about 2.5 minutes each"}}
---
A rigid body has size, so it can **rotate** as well as translate. This part covers how rotating bodies move (kinematics) and how mass is distributed about an axis (the mass moment of inertia), which Part 3 needs for \(\Sigma M = I\alpha\).

## 2.1 Rotation about a fixed axis

Every point of a body rotating about a fixed axis has the same angular position \(\theta\), angular velocity \(\omega = d\theta/dt\), and angular acceleration \(\alpha = d\omega/dt\). These mirror the straight-line definitions, and with **constant \(\alpha\)** so do the equations:

\[\omega = \omega_0 + \alpha t \qquad \theta = \theta_0 + \omega_0 t + \tfrac12 \alpha t^2 \qquad \omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0)\]

Use **radians**. Convert rpm with \(\omega = \text{rpm} \times 2\pi/60\), and revolutions with \(\theta = 2\pi \times \text{rev}\).

> **Example 2.1.** A flywheel accelerates uniformly from rest to 1,800 rpm in 6 s. Find its angular acceleration and the number of revolutions it makes.
>
> \(\omega = 1{,}800(2\pi/60) = 188.5\) rad/s, so \(\alpha = 188.5/6 = 31.4\) rad/s².
>
> \(\theta = \tfrac12(31.4)(6)^2 = 565.5\) rad \(= 565.5/2\pi = 90\) revolutions. (Shortcut: average speed 900 rpm × 0.1 min = 90 rev.)

### Velocity and acceleration of a point

A point at distance \(r\) from the axis moves on a circle:

\[v = r\omega \qquad a_t = r\alpha \qquad a_n = r\omega^2 \qquad a = \sqrt{a_t^2 + a_n^2}\]

> **Example 2.2.** A wheel of radius 0.3 m rotates at 10 rad/s with \(\alpha = 4\) rad/s². For a point on the rim: \(v = 0.3(10) = 3.0\) m/s, \(a_t = 0.3(4) = 1.2\) m/s², \(a_n = 0.3(10)^2 = 30\) m/s², and \(a = \sqrt{1.2^2 + 30^2} = 30.0\) m/s².
>
> At any practical speed the normal (centripetal) part dominates.

### Belts and gears

Where two bodies touch without slipping, the **contact points have the same speed**:

- **Meshing gears:** \(r_A\omega_A = r_B\omega_B\). Gears turn in opposite directions.
- **Belt or chain:** every point of the belt has the speed \(v = r_A\omega_A = r_B\omega_B\). Pulleys turn the same way (unless the belt is crossed).

So \(\omega_B/\omega_A = r_A/r_B\): the smaller wheel spins faster. A 50 mm gear at 600 rpm driving a 150 mm gear turns it at \(600(50/150) = 200\) rpm.

## 2.2 Rolling without slipping

For a wheel of radius \(r\) rolling on a fixed surface without slipping, the contact point is momentarily at rest, so the center moves at

\[v_G = r\omega \qquad a_G = r\alpha\]

Because the contact point has zero velocity, it is the **instant center** of rotation: every point moves as if the wheel were pivoting about it, at speed \(\omega\) times its distance from the contact point.

![Rolling wheel: velocities measured from the contact point](/static/figures/dyn/les-rot-rolling.svg)

> **Example 2.3.** A wheel of diameter 0.6 m rolls at 15 m/s.
>
> \(\omega = v/r = 15/0.3 = 50\) rad/s. The top point moves at \(50(0.6) = 30\) m/s (twice the center speed). A point on the rim level with the center is \(\sqrt2(0.3)\) from the contact point, so it moves at \(50(0.424) = 21.2\) m/s at 45°.

## 2.3 General plane motion and the instant center

A body that both translates and rotates (a connecting rod, a sliding ladder) is in **general plane motion**. The velocity of any point B relates to another point A by

\[\mathbf v_B = \mathbf v_A + \boldsymbol\omega \times \mathbf r_{B/A}\]

The quickest method on the FE is usually the **instant center (IC)**: draw lines perpendicular to the velocities of two points; they meet at the IC. Then \(v = \omega \times (\text{distance from IC})\) for every point.

![Sliding ladder: the instant center is where the perpendiculars meet](/static/figures/dyn/les-rot-ladder.svg)

> **Example 2.4.** A 5 m ladder slides with its foot A moving away from the wall at 2 m/s. When A is 3 m from the wall (so B is 4 m up), find the ladder's angular velocity and the speed of B.
>
> The perpendicular to \(v_A\) (vertical through A) and the perpendicular to \(v_B\) (horizontal through B) meet at the IC, 4 m above A and 3 m from B.
>
> \(\omega = v_A/4 = 0.5\) rad/s, so \(v_B = 0.5(3) = 1.5\) m/s downward.
>
> Check: \(x^2 + y^2 = 25\) gives \(x\dot x + y\dot y = 0\), so \(3(2) + 4\dot y = 0\) and \(\dot y = -1.5\) m/s. ✓

## 2.4 Mass moment of inertia

The **mass moment of inertia** measures how mass is distributed about an axis; it is the rotational counterpart of mass in \(\Sigma M = I\alpha\):

\[I = \int r^2\,dm\]

Its units are **kg·m²** (SI) or **slug·ft²** = lb·ft·s² (US). Convert weight to mass first: \(m = W/g\) with \(g = 32.2\) ft/s².

<div class="watch" markdown="1">
**Watch out:** don't confuse this with the **area** moment of inertia from Statics (in⁴ or mm⁴), which is used for beam bending and buckling. Dynamics uses **mass** times distance squared. The Handbook has separate tables; on the exam, check the units of the answer choices.
</div>

The Handbook tabulates common shapes (mass \(m\), about the axis shown):

| Shape | Axis | \(I\) |
|---|---|---|
| Slender rod, length \(L\) | Through center, perpendicular to rod | \(mL^2/12\) |
| Slender rod, length \(L\) | Through one end, perpendicular to rod | \(mL^2/3\) |
| Thin ring or hoop, radius \(R\) | Through center, perpendicular to ring | \(mR^2\) |
| Solid disk or cylinder, radius \(R\) | Its own axis | \(mR^2/2\) |
| Solid sphere, radius \(R\) | Through center | \(2mR^2/5\) |
| Thin rectangular plate, sides \(a\) and \(b\) | Through center, perpendicular to plate | \(m(a^2 + b^2)/12\) |

A hoop has all its mass at radius \(R\), so it has twice the moment of inertia of a solid disk of the same mass and radius.

### Parallel-axis theorem

For an axis parallel to one through the mass center G, at distance \(d\):

\[I = I_G + m d^2\]

\(I_G\) is the **smallest** moment of inertia among all parallel axes, and the theorem only works when starting from the axis through G.

![Slender rod: axis through the center vs. through the end](/static/figures/dyn/les-inertia-rod.svg)

> **Example 2.5.** A 6 kg rod 2 m long, about an axis through one end:
>
> \(I = \dfrac{6(2)^2}{12} + 6(1)^2 = 2 + 6 = 8\) kg·m², which matches \(mL^2/3 = 6(4)/3 = 8\) kg·m². ✓

### Radius of gyration

The **radius of gyration** \(k\) is the distance at which the whole mass could be concentrated to give the same \(I\):

\[I = m k^2 \qquad k = \sqrt{I/m}\]

Problems often give \(k\) instead of \(I\) for irregular bodies such as flywheels and gears: just compute \(I = mk^2\).

### Composite bodies

Add the parts, each about the **same axis** (using the parallel-axis theorem for each):

> **Example 2.6.** A pendulum is a 3 kg slender rod 1.2 m long, pivoted at its top end, with a 5 kg solid disk of radius 0.15 m attached at the bottom (disk center 1.35 m from the pivot). Find \(I\) about the pivot and the radius of gyration.
>
> | Part | \(I_G\) (kg·m²) | \(md^2\) (kg·m²) | \(I_{pivot}\) (kg·m²) |
> |---|---|---|---|
> | Rod, about its end | | | \(3(1.2)^2/3 = 1.440\) |
> | Disk | \(5(0.15)^2/2 = 0.056\) | \(5(1.35)^2 = 9.113\) | 9.169 |
> | Total | | | 10.61 |
>
> \(k = \sqrt{10.61/8} = 1.15\) m.

> **Example 2.7 (US units).** A solid disk weighs 64.4 lb and has a radius of 1.5 ft. Then \(m = 64.4/32.2 = 2\) slugs and \(I = \tfrac12(2)(1.5)^2 = 2.25\) slug·ft².

## Check yourself

**1.** A wheel turning at 300 rpm slows uniformly to rest in 20 revolutions. Find its angular deceleration and the time it takes to stop.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\omega_0 = 300(2\pi/60) = 31.4\) rad/s and \(\theta = 20(2\pi) = 125.7\) rad.

\(0 = 31.4^2 - 2\alpha(125.7)\), so \(\alpha = 3.93\) rad/s². Time \(= \omega_0/\alpha = 31.4/3.93 = 8.0\) s.
</details>

**2.** A bicycle wheel of radius 0.35 m rolls without slipping at 7 m/s. What are its angular velocity and the speed of the top of the tire?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\omega = 7/0.35 = 20\) rad/s. The top is \(2r = 0.70\) m from the contact point, so it moves at \(20(0.70) = 14\) m/s, twice the bike's speed.
</details>

**3.** Find the mass moment of inertia of a 4 kg solid sphere of radius 0.1 m about an axis tangent to its surface.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(I_G = \tfrac25(4)(0.1)^2 = 0.016\) kg·m². The tangent axis is \(d = R = 0.1\) m from G, so \(I = 0.016 + 4(0.1)^2 = 0.056\) kg·m².
</details>

## Key points of Part 2

- Fixed-axis rotation uses the same constant-acceleration equations with \(\theta, \omega, \alpha\) in **radians**.
- A point at radius \(r\): \(v = r\omega\), \(a_t = r\alpha\), \(a_n = r\omega^2\).
- Gears and belts: equal speed at the contact, so \(r_A\omega_A = r_B\omega_B\).
- Rolling without slipping: \(v_G = r\omega\); the contact point is the instant center, and the top moves at \(2v_G\).
- Instant center: intersection of the perpendiculars to two known velocity directions.
- Mass moment of inertia (kg·m², slug·ft²) is not the area moment of inertia (in⁴); use the Handbook's mass table.
- Parallel axis: \(I = I_G + md^2\), always starting from the axis through G. Radius of gyration: \(I = mk^2\).
