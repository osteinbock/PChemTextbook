"""SVG of a Chinese TikZ figure for the HTML edition, from its LuaLaTeX PDF (translations/zh; ZH-P, 2026-11-26).

Usage: python -I tools/pdf2svg_zh.py <figure.pdf> <figure.svg>

The English and Spanish builds make the SVG with XeLaTeX and dvisvgm (text kept as text, fonts as WOFF2).
XeLaTeX has no per-character font fallback without xeCJK (not installed in this MiKTeX), so the Chinese
labels would be missing there. This tool draws page 1 of the LuaLaTeX PDF (which has the Noto SC
fallback) as SVG with PyMuPDF, text as outlines: the figure looks the same as in print and needs no
font on the reader's machine. The figure's text alternative is its alt text and long description in
the HTML page, as for every figure; the SVG is an <img>.
"""
import sys

import pymupdf

pdf, svg = sys.argv[1], sys.argv[2]
doc = pymupdf.open(pdf)
data = doc[0].get_svg_image(text_as_path=True)
with open(svg, "w", encoding="utf-8") as f:
    f.write(data)
print("pdf2svg_zh: %s -> %s (%d bytes)" % (pdf, svg, len(data)))
