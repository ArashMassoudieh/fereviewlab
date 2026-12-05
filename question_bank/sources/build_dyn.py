"""Build the Dynamics question bank (question_bank/dyn_batch1.json) and its figures
(static/figures/dyn/dyn-*.svg).

Every answer is computed here; each wrong choice is a named mistake, and numeric
choices are listed in increasing order. g = 9.81 m/s² or 32.2 ft/s².

    python question_bank/sources/build_dyn.py
"""

import json
import math
import re
from collections import Counter
from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "dyn"
OUT = ROOT / "question_bank" / "dyn_batch1.json"
QUESTIONS = []
FIGURES = {}
g = 9.81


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
        "id": f"DYN-{num:04d}", "section": "FEC", "domain": "DYN", "skill": skill,
        "difficulty_score": score, "difficulty": "E" if score <= 3 else "M" if score <= 6 else "H",
        "answer_type": "MCQ", "stem": stem, "explanation": explanation,
    }
    if figure:
        entry["figure"] = f"dyn/{figure}"
    return entry


def q(num, skill, score, stem, correct, wrong, explanation, unit="", figure=None, fmt=sig):
    options = [(correct[0], True, correct[1])] + [(v, False, r) for v, r in wrong]
    texts = [fmt(v) for v, _, _ in options]
    assert len(set(texts)) == 4, f"DYN-{num:04d}: choices must differ after rounding: {texts}"
    options.sort(key=lambda o: o[0])
    entry = _entry(num, skill, score, stem, explanation, figure)
    entry["choices"] = [
        {"label": label, "text": f"{fmt(v)} {unit}".strip(), "correct": ok, "rationale": r}
        for label, (v, ok, r) in zip("ABCD", options)
    ]
    QUESTIONS.append(entry)


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def ground(x1, x2, y):
    return "\n".join([line(x1, y, x2, y), hatch(x1, y, x2 - x1, 8)])


# =====================================================================
# Kinematics
# =====================================================================

# 1. Constant acceleration over a distance
v0, a1, s1 = 15, 2, 100
v1 = math.sqrt(v0 ** 2 + 2 * a1 * s1)
q(1, "Kinematics", 2,
  "A car traveling at 15 m/s accelerates uniformly at 2 m/s² for 100 m. Its speed at the end of the 100 m is most nearly:",
  (v1, f"v² = v₀² + 2as = 225 + 400 = 625, v = {v1:.1f} m/s."),
  [(math.sqrt(2 * a1 * s1), "This leaves out the initial speed, as if the car started from rest."),
   (math.sqrt(v0 ** 2 + a1 * s1), "This uses v² = v₀² + as; the equation has 2as."),
   (v0 + a1 * s1 / v0, "This finds the time as s/v₀, which assumes the speed stayed at 15 m/s.")],
  f"""No time is given, so use the equation without \\(t\\):

\\[v^2 = v_0^2 + 2as = 15^2 + 2(2)(100) = 625 \\quad\\Rightarrow\\quad v = {v1:.1f}\\ \\text{{m/s}}\\]

The time is \\((25 - 15)/2 = 5\\) s, and the check \\(s = \\tfrac12(15 + 25)(5) = 100\\) m works.""",
  unit="m/s", fmt=lambda x: f"{x:.1f}")

# 2. Stopping sight distance
v2 = 60 * 5280 / 3600
tr, dec = 1.5, 15
d2 = v2 * tr + v2 ** 2 / (2 * dec)
q(2, "Kinematics", 4,
  "A driver traveling at 60 mi/hr sees a hazard, reacts in 1.5 s, and then brakes at a constant 15 ft/s². The total distance traveled from seeing the hazard to stopping is most nearly:",
  (d2, f"v = 88 ft/s. Reaction: 88(1.5) = 132 ft; braking: 88²/(2·15) = 258 ft; total {d2:.0f} ft."),
  [(v2 * tr, "This is only the distance covered during the reaction time."),
   (60 * tr + 60 ** 2 / (2 * dec), "This uses 60 without converting mi/hr to ft/s (60 mi/hr = 88 ft/s)."),
   (v2 ** 2 / (2 * dec), "This is only the braking distance; the car keeps moving at 88 ft/s during the 1.5 s reaction time.")],
  f"""Convert first: \\(60\\ \\text{{mi/hr}} = 60(5{{,}}280)/3{{,}}600 = 88\\) ft/s.

\\[d = v t_r + \\frac{{v^2}}{{2a}} = 88(1.5) + \\frac{{88^2}}{{2(15)}} = 132 + {v2 ** 2 / 30:.0f} = {d2:.0f}\\ \\text{{ft}}\\]

This is the stopping sight distance formula used in highway design.""",
  unit="ft")

