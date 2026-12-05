"""Build the Construction Engineering question bank (question_bank/cons_batch1.json) and its
figures (static/figures/cons/cons-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order.

    python question_bank/sources/build_cons.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import arrow, rect, svg, text

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "cons"
OUT = ROOT / "question_bank" / "cons_batch1.json"
QUESTIONS = []
FIGURES = {}

ADMIN = "Project administration"
OPS = "Construction operations and methods"
CTRL = "Project controls"
EST = "Construction estimating"
DWG = "Interpretation of engineering drawings"


def sig(x, n=3):
    if x == 0:
        return "0"
    digits = n - int(math.floor(math.log10(abs(x)))) - 1
    value = round(x, digits)
    if digits <= 0:
        return f"{int(value):,}"
    return f"{value:.{digits}f}"


def _entry(num, skill, score, stem, explanation, figure):
    entry = {
        "id": f"CONS-{num:04d}", "section": "FEC", "domain": "CONS", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"cons/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"CONS-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


def text_q(num, skill, score, stem, choices, explanation, figure=None):
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [{"label": l, "text": t, "correct": c, "rationale": r} for l, (t, c, r) in zip("ABCD", choices)]
    assert sum(c for _, c, _ in choices) == 1
    QUESTIONS.append(entry)


money = lambda x: f"${x:,.0f}"

# =====================================================================
# Project administration
# =====================================================================

text_q(1, ADMIN, 2,
  "An owner wants a single contract with one firm that is responsible for both the design and the construction of a project. The project delivery method is:",
  [("Design-build", True, "One entity holds a single contract for design and construction, so the owner has one point of responsibility."),
   ("Design-bid-build", False, "Here the owner holds separate contracts with the designer and the contractor."),
   ("Construction manager at risk", False, "The owner still hires the designer separately; the CM joins during design and later guarantees a price."),
   ("Multiple prime contracts", False, "The owner holds several construction contracts, plus a separate design contract.")],
  """Common delivery methods:

- **Design-bid-build:** design is completed, then bid; lowest responsive, responsible bidder builds. Separate contracts; the owner carries the risk of design errors between them.
- **Design-build:** one contract for design and construction; allows fast-tracking.
- **CM at risk:** the CM advises during design, then builds under a guaranteed maximum price (GMP).
- **CM as agent (CMa):** the CM advises the owner for a fee and holds no trade contracts.""")

text_q(2, ADMIN, 2,
  "A highway contract includes a large quantity of rock excavation whose amount cannot be known until the work is under way. The contract type that best handles this uncertainty is:",
  [("Lump sum (stipulated sum)", False, "A single fixed price forces bidders to guess the rock quantity and add contingency for the risk."),
   ("Unit price", True, "The owner pays the bid price per cubic yard for the quantity actually measured, so the quantity risk stays with the owner."),
   ("Cost plus a fixed fee with no estimate", False, "This gives the contractor little incentive to control cost and is rarely used for bid highway work."),
   ("Guaranteed maximum price", False, "A GMP caps the total, which still makes the contractor price the unknown quantity.")],
  """Match the contract to how well the scope is known:

- **Lump sum:** scope fully defined; the contractor carries quantity and cost risk.
- **Unit price:** quantities uncertain but the type of work known (earthwork, paving, piles); pay = unit price × measured quantity.
- **Cost-plus (fixed or percentage fee, often with a GMP):** scope poorly defined or fast-tracked work; the owner carries more risk.""")

text_q(3, ADMIN, 2,
  "The surety bond that guarantees a contractor will pay its subcontractors, laborers and material suppliers is a:",
  [("Bid bond", False, "A bid bond guarantees that the low bidder will sign the contract and furnish the other bonds."),
   ("Performance bond", False, "A performance bond guarantees completion of the work according to the contract."),
   ("Maintenance (warranty) bond", False, "This covers defects that appear during the warranty period after completion."),
   ("Payment bond", True, "It protects subcontractors and suppliers, who generally cannot place liens on public property.")],
  """Bonds in construction:

