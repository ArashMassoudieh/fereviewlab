---
{"slug": "dynamics-4-energy-momentum", "domain": "DYN", "part": 4,
 "title": "Work–Energy and Impulse–Momentum",
 "summary": "Work, kinetic energy and conservation of energy, power and efficiency, impulse and momentum, impacts and the coefficient of restitution. Ends with the module summary and exam strategy for Dynamics.",
 "sort_order": 5, "reading_minutes": 20,
 "videos": [{"title": "Civil FE Exam Review: Dynamics, Work, Energy and Power", "url": "https://www.youtube.com/watch?v=hZhrNJ4hMs0", "minutes": 10},
            {"title": "FE Civil Exam Review: Impulse and Momentum (Dynamics)", "url": "https://www.youtube.com/watch?v=8T9M18CKGbY", "minutes": 10}],
 "quiz": {"name": "Dynamics quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on dynamics, about 2.5 minutes each"}}
---
Newton's second law gives accelerations. When an FE question gives you **positions and speeds** instead, the work–energy method gets to the answer without ever finding an acceleration. When it gives you **times or collisions**, impulse–momentum does. Both come from \(\sum F = ma\), integrated once, so they are the fastest route to many force-acceleration questions.

## 4.1 Work

The work of a force over a displacement is the force component along the path times the distance:

\[U_{1\to2} = \int \mathbf F\cdot d\mathbf r = F\,d\cos\theta \quad\text{(constant force)}\]

| Force | Work from position 1 to 2 |
|---|---|
| Gravity (weight \(W\)) | \(-W(y_2 - y_1)\): negative going up, positive going down |
| Spring (stiffness \(k\), deformation \(x\)) | \(-\tfrac12 k(x_2^2 - x_1^2)\): negative while it is being stretched or compressed |
| Kinetic friction | \(-\mu_k N d\): always negative |
| Couple on a rotating body | \(M\,\Delta\theta\) (\(\theta\) in radians) |
| Normal force, static friction on a rolling wheel | Zero: no displacement along the force |

## 4.2 The work–energy principle

\[T_1 + \sum U_{1\to2} = T_2\]

where the kinetic energy is

\[T = \tfrac12 m v^2 \ \text{(particle)}, \qquad T = \tfrac12 m v_G^2 + \tfrac12 I_G\,\omega^2 \ \text{(rigid body)}\]

Work and energy are scalars: no components and no directions, just signs.

> **Example 4.1: stopping distance.** A 2 kg block slides at 6 m/s on a floor with \(\mu_k = 0.3\). How far does it slide?
>
> \[\tfrac12 m v^2 - \mu_k m g\,d = 0 \quad\Rightarrow\quad d = \frac{v^2}{2\mu_k g} = \frac{6^2}{2(0.3)(9.81)} = 6.12\ \text{m}\]
>
> The mass cancels. A car skidding to a stop gives the same formula.

**Conservation of energy.** When only gravity and springs do work (no friction, no applied forces), total mechanical energy is constant:

\[T_1 + V_1 = T_2 + V_2, \qquad V_g = Wy = mgh, \qquad V_e = \tfrac12 kx^2\]

![A 10 pound package is released from rest 2 feet above the top plate of a spring with stiffness 60 pounds per inch.](/static/figures/dyn/les-energy-spring.svg)

> **Example 4.2: package dropped on a spring.** A 10 lb package falls from rest onto a spring (\(k = 60\) lb/in = 720 lb/ft) whose top is 2 ft below it. Find the maximum compression \(x\).
>
> At maximum compression the package is momentarily at rest, so \(T_1 = T_2 = 0\). Gravity does positive work over the whole drop, \(2 + x\), and the spring does negative work over \(x\):
>
> \[10(2 + x) - \tfrac12(720)x^2 = 0 \quad\Rightarrow\quad 360x^2 - 10x - 20 = 0\]
>
> \[x = \frac{10 + \sqrt{10^2 + 4(360)(20)}}{2(360)} = 0.25\ \text{ft} = 3.0\ \text{in}\]
>
> The common mistake is to use only the 2 ft drop and forget that the weight keeps doing work while the spring compresses.

**Rolling bodies** carry rotational energy too. For rolling without slipping, \(\omega = v/r\), so \(T = \tfrac12(m + I_G/r^2)v^2\).

