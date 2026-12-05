---
{"slug": "dynamics-1-kinematics", "domain": "DYN", "part": 1,
 "title": "Particle Kinematics",
 "summary": "The four-part Dynamics module: particle kinematics, rigid-body kinematics and mass moments of inertia, force and acceleration, and work–energy and impulse–momentum. Part 1 reviews straight-line motion, projectiles, curved paths in normal and tangential components, and relative motion.",
 "sort_order": 5, "reading_minutes": 20,
 "videos": [
            {"title": "FE Civil review: dynamics kinematics problems", "url": "https://www.youtube.com/watch?v=Ie54JbTu_QE", "minutes": 16},
            {"title": "FE review: projectile motion", "url": "https://www.youtube.com/watch?v=Rn6BVGahe6c", "minutes": 8}],
 "quiz": {"name": "Dynamics quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on dynamics, about 2.5 minutes each"}}
---
Dynamics is worth about **4–6 questions** on the FE Civil exam. The NCEES specification lists three areas: **kinematics** (particles and rigid bodies), **mass moments of inertia**, and **force and acceleration**. Most questions are short: one or two equations from the Handbook, applied carefully.

This module has **four parts**, each about 20 minutes, followed by a 20-question quiz:

1. **Particle kinematics** (this part)
2. Rigid-body kinematics and mass moments of inertia
3. Force and acceleration
4. Work–energy and impulse–momentum

<div class="watch" markdown="1">
**How to study**

1. **Keep the *FE Reference Handbook* open** to its Dynamics chapter. It has the constant-acceleration equations, projectile relations, normal–tangential and polar components, and the mass moment of inertia table. Find each one as you read.
2. **Kinematics is geometry in time:** position, velocity and acceleration only. Forces come in Part 3.
3. **Try each Check yourself problem** before opening the answer.
</div>

## 1.1 Rectilinear motion: the three definitions

For a particle moving along a straight line with position \(s\):

\[v = \frac{ds}{dt} \qquad a = \frac{dv}{dt} = \frac{d^2 s}{dt^2} \qquad a\,ds = v\,dv\]

The third relation (from the chain rule) is the one to use when acceleration is given as a function of **position** rather than time.

### Constant acceleration

When \(a\) is constant (free fall, uniform braking), integrate once and twice:

\[v = v_0 + a t \qquad s = s_0 + v_0 t + \tfrac12 a t^2 \qquad v^2 = v_0^2 + 2a(s - s_0)\]

Pick the equation that **leaves out the quantity you don't know and don't need**. For a stopping distance with no time given, use the third.

> **Example 1.1.** A car traveling at 60 mph (88 ft/s) brakes uniformly and stops in 220 ft. Find the deceleration and the stopping time.
>
> \(0 = 88^2 + 2a(220)\), so \(a = -\dfrac{88^2}{440} = -17.6\) ft/s².
>
> \(0 = 88 + (-17.6)t\), so \(t = 5.0\) s.

<div class="watch" markdown="1">
**Watch out:** convert mph to ft/s first (multiply by 1.4667, so 60 mph = 88 ft/s) and km/h to m/s (divide by 3.6). Mixed units cause more wrong answers in this topic than wrong equations do.
</div>

### Acceleration that varies with time

If \(a = f(t)\), the constant-acceleration equations **do not apply**. Integrate instead:

\[v = v_0 + \int_0^t a\,dt \qquad s = s_0 + \int_0^t v\,dt\]

> **Example 1.2.** A particle has \(a = 6t\) m/s², with \(v_0 = 2\) m/s and \(s_0 = 0\). Find its velocity and position at \(t = 2\) s.
>
> \(v = 2 + \int_0^t 6t\,dt = 2 + 3t^2\), so \(v(2) = 14\) m/s.
>
> \(s = \int_0^t (2 + 3t^2)\,dt = 2t + t^3\), so \(s(2) = 12\) m.

