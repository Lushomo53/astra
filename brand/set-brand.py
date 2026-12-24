#!/usr/bin/env python3
"""Change the name or the symbol of the fifth design.

    pip install fonttools brotli uharfbuzz cairosvg
    python3 brand/set-brand.py --name Salizz
    python3 brand/set-brand.py --logo path/to/symbol.svg

--name draws the name in Manrope ExtraBold. --logo takes an SVG with a
"0 0 100 100" viewBox and one path. Both rewrite brand/identity.js and the four
downloads (<Name>-word.svg, -mark.svg, -icon.svg and .png). The text about the
name and symbol is in brand/brand.js and has to be edited by hand.
"""
import argparse
import io
import json
import re
from pathlib import Path

import cairosvg
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
TRACKING = -130  # font units; same spacing as the earlier Taylo wordmark

BG, INK = "#ffeb8b", "#213b29"

parser = argparse.ArgumentParser()
parser.add_argument("--name")
parser.add_argument("--logo", type=Path)
args = parser.parse_args()

identity = ROOT / "brand/identity.js"
current = dict(re.findall(r"export const (\w+) =\s+(\".*\");", identity.read_text()))
old = json.loads(current["name"])
name = args.name or old
if not re.fullmatch(r"[A-Za-z]+", name):
    parser.error("the name can only have letters")
if args.logo:
    svg = args.logo.read_text()
    shapes = re.findall(r'<path[^>]*\sd="([^"]+)"', svg)
    if len(shapes) != 1 or 'viewBox="0 0 100 100"' not in svg:
        parser.error('the logo needs one path and viewBox="0 0 100 100"')
    shape = f'<path fill-rule="evenodd" d="{shapes[0]}"/>'
else:
    shape = re.search(r"<path.*/>", json.loads(current["mark"]))[0]

font_file = next(ROOT.glob("assets/manrope-latin-wght-normal-*.woff2"))
font = instantiateVariableFont(TTFont(font_file), {"wght": 800})
font.flavor = None
buffer = io.BytesIO()
font.save(buffer)

text = hb.Buffer()
text.add_str(name)
text.guess_segment_properties()
hb.shape(hb.Font(hb.Face(buffer.getvalue())), text)

glyphs = font.getGlyphSet()
x, paths = 0, []
for info, pos in zip(text.glyph_infos, text.glyph_positions):
    pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.0f}")
    glyphs[font.getGlyphName(info.codepoint)].draw(pen)
    paths.append(f'<path transform="translate({x} 0)" d="{pen.getCommands()}"/>')
    x += pos.x_advance + TRACKING
word = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-70 -1660 {x - TRACKING + 140} 2240">'
    f'<g transform="scale(1 -1)">{"".join(paths)}</g></svg>'
)

mark = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{shape}</svg>'
icon = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
    f'<rect width="100" height="100" rx="23" fill="{BG}"/>'
    f'<g transform="translate(14 14) scale(.72)" fill="{INK}">{shape}</g></svg>'
)

for suffix in ("-word.svg", "-mark.svg", "-icon.svg", ".png"):
    (ROOT / (old + suffix)).unlink(missing_ok=True)
(ROOT / f"{name}-word.svg").write_text(word)
(ROOT / f"{name}-mark.svg").write_text(mark)
(ROOT / f"{name}-icon.svg").write_text(icon)
cairosvg.svg2png(icon.encode(), write_to=str(ROOT / f"{name}.png"), output_width=512, output_height=512)
identity.write_text(
    "// Written by set-brand.py. Run that to change the name or symbol.\n"
    f"export const name = {json.dumps(name)};\n"
    f"export const word =\n  {json.dumps(word)};\n"
    f"export const mark =\n  {json.dumps(mark)};\n"
)
print(f"{old} -> {name}")