| Bond | Guarantees |
|---|---|
| Bid | the low bidder signs the contract (often 5–10% of the bid) |
| Performance | the work is completed per the contract |
| Payment | subcontractors, laborers and suppliers are paid |
| Maintenance | defects during the warranty period are fixed |

Performance and payment bonds are usually 100% of the contract price on public work.""")

LD, sched, actual, ext = 1500, 240, 262, 8
q(4, ADMIN, 3,
  "A contract allows 240 calendar days and specifies liquidated damages of $1,500 per day. The contractor finishes on day 262. The owner granted an 8-day time extension for an excusable delay. The liquidated damages assessed are most nearly:",
  ((actual - sched - ext) * LD, f"Days late = 262 − (240 + 8) = {actual - sched - ext}; LD = {actual - sched - ext}($1,500) = ${(actual - sched - ext) * LD:,}."),
  [((actual - sched) * LD, "This ignores the 8-day extension; excusable delay moves the completion date."),
   (ext * LD, "This charges the 8 excused days; those are exactly the days that are not charged."),
   ((actual - sched + ext) * LD, "This adds the extension to the delay; it is subtracted.")],
  f"""\\[\\text{{Contract time}} = 240 + 8 = 248\\ \\text{{days}}, \\qquad \\text{{days late}} = 262 - 248 = {actual - sched - ext}\\]

\\[LD = {actual - sched - ext}(\\$1{{,}}500) = \\${(actual - sched - ext) * LD:,}\\]

Liquidated damages are a pre-agreed estimate of the owner's loss per day, not a penalty.""",
  fmt=money)

# =====================================================================
# Interpretation of engineering drawings
# =====================================================================

m5, s5 = 3.25, 40
q(5, DWG, 2,
  "On a site plan drawn at 1 in = 40 ft, the distance between two property corners measures 3.25 in. The actual distance is most nearly:",
  (m5 * s5, f"3.25 in × 40 ft/in = {m5 * s5:.0f} ft."),
  [(m5 / s5, "This divides by the scale; each inch on the drawing represents 40 ft."),
   (m5 * s5 / 12, "This divides by 12, as if 40 were inches; the scale is 40 feet per inch."),
   (m5 * s5 * 12, "This multiplies by 12; the answer is already in feet.")],
  """\\[\\text{actual} = 3.25\\ \\text{in} \\times 40\\ \\frac{\\text{ft}}{\\text{in}} = 130\\ \\text{ft}\\]

Engineering scales (1 in = 10, 20, 30, 40, 50 or 60 ft) are used for site and civil plans; architectural scales (such as 1/4 in = 1 ft-0 in) for buildings.""",
  unit="ft")

text_q(6, DWG, 2,
  "A floor plan is drawn at an architectural scale of 1/4 in = 1 ft-0 in. A wall measures 6-3/8 in on the drawing. Its actual length is:",
  [("25 ft-6 in", True, "At 1/4 in = 1 ft, each inch is 4 ft: 6.375 × 4 = 25.5 ft = 25 ft-6 in."),
   ("12 ft-9 in", False, "This uses 1/2 in = 1 ft-0 in (2 ft per inch)."),
   ("51 ft-0 in", False, "This uses 1/8 in = 1 ft-0 in (8 ft per inch)."),
   ("6 ft-4-1/2 in", False, "This reads the drawing at full size.")],
  """At 1/4 in = 1 ft-0 in, one drawing inch represents 4 ft:

\\[6.375\\ \\text{in} \\times 4\\ \\frac{\\text{ft}}{\\text{in}} = 25.5\\ \\text{ft} = 25\\ \\text{ft-}6\\ \\text{in}\\]

Always check the scale printed under each view; details and sections are often at a larger scale than the plan.""")

