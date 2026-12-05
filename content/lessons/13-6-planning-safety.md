---
{"slug": "transportation-6-planning-safety", "domain": "TRAN", "part": 6,
 "title": "Transportation Planning and Safety",
 "summary": "Part 6 of the six-part Transportation Engineering module: the four-step model (trip generation, gravity-model distribution, logit mode choice, assignment), crash rates, crash modification factors and Empirical Bayes, with the module summary and exam strategy.",
 "sort_order": 13, "reading_minutes": 21,
 "videos": [],
 "quiz": {"name": "Transportation Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on transportation engineering, about 3 minutes each"}}
---
This is Part 6 of the six-part Transportation Engineering module. The NCEES specification lists travel forecast modeling, safety and trip generation under transportation planning. On the exam, these are short calculations:
- trips from a generation model
- one cell of a gravity model
- a logit share
- a crash rate or the effect of a countermeasure

The *FE Reference Handbook* gives the gravity model, the logit model and the crash rate relations in its transportation section.

## 6.1 The four-step model

Regional travel demand models forecast traffic on a network from land use. The classic sequence has four steps:

![Four-step model: land use and socioeconomic data feed trip generation, trip distribution, mode choice and traffic assignment, giving forecast volumes; congested travel times feed back from assignment to distribution](/static/figures/tran/les-plan-fourstep.svg)

| Step | Question | Typical tool |
|---|---|---|
| Trip generation | How many trips start and end in each zone? | trip rates, regression, cross-classification |
| Trip distribution | Where do they go? | gravity model |
| Mode choice | By what mode? | logit model |
| Traffic assignment | By which route? | all-or-nothing, user equilibrium |

The region is divided into **traffic analysis zones (TAZs)**. Trips are classified by purpose: home-based work, home-based other, and non-home-based.

Trip ends are **productions and attractions**, not origins and destinations:
- The home end of a home-based trip is always the production, whichever direction the trip goes.
- The non-home end is the attraction.

## 6.2 Trip generation

**Productions** are usually tied to households (size, autos, income). **Attractions** are tied to employment and floor area by type. Three common methods:

**Trip rates.** Trips = rate × units, for example ITE rates of trips per dwelling unit or per 1,000 ft² of floor area.

**Regression.** A linear model fit to survey data. It may be per household, or per zone, for example:

\[A_j = 1.5(\text{retail employees}) + 0.4(\text{other employees}) + 0.8(\text{households})\]

Watch which form you are given. A per-household model is multiplied by the number of households, including its constant. A zone-level model is evaluated once with the zone totals.

**Cross-classification.** A table of trip rates by household category, such as household size by auto ownership. Multiply each cell's rate by its number of households and add.

**Example 6.1.** A zone has 120 two-person households with one auto (6.2 trips/day each), 200 four-person households with two autos (10.5 trips/day each), and 80 one-person households with no auto (3.8 trips/day each). Its daily productions are

\[120(6.2) + 200(10.5) + 80(3.8) = 744 + 2{,}100 + 304 = 3{,}148\ \text{trips/day}\]

Regional productions and attractions are then **balanced**: attractions are scaled so the two totals match, since every trip has two ends.

## 6.3 Trip distribution: the gravity model

The gravity model shares each zone's productions among the attraction zones in proportion to each zone's attractions, weighted by a friction factor:

\[T_{ij} = P_i\,\frac{A_jF_{ij}K_{ij}}{\sum_k A_kF_{ik}K_{ik}}\]

| Symbol | Meaning |
|---|---|
| \(P_i\) | trips produced in zone i |
| \(A_j\) | trips attracted to zone j |
| \(F_{ij}\) | friction factor. It **falls** as travel time between i and j rises, often as \(t_{ij}^{-c}\) or from a calibrated curve. |
| \(K_{ij}\) | socioeconomic adjustment factor (1.0 if not given), for effects the model misses, such as a river crossing or an income mismatch |

A larger friction factor means a more attractive trip, so F multiplies. When given travel times and \(F = 1/t^2\), compute F first.

