"""Diagrams for Engineering Economics lesson parts 3-4 (content/lessons/03-3, 03-4).

    python question_bank/sources/build_econ_lesson_figures_b.py
"""

from pathlib import Path

from svg import line, path, poly, rect, svg, text

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "econ"
FIGURES = {}


def axes(x0, y0, w, h, xticks, yticks, xlabel, ylabel):
    """Plot axes with the origin at (x0, y0). Ticks are (pixel offset, label) pairs."""
    parts = [line(x0, y0, x0 + w, y0), line(x0, y0, x0, y0 - h)]
    for dx, lab in xticks:
        parts += [line(x0 + dx, y0, x0 + dx, y0 + 5, "thin"), text(x0 + dx, y0 + 19, lab, cls="s")]
    for dy, lab in yticks:
        parts += [line(x0 - 5, y0 - dy, x0, y0 - dy, "thin"), text(x0 - 9, y0 - dy + 4, lab, "end", "s")]
    parts.append(text(x0 + w / 2, y0 + 40, xlabel, cls="s"))
    parts.append(f'<text x="{x0 - 52}" y="{y0 - h / 2}" text-anchor="middle" class="s" '
                 f'transform="rotate(-90 {x0 - 52} {y0 - h / 2})">{ylabel}</text>')
    return "\n".join(parts)


# 1. Breakeven chart for Example 3.1: F = 120,000, v = 45, p = 75, Q_BE = 4,000
x0, y0, w, h = 80, 270, 380, 230
qmax, dmax = 8000, 600_000
X = lambda q: x0 + q / qmax * w
Y = lambda d: y0 - d / dmax * h
F, v, p, qbe = 120_000, 45, 75, 4000
FIGURES["les-breakeven.svg"] = svg(
    520, 330,
    axes(x0, y0, w, h,
         [(k * w / 4, f"{k * 2000:,}") for k in range(5)],
         [(k * h / 6, f"{k * 100}k") for k in range(7)],
         "Units per year, Q", "Dollars per year"),
    line(X(0), Y(F), X(qmax), Y(F), "dash"),
    text(X(qmax), Y(F) + 16, "Fixed cost F = $120,000", "end", "s"),
    line(X(0), Y(F), X(qmax), Y(F + v * qmax)),
    text(X(qmax) + 4, Y(F + v * qmax) + 4, "Total cost", "start", "s"),
    text(X(qmax) + 4, Y(F + v * qmax) + 18, "F + vQ", "start", "s"),
    line(X(0), Y(0), X(qmax), Y(p * qmax)),
    text(X(qmax) - 6, Y(p * qmax) - 6, "Revenue pQ", "end", "s"),
    line(X(qbe), Y(p * qbe), X(qbe), y0, "dim"),
    f'<circle cx="{X(qbe)}" cy="{Y(p * qbe)}" r="4" fill="#111"/>',
    text(X(qbe) - 12, Y(370_000), "Breakeven", "end", "s"),
    text(X(qbe) - 12, Y(370_000) + 16, "Q = 4,000", "end", "s"),
    text(X(7000), Y(480_000) + 4, "Profit", cls="s"),
    text(X(2000), Y(180_000) + 4, "Loss", cls="s"),
)

# 2. Book value of the $50,000 loader: straight line (S = $5,000, n = 5) vs 5-year MACRS
x0, y0, w, h = 80, 260, 360, 220
X = lambda yr: x0 + yr / 6 * w
Y = lambda bv: y0 - bv / 50_000 * h
sl = [50_000 - 9_000 * k for k in range(6)]
rates = [0.20, 0.32, 0.192, 0.1152, 0.1152, 0.0576]
macrs = [50_000]
for r in rates:
    macrs.append(macrs[-1] - 50_000 * r)
macrs[-1] = 0.0
pts = lambda vals: " ".join(f"{'M' if k == 0 else 'L'}{X(k):.1f},{Y(b):.1f}" for k, b in enumerate(vals))
dots = lambda vals: "\n".join(f'<circle cx="{X(k):.1f}" cy="{Y(b):.1f}" r="3" fill="#111"/>' for k, b in enumerate(vals))
FIGURES["les-depreciation.svg"] = svg(
    560, 320,
    axes(x0, y0, w, h,
         [(k * w / 6, str(k)) for k in range(7)],
         [(k * h / 5, f"{k * 10}k") for k in range(6)],
         "End of year", "Book value ($)"),
    path(pts(sl)), dots(sl),
    path(pts(macrs), "dash"), dots(macrs),
    line(X(0), Y(5_000), X(6), Y(5_000), "dim"),
    text(X(6) + 6, Y(5_000) + 4, "Salvage $5,000", "start", "s"),
    text(X(4) + 10, Y(sl[4]) - 4, "Straight line", "start", "s"),
    text(X(2) - 8, Y(macrs[2]) + 22, "MACRS (5-year)", "end", "s"),
    text(X(3) - 8, Y(macrs[3]) + 18, "$14,400", "end", "s"),
    text(X(3) + 4, Y(sl[3]) - 10, "$23,000", "start", "s"),
)

# 3. Decision tree for Example 4.4: bid ($5,000 to prepare, 30% chance of a $40,000 profit) or not
FIGURES["les-decision-tree.svg"] = svg(
    560, 260,
    rect(40, 112, 26, 26, "#fff"),
    line(66, 125, 120, 70), line(120, 70, 230, 70),
    line(66, 125, 120, 190), line(120, 190, 470, 190),
    text(150, 62, "Bid (−$5,000)", cls="s"),
    text(150, 182, "Don't bid", cls="s"),
    '<circle cx="243" cy="70" r="13" fill="#fff" stroke="#111" stroke-width="1.6"/>',
    line(256, 70, 300, 35), line(300, 35, 400, 35),
    line(256, 70, 300, 105), line(300, 105, 400, 105),
    text(345, 27, "Win (0.30)", cls="s"),
    text(345, 97, "Lose (0.70)", cls="s"),
    text(408, 40, "$40,000", "start", "s"),
    text(408, 110, "$0", "start", "s"),
    text(478, 195, "$0", "start", "s"),
    text(330, 134, "EV = 0.30(40,000) − 5,000", cls="s"),
    text(330, 150, "= $7,000 > $0, so bid", cls="s"),
    text(53, 160, "Choose", cls="s"),
    text(53, 175, "bid", cls="s"),
    text(280, 240, "Square = decision, circle = chance. Solve from right to left.", cls="s"),
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