text_q(7, DWG, 1,
  "On a construction drawing, a line made of short, evenly spaced dashes represents:",
  [("Edges hidden from view", True, "Hidden lines show edges behind or below the visible surface, such as a footing under a slab."),
   ("A centerline or axis of symmetry", False, "Centerlines alternate long and short dashes."),
   ("A cutting plane for a section", False, "A cutting-plane line is heavy, with arrows showing the viewing direction and letters such as A–A."),
   ("A dimension", False, "Dimension lines are thin solid lines with arrowheads or ticks.")],
  """Line conventions:

| Line | Meaning |
|---|---|
| thick solid | visible object edges |
| short dashes | hidden edges |
| long–short dash | centerlines |
| heavy line with arrows and letters | cutting plane (section A–A) |
| thin solid with arrows or ticks | dimension and extension lines |""")

# =====================================================================
# Construction estimating
# =====================================================================

L8, W8, t8, waste = 60, 40, 6, 0.05
V8 = L8 * W8 * t8 / 12 / 27
q(8, EST, 2,
  "A slab on grade is 60 ft by 40 ft and 6 in thick. Allowing 5% for waste, the concrete to order is most nearly:",
  (V8 * (1 + waste), f"V = 60 × 40 × 0.5 = 1,200 ft³ = {V8:.1f} yd³; × 1.05 = {V8 * (1 + waste):.1f} yd³."),
  [(V8, "This leaves out the 5% waste allowance."),
   (L8 * W8 * t8 / 12 / 9 * (1 + waste), "This divides the cubic feet by 9; a cubic yard is 27 ft³ (9 is for square yards)."),
   (L8 * W8 * t8 / 27 * (1 + waste), "This uses the 6 in thickness as 6 ft.")],
  f"""\\[V = 60(40)\\left(\\frac{{6}}{{12}}\\right) = 1{{,}}200\\ \\text{{ft}}^3 = \\frac{{1{{,}}200}}{{27}} = {V8:.1f}\\ \\text{{yd}}^3\\]

\\[V_{{order}} = {V8:.1f}(1.05) = {V8 * (1 + waste):.1f}\\ \\text{{yd}}^3\\]

There are 27 ft³ in a cubic yard; concrete is ordered in cubic yards.""",
  unit="yd³", fmt=lambda x: f"{x:.3g}")

crew_hr, hrs, prod, mat = 310, 8, 160, 135
labor = crew_hr * hrs / prod
q(9, EST, 3,
  "A concrete placing crew costs $310 per hour and places 160 yd³ in an 8-hour day. The delivered concrete costs $135/yd³. The unit cost of the placed concrete (materials plus crew) is most nearly:",
  (mat + labor, f"Crew cost per yd³ = 310(8)/160 = ${labor:.2f}; unit cost = 135 + {labor:.2f} = ${mat + labor:.2f}/yd³."),
  [(labor, "This is the crew cost alone; add the $135 material cost."),
   (mat + crew_hr / prod, "This divides the hourly crew cost by the daily production."),
   (mat + crew_hr * hrs / (prod / hrs), "This divides the daily crew cost by the hourly production (20 yd³/h).")],
  f"""\\[\\text{{crew cost}} = \\frac{{\\$310/\\text{{h}} \\times 8\\ \\text{{h/day}}}}{{160\\ \\text{{yd}}^3/\\text{{day}}}} = \\${labor:.2f}/\\text{{yd}}^3\\]

\\[\\text{{unit cost}} = 135 + {labor:.2f} = \\${mat + labor:.2f}/\\text{{yd}}^3\\]

Keep both cost and production on the same time basis (per hour or per day).""",
  fmt=lambda x: f"${x:,.2f}")

