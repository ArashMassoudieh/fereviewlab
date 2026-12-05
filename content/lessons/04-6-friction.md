---
{"slug": "statics-6-friction", "domain": "STAT", "part": 6,
 "title": "Static Friction",
 "summary": "Dry friction and impending motion, blocks on inclines, tipping versus sliding, wedges, and belt friction. Ends with the module summary and exam strategy for Statics.",
 "sort_order": 4, "reading_minutes": 22,
 "videos": [{"title": "FE Exam Statics - Force For Equilibrium", "url": "https://www.youtube.com/watch?v=89siT-3KfBA", "minutes": 8},
            {"title": "FE Exam: Statics - Friction - Stability of mass concrete block", "url": "https://www.youtube.com/watch?v=1S-TltZTZ1Q", "minutes": 4}],
 "quiz": {"name": "Statics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on statics, about 3 minutes each"}}
---
Friction problems are equilibrium problems with one extra condition. That condition is easy to state and easy to misuse, so this part focuses on when to apply it, and on the three classic FE settings: blocks on inclines, tipping versus sliding, and wedges and belts.

## 6.1 Dry (Coulomb) friction

When two surfaces press together with normal force \(N\), the friction force \(F\) acts **along the surface**, opposing the motion that would otherwise happen. Its size is whatever equilibrium requires, **up to a limit**:

\[F \le \mu_s N\]

* **No slip:** \(F\) is found from equilibrium, and it is **less than** \(\mu_s N\).
* **Impending motion** (on the verge of slipping): \(F = \mu_s N\).
* **Sliding:** \(F = \mu_k N\), with \(\mu_k\) slightly less than \(\mu_s\). That is dynamics, not statics.

The **angle of friction** \(\phi_s = \tan^{-1}\mu_s\) is the angle between the total surface reaction (\(N\) and \(F\) combined) and the normal when slip impends. A block on an incline is on the verge of sliding when the incline angle equals \(\phi_s\), so **it stays put if \(\tan\theta \le \mu_s\)**.

<div class="watch" markdown="1">
**Watch out:** \(F = \mu_s N\) only at **impending motion**. If a question asks for the friction force on a block that doesn't slip, find \(F\) from equilibrium. Using \(\mu_s N\) gives the maximum available friction, not the friction that actually acts.
</div>

**A three-step routine for friction problems:**

1. **Draw the FBD** with friction opposing the motion that would occur without it.
2. **Assume no slip** and solve for the \(F\) and \(N\) that equilibrium needs.
3. **Compare** \(F\) with \(\mu_s N\). If \(F \le \mu_s N\), the assumption holds. If not, the body slips.

When the question asks "what force P causes motion to begin?", skip step 3: set \(F = \mu_s N\) from the start and solve for P.

## 6.2 Blocks on inclines

![A block on a 25 degree incline, showing its weight W, the normal force N perpendicular to the slope, the friction force F along the slope, and a force P pushing up the slope.](/static/figures/stat/les-friction-incline.svg)

Resolve forces **parallel and perpendicular to the slope**. With no force across the slope, \(N = W\cos\theta\).

> **Example 6.1.** A 200-lb crate rests on a 25° incline with \(\mu_s = 0.30\).
>
> (a) Will it slide on its own? \(\tan 25° = 0.466 > 0.30\), so **yes**.
>
> (b) What force P parallel to the slope prevents sliding? The crate tends to slide **down**, so friction acts **up** the slope along with P:
>
> \[P = W(\sin\theta - \mu_s\cos\theta) = 200(0.4226 - 0.30 \times 0.9063) = 30.1\ \text{lb}\]
>
> (c) What force P starts the crate moving **up** the slope? Now friction acts **down** the slope, against P:
>
> \[P = W(\sin\theta + \mu_s\cos\theta) = 200(0.4226 + 0.2719) = 138.9\ \text{lb}\]
>
> Any P between 30.1 lb and 138.9 lb holds the crate still, with friction adjusting between its two limits.

## 6.3 Tipping vs. sliding

A tall object pushed sideways can **slide** or **tip** over its leading corner. Check both and take the smaller force:

