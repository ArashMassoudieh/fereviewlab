---
{"slug": "water-resources-5-groundwater", "domain": "WRE", "part": 5,
 "title": "Groundwater and Wells",
 "summary": "Aquifers and their properties, Darcy's law, seepage velocity and travel time, transmissivity and storativity, well drawdown with the Thiem equations, and flow nets for seepage under dams.",
 "sort_order": 10, "reading_minutes": 20,
 "videos": [
            {"title": "FE review: groundwater and Darcy's law", "url": "https://www.youtube.com/watch?v=kZhMNDrvjyM", "minutes": 14}],
 "quiz": {"name": "Water Resources quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on water resources and environmental engineering, about 3 minutes each"}}
---
Groundwater supplies about a third of U.S. public water systems and almost all rural wells. FE groundwater questions come down to a handful of equations: Darcy's law, the seepage velocity, and the steady-state well equations.

## 5.1 Aquifers

* An **aquifer** is a saturated formation that yields useful amounts of water: sands, gravels, fractured rock.
* An **aquitard** (confining layer) transmits water very slowly: clays, silts, shale.
* An **unconfined** (water-table) aquifer has the water table as its upper boundary, at atmospheric pressure. Pumping it actually drains the pores.
* A **confined** aquifer is sandwiched between aquitards and is under pressure. Water in a well rises above the top of the aquifer to the **piezometric (potentiometric) surface**. If that surface is above the ground, the well flows on its own (artesian).

Key storage properties:

| Property | Definition | Typical values |
|---|---|---|
| Porosity \(n\) | void volume / total volume | sand 0.25–0.40, clay 0.40–0.60 |
| Specific yield \(S_y\) | water that drains by gravity / total volume | sand 0.2–0.3, clay < 0.05 |
| Effective porosity \(n_e\) | the connected pores that carry flow | often taken as \(\approx S_y\) |
| Storativity \(S\) | water released per unit area per unit drop in head | confined: \(10^{-5}\)–\(10^{-3}\); unconfined \(\approx S_y\) |

Clay has a high porosity but yields almost nothing: its water is held by the tiny pores.

**Check yourself 5.1.** The water table in an unconfined aquifer (\(S_y = 0.15\)) drops 2 m over an area of 1 km². How much water was removed?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(V = S_y \cdot A \cdot \Delta h = 0.15(1 \times 10^6)(2) = 300{,}000\ \text{m}^3\).
</details>

## 5.2 Darcy's law

Flow through porous media is proportional to the hydraulic gradient:

\[Q = K\,i\,A \qquad i = \frac{\Delta h}{L}\]

\(K\) is the **hydraulic conductivity** (m/day, ft/day, or cm/s), \(i\) the head drop per unit length along the flow path, and \(A\) the **total** cross-sectional area (solids and voids). The **Darcy velocity** (specific discharge) is \(q = Q/A = Ki\).

| Material | Typical K (m/day) | Typical K (cm/s) |
|---|---|---|
| Clean gravel | 100–1,000 | \(10^{-1}\)–1 |
| Clean sand | 1–100 | \(10^{-3}\)–\(10^{-1}\) |
| Silty sand | 0.1–1 | \(10^{-4}\)–\(10^{-3}\) |
| Silt | 0.001–0.1 | \(10^{-6}\)–\(10^{-4}\) |
| Clay | < 0.001 | < \(10^{-6}\) |

Because only the pores carry water, the water actually moves faster than the Darcy velocity. The **seepage (pore, linear) velocity** is

\[v_s = \frac{Ki}{n_e}\]

Use \(v_s\) for **travel time**: how long a contaminant takes to reach a well.

