"""Diagrams for Geotechnical Engineering lesson parts 5-6 (content/lessons/12-5, 12-6).

    python question_bank/sources/build_geo_lesson_figures_c.py
"""

from pathlib import Path

from svg import STEEL, WATER, arrow, fill, hatch, hdim, line, path, poly, rect, surface, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "geo"
FIGURES = {}
SOIL = "#efe6d2"
GRAVEL = "#d9d4c7"


def circle(cx, cy, r, color="#fff", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def sub(s):
    return f"<tspan baseline-shift='sub' font-size='10'>{s}</tspan>"


# ---------------------------------------------------------------------
# Part 5: retaining structures and stabilization
# ---------------------------------------------------------------------

# 1. Wall with a surcharge and a water table, and its pressure diagrams.
top, wt, base = 50, 130, 250          # 10 px per ft: 20 ft wall, water table 8 ft down
s = 0.18                              # px per psf for the earth pressure diagram
e0, e1, e2 = 77, 359, 590             # Ka*sigma'_v at top, water table and base (psf)
ex = 330                              # reference line of the effective diagram
wx = 500                              # reference line of the water diagram
FIGURES["les-wall-pressure.svg"] = svg(650, 300,
    fill(60, top, 180, base - top, SOIL), fill(60, wt, 180, base - wt, "#dfe7ef"),
    rect(40, top - 6, 20, base - top + 6, STEEL),
    line(60, wt, 240, wt, "dash"), surface(205, wt),
    hatch(30, base, 220, 8), line(30, base, 250, base),
    *[arrow(x, top - 26, x, top - 2, 1.1) for x in range(70, 241, 20)],
    line(68, top - 26, 240, top - 26, "thin"),
    text(150, top - 32, "q = 250 psf"),
    text(150, 95, "γ = 115 pcf", cls="s"), text(150, 195, "γ" + sub("sat") + " = 125 pcf", cls="s"),
    vdim(262, top, wt, "8 ft"), vdim(262, wt, base, "12 ft"),
    # effective earth pressure
    line(ex, top, ex, base),
    poly([(ex, top), (ex + e0 * s, top), (ex + e1 * s, wt), (ex + e2 * s, base), (ex, base)], "#f2e2b0"),
    line(ex, wt, ex + e1 * s, wt, "dash"), line(ex + e0 * s, top, ex + e0 * s, base, "thin"),
    text(ex + e0 * s + 4, top - 6, "77", "start", "s"), text(ex + e1 * s + 4, wt + 4, "359", "start", "s"),
    text(ex + e2 * s + 4, base + 4, "590 psf", "start", "s"),
    text(ex + 40, base + 30, "effective earth pressure", cls="s"), text(ex + 40, base + 44, "K" + sub("a") + "σ′" + sub("v"), cls="s"),
    # water pressure
    line(wx, wt, wx, base),
    poly([(wx, wt), (wx, base), (wx + 749 * 0.12, base)], WATER),
    text(wx + 749 * 0.12 + 4, base + 4, "749 psf", "start", "s"),
    text(wx + 40, base + 30, "water pressure", cls="s"), text(wx + 40, base + 44, "γ" + sub("w") + "z" + sub("w") + " (no K)", cls="s"),
    text((ex + e2 * s + wx) / 2 + 8, 200, "+", "middle"))

# 2. Cantilever retaining wall with its forces and base pressure (15 px per ft).
k = 15
x_toe, y_bot = 100, 300
B, tb, toe, ts, H = 10, 1.5, 2.5, 1.5, 16
x_stem, x_heel, x_end = x_toe + toe * k, x_toe + (toe + ts) * k, x_toe + B * k
y_btop, y_top = y_bot - tb * k, y_bot - H * k
FIGURES["les-wall-cantilever.svg"] = svg(500, 390,
    fill(x_heel, y_top, 150, y_btop - y_top, SOIL), fill(x_end, y_top, 60, y_bot - y_top, SOIL),
    fill(40, y_bot - 38, x_stem - 40, 38 - tb * k, SOIL),
    rect(x_toe, y_btop, B * k, tb * k, STEEL), rect(x_stem, y_top, ts * k, y_btop - y_top, STEEL),
    line(x_end, y_top - 10, x_end, y_bot, "dash"), text(x_end + 4, y_top - 14, "plane for P" + sub("a"), "start", "s"),
    line(x_heel, y_top, 420, y_top, "thin"),
    # weights
    arrow(x_stem + ts * k / 2, y_top + 40, x_stem + ts * k / 2, y_top + 90, 1.8), text(x_stem - 4, y_top + 70, "W" + sub("1"), "end"),
    arrow(x_toe + B * k / 2, y_btop - 2, x_toe + B * k / 2, y_bot - 4, 1.8),
    text(x_toe + B * k / 2 + 8, y_btop + 16, "W" + sub("2"), "start", "s"),
    arrow((x_heel + x_end) / 2, y_top + 60, (x_heel + x_end) / 2, y_top + 120, 1.8),
    text((x_heel + x_end) / 2 + 6, y_top + 100, "W" + sub("3") + " (soil)", "start", "s"),
    # active force at H/3
    arrow(x_end + 60, y_bot - H * k / 3, x_end + 6, y_bot - H * k / 3, 1.8),
    text(x_end + 64, y_bot - H * k / 3 + 5, "P" + sub("a"), "start"),
    vdim(445, y_bot - H * k / 3, y_bot, "H/3", ext=x_end + 62),
    # toe and base pressure
    circle(x_toe, y_bot, 3.5, "#111"), text(x_toe - 6, y_bot - 6, "toe", "end", "s"),
    poly([(x_toe, y_bot), (x_end, y_bot), (x_end, y_bot + 15), (x_toe, y_bot + 40)], "#f2e2b0"),
    *[arrow(x, y_bot + 15 + 25 * (x_end - x) / (B * k), x, y_bot + 3, 1.0) for x in range(x_toe + 15, x_end - 5, 25)],
    text(x_toe - 6, y_bot + 40, "q" + sub("max"), "end", "s"), text(x_end + 6, y_bot + 18, "q" + sub("min"), "start", "s"),
    hdim(y_bot + 70, x_toe, x_end, "B", below=True),
    text(x_stem - 50, y_bot - 44, "toe side", "middle", "s"), text(x_heel + 60, y_btop - 8, "heel", "middle", "s"))

# 3. MSE wall: facing panels, geogrid layers, reinforced zone and drain.
y0, y1 = 40, 250
layers = list(range(y0 + 20, y1, 30))
FIGURES["les-stab-mse.svg"] = svg(500, 290,
    fill(90, y0, 230, y1 - y0, SOIL), fill(320, y0, 20, y1 - y0, GRAVEL), fill(340, y0, 120, y1 - y0, "#e6dcc4"),
    *[rect(70, y, 20, 30, STEEL) for y in range(y0, y1, 30)],
    *[line(90, y, 300, y) for y in layers],
    line(300, y0, 300, y1, "dash"), line(320, y0, 320, y1, "thin"), line(340, y0, 340, y1, "thin"),
    circle(330, y1 - 10, 6), hatch(40, y1, 440, 8), line(40, y1, 480, y1),
    line(90, y0, 460, y0, "thin"),
    text(80, y0 - 10, "facing panels", "middle", "s"),
    text(195, y0 - 10, "reinforced fill", "middle", "s"),
    text(195, layers[2] - 6, "geogrid layers", "middle", "s"),
    text(330, y0 - 10, "drain", "middle", "s"),
    text(405, y0 - 10, "retained soil", "middle", "s"),
    text(350, y1 - 6, "pipe", "start", "s"),
    text(300, y1 + 26, "reinforcement length ≈ 0.7H or more", "middle", "s"))

# ---------------------------------------------------------------------
# Part 6: bearing capacity and foundations
# ---------------------------------------------------------------------

# 4. Footing with the general shear failure zones.
gy, fb = 70, 140                       # ground surface and footing base
xl, xr = 200, 280                      # footing edges (B = 80 px)
cx = (xl + xr) / 2
apex = fb + 70
FIGURES["les-fdn-footing.svg"] = svg(480, 280,
    fill(20, gy, 440, 200, SOIL), line(20, gy, 460, gy),
    rect(xl, fb - 20, xr - xl, 20, STEEL), rect(cx - 12, gy - 40, 24, fb - 20 - gy + 40, STEEL),
    arrow(cx, gy - 70, cx, gy - 42, 1.8), text(cx + 8, gy - 54, "Q", "start", "i"),
    poly([(xl, fb), (xr, fb), (cx, apex)], "#f2e2b0"),
    path(f"M {cx} {apex} Q {xr + 30} {apex + 30} {xr + 80} {fb + 10} L {xr + 150} {gy}", "dash"),
    path(f"M {cx} {apex} Q {xl - 30} {apex + 30} {xl - 80} {fb + 10} L {xl - 150} {gy}", "dash"),
    line(xr, fb, xr + 80, fb + 10, "thin"), line(xl, fb, xl - 80, fb + 10, "thin"),
    line(xr, fb, xr, gy, "thin"), line(xl, fb, xl, gy, "thin"),
    text(cx, fb + 30, "I"), text(xr + 34, fb + 34, "II"), text(xl - 34, fb + 34, "II"),
    text(xr + 100, fb - 20, "III"), text(xl - 100, fb - 20, "III"),
    vdim(xl - 18, gy, fb, "D" + sub("f"), side="left"),
    hdim(fb + 120, xl, xr, "B", below=True),
    text(400, gy + 28, "q = γD" + sub("f"), "middle", "s"),
    *[arrow(x, gy + 6, x, fb - 2, 1.0) for x in (xl - 60, xr + 60)])

# 5. The three water table cases.
def case(x0, label, wt_y, note):
    fx0, fx1, fby = x0 + 50, x0 + 110, 100
    parts = [fill(x0, 60, 160, 140, SOIL), line(x0, 60, x0 + 160, 60)]
    parts += [fill(x0, wt_y, 160, 200 - wt_y, "#dfe7ef"), line(x0, wt_y, x0 + 160, wt_y, "dash"), surface(x0 + 140, wt_y)]
    parts += [rect(fx0, fby - 14, fx1 - fx0, 14, STEEL), rect((fx0 + fx1) / 2 - 7, 30, 14, fby - 44, STEEL),
              line(x0, fby + 60, x0 + 160, fby + 60, "thin")]
    parts += [text(x0 + 80, 222, label), text(x0 + 80, 238, note, cls="s")]
    parts += [text(x0 + 4, fby + 56, "B below base", "start", "s")]
    return parts


FIGURES["les-fdn-water.svg"] = svg(560, 250,
    *case(15, "Case 1", 80, "above the base"),
    *case(200, "Case 2", 130, "within B below the base"),
    *case(385, "Case 3", 185, "deeper than B"),
    vdim(270, 100, 130, "d", side="left"))

# 6. Pile with skin friction and end bearing.
px0, px1, ptop, ptip = 160, 190, 50, 270
FIGURES["les-fdn-pile.svg"] = svg(380, 320,
    fill(40, 70, 300, 220, SOIL), line(40, 70, 340, 70),
    rect(px0, ptop, px1 - px0, ptip - ptop, STEEL),
    arrow((px0 + px1) / 2, 10, (px0 + px1) / 2, ptop - 2, 1.8), text((px0 + px1) / 2 + 10, 26, "Q", "start", "i"),
    *[arrow(px0 - 8, y + 18, px0 - 8, y, 1.0) for y in range(90, ptip - 10, 30)],
    *[arrow(px1 + 8, y + 18, px1 + 8, y, 1.0) for y in range(90, ptip - 10, 30)],
    *[arrow(x, ptip + 22, x, ptip + 3, 1.0) for x in (px0 + 6, px0 + 15, px0 + 24)],
    text(px1 + 22, 150, "skin friction", "start", "s"), text(px1 + 22, 166, "Q" + sub("s") + " = Σ f" + sub("s") + " p ΔL", "start", "s"),
    text(px1 + 22, ptip + 18, "end bearing  Q" + sub("p") + " = q" + sub("p") + "A" + sub("p"), "start", "s"),
    text(px0 - 22, 150, "f" + sub("s") + " = αc" + sub("u"), "end", "s"), text(px0 - 22, 166, "or K σ′" + sub("v") + " tan δ", "end", "s"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