If instead \(s(t)\) is given, **differentiate** to get \(v\) and \(a\). The FE often gives \(s = t^3 - 6t^2 + \dots\) and asks for the velocity or acceleration at some time, or when the particle stops (\(v = 0\)).

### Motion graphs

On a **velocity–time graph**, the slope is the acceleration and the **area under the curve is the displacement**. Many FE problems are fastest this way: split the area into rectangles and triangles.

![v–t graph: slope is acceleration and area is distance](/static/figures/dyn/les-kin-vt.svg)

> **Example 1.3.** A train accelerates uniformly from rest to 20 m/s in 10 s, runs at 20 m/s for 20 s, then decelerates uniformly to rest in 5 s. How far does it travel?
>
> Area = \(\tfrac12(10)(20) + (20)(20) + \tfrac12(5)(20) = 100 + 400 + 50 = 550\) m.

If velocity changes sign, the area below the axis counts as negative **displacement**, but adds to the total **distance traveled**. Read which one the question asks for.

## 1.2 Projectile motion

Ignoring air resistance, a projectile has **no horizontal acceleration** and a constant downward acceleration \(g\). Treat the two directions separately; they share only the time \(t\).

\[x = v_0\cos\theta\; t \qquad y = v_0\sin\theta\; t - \tfrac12 g t^2\]

\[v_x = v_0\cos\theta \;(\text{constant}) \qquad v_y = v_0\sin\theta - g t\]

![Projectile launched from a height h](/static/figures/dyn/les-proj-path.svg)

For launch and landing at the **same height** (level ground), these shortcuts follow:

\[t_{flight} = \frac{2 v_0 \sin\theta}{g} \qquad R = \frac{v_0^2 \sin 2\theta}{g} \qquad H = \frac{(v_0\sin\theta)^2}{2g}\]

Maximum range on level ground occurs at \(\theta = 45^\circ\), and complementary angles (30° and 60°) give the same range.

> **Example 1.4.** A ball is kicked at 30 m/s and 40° above level ground. Find the time of flight, the range and the maximum height.
>
> \(v_x = 30\cos 40^\circ = 22.98\) m/s and \(v_{y0} = 30\sin 40^\circ = 19.28\) m/s.
>
> \(t = \dfrac{2(19.28)}{9.81} = 3.93\) s, \(R = 22.98(3.93) = 90.3\) m, and \(H = \dfrac{19.28^2}{2(9.81)} = 18.95\) m.

<div class="watch" markdown="1">
**Watch out:** the range and time-of-flight shortcuts are **only for level ground**. When the launch point is above the landing point, solve the vertical equation for \(t\) (a quadratic), then use \(x = v_x t\).
</div>

> **Example 1.5.** A stone is thrown horizontally at 15 m/s from the top of a 20 m cliff. Where and how fast does it land?
>
> Vertical: \(20 = \tfrac12(9.81)t^2\), so \(t = 2.02\) s. Horizontal: \(x = 15(2.02) = 30.3\) m from the base.
>
> At impact \(v_y = 9.81(2.02) = 19.8\) m/s, so \(v = \sqrt{15^2 + 19.8^2} = 24.8\) m/s, at \(\tan^{-1}(19.8/15) = 52.9^\circ\) below horizontal.

## 1.3 Curved paths: normal and tangential components

On any curved path, split the acceleration into a **tangential** part (changing the speed) and a **normal** part (changing the direction), which points toward the center of curvature:

\[a_t = \frac{dv}{dt} \qquad a_n = \frac{v^2}{\rho} \qquad a = \sqrt{a_t^2 + a_n^2}\]

![Normal and tangential components of acceleration](/static/figures/dyn/les-kin-nt.svg)

Here \(\rho\) is the radius of curvature (the circle radius, for circular motion). At **constant speed** \(a_t = 0\), but the particle still accelerates: \(a_n = v^2/\rho\).

