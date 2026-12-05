---
{"slug": "geotechnical-3-consolidation", "domain": "GEO", "part": 3,
 "title": "Stress Distribution and Consolidation",
 "summary": "Stress increase under footings by the 2:1 method and Boussinesq, elastic settlement, primary consolidation of normally and overconsolidated clays, time rate with Tv and drainage paths, secondary compression, and differential settlement.",
 "sort_order": 12, "reading_minutes": 22,
 "videos": [{"title": "FE Review - Geotechnical Engineering - Settlement Due to Primary Consolidation.", "url": "https://www.youtube.com/watch?v=IiqKA9iua0E", "minutes": 15},
            {"title": "Civil FE/PE Exam - Geotech - How to Find the Rate of Consolidation", "url": "https://www.youtube.com/watch?v=_SvBHT5MBk0", "minutes": 7}],
 "quiz": {"name": "Geotechnical Engineering quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on geotechnical engineering, about 3 minutes each"}}
---
Consolidation and differential settlement is one of the most reliable FE topics: a settlement calculation, a time-rate calculation, or both. Every one follows the same recipe. Find the effective stress at the middle of the clay layer (Part 2), add the stress increase from the new load, and plug into the *FE Reference Handbook*'s settlement equation that matches the clay's stress history. The Handbook's geotechnical section has the consolidation settlement equations and the table of \(T_v\) against degree of consolidation; the stress increase (2:1 or Boussinesq), elastic settlement and secondary compression are not in the handbook, so know them.

## 3.1 Stress increase below a footing

A footing load spreads out as it goes down, so the added stress \(\Delta\sigma\) falls off with depth.

### The 2:1 method

The quickest estimate spreads the load at 2 vertical to 1 horizontal from the edges of the footing. At depth \(z\) below the footing, the load is shared over a larger rectangle:

![A footing of width B carrying load Q. Dashed lines spread down at 2 vertical to 1 horizontal from each edge, so at depth z the loaded width is B plus z, and the stress increase is Q divided by B plus z times L plus z.](/static/figures/geo/les-cons-21.svg)

\[\Delta\sigma = \frac{Q}{(B + z)(L + z)} \quad \text{(rectangular footing)}, \qquad \Delta\sigma = \frac{Q'}{B + z} \quad \text{(strip footing, } Q' \text{ per unit length)}\]

Measure \(z\) from the **bottom of the footing**, not from the ground surface.

> **Example 3.1: 2:1 method.** A 2 m × 2 m footing carries 800 kN. Find the stress increase 3 m below its base.
>
> \[\Delta\sigma = \frac{800}{(2 + 3)(2 + 3)} = 32\ \text{kPa}\]
>
> The contact pressure is \(800/4 = 200\) kPa, so at 3 m depth only 16% of it remains.

### Boussinesq and influence charts

Boussinesq's elastic solution gives the stress under a point load \(Q\). Directly below it, at depth \(z\):

\[\Delta\sigma = \frac{3Q}{2\pi z^2} \quad (r = 0)\]

For a 500 kN point load, 4 m down: \(\Delta\sigma = 3(500)/[2\pi(16)] = 14.9\) kPa. For footings, textbooks give charts of **stress bulbs** (influence factors) under square and strip footings, from Boussinesq; the Handbook has no such chart, so an exam problem gives the chart or the factor. Read \(\Delta\sigma/q\) at the depth in footing widths, \(z/B\). The bulb for \(0.1q\) reaches about \(2B\) below a square footing and about \(4B\) below a strip footing, which is why a strip footing stresses deeper soil.

## 3.2 Immediate (elastic) settlement

Sands and gravels drain at once, so they settle almost immediately as the load goes on. The elastic estimate is

\[S_i = \frac{qB(1 - \nu^2)}{E_s}\,I_w\]

where \(q\) is the contact pressure, \(\nu\) the Poisson's ratio, \(E_s\) the soil modulus, and \(I_w\) an influence factor for the footing's shape and rigidity (about 0.88 for a rigid square footing). For \(q = 150\) kPa, \(B = 2\) m, \(\nu = 0.3\), \(E_s = 20\) MPa: \(S_i = 150(2)(0.91)(0.88)/20{,}000 = 0.012\) m = 12 mm. FE questions on sand settlement are usually this simple, or a concept question. Clays are where the big settlements come from.

## 3.3 Primary consolidation

When a saturated clay is loaded, the water carries the load at first (excess pore pressure). As water slowly drains, the load transfers to the soil skeleton, the voids close, and the clay settles. That is **primary consolidation**.

### The e–log σ′ curve

A consolidation (oedometer) test plots the void ratio against the effective stress on a log scale:

![A curve of void ratio e against log effective stress. A flat recompression branch with slope Cr runs from the in-situ stress sigma prime zero to the preconsolidation pressure sigma prime p, after which the curve bends down onto a steeper virgin compression line with slope Cc.](/static/figures/geo/les-cons-elog.svg)