A10, rate, crew, day = 12000, 0.08, 6, 8
q(10, EST, 3,
  "A project has 12,000 ft² of wall formwork. The labor productivity is 0.08 labor-hours per ft², and a 6-worker crew works 8-hour days. The time to complete the formwork is most nearly:",
  (A10 * rate / (crew * day), f"Labor-hours = 12,000(0.08) = 960; crew-hours per day = 6(8) = 48; 960/48 = {A10 * rate / (crew * day):.0f} days."),
  [(A10 * rate, "This is the total labor-hours, not days."),
   (A10 * rate / crew, "This divides by the crew size but not by the 8-hour day; it is crew-hours."),
   (A10 * rate / day, "This divides by the 8-hour day but not by the 6 workers.")],
  f"""\\[\\text{{labor-hours}} = 12{{,}}000(0.08) = 960, \\qquad \\text{{duration}} = \\frac{{960\\ \\text{{labor-h}}}}{{6\\ \\text{{workers}} \\times 8\\ \\text{{h/day}}}} = {A10 * rate / (crew * day):.0f}\\ \\text{{days}}\\]""",
  unit="days", fmt=lambda x: f"{x:.0f}")

# =====================================================================
# Project controls
# =====================================================================

dur = {"A": 4, "B": 6, "C": 3, "D": 5, "E": 5, "F": 2}
ES = {"A": 0}
ES["B"] = ES["C"] = dur["A"]
ES["D"] = ES["B"] + dur["B"]
ES["E"] = ES["C"] + dur["C"]
ES["F"] = max(ES["D"] + dur["D"], ES["E"] + dur["E"])
T = ES["F"] + dur["F"]
LF = {"F": T}
LF["D"] = LF["E"] = T - dur["F"]
LF["B"] = LF["D"] - dur["D"]
LF["C"] = LF["E"] - dur["E"]
TF_C = LF["C"] - dur["C"] - ES["C"]
FF_C = ES["E"] - (ES["C"] + dur["C"])
pos = {"A": (40, 105), "B": (170, 45), "C": (170, 165), "D": (300, 45), "E": (300, 165), "F": (430, 105)}
bw, bh = 70, 44
parts = []
for k, (x, y) in pos.items():
    parts += [rect(x, y, bw, bh, "#f3f6fb"), text(x + bw / 2, y + 19, k), text(x + bw / 2, y + 36, f"{dur[k]} days", cls="s")]
for a, b in ["AB", "AC", "BD", "CE", "DF", "EF"]:
    (x1, y1), (x2, y2) = pos[a], pos[b]
    parts.append(arrow(x1 + bw, y1 + bh / 2, x2 - 2, y2 + bh / 2))
FIGURES["cons-network.svg"] = svg(540, 230, *parts)
q(11, CTRL, 2,
  "The activity-on-node network shown gives each activity's duration. The minimum project duration is most nearly:",
  (T, f"Path A–B–D–F = 4 + 6 + 5 + 2 = 17 days; path A–C–E–F = 4 + 3 + 5 + 2 = 14 days. The critical path is the longest: {T} days."),
  [(14, "This is path A–C–E–F, the shorter path; the project can't finish until the longest path is done."),
   (sum(dur.values()), "This adds every activity; activities on parallel paths run at the same time."),
   (15, "This is path A–B–D without the final activity F.")],
  f"""List the paths from start to finish:

\\[A\\text{{–}}B\\text{{–}}D\\text{{–}}F: 4 + 6 + 5 + 2 = 17, \\qquad A\\text{{–}}C\\text{{–}}E\\text{{–}}F: 4 + 3 + 5 + 2 = 14\\]

The longest path, A–B–D–F, is critical: the project takes **{T} days**.""",
  unit="days", figure="cons-network.svg", fmt=lambda x: f"{x:.0f}")

q(12, CTRL, 3,
  "For the network of the previous problem, the total float of activity C is most nearly:",
  (TF_C, f"ES = {ES['C']}, EF = {ES['C'] + dur['C']}; backward pass: LF = {LF['C']}, LS = {LF['C'] - dur['C']}; TF = LS − ES = {TF_C} days."),
  [(FF_C, "This is the free float: C's successor E would start late if C slipped, but E itself has float."),
   (ES["C"], "This is C's early start, not its float."),
   (ES["C"] + dur["C"], "This is C's early finish.")],
  f"""Forward pass: \\(ES_C = 4\\), \\(EF_C = 7\\); \\(ES_E = 7\\), \\(EF_E = 12\\).

Backward pass from \\(T = {T}\\): \\(LF_F = {T}\\), \\(LS_F = {T - 2}\\); \\(LF_E = {LF['E']}\\), \\(LS_E = {LF['E'] - 5}\\); \\(LF_C = {LF['C']}\\), \\(LS_C = {LF['C'] - 3}\\).

\\[TF_C = LS_C - ES_C = {LF['C'] - 3} - 4 = {TF_C}\\ \\text{{days}}\\]

C and E share these {TF_C} days: if C uses them, E has none left. That is why C's free float, \\(ES_E - EF_C = 0\\), is zero.""",
  unit="days", fmt=lambda x: f"{x:.0f}")

