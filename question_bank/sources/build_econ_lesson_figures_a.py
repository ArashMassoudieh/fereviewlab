"""Diagrams for Engineering Economics lesson parts 1-2 (content/lessons/03-1, 03-2).

    python question_bank/sources/build_econ_lesson_figures_a.py
"""

from pathlib import Path

from svg import arrow, line, text, svg

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "econ"
FIGURES = {}


def timeline(x0, y0, step, n, labels=None):
    """Horizontal time axis with ticks and period numbers 0..n."""
    parts = [line(x0 - 10, y0, x0 + n * step + 20, y0)]
    for k in range(n + 1):
        x = x0 + k * step
        parts.append(line(x, y0 - 4, x, y0 + 4, "thin"))
        lab = labels[k] if labels else str(k)
        if lab:
            parts.append(text(x, y0 + 20, lab, cls="s"))
    return "\n".join(parts)


def up(x, y0, h, label=None):
    parts = [arrow(x, y0, x, y0 - h)]
    if label:
        parts.append(text(x, y0 - h - 6, label, cls="s"))
    return "\n".join(parts)


def down(x, y0, h, label=None):
    parts = [arrow(x, y0, x, y0 + h)]
    if label:
        parts.append(text(x, y0 + h + 15, label, cls="s"))
    return "\n".join(parts)


# 1. Cash-flow diagram convention
x0, y0, s = 50, 120, 55
FIGURES["les-cash-flow.svg"] = svg(
    460, 250,
    timeline(x0, y0, s, 6),
    arrow(x0, y0 + 26, x0, y0 + 86), text(x0 + 10, y0 + 80, "P = $10,000 (cost)", "start", "s"),
    *[up(x0 + k * s, y0 - 2, 45) for k in range(1, 6)],
    up(x0 + 6 * s, y0 - 2, 80, "S = $2,000"),
    text(x0 + 3 * s, y0 - 60, "A = $2,500 per year (receipts)", cls="s"),
    text(x0 + 6 * s + 30, y0 + 5, "Years", "start", "s"),
    text(230, 238, "Up = received, down = spent; each amount at the END of its year", cls="s"),
)

# 2. Deferred annuity: payments in years 5-14
x0, y0, s = 40, 110, 27
labels = [str(k) if k in (0, 4, 5, 14) else "" for k in range(15)]
FIGURES["les-deferred-annuity.svg"] = svg(
    470, 220,
    timeline(x0, y0, s, 14, labels),
    *[up(x0 + k * s, y0 - 2, 50) for k in range(5, 15)],
    text(x0 + 9.5 * s, y0 - 62, "A = $10,000 per year, years 5–14", cls="s"),
    down(x0, y0 + 26, 40, "P₀ = ?"),
    arrow(x0 + 4 * s, y0 + 70, x0 + 4 * s, y0 + 30), text(x0 + 4 * s, y0 + 86, "P₄ = A(P/A, 6%, 10)", cls="s"),
    text(x0 + 6 * s, y0 - 95, "Step 1: P/A brings the series to year 4. Step 2: P/F brings P₄ to year 0.", cls="s"),
)

# 3. Arithmetic gradient: 2,000, 2,500, ..., 6,500
x0, y0, s = 50, 200, 36
heights = [30 + 10 * k for k in range(10)]
FIGURES["les-gradient.svg"] = svg(
    470, 260,
    timeline(x0, y0, s, 10),
    *[arrow(x0 + (k + 1) * s, y0 + 2, x0 + (k + 1) * s, y0 + 2 - heights[k]) for k in range(10)],
    text(x0 + s, y0 - heights[0] - 8, "$2,000", cls="s"),
    text(x0 + 10 * s, y0 - heights[9] - 8, "$6,500", cls="s"),
    text(x0 + 5 * s, y0 - 150, "Base A = $2,000 plus gradient G = $500 per year", cls="s"),
    text(x0 + 5 * s, y0 - 134, "The gradient starts in year 2: G in year 2, 2G in year 3, …", cls="s"),
)

# 4. Unequal lives: A (5-yr life, repeated twice) vs B (10-yr life)
def life_bar(y, x0, step, n, label, repeat=1):
    parts = [text(x0 - 12, y + 5, label, "end", "s")]
    for r in range(repeat):
        xa = x0 + r * n * step
        parts += [line(xa, y, xa + n * step, y), line(xa, y - 7, xa, y + 7, "thin"), line(xa + n * step, y - 7, xa + n * step, y + 7, "thin")]
        parts.append(text(xa + n * step / 2, y - 12, f"{n}-year life", cls="s"))
    return "\n".join(parts)


x0, s = 130, 30
FIGURES["les-unequal-lives.svg"] = svg(
    470, 210,
    life_bar(60, x0, s, 5, "Pump A", repeat=2),
    life_bar(120, x0, s, 10, "Pump B"),
    timeline(x0, 170, s, 10, [str(k) if k % 5 == 0 else "" for k in range(11)]),
    text(x0 + 5 * s, 205, "One life cycle of each in AW gives the same answer as 10 years", cls="s"),
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")


if __name__ == "__main__":
    main()
