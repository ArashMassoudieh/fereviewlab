"""Diagrams for Water Resources lesson parts 4-6 (content/lessons/10-4..10-6).

    python question_bank/sources/build_wre_lesson_figures_b.py
"""

import math
from pathlib import Path

from svg import STEEL, WATER, arrow, fill, hatch, hdim, line, path, poly, rect, surface, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "wre"
FIGURES = {}
SAND = "#efe3c4"
CLAY = "#d9cbb0"
SHADE = "#cfe0f2"


def sub(main, low):
    """Text with a subscript, e.g. sub("D", "c")."""
    return f'{main}<tspan dy="4" font-size="10">{low}</tspan><tspan dy="-4"> </tspan>'


# ---------------------------------------------------------------------------
# Culvert in outlet control: headwater, barrel, tailwater (profile view)
# ---------------------------------------------------------------------------
x_in, x_out = 170, 430
y_in, y_out = 170, 185          # barrel invert at inlet and outlet (slopes down)
d = 40                           # barrel height
FIGURES["les-culvert.svg"] = svg(
    600, 270,
    # embankment
    poly([(120, 230), (x_in, y_in - d - 30), (x_out, y_out - d - 30), (480, 240), (480, 250), (120, 250)], CLAY, "thin"),
    # headwater pool and tailwater channel
    poly([(20, 90), (x_in, 90), (x_in, y_in), (20, y_in)], WATER, "thin"),
    poly([(x_out, 155), (580, 155), (580, y_out + 4), (x_out, y_out + 4)], WATER, "thin"),
    # barrel (flowing full)
    poly([(x_in, y_in - d), (x_out, y_out - d), (x_out, y_out), (x_in, y_in)], WATER, "o"),
    line(20, y_in, x_in, y_in), line(x_out, y_out + 4, 580, y_out + 4),
    hatch(20, y_in, x_in - 20, 12), hatch(x_out, y_out + 4, 150, 12),
    surface(70, 90), surface(530, 155),
    arrow(230, y_in - d / 2 + 2, 330, y_out - d / 2 - 2), text(280, y_in - d / 2 - 12, "Q", cls="i"),
    vdim(45, 90, y_in, "HW", side="right"),
    vdim(555, 155, y_out + 4, "TW", side="left"),
    text(x_in - 20, y_in + 34, "Inlet (entrance loss " + sub("K", "e") + ")", "end", "s"),
    text(x_out, y_out + 34, "Outlet", cls="s"),
    hdim(60, x_in, x_out, "Barrel length L, slope S"),
    line(x_in, 65, x_in, 75, "dim"), line(x_out, 65, x_out, 75, "dim"),
    text(300, 262, "Outlet control: the barrel flows full; headwater depends on losses and tailwater.", cls="s"),
)

# ---------------------------------------------------------------------------
# Detention pond: inflow and outflow hydrographs, storage between them
# ---------------------------------------------------------------------------
ox, oy, W, H = 70, 230, 440, 190    # axes origin and size
def pt(t, q):                       # t in min (0-120), q in m3/s (0-12)
    return ox + t / 120 * W, oy - q / 12 * H
inflow = [pt(0, 0), pt(30, 10), pt(90, 0)]
# outflow: rises slowly, peaks where it crosses the falling limb of the inflow
t_x = 30 + 60 * (1 - 4 / 10)        # inflow falls to 4 at t = 66 min
outflow_pts = [pt(0, 0)] + [pt(t, 4 * math.sin(math.pi / 2 * t / t_x) ** 1.4) for t in range(4, int(t_x) + 1, 4)]
outflow_pts += [pt(t_x, 4)] + [pt(t, 4 * math.exp(-(t - t_x) / 22)) for t in range(int(t_x) + 4, 121, 4)]
storage = [pt(0, 0), pt(30, 10)] + [pt(t, 10 * (90 - t) / 60) for t in range(34, int(t_x), 4)] + [pt(t_x, 4)]
storage += [p for p in reversed(outflow_pts) if p[0] <= pt(t_x, 0)[0]]
FIGURES["les-detention-hydrograph.svg"] = svg(
    560, 280,
    poly(storage, SHADE, "fillonly"),
    line(ox, oy, ox + W + 10, oy), line(ox, oy, ox, oy - H - 10),
    path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in inflow), "o"),
    path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in outflow_pts), "dash"),
    text(ox + W / 2, oy + 36, "Time", cls="s"),
    f'<text x="{ox - 40}" y="{oy - H / 2}" text-anchor="middle" transform="rotate(-90 {ox - 40} {oy - H / 2})" class="s">Flow rate Q</text>',
    text(pt(30, 10)[0], pt(30, 10)[1] - 8, "Inflow peak Qᵢ", cls="s"),
    text(pt(t_x, 4)[0] + 30, pt(t_x, 4)[1] - 10, "Outflow peak Qₒ", "start", "s"),
    line(pt(t_x, 4)[0] + 4, pt(t_x, 4)[1] - 2, pt(t_x, 4)[0] + 28, pt(t_x, 4)[1] - 12, "thin"),
    text(pt(44, 5)[0], pt(44, 5)[1] + 6, "Storage", cls="s"),
    text(pt(95, 0)[0], oy - 50, "— Inflow", "start", "s"), text(pt(95, 0)[0], oy - 32, "- - Outflow", "start", "s"),
    text(pt(90, 0)[0], oy + 16, sub("t", "b"), cls="s"),
    line(pt(90, 0)[0], oy, pt(90, 0)[0], oy + 4, "thin"),
    left=10,
)