| Term | Meaning |
|---|---|
| \(C_c\), compression index | slope of the virgin line, \(-\Delta e/\Delta\log\sigma'\) |
| \(C_r\) (or \(C_s\)), recompression (swell) index | slope of the flat branch, typically \(C_c/5\) to \(C_c/10\); the Handbook's correlation is \(C_R = C_C/6\) |
| \(\sigma'_p\), preconsolidation pressure | the largest effective stress the clay has ever carried |
| \(OCR = \sigma'_p/\sigma'_0\) | overconsolidation ratio |

- **Normally consolidated (NC):** \(OCR = 1\). The clay is on the virgin line now, so any load causes large settlement.
- **Overconsolidated (OC):** \(OCR > 1\). Loads up to \(\sigma'_p\) cause only small recompression settlement.

Without test data, the Handbook's correlation for undisturbed clay is \(C_c \approx 0.009(LL - 10)\). A clay with \(LL = 50\) has \(C_c \approx 0.36\).

### Settlement equations

For a clay layer of thickness \(H\) with initial void ratio \(e_0\), evaluated at mid-depth, with \(\sigma'_f = \sigma'_0 + \Delta\sigma\):

| Case | Settlement |
|---|---|
| NC clay | \(S = \dfrac{C_c H}{1 + e_0}\log\dfrac{\sigma'_f}{\sigma'_0}\) |
| OC clay, \(\sigma'_f \le \sigma'_p\) | \(S = \dfrac{C_r H}{1 + e_0}\log\dfrac{\sigma'_f}{\sigma'_0}\) |
| OC clay, \(\sigma'_f > \sigma'_p\) | \(S = \dfrac{C_r H}{1 + e_0}\log\dfrac{\sigma'_p}{\sigma'_0} + \dfrac{C_c H}{1 + e_0}\log\dfrac{\sigma'_f}{\sigma'_p}\) |

The first step is always to compare \(\sigma'_f\) with \(\sigma'_p\). Choosing the wrong equation is the classic wrong answer.

> **Example 3.2: three stress histories.** A clay layer 4 m thick has \(e_0 = 0.90\), \(C_c = 0.30\) and \(C_r = 0.05\). At mid-depth, \(\sigma'_0 = 80\) kPa, and a new building adds \(\Delta\sigma = 40\) kPa, so \(\sigma'_f = 120\) kPa. Note \(H/(1 + e_0) = 4/1.9 = 2.105\) m.
>
> **(a) Normally consolidated:**
>
> \[S = 0.30(2.105)\log\frac{120}{80} = 0.632(0.176) = 0.111\ \text{m} = 111\ \text{mm}\]
>
> **(b) Overconsolidated, \(\sigma'_p = 150\) kPa** (\(\sigma'_f < \sigma'_p\)):
>
> \[S = 0.05(2.105)\log\frac{120}{80} = 0.0185\ \text{m} = 18.5\ \text{mm}\]
>
> **(c) Overconsolidated, \(\sigma'_p = 100\) kPa** (\(\sigma'_f > \sigma'_p\)):
>
> \[S = 0.05(2.105)\log\frac{100}{80} + 0.30(2.105)\log\frac{120}{100} = 0.0102 + 0.0500 = 0.060\ \text{m} = 60\ \text{mm}\]
>
> The same load settles the NC clay six times as much as the heavily overconsolidated clay.

For a thick layer, split it into sublayers and add their settlements. The FE exam usually treats the layer as one, at mid-depth.

## 3.4 Time rate of consolidation

Settlement in clay takes time because water must flow out. The time factor relates time to the drainage path:

\[T_v = \frac{c_v t}{H_{dr}^2} \qquad\Leftrightarrow\qquad t = \frac{T_v H_{dr}^2}{c_v}\]

\(c_v\) is the coefficient of consolidation (m²/yr or ft²/day) and \(H_{dr}\) is the **longest distance water must travel** to a drainage boundary.

![Two clay layers. On the left, sand above and below, so water drains both up and down and the drainage path is half the layer thickness. On the right, sand above and rock below, so water drains up only and the drainage path is the full thickness.](/static/figures/geo/les-cons-drainage.svg)

- **Double drainage** (pervious layers above and below): \(H_{dr} = H/2\).
- **Single drainage** (impervious rock or clay on one side): \(H_{dr} = H\).

Because \(t \propto H_{dr}^2\), single drainage takes **four times** as long as double drainage.

The average degree of consolidation \(U\) depends only on \(T_v\):

| \(U\) (%) | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 95 |
|---|---|---|---|---|---|---|---|---|---|---|
| \(T_v\) | 0.008 | 0.031 | 0.071 | 0.126 | **0.197** | 0.287 | 0.403 | 0.567 | **0.848** | 1.129 |

For \(U \le 60\%\), \(T_v \approx (\pi/4)U^2\) (with \(U\) as a decimal). Settlement at time \(t\) is \(S_t = U \cdot S_{ult}\).

> **Example 3.3: time to 50% and 90%.** A clay layer 6 m thick lies between two sand layers, with \(c_v = 2\) m²/yr.
>
> Double drainage, so \(H_{dr} = 3\) m:
>
> \[t_{50} = \frac{0.197(3)^2}{2} = 0.89\ \text{yr}, \qquad t_{90} = \frac{0.848(3)^2}{2} = 3.82\ \text{yr}\]
>
> If the bottom sand were rock instead, \(H_{dr} = 6\) m and \(t_{50} = 0.197(36)/2 = 3.55\) yr, four times longer.

> **Example 3.4: settlement after a given time.** The NC clay of Example 3.2(a) will settle 111 mm. If \(T_v = 0.126\) after two years, \(U = 40\%\) and the settlement so far is \(0.40(111) = 44\) mm.

## 3.5 Secondary compression

After the excess pore pressure is gone, clays (and especially organic soils) keep creeping. Secondary compression is linear in log time:

\[S_s = \frac{C_\alpha H}{1 + e_p}\log\frac{t_2}{t_1}\]

where \(e_p\) is the void ratio at the end of primary consolidation and \(t_1\) is the time at the end of primary. For \(C_\alpha = 0.01\), \(H = 4\) m, \(e_p = 0.85\), from 4 to 20 years: \(S_s = 0.01(4)/1.85 \times \log 5 = 0.015\) m = 15 mm. It matters most for peats and organic clays.

## 3.6 Differential settlement

Structures can tolerate uniform settlement far better than **differential** settlement between columns. The measure is the **angular distortion**:

\[\beta = \frac{\delta}{L} = \frac{\text{difference in settlement}}{\text{distance between columns}}\]

| Angular distortion | Typical limit (Bjerrum) |
|---|---|
| 1/500 | safe limit for buildings where cracking is not acceptable |
| 1/300 | first cracking in panel walls |
| 1/150 | structural damage likely |

Columns 6 m apart that settle 25 mm and 40 mm have \(\beta = 15/6{,}000 = 1/400\), within the 1/300 cracking limit but past the conservative 1/500. Differential settlement comes from variable soil, unequal footing loads or sizes, and partial fills. A rule of thumb: differential settlement is about half to three-quarters of the maximum total settlement.

---

**Check yourself 3.1.** A strip footing 1.5 m wide carries 300 kN per meter of length. Using the 2:1 method, what is the stress increase 2 m below its base?

<details class="check" markdown="1">
<summary>Show answer</summary>

For a strip, only the width spreads: \(\Delta\sigma = Q'/(B + z) = 300/(1.5 + 2.0) = 85.7\) kPa.
</details>

**Check yourself 3.2.** A normally consolidated clay has a liquid limit of 60. The layer is 3 m thick with \(e_0 = 1.2\). At mid-depth \(\sigma'_0 = 70\) kPa, and a fill adds 50 kPa. Estimate the consolidation settlement.

<details class="check" markdown="1">
<summary>Show answer</summary>

\(C_c \approx 0.009(60 - 10) = 0.45\).

\[S = \frac{0.45(3)}{1 + 1.2}\log\frac{120}{70} = 0.614(0.234) = 0.144\ \text{m} \approx 144\ \text{mm}\]
</details>

**Check yourself 3.3.** A clay layer 5 m thick sits on impervious rock under a sand layer, with \(c_v = 1.5\) m²/yr. How long until 90% consolidation? How long if the clay drained at both faces?

<details class="check" markdown="1">
<summary>Show answer</summary>

Single drainage: \(H_{dr} = 5\) m, \(t_{90} = 0.848(5)^2/1.5 = 14.1\) yr. Double drainage: \(H_{dr} = 2.5\) m, \(t_{90} = 0.848(2.5)^2/1.5 = 3.5\) yr, one quarter of the time.
</details>

## Key points of Part 3

* 2:1 method: \(\Delta\sigma = Q/[(B + z)(L + z)]\), with \(z\) from the footing base; for a strip, \(Q'/(B + z)\). Boussinesq and stress-bulb charts give more exact values (none of these is in the handbook).
* Elastic settlement \(S_i = qB(1 - \nu^2)I_w/E_s\) governs in sands; clays settle mainly by consolidation.
* Compare \(\sigma'_f = \sigma'_0 + \Delta\sigma\) with \(\sigma'_p\) first, then choose the NC, OC or OC-crossing equation. Use \(C_c\) on the virgin line and \(C_r\) below \(\sigma'_p\).
* \(C_c \approx 0.009(LL - 10)\); \(OCR = \sigma'_p/\sigma'_0\).
* Time: \(t = T_vH_{dr}^2/c_v\); \(T_{50} = 0.197\), \(T_{90} = 0.848\); \(H_{dr} = H/2\) for double drainage, \(H\) for single. Single drainage takes four times as long.
* Secondary compression: \(S_s = C_\alpha H\log(t_2/t_1)/(1 + e_p)\), important in organic soils.
* Angular distortion \(\delta/L\): 1/500 safe, 1/300 cracking, 1/150 structural damage.
