"""Diagrams for Mathematics and Statistics lesson parts 1-3
(content/lessons/01-1, 01-2, 01-3).

    python question_bank/sources/build_mth_lesson_figures_a.py
"""

import math
from pathlib import Path

from svg import WATER, arrow, fill, hatch, hdim, line, path, poly, surface, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "mth"
FIGURES = {}
SHADE = "#dce8f6"


def polyline(points, cls="o"):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" class="{cls}"/>'


class Plot:
    """Maps math coordinates to SVG pixels and draws axes through the origin."""

    def __init__(self, x0, y0, w, h, xmin, xmax, ymin, ymax):
        self.x0, self.y0, self.w, self.h = x0, y0, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax

    def px(self, x):
        return self.x0 + (x - self.xmin) / (self.xmax - self.xmin) * self.w

    def py(self, y):
        return self.y0 + self.h - (y - self.ymin) / (self.ymax - self.ymin) * self.h

    def pt(self, x, y):
        return self.px(x), self.py(y)

    def axes(self, xticks=(), yticks=(), xlabel="x", ylabel="y"):
        ox, oy = self.px(0), self.py(0)
        parts = [arrow(self.x0 - 6, oy, self.x0 + self.w + 14, oy, 1.1),
                 arrow(ox, self.y0 + self.h + 6, ox, self.y0 - 14, 1.1),
                 text(self.x0 + self.w + 18, oy + 5, xlabel, "start", "i"),
                 text(ox + 8, self.y0 - 10, ylabel, "start", "i")]
        for v in xticks:
            parts += [line(self.px(v), oy - 4, self.px(v), oy + 4, "thin"),
                      text(self.px(v), oy + 18, f"{v:g}".replace("-", "−"), cls="s")]
        for v in yticks:
            parts += [line(ox - 4, self.py(v), ox + 4, self.py(v), "thin"),
                      text(ox - 8, self.py(v) + 4, f"{v:g}".replace("-", "−"), "end", "s")]
        return "\n".join(parts)

    def curve(self, f, a, b, n=120, cls="o"):
        return polyline([self.pt(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], cls)


def dot(x, y, r=3.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#111"/>'


# Oblique triangle for the laws of sines and cosines
A_, B_, C_ = (60, 200), (380, 200), (250, 50)
FIGURES["les-triangle-laws.svg"] = svg(
    440, 240,
    poly([A_, B_, C_], "#f4f7fb", "o"),
    text(48, 212, "A", "end"), text(392, 212, "B", "start"), text(250, 40, "C"),
    text(325, 122, "a", "start", "i"), text(145, 118, "b", "end", "i"),
    path("M90,200 A30,30 0 0,0 84,183", "thin"), path("M352,200 A28,28 0 0,1 362,180", "thin"),
    text(220, 218, "c", cls="i"),
    text(220, 236, "Side a is opposite angle A, and so on.", cls="s"),
)

# Four conic sections with their standard forms
def conic_panel(cx, label1, label2, drawing):
    return "\n".join([drawing, text(cx, 168, label1, cls="s"), text(cx, 186, label2, cls="s")])

FIGURES["les-conics.svg"] = svg(
    640, 200,
    conic_panel(80, "Circle", "(x − h)² + (y − k)² = r²",
                '<circle cx="80" cy="80" r="52" class="o" style="fill:#f4f7fb"/>' + dot(80, 80, 2.5)
                + line(80, 80, 117, 43, "thin") + text(104, 72, "r", "start", "i")),
    conic_panel(240, "Parabola", "(x − h)² = 4p(y − k)",
                polyline([(240 + t, 140 - (t * t) / 26) for t in range(-58, 59, 2)]) + dot(240, 140, 2.5)
                + text(248, 152, "vertex", "start", "s")),
    conic_panel(400, "Ellipse", "(x − h)²/a² + (y − k)²/b² = 1",
                '<ellipse cx="400" cy="80" rx="66" ry="40" class="o" style="fill:#f4f7fb"/>' + dot(400, 80, 2.5)
                + line(400, 80, 466, 80, "thin") + text(433, 74, "a", "middle", "i")
                + line(400, 80, 400, 40, "thin") + text(406, 62, "b", "start", "i")),
    conic_panel(560, "Hyperbola", "(x − h)²/a² − (y − k)²/b² = 1",
                polyline([(560 + 22 * math.cosh(t), 80 + 26 * math.sinh(t)) for t in [i / 20 - 1.4 for i in range(57)]])
                + polyline([(560 - 22 * math.cosh(t), 80 + 26 * math.sinh(t)) for t in [i / 20 - 1.4 for i in range(57)]])
                + line(505, 15, 615, 145, "dash") + line(505, 145, 615, 15, "dash")),
)

# Tangent line to y = x^3 - 2x at x = 2
p = Plot(60, 25, 320, 210, -2.5, 3.2, -6, 16)
FIGURES["les-tangent-line.svg"] = svg(
    450, 270,
    p.axes(xticks=(-2, -1, 1, 2, 3), yticks=(-5, 5, 10, 15)),
    p.curve(lambda x: x ** 3 - 2 * x, -2.2, 2.75),
    p.curve(lambda x: 10 * x - 16, 1.0, 3.1, n=2, cls="dash"),
    dot(*p.pt(2, 4)), text(p.px(2) + 10, p.py(4) + 16, "(2, 4)", "start", "s"),
    text(p.px(2.75) - 6, p.py(2.75 ** 3 - 5.5) - 6, "y = x³ − 2x", "end", "s"),
    text(p.px(3.1) + 6, p.py(15), "tangent:", "start", "s"),
    text(p.px(3.1) + 6, p.py(15) + 16, "y = 10x − 16", "start", "s"),
)

# Rectangular channel of fixed area: minimize the wetted perimeter
FIGURES["les-optimization.svg"] = svg(
    420, 210,
    fill(110, 70, 200, 90, WATER), line(110, 30, 110, 160), line(110, 160, 310, 160), line(310, 160, 310, 30),
    hatch(96, 30, 14, 144), hatch(310, 30, 14, 144), hatch(96, 160, 228, 14),
    line(110, 70, 310, 70, "thin"), surface(260, 70),
    vdim(350, 70, 160, "y", ext=318), hdim(192, 110, 310, "b", below=True),
    text(210, 112, "A = by (fixed)", cls="s"), text(210, 132, "P = b + 2y", cls="s"),
)

# Area between y = 4 - x^2 and y = x + 2
p = Plot(60, 25, 300, 210, -3, 2.5, -2, 5)
xs = [-2 + 3 * i / 60 for i in range(61)]
region = [p.pt(x, 4 - x * x) for x in xs] + [p.pt(x, x + 2) for x in reversed(xs)]
FIGURES["les-area-between.svg"] = svg(
    440, 270,
    poly(region, SHADE, "thin"),
    p.axes(xticks=(-2, -1, 1, 2)),
    p.curve(lambda x: 4 - x * x, -2.45, 2.3),
    p.curve(lambda x: x + 2, -3, 2.4, n=2),
    dot(*p.pt(-2, 0)), dot(*p.pt(1, 3)),
    text(p.px(-2) - 8, p.py(0) - 8, "(−2, 0)", "end", "s"), text(p.px(1) + 10, p.py(3) - 6, "(1, 3)", "start", "s"),
    text(p.px(2.05), p.py(-1.1), "y = 4 − x²", "end", "s"),
    text(p.px(2.4) + 4, p.py(4.4) + 4, "y = x + 2", "start", "s"),
)

# River cross-section for the trapezoidal and Simpson's rules
depths = [0, 1.8, 2.6, 3.1, 2.4, 1.2, 0]
x0, y0, dx, sy = 50, 50, 55, 40
bed = [(x0 + i * dx, y0 + d * sy) for i, d in enumerate(depths)]
FIGURES["les-simpson.svg"] = svg(
    440, 230,
    poly([(x0, y0)] + bed + [(x0 + 6 * dx, y0)], WATER, "thin"),
    polyline(bed), line(x0 - 20, y0, x0 + 6 * dx + 20, y0, "thin"), surface(x0 + 3.5 * dx, y0),
    *[line(x, y0, x, y, "dash") for x, y in bed[1:-1]],
    *[text(x + 4, (y0 + y) / 2 + 5, f"{d}", "start", "s") for (x, y), d in zip(bed[1:-1], depths[1:-1])],
    *[text(x0 + i * dx, y0 - 10, str(i * 5), cls="s") for i in range(7)],
    text(x0 + 3 * dx, 20, "Station (m)", cls="s"),
    text(x0 + 3 * dx, 210, "Depths in meters, measured every 5 m across the river", cls="s"),
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