# 3. Variable acceleration
t3 = 3
a3 = lambda t: 6 * t + 2
v3 = 3 * t3 ** 2 + 2 * t3
x3 = t3 ** 3 + t3 ** 2
q(3, "Kinematics", 5,
  "A particle starts from rest at x = 0 and has acceleration a = 6t + 2 (m/s², with t in seconds). Its position at t = 3 s is most nearly:",
  (x3, f"v = 3t² + 2t, x = t³ + t²; at 3 s, x = 27 + 9 = {x3} m."),
  [(0.5 * (a3(0) + a3(t3)) / 2 * t3 ** 2, "This uses ½at² with the average acceleration, 11 m/s²; ½at² holds only when the acceleration is constant."),
   (0.5 * a3(t3) * t3 ** 2, "This uses ½at² with the acceleration at 3 s; the acceleration isn't constant."),
   (v3 * t3, "This multiplies the final velocity (33 m/s) by the time, as if it moved at that speed throughout.")],
  f"""The acceleration varies, so integrate (both start at zero):

\\[v = \\int_0^t (6t + 2)\\,dt = 3t^2 + 2t, \\qquad x = \\int_0^t v\\,dt = t^3 + t^2\\]

\\[x(3) = 27 + 9 = {x3}\\ \\text{{m}}\\]

The constant-acceleration equations don't apply when \\(a\\) depends on \\(t\\).""",
  unit="m", fmt=lambda x: f"{x:.1f}" if x != int(x) else f"{int(x)}")

# 4. Horizontal launch from a cliff
h4, u4 = 20, 15
t4 = math.sqrt(2 * h4 / g)
x4 = u4 * t4
FIGURES["dyn-cliff.svg"] = svg(440, 275,
    poly([(30, 70), (130, 70), (130, 220), (30, 220)], STEEL), hatch(30, 220, 380, 8), line(30, 220, 410, 220),
    circle(130, 62, 7, "#fff"), arrow(140, 62, 200, 62, 1.8), text(172, 52, "15 m/s"),
    f'<path d="M 130 62 Q 250 62 330 218" class="dash" style="fill:none"/>',
    vdim(100, 70, 220, "20 m", side="left"), hdim(244, 130, 330, "x = ?", below=True))
q(4, "Kinematics", 4,
  "A ball is thrown horizontally at 15 m/s from the top of a 20 m cliff, as shown. Neglecting air resistance, it lands a horizontal distance from the base of most nearly:",
  (x4, f"t = √(2h/g) = √(40/9.81) = {t4:.2f} s; x = 15({t4:.2f}) = {x4:.1f} m."),
  [(u4 * math.sqrt(h4 / g), "This uses t = √(h/g); from h = ½gt², t = √(2h/g)."),
   (u4 * u4 / g, "This takes the time as v/g, which has nothing to do with the fall height."),
   (2 * x4, "This doubles the flight time, as if the ball rose and fell; launched horizontally, it only falls.")],
  f"""Horizontal and vertical motions are independent. The vertical motion starts at zero velocity:

\\[h = \\tfrac12 g t^2 \\quad\\Rightarrow\\quad t = \\sqrt{{\\frac{{2(20)}}{{9.81}}}} = {t4:.3f}\\ \\text{{s}}\\]

The horizontal velocity stays at 15 m/s:

\\[x = 15({t4:.3f}) = {x4:.1f}\\ \\text{{m}}\\]""",
  unit="m", figure="dyn-cliff.svg", fmt=lambda x: f"{x:.1f}")

# 5. Projectile range on level ground
v5, th5 = 30, 40
R5 = v5 ** 2 * math.sin(math.radians(2 * th5)) / g
q(5, "Kinematics", 3,
  "A projectile is launched from level ground at 30 m/s and 40° above the horizontal. Neglecting air resistance, its range is most nearly:",
  (R5, f"R = v²sin 2θ/g = 900 sin 80°/9.81 = {R5:.1f} m."),
  [(R5 / 2, "This is the horizontal distance to the peak, half the range."),
   (v5 ** 2 * math.sin(math.radians(th5)) / g, "This uses sin θ instead of sin 2θ."),
   (v5 ** 2 / g, "This is the maximum range (at 45°), not the range at 40°.")],
  f"""For launch and landing at the same height:

\\[R = \\frac{{v_0^2 \\sin 2\\theta}}{{g}} = \\frac{{30^2 \\sin 80^\\circ}}{{9.81}} = {R5:.1f}\\ \\text{{m}}\\]

Check with components: flight time \\(2(30\\sin 40^\\circ)/9.81 = {2 * 30 * math.sin(math.radians(40)) / g:.3f}\\) s, times \\(30\\cos 40^\\circ = {30 * math.cos(math.radians(40)):.2f}\\) m/s gives the same {R5:.1f} m.""",
  unit="m", fmt=lambda x: f"{x:.1f}")