> **Example 4.3: rolling vs. sliding.** A solid cylinder rolls from rest down a slope that drops 3 m. Find its speed at the bottom.
>
> \[mgh = \tfrac12 mv^2 + \tfrac12\left(\tfrac12 mr^2\right)\left(\frac{v}{r}\right)^2 = \tfrac34 mv^2 \quad\Rightarrow\quad v = \sqrt{\tfrac43 gh} = \sqrt{\tfrac43(9.81)(3)} = 6.26\ \text{m/s}\]
>
> A frictionless sliding block would reach \(\sqrt{2gh} = 7.67\) m/s. The cylinder is slower because part of the energy goes into spinning. The static friction that makes it roll does no work.

## 4.3 Power and efficiency

Power is the rate of doing work:

\[P = \frac{dU}{dt} = Fv = M\omega, \qquad \eta = \frac{P_{out}}{P_{in}}\]

Unit conversions are where points are lost: 1 hp = 550 ft·lb/s = 745.7 W, and 1 W = 1 N·m/s.

> **Example 4.4: hoist motor.** A hoist lifts 1,500 lb at a constant 2 ft/s. The drive is 80% efficient.
>
> \[P_{out} = 1{,}500(2) = 3{,}000\ \text{ft-lb/s} = \frac{3{,}000}{550} = 5.45\ \text{hp}, \qquad P_{in} = \frac{5.45}{0.80} = 6.82\ \text{hp}\]
>
> Divide by the efficiency to get input power. Multiplying instead is the classic FE mistake.

## 4.4 Impulse and momentum

Integrating \(\sum F = ma\) over time gives:

\[m\mathbf v_1 + \sum\int_{t_1}^{t_2}\mathbf F\,dt = m\mathbf v_2\]

The **impulse** \(\int F\,dt\) equals the average force times the time. Impulse–momentum is a **vector** equation, so use components and keep signs.

> **Example 4.5: braking force (US units).** A 3,000 lb car brakes from 60 mi/h (88 ft/s) to a stop in 5 s. Find the average braking force.
>
> \[m = \frac{3{,}000}{32.2} = 93.2\ \text{slugs}, \qquad F_{avg} = \frac{m\,\Delta v}{\Delta t} = \frac{93.2(88)}{5} = 1{,}640\ \text{lb}\]
>
> If the question had asked for the stopping *distance*, work–energy would be the faster method.

**Conservation of linear momentum.** If no external impulse acts on a system (forces during a collision are internal), the total momentum is conserved:

\[\sum m\mathbf v_1 = \sum m\mathbf v_2\]

![Before: car A of 2,000 kilograms moves at 15 meters per second toward car B of 1,000 kilograms at rest. After: the two cars move together at an unknown speed v prime.](/static/figures/dyn/les-impulse-collision.svg)

> **Example 4.6: plastic impact.** In the figure, the cars lock together after the crash.
>
> \[2{,}000(15) + 0 = 3{,}000\,v' \quad\Rightarrow\quad v' = 10\ \text{m/s}\]
>
> Kinetic energy is **not** conserved: it falls from \(\tfrac12(2{,}000)(15)^2 = 225{,}000\) J to \(\tfrac12(3{,}000)(10)^2 = 150{,}000\) J. A third of it goes into deformation and heat. Never use energy conservation across an impact unless it is perfectly elastic.

## 4.5 Impacts and the coefficient of restitution

For a direct central impact, momentum gives one equation. The **coefficient of restitution** gives the second:

\[e = \frac{v_{B2} - v_{A2}}{v_{A1} - v_{B1}} = \frac{\text{speed of separation}}{\text{speed of approach}}\]

* \(e = 1\): perfectly elastic (kinetic energy conserved)
* \(e = 0\): perfectly plastic (the bodies stick together)
* A ball dropped from height \(h_1\) onto a fixed surface rebounds to \(h_2 = e^2 h_1\).

> **Example 4.7: two balls.** Ball A (1 kg) at 6 m/s hits ball B (2 kg) at rest, with \(e = 0.5\).
>
> * Momentum: \(1(6) = v_{A2} + 2v_{B2}\)
> * Restitution: \(v_{B2} - v_{A2} = 0.5(6 - 0) = 3\)
>
> Solving: \(v_{B2} = 3\) m/s and \(v_{A2} = 0\). Ball A stops dead. With \(e = 1\), the result would be \(v_{B2} = 4\) m/s and \(v_{A2} = -2\) m/s (A bounces back).

