"""Diagrams for Structural Engineering lesson parts 5-6 (content/lessons/11-5, 11-6).

    python question_bank/sources/build_str_lesson_figures_c.py
"""

from pathlib import Path

from svg import STEEL, arrow, hdim, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "str"
FIGURES = {}


def circle(cx, cy, r, color="#fff", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def sub(s):
    return f"<tspan baseline-shift='sub' font-size='10'>{s}</tspan>"


# ---------------------------------------------------------------------
# Part 5: steel
# ---------------------------------------------------------------------

# 1. Bolted tension plate: gross section and net section through the holes.
x0, y0, w, h = 90, 60, 320, 140
FIGURES["les-steel-net.svg"] = svg(540, 280,
    rect(x0, y0, w, h, STEEL),
    circle(250, 100, 10), circle(250, 160, 10), circle(330, 100, 10), circle(330, 160, 10),
    line(250, y0 - 14, 250, y0 + h + 14, "dash"), line(150, y0 - 14, 150, y0 + h + 14, "dash"),
    text(150, y0 - 20, "gross section, A" + sub("g")), text(250, y0 + h + 30, "net section, A" + sub("n") + " (through the holes)"),
    arrow(x0, y0 + h / 2, x0 - 60, y0 + h / 2, 1.8), arrow(x0 + w, y0 + h / 2, x0 + w + 60, y0 + h / 2, 1.8),
    text(x0 - 40, y0 + h / 2 - 10, "P", "middle", "i"), text(x0 + w + 40, y0 + h / 2 - 10, "P", "middle", "i"),
    text(300, y0 - 20, "hole diameter = d + 1/8 in", "start", "s"),
    vdim(x0 + w + 90, y0, y0 + h, "b", "right", ext=x0 + w))

# 2. Nominal moment strength against unbraced length.
ox, oy = 70, 230
Lp, Lr, Lend = 150, 300, 470
Mp_y, Mr_y = 70, 135
curve = f"M {ox} {Mp_y} L {Lp} {Mp_y} L {Lr} {Mr_y} C {Lr + 60} {Mr_y + 32} {Lr + 120} {Mr_y + 52} {Lend} {Mr_y + 62}"
FIGURES["les-steel-ltb.svg"] = svg(540, 290,
    arrow(ox, oy, ox, 30, 1.2), arrow(ox, oy, 510, oy, 1.2),
    text(ox + 8, 34, "M" + sub("n"), "start"), text(510, oy + 22, "L" + sub("b"), "end"),
    path(curve),
    line(Lp, Mp_y, Lp, oy, "dash"), line(Lr, Mr_y, Lr, oy, "dash"),
    line(ox, Mr_y, Lr, Mr_y, "dash"),
    text(Lp, oy + 20, "L" + sub("p")), text(Lr, oy + 20, "L" + sub("r")),
    text(ox - 6, Mp_y + 5, "M" + sub("p"), "end"), text(ox - 6, Mr_y + 5, "0.7F" + sub("y") + "S" + sub("x"), "end", "s"),
    text((ox + Lp) / 2, Mp_y - 12, "plastic", cls="s"),
    text((Lp + Lr) / 2 + 20, Mp_y + 22, "inelastic LTB", cls="s"),
    text((Lr + Lend) / 2 + 10, Mr_y + 30, "elastic LTB", cls="s"),
    left=60)

# 3. Fillet weld: leg size and effective throat.
FIGURES["les-steel-weld.svg"] = svg(420, 250,
    rect(60, 170, 300, 26, STEEL), rect(150, 40, 26, 130, STEEL),
    poly([(176, 170), (176, 100), (246, 170)], "#bdbdbd"),
    line(176, 170, 211, 135, "thin"),
    hdim(214, 176, 246, "w", below=True),
    vdim(120, 100, 170, "w", "left"),
    line(124, 100, 172, 100, "dim"),
    text(222, 128, "throat = 0.707w", "start", "s"),
    text(268, 160, "fillet weld", "start", "s"))

# ---------------------------------------------------------------------
# Part 6: reinforced concrete
# ---------------------------------------------------------------------

# 4. Beam section, strain diagram and Whitney stress block.
bx, by, bw, bh = 50, 40, 110, 200
d_y = by + 170
c_px = 71
a_px = 42
sx = 250
wx = 390
FIGURES["les-conc-beam.svg"] = svg(620, 300,
    rect(bx, by, bw, bh, STEEL),
    circle(bx + 25, d_y, 7, "#333"), circle(bx + bw / 2, d_y, 7, "#333"), circle(bx + bw - 25, d_y, 7, "#333"),
    hdim(by - 12, bx, bx + bw, "b"),
    vdim(bx - 18, by, d_y, "d", "left"),
    text(bx + bw / 2, by + bh + 22, "A" + sub("s") + " (tension steel)", cls="s"),
    # strain diagram
    line(sx, by, sx, d_y), line(sx, by, sx + 50, by), line(sx + 50, by, sx - 70, d_y), line(sx - 70, d_y, sx, d_y),
    line(sx - 12, by + c_px, sx + 12, by + c_px, "dash"),
    text(sx + 54, by + 5, "0.003", "start", "s"), text(sx - 74, d_y + 5, "ε" + sub("t"), "end"),
    vdim(sx + 26, by, by + c_px, "c", "right"),
    text(sx - 10, by + bh + 22, "strain", cls="s"),
    # Whitney stress block
    line(wx, by, wx, d_y), rect(wx, by, 60, a_px, "#d9d9d9"),
    text(wx + 30, by - 8, "0.85f′" + sub("c"), "middle", "s"),
    vdim(wx - 16, by, by + a_px, "a = β" + sub("1") + "c", "left"),
    arrow(wx + 120, by + a_px / 2, wx + 72, by + a_px / 2, 1.6), text(wx + 124, by + a_px / 2 + 22, "C", "start"),
    arrow(wx + 20, d_y, wx + 90, d_y, 1.6), text(wx + 96, d_y + 5, "T = A" + sub("s") + "f" + sub("y"), "start"),
    vdim(wx + 140, by + a_px / 2, d_y, "d − a/2", "right"),
    text(wx + 30, by + bh + 22, "stress", cls="s"),
    left=10)

# 5. Tied column section.
cx, cy, s = 80, 40, 180
bars = [(cx + 28, cy + 28), (cx + s / 2, cy + 28), (cx + s - 28, cy + 28),
        (cx + 28, cy + s / 2), (cx + s - 28, cy + s / 2),
        (cx + 28, cy + s - 28), (cx + s / 2, cy + s - 28), (cx + s - 28, cy + s - 28)]
FIGURES["les-conc-column.svg"] = svg(420, 270,
    rect(cx, cy, s, s, STEEL),
    rect(cx + 18, cy + 18, s - 36, s - 36, "none", "thin"),
    poly([(cx + s / 2, cy + 18), (cx + s - 18, cy + s / 2), (cx + s / 2, cy + s - 18), (cx + 18, cy + s / 2)], "none", "thin"),
    *[circle(x, y, 7, "#333") for x, y in bars],
    hdim(cy + s + 22, cx, cx + s, "h", below=True),
    vdim(cx - 16, cy, cy + s, "h", "left"),
    text(cx + s + 16, cy + 40, "8 longitudinal bars", "start", "s"),
    text(cx + s + 16, cy + 58, "(A" + sub("st") + ", 1–8% of A" + sub("g") + ")", "start", "s"),
    text(cx + s + 16, cy + 100, "ties (perimeter", "start", "s"),
    text(cx + s + 16, cy + 118, "and diamond)", "start", "s"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