BAC, PV13, EV13, AC13 = 800_000, 320_000, 280_000, 300_000
CPI, SPI = EV13 / AC13, EV13 / PV13
q(13, CTRL, 4,
  "A project has a budget at completion of $800,000. At a status date the planned value is $320,000, the earned value is $280,000 and the actual cost is $300,000. Assuming the current cost performance continues, the estimate at completion is most nearly:",
  (BAC / CPI, f"CPI = EV/AC = 280/300 = {CPI:.3f}; EAC = BAC/CPI = 800,000/{CPI:.3f} = ${BAC / CPI:,.0f}."),
  [(BAC / SPI, "This divides by the SPI; cost forecasts use the CPI."),
   (AC13 + (BAC - EV13), "This assumes the remaining work will be done on budget; the question says current cost performance continues."),
   (BAC * CPI, "This multiplies by the CPI; a CPI below 1 means the project will cost more than the budget, so divide.")],
  f"""\\[CPI = \\frac{{EV}}{{AC}} = \\frac{{280{{,}}000}}{{300{{,}}000}} = {CPI:.3f}\\]

\\[EAC = \\frac{{BAC}}{{CPI}} = \\frac{{800{{,}}000}}{{{CPI:.3f}}} = \\${BAC / CPI:,.0f}\\]

The estimate to complete is \\(ETC = EAC - AC = \\${BAC / CPI - AC13:,.0f}\\).""",
  fmt=money)

PV14, EV14, AC14 = 450_000, 500_000, 520_000
text_q(14, CTRL, 3,
  "At a monthly update a project shows a planned value of $450,000, an earned value of $500,000 and an actual cost of $520,000. The project is:",
  [("Ahead of schedule and over budget", True, "SV = 500,000 − 450,000 = +$50,000 (SPI = 1.11); CV = 500,000 − 520,000 = −$20,000 (CPI = 0.96)."),
   ("Behind schedule and under budget", False, "SV = EV − PV = +$50,000 is ahead of schedule, and CV = EV − AC = −$20,000 is over budget."),
   ("Ahead of schedule and under budget", False, "The cost variance EV − AC is negative, so the work cost more than it was worth."),
   ("Behind schedule and over budget", False, "The schedule variance EV − PV is positive: more work is done than planned.")],
  f"""Earned value compares everything with EV, the budgeted cost of the work actually done:

\\[SV = EV - PV = 500{{,}}000 - 450{{,}}000 = +\\$50{{,}}000, \\qquad SPI = \\frac{{EV}}{{PV}} = {EV14 / PV14:.2f}\\]

\\[CV = EV - AC = 500{{,}}000 - 520{{,}}000 = -\\$20{{,}}000, \\qquad CPI = \\frac{{EV}}{{AC}} = {EV14 / AC14:.2f}\\]

Positive variances and indexes above 1 are favorable.""")