# ---------------------------------------------------------------------------
# Wells: confined and unconfined aquifers (Thiem)
# ---------------------------------------------------------------------------
def well_figure(confined):
    gx, top, base = 30, 100, 260              # ground x start, ground surface y, aquifer base y
    wx = 120                                  # well x
    r1x, r2x = 260, 500                       # observation wells
    H0 = 118                                  # static head (y)
    drop = 28 if confined else 62             # drawdown at the well (px)
    def head(x):                              # drawdown curve, log-shaped
        r = max(x - wx, 6)
        return H0 + drop * math.log(560 / r) / math.log(560 / 6)
    curve = [(x, head(x)) for x in range(wx + 6, 581, 6)]
    parts = []
    if confined:
        c_top, a_top = 150, 178
        parts += [fill(gx, top + 2, 560, c_top - top - 2, "#fff"), fill(gx, c_top, 560, a_top - c_top, CLAY),
                  hatch(gx, c_top, 560, a_top - c_top), fill(gx, a_top, 560, base - a_top, SAND),
                  line(gx, c_top, 590, c_top, "thin"), line(gx, a_top, 590, a_top),
                  text(140, c_top + 19, "Confining layer", "start", "s"),
                  text(140, base - 10, "Confined aquifer", "start", "s"),
                  vdim(575, a_top, base, "b", side="right"),
                  path("M" + " L".join(f"{x:.0f},{y:.1f}" for x, y in curve), "dash"),
                  line(wx, H0, 590, H0, "thin"), text(380, H0 - 6, "Original piezometric surface", cls="s"),
                  text(330, H0 + 25, "Cone of depression", "start", "s")]
    else:
        water = [(wx + 6, head(wx + 6))] + curve + [(590, head(590)), (590, base), (wx + 6, base)]
        parts += [fill(gx, top + 2, 560, base - top - 2, SAND), poly(water, WATER, "thin"),
                  line(wx, H0, 590, H0, "dash"), text(380, H0 - 6, "Original water table", cls="s"),
                  text(140, base - 10, "Unconfined aquifer", "start", "s"),
                  text(330, H0 + 40, "Cone of depression", "start", "s")]
    parts += [line(gx, top, 590, top), hatch(gx, base, 560, 12), line(gx, base, 590, base),
              rect(wx - 8, top - 20, 16, base - top + 20, "#fff"), arrow(wx, top - 4, wx, top - 34),
              text(wx + 14, top - 24, "Q", "start", "i")]
    for rx, lab in ((r1x, "1"), (r2x, "2")):
        parts += [rect(rx - 4, top - 10, 8, base - top + 10, "#fff"), line(rx - 4, head(rx), rx + 4, head(rx), "thin"),
                  vdim(rx + 18, head(rx), base, sub("h", lab), side="right")]
    parts += [hdim(48, wx, r1x, sub("r", "1")), hdim(24, wx, r2x, sub("r", "2"))]
    return svg(620, 290, *parts)


FIGURES["les-confined-well.svg"] = well_figure(True)
FIGURES["les-unconfined-well.svg"] = well_figure(False)

# ---------------------------------------------------------------------------
# Flow net under a concrete dam on a permeable layer
# ---------------------------------------------------------------------------
cx, ground, half, depth = 300, 120, 70, 120     # dam center x, ground y, half-width of base, layer depth
parts = [fill(20, ground, 560, depth, SAND), hatch(20, ground + depth, 560, 12), line(20, ground + depth, 580, ground + depth),
         line(20, ground, 580, ground),
         poly([(cx - half, ground), (cx - half + 20, 40), (cx + half - 30, 40), (cx + half, ground)], STEEL),
         poly([(20, 60), (cx - half + 15, 60), (cx - half, ground), (20, ground)], WATER, "thin"), surface(80, 60),
         poly([(cx + half - 7.5, 100), (580, 100), (580, ground), (cx + half, ground)], WATER, "thin"), surface(520, 100),
         vdim(40, 60, 100, "", side="left"), line(40, 100, 140, 100, "dash"), text(32, 86, "H", "end", "i")]
