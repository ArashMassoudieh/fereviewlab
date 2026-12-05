---
{"slug": "materials-4-testing", "domain": "MATL", "part": 4,
 "title": "Test Methods and Specifications",
 "summary": "The standard tests for concrete (slump, air, cylinders, split tension, flexure, ACI acceptance), metals (tension, hardness, Charpy), aggregates, asphalt binders and mixes, and wood, plus nondestructive tests, with the module summary.",
 "sort_order": 7, "reading_minutes": 22,
 "videos": [
            {"title": "FE Materials Session 2022 (question-based review of the whole Materials topic)", "url": "https://www.youtube.com/watch?v=4gRGZjoxe0w", "minutes": 91}],
 "quiz": {"name": "Materials quiz", "num_questions": 20, "time_limit_minutes": 50,
          "description": "20 FE-style questions on civil engineering materials, about 2.5 minutes each"}}
---
The second NCEES topic, **test methods and specifications**, asks two kinds of questions. One is "**which test measures this property?**", which you answer from the summary table at the end of this part. The other is "**compute the result of this test**", which is usually one equation: a cylinder strength, a modulus of rupture, a hardness number, a percent loss. A few questions ask whether a set of results **meets the specification**, most often ACI 318's acceptance rules for concrete strength.

ASTM numbers are given so you can recognize them in a question; you don't need to memorize them.

## 4.1 Fresh concrete

| Test | Standard | What it measures |
|---|---|---|
| **Slump** | ASTM C143 | Workability and consistency. Fill a 12 in cone in 3 layers, rod each 25 times, lift the cone, and measure how far the top drops (to the nearest ¼ in). |
| **Air content, pressure method** | ASTM C231 | Air by the change in pressure. Fast, but not for lightweight or very porous aggregate. |
| **Air content, volumetric method** | ASTM C173 | Air by washing it out with water and alcohol. Works for any aggregate. |
| **Unit weight (density) and yield** | ASTM C138 | Mass per unit volume; the batch volume and air content follow from it. |
| **Temperature** | ASTM C1064 | Concrete temperature, which specifications usually limit to about 50–90°F at placement. |
| **Sampling and making specimens** | ASTM C172, C31 | How to take a sample and cast and cure the test cylinders and beams. |

A slump that is too high usually means too much water, which raises w/c and lowers strength. Adding water on site to recover slump is the classic way to lose strength.

## 4.2 Hardened concrete

**Compressive strength (ASTM C39).** Cylinders, 6 × 12 in or 4 × 8 in, are loaded axially to failure at 28 days:

\[f_c = \frac{P}{A} = \frac{4P}{\pi D^2}\]

Under ACI 318, one **strength test** is the average of **two 6 × 12 in or three 4 × 8 in** cylinders from the same sample.

> **Example 4.1: one strength test.** Three 4 × 8 in cylinders fail at 51,200, 53,800 and 49,600 lb. Find the strength test result.
>
> \(A = \pi(4)^2/4 = 12.57\) in², so the cylinders give 4,074, 4,281 and 3,947 psi.
>
> The strength test is their average, **4,101 psi**.

**Splitting tensile strength (ASTM C496).** A cylinder lies on its side between bearing strips. The load along two opposite lines produces nearly uniform tension across the vertical diameter, and the cylinder splits in two:

\[T = \frac{2P}{\pi L D}\]

![Split-cylinder test: end view of a cylinder of diameter D between two loading platens with thin bearing strips, loaded by P at top and bottom, and splitting along the vertical diameter; a side view shows the cylinder length L.](/static/figures/matl/les-test-split.svg)

**Flexural strength, modulus of rupture (ASTM C78).** A plain concrete beam, typically 6 × 6 in on an 18 in span, is loaded at the **third points**. The middle third has constant moment and no shear.

![Third-point flexure test: a beam on two supports with span L, loaded by two forces P/2 at the third points so the middle third has constant moment and no shear; the cross-section is b wide and d deep.](/static/figures/matl/les-test-flexure.svg)

If the fracture is in the middle third:

\[R = \frac{PL}{b\,d^2}\]

