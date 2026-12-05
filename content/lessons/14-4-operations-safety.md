---
{"slug": "construction-4-operations-safety", "domain": "CONS", "part": 4,
 "title": "Operations, Equipment and Safety",
 "summary": "Part 4 of the four-part Construction Engineering module: bank, loose and compacted volumes, equipment cycles and production, trucks and loaders, rimpull, formwork pressure, OSHA rates, trench sloping, fall protection and erosion control, with the module summary.",
 "sort_order": 14, "reading_minutes": 21,
 "videos": [],
 "quiz": {"name": "Construction Engineering quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on construction engineering, about 2.5 minutes each"}}
---
This is Part 4 of the four-part Construction Engineering module. It covers **construction operations and methods**: moving earth, sizing an equipment fleet, designing for concrete form pressure, and the safety and erosion-control rules every site must follow. The calculations are short, but each has a trap: the volume state of the soil, the working minutes in an hour, or which formwork equation applies.

## 4.1 Soil volume change

The same soil occupies three different volumes:

- **Bank** (BCY): in place, before excavation.
- **Loose** (LCY): after excavation, in the truck or stockpile. It **swells**.
- **Compacted** (CCY): in the embankment. It **shrinks** relative to bank.

![Three blocks of the same soil: 1.00 BCY in the bank becomes 1.20 LCY when excavated and 0.91 CCY when compacted.](/static/figures/cons/les-ops-volumes.svg)