* **Sliding** impends when \(P = \mu_s W\) (for a horizontal push on level ground).
* **Tipping** impends when the normal force has moved entirely to the corner, O. Take moments about O: \(P\,h = W\,(b/2)\).

![A crate 1 m wide and 2 m tall on level ground, pushed horizontally by P at a height of 1.5 m. Its weight W acts at the center; when tipping impends, the normal force N and friction F act at the front corner O.](/static/figures/stat/les-friction-tipping.svg)

> **Example 6.2.** A 100-kg crate, 1.0 m wide and 2.0 m tall, sits on a floor with \(\mu_s = 0.40\). A horizontal force P acts 1.5 m above the floor. Does the crate slide or tip first?
>
> \(W = 100(9.81) = 981\) N.
>
> Sliding: \(P = 0.40(981) = 392\) N.
>
> Tipping about O: \(P(1.5) = 981(0.5)\), so \(P = 327\) N.
>
> **It tips first, at 327 N.** Pushing lower makes tipping harder. The crate slides first if \(h < (b/2)/\mu_s = 0.5/0.40 = 1.25\) m.

## 6.4 Wedges

A wedge converts a modest horizontal push into a large lifting force. Every contact surface has its own friction force, and all of them oppose the motion. Using the **angle of friction** is often fastest: at each sliding surface, tilt the total reaction \(R\) by \(\phi_s\) away from the normal, against the motion.

![A wedge with a 10 degree top surface is pushed to the right under a block that carries load W. The block is held sideways by a vertical guide.](/static/figures/stat/les-friction-wedge.svg)

> **Example 6.3.** The block carries \(W = 2{,}000\) lb, and the guide is frictionless. The wedge angle is 10°, and \(\mu_s = 0.25\) on both wedge surfaces, so \(\phi_s = \tan^{-1}0.25 = 14.04°\). Find the force P that starts to raise the block.
>
> **Block.** The reaction from the wedge is tilted \(10° + 14.04° = 24.04°\) from vertical (10° from the slope's normal plus \(\phi_s\) against the motion). Its vertical component must equal W, so its horizontal component is \(W\tan 24.04°\). The guide carries that.
>
> **Wedge.** The block's reaction pushes back on the wedge with the same horizontal component, and the floor adds friction \(\mu_s W\) (the floor's normal force equals W):
>
> \[P = W\left[\tan(\alpha + \phi_s) + \tan\phi_s\right] = 2{,}000(0.446 + 0.250) = 1{,}392\ \text{lb}\]
>
> **Self-locking.** Remove P and the wedge stays in place if \(\alpha \le 2\phi_s\) here (\(10° < 28.1°\)). Shims and door stops rely on that.

## 6.5 Belt friction

For a flat belt or rope wrapped around a fixed drum, with slip impending:

\[T_2 = T_1\,e^{\mu\beta}\]

where \(T_2\) is the **tight** side (the direction it would slip toward), \(T_1\) is the slack side, and \(\beta\) is the **contact angle in radians**. One full turn is \(2\pi\).

![A belt passing over a drum with a 180 degree contact angle. The tight side is T2 and the slack side T1.](/static/figures/stat/les-friction-belt.svg)

> **Example 6.4.** A rope is wrapped 2 full turns around a post (\(\mu = 0.30\)). What pull holds a 500-lb load?
>
> \(\beta = 4\pi\), so \(e^{0.30(4\pi)} = e^{3.77} = 43.4\) and \(T_1 = 500/43.4 = 11.5\) lb. Each turn multiplies the holding power, which is why sailors take a few turns around a cleat.

> **Example 6.5.** A belt has 180° of contact on a 100-mm-radius pulley, with \(\mu = 0.35\) and a slack-side tension of 200 N. Find the maximum torque it can transmit.
>
> \(T_2 = 200e^{0.35\pi} = 200(3.00) = 601\) N, and the torque is \((T_2 - T_1)r = (601 - 200)(0.100) = 40.1\) N·m.

<div class="watch" markdown="1">
**Watch out:** \(\beta\) is in **radians**. Using 180 instead of \(\pi\) gives an absurd number, which at least makes the error obvious. Also put the larger tension on the side the belt would slip toward.
</div>

