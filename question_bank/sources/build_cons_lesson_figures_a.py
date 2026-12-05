"""Diagrams for Construction Engineering lesson parts 1-2 (content/lessons/14-1, 14-2).

    python question_bank/sources/build_cons_lesson_figures_a.py
"""

from pathlib import Path

from svg import arrow, line, rect, svg, text

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "cons"
FIGURES = {}
BLUE = "#2f6db5"
RED = "#b5452f"
BOX = "#f3f6fb"


def colored_line(x1, y1, x2, y2, color, width=1.6, dash=""):
    extra = f";stroke-dasharray:{dash}" if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke:{color};stroke-width:{width}{extra}"/>'


def node(cx, cy, label, w=104, h=30, fill=BOX):
    return [rect(cx - w / 2, cy - h / 2, w, h, fill), text(cx, cy + 5, label, cls="s")]


# ---------------------------------------------------------------------
# Delivery methods: contract lines
# ---------------------------------------------------------------------
parts = []
panels = [
    ("Design-bid-build", 130),
    ("Design-build", 380),
    ("CM at risk", 630),
]
for title, cx in panels:
    parts.append(text(cx, 24, title))
    parts += node(cx, 62, "Owner", fill="#e8eef8")

# DBB: owner to designer and contractor; designer-contractor communication only
cx = 130
parts += node(cx - 62, 150, "Designer") + node(cx + 62, 150, "Contractor")
parts += [line(cx - 10, 77, cx - 62, 135), line(cx + 10, 77, cx + 62, 135),
          line(cx - 10, 150, cx + 10, 150, "dash")]
parts += node(cx + 62, 215, "Subcontractors", w=110)
parts += [line(cx + 62, 165, cx + 62, 200)]

# DB: owner to design-builder; design-builder to designer and subs
cx = 380
parts += node(cx, 130, "Design-builder", w=120)
parts += [line(cx, 77, cx, 115)]
parts += node(cx - 62, 205, "Designer") + node(cx + 62, 205, "Subcontractors", w=110)
parts += [line(cx - 10, 145, cx - 62, 190), line(cx + 10, 145, cx + 62, 190)]

# CMAR: owner to designer and CM; CM to trades
cx = 630
parts += node(cx - 62, 150, "Designer") + node(cx + 62, 150, "CM (GMP)")
parts += [line(cx - 10, 77, cx - 62, 135), line(cx + 10, 77, cx + 62, 135),
          line(cx - 10, 150, cx + 10, 150, "dash")]
parts += node(cx + 62, 215, "Trade contractors", w=120)
parts += [line(cx + 62, 165, cx + 62, 200)]

parts += [line(250, 262, 290, 262), text(298, 266, "contract", "start", "s"),
          line(390, 262, 430, 262, "dash"), text(438, 266, "communication only", "start", "s")]
FIGURES["les-admin-delivery.svg"] = svg(760, 280, *parts)

# ---------------------------------------------------------------------
# Line types
# ---------------------------------------------------------------------
parts = []
x1, x2, xl = 40, 300, 330
rows = [
    ("visible edge (thick solid)", 40),
    ("hidden edge (short dashes)", 85),
    ("centerline (long–short dash)", 130),
    ("cutting plane (section A–A)", 175),
    ("dimension line", 225),
    ("break line", 270),
]
parts.append('<line x1="40" y1="40" x2="300" y2="40" style="stroke:#111;stroke-width:3"/>')
parts.append('<line x1="40" y1="85" x2="300" y2="85" style="stroke:#111;stroke-width:1.4;stroke-dasharray:8 5"/>')
parts.append('<line x1="40" y1="130" x2="300" y2="130" style="stroke:#111;stroke-width:1;stroke-dasharray:26 5 5 5"/>')
parts.append('<line x1="60" y1="175" x2="280" y2="175" style="stroke:#111;stroke-width:2.6;stroke-dasharray:30 6 6 6 6 6"/>')
parts += [arrow(60, 175, 60, 155, 2.2), arrow(280, 175, 280, 155, 2.2),
          text(48, 160, "A", "end"), text(292, 160, "A", "start")]
parts += [f'<line x1="{x1}" y1="225" x2="{x2}" y2="225" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>',
          line(x1, 212, x1, 238, "thin"), line(x2, 212, x2, 238, "thin"), text(170, 218, "24′-6″", cls="s")]
parts.append('<path d="M 40 270 L 150 270 L 160 256 L 175 284 L 185 270 L 300 270" class="thin"/>')
for label, y in rows:
    parts.append(text(xl, y + 5, label, "start", "s"))
FIGURES["les-dwg-lines.svg"] = svg(540, 300, *parts)

# ---------------------------------------------------------------------
# AON network with ES/EF/LS/LF
# ---------------------------------------------------------------------
acts = {
    "A": (3, 0, 3, 0, 3), "B": (5, 3, 8, 5, 10), "C": (7, 3, 10, 3, 10),
    "D": (4, 8, 12, 12, 16), "E": (6, 10, 16, 10, 16), "F": (3, 16, 19, 16, 19),
}
pos = {"A": (40, 130), "B": (200, 50), "C": (200, 210), "D": (360, 50), "E": (360, 210), "F": (520, 130)}
crit = {"AC", "CE", "EF"}
bw, bh = 92, 60
parts = []
for a, b in ["AB", "AC", "BD", "BE", "CE", "DF", "EF"]:
    (xa, ya), (xb, yb) = pos[a], pos[b]
    y1, y2 = ya + bh / 2, yb + bh / 2
    if a + b in crit:
        parts.append(f'<line x1="{xa + bw}" y1="{y1}" x2="{xb - 2}" y2="{y2}" style="stroke:{RED};stroke-width:1.9" marker-end="url(#a)"/>')
    else:
        parts.append(arrow(xa + bw, y1, xb - 2, y2))
