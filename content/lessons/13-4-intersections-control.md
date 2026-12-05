---
{"slug": "transportation-4-intersections-control", "domain": "TRAN", "part": 4,
 "title": "Intersections and Traffic Control",
 "summary": "Signal timing: yellow and all-red intervals, saturation flow, lost time and effective green, capacity and v/c, Webster's cycle and green splits, critical v/c, pedestrian timing and delay; then MUTCD signs, markings, warrants, stop control and roundabouts.",
 "sort_order": 13, "reading_minutes": 21,
 "videos": [],
 "quiz": {"name": "Transportation Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on transportation engineering, about 3 minutes each"}}
---
This is Part 4 of the six-part Transportation Engineering module. FE traffic-control questions are either a signal-timing calculation (a change interval, a cycle length, a capacity) or a fact from the *Manual on Uniform Traffic Control Devices* (MUTCD). Both are covered here.

## 4.1 Change and clearance intervals

When a phase ends, drivers get a **yellow change interval** y, then usually an **all-red clearance interval** r.

The ITE yellow interval lets a driver at the critical distance either stop comfortably or proceed:

\[y = t + \frac{v}{2a + 2Gg}\]

- t: perception-reaction time, typically 1.0 s
- v: approach speed in **ft/s** (multiply mph by 1.467)
- a: deceleration rate, typically 10 ft/s²
- G: approach grade as a decimal (positive uphill, negative downhill), g = 32.2 ft/s²

The all-red interval lets a vehicle that entered at the end of yellow clear the far side:

\[r = \frac{W + L}{v}\]

with W the width to cross (stop line to the far conflict point) and L the vehicle length, typically 20 ft.

> **Example 4.1.** A 40 mph approach (58.7 ft/s) is on a 3% upgrade. With t = 1.0 s and a = 10 ft/s²:
>
> \[y = 1.0 + \frac{58.7}{2(10) + 2(0.03)(32.2)} = 1.0 + \frac{58.7}{21.93} = 3.7\ \text{s}\]
>
> The intersection is 48 ft wide: \(r = (48 + 20)/58.7 = 1.2\) s.

An upgrade shortens the yellow (gravity helps the driver stop); a downgrade lengthens it.

## 4.2 Saturation flow, lost time and effective green

Once a queue starts moving, vehicles cross the stop line at a steady **saturation headway** h. The **saturation flow rate** is

\[s = \frac{3{,}600}{h}\ \text{veh/h/ln}\]

so h = 2.0 s gives s = 1,800 veh/h/ln. (The HCM base value is 1,900 pc/h/ln, reduced by adjustment factors.)

Part of each phase is wasted: the first few drivers react and accelerate (**start-up lost time** \(l_1\)), and drivers stop using the end of the yellow (**clearance lost time** \(l_2\)). The **effective green** is the time the approach would need if it discharged at s the whole time:

\[g = G + Y - t_L, \qquad t_L = l_1 + l_2\]

where G is the displayed green and Y the yellow plus all-red. A typical \(t_L\) is about 4 s per phase. The total lost time per cycle, L, is the sum over the critical phases.

![Discharge rate against time during a phase. Flow rises over the start-up lost time l1 to the saturation flow s, stays at s, and falls off during the yellow, with clearance lost time l2 at the end. A rectangle of height s spans the effective green g, with the same area as the actual discharge curve.](/static/figures/tran/les-sig-greens.svg)

## 4.3 Capacity and the volume-to-capacity ratio

A lane group's **capacity** is its saturation flow times the fraction of the cycle that is effectively green:

\[c = s\frac{g}{C}\]

and its degree of saturation is \(X = v/c\). Above about 1.0, queues grow from cycle to cycle.

> **Example 4.2.** A lane has s = 1,800 veh/h, a displayed green of 30 s, yellow plus all-red of 5 s and 4 s lost time, in a 90 s cycle. It carries 500 veh/h.
>
> \[g = 30 + 5 - 4 = 31\ \text{s}, \qquad c = 1{,}800\left(\frac{31}{90}\right) = 620\ \text{veh/h}, \qquad X = \frac{500}{620} = 0.81\]