## Check yourself

**Check yourself 6.1.** A 30-kg box sits on a 20° incline with \(\mu_s = 0.40\). Does it slide? What friction force acts on it?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\tan 20° = 0.364 < 0.40\), so it doesn't slide. Friction balances the downslope weight component: \(F = mg\sin\theta = 294.3(0.342) = 101\) N. This is **less than** \(\mu_s N = 0.40(294.3)(0.940) = 111\) N, the maximum available.
</details>

**Check yourself 6.2.** A 600-lb cabinet, 3 ft wide and 4 ft tall, is pushed horizontally at its top edge on a floor with \(\mu_s = 0.5\). Does it slide or tip, and at what force?

<details class="check" markdown="1">
<summary>Show answer</summary>

Sliding: \(0.5(600) = 300\) lb. Tipping: \(P(4) = 600(1.5)\), so \(P = 225\) lb. **It tips at 225 lb.**
</details>

**Check yourself 6.3.** A rope makes one full turn around a post (\(\mu = 0.25\)). What pull holds 300 lb?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(T_1 = 300/e^{0.25(2\pi)} = 300/4.81 = 62.4\) lb.
</details>

## Key points of Part 6

* \(F \le \mu_s N\). Use \(F = \mu_s N\) only at impending motion. Otherwise get \(F\) from equilibrium.
* On an incline, a block stays put if \(\tan\theta \le \mu_s\). Friction reverses direction between "prevent sliding down" and "start moving up".
* Tipping vs. sliding: compute both forces. The smaller one happens first.
* Wedges: friction on every surface opposes the motion. The angle of friction makes the geometry quick.
* Belts: \(T_2 = T_1 e^{\mu\beta}\), with \(\beta\) in radians and \(T_2\) on the tight side.

## Module summary: what to find in the Handbook

| Part | Topic | Key relations |
|---|---|---|
| 1 | Forces, moments, resultants | Components; \(M = Fd\); \(\mathbf{M} = \mathbf{r} \times \mathbf{F}\); resultant of a distributed load = its area, at its centroid |
| 2 | Equilibrium of rigid bodies | \(\sum F_x = \sum F_y = \sum M = 0\); a reaction for every restrained motion |
| 3 | Trusses | Method of joints and method of sections; zero-force members |
| 4 | Frames, machines, cables | Two-force members first; equal and opposite pin forces; cable H is constant (the handbook has the two-force body but no frame or cable formulas; know these) |
| 5 | Centroids and inertia | \(\bar{y} = \sum A\bar{y}/\sum A\); \(I = \bar{I} + Ad^2\); \(J = I_x + I_y\); \(k = \sqrt{I/A}\) |
| 6 | Static friction | \(F \le \mu_s N\); \(\tan\theta \le \mu_s\); tipping \(Ph = Wb/2\) (not in the handbook; know it); \(T_2 = T_1 e^{\mu\beta}\), which the handbook writes \(F_1 = F_2 e^{\mu\theta}\) with \(F_1\) the force in the direction of impending motion |

## Exam strategy for Statics

1. **Always draw the free-body diagram.** Most Statics errors are a missing force or one drawn in the wrong direction. It takes 20 seconds.
2. **Sum moments about the point that kills the most unknowns.** One equation, one unknown, no simultaneous equations.
3. **Spot two-force and zero-force members first.** In trusses and frames they remove unknowns before you write anything.
4. **For a single truss member, use the method of sections**, cutting through no more than three unknown members.
5. **Keep signs honest.** A negative answer means the force points opposite to your guess. Report it with its sense (tension or compression, left or right).
6. **Centroid and inertia problems: use a table.** Holes are negative. Apply the parallel-axis theorem only from centroidal axes.
7. **Friction: decide whether motion impends.** Only then use \(F = \mu_s N\).
8. **Check units** (lb vs. kip, N vs. kN, in⁴ vs. ft⁴), and pace yourself at about 3 minutes per question.

You've finished the module. **Take the 25-question quiz**, which allows 75 minutes. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
