"""Contrast of every text color of the pilot's watermarked pages on the PILOT watermark (translations/id;
ID-P, 2026-11-26). WCAG 2.1 contrast ratio (relative luminance, 1.4.3): at least 4.5:1 required.

Usage: python -I tools/watermark_contrast.py

Text colors: black (running text), the palette's garnet, slate and slateB (links, labels, headings;
book/opchem-print.sty), and the cover's brown (book/cover/cover_inter.tex). The watermark color is
strings_id.WATERMARK_COLOR, drawn opaque (the worst case: text sitting wholly on the mark). Exit code
1 if any ratio is below 4.5.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import strings_id as S  # noqa: E402


def lum(hexrgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hexrgb[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


sty = open(os.path.join(ROOT, "book", "opchem-print.sty"), encoding="utf-8").read()
cover = open(os.path.join(ROOT, "book", "cover", "cover_inter.tex"), encoding="utf-8").read()
palette = dict(re.findall(r"\\definecolor\{(\w+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}", sty + cover))
texts = {"black": "000000"}
for name in ("garnet", "slate", "slateB", "coverbrown"):
    texts[name] = palette[name]
mark = S.WATERMARK_COLOR
bad = 0
print("watermark %s; on white %.2f:1 (how visible the mark is)" % (mark, ratio(mark, "FFFFFF")))
for name, c in texts.items():
    r = ratio(c, mark)
    ok = r >= 4.5
    bad += not ok
    print("%-10s %s on the mark %5.2f:1 (on white %5.2f:1)  %s" % (name, c, r, ratio(c, "FFFFFF"), "PASS" if ok else "FAIL"))
sys.exit(1 if bad else 0)
