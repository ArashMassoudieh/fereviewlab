"""Diagrams used in the Fluid Mechanics lessons (content/lessons/08-*.md).

    python question_bank/sources/build_flm_lesson_figures.py
"""

import math
from pathlib import Path

from svg import (MERCURY, OIL, STEEL, WATER, arrow, fill, hatch, hdim, line, path, poly, rect, surface,
                 svg, text, vdim)

OUT = Path(__file__).resolve().parents[2] / "static" / "figures" / "flm"
FIGURES = {}

# Pressure prism on a vertical rectangular gate (trapezoidal pressure distribution)
FIGURES["les-pressure-prism.svg"] = svg(
    540, 260,
    fill(40, 40, 160, 190, WATER), line(40, 40, 200, 40, "thin"), surface(90, 40), line(40, 230, 200, 230),
    hatch(200, 20, 16, 60), line(200, 20, 200, 80), hatch(200, 190, 16, 50), line(200, 190, 200, 240),
    rect(200, 80, 8, 110, STEEL), text(120, 140, "Water", cls="s"),
    # pressure diagram to the right of the gate
    poly([(230, 80), (280, 80), (330, 190), (230, 190)], "#eef3fb", "thin"),
    arrow(280, 92, 232, 92, 1), arrow(293, 120, 232, 120, 1), arrow(306, 150, 232, 150, 1), arrow(320, 178, 232, 178, 1),
    text(285, 74, "γh₁", "start"), text(335, 196, "γh₂", "start"),
    arrow(380, 153, 334, 153), text(388, 150, "F", "start", "i"), text(388, 166, "(through the prism's", "start", "s"),
    text(388, 180, "centroid)", "start", "s"),
    vdim(20, 40, 80, "h₁", side="left"), vdim(20, 40, 190, "", side="left"), text(12, 140, "h₂", "end"),
    left=20,
)

# Inclined rectangular gate, top edge at the free surface
th = math.radians(60)
x0, y0, L = 120, 50, 170
x1, y1 = x0 + L * math.cos(th), y0 + L * math.sin(th)
FIGURES["les-inclined-gate.svg"] = svg(
    440, 260,
    poly([(30, 50), (x0, 50), (x1, y1), (30, y1)], WATER, "thin"),
    line(30, 50, x0 + 40, 50, "thin"), surface(70, 50), line(30, y1, x1 + 40, y1),
    line(x0, y0, x1, y1), line(x0 + 5, y0 - 3, x1 + 5, y1 - 3), path(f"M{x0},{y0} L{x0 + 5},{y0 - 3} L{x1 + 5},{y1 - 3} L{x1},{y1}", "o", STEEL),
    hatch(x1, y1 - 2, 60, 14),
    path(f"M{x1 - 40},{y1} A40,40 0 0,1 {x1 - 40 * math.cos(th) + 0.1},{y1 - 40 * math.sin(th)}", "thin"),
    text(x1 - 52, y1 - 12, "60°", "end"),
    text(x0 + L / 2 * math.cos(th) + 30, y0 + L / 2 * math.sin(th), "L = 3 m", "start"),
    text(80, 150, "Water", cls="s"), text(300, 240, "Gate width b = 1 m (into page)", cls="s"),
    line(x0 + L * 2 / 3 * math.cos(th) - 60, y0 + L * 2 / 3 * math.sin(th) + 35,
         x0 + L * 2 / 3 * math.cos(th) - 2, y0 + L * 2 / 3 * math.sin(th) + 1, "thin"),
    arrow(x0 + L * 2 / 3 * math.cos(th) - 60, y0 + L * 2 / 3 * math.sin(th) + 35,
          x0 + L * 2 / 3 * math.cos(th) - 4, y0 + L * 2 / 3 * math.sin(th) + 2),
    text(x0 + L * 2 / 3 * math.cos(th) - 66, y0 + L * 2 / 3 * math.sin(th) + 45, "F", "end", "i"),
)

# Quarter-circle gate, center at the free surface, water above the arc
cx, cy, R = 110, 50, 150
FIGURES["les-curved-gate.svg"] = svg(
    420, 260,
    path(f"M{cx},{cy} L{cx},{cy + R} A{R},{R} 0 0,0 {cx + R},{cy} Z", "thin", WATER),
    fill(20, cy, cx - 20, R, WATER),
    path(f"M{cx},{cy + R} A{R},{R} 0 0,0 {cx + R},{cy}", "o"),
    line(20, cy, cx + R + 30, cy, "thin"), surface(60, cy),
    line(20, cy + R, cx, cy + R), hatch(20, cy + R, cx - 20, 14),
    '<circle cx="110" cy="50" r="3" fill="#111"/>', text(cx - 6, cy - 8, "O", "end"),
    line(cx, cy, cx + R * math.cos(math.radians(40)), cy + R * math.sin(math.radians(40)), "dim"),
    text(cx + 50, cy + 52, "R = 2 m", "start"),
    text(cx + 40, cy + 110, "Water", cls="s"),
    text(cx + R + 10, cy + R - 10, "Dry side", "start", "s"),
    text(210, 250, "Gate width = 3 m (into page)", cls="s"),
)

# Siphon
FIGURES["les-siphon.svg"] = svg(
    480, 300,
    path("M20,60 L20,200 L170,200 L170,60"), fill(21, 90, 148, 109, WATER), line(20, 90, 170, 90, "thin"), surface(50, 90),
    text(60, 180, "1", "middle", "i"),
    path("M120,150 L120,40 Q120,22 140,22 L300,22 Q320,22 320,40 L320,250", "o"),
    path("M132,150 L132,44 Q132,34 142,34 L298,34 Q308,34 308,44 L308,250", "o"),
    text(220, 16, "2 (crest)", "middle", "i"),
    arrow(314, 255, 314, 285), text(330, 278, "3 (free jet)", "start", "i"),
    line(320, 90, 420, 90, "dim"), line(320, 250, 420, 250, "dim"), line(320, 28, 420, 28, "dim"),
    vdim(420, 28, 90, "1.5 m"), vdim(420, 90, 250, "4 m"),
    text(95, 230, "d = 50 mm", cls="s"),
)