The **flow ratio** of a lane group is \(y = v/s\). In each phase, the lane group with the highest flow ratio is **critical**: it controls how much green the phase needs.

## 4.4 Cycle length: Webster's method

Webster's optimum cycle length minimizes delay:

\[C_0 = \frac{1.5L + 5}{1 - Y}, \qquad Y = \sum_{\text{critical}} \left(\frac{v}{s}\right)_i\]

with L the total lost time per cycle in seconds. Round up to a practical cycle (a multiple of 5 s). If Y ≥ 1, no cycle length works: the intersection needs more lanes or fewer phases.

**Green splits.** Give the total effective green, \(C - L\), to the phases in proportion to their critical flow ratios:

\[g_i = \frac{y_i}{Y}(C - L)\]

and convert back to displayed green with \(G_i = g_i - Y_i + t_{L,i}\).

![Two-phase timing diagram over a 50 s cycle. Phase 1 (north–south) shows green for 21 s, then yellow and all-red, then red. Phase 2 (east–west) is red while phase 1 runs, then green for 19 s, yellow and all-red.](/static/figures/tran/les-sig-timing.svg)

> **Example 4.3.** A two-phase signal loses 4 s per phase (L = 8 s). The critical flow ratios are 0.35 and 0.30, so Y = 0.65.
>
> \[C_0 = \frac{1.5(8) + 5}{1 - 0.65} = \frac{17}{0.35} = 48.6\ \text{s} \;\rightarrow\; \text{use } C = 50\ \text{s}\]
>
> Effective green available: 50 − 8 = 42 s. Phase 1: \(42(0.35/0.65) = 22.6\) s; phase 2: \(42(0.30/0.65) = 19.4\) s.

**Critical v/c for the intersection.** The critical lane groups together use

\[X_c = \sum\left(\frac{v}{s}\right)_{ci}\frac{C}{C - L}\]

of the available capacity. For Example 4.3, \(X_c = 0.65(50/42) = 0.77\). Solving \(X_c\) = a target (say 0.90) for C gives the minimum cycle \(C_{min} = LX_c/(X_c - Y)\).

## 4.5 Pedestrian timing and delay

