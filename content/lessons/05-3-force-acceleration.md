---
{"slug": "dynamics-3-force-acceleration", "domain": "DYN", "part": 3,
 "title": "Force and Acceleration",
 "summary": "Newton's second law for particles and rigid bodies: inclines with friction, connected bodies and pulleys, curves and banking, rotation about a fixed axis, and rolling.",
 "sort_order": 5, "reading_minutes": 20,
 "videos": [{"title": "Civil FE Exam Review: Dynamics, Force Acceleration", "url": "https://www.youtube.com/watch?v=Pz6OOZ3hIZU", "minutes": 11},
            {"title": "FE Exam Review: Dynamics, Kinetics of Particles", "url": "https://www.youtube.com/watch?v=HNaUR_TyigU", "minutes": 17}],
 "quiz": {"name": "Dynamics quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on dynamics, about 2.5 minutes each"}}
---
Parts 1 and 2 described motion. This part connects motion to the forces that cause it. "Force acceleration" is one of the three Dynamics subtopics in the FE specification, and most questions are a single application of \(\sum F = ma\) or \(\sum M = I\alpha\). The skill is drawing the right diagram and choosing the right direction to sum forces.

## 3.1 Newton's second law

\[\sum \mathbf F = m\mathbf a\]

Treat it as **statics with one extra term**. Draw the **free-body diagram** (every force acting on the body) and, next to it, the **kinetic diagram** (the vector \(m\mathbf a\)). The two must be equivalent, so sum components in any direction:

\[\sum F_x = ma_x, \qquad \sum F_y = ma_y\]

**Pick axes along the acceleration.** On an incline that means along and perpendicular to the slope. Then one equation gives the acceleration and the other gives the normal force.

<div class="watch" markdown="1">
**Watch out for mass units.** In US units, mass is in **slugs**: \(m = W/g = W/32.2\). A 64.4 lb block has a mass of 2 slugs, not 64.4. In SI, mass is in kg, and weight is \(mg\) newtons.
</div>

### Apparent weight

A scale reads the normal force \(N\), not the weight. In an elevator accelerating **upward** at \(a\):

\[N - mg = ma \quad\Rightarrow\quad N = m(g + a)\]

When the acceleration is downward, \(N = m(g - a)\). Note that the direction of motion doesn't matter, only the acceleration: an elevator moving up but slowing down has a downward acceleration.

> **Example 3.1: elevator scale.** A 75 kg person stands on a scale in an elevator.
>
> * Accelerating **upward** at 2 m/s²: \(N = 75(9.81 + 2) = 886\) N.
> * Accelerating **downward** at 2 m/s² (for example, slowing while going up): \(N = 75(9.81 - 2) = 586\) N.
>
> The true weight, 736 N, appears only at constant velocity.

## 3.2 Blocks on inclines with friction

For a block sliding **down** an incline of angle \(\theta\) with kinetic friction coefficient \(\mu_k\):

\[\sum F_\perp = 0:\ N = mg\cos\theta, \qquad \sum F_\parallel = ma:\ mg\sin\theta - \mu_k mg\cos\theta = ma\]

\[a = g(\sin\theta - \mu_k\cos\theta)\]

The mass cancels. For a block pushed or sliding **up** the slope, friction reverses: \(a = -g(\sin\theta + \mu_k\cos\theta)\) for the deceleration of a block coasting upward.

First check whether it slides at all: a block at rest stays put if \(\tan\theta \le \mu_s\) (Statics Part 6).

> **Example 3.2: sliding down a ramp (US units).** A 20 lb block is released on a 30° ramp with \(\mu_s = 0.25\) and \(\mu_k = 0.20\). Since \(\tan 30^\circ = 0.577 > 0.25\), it slides.
>
> \[a = 32.2(\sin 30^\circ - 0.20\cos 30^\circ) = 32.2(0.5 - 0.1732) = 10.5\ \text{ft/s}^2\]
>
> After 10 ft from rest: \(v = \sqrt{2as} = \sqrt{2(10.52)(10)} = 14.5\) ft/s. The weight never entered the calculation.

## 3.3 Connected bodies and pulleys