# Pump system with EGL and HGL
FIGURES["les-egl-pump.svg"] = svg(
    540, 290,
    path("M20,150 L20,250 L120,250 L120,150"), fill(21, 170, 98, 79, WATER), line(20, 170, 120, 170, "thin"), surface(50, 170),
    fill(120, 228, 120, 14, WATER), line(120, 228, 240, 228), line(120, 242, 240, 242),
    '<circle cx="256" cy="235" r="16" class="o" style="fill:#fff"/>', text(256, 240, "P"),
    fill(272, 228, 140, 14, WATER), path("M272,228 L412,228 L412,90"), path("M272,242 L426,242 L426,90"),
    path("M400,40 L400,110 L520,110 L520,40"), fill(401, 60, 118, 49, WATER), line(400, 60, 520, 60, "thin"), surface(480, 60),
    # EGL (dashed) and HGL (solid)
    line(20, 170, 120, 172, "dash"), line(120, 172, 240, 182, "dash"), line(240, 182, 240, 40, "dash"),
    line(240, 40, 400, 52, "dash"), line(400, 52, 400, 60, "dash"),
    line(120, 186, 240, 196, "thin"), line(272, 54, 400, 64, "thin"),
    text(180, 168, "EGL", "middle", "s"), text(180, 212, "HGL", "middle", "s"),
    text(320, 38, "EGL", "middle", "s"), text(320, 80, "HGL", "middle", "s"),
    text(248, 110, "pump adds h_p", "start", "s"),
    text(70, 270, "Entrance loss: small drop", cls="s"), text(460, 128, "Exit: EGL meets", cls="s"), text(460, 142, "the water surface", cls="s"),
)

# Pipes in parallel
FIGURES["les-parallel-pipes.svg"] = svg(
    500, 200,
    fill(20, 94, 80, 16, WATER), line(20, 94, 100, 94), line(20, 110, 100, 110), arrow(30, 102, 70, 102), text(55, 86, "Q = 0.2 m³/s"),
    '<circle cx="104" cy="102" r="5" fill="#111"/>', text(104, 130, "J₁", "middle", "i"),
    path("M104,102 L150,40 L350,40 L396,102", "o"), path("M104,102 L150,170 L350,170 L396,102", "o"),
    text(250, 32, "Pipe 1: L = 300 m, D = 0.20 m, f = 0.020"), text(250, 192, "Pipe 2: L = 500 m, D = 0.25 m, f = 0.020"),
    '<circle cx="396" cy="102" r="5" fill="#111"/>', text(396, 130, "J₂", "middle", "i"),
    fill(400, 94, 80, 16, WATER), line(400, 94, 480, 94), line(400, 110, 480, 110), arrow(420, 102, 460, 102),
    arrow(220, 40, 270, 40, 1.2), arrow(220, 170, 270, 170, 1.2),
)

# Horizontal 90-degree bend with control volume
FIGURES["les-bend.svg"] = svg(
    460, 320,
    fill(20, 200, 200, 50, WATER), path("M220,200 Q290,200 290,130 L340,130 Q340,250 220,250 Z", "thin", WATER), fill(290, 20, 50, 110, WATER),
    path("M20,200 L220,200 Q290,200 290,130 L290,20"), path("M20,250 L220,250 Q340,250 340,130 L340,20"),
    path("M60,190 L60,262 L355,262 L355,60 L280,60 L280,190 Z", "dash"),
    text(200, 280, "Control volume", "middle", "s"),
    arrow(20, 225, 58, 225), text(18, 214, "p₁A₁", "start", "s"),
    arrow(315, 22, 315, 58), text(345, 40, "p₂A₂", "start", "s"),
    arrow(110, 225, 160, 225, 1.2), text(135, 215, "V₁", "middle", "i"),
    arrow(315, 120, 315, 80, 1.2), text(300, 100, "V₂", "end", "i"),
    arrow(400, 230, 360, 230), text(404, 234, "R_x", "start", "i"),
    arrow(400, 290, 400, 266), text(404, 300, "R_y", "start", "i"),
    text(150, 160, "Plan view (horizontal plane)", "middle", "s"),
)

# Inclined manometer
FIGURES["les-inclined-manometer.svg"] = svg(
    460, 210,
    rect(30, 60, 60, 120, "#fff"), fill(31, 120, 58, 59, OIL), line(30, 120, 90, 120, "thin"),
    line(60, 30, 60, 60, "thin"), text(66, 40, "p (air)", "start", "s"),
    line(90, 168, 400, 55), line(90, 180, 404, 66), fill(90, 168, 0, 0, OIL),
    poly([(90, 168), (300, 91), (304, 102), (90, 180)], OIL, "thin"),
    line(300, 91, 304, 102, "thin"), text(410, 55, "open", "start", "s"),
    line(90, 174, 160, 174, "dim"), path("M150,174 A60,60 0 0,0 146,154", "thin"), text(166, 168, "θ = 20°", "start"),
    text(250, 100, "L = 120 mm (measured along the tube)", "middle", "s"),
    text(60, 200, "Gauge liquid SG = 0.80", cls="s"),
)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in FIGURES.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(FIGURES)} lesson figures")
