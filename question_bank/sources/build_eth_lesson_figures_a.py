"""Diagram for the Ethics lessons, part 2 (content/lessons/02-2-licensure.md).

    python question_bank/sources/build_eth_lesson_figures_a.py
"""

from pathlib import Path

from svg import arrow, rect, svg, text

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "eth"
FIGURES = {}

steps = [
    ("ABET degree", "(typically 4 years)"),
    ("FE exam", "→ Engineer Intern"),
    ("Experience", "(about 4 years)"),
    ("PE exam", "(your discipline)"),
    ("PE license", "(state board)"),
]
w, gap, x0, y0, h = 118, 26, 10, 40, 64
parts = []
for i, (title, sub) in enumerate(steps):
    x = x0 + i * (w + gap)
    fill = "#dce8f6" if i == len(steps) - 1 else "#f6f6f6"
    parts += [rect(x, y0, w, h, fill), text(x + w / 2, y0 + 28, title), text(x + w / 2, y0 + 48, sub, cls="s")]
    if i < len(steps) - 1:
        parts.append(arrow(x + w + 2, y0 + h / 2, x + w + gap - 2, y0 + h / 2, 1.4))
parts.append(text(x0 + (5 * w + 4 * gap) / 2, 136, "Typical path; requirements vary by state.", cls="s"))
FIGURES["les-licensure-path.svg"] = svg(x0 * 2 + 5 * w + 4 * gap, 150, *parts)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figure(s) to {OUT}")
