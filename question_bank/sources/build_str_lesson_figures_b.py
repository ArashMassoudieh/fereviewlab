"""Figures for Structural Engineering lessons, parts 3 and 4 (static/figures/str/les-defl-*,
les-col-*, les-ind-*).

    python question_bank/sources/build_str_lesson_figures_b.py
"""

from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, path, poly, rect, svg, text, vdim

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "static" / "figures" / "str"
FIGURES = {}


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def pin(x, y):
    return "\n".join([poly([(x, y), (x - 11, y + 18), (x + 11, y + 18)], "#fff"), circle(x, y, 3, "#fff"),
                      line(x - 18, y + 18, x + 18, y + 18), hatch(x - 18, y + 18, 36, 7)])


def roller(x, y):
    return "\n".join([poly([(x, y), (x - 11, y + 14), (x + 11, y + 14)], "#fff"),
                      circle(x - 6, y + 18, 4, "#fff"), circle(x + 6, y + 18, 4, "#fff"),
                      line(x - 18, y + 22, x + 18, y + 22), hatch(x - 18, y + 22, 36, 7)])


def wall(x, y1, y2):
    """Fixed support: a vertical wall on the left of x."""
    return "\n".join([hatch(x - 12, y1, 12, y2 - y1), line(x, y1, x, y2)])


def ground(x1, x2, y):
    """Fixed base: hatched ground under y."""
    return "\n".join([hatch(x1, y, x2 - x1, 8), line(x1, y, x2, y)])


def joint(x, y):
    return circle(x, y, 4, "#fff")


def dist_load(x1, x2, y, h, n=10):
    parts = [line(x1, y - h, x2, y - h, "thin")]
    for k in range(n + 1):
        x = x1 + (x2 - x1) * k / n
        parts.append(arrow(x, y - h, x, y - 1, 1.1))
    return "\n".join(parts)


# ---------------------------------------------------------------------
# Truss: real loads and the unit load
# ---------------------------------------------------------------------

def truss(ox, oy, s, load_label, labels):
    ax, ay = ox, oy
    bx, by = ox + 4 * s, oy - 3 * s
    cx, cy = ox + 8 * s, oy
    return "\n".join([
        line(ax, ay, bx, by), line(bx, by, cx, cy), line(ax, ay, cx, cy),
        joint(ax, ay), joint(bx, by), joint(cx, cy),
        pin(ax, ay + 4), roller(cx, cy + 4),
        arrow(bx, by - 46, bx, by - 6, 1.8), text(bx + 8, by - 30, load_label, "start"),
        text(ax - 10, ay - 4, "A", "end"), text(bx, by - 52 + 0, ""), text(bx - 10, by + 4, "B", "end"),
        text(cx + 12, cy - 4, "C", "start"),
        text((ax + bx) / 2 - 10, (ay + by) / 2 - 4, labels[0], "end", "s"),
        text((bx + cx) / 2 + 10, (by + cy) / 2 - 4, labels[1], "start", "s"),
        text((ax + cx) / 2, ay + 18 + 22, labels[2], cls="s"),
    ])


s = 22
FIGURES["les-defl-truss.svg"] = svg(720, 240,
    text(176, 22, "(a) Real load: forces N"),
    truss(40, 170, s, "60 kN", ("−50 kN", "−50 kN", "+40 kN")),
    text(544, 22, "(b) Unit load at B: forces n"),
    truss(408, 170, s, "1", ("−0.833", "−0.833", "+0.667")),
    text(176, 232, "AB = BC = 5 m, AC = 8 m", cls="s"), text(544, 232, "same truss, P replaced by 1", cls="s"))

# ---------------------------------------------------------------------
# L-shaped cantilever frame
# ---------------------------------------------------------------------
bx, by, top = 120, 260, 100
tip = bx + 180
FIGURES["les-defl-frame.svg"] = svg(460, 300,
    ground(bx - 40, bx + 40, by),
    rect(bx - 6, top, 12, by - top, STEEL), rect(bx - 6, top, tip - bx + 6, 12, STEEL),
    arrow(tip, top - 50, tip, top - 2, 1.8), text(tip + 8, top - 30, "P = 10 kN", "start"),
    hdim(top - 66, bx, tip, "L = 3 m", ext=top),
    vdim(bx - 40, top, by, "h = 4 m", side="left"),
    text(tip - 60, top + 34, "beam: M = Px", cls="s"), text(bx + 16, (top + by) / 2 + 20, "column: M = PL", "start", "s"),
    text(bx, by + 28, "fixed base", cls="s"), text(tip + 10, top + 20, "tip", "start", "s"), left=30)

