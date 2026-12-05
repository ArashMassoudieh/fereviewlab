"""Diagrams for Transportation Engineering lesson parts 3-4 (content/lessons/13-3, 13-4).

    python question_bank/sources/build_tran_lesson_figures_b.py
"""

from pathlib import Path

from svg import arrow, hdim, line, poly, rect, svg, text

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "tran"
FIGURES = {}
BLUE = "#2f6db5"
RED = "#b5452f"
GREEN = "#7cc47f"
YELLOW = "#f2d14b"
REDF = "#e58a80"


def colored(d, color, width=2.0, dash=""):
    extra = f';stroke-dasharray:{dash}' if dash else ""
    return f'<path d="{d}" style="fill:none;stroke:{color};stroke-width:{width}{extra}"/>'


def axes(x0, y0, w, h, xlabel, ylabel):
    return [arrow(x0, y0, x0 + w, y0), arrow(x0, y0, x0, y0 - h),
            text(x0 + w, y0 + 34, xlabel, "end", "s"), text(x0 - 6, y0 - h + 4, ylabel, "end", "s")]


# ---------------------------------------------------------------------
# Greenshields: speed-density and flow-density
# ---------------------------------------------------------------------
parts = []
x0, y0 = 70, 250
parts += axes(x0, y0, 220, 190, "density k", "v")
parts += [colored(f"M {x0} {y0 - 160} L {x0 + 180} {y0}", BLUE),
          text(x0 - 6, y0 - 156, "vf", "end", "s"), text(x0 + 180, y0 + 16, "kj", cls="s"),
          line(x0 + 90, y0, x0 + 90, y0 - 80, "dash"), line(x0, y0 - 80, x0 + 90, y0 - 80, "dash"),
          text(x0 + 90, y0 + 16, "kj/2", cls="s"), text(x0 - 6, y0 - 76, "vf/2", "end", "s"),
          text(x0 + 104, y0 - 116, "v = vf(1 − k/kj)", "start", "s"),
          text(x0 + 100, 30, "Speed–density")]
x1 = 370
parts += axes(x1, y0, 220, 190, "density k", "q")
parts += [colored(f"M {x1} {y0} Q {x1 + 90} {y0 - 320} {x1 + 180} {y0}", BLUE),
          line(x1 + 90, y0, x1 + 90, y0 - 160, "dash"), line(x1, y0 - 160, x1 + 90, y0 - 160, "dash"),
          text(x1 - 6, y0 - 156, "qmax", "end", "s"), text(x1 + 90, y0 + 16, "kj/2", cls="s"),
          text(x1 + 180, y0 + 16, "kj", cls="s"),
          text(x1 + 98, y0 - 168, "qmax = vf kj/4", "start", "s"),
          text(x1 + 100, 30, "Flow–density")]
FIGURES["les-flow-greenshields.svg"] = svg(620, 295, *parts)

# ---------------------------------------------------------------------
# D/D/1 queue: cumulative arrivals and departures
# ---------------------------------------------------------------------
X0, Y0 = 80, 270
X = lambda t: X0 + t * 340       # hours
Y = lambda n: Y0 - n * 0.12      # vehicles
arr = f"M {X(0)} {Y(0)} L {X(1.25)} {Y(1875)}"
dep = f"M {X(0)} {Y(0)} L {X(0.5)} {Y(500)} L {X(1.0)} {Y(1500)}"
parts = [poly([(X(0), Y(0)), (X(1.0), Y(1500)), (X(0.5), Y(500))], "#dfe8f4", "thin"),
         arrow(X0, Y0, X(1.35), Y0), arrow(X0, Y0, X0, Y(2000)),
         colored(arr, BLUE), colored(dep, RED, 2.0, "7 4"),
         line(X(0.5), Y(500), X(0.5), Y(750), "thin"),
         text(X(0.5) - 6, Y(930), "max queue 250 veh", "end", "s"), line(X(0.5) - 4, Y(905), X(0.5), Y(680), "thin"),
         text(X(0.78), Y(1170) - 10, "arrivals, 1,500 veh/h", "end", "s"),
         text(X(0.27), Y(270) + 22, "departures 1,000 veh/h", "start", "s"),
         text(X(0.78), Y(1040) + 20, "2,000 veh/h", "start", "s"),
         text(X(1.32), Y(560), "shaded area = total delay", "end", "s"),
         line(X(0.5), Y0, X(0.5), Y0 + 5, "thin"), line(X(1.0), Y0, X(1.0), Y0 + 5, "thin"),
         text(X(0.5), Y0 + 18, "0.5", cls="s"), text(X(1.0), Y0 + 18, "1.0", cls="s"), text(X0, Y0 + 18, "0", cls="s"),
         text(X(1.35), Y0 + 36, "time (h)", "end", "s"),
         text(X0 - 8, Y(1980), "vehicles", "end", "s"),
         text(X0 - 8, Y(1500) + 4, "1,500", "end", "s"), line(X0 - 5, Y(1500), X0, Y(1500), "thin"),
         text(X0 - 8, Y(500) + 4, "500", "end", "s"), line(X0 - 5, Y(500), X0, Y(500), "thin")]
