"""Diagrams for Structural Engineering lesson parts 1-2 (content/lessons/11-1, 11-2).

    python question_bank/sources/build_str_lesson_figures_a.py
"""

from pathlib import Path

from svg import STEEL, arrow, hatch, hdim, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "str"
FIGURES = {}
BLUE = "#2f6db5"
TRIB = "#d6e6f5"
STRIP = "#f2e2b0"
MOM = "#f4d9d2"


def circle(cx, cy, r, color="none", cls="o"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" class="{cls}" style="fill:{color}"/>'


def fill(x, y, w, h, color):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:{color};stroke:none"/>'


def pin(x, y, s=1.0):
    return "\n".join([poly([(x, y), (x - 10 * s, y + 16 * s), (x + 10 * s, y + 16 * s)], "#fff"), circle(x, y, 3 * s, "#fff"),
                      line(x - 16 * s, y + 16 * s, x + 16 * s, y + 16 * s), hatch(x - 16 * s, y + 16 * s, 32 * s, 6 * s)])


def roller(x, y, s=1.0):
    return "\n".join([poly([(x, y), (x - 10 * s, y + 12 * s), (x + 10 * s, y + 12 * s)], "#fff"),
                      circle(x - 5 * s, y + 16 * s, 3.5 * s, "#fff"), circle(x + 5 * s, y + 16 * s, 3.5 * s, "#fff"),
                      line(x - 16 * s, y + 20 * s, x + 16 * s, y + 20 * s), hatch(x - 16 * s, y + 20 * s, 32 * s, 6 * s)])


def fixed_base(x, y, w=30):
    return "\n".join([line(x - w / 2, y, x + w / 2, y), hatch(x - w / 2, y, w, 7)])


def wall(x, y1, y2):
    return "\n".join([hatch(x - 10, y1, 10, y2 - y1), line(x, y1, x, y2)])


def hinge(x, y):
    return circle(x, y, 4.5, "#fff")


def udl(x1, x2, y, h=18, n=10):
    parts = [line(x1, y - h, x2, y - h, "thin")]
    for k in range(n + 1):
        x = x1 + (x2 - x1) * k / n
        parts.append(arrow(x, y - h, x, y - 1, 1.0))
    return "\n".join(parts)


def poly_fill(points, color):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{pts}" style="fill:{color};stroke:#111;stroke-width:1.2"/>'


# ---------------------------------------------------------------------
# Part 1: framing plan with tributary areas
# ---------------------------------------------------------------------
s = 5.6           # px per ft
x0, y0 = 70, 60   # grid origin (top-left column)
X = lambda ft: x0 + ft * s
Y = lambda ft: y0 + ft * s
parts = [
    fill(X(15), Y(12.5), 30 * s, 25 * s, TRIB),          # interior column B2: 30 ft x 25 ft
    fill(X(5), Y(0), 10 * s, 25 * s, STRIP),             # beam at x = 10 ft in the first bay
]
for gy in (0, 25, 50):                                   # girders (thick) along x
    parts.append(f'<line x1="{X(0)}" y1="{Y(gy)}" x2="{X(60)}" y2="{Y(gy)}" style="stroke:#111;stroke-width:3.2"/>')
for bx in range(0, 61, 10):                              # beams along y at 10 ft
    parts.append(line(X(bx), Y(0), X(bx), Y(50), "thin"))
for cx in (0, 30, 60):
    for cy in (0, 25, 50):
        parts.append(rect(X(cx) - 5, Y(cy) - 5, 10, 10, "#111"))
parts += [
    line(X(15), Y(12.5), X(45), Y(12.5), "dash"), line(X(15), Y(37.5), X(45), Y(37.5), "dash"),
    line(X(15), Y(12.5), X(15), Y(37.5), "dash"), line(X(45), Y(12.5), X(45), Y(37.5), "dash"),
    hdim(Y(0) - 26, X(0), X(30), "30 ft"), hdim(Y(0) - 26, X(30), X(60), "30 ft"),
    vdim(X(0) - 30, Y(0), Y(25), "25 ft", side="left"), vdim(X(0) - 30, Y(25), Y(50), "25 ft", side="left"),
    hdim(Y(50) + 22, X(0), X(10), "10 ft", below=True),
    text(X(30), Y(25) + 52, "interior column", cls="s"), text(X(30), Y(25) + 66, "30 ft × 25 ft = 750 ft²", cls="s"),
    text(X(10), Y(12.5) + 4, "beam", cls="s"),
    text(X(66), Y(0) + 4, "girder", "start", "s"), text(X(66), Y(25) + 4, "girder", "start", "s"),
]
FIGURES["les-load-plan.svg"] = svg(500, 400, *parts, left=10)

# ---------------------------------------------------------------------
# Part 1: influence lines for a 40 ft simple beam
# ---------------------------------------------------------------------
bx0, bx1, by = 60, 380, 50
sp = (bx1 - bx0) / 40
parts = [
    rect(bx0, by, bx1 - bx0, 10, STEEL), pin(bx0, by + 10), roller(bx1, by + 10),
    text(bx0, by + 50, "A"), text(bx1, by + 52, "B"), text(bx0 + 10 * sp, by - 8, "C"), text(bx0 + 20 * sp, by - 8, "mid"),
    line(bx0 + 10 * sp, by - 4, bx0 + 10 * sp, by + 14, "thin"), line(bx0 + 20 * sp, by - 4, bx0 + 20 * sp, by + 14, "thin"),
    hdim(by + 66, bx0, bx0 + 10 * sp, "10 ft", below=True), hdim(by + 66, bx0 + 10 * sp, bx1, "30 ft", below=True),
]
# IL for moment at midspan: peak L/4 = 10
base1, k1 = 225, 6.0
parts += [
    line(bx0, base1, bx1, base1, "thin"),
    poly_fill([(bx0, base1), (bx0 + 20 * sp, base1 - 10 * k1), (bx1, base1)], TRIB),
    text(bx0 + 20 * sp, base1 - 10 * k1 - 8, "10 ft (= L/4)", cls="s"),
    text(bx1 + 10, base1 + 4, "IL for M at midspan", "start", "s"),
]
# IL for shear at C: -0.25 then +0.75
base2, k2 = 330, 60
parts += [
    line(bx0, base2, bx1, base2, "thin"),
    poly_fill([(bx0, base2), (bx0 + 10 * sp, base2 + 0.25 * k2), (bx0 + 10 * sp, base2)], MOM),
    poly_fill([(bx0 + 10 * sp, base2), (bx0 + 10 * sp, base2 - 0.75 * k2), (bx1, base2)], TRIB),
    text(bx0 + 10 * sp + 6, base2 - 0.75 * k2 - 4, "+0.75", "start", "s"),
    text(bx0 + 10 * sp - 6, base2 + 0.25 * k2 + 14, "−0.25", "end", "s"),
    text(bx1 + 10, base2 + 4, "IL for V at C", "start", "s"),
]
FIGURES["les-load-il.svg"] = svg(530, 365, *parts)

# ---------------------------------------------------------------------
# Part 2: determinacy examples
# ---------------------------------------------------------------------
parts = []
# (a) pin + roller
ax, ay = 30, 60
parts += [rect(ax, ay, 170, 8, STEEL), pin(ax, ay + 8, 0.8), roller(ax + 170, ay + 8, 0.8),
          text(ax + 85, ay - 26, "(a) r = 3: determinate", cls="s")]
# (b) propped cantilever
bx, by2 = 290, 60
parts += [rect(bx, by2, 170, 8, STEEL), wall(bx, by2 - 16, by2 + 24), roller(bx + 170, by2 + 8, 0.8),
          text(bx + 95, by2 - 26, "(b) r = 4: indeterminate, 1st degree", cls="s")]
# (c) all rollers: unstable
cx, cy = 30, 175
parts += [rect(cx, cy, 170, 8, STEEL), roller(cx, cy + 8, 0.8), roller(cx + 85, cy + 8, 0.8), roller(cx + 170, cy + 8, 0.8),
          text(cx + 85, cy - 26, "(c) r = 3, all parallel: unstable", cls="s")]
# (d) fixed-base portal frame
dx, dy = 320, 145
parts += [line(dx, dy, dx, dy + 70), line(dx + 110, dy, dx + 110, dy + 70), line(dx, dy, dx + 110, dy),
          fixed_base(dx, dy + 70, 26), fixed_base(dx + 110, dy + 70, 26),
          text(dx + 55, dy - 14, "(d) 3m + r = 15 > 3j = 12:", cls="s"), text(dx + 55, dy + 104, "indeterminate, 3rd degree", cls="s")]
FIGURES["les-det-cases.svg"] = svg(520, 265, *parts)

# ---------------------------------------------------------------------
# Part 2: Gerber beam with its moment diagram
# ---------------------------------------------------------------------
g0, gy, gs = 50, 70, 9.0   # 40 ft at 9 px/ft
G = lambda ft: g0 + ft * gs
parts = [
    rect(G(0), gy, 40 * gs, 10, STEEL), udl(G(0), G(40), gy, 20, 20),
    text(G(20), gy - 28, "w = 2 kips/ft"),
    pin(G(0), gy + 10), roller(G(20), gy + 10), hinge(G(25), gy + 5), roller(G(40), gy + 10),
    text(G(0), gy + 50, "A"), text(G(20), gy + 52, "B"), text(G(25), gy + 28, "C (hinge)", cls="s"), text(G(40), gy + 52, "D"),
    hdim(gy + 70, G(0), G(20), "20 ft", below=True), hdim(gy + 70, G(20), G(25), "5", below=True),
    hdim(gy + 70, G(25), G(40), "15 ft", below=True),
]
# Moment diagram (kip-ft): AB: 15x - x^2; BC: from -100 at B to 0 at C; CD: 15x - x^2 on 15 ft
mb, km = 240, 0.55
pts = []
for i in range(0, 201):
    x = 40 * i / 200
    if x <= 20:
        m = 15 * x - x * x
    elif x <= 25:
        m = -((25 - x) ** 2 + 15 * (25 - x))
    else:
        u = x - 25
        m = 15 * u - u * u
    pts.append((G(x), mb - km * m))
d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)
parts += [
    f'<path d="{d} L {G(40):.1f} {mb} L {G(0):.1f} {mb} Z" style="fill:{MOM};stroke:none"/>',
    path(d), line(G(0), mb, G(40), mb, "thin"),
    text(G(7.5), mb - km * 56.25 - 8, "+56.3", cls="s"), text(G(20), mb + km * 100 + 16, "−100", cls="s"),
    text(G(32.5), mb - km * 56.25 - 8, "+56.3", cls="s"),
    text(G(40) + 10, mb + 4, "M (kip-ft)", "start", "s"),
]
FIGURES["les-det-gerber.svg"] = svg(510, 330, *parts)