**Angular momentum, briefly.** For a rigid body rotating about a fixed axis, \(H_O = I_O\,\omega\), and the angular impulse \(\int M\,dt\) changes it. With no external moment, \(I_1\omega_1 = I_2\omega_2\): a spinning skater who pulls in their arms (smaller \(I\)) spins faster.

## Check yourself

**Check yourself 4.1.** A block slides from rest down a frictionless ramp that drops 5 ft. Find its speed at the bottom.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(v = \sqrt{2gh} = \sqrt{2(32.2)(5)} = 17.9\) ft/s. The shape of the ramp doesn't matter.
</details>

**Check yourself 4.2.** A ball is dropped from 2 m onto a floor with \(e = 0.8\). How high does it bounce?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(h_2 = e^2h_1 = 0.8^2(2) = 1.28\) m.
</details>

**Check yourself 4.3.** A motor lifts a 500 kg load at a constant 1.2 m/s with 75% efficiency. What input power does it need?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(P_{out} = mgv = 500(9.81)(1.2) = 5{,}886\) W, so \(P_{in} = 5{,}886/0.75 = 7{,}848\) W ≈ 7.85 kW.
</details>

## Key points of Part 4

* Work–energy: \(T_1 + \sum U = T_2\). Use it when the question links speed and **distance**.
* Gravity does work \(-W\Delta y\). A spring's work is \(-\tfrac12 k(x_2^2 - x_1^2)\). Friction's is always negative.
* Rigid bodies: \(T = \tfrac12 mv_G^2 + \tfrac12 I_G\omega^2\). Rolling bodies are slower than sliding ones.
* Power: \(P = Fv = M\omega\), \(P_{in} = P_{out}/\eta\), 1 hp = 550 ft·lb/s = 745.7 W.
* Impulse–momentum: \(mv_1 + \int F\,dt = mv_2\). Use it when the question links speed and **time**, and for collisions.
* Collisions conserve momentum, not kinetic energy. Use \(e\) for the second equation.

## Module summary: what to find in the Handbook

| Part | Topic | Key relations |
|---|---|---|
| 1 | Particle kinematics | \(v = v_0 + at\), \(s = v_0t + \tfrac12at^2\), \(v^2 = v_0^2 + 2as\); projectiles; \(a_n = v^2/\rho\) |
| 2 | Rigid-body kinematics and mass moments of inertia | \(v = r\omega\), \(a_t = r\alpha\), \(a_n = r\omega^2\); \(I = I_G + md^2\); \(I = mk^2\) |
| 3 | Force and acceleration | \(\sum F = ma\); \(\sum M_O = I_O\alpha\); \(\tan\theta = v^2/gr\) and rolling \(a_G = r\alpha\) (neither is in the handbook; know them) |
| 4 | Work–energy and impulse–momentum | \(T_1 + \sum U = T_2\); \(P = Fv\); \(mv_1 + \int F\,dt = mv_2\); \(e\) |

## Exam strategy for Dynamics

1. **Choose the method from what the question gives and asks:**
   * forces and acceleration (or a tension, or a normal force at an instant) → \(\sum F = ma\)
   * speeds and distances or heights → work–energy
   * speeds and times, or a collision → impulse–momentum
2. **Draw the free-body diagram** even for energy problems: it tells you which forces do work.
3. **Kinematics first.** Many questions are pure kinematics. Use the constant-acceleration equations only when the acceleration really is constant.
4. **Use mass, not weight.** In US units, \(m = W/32.2\) slugs.
5. **Mass moment of inertia ≠ area moment of inertia.** Use the Handbook's mass table, and the parallel-axis theorem from the center of mass.
6. **Radians** for \(\theta\), \(\omega\) and \(\alpha\). Convert rpm with \(\omega = 2\pi n/60\).
7. **Collisions: momentum is conserved, energy is not** (unless \(e = 1\)).
8. **Pace yourself** at about 2.5 minutes per question. Most Dynamics questions are one or two equations once the method is right.

You've finished the module. **Take the 20-question quiz**, which allows 50 minutes. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
