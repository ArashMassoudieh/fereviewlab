"""Diagrams for Transportation Engineering lesson parts 5-6 (content/lessons/13-5, 13-6).

    python question_bank/sources/build_tran_lesson_figures_c.py
"""

from pathlib import Path

from svg import arrow, fill, hatch, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "tran"
FIGURES = {}
AC = "#5b5b5b"
BASE = "#d8cfbd"
SUB = "#e8e0cc"
SOIL = "#efe6d2"
PCC = "#d9d9d9"
BOX = "#eef3f9"


def box(x, y, w, h, label, sub="", color=BOX):
    parts = [rect(x, y, w, h, color)]
    if sub:
        parts += [text(x + w / 2, y + h / 2 - 3, label), text(x + w / 2, y + h / 2 + 14, sub, cls="s")]
    else:
        parts.append(text(x + w / 2, y + h / 2 + 5, label))
    return "\n".join(parts)


# ---------------------------------------------------------------------
# Flexible and rigid pavement sections
# ---------------------------------------------------------------------
x0, w0 = 60, 230
fx = [
    fill(x0, 40, w0, 30, AC), fill(x0, 70, w0, 50, BASE), fill(x0, 120, w0, 60, SUB), fill(x0, 180, w0, 50, SOIL),
    rect(x0, 40, w0, 190), line(x0, 70, x0 + w0, 70), line(x0, 120, x0 + w0, 120), line(x0, 180, x0 + w0, 180),
    '<text x="175" y="60" text-anchor="middle" style="fill:#fff">asphalt surface: a₁, D₁</text>',
    text(175, 100, "granular base: a₂, D₂, m₂"), text(175, 155, "subbase: a₃, D₃, m₃"),
    text(175, 210, "subgrade: resilient modulus"),
    text(x0, 26, "Flexible", "start"),
]
x1 = 400
rx = [
    fill(x1, 40, w0, 45, PCC), fill(x1, 85, w0, 35, BASE), fill(x1, 120, w0, 110, SOIL),
    rect(x1, 40, w0, 190), line(x1, 85, x1 + w0, 85), line(x1, 120, x1 + w0, 120),
    line(x1 + 150, 40, x1 + 150, 85, "dash"),
    text(x1 + 75, 67, "PCC slab, D"), text(x1 + 190, 67, "joint", cls="s"),
    text(x1 + 115, 107, "base", cls="s"), text(x1 + 115, 180, "subgrade: modulus of reaction k"),
    text(x1, 26, "Rigid", "start"),
]
# load spread: narrow, deep cone in the flexible section; wide, shallow in the rigid one
spread = [
    arrow(175, 4, 175, 38), arrow(x1 + 75, 4, x1 + 75, 38),
]
FIGURES["les-pave-sections.svg"] = svg(680, 250, *fx, *rx, *spread)

# ---------------------------------------------------------------------
# Layer-by-layer structural number design
# ---------------------------------------------------------------------
x0, w0 = 40, 260
layers = [
    fill(x0, 30, w0, 34, AC), fill(x0, 64, w0, 50, BASE), fill(x0, 114, w0, 60, SUB), fill(x0, 174, w0, 40, SOIL),
    rect(x0, 30, w0, 184), line(x0, 64, x0 + w0, 64), line(x0, 114, x0 + w0, 114), line(x0, 174, x0 + w0, 174),
    '<text x="170" y="52" text-anchor="middle" style="fill:#fff">surface a₁D₁</text>',
    text(170, 94, "base a₂D₂m₂"), text(170, 149, "subbase a₃D₃m₃"), text(170, 199, "subgrade"),
]
right = 320
# three brackets at different offsets so they do not overlap
brackets = [
    vdim(right, 30, 64, ""), vdim(right + 16, 30, 114, ""), vdim(right + 32, 30, 174, ""),
    line(right, 64, right + 48, 64, "thin"), line(right + 16, 114, right + 48, 114, "thin"), line(right + 32, 174, right + 48, 174, "thin"),
    text(right + 56, 68, "SN₁ ≥ SN required on the base modulus", "start", "s"),
    text(right + 56, 118, "SN₁ + SN₂ ≥ SN required on the subbase modulus", "start", "s"),
    text(right + 56, 178, "SN₁ + SN₂ + SN₃ ≥ SN required on the subgrade modulus", "start", "s"),
]
FIGURES["les-pave-layers.svg"] = svg(720, 230, *layers, *brackets)

# ---------------------------------------------------------------------
# Four-step model
# ---------------------------------------------------------------------
bw, bh, bx = 230, 50, 210
steps = [("Trip generation", "how many trips: P and A by zone"),
         ("Trip distribution", "where: gravity model, Tᵢⱼ"),
         ("Mode choice", "how: logit shares by mode"),
         ("Traffic assignment", "which route: link volumes")]
parts = [box(bx, 20, bw, 44, "Land use and socioeconomic data", color="#f5f5f5")]
y = 90
for name, sub in steps:
    parts.append(arrow(bx + bw / 2, y - 26, bx + bw / 2, y - 2))
    parts.append(box(bx, y, bw, bh, name, sub))
    y += bh + 26
parts.append(arrow(bx + bw / 2, y - 26, bx + bw / 2, y - 2))
parts.append(box(bx, y, bw, 44, "Forecast volumes and travel times", color="#f5f5f5"))
# feedback loop of congested travel times
yt = y - bh - 26 + bh / 2   # middle of assignment box
yd = 90 + bh + 26 + bh / 2  # middle of distribution box
parts.append(path(f"M{bx + bw},{yt} L{bx + bw + 50},{yt} L{bx + bw + 50},{yd} L{bx + bw + 4},{yd}", "thin"))
parts.append(arrow(bx + bw + 14, yd, bx + bw + 2, yd, 1))
parts.append(text(bx + bw + 58, (yt + yd) / 2, "feedback:", "start", "s"))
parts.append(text(bx + bw + 58, (yt + yd) / 2 + 15, "congested times", "start", "s"))
FIGURES["les-plan-fourstep.svg"] = svg(640, y + 60, *parts)

# ---------------------------------------------------------------------
# Gravity model: one production zone, three attraction zones
# ---------------------------------------------------------------------
c = '<circle cx="{}" cy="{}" r="34" class="o" style="fill:{}"/>'
parts = [c.format(110, 150, "#eef3f9"), text(110, 146, "Zone 1"), text(110, 164, "P = 2,400", cls="s")]
dest = [(470, 50, "Zone 2", "A = 800", "F = 30"), (500, 150, "Zone 3", "A = 1,200", "F = 15"),
        (470, 250, "Zone 4", "A = 600", "F = 45")]
for x, y, name, a, f in dest:
    parts += [c.format(x, y, "#f6efe0"), text(x, y - 4, name), text(x, y + 14, a, cls="s")]
    # arrow from the edge of zone 1 to the edge of the destination
    import math
    dx, dy = x - 110, y - 150
    d = math.hypot(dx, dy)
    sx, sy = 110 + 36 * dx / d, 150 + 36 * dy / d
    ex, ey = x - 38 * dx / d, y - 38 * dy / d
    parts.append(arrow(round(sx, 1), round(sy, 1), round(ex, 1), round(ey, 1)))
    parts.append(text(round((sx + ex) / 2, 1), round((sy + ey) / 2 - 8, 1), f, cls="s"))
FIGURES["les-plan-gravity.svg"] = svg(580, 300, *parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