# ---------------------------------------------------------------------
# Part 2: determinate frame and the beam's moment diagram
# ---------------------------------------------------------------------
fs = 10.0
fx, fy = 70, 230      # A at bottom-left
FX = lambda ft: fx + ft * fs
FY = lambda ft: fy - ft * fs
parts = [
    line(FX(0), FY(0), FX(0), FY(12)), line(FX(0), FY(12), FX(20), FY(12)), line(FX(20), FY(12), FX(20), FY(0)),
    pin(FX(0), FY(0)), roller(FX(20), FY(0)),
    udl(FX(0), FX(20), FY(12), 18, 10), text(FX(10), FY(12) - 26, "1.5 kips/ft"),
    arrow(FX(0) - 50, FY(12), FX(0) - 3, FY(12), 1.8), text(FX(0) - 52, FY(12) - 8, "10 kips", "start", "s"),
    text(FX(0) - 10, FY(0) - 4, "A", "end"), text(FX(0) + 8, FY(12) + 20, "B", "start"),
    text(FX(20) + 10, FY(12) + 18, "C", "start"), text(FX(20) + 10, FY(0) - 4, "D", "start"),
    vdim(FX(20) + 46, FY(12), FY(0), "12 ft"), hdim(FY(0) + 46, FX(0), FX(20), "20 ft", below=True),
]
# Beam moment M(x) = 120 + 9x - 0.75x^2, drawn to the right
mx0, mbase, kk = 380, 200, 0.6
pts = [(mx0 + x * 8, mbase - kk * (120 + 9 * x - 0.75 * x * x)) for x in [i / 10 for i in range(0, 201)]]
d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)
parts += [
    f'<path d="M {mx0} {mbase} L {d[2:]} L {mx0 + 160} {mbase} Z" style="fill:{MOM};stroke:none"/>',
    path(d), line(mx0, mbase, mx0 + 160, mbase, "thin"), line(mx0, mbase, mx0, mbase - kk * 120, "thin"),
    text(mx0 - 4, mbase - kk * 120 + 4, "120", "end", "s"), text(mx0 + 48, mbase - kk * 147 - 8, "147 (x = 6 ft)", cls="s"),
    text(mx0, mbase + 18, "B", cls="s"), text(mx0 + 160, mbase + 18, "C", cls="s"),
    text(mx0 + 80, mbase + 40, "M along BC (kip-ft)", cls="s"),
]
FIGURES["les-det-frame.svg"] = svg(580, 300, *parts)

