---
{"slug": "transportation-3-traffic-flow", "domain": "TRAN", "part": 3,
 "title": "Traffic Flow and Capacity",
 "summary": "Flow, density and speed (q = vk), headway and spacing, time-mean and space-mean speed, the Greenshields model, peak hour factor and heavy vehicles, freeway and multilane level of service by density, shock waves and D/D/1 queues.",
 "sort_order": 13, "reading_minutes": 20,
 "videos": [],
 "quiz": {"name": "Transportation Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on transportation engineering, about 3 minutes each"}}
---
This is Part 3 of the six-part Transportation Engineering module. Traffic flow questions on the FE are short: one relation between flow, speed and density, a peak hour factor, or a density that sets the level of service. The skill is keeping the units straight (veh/h, veh/mi, mph, ft/s) and knowing which speed to use.

## 3.1 Flow, density and speed

Three measures describe a traffic stream:

| Measure | Symbol | Units | From |
|---|---|---|---|
| Flow (volume rate) | q | veh/h (per lane or total) | \(q = 3{,}600/\bar h\), with \(\bar h\) the mean headway in s |
| Density (concentration) | k | veh/mi | \(k = 5{,}280/\bar s\), with \(\bar s\) the mean spacing in ft |
| Space-mean speed | \(v_s\) | mph | \(v_s = q/k\) |

They are tied together by the fundamental relation

\[q = v_s\,k\]

Headway is measured front-to-front in **time**; spacing is front-to-front in **distance**. Dividing spacing by headway also gives the speed: \(v = \bar s/\bar h\) in ft/s.

> **Example 3.1.** Vehicles in a lane are separated by an average headway of 2.0 s and an average spacing of 150 ft.
>
> \[q = \frac{3{,}600}{2.0} = 1{,}800\ \text{veh/h}, \qquad k = \frac{5{,}280}{150} = 35.2\ \text{veh/mi}, \qquad v_s = \frac{1{,}800}{35.2} = 51.1\ \text{mph}\]
>
> Check: \(150/2.0 = 75\) ft/s, and \(75/1.467 = 51.1\) mph.

Remember 1 mph = 1.467 ft/s (88 ft/s = 60 mph). To go from ft/s to mph, **divide** by 1.467.

## 3.2 Time-mean and space-mean speed

- **Time-mean speed** \(v_t\): the arithmetic average of spot speeds measured at a point, \(v_t = \frac{1}{n}\sum v_i\).
- **Space-mean speed** \(v_s\): the average speed over a length of road, the distance divided by the average travel time, \(v_s = \dfrac{L}{\bar t} = \dfrac{n}{\sum 1/v_i}\) (the harmonic mean of the spot speeds).

\(v_t \ge v_s\) always, because faster vehicles pass a point more often. **Use space-mean speed in q = vk** and in level-of-service work.

> **Example 3.2.** Three spot speeds are 40, 50 and 60 mph. The time-mean speed is 50.0 mph; the space-mean speed is
>
> \[v_s = \frac{3}{1/40 + 1/50 + 1/60} = 48.6\ \text{mph}\]

**Speed studies.** Spot-speed data are summarized by percentiles. The **85th-percentile speed** (the speed that 85% of drivers do not exceed) is the usual basis for setting speed limits; the **pace** is the 10 mph range containing the most vehicles.

## 3.3 The Greenshields model

Greenshields assumed that speed falls linearly with density, from the free-flow speed \(v_f\) at k = 0 to zero at the jam density \(k_j\):

\[v = v_f\left(1 - \frac{k}{k_j}\right), \qquad q = vk = v_fk - \frac{v_f}{k_j}k^2\]

The flow–density curve is a parabola. Setting dq/dk = 0 gives the **capacity** at the optimum density and speed:

\[k_m = \frac{k_j}{2}, \qquad v_m = \frac{v_f}{2}, \qquad q_{max} = \frac{v_fk_j}{4}\]

![Two Greenshields diagrams. Left: speed falls linearly from vf at zero density to zero at the jam density kj, passing vf/2 at kj/2. Right: flow rises from zero to a peak qmax = vf kj/4 at kj/2 and falls back to zero at kj.](/static/figures/tran/les-flow-greenshields.svg)

