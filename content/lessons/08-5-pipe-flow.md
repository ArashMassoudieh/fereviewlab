---
{"slug": "fluid-mechanics-5-pipe-flow", "domain": "FLM", "part": 5,
 "title": "Pipe Flow, Friction, and Minor Losses",
 "summary": "Reynolds number, laminar and turbulent friction, the Moody diagram, Hazen–Williams, minor losses, and pipes in series and parallel.",
 "sort_order": 8, "reading_minutes": 20,
 "videos": [
            {"title": "FE review: internal pipe flow", "url": "https://www.youtube.com/watch?v=xzGtqV4W3X8", "minutes": 13},
            {"title": "FE problem: head loss with Hazen-Williams", "url": "https://www.youtube.com/watch?v=oFvofysl-DU", "minutes": 5}],
 "quiz": {"name": "Fluid Mechanics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on fluid mechanics, about 3 minutes each"}}
---
Part 4 left \(h_L\) as an unknown. This part shows how to calculate it: friction along the pipe (major losses) plus fittings (minor losses).

## 5.1 Laminar or turbulent: the Reynolds number

\[Re = \frac{VD}{\nu} = \frac{\rho V D}{\mu}\]

* \(Re < 2{,}100\): **laminar**. Smooth, orderly layers. Typical of slow, viscous flows such as oils.
* \(Re > 4{,}000\): **turbulent**. Nearly all water flow in civil engineering pipes.
* In between: transitional, and unpredictable.

For a **non-circular** conduit, use the **hydraulic diameter** in place of \(D\):

\[D_h = \frac{4A}{P_{wetted}}\]

For example, a full 0.3 m × 0.5 m duct has \(D_h = 4(0.15)/1.6 = 0.375\ \text{m}\). For a full circular pipe, \(D_h = D\).

**Check yourself 5.1.** Water (\(\nu = 1.0 \times 10^{-6}\ \text{m}^2/\text{s}\)) flows at 0.5 m/s in a 100-mm pipe. Is the flow laminar or turbulent?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(Re = (0.5)(0.1)/10^{-6} = 50{,}000\): **turbulent**.
</details>

## 5.2 Friction loss: Darcy–Weisbach

\[h_f = f\,\frac{L}{D}\,\frac{V^2}{2g}\]

This works for any fluid and any regime. Everything hinges on the **Darcy friction factor** \(f\).

**Laminar flow:** \(f = 64/Re\) exactly, with no roughness effect. Equivalently (Hagen–Poiseuille), \(h_f = 32\mu L V/(\gamma D^2)\).

> **Example 5.1.** Oil (\(\nu = 1.0 \times 10^{-4}\ \text{m}^2/\text{s}\)) flows at 1 m/s through 100 m of 100-mm pipe. Find the head loss.
>
> \(Re = (1)(0.1)/10^{-4} = 1{,}000\): laminar. \(f = 64/1000 = 0.064\).
>
> \(h_f = 0.064(100/0.1)(1^2/19.62) = 3.26\ \text{m}\).

<div class="watch" markdown="1">
**Watch out:** the Moody diagram in the Handbook gives the **Darcy** \(f\). Some references use the Fanning factor, which is one-quarter as large (\(16/Re\) for laminar flow). If a laminar answer looks four times too small, this is why.
</div>

## 5.3 Turbulent flow: the Moody diagram

In turbulent flow, \(f\) depends on \(Re\) and the **relative roughness** \(\varepsilon/D\). Typical roughness heights:

| Material | \(\varepsilon\) (mm) | \(\varepsilon\) (ft) |
|---|---|---|
| PVC, drawn tubing | 0.0015 | 0.000005 |
| Commercial steel | 0.045 | 0.00015 |
| Cast iron | 0.26 | 0.00085 |
| Concrete | 0.3–3 | 0.001–0.01 |

**Reading the Moody diagram:** compute \(Re\) and \(\varepsilon/D\), find \(Re\) on the bottom axis, go up to the curve for your \(\varepsilon/D\) (labeled on the right), and read \(f\) on the left. At high \(Re\), the curves flatten: this is the **fully rough** zone, where \(f\) depends only on \(\varepsilon/D\).

An explicit formula is handy on a calculator (Swamee–Jain, within about 1% of the Moody diagram):

\[f = \frac{0.25}{\left[\log_{10}\left(\dfrac{\varepsilon}{3.7D} + \dfrac{5.74}{Re^{0.9}}\right)\right]^2}\]

> **Example 5.2.** Water (\(\nu = 1.0 \times 10^{-6}\ \text{m}^2/\text{s}\)) flows at 2 m/s in a 300-mm commercial steel pipe. Find \(f\) and the head loss per kilometer.
>
> \(Re = (2)(0.3)/10^{-6} = 6.0 \times 10^5\) and \(\varepsilon/D = 0.045/300 = 0.00015\).
>
> Moody diagram (or Swamee–Jain): \(f \approx 0.0148\).
>
> \(h_f = 0.0148(1000/0.3)(2^2/19.62) = 10.0\ \text{m per km}\).

## 5.4 Hazen–Williams (water only)

Water-distribution engineers often use the empirical Hazen–Williams equation. It applies only to water in turbulent flow at ordinary temperatures. In SI units, with \(Q\) in m³/s and \(D\) and \(L\) in m:

\[h_f = \frac{10.67\, L\, Q^{1.852}}{C^{1.852}\, D^{4.87}}\]