# flow lines: half-ellipses (confocal about the dam base), equipotentials: hyperbola-like rays
a0 = half
for k in range(1, 5):
    rx = a0 + k * 48
    ry = min(k * (depth - 6) / 4, depth - 3)
    parts.append(path(f"M{cx - rx},{ground} A{rx},{ry} 0 0,0 {cx + rx},{ground}", "thin"))
for j in range(1, 12):
    ang = math.pi * j / 12
    x_in = cx - a0 * math.cos(ang)
    pts = []
    for s in range(0, 5):
        rx = a0 + s * 48
        ry = min(s * (depth - 6) / 4, depth - 3) if s else 0
        px, py = cx - rx * math.cos(ang), ground + ry * math.sin(ang)
        if py <= ground + depth - 2:
            pts.append((px, py))
    parts.append(path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), "dash"))
parts += [text(300, ground + depth + 30, "Solid: flow lines, bounding " + sub("N", "f") + " flow channels", cls="s"),
          text(300, ground + depth + 46, "Dashed: equipotential lines, dividing the head loss into " + sub("N", "d") + " drops", cls="s"),
          text(cx, 80, "Dam", cls="s")]
FIGURES["les-flow-net.svg"] = svg(600, 300, *parts)

# ---------------------------------------------------------------------------
# Dissolved oxygen sag curve below a wastewater outfall
# ---------------------------------------------------------------------------
ox, oy, W, H = 70, 220, 460, 170
kd, kr, L0, D0, sat = 0.30, 0.70, 10.0, 1.5, 9.1
def do(t):
    D = kd * L0 / (kr - kd) * (math.exp(-kd * t) - math.exp(-kr * t)) + D0 * math.exp(-kr * t)
    return sat - D
def p(t, c):  # t in days 0-8, c in mg/L 4-10
    return ox + t / 8 * W, oy - (c - 4) / 6 * H
tc = 1 / (kr - kd) * math.log(kr / kd * (1 - D0 * (kr - kd) / (kd * L0)))
curve = [p(t / 10, do(t / 10)) for t in range(0, 81)]
xc, yc = p(tc, do(tc))
xs, ys = p(0, sat)
FIGURES["les-do-sag.svg"] = svg(
    580, 270,
    line(ox, oy, ox + W + 10, oy), line(ox, oy, ox, oy - H - 10),
    line(ox, ys, ox + W, ys, "dash"), text(ox + W, ys - 8, "DO saturation", "end", "s"),
    path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in curve), "o"),
    vdim(xc, ys, yc, sub("D", "c"), side="right"),
    vdim(ox + 16, ys, p(0, do(0))[1], sub("D", "0"), side="right"),
    line(xc, yc, xc, oy, "dash"), text(xc, oy + 16, sub("t", "c") + " (critical point)", cls="s"),
    text(xc + 4, yc + 18, "Minimum DO", "start", "s"),
    text(ox + W / 2 + 30, oy + 36, "Time (or distance) downstream of the outfall", cls="s"),
    f'<text x="{ox - 22}" y="{oy - H / 2}" text-anchor="middle" transform="rotate(-90 {ox - 22} {oy - H / 2})" class="s">Dissolved oxygen</text>',
    text(ox, oy + 16, "Outfall", cls="s"),
    left=10,
)

# ---------------------------------------------------------------------------
# Conventional surface-water treatment train
# ---------------------------------------------------------------------------
steps = ["Rapid mix", "Flocculation", "Sedimentation", "Filtration", "Disinfection"]
notes = ["coagulant added", "G ≈ 20–80 s⁻¹", "v₀ = Q/A", "≈ 5–15 m/h", "CT credit"]
parts, x = [], 90
parts += [text(40, 90, "Raw", cls="s"), text(40, 106, "water", cls="s"), arrow(58, 96, x - 4, 96)]
for i, (s, n) in enumerate(zip(steps, notes)):
    parts += [rect(x, 70, 92, 52, WATER if i in (2, 3) else "#fff"), text(x + 46, 101, s, cls="s"),
              text(x + 46, 142, n, cls="s")]
    if i < len(steps) - 1:
        parts.append(arrow(x + 92, 96, x + 112, 96))
    x += 112
parts += [arrow(x - 20, 96, x + 10, 96), text(x + 30, 90, "To", cls="s"), text(x + 30, 106, "users", cls="s"),
          text(355, 40, "Conventional surface-water treatment", cls="")]
FIGURES["les-treatment-train.svg"] = svg(720, 165, *parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures: {', '.join(FIGURES)}")


if __name__ == "__main__":
    main()
