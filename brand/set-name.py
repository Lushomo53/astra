#!/usr/bin/env python3
"""Change the name of the fifth design.

    pip install fonttools brotli uharfbuzz
    python3 brand/set-name.py "Sankanya"

Draws the name in Manrope ExtraBold, writes it to brand/name.js and renames the
four downloads (<Name>-word.svg, -mark.svg, -icon.svg and .png). The symbol,
colours and page do not change. Text about where the name comes from is in
brand/brand.js and has to be edited by hand.
"""
import io
import json
import re
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
TRACKING = -130  # font units; same spacing as the earlier Taylo wordmark

if len(sys.argv) != 2 or not re.fullmatch(r"[A-Za-z]+", sys.argv[1]):
    sys.exit("Usage: set-name.py NAME (letters only)")
name = sys.argv[1]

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

name_file = ROOT / "brand/name.js"
old = re.search(r'name = "(\w+)"', name_file.read_text())[1]
for suffix in ("-word.svg", "-mark.svg", "-icon.svg", ".png"):
    source = ROOT / (old + suffix)
    if source.exists():
        source.rename(ROOT / (name + suffix))
(ROOT / f"{name}-word.svg").write_text(word)
name_file.write_text(
    "// Written by set-name.py. Run that to change the name.\n"
    f"export const name = {json.dumps(name)};\n"
    f"export const word =\n  {json.dumps(word)};\n"
)
print(f"{old} -> {name}")