![Block A of 10 kilograms on a frictionless table, connected by a cord over a pulley at the table edge to block B of 5 kilograms hanging below. Both have acceleration a; the cord tension is T.](/static/figures/dyn/les-force-pulley.svg)

Bodies joined by an inextensible cord share the **same magnitude of acceleration**. With a light, frictionless pulley, the tension is the same on both sides. Write \(\sum F = ma\) for **each body separately**, in its own direction of motion, then solve together.

> **Example 3.3: table and hanging block.** In the figure, the table is frictionless.
>
> * Block A (horizontal): \(T = 10a\)
> * Block B (vertical, positive down): \(5(9.81) - T = 5a\)
>
> Adding the two equations eliminates \(T\):
>
> \[49.05 = 15a \quad\Rightarrow\quad a = 3.27\ \text{m/s}^2, \qquad T = 10(3.27) = 32.7\ \text{N}\]
>
> The tension is **less** than B's weight (49.1 N). If it weren't, B wouldn't accelerate downward.

**Shortcut for a system:** treat the connected bodies as one, using only the external driving and resisting forces along the cord: \(a = (\text{net driving force})/(\text{total mass})\). Here \(a = 49.05/15\). Then go back to one body to find \(T\).

## 3.4 Normal and tangential problems: curves, banking, loops

For curved paths, use the normal–tangential components from Part 1:

\[\sum F_t = m\frac{dv}{dt}, \qquad \sum F_n = m\frac{v^2}{\rho}\]

The normal acceleration always points **toward the center of curvature**. Some real force (friction, a normal force component, tension, gravity) must supply \(mv^2/\rho\). It is not an extra force to add to the free-body diagram.

**Flat curve (friction supplies the force):** \(\mu_s mg = mv^2/r\), so

\[v_{max} = \sqrt{\mu_s g r}\]

**Banked curve with no friction:** the horizontal component of \(N\) supplies the force.

![Cross-section of a car on a road banked at angle theta. Its weight W acts down, the normal force N is perpendicular to the road surface, and the normal acceleration points horizontally toward the center of the curve, on the low side.](/static/figures/dyn/les-force-banked.svg)

\[N\cos\theta = mg, \quad N\sin\theta = \frac{mv^2}{r} \quad\Rightarrow\quad \tan\theta = \frac{v^2}{gr}\]

> **Example 3.4: curves.**
>
> * **Flat curve:** radius 100 m, \(\mu_s = 0.6\). \(v_{max} = \sqrt{0.6(9.81)(100)} = 24.3\) m/s (87 km/h).
> * **Banking:** design speed 60 mi/h (88 ft/s) on a 1,000 ft radius with no friction needed. \(\tan\theta = 88^2/[32.2(1{,}000)] = 0.2405\), so \(\theta = 13.5^\circ\).

**Vertical circles.** At the **top** of a loop, both gravity and the track (or tension) point toward the center. The minimum speed to stay in contact is reached when the normal force drops to zero:

\[mg = \frac{mv^2}{r} \quad\Rightarrow\quad v_{min} = \sqrt{gr}\]

The same condition gives the speed at which a car leaves the ground at the crest of a hill. At the **bottom** of a circle, the tension or normal force must overcome gravity **and** supply the centripetal force:

> **Example 3.5: ball on a string.** A 0.5 kg ball swings in a vertical circle on a 1.2 m string, moving at 4 m/s at the bottom.
>
> \[T - mg = \frac{mv^2}{L} \quad\Rightarrow\quad T = 0.5\left(9.81 + \frac{4^2}{1.2}\right) = 11.6\ \text{N}\]

## 3.5 Rigid bodies

A rigid body needs a moment equation as well as the force equations:

| Motion | Equations |
|---|---|
| Translation (no rotation) | \(\sum F = ma_G\), \(\sum M_G = 0\) |
| Rotation about a fixed axis O | \(\sum M_O = I_O\,\alpha\) (plus \(\sum F = ma_G\) for the bearing reactions) |
| General plane motion (rolling) | \(\sum F = ma_G\), \(\sum M_G = I_G\,\alpha\) |

\(I\) is the **mass** moment of inertia from Part 2 (units kg·m² or slug·ft²), not the area moment from Statics.

![A solid drum of radius r turns about a fixed axle O. A cord wound on it supports a hanging mass m, which accelerates down at a = r alpha as the drum turns with angular acceleration alpha.](/static/figures/dyn/les-force-drum.svg)

