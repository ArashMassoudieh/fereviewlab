"""Figures for Construction Engineering lessons, parts 3 and 4 (static/figures/cons/les-est-*,
les-ev-*, les-ops-*, les-safe-*).

    python question_bank/sources/build_cons_lesson_figures_b.py
"""

from pathlib import Path

from svg import arrow, fill, hatch, line, path, poly, rect, svg, text, vdim

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "cons"
FIGURES = {}
BLUE = "#2f6db5"
RED = "#b5452f"
GREEN = "#3b8a3e"
SOIL = "#e8d9b5"


def colored(d, color, width=2.2, dash=""):
    extra = f";stroke-dasharray:{dash}" if dash else ""
    return f'<path d="{d}" style="fill:none;stroke:{color};stroke-width:{width}{extra}"/>'


def ctext(x, y, s, color, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="fill:{color}">{s}</text>'


def dot(x, y, color="#111"):
    return f'<circle cx="{x}" cy="{y}" r="3.5" style="fill:{color}"/>'


# ---------------------------------------------------------------------
# Earned value S-curves
# ---------------------------------------------------------------------
x0, y0, W, H = 70, 270, 400, 220          # axes origin and size


def X(t):            # t in months, 0..12
    return x0 + W * t / 12


def Y(c):            # cost as a fraction of BAC, 0..1
    return y0 - H * c


def scurve(t, T=12):
    u = t / T
    return 3 * u ** 2 - 2 * u ** 3


pv = [(X(t / 4), Y(scurve(t / 4))) for t in range(0, 49)]
ts = 6                       # status date
pv_s = scurve(ts)
ev_end, ac_end = 0.36, 0.44
ev = [(X(t / 4), Y(ev_end / pv_s * scurve(t / 4))) for t in range(0, 25)]
ac = [(X(t / 4), Y(ac_end / pv_s * scurve(t / 4))) for t in range(0, 25)]
pts = lambda p: "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in p)
xs = X(ts)
lx, ly = x0 + 20, 60         # legend
FIGURES["les-ev-scurve.svg"] = svg(560, 320,
    line(x0, y0, x0 + W + 20, y0), line(x0, y0, x0, y0 - H - 25),
    arrow(x0 + W + 10, y0, x0 + W + 22, y0), arrow(x0, y0 - H - 15, x0, y0 - H - 27),
    text(x0 + W + 20, y0 + 20, "time", "end", "s"), text(x0 - 8, y0 - H - 30, "cumulative cost", "start", "s"),
    line(x0 - 4, Y(1), x0 + W, Y(1), "dash"), text(x0 - 8, Y(1) + 4, "BAC", "end", "s"),
    colored(pts(pv), BLUE), colored(pts(ev), GREEN), colored(pts(ac), RED, dash="7 4"),
    colored(f"M{lx},{ly + 15} L{lx + 30},{ly + 15}", BLUE), ctext(lx + 38, ly + 20, "PV, planned value", BLUE),
    colored(f"M{lx},{ly + 37} L{lx + 30},{ly + 37}", RED, dash="7 4"), ctext(lx + 38, ly + 42, "AC, actual cost", RED),
    colored(f"M{lx},{ly + 59} L{lx + 30},{ly + 59}", GREEN), ctext(lx + 38, ly + 64, "EV, earned value", GREEN),
    line(xs, y0, xs, Y(0.6), "thin"), text(xs, y0 + 18, "status date", cls="s"),
    dot(xs, Y(pv_s), BLUE), dot(xs, Y(ev_end), GREEN), dot(xs, Y(ac_end), RED),
    line(xs, Y(pv_s), xs + 24, Y(pv_s), "thin"), line(xs, Y(ev_end), xs + 140, Y(ev_end), "thin"),
    line(xs, Y(ac_end), xs + 140, Y(ac_end), "thin"),
    f'<line x1="{xs + 20}" y1="{Y(pv_s)}" x2="{xs + 20}" y2="{Y(ev_end)}" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>',
    text(xs + 26, Y(pv_s) - 6, "SV = EV − PV", "start", "s"),
    f'<line x1="{xs + 134}" y1="{Y(ac_end)}" x2="{xs + 134}" y2="{Y(ev_end)}" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>',
    text(xs + 144, (Y(ac_end) + Y(ev_end)) / 2 + 4, "CV = EV − AC", "start", "s"),
    left=10)

# ---------------------------------------------------------------------
# Estimate accuracy by type
# ---------------------------------------------------------------------
cx, sc = 300, 2.6        # x of 0%, px per percent
rows = [("Conceptual (order of magnitude)", -40, 75, "#d9e6f5"),
        ("Preliminary / parametric", -20, 30, "#c4d8ef"),
        ("Detailed (bid)", -7, 10, "#a9c6e8")]
parts = [line(cx, 30, cx, 200, "dash"), text(cx, 222, "0%", cls="s")]
for pct in (-40, -20, 20, 40, 60):
    parts += [line(cx + sc * pct, 196, cx + sc * pct, 204, "thin"), text(cx + sc * pct, 222, f"{pct:+d}%", cls="s")]
parts.append(line(cx - sc * 45, 200, cx + sc * 80, 200, "thin"))
for i, (name, lo, hi, color) in enumerate(rows):
    y = 45 + 52 * i
    parts += [rect(cx + sc * lo, y, sc * (hi - lo), 26, color), text(cx + sc * lo - 8, y + 18, name, "end", "s")]
parts.append(text(cx + 60, 250, "typical range of actual cost relative to the estimate", cls="s"))
FIGURES["les-est-accuracy.svg"] = svg(560, 265, *parts, left=60)

# ---------------------------------------------------------------------
# Bank, loose and compacted volumes
# ---------------------------------------------------------------------
base, s = 200, 120         # baseline y, px for 1.00 yd³ height
blocks = [("bank", 1.00, "1.00 BCY", 70), ("loose", 1.20, "1.20 LCY", 230), ("compacted", 1000 / 1100 * 1.0, "0.91 CCY", 390)]
parts = []
for name, h, lab, x in blocks:
    parts += [rect(x, base - s * h, 90, s * h, SOIL), text(x + 45, base - s * h - 10, lab), text(x + 45, base + 22, name)]
parts += [arrow(165, 140, 225, 140), text(195, 128, "excavate", cls="s"),
          arrow(325, 140, 385, 140), text(355, 128, "compact", cls="s"),
          text(270, 250, "same soil solids; swell 20%, shrinkage 9%", cls="s")]
FIGURES["les-ops-volumes.svg"] = svg(540, 265, *parts)

# ---------------------------------------------------------------------
# OSHA trench sloping by soil type
# ---------------------------------------------------------------------
parts = []
specs = [("Type A", 0.75, "¾H:1V (53°)"), ("Type B", 1.0, "1H:1V (45°)"), ("Type C", 1.5, "1½H:1V (34°)")]
gy, d, bw = 60, 70, 24      # ground y, depth px, bottom width px
x = 20
for name, k, lab in specs:
    top = bw + 2 * k * d
    xl, xr = x, x + top
    bl, br = xl + k * d, xr - k * d
    parts += [poly([(xl - 18, gy), (xl, gy), (bl, gy + d), (br, gy + d), (xr, gy), (xr + 18, gy), (xr + 18, gy + d + 22), (xl - 18, gy + d + 22)], SOIL, "thin"),
              line(xl, gy, bl, gy + d), line(br, gy + d, xr, gy), line(bl, gy + d, br, gy + d),
              text((xl + xr) / 2, gy - 24, name), text((xl + xr) / 2, gy + d + 44, lab, cls="s")]
    x = xr + 46
parts += [vdim(-8, gy, gy + d, "H", side="left")]
FIGURES["les-safe-trench.svg"] = svg(700, 215, *parts, left=30)

# ---------------------------------------------------------------------
# Formwork lateral pressure diagram
# ---------------------------------------------------------------------
fx, ftop, fh = 120, 30, 220     # wall face x, top y, height px (16 ft)
ppx = 0.075                      # px per psf
pmax, hpx = 1153, 1153 / 150 / 16 * fh
parts = [rect(fx - 40, ftop, 40, fh, "#e4e4e4"), text(fx - 20, ftop - 8, "wall", cls="s"),
         poly([(fx, ftop), (fx + pmax * ppx, ftop + hpx), (fx + pmax * ppx, ftop + fh), (fx, ftop + fh)], "#f2e2b0"),
         line(fx + 150 * 16 * ppx, ftop + fh, fx, ftop, "dash"),
         text(fx + pmax * ppx / 2, ftop + fh - 9, "1,153 psf", cls="s"),
         text(fx + 150 * 9 * ppx + 18, ftop + 9 / 16 * fh, "150h (fluid head)", "start", "s"),
         vdim(fx - 60, ftop, ftop + hpx, "7.7 ft", side="left"),
         vdim(fx - 100, ftop, ftop + fh, "16 ft", side="left"),
         line(fx, ftop + fh, fx + 210, ftop + fh)]
for yy in range(int(ftop + 25), int(ftop + fh), 28):
    depth = (yy - ftop) / fh * 16
    p = min(150 * depth, pmax)
    parts.append(arrow(fx + p * ppx, yy, fx + 3, yy, 1.0))
FIGURES["les-ops-formwork.svg"] = svg(420, 270, *parts, left=60)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