FIGURES["les-flow-queue.svg"] = svg(560, 310, *parts)

# ---------------------------------------------------------------------
# Two-phase signal timing bar diagram
# ---------------------------------------------------------------------
L0, sc = 150, 8.0                     # left edge, px per second
T = lambda s: L0 + s * sc
phase1 = [(0, 21, GREEN, "G = 21"), (21, 24.5, YELLOW, ""), (24.5, 26, REDF, ""), (26, 50, REDF, "red")]
phase2 = [(0, 26, REDF, "red"), (26, 45, GREEN, "G = 19"), (45, 48.5, YELLOW, ""), (48.5, 50, REDF, "")]
parts = []
for row, (label, bars) in enumerate([("Phase 1 (N–S)", phase1), ("Phase 2 (E–W)", phase2)]):
    y = 50 + row * 60
    parts.append(text(L0 - 10, y + 23, label, "end", "s"))
    for a, b, color, lab in bars:
        parts.append(rect(T(a), y, (b - a) * sc, 34, color, "thin"))
        if lab:
            parts.append(text((T(a) + T(b)) / 2, y + 22, lab, cls="s"))
parts += [text(T(22.75), 40, "Y", cls="s"), text(T(25.25), 40, "AR", cls="s"),
          text(T(46.75), 162, "Y", cls="s"), text(T(49.25), 162, "AR", cls="s")]
for s in range(0, 51, 10):
    parts += [line(T(s), 210, T(s), 215, "thin"), text(T(s), 230, str(s), cls="s")]
parts += [line(T(0), 210, T(50), 210, "thin"), text(T(50) + 8, 234, "s", "start", "s"),
          hdim(262, T(0), T(50), "cycle length C = 50 s", below=False)]
FIGURES["les-sig-timing.svg"] = svg(600, 275, *parts)

# ---------------------------------------------------------------------
# Effective green: discharge rate during a green
# ---------------------------------------------------------------------
X0, Y0 = 70, 230
X = lambda t: X0 + t * 12
Ys = Y0 - 150
curve = (f"M {X(0)} {Y0} C {X(1.5)} {Y0} {X(2)} {Ys} {X(4)} {Ys} L {X(30)} {Ys} "
         f"C {X(32)} {Ys} {X(33)} {Y0} {X(34)} {Y0}")
parts = [rect(X(2), Ys, 30 * 12 - 12, Y0 - Ys, "#e6f2e6", "thin"),
         arrow(X0, Y0, X(38), Y0), arrow(X0, Y0, X0, Y0 - 190),
         colored(curve, BLUE),
         text(X0 - 6, Ys + 4, "s", "end", "i"), line(X0 - 4, Ys, X0, Ys, "thin"),
         text(X(16), Ys + 50, "effective green g", cls="s"), text(X(16), Ys + 68, "(area = s × g)", cls="s"),
         text(X(18), Ys - 10, "discharge at saturation flow s", cls="s"),
         hdim(Y0 + 22, X(0), X(30), "G", below=True), hdim(Y0 + 22, X(30), X(34), "", below=True),
         text(X(32), Y0 + 40, "Y", cls="s"),
         line(X(0), Y0, X(0), Y0 + 26, "thin"), line(X(30), Y0, X(30), Y0 + 26, "thin"),
         line(X(34), Y0, X(34), Y0 + 26, "thin"),
         text(X(2) + 6, Y0 - 16, "l₁", "start", "s"), text(X(32) - 4, Y0 - 16, "l₂", "end", "s"),
         text(X(38), Y0 - 8, "time", "end", "s"), text(X0 - 6, Y0 - 182, "flow", "end", "s"),
         text(X(19), 292, "g = G + Y − tL, with lost time tL = l₁ + l₂", cls="s")]
FIGURES["les-sig-greens.svg"] = svg(560, 305, *parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