With unit weights \(\gamma_b\), \(\gamma_l\), \(\gamma_c\) (the weight of solids doesn't change):

\[\text{swell} = \frac{\gamma_b}{\gamma_l} - 1, \qquad V_l = V_b(1 + \text{swell}), \qquad \text{load factor} = \frac{1}{1 + \text{swell}} = \frac{\gamma_l}{\gamma_b}\]

\[\text{shrinkage} = 1 - \frac{\gamma_b}{\gamma_c}, \qquad V_c = V_b(1 - \text{shrinkage})\]

Both percentages are defined on the **bank** volume. Haul units carry loose volume; pay quantities are usually bank or compacted.

> **Example 4.1: borrow and hauling.** A soil weighs 3,000 lb per BCY, 2,500 lb per LCY and 3,300 lb per CCY. An embankment needs 8,000 CCY, and trucks carry 12 LCY.
>
> Swell \(= 3{,}000/2{,}500 - 1 = 20\%\); shrinkage \(= 1 - 3{,}000/3{,}300 = 9.1\%\).
>
> Bank volume: \(V_b = 8{,}000(3{,}300/3{,}000) = 8{,}800\) BCY. Loose: \(8{,}800(1.20) = 10{,}560\) LCY. Loads: \(10{,}560/12 = 880\).

## 4.2 Equipment production

Every cyclic machine (excavator, loader, scraper, truck) follows the same pattern:

\[\text{production} = \text{payload per cycle} \times \frac{\text{working minutes per hour}}{\text{cycle time (min)}}\]

- **Cycle time** = fixed time (load, dump, turn, spot) + variable time (haul and return, which depend on distance and speed).
- **Efficiency**: machines don't work 60 minutes an hour. A 50-minute hour (83%) is the usual assumption; 45 minutes for poor conditions.
- **Payload**: heaped bucket or bowl capacity × fill (bucket) factor, in loose volume; convert to bank volume with the load factor if production is wanted in BCY.

**Loaders and trucks.** The number of loader passes is the truck capacity divided by the bucket payload, rounded **down** (a partial pass overloads the truck). The loader can keep

\[N = \frac{\text{truck cycle time}}{\text{truck loading time}}\]

trucks busy. With fewer trucks the trucks limit production; with more, trucks wait at the loader.

> **Example 4.2: balancing a fleet.** A loader has a 4.0 LCY bucket, a fill factor of 0.90 and a 0.6 min cycle. Trucks hold 16 LCY. Each truck cycle is load + 9.0 min haul + 1.0 min dump + 6.6 min return + 0.5 min spotting. Use a 50-minute hour.
>
> Bucket payload \(= 4.0(0.90) = 3.6\) LCY; passes \(= 16/3.6 = 4.4\), so **4 passes** (14.4 LCY), loading time \(= 4(0.6) = 2.4\) min.
>
> Truck cycle \(= 2.4 + 9.0 + 1.0 + 6.6 + 0.5 = 19.5\) min; trucks to match \(= 19.5/2.4 = 8.1\).
>
> With 8 trucks: \(8(14.4)(50/19.5) = 295\) LCY/h (truck-limited). The loader alone could do \(14.4(50/2.4) = 300\) LCY/h. A ninth truck adds only 5 LCY/h, so 8 trucks is the economical fleet.

**Scrapers and pushers.** A push-loaded scraper needs a dozer pusher during loading. A common rule for a pusher's cycle (back-track loading) is \(1.4 \times \text{load time} + 0.25\) min, and the number of scrapers one pusher can serve is the scraper cycle divided by the pusher cycle, rounded down. For a 6.0 min scraper cycle with a 0.8 min load time: pusher cycle \(= 1.4(0.8) + 0.25 = 1.37\) min, and \(6.0/1.37 = 4.4\), so **4 scrapers** per pusher.

**Rimpull and resistance.** A haul unit must overcome:

- **Rolling resistance**, about 40 lb/ton on a hard, smooth road plus about 30 lb/ton for each inch of tire penetration.
- **Grade resistance**, about **20 lb/ton per percent grade** (negative downhill, where it becomes grade assistance).

Expressing rolling resistance as an equivalent grade (lb/ton ÷ 20) gives the **effective grade**. For a 45-ton loaded truck on a 4% upgrade with 60 lb/ton rolling resistance: required rimpull \(= 45(60 + 20 \times 4) = 6{,}300\) lb, an effective grade of \(4 + 60/20 = 7\%\). The usable force is also limited by traction: weight on the drive wheels × coefficient of traction.

**Owning and operating cost.** An equipment hourly rate adds ownership costs (depreciation, interest, insurance, taxes and storage, spread over the annual operating hours) to operating costs (fuel, lubricants, tires, repairs). The operator's wage is usually carried separately in the crew cost. Straight-line depreciation is (purchase price − salvage)/life, with tires often subtracted first because they wear out faster.

## 4.3 Concrete formwork pressure

Fresh concrete pushes on the forms like a fluid of 150 lb/ft³ until it begins to stiffen, so the pressure depends on the **rate of placement** R (ft/h) and the **concrete temperature** T (°F). ACI 347 gives, with \(C_w\) a unit-weight coefficient and \(C_c\) a chemistry coefficient (both 1.0 for normal-weight concrete of Type I cement without retarders):

| Element | Maximum lateral pressure (psf) | Limits |
|---|---|---|
| Columns | \(C_wC_c\left[150 + \dfrac{9{,}000R}{T}\right]\) | at least \(600C_w\), at most \(3{,}000C_w\) and \(150h\) |
| Walls, R < 7 ft/h and placement height ≤ 14 ft | \(C_wC_c\left[150 + \dfrac{9{,}000R}{T}\right]\) | at least \(600C_w\), at most \(2{,}000C_w\) and \(150h\) |
| Walls, R < 7 ft/h and height > 14 ft, or 7 ≤ R ≤ 15 ft/h | \(C_wC_c\left[150 + \dfrac{43{,}400}{T} + \dfrac{2{,}800R}{T}\right]\) | same as walls above |
| Any element with R > 15 ft/h, self-consolidating concrete, or external vibration | \(150h\) (full fluid head) | |

Here h is the depth of fluid concrete (ft). The pressure increases hydrostatically (150 psf per ft) from the top until it reaches \(p_{max}\), then stays constant.

> **Example 4.3: wall form.** A 16 ft high wall is placed at 6 ft/h with concrete at 60°F (\(C_w = C_c = 1.0\)).
>
> The wall is taller than 14 ft, so use the second wall equation:
>
> \[p_{max} = 150 + \frac{43{,}400}{60} + \frac{2{,}800(6)}{60} = 150 + 723 + 280 = 1{,}153\ \text{psf}\]
>
> Limits: 600 ≤ 1,153 ≤ the smaller of 2,000 and 150(16) = 2,400, so \(p_{max} = 1{,}153\) psf. It is reached at a depth of \(1{,}153/150 = 7.7\) ft.

![Lateral pressure on a 16 ft wall form: pressure rises linearly at 150 psf per ft to 1,153 psf at a depth of 7.7 ft, then stays constant to the bottom. The dashed line shows the full fluid head, 150h, which would govern for fast placement.](/static/figures/cons/les-ops-formwork.svg)

Faster placement and colder concrete raise the pressure; retarders and fly ash raise \(C_c\). Shoring and reshoring for elevated slabs must carry the fresh concrete, the forms and a construction live load (ACI 347 suggests at least 50 psf), and must stay in place until the concrete has gained enough strength.

**Cranes**, briefly: the capacity on a load chart depends on the **radius** and boom length, not just the crane's rating, and the rigging, hook block and jib count against it. Keep at least 10 ft from power lines up to 50 kV (OSHA 1926 Subpart CC), more for higher voltages.

## 4.4 Safety

**Injury rates.** OSHA rates are normalized to 200,000 worker-hours (100 full-time workers × 40 h × 50 weeks):

\[\text{incidence rate} = \frac{N \times 200{,}000}{\text{hours worked}}\]

N is the number of recordable cases for the total recordable incident rate (TRIR), or the number of days-away, restricted or transferred cases for the **DART** rate. The **experience modification rate (EMR)** compares a contractor's workers' compensation losses with the expected losses for its trade and size: below 1.0 is better than average and lowers premiums.

> **Example 4.4: rates.** A contractor worked 310,000 hours with 4 recordable cases, 2 of them DART cases.
>
> \[TRIR = \frac{4(200{,}000)}{310{,}000} = 2.58, \qquad DART = \frac{2(200{,}000)}{310{,}000} = 1.29\]

**Trenches and excavations** (OSHA 1926 Subpart P):

- A protective system (sloping, benching, shoring or a trench shield) is required at **5 ft** or deeper, unless the excavation is entirely in stable rock. At **20 ft** or deeper, it must be designed by a registered professional engineer.
- A ladder or other exit is required in trenches **4 ft** or deeper, within **25 ft** of lateral travel. Spoil and equipment stay at least **2 ft** back from the edge.
- A competent person classifies the soil and inspects daily.

| Soil type | Description | Maximum allowable slope (H:V), < 20 ft deep |
|---|---|---|
| Stable rock | natural solid rock | vertical (90°) |
| Type A | cohesive, \(q_u \ge 1.5\) tsf; no fissures or vibration | ¾ : 1 (53°) |
| Type B | cohesive, \(0.5 < q_u < 1.5\) tsf; angular gravel, silt | 1 : 1 (45°) |
| Type C | \(q_u \le 0.5\) tsf; granular soils, submerged or seeping soil | 1½ : 1 (34°) |

![Cross-sections of sloped trenches of the same depth H: Type A sloped at ¾H:1V (53°), Type B at 1H:1V (45°), and Type C at 1½H:1V (34°), the widest.](/static/figures/cons/les-safe-trench.svg)

> **Example 4.5: trench width.** A trench is 12 ft deep with a 4 ft wide bottom. The top width with sloped sides is \(4 + 2(12)(k)\), where k is the horizontal per vertical: Type A, \(4 + 2(12)(0.75) = 22\) ft; Type B, 28 ft; Type C, **40 ft**. In poor soil, a trench box is usually cheaper than that much excavation.

**Other rules to recognize:**

- **Fall protection** (guardrails, safety nets or personal fall-arrest systems) is required at **6 ft** or more above a lower level in construction. A guardrail top rail is 42 in (±3 in) high and must resist 200 lb.
- **Confined spaces** (manholes, vaults, tanks) with hazards need a permit, atmospheric testing (oxygen, flammables, toxics), ventilation, an attendant and a rescue plan.
- **Scaffolds**: designed for 4 times the intended load; fall protection above 10 ft.

## 4.5 Temporary erosion and sediment control

Construction sites that disturb 1 acre or more need an NPDES stormwater permit and a stormwater pollution prevention plan (SWPPP). The order of preference is **erosion control first** (keep the soil in place), then **sediment control** (catch what moves):

- **Erosion control:** minimize and phase the disturbed area; temporary seeding, mulch, erosion-control blankets; diversion berms and slope drains; check dams in ditches.
- **Silt fence:** for sheet flow only, on the contour, toe buried 6 in; a rule of thumb is no more than ¼ acre of drainage per 100 ft of fence. It is not for concentrated flow in channels.
- **Inlet protection:** filter fabric, gravel or proprietary inserts around storm-drain inlets.
- **Sediment traps and basins:** for larger areas; the EPA construction permit uses a storage volume of 3,600 ft³ per acre drained (1 in of runoff) when a basin is required, for 10 acres or more. For 12 acres, \(12(3{,}600) = 43{,}200\) ft³.
- **Stabilized construction entrance:** a pad of coarse stone (about 50 ft long) to knock mud off tires before vehicles reach the public road.

**Learning curve.** Repetitive operations get faster: on an r% curve, each doubling of the number of units multiplies the time per unit by r. \(T_n = T_1 n^b\) with \(b = \log r/\log 2\). For a first unit of 40 h on an 85% curve, the 8th unit takes \(40(0.85)^3 = 24.6\) h.

## Check yourself

**Check yourself 4.1.** A column 10 ft high is filled at 10 ft/h with concrete at 50°F (\(C_w = C_c = 1.0\)). What is the design lateral pressure?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(150 + 9{,}000(10)/50 = 1{,}950\) psf, but it cannot exceed the fluid head \(150h = 150(10) = 1{,}500\) psf (nor 3,000 psf). The design pressure is **1,500 psf**: a column filled this fast is fully fluid.
</details>

**Check yourself 4.2.** A firm with 150 employees, each working 2,000 hours in a year, had 5 recordable injuries. What is its incidence rate, and how does a rate per 100 workers relate to it?

<details class="check" markdown="1">
<summary>Show answer</summary>

Hours = 150(2,000) = 300,000. Rate = 5(200,000)/300,000 = **3.33**. Since 200,000 hours is 100 full-time workers for a year, this is 3.33 recordable injuries per 100 workers per year.
</details>

**Check yourself 4.3.** A trench in Type C soil is 8 ft deep. What is the maximum slope, and is a protective system required? What if the same trench were 4.5 ft deep in Type A soil?

<details class="check" markdown="1">
<summary>Show answer</summary>

At 8 ft (≥ 5 ft) a protective system is required; sloping in Type C soil must be no steeper than 1½H:1V (34°). At 4.5 ft, below the 5 ft trigger, no protective system is required unless the competent person finds signs of possible cave-in, but a ladder is required because it is deeper than 4 ft.
</details>

## Key points of Part 4

* Swell and shrinkage are fractions of the bank volume: \(V_l = V_b(1 + s_w)\), \(V_c = V_b(1 - s_h)\). Trucks carry loose volume.
* Production = payload × (working minutes per hour)/(cycle time); use a 50-minute hour unless told otherwise.
* Loader passes round down; trucks needed = truck cycle/loading time. Scrapers per pusher = scraper cycle/pusher cycle.
* Rolling resistance ≈ 40 lb/ton + 30 lb/ton per inch of penetration; grade resistance 20 lb/ton per %.
* Form pressure: \(150 + 9{,}000R/T\) for columns and short, slow walls; \(150 + 43{,}400/T + 2{,}800R/T\) for taller or faster walls; never above 150h; full fluid head above 15 ft/h.
* Incidence rate = N(200,000)/hours. EMR < 1 is better than average.
* Protective systems at 5 ft; PE design at 20 ft; ladder at 4 ft within 25 ft. Slopes: A ¾:1, B 1:1, C 1½:1. Fall protection at 6 ft.
* Erosion control before sediment control; silt fence for sheet flow only; basins 3,600 ft³ per acre.

## Module summary: what to find in the Handbook

The Handbook's construction section has CPM scheduling (ES, EF, LS, LF, float) and earned value (variances, CPI, SPI and forecasting, where \(EAC = ACWP + (BAC - BCWP)/CPI\), the same as BAC/CPI); the earthwork formulas come just before it, the incidence rate is in the Safety chapter and cost indexes are in the Chemical Engineering chapter. The rest below is not in the Handbook: delivery methods, contracts and bonds, scales, free float, PERT, crashing, resource leveling, takeoff units and rebar weights, markups, TCPI, retainage, swell and load factors, equipment production and rimpull, form pressure, trench rules and erosion control.

| Part | Topic | Key relations |
|---|---|---|
| 1 | Project administration and drawings | delivery methods (DBB, DB, CM at risk), contract types (lump sum, unit price, cost-plus), bonds, liquidated damages = days late × rate, change orders; engineering and architectural scales, line types |
| 2 | Scheduling and resource allocation | CPM forward and backward pass, critical path, \(TF = LS - ES\), \(FF = ES_{succ} - EF\); PERT \(t_e = (a + 4m + b)/6\); crash cost slope; resource leveling |
| 3 | Estimating and earned value | yd³ = ft³/27, SFCA, rebar lb/ft; unit cost and duration from productivity; markups; \(C_{now} = C_{then}(I_{now}/I_{then})\); SV, CV, SPI, CPI, \(EAC = BAC/CPI\), TCPI; retainage |
| 4 | Operations, equipment and safety | swell, shrinkage, load factor; production = payload × minutes/cycle; trucks per loader; rimpull; ACI 347 form pressure; incidence rate; trench slopes A, B, C; erosion control |

## Exam strategy for Construction Engineering

1. **Write the units on every number.** Most wrong answers in this subject come from mixing ft³ and yd³, hours and days, or loose and bank volumes.
2. **Name the soil state** (bank, loose, compacted) before converting. Swell and shrinkage are both percentages of the bank volume.
3. **Use a working hour.** Production problems almost always assume 50 or 45 working minutes, not 60.
4. **Compare everything with EV** in earned value: SV = EV − PV, CV = EV − AC. Negative means behind or over.
5. **Read the forecasting assumption.** "Current performance continues" means EAC = BAC/CPI.
6. **For schedules, do both passes** and list every path; the longest path is critical, and float is LS − ES.
7. **Check the limits** in formwork pressure: the minimum, the cap, and 150h.
8. **Memorize the safety triggers**: 4 ft (ladder), 5 ft (protective system), 6 ft (fall protection), 20 ft (PE design), and the A/B/C slopes.
9. **Pace yourself** at about 2.5 minutes per question. Contract and safety questions are quick recognition; save the time for the network and earned value problems.

You've finished the module. **Take the 20-question quiz**, which allows 50 minutes. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