In velocity form, \(V = k\,C\,R_h^{0.63}\,S^{0.54}\), with \(k = 0.849\) (SI) or 1.318 (USCS). Here \(R_h\) is the hydraulic radius (\(D/4\) for a full pipe) and \(S = h_f/L\).

Typical **C** values: PVC 150, new ductile iron 130–140, old cast iron 100 or less. A **higher C** means a smoother pipe and less loss.

> **Example 5.3.** Find the head loss in 1,000 m of 300-mm PVC pipe (C = 150) carrying 0.10 m³/s.
>
> \(h_f = 10.67(1000)(0.10)^{1.852}/[(150)^{1.852}(0.3)^{4.87}] = 4.93\ \text{m}\).

**Check yourself 5.2.** Holding the flow rate and \(f\) constant, what happens to the Darcy friction loss if the pipe diameter is halved?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(V\) goes up 4 times, so \(V^2\) goes up 16 times, and \(L/D\) doubles. In total, \(h_f\) is **32 times** larger (\(h_f \propto 1/D^5\)). Diameter is by far the strongest lever in pipe design.
</details>

## 5.5 Minor losses

Fittings, valves, entrances, and exits each cost a fraction of the velocity head:

\[h_m = K\,\frac{V^2}{2g}\]

| Feature | Typical K |
|---|---|
| Entrance, sharp-edged (square) | 0.5 |
| Entrance, well rounded | about 0.05 |
| Entrance, projecting (re-entrant) | 0.8–1.0 |
| Exit into a reservoir | 1.0 (all the velocity head is lost) |
| 90° standard elbow | about 0.3–0.9 |
| Gate valve, fully open | about 0.2 |
| Globe valve, fully open | about 10 |
| Sudden expansion | \((1 - A_1/A_2)^2\), using the upstream velocity |

Exam problems usually give the K values, but know that an exit loss is 1.0 and a square entrance is 0.5.

A fitting can also be expressed as an **equivalent length** of straight pipe with the same loss: \(L_e = KD/f\).

**Check yourself 5.3.** A pipe suddenly expands from 100 mm to 200 mm, with 4 m/s in the smaller pipe. Find the loss.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(K = (1 - 0.25)^2 = 0.5625\), so \(h_m = 0.5625(4^2)/19.62 = 0.459\ \text{m}\).
</details>

## 5.6 A complete pipeline

> **Example 5.4.** Two reservoirs with a 15-m difference in water surface elevation are connected by 500 m of 250-mm pipe with \(f = 0.020\), a square entrance (K = 0.5), and an exit (K = 1.0). Find the flow rate.
>
> Energy equation from one water surface to the other (both \(p = 0\), \(V = 0\)): all 15 m is lost.
>
> \[15 = \frac{V^2}{2g}\left(0.5 + 0.020\frac{500}{0.25} + 1.0\right) = \frac{V^2}{2g}(41.5)\]
>
> So \(V^2/2g = 0.361\ \text{m}\), \(V = 2.66\ \text{m/s}\), and \(Q = [\pi(0.25)^2/4](2.66) = 0.131\ \text{m}^3/\text{s}\).
>
> Here the minor losses (1.5 out of 41.5) are small. In short pipes with many fittings they can dominate.

If \(f\) isn't given, assume a value (0.02 is a good start), solve for \(V\), compute \(Re\), read a better \(f\) from the Moody diagram, and repeat. It usually converges in two passes.

## 5.7 Pipes in series and in parallel

* **Series:** the same \(Q\) flows through each pipe, and the head losses **add**.
* **Parallel:** each branch has the **same head loss** (the same two junctions), and the flows **add**.

![Pipes in parallel](/static/figures/flm/les-parallel-pipes.svg)

> **Example 5.5.** A flow of 0.20 m³/s divides between the two parallel pipes shown. Find the flow in each and the head loss.
>
> For each pipe, \(h = f(L/D)(V^2/2g)\) gives \(Q_i = A_i\sqrt{2ghD_i/(fL_i)}\), so \(Q_i \propto A_i\sqrt{D_i/L_i}\):
>
> Pipe 1: \(0.0314\sqrt{0.20/300} = 8.11 \times 10^{-4}\). Pipe 2: \(0.0491\sqrt{0.25/500} = 1.10 \times 10^{-3}\).
>
> Split the 0.20 m³/s in that ratio: \(Q_1 = 0.085\ \text{m}^3/\text{s}\) and \(Q_2 = 0.115\ \text{m}^3/\text{s}\).
>
> Head loss: \(V_1 = 0.085/0.0314 = 2.71\ \text{m/s}\), so \(h = 0.020(300/0.2)(2.71^2/19.62) = 11.2\ \text{m}\). Pipe 2 gives the same value, which is the check.

**Check yourself 5.4.** A valve with K = 5 sits in a 200-mm pipe with \(f = 0.020\). What is its equivalent length of pipe?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(L_e = KD/f = 5(0.2)/0.020 = 50\ \text{m}\).
</details>

## Key points of Part 5

* \(Re = VD/\nu\). Laminar below 2,100, turbulent above 4,000. Use \(D_h = 4A/P\) for non-circular conduits.
* Darcy–Weisbach: \(h_f = f(L/D)(V^2/2g)\). Laminar: \(f = 64/Re\). Turbulent: Moody diagram with \(\varepsilon/D\).
* Hazen–Williams: water only. A higher C means less loss.
* Minor losses \(KV^2/2g\): exit 1.0, square entrance 0.5.
* Series: losses add. Parallel: losses equal, flows add.
