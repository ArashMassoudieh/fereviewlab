---
{"slug": "water-resources-3-pumps-distribution", "domain": "WRE", "part": 3,
 "title": "Pumps and Water Distribution",
 "summary": "Total dynamic head, pump and system curves, power and efficiency, pumps in series and parallel, NPSH and cavitation, the affinity laws, water demand and storage, and the Hardy Cross method for pipe networks.",
 "sort_order": 10, "reading_minutes": 20,
 "videos": [
            {"title": "FE/PE problem: monthly pump operating cost", "url": "https://www.youtube.com/watch?v=qqKwHGcb4pk", "minutes": 7}],
 "quiz": {"name": "Water Resources quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on water resources and environmental engineering, about 3 minutes each"}}
---
Most water reaches its users through pumps and a network of pipes. This part connects the pump equations from Fluid Mechanics (Part 4 of that module) to how real pumping systems are sized, and then covers how much water a town needs and how a pipe network shares it.

## 3.1 Total dynamic head and the system curve

The **total dynamic head** (TDH) is the head a pump must add. From the energy equation between the supply water surface and the delivery point:

\[h_p = (z_2 - z_1) + \frac{p_2 - p_1}{\gamma} + \frac{V_2^2 - V_1^2}{2g} + h_L\]

Between two open reservoirs the pressure and velocity terms vanish, leaving **static lift plus losses**. Because both friction and minor losses grow with \(V^2\), and so with \(Q^2\), the head the piping system demands is

\[H_{system} = H_{static} + KQ^2\]

This is the **system curve**. It starts at the static head (at zero flow) and rises as a parabola.

## 3.2 Pump curves and the operating point

A centrifugal pump's manufacturer supplies its **pump curve**: the head it delivers at each flow rate, for a given speed and impeller diameter. Head is highest at shutoff (zero flow) and falls as flow increases. The same chart usually shows efficiency, which peaks at the **best efficiency point** (BEP), plus power and NPSH required.

The pump runs where the two curves cross. There, the head the pump supplies equals the head the system needs.

![Pump and system curves](/static/figures/wre/les-pump-system-curve.svg)

> **Example 3.1.** A pump's curve is \(H = 50 - 1000Q^2\), and the system curve is \(H = 20 + 1500Q^2\) (H in m, Q in m³/s). Find the operating point and the power input at 75% efficiency.
>
> Set them equal: \(50 - 1000Q^2 = 20 + 1500Q^2\), so \(Q^2 = 30/2500\) and \(Q = 0.110\ \text{m}^3/\text{s}\).
>
> \(H = 20 + 1500(0.012) = 38.0\ \text{m}\).
>
> \(P = \gamma Q H/\eta = 9.81(0.110)(38.0)/0.75 = 54.4\ \text{kW}\).

## 3.3 Power and efficiency

* **Water (hydraulic) power:** \(P_w = \gamma Q H\).
* **Brake power** (the shaft power the motor must supply): \(P_b = \gamma Q H/\eta_p\).
* **Electrical input:** divide again by the motor efficiency, \(P_e = P_b/\eta_m\).

A handy USCS shortcut, with Q in gpm and H in ft:

\[\text{bhp} = \frac{Q\,H}{3960\,\eta}\]

> **Example 3.2 (USCS).** A pump delivers 1,000 gpm against a TDH of 150 ft at 78% efficiency. Find the water horsepower and brake horsepower.
>
> \(Q = 1000/448.8 = 2.23\ \text{cfs}\). Water power: \(62.4(2.23)(150)/550 = 37.9\ \text{hp}\).
>
> Brake power: \(37.9/0.78 = 48.6\ \text{hp}\). Check with the shortcut: \(1000(150)/[3960(0.78)] = 48.6\ \text{hp}\).

**Check yourself 3.1.** What brake horsepower does a pump need to deliver 500 gpm at 120 ft of head with 75% efficiency?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\text{bhp} = 500(120)/[3960(0.75)] = 20.2\ \text{hp}\).
</details>

## 3.4 Pumps in series and in parallel

* **Series** (one discharging into the next): the same flow passes through both, and the **heads add**. Use series pumps for high lifts.
* **Parallel** (side by side, sharing suction and discharge headers): each pump delivers its own share at the same head, and the **flows add**. Use parallel pumps to meet a wide range of demand.

To find the combined operating point, build the combined pump curve and intersect it with the *same* system curve.