# ---------------------------------------------------------------------
# Braced versus unbraced (sway) frame
# ---------------------------------------------------------------------
def frame(ox, sway):
    gy, ty, w = 200, 70, 140
    d = 26 if sway else 0
    parts = [ground(ox - 20, ox + w + 20, gy)]
    # undeformed
    parts += [line(ox, gy, ox, ty, "dash"), line(ox + w, gy, ox + w, ty, "dash"), line(ox, ty, ox + w, ty, "dash")]
    if sway:
        parts += [path(f"M {ox} {gy} C {ox} {gy - 60} {ox + d} {ty + 60} {ox + d} {ty}"),
                  path(f"M {ox + w} {gy} C {ox + w} {gy - 60} {ox + w + d} {ty + 60} {ox + w + d} {ty}"),
                  line(ox + d, ty, ox + w + d, ty), arrow(ox - 50, ty, ox - 6, ty, 1.6),
                  text(ox + w / 2 + d, ty - 12, "top sways Δ, K > 1", cls="s")]
    else:
        parts += [line(ox, gy, ox + w, ty, "thin"), line(ox, ty, ox + w, gy, "thin"),
                  path(f"M {ox} {gy} Q {ox + 16} {(gy + ty) / 2} {ox} {ty}"),
                  path(f"M {ox + w} {gy} Q {ox + w + 16} {(gy + ty) / 2} {ox + w} {ty}"),
                  line(ox, ty, ox + w, ty), text(ox + w / 2, ty - 12, "braced: no sway, K ≤ 1", cls="s")]
    return "\n".join(parts)


FIGURES["les-col-braced.svg"] = svg(520, 240,
    frame(60, False), frame(330, True),
    text(130, 228, "(a) Braced frame"), text(400, 228, "(b) Unbraced (sway) frame"))

# ---------------------------------------------------------------------
# Propped cantilever with a midspan load, by superposition
# ---------------------------------------------------------------------
def cant(ox, y, L, load, redundant, label):
    parts = [wall(ox, y - 24, y + 36), rect(ox, y, L, 12, STEEL)]
    if load:
        parts += [arrow(ox + L / 2, y - 40, ox + L / 2, y - 2, 1.8), text(ox + L / 2 + 8, y - 26, "P", "start")]
    if redundant:
        parts += [arrow(ox + L, y + 54, ox + L, y + 14, 1.8), text(ox + L + 8, y + 50, "R", "start")]
    parts.append(text(ox + L / 2, y + 80, label, cls="s"))
    return "\n".join(parts)


L = 150
FIGURES["les-ind-propped.svg"] = svg(720, 200,
    wall(30, 56, 116), rect(30, 80, L, 12, STEEL), roller(30 + L, 92),
    arrow(30 + L / 2, 40, 30 + L / 2, 78, 1.8), text(30 + L / 2 + 8, 54, "P", "start"),
    text(30 + L / 2, 160, "propped cantilever", cls="s"),
    text(212, 92, "="),
    cant(250, 80, L, True, False, "tip moves down 5PL³/48EI"),
    text(432, 92, "+"),
    cant(470, 80, L, False, True, "tip moves up RL³/3EI"),
    text(360, 192, "compatibility: tip deflection = 0, so R = 5P/16", cls="s"))

# ---------------------------------------------------------------------
# Two equal spans under uniform load, with the moment diagram
# ---------------------------------------------------------------------
x0, x1, x2, y = 60, 260, 460, 80
sc = 1.3  # px per (wL²/128)
def mpath():
    pts = []
    for k in range(0, 101):
        x = k / 100  # fraction of one span
        m = 3 / 8 * x - x * x / 2  # M/(wL²) in span 1, x as fraction of L
        pts.append((x0 + (x1 - x0) * x, 230 - m * 128 * sc * 3.2))
    for k in range(0, 101):
        x = k / 100
        m = 3 / 8 * x - x * x / 2
        pts.append((x2 - (x2 - x1) * x, 230 - m * 128 * sc * 3.2))
    first = pts[:101]
    second = pts[101:][::-1]
    d = "M " + " L ".join(f"{a:.1f} {b:.1f}" for a, b in first + second)
    return d


FIGURES["les-ind-twospan.svg"] = svg(540, 320,
    dist_load(x0, x2, y, 26, 20), text((x0 + x2) / 2, y - 34, "w"),
    rect(x0, y, x2 - x0, 10, STEEL), pin(x0, y + 10), roller(x1, y + 10), roller(x2, y + 10),
    text(x0, y + 54, "3wL/8", cls="s"), text(x1, y + 54, "10wL/8", cls="s"), text(x2, y + 54, "3wL/8", cls="s"),
    hdim(y + 74, x0, x1, "L", below=False), hdim(y + 74, x1, x2, "L", below=False),
    line(x0, 230, x2, 230, "thin"),
    f'<path d="{mpath()}" class="o" style="fill:#e4e4e4;fill-opacity:0.7"/>',
    text(x0 + 0.375 * (x1 - x0), 182, "+9wL²/128", cls="s"), text(x2 - 0.375 * (x2 - x1), 182, "+9wL²/128", cls="s"),
    text(x1, 312, "−wL²/8 over B", cls="s"), text(x0 - 8, 234, "M", "end", "s"), left=10)


def main():
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (FIG_DIR / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {FIG_DIR}")


if __name__ == "__main__":
    main()