Nd, Nc, Cn, Cc = 10, 7, 20_000, 29_000
q(15, CTRL, 3,
  "An activity has a normal duration of 10 days at a cost of $20,000 and a crash duration of 7 days at a cost of $29,000. Its cost slope for crashing is most nearly:",
  ((Cc - Cn) / (Nd - Nc), f"Slope = (29,000 − 20,000)/(10 − 7) = ${(Cc - Cn) / (Nd - Nc):,.0f} per day."),
  [((Cc - Cn) / Nd, "This divides by the normal duration; divide by the days saved, 10 − 7 = 3."),
   (Cn / Nd, "This is the normal cost per day of duration, not the extra cost per day saved."),
   ((Cc - Cn) / Nc, "This divides by the crash duration; divide by the days saved, 10 − 7 = 3.")],
  f"""\\[\\text{{cost slope}} = \\frac{{C_{{crash}} - C_{{normal}}}}{{D_{{normal}} - D_{{crash}}}} = \\frac{{29{{,}}000 - 20{{,}}000}}{{10 - 7}} = \\${(Cc - Cn) / (Nd - Nc):,.0f}\\ \\text{{per day}}\\]

To shorten a project, crash the critical activity with the lowest cost slope first, one day at a time, and recheck the critical path after each step.""",
  fmt=money)

# =====================================================================
# Construction operations and methods
# =====================================================================

B16, sw, cap = 12_000, 0.25, 15
q(16, OPS, 3,
  "An excavation removes 12,000 bank cubic yards of soil with a swell of 25%. Trucks carry 15 loose cubic yards each. The number of truckloads is most nearly:",
  (B16 * (1 + sw) / cap, f"Loose volume = 12,000(1.25) = 15,000 LCY; 15,000/15 = {B16 * (1 + sw) / cap:,.0f} loads."),
  [(B16 / cap, "This uses the bank volume; trucks carry loose soil, which takes up more space."),
   (B16 * (1 - sw) / cap, "This applies the swell as a reduction; soil swells when excavated."),
   (B16 / (1 + sw) / cap, "This divides by 1.25; loose volume is bank volume times (1 + swell).")],
  f"""\\[V_{{loose}} = V_{{bank}}(1 + \\text{{swell}}) = 12{{,}}000(1.25) = 15{{,}}000\\ \\text{{LCY}}, \\qquad \\frac{{15{{,}}000}}{{15}} = {B16 * (1 + sw) / cap:,.0f}\\ \\text{{loads}}\\]""",
  unit="loads")

C17, sh = 20_000, 0.15
q(17, OPS, 3,
  "An embankment needs 20,000 compacted cubic yards of fill. The borrow soil shrinks 15% from bank to compacted volume. The bank volume to excavate is most nearly:",
  (C17 / (1 - sh), f"V_bank = V_compacted/(1 − shrinkage) = 20,000/0.85 = {C17 / (1 - sh):,.0f} BCY."),
  [(C17 * (1 + sh), "This multiplies by 1.15; shrinkage is defined on the bank volume, so divide by 0.85."),
   (C17 * (1 - sh), "This multiplies by 0.85, giving less bank soil than the fill needs."),
   (C17, "This ignores the shrinkage.")],
  f"""Shrinkage is a fraction of the bank volume: \\(V_c = V_b(1 - s)\\).

\\[V_b = \\frac{{V_c}}{{1 - s}} = \\frac{{20{{,}}000}}{{0.85}} = {C17 / (1 - sh):,.0f}\\ \\text{{BCY}}\\]""",
  unit="BCY")

tl, th, td, tr, load, eff = 1.0, 3.5, 0.8, 2.7, 20, 50
cyc = tl + th + td + tr
q(18, OPS, 3,
  "A scraper carries 20 bank cubic yards per load. Its cycle is 1.0 min to load, 3.5 min to haul, 0.8 min to dump and spread, and 2.7 min to return. With a 50-minute working hour, its production is most nearly:",
  (load * eff / cyc, f"Cycle = 1.0 + 3.5 + 0.8 + 2.7 = {cyc:.1f} min; production = 20(50/{cyc:.1f}) = {load * eff / cyc:.0f} BCY/h."),
  [(load * 60 / cyc, "This uses a 60-minute hour; the 50-minute hour accounts for delays and efficiency."),
   (load * eff / (th + tr), "This counts only haul and return; the cycle includes loading and dumping."),
   (load * cyc / eff, "This inverts the cycles per hour.")],
  f"""\\[\\text{{cycles per hour}} = \\frac{{50}}{{{cyc:.1f}}} = {eff / cyc:.2f}, \\qquad \\text{{production}} = 20({eff / cyc:.2f}) = {load * eff / cyc:.0f}\\ \\text{{BCY/h}}\\]

The number of scrapers a pusher can serve is the scraper cycle time divided by the pusher cycle time.""",
  unit="BCY/h", fmt=lambda x: f"{x:.3g}")