# 6. Normal and tangential acceleration
v6, r6, at6 = 72 / 3.6, 80, 3
an6 = v6 ** 2 / r6
a6 = math.hypot(an6, at6)
q(6, "Kinematics", 4,
  "A car travels around a curve of 80 m radius at 72 km/h while braking, which reduces its speed at 3 m/s². The magnitude of its total acceleration at that instant is most nearly:",
  (a6, f"a_n = v²/ρ = 20²/80 = 5.0 m/s², a_t = 3 m/s², a = √(5² + 3²) = {a6:.2f} m/s²."),
  [(at6, "This is only the tangential (braking) component."),
   (math.sqrt(an6 ** 2 - at6 ** 2), "This subtracts the squares; the components are perpendicular, so their squares add."),
   (an6, "This is only the normal (centripetal) component; braking adds a tangential component.")],
  f"""Convert the speed: \\(72\\ \\text{{km/h}} = 20\\) m/s.

\\[a_n = \\frac{{v^2}}{{\\rho}} = \\frac{{20^2}}{{80}} = 5.0\\ \\text{{m/s}}^2 \\ (\\text{{toward the center}}), \\qquad a_t = 3\\ \\text{{m/s}}^2 \\ (\\text{{backward}})\\]

\\[a = \\sqrt{{a_n^2 + a_t^2}} = \\sqrt{{25 + 9}} = {a6:.2f}\\ \\text{{m/s}}^2\\]""",
  unit="m/s²", fmt=lambda x: f"{x:.2f}")

# 7. Flywheel coasting to rest
rpm, t7 = 1800, 30
w0 = rpm * 2 * math.pi / 60
th7 = w0 * t7 / 2
q(7, "Kinematics", 4,
  "A flywheel turning at 1,800 rpm decelerates uniformly and stops in 30 s. The number of revolutions it makes while stopping is most nearly:",
  (th7 / (2 * math.pi), f"θ = ½(ω₀ + 0)t = ½(30 rev/s)(30 s) = 450 rev."),
  [(th7, "This is the angle in radians (2,827 rad), not revolutions."),
   (rpm / 60 * t7, "This uses the starting speed for the whole 30 s; with uniform deceleration the average speed is half of it."),
   (rpm * t7 / 2, "This treats 1,800 rpm as 1,800 rev per second.")],
  f"""With constant angular deceleration, the average speed is half the starting speed:

\\[\\omega_0 = \\frac{{1{{,}}800}}{{60}} = 30\\ \\text{{rev/s}}, \\qquad \\theta = \\frac{{\\omega_0 + \\omega}}{{2}}\\,t = \\frac{{30 + 0}}{{2}}(30) = 450\\ \\text{{rev}}\\]

In radians, \\(\\omega_0 = {w0:.1f}\\) rad/s, \\(\\alpha = -{w0 / t7:.2f}\\) rad/s², and \\(\\theta = {th7:,.0f}\\) rad \\(= 450\\) rev.""",
  unit="rev")

# 8. Rolling wheel
v8, r8 = 12, 0.4
cx, cy, R = 200, 140, 80
FIGURES["dyn-wheel.svg"] = svg(420, 250,
    ground(40, 380, cy + R), circle(cx, cy, R, STEEL), circle(cx, cy, 3, "#111"),
    arrow(cx, cy, cx + 48, cy, 1.8), text(cx + 6, cy - 12, "v = 12 m/s", "start"),
    circle(cx + R, cy, 5, "#fff"), text(cx + R + 12, cy - 8, "P", "start", "i"),
    circle(cx, cy - R, 4, "#fff"), text(cx, cy - R - 10, "top"),
    text(cx - 30, cy + 32, "r = 0.4 m"), text(cx, cy + R + 28, "rolls without slipping", cls="s"))