# ---------------------------------------------------------------------
# Part 2: Pratt truss with a section cut
# ---------------------------------------------------------------------
ts, tx, ty = 9.0, 60, 170      # 40 ft span, 10 ft high
TX = lambda ft: tx + ft * ts
TY = lambda ft: ty - ft * ts
bot = [(TX(10 * i), TY(0)) for i in range(5)]
top = [(TX(10 * i), TY(10)) for i in range(1, 4)]
parts = [line(bot[0][0], bot[0][1], bot[4][0], bot[4][1])]
parts.append(line(top[0][0], top[0][1], top[2][0], top[2][1]))
parts += [line(*bot[0], *top[0]), line(*bot[4], *top[2])]                       # end diagonals
for i in range(3):
    parts.append(line(top[i][0], top[i][1], bot[i + 1][0], bot[i + 1][1]))        # verticals
parts += [line(*top[0], *bot[2]), line(*top[2], *bot[2])]                       # diagonals toward center
parts += [circle(x, y, 3, "#fff") for x, y in bot + top]
parts += [pin(*bot[0]), roller(*bot[4])]
for i in (1, 2, 3):
    parts += [arrow(bot[i][0], bot[i][1] + 10, bot[i][0], bot[i][1] + 44, 1.6), text(bot[i][0] + 6, bot[i][1] + 40, "10 k", "start", "s")]
