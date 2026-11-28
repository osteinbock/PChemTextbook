"""WCAG 2.1 contrast of the book's text colors on the PILOT mark (translations/zh; ZH-P, 2026-11-26).

Usage: python -I tools/contrast_zh.py [MARK_HEX]
The PILOT watermark (opchem-zh.sty, print; postprocess_zh.py, HTML start page) sits behind text; the
shared brief requires that no text it sits behind falls below 4.5:1. Prints the contrast of every
text color of the book (book/opchem-print.sty, book/opchem.css) on the mark's color and on white,
and exits 1 if any is below 4.5:1 on the mark.
"""
import sys


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


MARK = sys.argv[1] if len(sys.argv) > 1 else "E8E8E8"
TEXT = {"black": "000000", "slate (body text)": "2C2A29", "slateB (secondary text)": "565554",
        "garnet (headings, terms, links)": "782F40", "cover brown": "672E17"}
bad = 0
for name, c in TEXT.items():
    r = ratio(c, MARK)
    bad += r < 4.5
    print("%-34s #%s  on mark #%s: %5.2f:1   on white: %5.2f:1%s"
          % (name, c, MARK, r, ratio(c, "FFFFFF"), "  BELOW 4.5" if r < 4.5 else ""))
print("mark #%s on white: %.2f:1 (decorative, no minimum)" % (MARK, ratio(MARK, "FFFFFF")))
sys.exit(1 if bad else 0)