q(8, "Kinematics", 5,
  "The wheel shown (radius 0.4 m) rolls without slipping; its center moves at 12 m/s to the right. The speed of point P, at the front end of the horizontal diameter, is most nearly:",
  (v8 * math.sqrt(2), "P is r√2 from the contact point (the instant center), so v = ω(r√2) = 30(0.566) = 17.0 m/s."),
  [(v8, "This is the speed of the center; P also has a velocity from the rotation."),
   (2 * v8, "This is the speed of the top of the wheel, which is 2r from the contact point."),
   (v8 / r8, "This is the angular velocity, 30 rad/s, not a speed.")],
  f"""Rolling without slipping: \\(\\omega = v/r = 12/0.4 = 30\\) rad/s, and the contact point is the instantaneous center of zero velocity.

P is at distance \\(\\sqrt{{0.4^2 + 0.4^2}} = 0.566\\) m from the contact point:

\\[v_P = \\omega\\,r_{{P/IC}} = 30(0.566) = {v8 * math.sqrt(2):.1f}\\ \\text{{m/s}}\\]

Equivalently, \\(v_P = v_{{center}} + \\omega \\times r\\): 12 m/s forward plus 12 m/s downward, magnitude \\(12\\sqrt 2\\). The top moves at 24 m/s; the contact point is momentarily at rest.""",
  unit="m/s", figure="dyn-wheel.svg", fmt=lambda x: f"{x:.1f}")

# =====================================================================
# Mass moments of inertia
# =====================================================================

# 9. Rod about its end
m9, L9 = 6, 2
q(9, "Mass moments of inertia", 2,
  "A slender rod 2 m long has a mass of 6 kg. Its mass moment of inertia about an axis through one end, perpendicular to the rod, is:",
  (m9 * L9 ** 2 / 3, "I_end = mL²/3 = 6(4)/3 = 8 kg·m²."),
  [(m9 * L9 ** 2 / 12, "This is the value about the rod's center, mL²/12."),
   (m9 * L9 ** 2 / 2, "This uses mL²/2, the formula for a disk, not a rod."),
   (m9 * L9 ** 2, "This treats all the mass as if it were at the far end.")],
  """From the Handbook table for a slender rod:

\\[I_{end} = \\frac{mL^2}{3} = \\frac{6(2)^2}{3} = 8\\ \\text{kg-m}^2\\]

Check with the parallel-axis theorem: \\(I_c + m d^2 = \\frac{6(4)}{12} + 6(1)^2 = 2 + 6 = 8\\). ✓""",
  unit="kg·m²", fmt=lambda x: f"{x:g}")

# 10. Disk about a point on its rim
m10, r10 = 10, 0.3
I10 = 0.5 * m10 * r10 ** 2 + m10 * r10 ** 2
q(10, "Mass moments of inertia", 4,
  "A uniform disk of mass 10 kg and radius 0.3 m swings about an axis through a point on its rim, perpendicular to the disk. Its mass moment of inertia about that axis is most nearly:",
  (I10, f"I = ½mr² + mr² = 0.45 + 0.90 = {I10:.2f} kg·m²."),
  [(0.5 * m10 * r10 ** 2, "This is the centroidal value; the axis is at the rim, so the parallel-axis term is needed."),
   (m10 * r10 ** 2, "This is only the parallel-axis term, md²."),
   (0.25 * m10 * r10 ** 2 + m10 * r10 ** 2, "This uses ¼mr², the disk's value about a diameter; the axis here is perpendicular to the disk.")],
  f"""For a disk about its central axis (perpendicular to the face), \\(I_c = \\tfrac12 mr^2 = 0.45\\) kg-m². The parallel axis is \\(d = r = 0.3\\) m away:

\\[I = I_c + md^2 = 0.45 + 10(0.3)^2 = 0.45 + 0.90 = {I10:.2f}\\ \\text{{kg-m}}^2\\]""",
  unit="kg·m²", fmt=lambda x: f"{x:.3f}")

# 11. Radius of gyration
I11, m11 = 12, 30
q(11, "Mass moments of inertia", 2,
  "A machine part has a mass of 30 kg and a mass moment of inertia of 12 kg·m² about its axis of rotation. Its radius of gyration about that axis is most nearly:",
  (math.sqrt(I11 / m11), "k = √(I/m) = √(12/30) = 0.632 m."),
  [(math.sqrt(m11 / I11), "This inverts the ratio, √(m/I)."),
   (m11 / I11, "This uses m/I, which is inverted and missing the square root."),
   (math.sqrt(I11), "This takes √I and leaves out the mass.")],
  """\\[k = \\sqrt{\\frac{I}{m}} = \\sqrt{\\frac{12}{30}} = 0.632\\ \\text{m}\\]

The radius of gyration is the distance at which all the mass could be concentrated to give the same moment of inertia: \\(I = mk^2\\).""",
  unit="m", fmt=lambda x: f"{x:.3g}")

