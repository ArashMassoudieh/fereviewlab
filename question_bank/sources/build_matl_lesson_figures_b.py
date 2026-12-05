"""Diagrams for Materials lesson parts 3-4 (content/lessons/07-3, 07-4).

    python question_bank/sources/build_matl_lesson_figures_b.py
"""

from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "matl"
FIGURES = {}


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def dot(x, y, r=3.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111"/>'


def axes(x0, y0, w, h, xlabel, ylabel):
    return "\n".join([
        arrow(x0, y0, x0 + w, y0, 1.3), arrow(x0, y0, x0, y0 - h, 1.3),
        text(x0 + w, y0 + 34, xlabel, "end"),
        f'<text x="{x0 - 40}" y="{y0 - h / 2}" text-anchor="middle" transform="rotate(-90 {x0 - 40} {y0 - h / 2})">{ylabel}</text>',
    ])


# ---------------------------------------------------------------------
# Part 3: metals and wood
# ---------------------------------------------------------------------

# 1. Engineering stress-strain curve for a ductile steel (strain axis not to scale).
x0, y0 = 70, 250
slope = 3.25  # px of stress per px of strain in the elastic range
curve = "M70,250 L106,133 Q114,110 135,104 C200,80 270,58 310,56 C350,58 380,80 405,112"
off = 12  # the 0.2% offset on the strain axis
ux, uy = 340, 60  # unloading point
ux0 = ux - (y0 - uy) / slope
FIGURES["les-metal-stress-strain.svg"] = svg(500, 340,
    axes(x0, y0, 400, 225, "strain ε", "stress σ"),
    path(curve),
    line(x0 + off, y0, x0 + off + 46, y0 - 46 * slope, "dash"),
    dot(106, 133), line(108, 136, 147, 146, "thin"), text(150, 150, "proportional limit", "start", "s"),
    dot(118, 107), line(121, 109, 147, 116, "thin"), text(150, 120, "yield, σ<tspan baseline-shift='sub' font-size='10'>y</tspan> (0.2% offset)", "start", "s"),
    dot(310, 56), text(310, 44, "ultimate, S<tspan baseline-shift='sub' font-size='10'>u</tspan>"),
    dot(405, 112), text(412, 116, "fracture", "start", "s"),
    line(ux, uy, ux0, y0, "dash"),
    arrow(ux - 8, uy + 26, ux - 15, uy + 49, 1.1),
    text(ux - 2, uy + 92, "unload parallel", "start", "s"), text(ux - 2, uy + 106, "to the elastic line", "start", "s"),
    text(x0 + off, y0 + 16, "0.002", "middle", "s"),
    text(86, 196, "E", "end", "i"),
    hdim(y0 + 36, x0, ux0, "permanent set", below=True),
    hdim(y0 + 36, ux0, ux, "elastic", below=True),
    left=10)

# 2. S-N curves: steel levels off at the endurance limit; aluminum keeps falling.
x0, y0, w = 80, 230, 380
def nx(logn):
    return x0 + (logn - 3) / 5 * w
steel = [(3, 50), (4, 85), (5, 120), (6, 150)]
pts = " ".join(f"{nx(n):.1f},{y}" for n, y in steel)
al = [(3, 62), (4, 100), (5, 133), (6, 160), (7, 183), (8, 200)]
apts = " ".join(f"{nx(n):.1f},{y}" for n, y in al)
parts = [axes(x0, y0, w + 20, 200, "cycles to failure, N (log scale)", "stress amplitude S"),
         f'<polyline points="{pts}" class="o"/>', line(nx(6), 150, nx(8), 150),
         f'<polyline points="{apts}" class="dash"/>',
         text(nx(7), 142, "steel: endurance limit S<tspan baseline-shift='sub' font-size='10'>e</tspan>", "middle", "s"),
         text(nx(4.5), 205, "aluminum (dashed): no endurance limit", "middle", "s"),
         line(nx(6), 150, nx(6), y0, "thin"),
         text(nx(4.1), 66, "steel", "start", "s")]
for n in range(3, 9):
    parts += [line(nx(n), y0, nx(n), y0 + 5, "thin"), text(nx(n), y0 + 20, f"10<tspan dy='-6' font-size='10'>{n}</tspan>", "middle", "s")]
FIGURES["les-metal-sn.svg"] = svg(500, 285, *parts)

# 3. Wood: shrinkage happens only below the fiber saturation point.
x0, y0 = 80, 220
def mx(mc):
    return x0 + mc * 6
FIGURES["les-wood-shrink.svg"] = svg(500, 280,
    axes(x0, y0, 400, 180, "moisture content, % (oven-dry basis)", "shrinkage from green"),
    line(mx(0), 60, mx(30), y0), line(mx(30), y0 - 1, mx(62), y0 - 1),
    line(mx(30), y0, mx(30), 70, "dash"), text(mx(30), 62, "fiber saturation point ≈ 28–30%"),
    text(mx(1), 168, "bound water leaves:", "start", "s"), text(mx(1), 183, "wood shrinks and", "start", "s"),
    text(mx(1), 198, "gains strength", "start", "s"),
    text(mx(46), 200, "free water leaves:", "middle", "s"), text(mx(46), 214, "no change", "middle", "s"),
    *[t for mc in (0, 10, 20, 30, 40, 50, 60) for t in (line(mx(mc), y0, mx(mc), y0 + 5, "thin"), text(mx(mc), y0 + 20, str(mc), "middle", "s"))],
    text(x0 - 6, 64, "max", "end", "s"))

# ---------------------------------------------------------------------
# Part 4: test methods
# ---------------------------------------------------------------------

# 4. Split-cylinder (Brazilian) test, end view and side view.
cx, cy, r = 170, 150, 70
FIGURES["les-test-split.svg"] = svg(560, 300,
    rect(cx - 90, cy - r - 18, 180, 10, STEEL), rect(cx - 90, cy + r + 8, 180, 10, STEEL),
    rect(cx - 8, cy - r - 8, 16, 8, "#fff"), rect(cx - 8, cy + r, 16, 8, "#fff"),
    circle(cx, cy, r, "#f4f4f4"),
    line(cx, cy - r, cx, cy + r, "dash"),
    arrow(cx, cy - r - 58, cx, cy - r - 20, 1.8), text(cx + 8, cy - r - 44, "P", "start", "i"),
    arrow(cx, cy + r + 58, cx, cy + r + 20, 1.8), text(cx + 8, cy + r + 52, "P", "start", "i"),
    hdim(cy, cx - r, cx + r, ""), text(cx - 24, cy - 8, "D", "middle", "i"),
    line(cx - r - 6, cy + 40, cx - 3, cy + 30, "thin"), text(cx - r - 10, cy + 38, "splits on", "end", "s"), text(cx - r - 10, cy + 52, "this plane", "end", "s"),
    line(cx + 9, cy - r - 4, cx + 98, cy - r + 16, "thin"), text(cx + 100, cy - r + 20, "bearing strip", "start", "s"),
    rect(380, cy - r, 150, 2 * r, "#f4f4f4"), line(380, cy, 530, cy, "dash"),
    hdim(cy + r + 24, 380, 530, "L", below=True), text(455, cy - r - 12, "side view"),
    text(cx, 290, "end view"))

# 5. Third-point flexure test of a plain concrete beam (ASTM C78).
x1, x2, by = 60, 420, 120
third = (x2 - x1) / 3
FIGURES["les-test-flexure.svg"] = svg(560, 285,
    rect(x1 - 20, by, x2 - x1 + 40, 40, "#f4f4f4"),
    poly([(x1, by + 40), (x1 - 10, by + 58), (x1 + 10, by + 58)], "#fff"),
    poly([(x2, by + 40), (x2 - 10, by + 58), (x2 + 10, by + 58)], "#fff"),
    hatch(x1 - 16, by + 58, 32, 6), hatch(x2 - 16, by + 58, 32, 6),
    arrow(x1 + third, by - 50, x1 + third, by - 2, 1.8), arrow(x1 + 2 * third, by - 50, x1 + 2 * third, by - 2, 1.8),
    text(x1 + third, by - 56, "P/2"), text(x1 + 2 * third, by - 56, "P/2"),
    hdim(by + 86, x1, x1 + third, "L/3", below=True), hdim(by + 86, x1 + third, x1 + 2 * third, "L/3", below=True),
    hdim(by + 86, x1 + 2 * third, x2, "L/3", below=True),
    hdim(by + 128, x1, x2, "span L", below=True),
    text((x1 + x2) / 2, by + 26, "constant moment, no shear", "middle", "s"),
    rect(480, by - 20, 40, 60, "#f4f4f4"), hdim(by - 30, 480, 520, "b"), vdim(530, by - 20, by + 40, "d"),
    text(500, by + 64, "section"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, body in FIGURES.items():
        (OUT / name).write_text(body, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