> **Example 5.1.** A sand aquifer 10 m thick has K = 50 m/day and effective porosity 0.25. The head drops 2 m over 400 m. Find the flow per meter of aquifer width and the travel time across the 400 m.
>
> \(i = 2/400 = 0.005\). Flow per meter of width: \(q' = Ki\,b = 50(0.005)(10) = 2.5\ \text{m}^3/\text{day per m}\).
>
> Darcy velocity \(Ki = 0.25\ \text{m/day}\). Seepage velocity \(v_s = 0.25/0.25 = 1.0\ \text{m/day}\).
>
> Travel time \(= 400/1.0 = 400\ \text{days}\). Using the Darcy velocity would give 1,600 days, four times too long.

<div class="watch" markdown="1">
**Watch out:** \(Q = KiA\) uses the **full** area, but travel time uses the **seepage** velocity \(Ki/n_e\). Mixing them up is the most common groundwater mistake, and it's always a wrong answer choice.
</div>

## 5.3 Transmissivity

For horizontal flow through a whole aquifer of thickness \(b\), it's convenient to lump K and b together:

\[T = K\,b \qquad (\text{m}^2/\text{day or ft}^2/\text{day})\]

Then the flow per unit width is simply \(T\,i\).

**Check yourself 5.2.** A confined aquifer is 25 m thick with K = 30 m/day. What is its transmissivity?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(T = Kb = 30(25) = 750\ \text{m}^2/\text{day}\).
</details>

## 5.4 Wells: steady-state drawdown (Thiem)

Pumping a well lowers the head around it in a **cone of depression**. The **drawdown** \(s\) at any distance is the original head minus the pumped head. Far enough away (the **radius of influence** \(R\)), the drawdown is zero.

For steady flow, the Thiem equations relate the pumping rate to the heads \(h_1\) and \(h_2\) (measured from the bottom of the aquifer) at two radii \(r_1 < r_2\). They are in the Handbook.

**Confined aquifer:**

\[Q = \frac{2\pi K b\,(h_2 - h_1)}{\ln(r_2/r_1)} = \frac{2\pi T\,(h_2 - h_1)}{\ln(r_2/r_1)}\]

![Well in a confined aquifer](/static/figures/wre/les-confined-well.svg)

**Unconfined aquifer** (the saturated thickness itself shrinks, so the heads are squared):

\[Q = \frac{\pi K\,(h_2^2 - h_1^2)}{\ln(r_2/r_1)}\]

![Well in an unconfined aquifer](/static/figures/wre/les-unconfined-well.svg)

The two observation points can be two observation wells, or the pumped well itself (\(r_1\) = well radius) and the radius of influence (\(r_2 = R\), where \(h_2\) is the original head).

> **Example 5.2 (USCS).** A well fully penetrating a confined aquifer 40 ft thick pumps 500 gpm. At steady state, observation wells 50 ft and 200 ft away show heads that differ by 3 ft. Find K and T.
>
> \(Q = 500/448.8 = 1.114\ \text{cfs}\).
>
> \(K = \dfrac{Q\ln(r_2/r_1)}{2\pi b(h_2 - h_1)} = \dfrac{1.114\,\ln 4}{2\pi(40)(3)} = 0.00205\ \text{ft/s} = 177\ \text{ft/day}\) (a clean sand).
>
> \(T = Kb = 177(40) = 7{,}080\ \text{ft}^2/\text{day}\).

> **Example 5.3.** A well in an unconfined aquifer (K = 20 m/day) reaches steady state. At 10 m from the well the saturated thickness is 18 m, and at 60 m it is 20 m. Find the pumping rate.
>
> \(Q = \dfrac{\pi(20)(20^2 - 18^2)}{\ln(60/10)} = \dfrac{\pi(20)(76)}{1.792} = 2{,}665\ \text{m}^3/\text{day} = 30.8\ \text{L/s}\).

<div class="watch" markdown="1">
**Watch out:** in the unconfined equation, \(h\) is the saturated thickness **above the aquifer base**, not the drawdown. Squaring drawdowns instead of heads is a classic wrong answer. Also keep K and Q in the same time units (per day vs. per second).
</div>

**Check yourself 5.3.** A 0.30-m-diameter well in a confined aquifer with T = 500 m²/day pumps 0.02 m³/s. The radius of influence is 100 m. Find the drawdown at the well.

<details class="check" markdown="1">
<summary>Show answer</summary>

Convert T: \(500/86{,}400 = 5.79 \times 10^{-3}\ \text{m}^2/\text{s}\). Then

\(s_w = \dfrac{Q\ln(R/r_w)}{2\pi T} = \dfrac{0.02\,\ln(100/0.15)}{2\pi(5.79 \times 10^{-3})} = 3.58\ \text{m}\).
</details>

**Unsteady flow.** Before steady state, drawdown grows with time. The **Theis** equation (with the well function \(W(u)\)) and its straight-line simplification, **Cooper–Jacob**, describe this. They are used to find T and S from pumping tests. On the FE, know that they exist and what they're used for. Neither is in the handbook (10.6), so a problem that needs one would give the equation.

## 5.5 Flow nets and seepage under dams

For two-dimensional seepage, such as under a dam or through an earth embankment, sketch a **flow net**: flow lines (paths water follows) crossed at right angles by equipotential lines (lines of equal head), forming roughly square cells.

![Flow net under a concrete dam](/static/figures/wre/les-flow-net.svg)

The seepage per unit length of dam is

\[q = K\,H\,\frac{N_f}{N_d}\]

\(H\) is the total head loss (upstream minus downstream water level), \(N_f\) is the number of **flow channels** (spaces between flow lines), and \(N_d\) is the number of **equipotential drops**.

> **Example 5.4.** The flow net under the dam shown has 4 flow channels and 12 equipotential drops. The head difference is 12 m, and the soil has K = \(5 \times 10^{-6}\) m/s. Find the seepage per meter of dam.
>
> \(q = (5 \times 10^{-6})(12)(4/12) = 2.0 \times 10^{-5}\ \text{m}^3/\text{s per m} = 1.73\ \text{m}^3/\text{day per m}\).

Count channels, not lines: 5 flow lines (including the boundaries) bound 4 channels.

## Key points of Part 5

* Darcy: \(Q = KiA\) with the full area. Seepage velocity \(v_s = Ki/n_e\) for travel times.
* \(T = Kb\). Released water = \(S_y \cdot A \cdot \Delta h\) (unconfined) or \(S \cdot A \cdot \Delta h\) (confined).
* Thiem, confined: \(Q = 2\pi Kb(h_2 - h_1)/\ln(r_2/r_1)\). Unconfined: \(Q = \pi K(h_2^2 - h_1^2)/\ln(r_2/r_1)\).
* Flow nets: \(q = KH\,N_f/N_d\).