# 12. Rod plus sphere about the pin
mr, Lr, ms, rs = 3, 1.2, 2, 0.1
I_rod = mr * Lr ** 2 / 3
d_s = Lr + rs
I_sph = 0.4 * ms * rs ** 2 + ms * d_s ** 2
I12 = I_rod + I_sph
s = 220
x0, y0 = 50, 110
FIGURES["dyn-rod-sphere.svg"] = svg(430, 190,
    rect(x0, y0 - 5, Lr * s, 10, STEEL), circle(x0 + d_s * s, y0, rs * s, STEEL),
    circle(x0, y0, 5, "#fff"), circle(x0, y0, 1.5, "#111"), text(x0 - 4, y0 - 14, "O"),
    hdim(y0 + 45, x0, x0 + Lr * s, "1.2 m, 3 kg", below=True),
    text(x0 + d_s * s, y0 - rs * s - 10, "sphere: r = 0.1 m, 2 kg"))
q(12, "Mass moments of inertia", 6,
  "A 3 kg slender rod, 1.2 m long, has a 2 kg solid sphere of radius 0.1 m attached to its end, as shown. The assembly's mass moment of inertia about the pin at O is most nearly:",
  (I12, f"Rod: 3(1.2)²/3 = 1.44; sphere: (2/5)(2)(0.1)² + 2(1.3)² = {I_sph:.3f}; total {I12:.2f} kg·m²."),
  [(I_sph, "This includes only the sphere."),
   (mr * Lr ** 2 / 12 + I_sph, "This uses the rod's centroidal value, mL²/12; the rod rotates about its end."),
   (I_rod + ms * Lr ** 2, "This treats the sphere as a point mass at the end of the rod; its center is 1.3 m from O.")],
  f"""Add the parts, each about O:

* Rod about its end: \\(\\frac{{mL^2}}{{3}} = \\frac{{3(1.2)^2}}{{3}} = 1.44\\) kg-m²
* Sphere: centroidal \\(\\tfrac25 mr^2 = 0.008\\) kg-m², plus \\(md^2\\) with \\(d = 1.2 + 0.1 = 1.3\\) m: \\(2(1.3)^2 = 3.38\\) kg-m²

\\[I_O = 1.44 + 0.008 + 3.38 = {I12:.2f}\\ \\text{{kg-m}}^2\\]

The sphere's own centroidal term is tiny; its distance from O dominates.""",
  unit="kg·m²", figure="dyn-rod-sphere.svg", fmt=lambda x: f"{x:.2f}")

# =====================================================================
# Force acceleration
# =====================================================================

# 13. Block pulled on a rough floor
m13, P13, mu13 = 20, 100, 0.25
a13 = (P13 - mu13 * m13 * g) / m13
q(13, "Force acceleration", 3,
  "A 20 kg crate is pulled across a level floor by a 100 N horizontal force. The coefficient of kinetic friction is 0.25. The crate's acceleration is most nearly:",
  (a13, f"a = (P − μmg)/m = (100 − 0.25·196.2)/20 = {a13:.2f} m/s²."),
  [((P13 - mu13 * m13) / m13, "This multiplies μ by the mass (20 kg) instead of the weight (196.2 N)."),
   (P13 / m13, "This leaves out friction."),
   ((P13 + mu13 * m13 * g) / m13, "This adds the friction force; friction opposes the motion.")],
  f"""\\[N = mg = 20(9.81) = 196.2\\ \\text{{N}}, \\qquad F_f = \\mu_k N = 0.25(196.2) = 49.05\\ \\text{{N}}\\]

\\[\\Sigma F_x = ma:\\quad 100 - 49.05 = 20a \\quad\\Rightarrow\\quad a = {a13:.2f}\\ \\text{{m/s}}^2\\]""",
  unit="m/s²", fmt=lambda x: f"{x:.2f}")

# 14. Block on a table pulled by a hanging mass
mb, mh = 12, 8
a14 = mh * g / (mb + mh)
T14 = mb * a14
FIGURES["dyn-table-pulley.svg"] = svg(420, 260,
    rect(40, 110, 280, 16, STEEL), line(60, 126, 60, 240), line(300, 126, 300, 240), ground(30, 380, 240),
    rect(120, 70, 80, 40, STEEL), text(160, 95, "12 kg"),
    line(200, 90, 324, 90), circle(332, 102, 14, "#fff"), circle(332, 102, 2, "#111"),
    line(346, 102, 346, 170), rect(322, 170, 48, 40, STEEL), text(346, 195, "8 kg"),
    text(160, 60, "frictionless", cls="s"))