parts += [
    f'<line x1="{TX(15)}" y1="{TY(13)}" x2="{TX(15)}" y2="{TY(-2)}" style="stroke:{BLUE};stroke-width:2;stroke-dasharray:6 4"/>',
    text(TX(15), TY(13) - 6, "section", cls="s"),
    text(TX(0) - 4, TY(0) + 40, "L0"), text(TX(10) - 6, TY(0) + 18, "L1", "end", "s"), text(TX(20) - 6, TY(0) + 18, "L2", "end", "s"),
    text(TX(10), TY(10) - 8, "U1", cls="s"), text(TX(20), TY(10) - 8, "U2", cls="s"), text(TX(30), TY(10) - 8, "U3", cls="s"),
    hdim(TY(0) + 70, TX(0), TX(10), "10 ft", below=True), vdim(TX(40) + 34, TY(10), TY(0), "10 ft"),
    text(TX(20), TY(0) + 108, "4 panels at 10 ft", cls="s"),
]
FIGURES["les-det-truss.svg"] = svg(520, 300, *parts)


# ---------------------------------------------------------------------
# Part 2: counting unknowns in a fixed-base portal frame, whole and taken apart
# ---------------------------------------------------------------------
def sub(base, low):
    return f'{base}<tspan dy="4" font-size="10">{low}</tspan>'


def moment_arc(cx, cy, r=10, start=200, end=-20):
    import math
    a1, a2 = math.radians(start), math.radians(end)
    x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
    x2, y2 = cx + r * math.cos(a2), cy - r * math.sin(a2)
    return (f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 1 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{BLUE}" '
            f'stroke-width="1.3" marker-end="url(#a)"/>')


def bline(x1, y1, x2, y2):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BLUE}" '
            f'stroke-width="1.3" marker-end="url(#a)"/>')