![Gravity model: zone 1 produces 2,400 trips; zones 2, 3 and 4 attract 800, 1,200 and 600 trips, with friction factors 30, 15 and 45](/static/figures/tran/les-plan-gravity.svg)

**Example 6.2.** Zone 1 produces 2,400 trips. Zones 2, 3 and 4 attract 800, 1,200 and 600 trips, and the friction factors from zone 1 are 30, 15 and 45.

\[\sum A_kF_{1k} = 800(30) + 1{,}200(15) + 600(45) = 24{,}000 + 18{,}000 + 27{,}000 = 69{,}000\]

\[T_{12} = 2{,}400\left(\frac{24{,}000}{69{,}000}\right) = 835, \quad T_{13} = 2{,}400\left(\frac{18{,}000}{69{,}000}\right) = 626, \quad T_{14} = 2{,}400\left(\frac{27{,}000}{69{,}000}\right) = 939\]

The trips add to 2,400. Zone 4 attracts the fewest trips but gets the most, because it is the closest (largest F). Zone 3 attracts twice as many as zone 2 but gets fewer, because it is twice as "far" in friction terms.

In a full model, the column sums won't match each zone's attractions at first. The model is then iterated, adjusting \(A_j\) by \(A_j \times (\text{target}/\text{computed})\) until they do.

## 6.4 Mode choice: the logit model

Each mode m has a **utility**, a linear function of its attributes, typically negative:

\[U_m = \beta_0 + \beta_1(\text{in-vehicle time}) + \beta_2(\text{out-of-vehicle time}) + \beta_3(\text{cost}) + \dots\]

The time and cost coefficients are negative. The constant \(\beta_0\) captures everything else about the mode, such as comfort and reliability. The probability of choosing mode m is

\[P(m) = \frac{e^{U_m}}{\sum_k e^{U_k}}\]

For two modes this reduces to \(P(1) = 1/(1 + e^{U_2 - U_1})\). Only **differences** in utility matter, so adding a constant to every utility changes nothing.

**Example 6.3.** The utility is \(U = \beta_0 - 0.04(\text{time, min}) - 0.20(\text{cost, \$})\). The three modes are:
- **Auto:** 18 min, $3.50, \(\beta_0\) = 0.
- **Bus:** 35 min, $1.50, \(\beta_0 = -0.4\).
- **Rail:** 28 min, $2.25, \(\beta_0 = -0.2\).

\[U_{auto} = -0.72 - 0.70 = -1.42, \qquad U_{bus} = -0.4 - 1.40 - 0.30 = -2.10, \qquad U_{rail} = -0.2 - 1.12 - 0.45 = -1.77\]

\[e^{U}: \quad 0.242,\ 0.122,\ 0.170 \qquad \text{sum} = 0.535\]

\[P(\text{auto}) = 0.452, \qquad P(\text{bus}) = 0.229, \qquad P(\text{rail}) = 0.319\]

Multiply each share by the zone-to-zone trips from the gravity model to get trips by mode. The ratio of the time and cost coefficients is the implied **value of time**: \(0.04/0.20 = \$0.20\) per minute, or \$12 per hour.

## 6.5 Traffic assignment

Assignment loads each mode's trip table onto the network:

- **All-or-nothing:** every trip takes the shortest path at free-flow times. It is simple, but it ignores congestion.
- **User equilibrium (Wardrop's first principle):** no traveler can cut their travel time by switching routes. All used routes between an origin and destination have **equal travel times**, and unused routes are no faster. Link times rise with volume, often by the **BPR function**: \(t = t_0[1 + 0.15(v/c)^4]\).
- **System optimum (Wardrop's second principle):** total travel time across the network is minimized. Individual travelers may not choose these routes on their own.

A typical FE problem gives two routes with time-volume functions. Set the two times equal, together with \(v_1 + v_2 = V\), and solve for the split.

## 6.6 Crash rates

Raw crash counts favor quiet roads. Rates normalize by exposure:

**Segments**, in crashes per million vehicle-miles traveled (VMT), the form in the FE Reference Handbook:

\[R = \frac{N(10^6)}{(ADT)(365)(Y)(L)}\]

**Intersections**, in crashes per million entering vehicles (MEV), with the ADT being the total entering volume from all approaches:

\[R = \frac{N(10^6)}{(ADT)(365)(Y)}\]

Here N is the crashes in Y years, and L is the segment length in miles.

**Example 6.4.** A 2.8 mi segment with an ADT of 24,000 had 22 crashes in 3 years:

\[R = \frac{22(10^6)}{24{,}000(365)(3)(2.8)} = 0.299\ \text{crashes per million VMT}\]

An intersection with 32,000 entering vehicles per day had 15 crashes in 4 years:

\[R = \frac{15(10^6)}{32{,}000(365)(4)} = 0.32\ \text{crashes per MEV}\]

Rates are compared with the average for similar facilities to flag high-crash locations. Crashes are also often weighted by severity (KABCO: fatal K, injuries A, B and C, property damage only O).

## 6.7 Countermeasures: CMFs, SPFs and Empirical Bayes

The *Highway Safety Manual* method has three pieces.

**Crash modification factor (CMF).** The ratio of expected crashes with a countermeasure to expected crashes without it. A CMF of 0.70 means 30% fewer crashes. The **crash reduction factor** is \(CRF = 1 - CMF\). For several independent countermeasures, the CMFs **multiply**:

\[N_{after} = N_{before} \times CMF_1 \times CMF_2 \times \cdots\]

**Example 6.5.** A segment expects 12 crashes per year. Adding rumble strips (CMF 0.85) and wider shoulders (CMF 0.70):

\[N = 12(0.85)(0.70) = 7.14\ \text{crashes/yr}, \quad \text{a reduction of } 4.86\ \text{crashes/yr (40.5\%)}\]

Adding the reductions (15% + 30% = 45%) would overstate the benefit.

**Safety performance function (SPF).** A regression giving the predicted crashes per year for a facility type from its traffic volume and length, for example \(N = e^{a}(ADT)^bL\). It describes an average site of that type.

**Empirical Bayes (EB).** A site's observed count is noisy. A high count is partly bad luck and will tend to fall even with no treatment, which is **regression to the mean**. EB blends the SPF prediction with the observed count:

\[N_{expected} = wN_{predicted} + (1 - w)N_{observed}, \qquad w = \frac{1}{1 + kN_{predicted}}\]

Here k is the SPF's overdispersion parameter, and both N are totals over the same period.

**Example 6.6.** Over 3 years, an SPF predicts 12 crashes at a site, and 21 were observed. With k = 0.20:

\[w = \frac{1}{1 + 0.20(12)} = 0.294, \qquad N_{expected} = 0.294(12) + 0.706(21) = 18.4\ \text{crashes (6.1/yr)}\]

The site is worse than average, but not by as much as the raw count suggests. Using the raw count in a before-and-after study would overstate a countermeasure's effect.

## Check yourself

**6.1** Zone 1 produces 1,500 trips. Zone 2 attracts 400 and zone 3 attracts 900, with friction factors from zone 1 of 25 and 10. How many trips go from zone 1 to zone 2?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\sum AF = 400(25) + 900(10) = 19{,}000\). \(T_{12} = 1{,}500(10{,}000/19{,}000) = 789\) trips (and 711 to zone 3).
</details>

**6.2** An intersection with 21,000 entering vehicles per day had 9 crashes in 3 years. Find the crash rate.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(R = 9(10^6)/[21{,}000(365)(3)] = 0.39\) crashes per million entering vehicles.
</details>

**6.3** Two modes have utilities of −0.5 and −1.5. What share chooses the first?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(P = 1/(1 + e^{-1.5 - (-0.5)}) = 1/(1 + e^{-1}) = 0.731\). Only the 1.0 difference in utility matters.
</details>

## Key points of Part 6

- **Four steps:** generation (how many), distribution (where), mode choice (how), assignment (which route).
- Productions are at the home end of home-based trips.
- **Trip generation:**
  - rates × units
  - regression: per-household models are multiplied by the number of households, constant included
  - cross-classification: rate × households in each cell, summed
- **Gravity model:** \(T_{ij} = P_iA_jF_{ij}K_{ij}/\sum A_kF_{ik}K_{ik}\). F falls with travel time and **multiplies**.
- **Logit model:** \(P(m) = e^{U_m}/\sum e^{U_k}\). Only utility differences matter.
- **User equilibrium:** equal travel times on all used routes.
- **Crash rates:**
  - segments: \(N(10^6)/[(ADT)(365)(Y)(L)]\) per million VMT
  - intersections: \(N(10^6)/[(ADT)(365)(Y)]\) per million entering vehicles
- **Countermeasures:** CMFs multiply, and CRF = 1 − CMF. Empirical Bayes corrects for regression to the mean: \(N = wN_p + (1 - w)N_o\).

## Module summary: what to find in the Handbook

Not everything below is in the Handbook. Know these without it: space-mean speed, Webster's cycle, the MUTCD, the ESAL growth factor, \(M_R \approx 1{,}500\,CBR\), distresses, trip generation, CMFs and Empirical Bayes. The Handbook writes the curve equation as \(R = V^2/[15(0.01e + f)]\) with e in percent.

| Part | Topic | Key relations |
|---|---|---|
| 1 | Horizontal curves and superelevation | \(T = R\tan(\Delta/2)\), \(L = \pi R\Delta/180^\circ\), PT = PC + L; \(R = V^2/[15(e + f)]\) |
| 2 | Vertical curves and sight distance | \(y = y_{BVC} + G_1x + (r/2)x^2\), high or low point at \(x = -G_1/r\); \(SSD = 1.47Vt + V^2/[30(a/g \pm G)]\); crest length \(AS^2/2{,}158\); HSO |
| 3 | Traffic flow and capacity | \(q = vk\); Greenshields, \(q_{max} = v_fk_j/4\); PHF; space-mean speed; \(v_p = V/(PHF\cdot N\cdot f_{HV})\), density and LOS |
| 4 | Intersections and traffic control | yellow \(t + v/(2a + 2Gg)\); all-red \((W + L)/v\); Webster \(C_0 = (1.5L + 5)/(1 - Y)\); MUTCD colors and warrants |
| 5 | Pavement design | ESALs from LEFs, \((P/18)^4\); growth factor; \(SN = a_1D_1 + a_2D_2m_2 + a_3D_3m_3\); \(M_R \approx 1{,}500\,CBR\); distresses |
| 6 | Planning and safety | trip generation; gravity model; logit; crash rates per million VMT and per MEV; CMFs multiply; Empirical Bayes |

## Exam strategy for Transportation Engineering

1. **Convert speeds first.** Most formulas take V in mph and give feet, but anything with seconds needs ft/s (1 mph = 1.467 ft/s). Mixing the two is the most common mistake in this subject.
2. **Sketch curves.** For a horizontal curve, mark the PC, PI and PT and remember that stations run along the arc: PT = PC + L, never PI + T. For a vertical curve, work from the BVC.
3. **Check the assumption in sight-distance formulas.** Crest and sag curve lengths have S < L and S > L forms. Compute one and confirm the assumption.
4. **Keep signs straight.** Grades are negative going down, and A is the absolute difference in percent.
5. **Adjust volumes before capacity work.** Divide by the PHF, the number of lanes and \(f_{HV}\) to get \(v_p\), then compute density and read the LOS.
6. **Count everything in ESALs.** Every axle, 365 days, the design life (or growth factor), and the directional and lane factors, but only once each.
7. **Multiply, don't add,** for friction factors in the gravity model and for CMFs.
8. **Read the units of a crash rate:** per million VMT for segments (some agencies report per 100 million), per million entering vehicles for intersections.

You've finished the Transportation Engineering review. Test yourself with the **25-question, 75-minute quiz**: about 3 minutes per question, as on the exam, with a worked solution for every question.