for k, (x, y) in pos.items():
    d, es, ef, ls, lf = acts[k]
    border = RED if k in "ACEF" else "#111"
    width = 2.4 if k in "ACEF" else 1.6
    parts.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" style="fill:{BOX};stroke:{border};stroke-width:{width}"/>')
    parts += [line(x, y + 18, x + bw, y + 18, "thin"), line(x, y + bh - 18, x + bw, y + bh - 18, "thin"),
              text(x + 6, y + 14, str(es), "start", "s"), text(x + bw - 6, y + 14, str(ef), "end", "s"),
              text(x + 6, y + bh - 4, str(ls), "start", "s"), text(x + bw - 6, y + bh - 4, str(lf), "end", "s"),
              text(x + bw / 2, y + 35, f"{k}   {d} d", cls="s")]
# key
kx, ky = 40, 270
parts.append(f'<rect x="{kx}" y="{ky}" width="{bw}" height="{bh}" style="fill:#fff;stroke:#111;stroke-width:1.2"/>')
parts += [line(kx, ky + 18, kx + bw, ky + 18, "thin"), line(kx, ky + bh - 18, kx + bw, ky + bh - 18, "thin"),
          text(kx + 6, ky + 14, "ES", "start", "s"), text(kx + bw - 6, ky + 14, "EF", "end", "s"),
          text(kx + 6, ky + bh - 4, "LS", "start", "s"), text(kx + bw - 6, ky + bh - 4, "LF", "end", "s"),
          text(kx + bw / 2, ky + 35, "name, duration", cls="s"),
          text(kx + bw + 16, ky + 26, "Key", "start"),
          colored_line(kx + bw + 120, ky + 30, kx + bw + 160, ky + 30, RED, 2.6),
          text(kx + bw + 168, ky + 34, "critical path A–C–E–F (19 days)", "start", "s")]
FIGURES["les-sched-network.svg"] = svg(640, 345, *parts)

# ---------------------------------------------------------------------
# Relationship types
# ---------------------------------------------------------------------
parts = []
rows = [("FS", "finish-to-start"), ("SS", "start-to-start"), ("FF", "finish-to-finish"), ("SF", "start-to-finish")]
for i, (code, name) in enumerate(rows):
    y = 30 + i * 75
    parts += [text(20, y + 22, code, "start"), text(20, y + 40, name, "start", "s")]
    if code == "FS":
        ax, bx = 150, 290
    elif code == "SS":
        ax, bx = 150, 190
    elif code == "FF":
        ax, bx = 150, 210
    else:
        ax, bx = 230, 120
    parts += [rect(ax, y, 120, 18, "#dfe8f5"), text(ax + 60, y + 14, "A", cls="s"),
              rect(bx, y + 32, 120, 18, "#f5e3d0"), text(bx + 60, y + 46, "B", cls="s")]
    if code == "FS":
        parts.append(f'<path d="M {ax + 120} {y + 9} H {ax + 132} V {y + 41} H {bx - 3}" class="thin" marker-end="url(#a)"/>')
    elif code == "SS":
        parts.append(f'<path d="M {ax} {y + 9} H {ax - 12} V {y + 41} H {bx - 3}" class="thin" marker-end="url(#a)"/>')
    elif code == "FF":
        parts.append(f'<path d="M {ax + 120} {y + 9} H {bx + 132} V {y + 41} H {bx + 123}" class="thin" marker-end="url(#a)"/>')
    else:
        parts.append(f'<path d="M {ax} {y + 9} H {ax - 6} V {y + 26} H {bx + 132} V {y + 41} H {bx + 123}" class="thin" marker-end="url(#a)"/>')
FIGURES["les-sched-relations.svg"] = svg(460, 320, *parts)

# ---------------------------------------------------------------------
# Resource histograms
# ---------------------------------------------------------------------
parts = []
scale = 14  # px per worker
for title, x0, profile in [("Early start", 60, [12, 12, 12, 2, 2, 2]), ("Leveled (Y delayed 3 days)", 360, [7] * 6)]:
    y0 = 230
    parts += [arrow(x0, y0, x0 + 230, y0), arrow(x0, y0, x0, y0 - 200), text(x0 + 115, y0 + 60, title)]
    for i, n in enumerate(profile):
        parts.append(rect(x0 + 10 + i * 34, y0 - n * scale, 34, n * scale, "#cfe0f3"))
        parts.append(text(x0 + 27 + i * 34, y0 + 18, str(i + 1), cls="s"))
    for n in (0, 4, 8, 12):
        parts += [line(x0 - 4, y0 - n * scale, x0, y0 - n * scale, "thin"),
                  text(x0 - 8, y0 - n * scale + 4, str(n), "end", "s")]
    parts.append(text(x0 + 220, y0 + 36, "day", "end", "s"))
    parts.append(text(x0 - 30, y0 - 205, "workers", "start", "s"))
FIGURES["les-sched-histogram.svg"] = svg(640, 300, *parts)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} figures to {OUT}")