q(14, "Force acceleration", 4,
  "A 12 kg block on a frictionless table is connected by a light cord over a frictionless pulley to a hanging 8 kg mass, as shown. The tension in the cord is most nearly:",
  (T14, f"a = 8g/20 = {a14:.2f} m/s²; T = 12a = {T14:.1f} N."),
  [(mh * a14, "This multiplies the acceleration by the hanging mass; the cord accelerates the 12 kg block, so T = 12a (or T = 8g − 8a)."),
   (mh * g, "This is the hanging mass's weight; if the cord tension equaled the weight, the mass wouldn't accelerate."),
   (mb * g, "This is the weight of the block on the table.")],
  f"""Both masses have the same acceleration. Write \\(\\Sigma F = ma\\) for each:

* Block: \\(T = 12a\\)
* Hanging mass: \\(8(9.81) - T = 8a\\)

Adding: \\(78.48 = 20a\\), so \\(a = {a14:.3f}\\) m/s², and

\\[T = 12({a14:.3f}) = {T14:.1f}\\ \\text{{N}}\\]

The tension is less than the hanging weight (78.5 N), which is why the mass accelerates downward.""",
  unit="N", figure="dyn-table-pulley.svg", fmt=lambda x: f"{x:.1f}")

# 15. Block sliding down a rough incline
th15, mu15 = 30, 0.2
st, ct = math.sin(math.radians(th15)), math.cos(math.radians(th15))
a15 = g * (st - mu15 * ct)
x0, y0, L = 50, 220, 330
ang = math.radians(th15)
x1, y1 = x0 + L * math.cos(ang), y0 - L * math.sin(ang)
ux, uy = math.cos(ang), -math.sin(ang)
nx, ny = -math.sin(ang), -math.cos(ang)
mx, my = x0 + 0.5 * L * ux, y0 + 0.5 * L * uy
bw, bh = 64, 40
corners = [(mx, my), (mx + bw * ux, my + bw * uy), (mx + bw * ux + bh * nx, my + bw * uy + bh * ny), (mx + bh * nx, my + bh * ny)]
FIGURES["dyn-incline.svg"] = svg(420, 260,
    poly([(x0, y0), (x1, y0), (x1, y1)], "#fff"), hatch(x0, y0, x1 - x0, 8),
    poly(corners, STEEL),
    arrow(mx - 10 * ux + bh * 1.4 * nx, my - 10 * uy + bh * 1.4 * ny, mx - 70 * ux + bh * 1.4 * nx, my - 70 * uy + bh * 1.4 * ny, 1.6),
    text(mx - 80 * ux + bh * 1.4 * nx, my - 80 * uy + bh * 1.4 * ny - 4, "a = ?", "end"),
    text(x0 + 62, y0 - 8, "30°", "start"), text(x1 - 50, y0 - 30, "μk = 0.2", "end"))
q(15, "Force acceleration", 4,
  "A block slides down a 30° incline, as shown. The coefficient of kinetic friction is 0.2. The block's acceleration down the incline is most nearly:",
  (a15, f"a = g(sin 30° − μk cos 30°) = 9.81(0.5 − 0.173) = {a15:.2f} m/s²."),
  [(g * (st - mu15 * st), "This uses sin θ in the friction term; the normal force is mg cos θ."),
   (g * st, "This leaves out friction."),
   (g * (st + mu15 * ct), "This adds friction; for a block sliding down, friction acts up the slope.")],
  f"""Along the slope (down positive): gravity component \\(mg\\sin\\theta\\), friction \\(\\mu_k mg\\cos\\theta\\) up the slope.

\\[ma = mg\\sin 30^\\circ - \\mu_k mg\\cos 30^\\circ \\quad\\Rightarrow\\quad a = 9.81(0.5 - 0.2 \\times 0.866) = {a15:.2f}\\ \\text{{m/s}}^2\\]

The mass cancels, so it isn't needed.""",
  unit="m/s²", figure="dyn-incline.svg", fmt=lambda x: f"{x:.2f}")

# 16. Elevator scale reading
m16, a16 = 70, 2
q(16, "Force acceleration", 3,
  "A 70 kg person stands on a scale in an elevator that is accelerating downward at 2 m/s². The scale reads most nearly:",
  (m16 * (g - a16), "N = m(g − a) = 70(9.81 − 2) = 547 N."),
  [(m16 * a16, "This is ma alone; the scale must still support most of the weight."),
   (m16 * g, "This is the person's weight, the reading when the elevator isn't accelerating."),
   (m16 * (g + a16), "This is the reading for an upward acceleration.")],
  f"""Take up as positive; the acceleration is \\(-2\\) m/s².

\\[N - mg = m(-2) \\quad\\Rightarrow\\quad N = 70(9.81 - 2) = {m16 * (g - a16):.0f}\\ \\text{{N}}\\]

Accelerating downward, the person feels lighter. In free fall (\\(a = g\\)) the scale would read zero.""",
  unit="N")

