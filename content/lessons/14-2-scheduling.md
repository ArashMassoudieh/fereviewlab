---
{"slug": "construction-2-scheduling", "domain": "CONS", "part": 2,
 "title": "Scheduling and Resource Allocation",
 "summary": "Part 2 of the four-part Construction Engineering module: activities and sequencing, AON networks, the forward and backward passes, total and free float, lags, PERT probabilities, crashing by cost slope, resource leveling, and bar charts.",
 "sort_order": 14, "reading_minutes": 19,
 "videos": [],
 "quiz": {"name": "Construction Engineering quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on construction engineering, about 2.5 minutes each"}}
---
This is Part 2 of the four-part Construction Engineering module. The NCEES specification lists scheduling, allocation of resources, and activity identification and sequencing under project controls. On the exam these are short network problems: find the critical path, a float, a PERT probability or the cheapest way to shorten a project. Draw the network every time; it takes a minute and prevents most mistakes.

## 2.1 Activities and sequencing

A schedule starts with a **work breakdown structure (WBS)** that divides the project into **activities**: tasks with a duration, resources and a clear start and finish. Each activity then gets its **logic**: which activities must come before it (predecessors) and which follow it (successors).

Logic comes from three sources:

- **Physical:** forms before concrete, concrete before stripping forms.
- **Resource:** one crane, so two lifts can't happen at once.
- **Safety or management:** excavation inspected before pipe is laid.

## 2.2 Network diagrams: AON and AOA

- **Activity on node (AON)**, also called the precedence diagram: each activity is a box; arrows show logic. It needs no dummy activities and allows lags and all four relationship types. This is the method used by scheduling software and on the exam.
- **Activity on arrow (AOA)**, also called the arrow diagram: each activity is an arrow between event nodes. Logic that arrows alone can't show needs **dummy activities** (zero duration, dashed).

## 2.3 The critical path method (CPM)

Four dates describe each activity:

| Date | Meaning |
|---|---|
| ES (early start) | earliest it can start |
| EF (early finish) | \(EF = ES + D\) |
| LS (late start) | latest it can start without delaying the project |
| LF (late finish) | \(LF = LS + D\) |

**Forward pass** (left to right): the first activity starts at ES = 0. Each activity's ES is the **largest** EF of its predecessors.

**Backward pass** (right to left): the last activity's LF equals the project duration. Each activity's LF is the **smallest** LS of its successors.

Two kinds of float:

\[TF = LS - ES = LF - EF \qquad FF = \min(ES_{\text{successors}}) - EF\]

- **Total float (TF):** how long an activity can slip without delaying the **project**. Activities with TF = 0 form the **critical path**, the longest path through the network.
- **Free float (FF):** how long it can slip without delaying the early start of **any successor**. FF ≤ TF always.

> **Example 2.1: CPM.** The network has six activities (durations in days):
>
> | Activity | A | B | C | D | E | F |
> |---|---|---|---|---|---|---|
> | Duration | 3 | 5 | 7 | 4 | 6 | 3 |
> | Predecessors | none | A | A | B | B, C | D, E |
>
> **Forward pass:** A 0–3; B 3–8; C 3–10; D 8–12; E starts at max(8, 10) = 10, so 10–16; F starts at max(12, 16) = 16, so 16–19. The project takes **19 days**.
>
> **Backward pass:** F 16–19; D: LF = 16, LS = 12; E: LF = 16, LS = 10; B: LF = min(12, 10) = 10, LS = 5; C: LF = 10, LS = 3; A: LF = min(5, 3) = 3, LS = 0.

![AON network for Example 2.1 with ES, EF, LS and LF on each activity; the critical path A–C–E–F is drawn heavier.](/static/figures/cons/les-sched-network.svg)

> | Activity | ES | EF | LS | LF | TF | FF |
> |---|---|---|---|---|---|---|
> | A | 0 | 3 | 0 | 3 | 0 | 0 |
> | B | 3 | 8 | 5 | 10 | 2 | 0 |
> | C | 3 | 10 | 3 | 10 | 0 | 0 |
> | D | 8 | 12 | 12 | 16 | 4 | 4 |
> | E | 10 | 16 | 10 | 16 | 0 | 0 |
> | F | 16 | 19 | 16 | 19 | 0 | 0 |
>
> The critical path is **A–C–E–F**. B has 2 days of total float but **no free float**: \(FF_B = \min(ES_D, ES_E) - EF_B = \min(8, 10) - 8 = 0\), so any slip in B delays D's early start, though not the project until 2 days are used up. D's float is all free, because its only successor F is not waiting on it.

