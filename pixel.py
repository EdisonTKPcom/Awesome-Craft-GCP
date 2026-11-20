#!/usr/bin/env python3
"""Teal pipeline-room pixel banner for Awesome Craft GCP. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#e6f0f4"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Cool machine-room dusk, no brand marks
sky = ["#0e141c", "#121820", "#162028", "#1a2830", "#1e3038", "#243840", "#2a4048"]
for i, c in enumerate(sky):
    r(0, i * 4, W, 4, c)
r(0, 22, W, 2, "#4aa0a8")
r(0, 24, W, 2, "#2a6068")
r(0, 26, W, 8, "#101418")
r(0, 26, W, 1, "#243038")

title = "CRAFT GCP"
tx, ty = 30, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e6f0f4")

# Distant cube-cluster silhouettes, not a logo
for i, x in enumerate(range(5, 96, 7)):
    h = 2 + (i * 3) % 5
    r(x, 22 - h, 3, h, "#141c24")
    if i % 2 == 0:
        r(x + 1, 22 - h + 1, 1, 1, "#5ec8c4", "led")
    if i % 3 == 0:
        r(x + 1, 22 - 2, 1, 1, "#e0b070", "led2")

# Workbench
r(2, 26, 96, 2, "#2a3438")
r(2, 28, 96, 5, "#12161a")
r(2, 28, 96, 1, "#3a5054")

# Left: data pipes
r(6, 13, 24, 13, "#101418")
r(6, 13, 24, 1, "#5ec8c4")
r(8, 17, 20, 1, "#2a8f8a", "sweep")
r(8, 19, 14, 1, "#4aa0a8", "led")
r(12, 21, 16, 1, "#e0b070", "glow")
r(8, 23, 10, 1, "#7ec8c4", "led2")
r(8, 16, 1, 8, "#1a3034")
r(27, 16, 1, 8, "#1a3034")

# Centre: query grid / notebook
r(34, 13, 32, 13, "#101418")
r(34, 13, 32, 1, "#e0b070")
for y in range(16, 25, 2):
    for x in range(36, 64, 3):
        col = "#3dbea0" if (x + y) % 9 == 0 else "#1a242c"
        cls = "glow" if (x + y) % 9 == 0 else None
        r(x, y, 2, 1, col, cls)

# Right: a small cluster of compute cubes
r(70, 13, 24, 13, "#101418")
r(70, 13, 24, 1, "#7ea8d8")
r(73, 16, 5, 5, "#1a242c")
r(80, 16, 5, 5, "#1a242c")
r(76, 20, 5, 5, "#1a242c")
r(74, 17, 2, 2, "#5ec8c4", "led")
r(81, 17, 2, 2, "#e0b070", "led2")
r(77, 21, 2, 2, "#7ea8d8", "glow")
r(86, 22, 5, 2, "#2a8f8a", "sweep")

# Ceiling ticks
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#5ec8c4", "#7ea8d8", "#e0b070", "#4aa0a8"][i % 4]
    r(x, 8, 1, 1, col, cls)

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#c8d8dc">'
    f"&gt; open tools, the cloud services are not"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-gcp.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