**Pedestrian phase.** The MUTCD walking speed for the clearance (flashing DON'T WALK) interval is 3.5 ft/s, and the WALK interval is normally at least 7 s:

\[G_p = \text{WALK} + \frac{W_{crossing}}{3.5}\]

A 64 ft crossing needs a clearance of 64/3.5 = 18.3 s, so a minimum pedestrian time of 7 + 18.3 = 25.3 s. If a vehicle green is shorter than that, the pedestrian phase controls.

**Delay and LOS.** Signalized-intersection LOS is set by average control delay per vehicle. The uniform part of the delay is

\[d_1 = \frac{0.5C(1 - g/C)^2}{1 - \min(1, X)\,g/C}\]

For Example 4.2, \(d_1 = 0.5(90)(1 - 0.344)^2/[1 - 0.81(0.344)] = 26.8\) s/veh, before the incremental (random and oversaturation) delay is added.

| LOS | Signalized delay (s/veh) | Unsignalized (two-way or all-way stop) delay (s/veh) |
|---|---|---|
| A | ≤ 10 | ≤ 10 |
| B | > 10–20 | > 10–15 |
| C | > 20–35 | > 15–25 |
| D | > 35–55 | > 25–35 |
| E | > 55–80 | > 35–50 |
| F | > 80 | > 50 |

## 4.6 Signs (MUTCD)

Shape and color tell a driver what a sign means before it can be read.

| Shape | Use |
|---|---|
| Octagon | STOP only |
| Equilateral triangle (point down) | YIELD only |
| Circle | highway-rail grade crossing advance warning |
| Crossbuck (X) | railroad crossing |
| Pennant (on its side) | NO PASSING ZONE |
| Pentagon | school zone and school crossing |
| Diamond | warning |
| Vertical rectangle | regulatory (speed limit, turn restrictions) |
| Horizontal rectangle | guide |

| Color | Use |
|---|---|
| Red | stop, yield, do not enter, prohibition |
| Yellow | general warning |
| Fluorescent yellow-green | school, pedestrian and bicycle warning |
| Orange | temporary traffic control (work zones) |
| White | regulatory |
| Green | direction and guidance |
| Blue | motorist services |
| Brown | recreational and cultural interest |

## 4.7 Pavement markings

- **Yellow** lines separate traffic moving in **opposite** directions and mark the left edge of divided roadways.
- **White** lines separate traffic moving in the **same** direction and mark the right edge.
- **Broken** line: crossing is permitted. **Solid** line: crossing is discouraged. **Double solid**: crossing is prohibited.
- A solid line beside a broken line: passing is allowed from the broken side only.
- Stop lines, crosswalks and word or arrow markings are white.

## 4.8 Intersection control: warrants, stop control and roundabouts

**Signal warrants.** The MUTCD lists nine warrants. Meeting one justifies a study, not automatically a signal:

1. Eight-hour vehicular volume
2. Four-hour vehicular volume
3. Peak hour
4. Pedestrian volume
5. School crossing
6. Coordinated signal system
7. Crash experience
8. Roadway network
9. Intersection near a grade crossing

A signal that isn't warranted can increase rear-end crashes and delay.

**Stop and yield control.** Two-way stop control suits a major road crossing a minor one; drivers on the minor road wait for gaps. All-way stop control suits roughly balanced volumes, or serves as an interim measure where a signal is warranted. Yield control suits low volumes with adequate sight distance.

**Roundabouts.** Entering traffic yields to circulating traffic, and the geometry holds speeds to about 15–25 mph. A single-lane roundabout has 8 vehicle conflict points against 32 at a four-leg stop- or signal-controlled intersection, and no right-angle or left-turn head-on conflicts, so severe crashes drop sharply. Single-lane roundabouts handle roughly 1,100–1,400 veh/h per entry, depending on the circulating flow.

## Check yourself

**1.** Find the ITE yellow interval for a level 35 mph approach, with t = 1.0 s and a = 10 ft/s².

<details class="check" markdown="1">
<summary>Show answer</summary>

v = 35(1.467) = 51.3 ft/s; \(y = 1.0 + 51.3/[2(10)] = \) **3.6 s**.
</details>

**2.** A lane group has a saturation flow of 1,900 veh/h, an effective green of 25 s and an 80 s cycle. It carries 450 veh/h. Find its capacity and v/c.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(c = 1{,}900(25/80) = \) **594 veh/h**; \(X = 450/594 = \) **0.76**.
</details>

**3.** A three-phase signal has 10 s of lost time per cycle and critical flow ratios of 0.25, 0.20 and 0.15. What is Webster's optimum cycle?

<details class="check" markdown="1">
<summary>Show answer</summary>

Y = 0.60; \(C_0 = [1.5(10) + 5]/(1 - 0.60) = 20/0.40 = \) **50 s**.
</details>

## Key points of Part 4

- Yellow: \(y = t + v/(2a + 2Gg)\), with v in ft/s and G negative downhill. All-red: \(r = (W + L)/v\).
- Saturation flow \(s = 3{,}600/h\). Effective green \(g = G + Y - t_L\).
- Capacity \(c = s\,g/C\); \(X = v/c\). The critical lane group in each phase has the largest \(v/s\).
- Webster: \(C_0 = (1.5L + 5)/(1 - Y)\); split \(C - L\) in proportion to the critical \(v/s\). \(X_c = Y\,C/(C - L)\).
- Pedestrians: WALK ≥ 7 s plus crossing width/3.5 ft/s.
- Signalized LOS by control delay: 10, 20, 35, 55, 80 s/veh.
- MUTCD: octagon stop, triangle yield, diamond warning, pentagon school; orange for work zones, yellow for warning, blue for services, brown for recreation.
- Yellow lines separate opposing traffic, white the same direction; broken lines may be crossed.
- Signal warrants justify a study; roundabouts cut conflict points from 32 to 8.

Next: [Part 5, Pavement design](/subjects/transportation-5-pavement/).
