"""Small helpers for FE-style line drawings: black outlines, light fluid fills,
hatched walls and ground, dimension lines with arrowheads, plain labels."""

WATER = "#d6e6f5"
OIL = "#f2e2b0"
MERCURY = "#a9adb3"
AIR = "#ffffff"
STEEL = "#e4e4e4"

STYLE = """
<style>
  .o { fill: none; stroke: #111; stroke-width: 1.6; }
  .thin { fill: none; stroke: #111; stroke-width: 1; }
  .dash { fill: none; stroke: #111; stroke-width: 1.1; stroke-dasharray: 7 4; }
  .dim { fill: none; stroke: #111; stroke-width: 0.9; }
  text { font-family: Arial, Helvetica, sans-serif; font-size: 14px; fill: #111; }
  text.i { font-style: italic; }
  text.s { font-size: 12px; }
</style>
<defs>
  <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
    <path d="M0,1 L10,5 L0,9 z" fill="#111"/>
  </marker>
  <pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="8" stroke="#111" stroke-width="1"/>
  </pattern>
</defs>
"""


def svg(width, height, *parts, left=0):
    """An SVG drawing. `left` adds room to the left of x = 0 for labels."""
    body = "\n".join(parts)
    w = width + left
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-left} 0 {w} {height}" '
        f'width="{w}" height="{height}">\n{STYLE}\n<rect x="{-left}" width="{w}" height="{height}" fill="#fff"/>\n{body}\n</svg>\n'
    )


def rect(x, y, w, h, fill="none", cls="o"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" class="{cls}" style="fill:{fill}"/>'


def fill(x, y, w, h, color):
    """A fluid region with no outline."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:{color};stroke:none"/>'


def poly(points, color="none", cls="o"):
    pts = " ".join(f"{x},{y}" for x, y in points)
    return f'<polygon points="{pts}" class="{cls}" style="fill:{color}"/>'


def path(d, cls="o", color="none"):
    return f'<path d="{d}" class="{cls}" style="fill:{color}"/>'


def line(x1, y1, x2, y2, cls="o"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"/>'


def arrow(x1, y1, x2, y2, width=1.6):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#111" '
            f'stroke-width="{width}" marker-end="url(#a)"/>')


def text(x, y, s, anchor="middle", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}"{c}>{s}</text>'


def hatch(x, y, w, h):
    """Hatched solid (ground, wall, support)."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:url(#hatch);stroke:none"/>'


def surface(x, y, size=9):
    """Free-surface symbol: an inverted triangle with two short lines under it."""
    return "\n".join([
        poly([(x - size, y - size * 1.4), (x + size, y - size * 1.4), (x, y)], "#fff", "thin"),
        line(x - size * 0.8, y + 4, x + size * 0.8, y + 4, "thin"),
        line(x - size * 0.45, y + 8, x + size * 0.45, y + 8, "thin"),
    ])


def vdim(x, y1, y2, label, side="right", ext=None):
    """Vertical dimension line from y1 to y2 at x, with arrowheads and a label."""
    parts = [f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>']
    if ext is not None:
        for y in (y1, y2):
            parts.append(line(ext, y, x + (5 if x > ext else -5), y, "dim"))
    tx = x + 8 if side == "right" else x - 8
    parts.append(text(tx, (y1 + y2) / 2 + 5, label, "start" if side == "right" else "end"))
    return "\n".join(parts)


def hdim(y, x1, x2, label, below=False, ext=None):
    parts = [f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" class="dim" marker-start="url(#a)" marker-end="url(#a)"/>']
    if ext is not None:
        for x in (x1, x2):
            parts.append(line(x, ext, x, y + (5 if y > ext else -5), "dim"))
    parts.append(text((x1 + x2) / 2, y + (18 if below else -7), label))
    return "\n".join(parts)