A quick check: the critical path is the **longest** path. Here A–C–E–F = 19, A–B–E–F = 17 and A–B–D–F = 15.

## 2.4 Relationships and lags

Most logic is **finish-to-start (FS)**: B can't start until A finishes. AON also allows:

![The four precedence relationships: finish-to-start, start-to-start, finish-to-finish and start-to-finish, with optional lags.](/static/figures/cons/les-sched-relations.svg)

| Type | Meaning | Example |
|---|---|---|
| FS + lag | B starts lag days after A finishes | strip forms 7 days after the pour |
| SS + lag | B starts lag days after A starts | lay pipe 2 days after trenching starts |
| FF + lag | B finishes lag days after A finishes | backfill finishes 1 day after pipe laying |
| SF | B can't finish until A starts | rare; old system stays on until new one starts |

> **Example 2.2: Lags.** Activity X (10 days) starts on day 0. Activity Y (8 days) follows with SS 3 and FF 2.
>
> SS 3: Y can start at day 3. FF 2: Y can't finish before \(10 + 2 = 12\), so it can't start before \(12 - 8 = 4\). Y runs **4 to 12**: the FF link controls.

## 2.5 PERT: uncertain durations

PERT estimates each duration from three values: optimistic *a*, most likely *m* and pessimistic *b*.

\[t_e = \frac{a + 4m + b}{6} \qquad \sigma = \frac{b - a}{6} \qquad \sigma^2 = \left(\frac{b - a}{6}\right)^2\]

Along the critical path, add the **expected times** and add the **variances** (not the standard deviations). The project duration is treated as normal:

\[z = \frac{T - \sum t_e}{\sqrt{\sum \sigma^2}}\]

> **Example 2.3: PERT probability.** A critical path has three activities with (a, m, b) = (4, 6, 10), (6, 9, 18) and (2, 5, 8) days.
>
> \[t_e = 6.33,\ 10.0,\ 5.0 \quad\Rightarrow\quad \sum t_e = 21.33\ \text{days}\]
>
> \[\sigma^2 = 1.0,\ 4.0,\ 1.0 \quad\Rightarrow\quad \sigma = \sqrt{6.0} = 2.45\ \text{days}\]
>
> The probability of finishing within 24 days: \(z = (24 - 21.33)/2.45 = 1.09\), and from the unit normal table \(P \approx 0.86\).

PERT ignores near-critical paths that could become critical, so it tends to be optimistic.

## 2.6 Crashing: time–cost trade-off

**Crashing** shortens activities by adding resources (overtime, extra crews, more equipment). Each activity has a normal and a crash point; the **cost slope** is the added cost per day saved:

\[\text{cost slope} = \frac{C_{crash} - C_{normal}}{D_{normal} - D_{crash}}\]

For example, an activity of 12 days at $15,000 that can be crashed to 9 days at $21,600 has a slope of \((21{,}600 - 15{,}000)/(12 - 9) = \$2{,}200\) per day.

**Procedure:**

1. Crash only **critical** activities; shortening a noncritical activity doesn't shorten the project.
2. Shorten the critical activity with the **lowest cost slope**, one day at a time.
3. After each day, recheck the paths. When two paths are both critical, shorten them **together**: pick an activity common to both, or one on each path.
4. Stop at the target date, or when crashing costs more per day than the indirect costs (overhead, liquidated damages) it saves.

> **Example 2.4: Crashing the network of Example 2.1.** The crash data are:
>
> | Activity | A | B | C | D | E | F |
> |---|---|---|---|---|---|---|
> | Cost slope ($/day) | 1,200 | 600 | 800 | 400 | 1,500 | 2,000 |
> | Days available | 1 | 2 | 2 | 2 | 2 | 1 |
>
> Shorten the project from 19 to 16 days:
>
> - **Day 1:** C, the cheapest critical activity, $800. A–C–E–F = 18; A–B–E–F is still 17.
> - **Day 2:** C again, $800. Now A–C–E–F = A–B–E–F = 17: two critical paths, and C is used up.
> - **Day 3:** cut both paths at once. The common activities are A ($1,200), E ($1,500) and F ($2,000); C can't be cut further. Crash A, $1,200.
>
> Total added cost: \(800 + 800 + 1{,}200 = \$2{,}800\). B and D were never crashed: they are cheap, but cutting them alone shortens nothing.