# 17. Maximum speed on a flat curve
mu17, r17 = 0.6, 50
v17 = math.sqrt(mu17 * g * r17)
q(17, "Force acceleration", 4,
  "A car rounds an unbanked curve of 50 m radius. The coefficient of static friction between the tires and the road is 0.6. The maximum speed without skidding is most nearly:",
  (v17, f"μmg = mv²/r, v = √(μgr) = √(0.6·9.81·50) = {v17:.1f} m/s."),
  [(math.sqrt(mu17 * r17), "This leaves g out of √(μgr)."),
   (math.sqrt(g * r17), "This leaves μ out of √(μgr)."),
   (v17 * 3.6, "This is the speed in km/h, labeled as m/s.")],
  f"""Friction supplies the centripetal force. At the limit:

\\[\\mu_s mg = \\frac{{mv^2}}{{r}} \\quad\\Rightarrow\\quad v = \\sqrt{{\\mu_s g r}} = \\sqrt{{0.6(9.81)(50)}} = {v17:.1f}\\ \\text{{m/s}}\\ ({v17 * 3.6:.0f}\\ \\text{{km/h}})\\]

The mass cancels. On a banked curve, the normal force also contributes to the centripetal force.""",
  unit="m/s", fmt=lambda x: f"{x:.3g}")

# 18. Rope pulling on a disk pulley
m18, r18, F18 = 20, 0.25, 40
I18 = 0.5 * m18 * r18 ** 2
al18 = F18 * r18 / I18
cx, cy, R = 180, 110, 60
FIGURES["dyn-disk-rope.svg"] = svg(380, 230,
    circle(cx, cy, R, STEEL), circle(cx, cy, 4, "#fff"),
    line(cx, cy - 4, cx, cy - 78), hatch(cx - 50, cy - 86, 100, 8), line(cx - 50, cy - 78, cx + 50, cy - 78),
    line(cx + R, cy, cx + R, cy + 70), arrow(cx + R, cy + 70, cx + R, cy + 108, 1.8), text(cx + R + 10, cy + 100, "40 N", "start"),
    line(cx, cy, cx - R * 0.7, cy + R * 0.7, "thin"), text(cx - 4, cy + 34, "0.25 m", "start", "s"),
    text(cx, cy + R + 22, "solid disk, 20 kg", cls="s"))
q(18, "Force acceleration", 5,
  "A rope wrapped around a 20 kg solid disk of radius 0.25 m, free to turn on a frictionless axle, is pulled with a constant 40 N force, as shown. The disk's angular acceleration is most nearly:",
  (al18, f"ΣM = Iα: 40(0.25) = ½(20)(0.25)²α, α = 10/0.625 = {al18:.0f} rad/s²."),
  [(F18 / m18, "This is F/m, a linear acceleration, not an angular one."),
   (F18 * r18 / (m18 * r18 ** 2), "This uses I = mr², the value for a thin ring; a solid disk has I = ½mr²."),
   (F18 / I18, "This divides the force by I, leaving out the 0.25 m moment arm.")],
  f"""Fixed-axis rotation: \\(\\Sigma M_O = I_O\\alpha\\).

\\[I = \\tfrac12 mr^2 = \\tfrac12(20)(0.25)^2 = 0.625\\ \\text{{kg-m}}^2, \\qquad M = 40(0.25) = 10\\ \\text{{N-m}}\\]

\\[\\alpha = \\frac{{10}}{{0.625}} = {al18:.0f}\\ \\text{{rad/s}}^2\\]

The rope's acceleration is \\(r\\alpha = 4\\) m/s².""",
  unit="rad/s²", figure="dyn-disk-rope.svg", fmt=lambda x: f"{x:.1f}")

# 19. Energy: slide down a ramp into a spring
m19, h19, k19 = 4, 5, 2000
E19 = m19 * g * h19
x19 = math.sqrt(2 * E19 / k19)
FIGURES["dyn-ramp-spring.svg"] = svg(440, 230,
    f'<path d="M 40 50 Q 80 190 180 190 L 330 190" class="o" style="fill:none"/>', hatch(160, 190, 260, 8),
    line(40, 190, 160, 190, "thin"), hatch(40, 190, 120, 8),
    rect(32, 28, 26, 20, STEEL), text(66, 42, "4 kg", "start"),
    vdim(22, 48, 190, "5 m", side="left"),
    f'<path d="M 300 178 l 8 -10 l 8 20 l 8 -20 l 8 20 l 8 -20 l 8 20 l 8 -10" class="o" style="fill:none"/>',
    line(300, 168, 300, 188), rect(356, 150, 14, 40, STEEL), hatch(370, 150, 12, 40),
    text(320, 140, "k = 2,000 N/m"), text(220, 182, "frictionless", cls="s"), left=30)