> **Example 3.3.** Two of the pumps from Example 3.1 are combined. Find the flow with them in parallel and in series.
>
> **Parallel:** each pump carries \(Q/2\), so the combined curve is \(H = 50 - 1000(Q/2)^2 = 50 - 250Q^2\). With the system curve: \(30 = 1750Q^2\), so \(Q = 0.131\ \text{m}^3/\text{s}\) at \(H = 45.7\ \text{m}\).
>
> **Series:** the heads double, \(H = 100 - 2000Q^2\). With the system curve: \(80 = 3500Q^2\), so \(Q = 0.151\ \text{m}^3/\text{s}\) at \(H = 54.3\ \text{m}\).
>
> Neither arrangement doubles the flow of one pump (0.110 m³/s), because the system curve rises. Here, with a large static head, series gives more flow.

## 3.5 NPSH and cavitation

If the pressure at the pump inlet drops to the liquid's **vapor pressure**, vapor bubbles form and then collapse violently inside the impeller. This is **cavitation**: noise, vibration, lost performance, and pitted metal. To prevent it, the **net positive suction head available** must exceed the **NPSH required** that the manufacturer lists:

\[NPSH_A = \frac{p_{atm}}{\gamma} - \frac{p_v}{\gamma} + z_s - h_{L,suction}\]

Here \(z_s\) is the height of the supply water surface **above** the pump inlet (negative for a suction lift), and \(h_{L,suction}\) is the loss in the suction pipe. Work in **absolute** pressures.

> **Example 3.4.** A pump sits 3.0 m above the water surface of its supply sump. Water is at 20°C (\(p_v = 2.34\ \text{kPa}\)), the atmosphere is 101.3 kPa, and suction losses are 0.8 m. The pump requires an NPSH of 4.5 m. Is it safe from cavitation?
>
> \(NPSH_A = 101.3/9.81 - 2.34/9.81 - 3.0 - 0.8 = 10.33 - 0.24 - 3.0 - 0.8 = 6.29\ \text{m}\).
>
> Since 6.29 m > 4.5 m, it's acceptable, with about 1.8 m of margin.

<div class="watch" markdown="1">
**Watch out:** NPSH problems get worse with **hot water** (higher vapor pressure), **high altitude** (lower atmospheric pressure), **long suction lines** (more loss), and **higher flow** (NPSH required rises with Q). Lowering the pump relative to the water is the usual fix.
</div>

## 3.6 The affinity laws

For the same pump at a different speed \(N\) (or for a geometrically similar impeller of diameter \(D\) at the same speed):

\[\frac{Q_2}{Q_1} = \frac{N_2}{N_1} \qquad \frac{H_2}{H_1} = \left(\frac{N_2}{N_1}\right)^2 \qquad \frac{P_2}{P_1} = \left(\frac{N_2}{N_1}\right)^3\]

Replace \(N\) with \(D\) for an impeller trimmed by a small amount. Variable-speed drives save energy because power drops with the **cube** of speed.

> **Example 3.5.** A pump delivers 100 L/s at 40 m of head and draws 50 kW at 1,750 rpm. Estimate its performance at 1,450 rpm.
>
> Ratio: \(1450/1750 = 0.829\).
>
> \(Q = 100(0.829) = 82.9\ \text{L/s}\), \(H = 40(0.829)^2 = 27.5\ \text{m}\), and \(P = 50(0.829)^3 = 28.4\ \text{kW}\).

**Check yourself 3.2.** An impeller is trimmed to 90% of its original diameter. By what factors do the flow, head, and power change (at the same speed)?

<details class="check" markdown="1">
<summary>Show answer</summary>

Flow × 0.90, head × 0.81, and power × 0.729 (a 27% saving).
</details>

**Specific speed**, \(N_s = N\sqrt{Q}/H^{3/4}\), describes the impeller *shape* best suited to a duty point. Low \(N_s\) suits radial-flow (centrifugal) pumps for high head and low flow. High \(N_s\) suits axial-flow (propeller) pumps for low head and high flow.

## 3.7 How much water? Demand and storage

Design flows start from the **average daily demand** (ADD): population times per-capita use. U.S. totals, including commercial use and leakage, are often 100–200 gallons per capita per day (gpcd). Demand varies, so systems are designed with peaking factors:

| Design flow | Typical multiple of ADD | Used to size |
|---|---|---|
| Maximum day demand (MDD) | 1.5–2.0 | Treatment plants, source and supply |
| Peak hour demand (PHD) | 2.0–4.0 | Distribution mains, pumping, storage |
| MDD + **fire flow** | — | Mains and storage. Often controls in small systems |