## 2.7 Resource allocation

A schedule that is feasible in logic may still need more workers or equipment than are available, or need them in an uneven pattern. A **resource histogram** plots the daily demand of each resource from the schedule.

- **Resource leveling (smoothing):** shift noncritical activities **within their float** to reduce peaks and day-to-day swings, without changing the project duration. A common measure is the sum of the squares of the daily demands: the smaller, the smoother.
- **Resource-constrained scheduling:** when a limit can't be met within float, delay activities beyond their float and accept a longer project.

> **Example 2.5: Leveling.** Critical activity Z lasts 6 days with 2 workers. Noncritical activities X and Y each last 3 days with 5 workers, both can start on day 0, and Y has 3 days of float.
>
> - Both at early start: 12 workers on days 1–3 and 2 on days 4–6. Sum of squares \(= 3(12^2) + 3(2^2) = 444\).
> - Delay Y by its 3 days of float: 7 workers every day. Sum of squares \(= 6(7^2) = 294\).
>
> The peak drops from 12 to 7 workers and the project still takes 6 days.

![Resource histograms for Example 2.5: early-start schedule (peak 12) and leveled schedule (7 workers every day).](/static/figures/cons/les-sched-histogram.svg)

## 2.8 Bar charts and linear schedules

- **Bar (Gantt) chart:** one horizontal bar per activity against a calendar. Easy to read and good for reporting progress, but it hides the logic, so it can't show the critical path or the effect of a delay on its own.
- **Linear scheduling (line of balance):** for repetitive work along a length, such as highways, pipelines and tunnels, each activity is a line of location versus time. Its slope is the production rate; lines that converge warn that a faster crew will catch up with a slower one ahead of it.

## Check yourself

**1.** Activities and durations (days): P 2; Q 4 after P; R 6 after P; S 3 after Q; T 2 after R and S. Find the project duration, the critical path, and the total and free float of R.

<details class="check" markdown="1">
<summary>Show answer</summary>

Forward pass: P 0–2; Q 2–6; R 2–8; S 6–9; T starts at max(9, 8) = 9, finishes 11. **Duration 11 days**; critical path **P–Q–S–T**.

Backward pass: \(LF_R = LS_T = 9\), so \(LS_R = 3\) and \(TF_R = 3 - 2 = 1\) day. \(FF_R = ES_T - EF_R = 9 - 8 = 1\) day.
</details>

**2.** An activity has optimistic, most likely and pessimistic durations of 3, 5 and 13 days. Find its expected duration and standard deviation. If the critical path totals 30 days with σ = 3 days, what is the probability of finishing within 33 days?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(t_e = (3 + 4(5) + 13)/6 = 6\) days; \(\sigma = (13 - 3)/6 = 1.67\) days.

\(z = (33 - 30)/3 = 1.0\), so \(P \approx 0.84\).
</details>

**3.** A critical activity takes 8 days at $12,000 normally, or 5 days at $16,500 crashed. The contractor's indirect costs are $1,800 per day. Is it worth crashing?

<details class="check" markdown="1">
<summary>Show answer</summary>

Cost slope \(= (16{,}500 - 12{,}000)/(8 - 5) = \$1{,}500\) per day, less than the $1,800/day saved in indirect costs, so each day crashed saves $300, as long as the activity stays critical.
</details>

## Key points of Part 2

- Forward pass: ES = **largest** predecessor EF. Backward pass: LF = **smallest** successor LS.
- \(TF = LS - ES\); \(FF = \min(ES_{succ}) - EF\); critical path = longest path = zero total float.
- SS and FF lags can control the start of an activity; check each link.
- PERT: \(t_e = (a + 4m + b)/6\), \(\sigma = (b - a)/6\); add **variances** along the path, then \(z = (T - \sum t_e)/\sqrt{\sum\sigma^2}\).
- Crash the cheapest **critical** activity first, one day at a time; cut parallel critical paths together; stop when slope exceeds the indirect cost saved.
- Level resources within float; the duration doesn't change.

Next: [Part 3, Estimating and earned value](/subjects/construction-3-estimating-controls/).