> **Example 1.6.** A car on a curve of radius 400 ft is traveling at 45 mph (66 ft/s) and speeding up at 4 ft/s². Find the magnitude of its acceleration.
>
> \(a_n = \dfrac{66^2}{400} = 10.89\) ft/s² and \(a_t = 4\) ft/s², so \(a = \sqrt{10.89^2 + 4^2} = 11.6\) ft/s².

For circular motion, \(v = r\omega\) and \(a_n = r\omega^2\). This links to rigid-body rotation in Part 2.

### Polar (radial and transverse) components, briefly

When position is given as \(r(t)\) and \(\theta(t)\) (a slider on a rotating arm, a radar tracking a plane), use the radial and transverse components from the Handbook:

\[v_r = \dot r \qquad v_\theta = r\dot\theta \qquad a_r = \ddot r - r\dot\theta^2 \qquad a_\theta = r\ddot\theta + 2\dot r\dot\theta\]

The \(2\dot r\dot\theta\) term (Coriolis) is the one most often forgotten. On the FE these are usually plug-in problems: find \(\dot r\), \(\ddot r\), \(\dot\theta\), \(\ddot\theta\) at the instant given, then substitute.

## 1.4 Relative motion

Velocities add as vectors:

\[\mathbf{v}_B = \mathbf{v}_A + \mathbf{v}_{B/A}\]

where \(\mathbf{v}_{B/A}\) is the velocity of B as seen by an observer moving with A. The same holds for positions and accelerations. Draw the vector triangle; most problems are right triangles.

> **Example 1.7.** A boat moves at 4 m/s relative to the water, and the river current is 3 m/s. The river is 100 m wide.
>
> If the boat points straight across, its ground speed is \(\sqrt{4^2 + 3^2} = 5\) m/s and it drifts downstream as it crosses.
>
> To travel straight across, it must head upstream at \(\sin^{-1}(3/4) = 48.6^\circ\) from the straight-across line. Its crossing speed is then \(\sqrt{4^2 - 3^2} = 2.65\) m/s, and the crossing takes \(100/2.65 = 37.8\) s.

## Check yourself

**1.** A stone is dropped from rest into a well and hits the water 3.0 s later (ignore the time for the sound to travel up). How deep is the water surface?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(s = \tfrac12 g t^2 = \tfrac12(9.81)(3.0)^2 = 44.1\) m.
</details>

**2.** On level ground, what launch angle gives the longest range, and how far does a projectile launched at 25 m/s travel at that angle?

<details class="check" markdown="1">
<summary>Show answer</summary>

45°, because \(\sin 2\theta\) is largest at \(2\theta = 90^\circ\). Then \(R = \dfrac{v_0^2}{g} = \dfrac{25^2}{9.81} = 63.7\) m.
</details>

**3.** A train on a curve of radius 600 m is moving at 30 m/s and slowing down at 0.5 m/s². What is the magnitude of its acceleration?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(a_n = \dfrac{30^2}{600} = 1.5\) m/s² and \(a_t = -0.5\) m/s², so \(a = \sqrt{1.5^2 + 0.5^2} = 1.58\) m/s². Slowing down changes the sign of \(a_t\), not the magnitude of the total.
</details>

## Key points of Part 1

- \(v = ds/dt\), \(a = dv/dt\), and \(a\,ds = v\,dv\) when \(a\) depends on position.
- Constant-acceleration equations only when \(a\) is **constant**; otherwise integrate or differentiate.
- On a v–t graph, slope = acceleration and area = displacement.
- Projectiles: horizontal velocity constant, vertical acceleration \(-g\), shared time. The range formula is for **level ground only**.
- Curved paths: \(a_t = dv/dt\) and \(a_n = v^2/\rho\) toward the center; even constant speed has \(a_n\).
- Relative motion: \(\mathbf v_B = \mathbf v_A + \mathbf v_{B/A}\); draw the vector triangle.
- Convert units first: 60 mph = 88 ft/s, and 1 m/s = 3.6 km/h.