def end_forces(x, y, ux, uy, labels=False):
    """N, V and M at a member end; (ux, uy) points out of the member along its axis."""
    px, py = -uy, ux
    vx, vy = x - 6 * ux, y - 6 * uy
    mx, my = x - 22 * ux, y - 22 * uy
    parts = [bline(x, y, x + 16 * ux, y + 16 * uy),                         # N, along the member
             bline(vx - 9 * px, vy - 9 * py, vx + 9 * px, vy + 9 * py),     # V, across it
             moment_arc(mx, my, 8)]                                         # M
    if labels:
        parts += [text(x + 16 * ux, y - 8, "N", cls="s"), text(vx + 4, vy + 24, "V", cls="s"),
                  text(mx, my - 14, "M", cls="s")]
    return "\n".join(parts)


def joint(x, y, name):
    return "\n".join([circle(x, y, 7, "#fff"), text(x, y + 4, name, cls="s")])


def reactions(x, y, name, side, below=10):
    """Ax, Ay and MA acting at a fixed base; side = -1 puts Ax on the left, +1 on the right."""
    return "\n".join([
        bline(x + side * 42, y - 12, x + side * 4, y - 12),
        bline(x, y + below + 36, x, y + below + 2),
        moment_arc(x - side * 22, y + below + 20, 8),
        text(x + side * 46, y - 8, sub(name, "x"), "end" if side < 0 else "start"),
        text(x + side * 6, y + below + 44, sub(name, "y"), "end" if side < 0 else "start"),
        text(x - side * 38, y + below + 25, sub("M", name), "start" if side < 0 else "end"),
    ])


parts = []
# (a) the frame as built
ax_, top, bot, dx_ = 70, 100, 250, 230
parts += [line(ax_, bot, ax_, top), line(ax_, top, dx_, top), line(dx_, top, dx_, bot),
          fixed_base(ax_, bot, 34), fixed_base(dx_, bot, 34),
          text(ax_ - 12, top - 6, "B"), text(dx_ + 12, top - 6, "C"), text(ax_ - 12, bot - 30, "A"), text(dx_ + 12, bot - 30, "D"),
          circle(ax_ + 16, (top + bot) / 2, 9, "#fff", "thin"), text(ax_ + 16, (top + bot) / 2 + 4, "1", cls="s"),
          circle((ax_ + dx_) / 2, top + 16, 9, "#fff", "thin"), text((ax_ + dx_) / 2, top + 20, "2", cls="s"),
          circle(dx_ - 16, (top + bot) / 2, 9, "#fff", "thin"), text(dx_ - 16, (top + bot) / 2 + 4, "3", cls="s"),
          reactions(ax_, bot, "A", -1), reactions(dx_, bot, "D", 1),
          text(150, 30, "(a) As built", cls="s"), text(150, 46, "m = 3 members, j = 4 joints, r = 6", cls="s")]

# (b) the same frame taken apart into members and joints
JB, JC, JA, JD = (360, 100), (620, 100), (360, 290), (620, 290)
g = 40   # gap between a joint and the member end
parts += [line(JB[0] + g, JB[1], JC[0] - g, JC[1]), line(JB[0], JB[1] + g, JA[0], JA[1] - g),
          line(JC[0], JC[1] + g, JD[0], JD[1] - g),
          end_forces(JB[0] + g, JB[1], -1, 0, labels=True), end_forces(JC[0] - g, JC[1], 1, 0),
          end_forces(JB[0], JB[1] + g, 0, -1), end_forces(JA[0], JA[1] - g, 0, 1),
          end_forces(JC[0], JC[1] + g, 0, -1), end_forces(JD[0], JD[1] - g, 0, 1),
          joint(*JB, "B"), joint(*JC, "C"), joint(*JA, "A"), joint(*JD, "D"),
          reactions(JA[0], JA[1], "A", -1, below=6), reactions(JD[0], JD[1], "D", 1, below=6),
          circle(490, 118, 9, "#fff", "thin"), text(490, 122, "2", cls="s"),
          circle(340, 195, 9, "#fff", "thin"), text(340, 199, "1", cls="s"),
          circle(640, 195, 9, "#fff", "thin"), text(640, 199, "3", cls="s"),
          text(490, 30, "(b) Taken apart into members and joints", cls="s"),
          text(490, 46, "N, V and M at each member end: 6 end forces per member", cls="s"),
          text(490, 368, "Each member and each joint gives 3 equations: ΣFx = 0, ΣFy = 0, ΣM = 0", cls="s")]
FIGURES["les-det-frame-count.svg"] = svg(720, 380, *parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