q(19, "Force acceleration", 5,
  "A 4 kg block starts from rest 5 m above the bottom of a frictionless ramp, slides down, and runs into a spring with k = 2,000 N/m, as shown. The maximum compression of the spring is most nearly:",
  (x19, f"mgh = ½kx²: 4(9.81)(5) = 196.2 J = ½(2,000)x², x = {x19:.3f} m."),
  [(m19 * g / k19, "This is mg/k, the static deflection under the block's weight."),
   (E19 / k19, "This sets mgh = kx, which isn't an energy balance."),
   (math.sqrt(E19 / k19), "This leaves out the ½ in the spring energy ½kx².")],
  f"""No friction, so mechanical energy is conserved from the start to maximum compression (both at rest):

\\[mgh = \\tfrac12 k x^2 \\quad\\Rightarrow\\quad x = \\sqrt{{\\frac{{2mgh}}{{k}}}} = \\sqrt{{\\frac{{2(196.2)}}{{2{{,}}000}}}} = {x19:.3f}\\ \\text{{m}}\\]

Energy methods skip the acceleration entirely, which makes them the fastest route on the exam when speed or distance is asked.""",
  unit="m", figure="dyn-ramp-spring.svg", fmt=lambda x: f"{x:.3g}")

# 20. Impact with a coefficient of restitution
m1, u1, m2, e = 2, 6, 3, 0.5
v1p = (m1 * u1 - m2 * e * u1) / (m1 + m2)
v2p = v1p + e * u1
q(20, "Force acceleration", 6,
  "A 2 kg ball moving at 6 m/s strikes a stationary 3 kg ball head-on. The coefficient of restitution is 0.5. The speed of the 3 kg ball just after impact is most nearly:",
  (v2p, f"Momentum: 2v₁′ + 3v₂′ = 12; restitution: v₂′ − v₁′ = 0.5(6) = 3. So v₁′ = {v1p:.1f} m/s and v₂′ = {v2p:.1f} m/s."),
  [(v1p, "This is the 2 kg ball's speed after impact."),
   (m1 * u1 / (m1 + m2), "This is the common speed for a perfectly plastic impact (e = 0)."),
   (m1 * u1 / m2, "This assumes the 2 kg ball stops dead, which conserves momentum but ignores the coefficient of restitution.")],
  f"""Two equations, two unknowns:

* **Momentum:** \\(2(6) + 0 = 2v_1' + 3v_2'\\)
* **Restitution:** \\(e = \\frac{{v_2' - v_1'}}{{u_1 - u_2}} \\Rightarrow v_2' - v_1' = 0.5(6) = 3\\)

Substituting \\(v_2' = v_1' + 3\\): \\(12 = 5v_1' + 9\\), so \\(v_1' = {v1p:.1f}\\) m/s and

\\[v_2' = {v2p:.1f}\\ \\text{{m/s}}\\]

Limits: e = 0 gives a common speed of 2.4 m/s; e = 1 (elastic) gives \\(v_2' = 4.8\\) m/s.""",
  unit="m/s", fmt=lambda x: f"{x:.1f}")


def tidy_math(t):
    r"""Inside \( \) and \[ \], write thousands commas as {,} so KaTeX adds no space after them,
    and units such as kg·m² as kg-m² (KaTeX has no middle dot in \text)."""
    fix = lambda m: re.sub(r"(\d),(?=\d{3})", r"\1{,}", m.group(0)).replace("·", "-")
    return re.sub(r"\\\[.+?\\\]|\\\(.+?\\\)", fix, t, flags=re.S)


def main():
    QUESTIONS.sort(key=lambda e: e["id"])
    assert len(QUESTIONS) == 20, len(QUESTIONS)
    for e in QUESTIONS:
        e["explanation"] = tidy_math(e["explanation"])
    letters = Counter(next(c["label"] for c in e["choices"] if c["correct"]) for e in QUESTIONS)
    print(dict(sorted(letters.items())))
    assert all(letters[x] == 5 for x in "ABCD"), letters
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
        print(f'{e["id"]}  {e["skill"][:22]:22}  d={e["difficulty_score"]}  {right["label"]}: {right["text"][:20]}  |  ' +
              "  ".join(c["text"][:16] for c in e["choices"]))


if __name__ == "__main__":
    main()