R19, T19, h19 = 4, 70, 12
p19 = 150 + 9000 * R19 / T19
q(19, OPS, 4,
  "Concrete for a 12 ft high wall is placed at 4 ft/h at 70°F. Using the ACI formwork pressure equation for walls with Cw = Cc = 1.0, the maximum lateral pressure is most nearly:",
  (p19, f"p = Cw·Cc[150 + 9,000R/T] = 150 + 9,000(4)/70 = {p19:.0f} psf, between the 600 psf minimum and 150h = 1,800 psf."),
  [(150 * h19, "This is the full fluid-head pressure, 150h; for slow placement the ACI equation governs."),
   (9000 * R19 / T19, "This leaves out the 150 psf term."),
   (600, "This is the 600Cw minimum, which applies only when the equation gives less.")],
  f"""For a wall with \\(R \\le 7\\) ft/h and a placement height of 14 ft or less:

\\[p_{{max}} = C_wC_c\\left[150 + \\frac{{9{{,}}000R}}{{T}}\\right] = 150 + \\frac{{9{{,}}000(4)}}{{70}} = {p19:.0f}\\ \\text{{psf}}\\]

Check the limits: at least \\(600C_w = 600\\) psf and no more than \\(150h = 150(12) = 1{{,}}800\\) psf. Faster placement or colder concrete raises the pressure.""",
  unit="psf")

N20, H20 = 6, 480_000
q(20, OPS, 2,
  "A contractor recorded 6 OSHA-recordable injuries during 480,000 worker-hours. The OSHA incidence rate is most nearly:",
  (N20 * 200_000 / H20, f"IR = N(200,000)/hours = 6(200,000)/480,000 = {N20 * 200_000 / H20:.2f}."),
  [(N20 * 100_000 / H20, "This uses 100,000 hours; OSHA's base is 200,000 hours (100 full-time workers for a year)."),
   (N20 / H20 * 100, "This gives injuries per hour as a percent; OSHA rates are per 200,000 hours."),
   (N20 * 2000 / H20, "This uses 2,000 hours, one worker for a year.")],
  f"""\\[IR = \\frac{{N \\times 200{{,}}000}}{{\\text{{hours worked}}}} = \\frac{{6(200{{,}}000)}}{{480{{,}}000}} = {N20 * 200_000 / H20:.2f}\\]

200,000 hours is 100 workers × 40 h/week × 50 weeks, so the rate is injuries per 100 full-time workers per year.""",
  fmt=lambda x: f"{x:.3g}")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "")
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 20, len(QUESTIONS)
    for e in QUESTIONS:
        e["explanation"] = tidy_math(e["explanation"])
    letters = Counter(next(c["label"] for c in e["choices"] if c["correct"]) for e in QUESTIONS)
    print(dict(sorted(letters.items())))
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (FIG_DIR / name).write_text(content, encoding="utf-8")
    for e in QUESTIONS:
        if "figure" in e:
            assert (FIG_DIR / e["figure"].split("/", 1)[1]).exists(), e["id"]
    OUT.write_text(json.dumps({"questions": QUESTIONS}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(QUESTIONS)} questions and {len(FIGURES)} figures")
    for e in QUESTIONS:
        right = next(c for c in e["choices"] if c["correct"])
        print(f'{e["id"]}  {e["skill"][:20]:20}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:18]}  |  ' +
              "  ".join(c["text"][:14] for c in e["choices"]))
    assert set(letters.values()) == {5}, letters


if __name__ == "__main__":
    main()