Every flow below capacity occurs at **two** states: an uncongested one (low density, high speed) and a congested one (high density, low speed).

> **Example 3.3.** A lane has \(v_f\) = 65 mph and \(k_j\) = 180 veh/mi.
>
> Capacity: \(q_{max} = 65(180)/4 = 2{,}925\) veh/h, at 32.5 mph and 90 veh/mi.
>
> At k = 40 veh/mi: \(v = 65(1 - 40/180) = 50.6\) mph, and \(q = 50.6(40) = 2{,}022\) veh/h.
>
> A flow of 1,800 veh/h solves \(1{,}800 = 65k - (65/180)k^2\): k = 34.2 veh/mi (at 52.7 mph) or k = 145.8 veh/mi (at 12.3 mph).

## 3.4 Peak hour factor and flow rate

Traffic is not uniform within the hour. The **peak hour factor** compares the hourly volume V with the highest 15-minute count \(V_{15}\):

\[PHF = \frac{V}{4V_{15}}, \qquad 0.25 \le PHF \le 1.0\]

Capacity analysis uses the **peak 15-minute flow rate**, \(V/PHF = 4V_{15}\), in veh/h.

> **Example 3.4.** An approach carries 2,400 veh in the peak hour, with 660 veh in the busiest 15 minutes. \(PHF = 2{,}400/[4(660)] = 0.909\), and the peak flow rate is \(2{,}400/0.909 = 2{,}640\) veh/h.

## 3.5 Heavy vehicles and passenger-car equivalents

Trucks and buses take more room and accelerate more slowly than cars. The HCM converts them to **passenger-car equivalents** \(E_T\) (about 2.0 on level freeway terrain, more on grades) through the heavy-vehicle adjustment factor:

\[f_{HV} = \frac{1}{1 + P_T(E_T - 1)}\]

with \(P_T\) the truck fraction as a decimal. The demand flow rate in passenger cars per hour per lane is then

\[v_p = \frac{V}{PHF \times N \times f_{HV}}\]

