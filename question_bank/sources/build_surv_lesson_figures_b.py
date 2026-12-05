"""Diagrams for Surveying lesson parts 4-5 (content/lessons/09-4, 09-5).

    python question_bank/sources/build_surv_lesson_figures_b.py
"""

from pathlib import Path

from svg import STEEL, arrow, hatch, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "surv"
FIGURES = {}


def dot(x, y, r=3.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111"/>'


def sub(s):
    return f"<tspan baseline-shift='sub' font-size='10'>{s}</tspan>"


# ---------------------------------------------------------------------
# Part 4: coordinate systems
# ---------------------------------------------------------------------

# 1. Inverse between two points on a north/east grid.
ax, ay, bx, by = 120, 250, 300, 108
FIGURES["les-coord-inverse.svg"] = svg(440, 320,
    arrow(60, 290, 60, 30, 1.3), arrow(60, 290, 410, 290, 1.3),
    text(60, 22, "N"), text(420, 294, "E", "start"),
    line(ax, ay, ax, 70, "dash"),
    line(ax, ay, bx, ay, "thin"), line(bx, ay, bx, by, "thin"),
    line(ax, ay, bx, by),
    dot(ax, ay), dot(bx, by),
    text(ax - 8, ay + 18, "A (N" + sub("A") + ", E" + sub("A") + ")", "start", "s"),
    text(bx + 8, by - 6, "B (N" + sub("B") + ", E" + sub("B") + ")", "start", "s"),
    text((ax + bx) / 2, ay + 18, "ΔE = E" + sub("B") + " − E" + sub("A"), "middle", "s"),
    text(bx + 8, (ay + by) / 2 + 4, "ΔN = N" + sub("B") + " − N" + sub("A"), "start", "s"),
    text(232, 192, "L", "start", "i"),
    path(f"M {ax} {ay - 60} A 60 60 0 0 1 {ax + 60 * 0.785} {ay - 60 * 0.62}", "thin"),
    text(ax - 8, ay - 44, "bearing or", "end", "s"), text(ax - 8, ay - 30, "azimuth", "end", "s"),
    text(ax - 6, 80, "north", "end", "s"))

# 2. Ellipsoid, geoid and terrain heights.
FIGURES["les-coord-heights.svg"] = svg(480, 290,
    path("M 20 90 C 120 60 200 120 280 80 C 350 46 420 70 460 60"),
    path("M 20 190 C 140 170 300 210 460 176", "dash"),
    path("M 20 230 Q 240 210 460 230"),
    text(462, 56, "terrain", "end", "s"), text(462, 170, "geoid (≈ mean sea level)", "end", "s"),
    text(462, 250, "ellipsoid (GRS 80 / WGS 84)", "end", "s"),
    dot(240, 102),
    vdim(160, 104, 190, "H", side="left"),
    vdim(240, 104, 220, "h", side="right"),
    vdim(320, 194, 218, "N", side="right"),
    line(150, 104, 250, 104, "thin"), line(150, 190, 330, 190, "thin"), line(230, 220, 330, 220, "thin"),
    text(240, 278, "H = h − N   (here N is drawn positive; in the conterminous U.S. N is negative)", cls="s"))

# 3. Ground, ellipsoid (sea level) and grid distances.
FIGURES["les-coord-grid.svg"] = svg(540, 280,
    line(80, 70, 400, 70), text(410, 74, "ground distance", "start", "s"),
    path("M 60 150 Q 240 120 420 150", "dash"), text(426, 154, "ellipsoid", "start", "s"),
    line(40, 190, 440, 190), text(300, 210, "grid (projection plane)", "start", "s"),
    line(80, 70, 240, 260, "thin"), line(400, 70, 240, 260, "thin"),
    dot(80, 70), dot(400, 70), dot(240, 260), text(250, 268, "Earth's center", "start", "s"),
    vdim(60, 70, 140, "elev.", side="left"),
    text(240, 36, "grid = ground × elevation factor × scale factor", cls="s"),
    left=20)

# ---------------------------------------------------------------------
# Part 5: leveling
# ---------------------------------------------------------------------

def rod(x, y_ground, h=110):
    return "\n".join([rect(x - 4, y_ground - h, 8, h, "#fff"),
                      *[line(x - 4, y_ground - k, x + 4, y_ground - k, "thin") for k in range(10, h, 10)]])


def level(x, y_ground, hi):
    top = y_ground - hi
    return "\n".join([line(x, y_ground, x - 14, top + 10), line(x, y_ground, x + 14, top + 10), line(x, y_ground, x, top + 10),
                      rect(x - 18, top - 6, 36, 14, STEEL)])


ground = "M 20 230 C 120 230 160 200 240 205 C 330 210 380 255 470 262"
gy_bm, gy_tp = 230, 255
FIGURES["les-level-run.svg"] = svg(500, 300,
    path(ground), hatch(20, 262, 450, 8),
    rod(70, gy_bm), rod(420, gy_tp),
    poly([(62, 236), (78, 236), (70, 230)], "#888"), text(70, 250, "BM", "middle", "s"),
    level(245, 205, 80),
    line(70, 124, 420, 124, "dash"),
    arrow(225, 124, 80, 124, 1.2), arrow(265, 124, 410, 124, 1.2),
    text(150, 116, "backsight (BS, +)", cls="s"), text(340, 116, "foresight (FS, −)", cls="s"),
    vdim(50, 124, gy_bm, "BS", side="left"), vdim(445, 124, gy_tp, "FS", side="right"),
    text(245, 98, "HI = elev + BS", cls="s"),
    text(420, 282, "TP or new point", cls="s"),
    left=20)

# 5. Curvature and refraction.
FIGURES["les-level-curvature.svg"] = svg(480, 260,
    path("M 30 90 Q 250 60 460 150"),
    line(40, 88, 460, 88, "dash"),
    path("M 40 88 Q 260 84 460 120", "thin"),
    dot(40, 88), text(44, 76, "instrument", "start", "s"),
    text(462, 84, "horizontal line", "end", "s"),
    text(460, 168, "level surface", "end", "s"),
    line(400, 113, 380, 182, "thin"), text(380, 196, "refracted line of sight", "middle", "s"),
    vdim(420, 88, 132, "c", side="right"),
    text(240, 226, "c = curvature; refraction bends the sight down, cancelling about 1/7 of c", cls="s"),
    text(240, 248, "combined: h = 0.0206 F² ft (F in 1,000 ft) or 0.0675 K² m (K in km)", cls="s"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