where \(P\) is the total load. If it is outside the middle third by no more than 5% of the span, use \(R = 3Pa/(bd^2)\), with \(a\) the distance from the fracture to the nearer support; farther out, discard the test. The **center-point** test (ASTM C293) gives \(R = 3PL/(2bd^2)\) and reads higher than the third-point test. Pavement design often specifies flexural strength rather than \(f'_c\).

> **Example 4.2: modulus of rupture.** A 6 × 6 in beam on an 18 in span breaks in the middle third at a total load of 6,800 lb. Compare \(R\) with the ACI estimate for \(f'_c = 4{,}000\) psi.
>
> \(R = \dfrac{6{,}800(18)}{6(6)^2} = 567\) psi.
>
> ACI: \(f_r = 7.5\sqrt{4{,}000} = 474\) psi. The measured value is higher, which is typical: the ACI value is a conservative design estimate.

**Acceptance of concrete strength (ACI 318).** The concrete is satisfactory when **both** of these hold:

1. Every **average of three consecutive** strength tests is at least \(f'_c\).
2. No **single** strength test falls below \(f'_c - 500\) psi when \(f'_c \le 5{,}000\) psi, or below \(0.90 f'_c\) when \(f'_c > 5{,}000\) psi.

If either fails, investigate. The usual next step is **cores** (ASTM C42): the in-place concrete is considered adequate if the average of three cores is at least \(0.85 f'_c\) and no single core is below \(0.75 f'_c\).

> **Example 4.3: acceptance.** \(f'_c = 4{,}000\) psi. Five consecutive strength tests are 4,250, 3,700, 4,180, 3,900 and 4,400 psi. Is the concrete acceptable?
>
> Running averages of three: \((4{,}250 + 3{,}700 + 4{,}180)/3 = 4{,}043\), \((3{,}700 + 4{,}180 + 3{,}900)/3 = 3{,}927\), \((4{,}180 + 3{,}900 + 4{,}400)/3 = 4{,}160\) psi.
>
> The single-test limit is \(4{,}000 - 500 = 3{,}500\) psi, and the lowest test, 3,700 psi, passes.
>
> But the second running average, 3,927 psi, is below 4,000 psi, so the concrete **does not meet** the acceptance criteria. That calls for an investigation, such as cores.

Don't confuse acceptance with mix design. In Part 1, \(f'_{cr}\) is the target the producer aims for **before** construction. Acceptance checks the test results **after** the concrete is placed.

## 4.3 Metals

- **Tension test** (ASTM E8, A370): gives \(E\), the yield strength (0.2% offset), the ultimate strength, % elongation and % reduction of area, as in Part 3.
- **Brinell hardness** (ASTM E10): a 10 mm hardened ball is pressed in, typically under 3,000 kgf for steel, and the indentation diameter \(d\) is measured.

\[BHN = \frac{2P}{\pi D\left(D - \sqrt{D^2 - d^2}\right)}\]

with \(P\) in kgf and \(D\) and \(d\) in mm.

- **Rockwell hardness** (ASTM E18): read directly from the depth of penetration. **HRB** uses a 1/16 in ball and a 100 kgf load for softer metals; **HRC** uses a diamond cone and 150 kgf for hardened steel.
- **Charpy V-notch impact** (ASTM E23): the energy absorbed in breaking a notched bar. Running it at several temperatures locates the ductile-to-brittle transition.
- **Fatigue** (for example the rotating-beam test): gives the S–N curve and the endurance limit.

> **Example 4.4: Brinell hardness.** A 10 mm ball under 3,000 kgf leaves a 4.0 mm indentation in a steel plate. Find the BHN and estimate the tensile strength.
>
> \(BHN = \dfrac{2(3{,}000)}{\pi(10)\left(10 - \sqrt{100 - 16}\right)} = 229\)
>
> \(S_u \approx 500(229) = 114{,}500\) psi, about 115 ksi (or \(3.5 \times 229 = 801\) MPa).

## 4.4 Aggregates

| Test | Standard | What it measures |
|---|---|---|
| **Sieve analysis** | ASTM C136 | Gradation; the fineness modulus of sand (Part 2) |
| **Specific gravity and absorption** | ASTM C127 (coarse), C128 (fine) | \(G_{sb}\), \(G_{SSD}\), \(G_{sa}\) and absorption from oven-dry, SSD and submerged masses (Part 2) |
| **Bulk density (unit weight) and voids** | ASTM C29 | Dry-rodded unit weight, used in ACI 211 mix design |
| **Los Angeles abrasion** | ASTM C131 | Resistance to wear and impact: tumble with steel balls for 500 revolutions and report the % passing the No. 12 sieve as the loss |
| **Soundness** | ASTM C88 | Resistance to weathering: 5 cycles of soaking in sodium or magnesium sulfate and drying, then the % loss |
| **Clay lumps and organic impurities** | ASTM C142, C40 | Deleterious materials that weaken concrete |
| **Alkali–silica reactivity** | ASTM C1260 | Expansion of mortar bars from reactive silica |

> **Example 4.5: LA abrasion.** A 5,000 g sample of coarse aggregate retains 3,850 g on the No. 12 sieve after the test. The specification allows 40% maximum loss. Does it pass?
>
> Loss \(= 100(5{,}000 - 3{,}850)/5{,}000 = 23.0\%\), well under 40%, so it **passes**.

## 4.5 Asphalt binders and mixes

**Traditional binder tests**, which grade the binder by consistency at a fixed temperature:

- **Penetration** (ASTM D5): the depth, in 0.1 mm, that a needle sinks under 100 g for 5 s at 25°C. Higher means softer.
- **Viscosity**: absolute viscosity at 60°C (D2171, poise), which describes the binder at high pavement temperature, and kinematic viscosity at 135°C (D2170), which describes it at mixing temperature.
- **Ductility** (D113): how far, in cm, a briquette stretches at 25°C before breaking.
- **Softening point, ring and ball** (D36): the temperature at which the binder softens enough for a steel ball to sink through it.
- **Flash point, Cleveland open cup** (D92): the temperature at which vapors ignite. It is a **safety** limit for heating, not a performance property.

**Superpave PG tests**, which test the binder at the temperatures it will see in service, after aging that simulates its life:

| Test | Binder condition | What it controls |
|---|---|---|
| **Rotational viscometer**, 135°C | Unaged | Pumping and mixing (≤ 3 Pa·s) |
| **Dynamic shear rheometer (DSR)**, \(G^*/\sin\delta\) | Unaged (≥ 1.00 kPa) and RTFO-aged (≥ 2.20 kPa) | **Rutting** at the high temperature |
| **DSR**, \(G^*\sin\delta\) | PAV-aged (≤ 5,000 kPa) | **Fatigue cracking** at intermediate temperature |
| **Bending beam rheometer (BBR)** | PAV-aged; stiffness \(S \le 300\) MPa, slope \(m \ge 0.300\) | **Thermal cracking** at the low temperature |

The **rolling thin-film oven (RTFO)** simulates aging during mixing and placing. The **pressure aging vessel (PAV)** simulates 5–10 years in service.

**Mix tests:**

- \(G_{mb}\) of a compacted specimen (D2726, weighing dry, SSD and in water) and \(G_{mm}\) by the Rice test (D2041), which give VTM, VMA and VFA (Part 2).
- **Marshall stability and flow** (D6927): the peak load and the deformation at that load, at 140°F.
- **Superpave gyratory compactor**: the density at \(N_{ini}\), \(N_{des}\) and \(N_{max}\) gyrations.
- Moisture susceptibility (tensile strength ratio, AASHTO T 283) and the extracted binder content (ignition oven).

## 4.6 Wood

- **Moisture content by oven-drying** (ASTM D4442): dry at 103 ± 2°C to constant mass, then compute MC on the oven-dry basis. This is the reference method.
- **Moisture meters** (D4444): resistance (pin) or dielectric (pinless) meters give quick field readings, corrected for species and temperature.
- **Small clear specimens** (ASTM D143): 2 × 2 in specimens free of knots and other defects, tested in static bending, compression parallel and perpendicular to the grain, shear and hardness. They give the clear-wood strengths behind design values.
- **Full-size (in-grade) testing** and **visual or machine stress rating** of lumber account for knots, slope of grain and other defects, which is why design values are far below clear-wood strengths.

## 4.7 Nondestructive tests of concrete

- **Rebound hammer** (ASTM C805): a spring-driven mass rebounds off the surface; the rebound number reflects **surface hardness**. With a calibration chart it gives a rough strength estimate and is good for comparing areas.
- **Ultrasonic pulse velocity** (ASTM C597): \(v = L/t\) through the member. A higher velocity means denser, sounder concrete; low readings reveal cracks, honeycombing or voids. A commonly used guide is above 4.5 km/s excellent, 3.5–4.5 good, 3.0–3.5 questionable, and below 3.0 poor.
- Also cores (C42), pullout and penetration resistance, the maturity method (strength from temperature history), and ground-penetrating radar or cover meters to find reinforcement.

> **Example 4.6: pulse velocity.** A pulse crosses a 300 mm wall in 70 µs. Rate the concrete.
>
> \(v = 0.300/(70 \times 10^{-6}) = 4{,}290\) m/s = 4.29 km/s, which is **good** quality concrete.

## 4.8 Which test measures what

| Property asked about | Test |
|---|---|
| Workability of fresh concrete | Slump (C143) |
| Air content | Pressure (C231) or volumetric (C173) method |
| Compressive strength | Cylinder test (C39); cores (C42) in place |
| Tensile strength of concrete | Split cylinder (C496), \(2P/\pi LD\) |
| Flexural strength | Third-point beam test (C78), \(PL/bd^2\) |
| Yield and ultimate strength, ductility of metals | Tension test (E8/A370) |
| Hardness of metals | Brinell, Rockwell, Vickers |
| Toughness and the ductile-to-brittle transition | Charpy V-notch (E23) |
| Gradation of aggregate | Sieve analysis (C136) |
| Wear resistance of aggregate | LA abrasion (C131) |
| Weathering resistance of aggregate | Sulfate soundness (C88) |
| Binder consistency (older grading) | Penetration, viscosity |
| Binder heating safety | Flash point |
| Rutting, fatigue and thermal cracking of binder | DSR (high and intermediate), BBR (low) |
| Asphalt mix strength (Marshall) | Stability and flow |
| Wood moisture content | Oven-dry (D4442) or moisture meter |
| Concrete quality in place, nondestructively | Rebound hammer, ultrasonic pulse velocity |

## Check yourself

**Check yourself 4.1.** A 4 × 8 in cylinder fails at 22,000 lb in the split-tension test. Find the splitting tensile strength.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(T = \dfrac{2(22{,}000)}{\pi(8)(4)} = 438\) psi. Use the length (8 in) and the diameter (4 in), not the cross-sectional area. \(P/A = 22{,}000/12.57 = 1{,}750\) psi is a distractor.
</details>

**Check yourself 4.2.** \(f'_c = 4{,}000\) psi. Three consecutive strength tests are 4,400, 3,450 and 4,300 psi. Does the concrete meet ACI 318?

<details class="check" markdown="1">
<summary>Show answer</summary>

The average, 4,050 psi, is at least \(f'_c\), but the single test of 3,450 psi is below \(f'_c - 500 = 3{,}500\) psi, so the concrete **does not** meet the criteria. Both rules must hold.
</details>

**Check yourself 4.3.** Which test, on which aged binder, controls an asphalt binder's resistance to low-temperature (thermal) cracking?

<details class="check" markdown="1">
<summary>Show answer</summary>

The **bending beam rheometer (BBR)** on **PAV-aged** binder: creep stiffness \(S \le 300\) MPa and slope \(m \ge 0.300\). The DSR controls rutting and fatigue, and the flash point is only a safety limit.
</details>

## Key points of Part 4

* Cylinder strength \(4P/\pi D^2\); one strength test = the average of 2 (6 × 12 in) or 3 (4 × 8 in) cylinders.
* Split tension \(2P/\pi LD\); third-point modulus of rupture \(PL/bd^2\), with \(P\) the total load.
* ACI 318 acceptance: every average of 3 consecutive tests ≥ \(f'_c\), **and** no single test below \(f'_c - 500\) psi (or below \(0.90f'_c\) above 5,000 psi). Cores: average ≥ \(0.85f'_c\), none below \(0.75f'_c\).
* Brinell \(BHN = 2P/[\pi D(D - \sqrt{D^2 - d^2})]\), and \(S_u \approx 500\) BHN psi. Charpy gives impact energy and the transition temperature.
* LA abrasion loss = % passing No. 12 after 500 revolutions; soundness = % loss after sulfate cycles.
* Penetration (softer = higher), viscosity at 60°C and 135°C, flash point for safety. DSR for rutting and fatigue, BBR for thermal cracking.
* Wood MC by oven-drying at 103°C on the oven-dry basis. Ultrasonic pulse velocity \(v = L/t\); above 4.5 km/s is excellent.

## Module summary: the key relations

Only some of these are in the Handbook: the w/c–strength chart, \(E_c = 33\,w_c^{1.5}\sqrt{f'_c}\), the 0.2% offset and % elongation, \(\sigma^2/2E\) (Elastic Strain Energy), \(S_u \approx 500\) BHN, the Charpy test, and \(S_e \approx 0.5S_u\) (in the Mechanical Engineering chapter). The rest (mix design, aggregate and asphalt relations, wood, and the test formulas and ACI acceptance rules) are not, so know them.

| Part | Topic | Key relations |
|---|---|---|
| 1 | Concrete: properties and mix design | w/c and strength, \(E_c = 57{,}000\sqrt{f'_c}\), \(f_r = 7.5\sqrt{f'_c}\), \(f'_{cr} = f'_c + 1.34s\) or \(f'_c + 2.33s - 500\), absolute volumes summing to 27 ft³ |
| 2 | Aggregates and asphalt | SSD, ABS and MC on the oven-dry basis, \(G_{sb} = A/(B - C)\), fineness modulus, PG HH−LL, VTM, VMA and VFA, binder content at 4% air voids |
| 3 | Metals and wood | 0.2% offset yield, % elongation, \(\sigma_y^2/2E\), \(S_u \approx 500\) BHN, \(S_e \approx 0.5S_u\), wood MC and FSP, \(C_D\) |
| 4 | Test methods and specifications | \(4P/\pi D^2\), \(2P/\pi LD\), \(PL/bd^2\), ACI 318 acceptance, BHN, LA abrasion, DSR and BBR, \(v = L/t\) |

## Exam strategy for Materials

1. **Know what the Handbook has.** The stress–strain, hardness, impact and fatigue relations and the w/c–strength chart are there; the concrete mix-design, aggregate and asphalt-volumetric relations are not, so memorize those. Know the locations before exam day.
2. **Name the moisture state** of every aggregate weight (oven-dry, SSD, wet) and remember that MC and absorption are percents of the **oven-dry** mass, for both aggregate and wood.
3. **Watch the units in mix design.** Volume = weight ÷ (SG × 62.4) in lb and ft³; a cubic yard is 27 ft³.
4. **Use original dimensions** for engineering stress and strain. Unload parallel to the elastic line to find permanent set.
5. **Use the total load** in the flexure formulas, and the length and diameter (not the area) in the split-tension formula.
6. **Check acceptance with both ACI rules**: the three-test running average **and** the single-test minimum.
7. **Answer "which test" questions by what the test controls.** Slump is workability, LA abrasion is wear, sulfate soundness is weathering, Charpy is toughness, DSR is rutting and fatigue, BBR is cold cracking, and flash point is safety.
8. **Pace yourself** at about 2.5 minutes per question. Conceptual questions should take under a minute, which leaves time for the mix-design calculations.

You've finished the module. **Take the 20-question quiz**, which allows 50 minutes. Afterward you'll see a full solution for every question, including the mistake behind each wrong choice.