with N the number of lanes in one direction. (Older HCM editions also divide by a driver-population factor \(f_p\); the Handbook's form, from the 6th edition HCM, has none, so leave it out unless a problem gives it.)

## 3.6 Level of service on freeways and multilane highways

Level of service (LOS) A to F describes operating quality. On **basic freeway segments** and **multilane highways** the measure is **density** in passenger cars per mile per lane:

\[D = \frac{v_p}{S}\]

where S is the average passenger-car speed. Below a breakpoint flow S equals the free-flow speed; above it, S drops (the Handbook gives the speed–flow equations and their parameters, not a chart of the curves).

| LOS | Freeway density (pc/mi/ln) | Multilane density (pc/mi/ln) |
|---|---|---|
| A | ≤ 11 | ≤ 11 |
| B | > 11–18 | > 11–18 |
| C | > 18–26 | > 18–26 |
| D | > 26–35 | > 26–35 |
| E | > 35–45 | > 35 to 40–45 (depends on FFS) |
| F | > 45, or demand exceeds capacity | demand exceeds capacity |

> **Example 3.5.** A three-lane (one direction) freeway carries 4,200 veh/h with PHF = 0.94 and 12% trucks (\(E_T\) = 2.0). The average passenger-car speed is 65 mph.
>
> \[f_{HV} = \frac{1}{1 + 0.12(2.0 - 1)} = 0.893, \qquad v_p = \frac{4{,}200}{0.94(3)(0.893)} = 1{,}668\ \text{pc/h/ln}\]
>
> \[D = \frac{1{,}668}{65} = 25.7\ \text{pc/mi/ln} \quad\Rightarrow\quad \text{LOS C (just under 26)}\]

Freeway capacity is about 2,400 pc/h/ln at a free-flow speed of 70 mph or more; a multilane highway's is about 2,200 pc/h/ln.

## 3.7 Shock waves

Where two traffic states meet (for example, free flow arriving at a bottleneck), the boundary moves at the **shock-wave speed**

\[u_w = \frac{q_2 - q_1}{k_2 - k_1}\]

A negative \(u_w\) means the boundary moves upstream, against traffic: the back of the queue grows toward the approaching drivers.

> **Example 3.6.** Upstream traffic flows at 1,500 veh/h and 30 veh/mi. A lane closure ahead discharges 1,200 veh/h at 80 veh/mi. \(u_w = (1{,}200 - 1{,}500)/(80 - 30) = -6\) mph: the back of the queue moves upstream at 6 mph.

## 3.8 Deterministic queues (D/D/1)

When arrivals exceed a bottleneck's capacity for a while, plot **cumulative arrivals** and **cumulative departures** against time. At any instant:

- the vertical gap is the **queue length** (vehicles);
- the horizontal gap is the **delay** of the vehicle arriving then;
- the area between the curves is the **total delay** (veh-h).

![Cumulative vehicles against time. Arrivals rise at 1,500 veh/h. Departures rise at 1,000 veh/h until 0.5 h, then at 2,000 veh/h until they meet the arrivals at 1.0 h. The gap at 0.5 h is the maximum queue of 250 vehicles; the shaded triangle between the curves is the total delay.](/static/figures/tran/les-flow-queue.svg)

> **Example 3.7.** Vehicles arrive at 1,500 veh/h. An incident cuts capacity to 1,000 veh/h for 30 min; afterward the queue discharges at 2,000 veh/h.
>
> Maximum queue (at 0.5 h): \((1{,}500 - 1{,}000)(0.5) = 250\) veh.
>
> Time to clear after the incident: \(250/(2{,}000 - 1{,}500) = 0.5\) h, so the queue lasts 1.0 h in all.
>
> Total delay = triangle area = \(\tfrac12(250)(1.0) = 125\) veh-h. The 1,500 vehicles arriving during that hour wait 125(60)/1,500 = 5.0 min on average.

## Check yourself

**1.** A lane follows the Greenshields model with a free-flow speed of 55 mph and a jam density of 160 veh/mi. What is its capacity, and at what speed and density does it occur?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(q_{max} = v_fk_j/4 = 55(160)/4 = \) **2,200 veh/h**, at \(v_f/2\) = **27.5 mph** and \(k_j/2\) = **80 veh/mi**.
</details>

**2.** An approach carries 1,320 veh/h with a peak hour factor of 0.88. What is the peak 15-minute flow rate, and how many vehicles arrive in the peak 15 minutes?

<details class="check" markdown="1">
<summary>Show answer</summary>

Flow rate \(= V/PHF = 1{,}320/0.88 = \) **1,500 veh/h**; the peak 15-minute count is 1,500/4 = **375 veh**.
</details>

**3.** A basic freeway segment has a demand flow rate of 1,400 pc/h/ln and an average passenger-car speed of 68 mph. What is the LOS?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(D = 1{,}400/68 = 20.6\) pc/mi/ln, between 18 and 26: **LOS C**.
</details>

## Key points of Part 3

- \(q = vk\); \(q = 3{,}600/\bar h\) (veh/h), \(k = 5{,}280/\bar s\) (veh/mi); 1 mph = 1.467 ft/s.
- Time-mean speed is the arithmetic mean of spot speeds; space-mean speed is \(L/\bar t\), the harmonic mean. \(v_t \ge v_s\); use \(v_s\) in q = vk.
- Greenshields: \(v = v_f(1 - k/k_j)\); \(q_{max} = v_fk_j/4\) at \(v_f/2\) and \(k_j/2\). Each flow below capacity has an uncongested and a congested state.
- \(PHF = V/(4V_{15})\); flow rate \(= V/PHF\).
- \(f_{HV} = 1/[1 + P_T(E_T - 1)]\); \(v_p = V/(PHF \cdot N \cdot f_{HV})\).
- Freeway and multilane LOS by density \(D = v_p/S\): 11, 18, 26, 35, 45 pc/mi/ln.
- Shock wave \(u_w = (q_2 - q_1)/(k_2 - k_1)\); negative means moving upstream.
- D/D/1: queue = vertical gap, delay = horizontal gap, total delay = area between the cumulative curves.

Next: [Part 4, Intersections and traffic control](/subjects/transportation-4-intersections-control/).