> **Example 3.6: drum and hanging mass.** A solid drum (20 kg, radius 0.3 m) turns on a frictionless axle. A cord wrapped around it holds a 10 kg mass. Find the mass's acceleration.
>
> \(I_O = \tfrac12(20)(0.3)^2 = 0.9\ \text{kg}\cdot\text{m}^2\), and the cord doesn't slip, so \(a = r\alpha\).
>
> * Drum: \(\sum M_O = I_O\alpha\): \(T(0.3) = 0.9(a/0.3)\), so \(T = 10a\).
> * Mass: \(98.1 - T = 10a\).
>
> \[98.1 = 20a \quad\Rightarrow\quad a = 4.91\ \text{m/s}^2, \qquad T = 49.1\ \text{N}\]
>
> Half of \(g\): the drum's inertia acts like an extra 10 kg of mass (\(I/r^2 = 0.9/0.09 = 10\) kg).

**Rolling without slipping.** For a wheel, cylinder or ball rolling on a surface, \(a_G = r\alpha\), and friction at the contact point (static, doing no work) makes the body spin. Down an incline:

\[a_G = \frac{g\sin\theta}{1 + I_G/(mr^2)}\]

| Body | \(I_G/(mr^2)\) | \(a_G\) down the incline |
|---|---|---|
| Sliding block (frictionless) | 0 | \(g\sin\theta\) |
| Solid sphere | 2/5 | \(\tfrac57 g\sin\theta\) |
| Solid cylinder | 1/2 | \(\tfrac23 g\sin\theta\) |
| Thin hoop | 1 | \(\tfrac12 g\sin\theta\) |

> **Example 3.7: rolling cylinder.** A solid cylinder rolls without slipping down a 20° incline. \(a_G = \tfrac23(32.2)\sin 20^\circ = 7.34\) ft/s². The friction force needed is \(F = \tfrac13 mg\sin\theta\), so rolling requires \(\mu_s \ge \tfrac13\tan 20^\circ = 0.121\).

## Check yourself

**Check yourself 3.1.** In Example 3.3, the table now has \(\mu_k = 0.2\). Find the acceleration and the tension.

<details class="check" markdown="1">
<summary>Show answer</summary>

Friction on A is \(0.2(10)(9.81) = 19.6\) N. System: \(a = (49.05 - 19.62)/15 = 1.96\) m/s². Block A: \(T = 10(1.96) + 19.6 = 39.2\) N.
</details>

**Check yourself 3.2.** A car drives over the crest of a hill whose radius of curvature is 50 m. Above what speed do its wheels leave the road?

<details class="check" markdown="1">
<summary>Show answer</summary>

The normal force reaches zero when \(mg = mv^2/r\): \(v = \sqrt{9.81(50)} = 22.1\) m/s (80 km/h).
</details>

**Check yourself 3.3.** A uniform 2 m rod is pinned at one end and released from rest in a horizontal position. Find its angular acceleration at release.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\sum M_O = I_O\alpha\): \(mg(L/2) = \tfrac13 mL^2\alpha\), so \(\alpha = \dfrac{3g}{2L} = \dfrac{3(9.81)}{2(2)} = 7.36\) rad/s².
</details>

## Key points of Part 3

* \(\sum F = ma\) is statics plus the kinetic diagram. Sum forces along the acceleration.
* Mass in US units is \(W/g\) slugs.
* A scale reads \(N = m(g + a)\) with \(a\) positive upward. Only acceleration matters, not the direction of motion.
* Incline: \(a = g(\sin\theta - \mu_k\cos\theta)\) sliding down. Connected bodies: write one equation per body, with the same \(a\).
* Curves: friction or a component of \(N\) supplies \(mv^2/r\). Flat: \(v_{max} = \sqrt{\mu_s gr}\). Banked, no friction: \(\tan\theta = v^2/(gr)\). Top of a loop: \(v_{min} = \sqrt{gr}\).
* Rigid bodies: \(\sum M_O = I_O\alpha\) about a fixed axis. Rolling: \(a_G = r\alpha\) and \(a_G = g\sin\theta/(1 + I_G/mr^2)\).