**Fire flow** requirements come from the fire code or insurance standards: roughly 500–1,500 gpm for houses and several thousand gpm for large commercial buildings, sustained for 2–4 hours.

**Pressure:** distribution pressures are typically **35–80 psi**, and a system must keep at least **20 psi** everywhere during fire flow (to protect against backflow and contamination).

**Storage** in elevated tanks or standpipes serves three purposes:

1. **Equalization:** meeting hourly peaks above the maximum-day rate, so plants and pumps can run steadily.
2. **Fire reserve:** the fire flow times its duration.
3. **Emergency reserve:** for power or main failures.

> **Example 3.6.** A town of 20,000 people uses 150 gpcd. With an MDD factor of 1.8 and a PHD factor of 3.0, find the design flows.
>
> ADD = \(20{,}000(150) = 3.0\ \text{MGD}\). MDD = \(1.8(3.0) = 5.4\ \text{MGD}\). PHD = \(3.0(3.0) = 9.0\ \text{MGD}\).

## 3.8 Pipe networks and the Hardy Cross method

Distribution mains are laid in **loops**, so that a break or a fire doesn't cut off service. In a looped network, the flow in each pipe must satisfy two rules:

1. **Continuity** at every node: flow in equals flow out (including demands).
2. **Energy** around every loop: the head losses, signed by direction, add to zero, \(\sum h = 0\).

The **Hardy Cross** method starts with flows that satisfy continuity, then corrects each loop until the energy rule holds. Write each pipe's loss as \(h = kQ^n\), with \(n = 2\) for Darcy–Weisbach and 1.85 for Hazen–Williams. Take clockwise flow as positive. The loop correction is

\[\Delta Q = -\frac{\sum kQ|Q|^{n-1}}{n\sum k|Q|^{n-1}}\]

Add \(\Delta Q\) to every pipe in the loop, keeping track of signs, and repeat until \(\Delta Q\) is negligible.

![Single pipe loop](/static/figures/wre/les-pipe-loop.svg)

> **Example 3.7.** For the loop shown (\(h = kQ^2\), clockwise positive), the assumed flows are \(Q_1 = +0.08\), \(Q_2 = +0.05\), \(Q_3 = -0.02\), and \(Q_4 = -0.04\ \text{m}^3/\text{s}\). Find the first correction.
>
> | Pipe | k | Q | \(h = kQ\lvert Q\rvert\) | \(2k\lvert Q\rvert\) |
> |---|---|---|---|---|
> | 1 | 100 | +0.08 | +0.64 | 16 |
> | 2 | 200 | +0.05 | +0.50 | 20 |
> | 3 | 300 | −0.02 | −0.12 | 12 |
> | 4 | 150 | −0.04 | −0.24 | 12 |
> | **Sum** | | | **+0.78** | **60** |
>
> \(\Delta Q = -0.78/60 = -0.013\ \text{m}^3/\text{s}\).
>
> New flows: \(Q_1 = 0.067\), \(Q_2 = 0.037\), \(Q_3 = -0.033\), and \(Q_4 = -0.053\). Continuity still holds, because the same correction circulates around the loop.
>
> A second pass gives \(\sum h = -0.025\) and \(\Delta Q = +0.0004\), so the solution has essentially converged.

The clockwise path (pipes 1 and 2) started with too much loss, so flow shifted to the counterclockwise path (pipes 4 and 3). Real networks have many loops and are solved by software, but FE questions test this single-loop idea and the two rules behind it.

## Key points of Part 3

* TDH = static lift + pressure difference + velocity heads + losses. System curve: \(H = H_s + KQ^2\).
* The operating point is where the pump curve meets the system curve.
* Brake power \(= \gamma QH/\eta\). USCS: bhp \(= QH/(3960\eta)\) with gpm and ft.
* Series: heads add. Parallel: flows add. Intersect with the same system curve.
* \(NPSH_A = p_{atm}/\gamma - p_v/\gamma + z_s - h_L\) must exceed \(NPSH_R\).
* Affinity laws: \(Q \propto N\), \(H \propto N^2\), \(P \propto N^3\).
* Demand: MDD ≈ 1.5–2 × ADD, PHD ≈ 2–4 × ADD. Keep at least 20 psi during fire flow.
* Hardy Cross: \(\sum h = 0\) around each loop. \(\Delta Q = -\sum h/(n\sum|h/Q|)\).
