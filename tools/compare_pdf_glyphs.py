"""Compare the text layer of two PDFs page by page: same characters in the same order, and how far each glyph moved
(2026-11-27, hidden-fix rebuild of 2.1.1, to judge the sub-pixel differences found by compare_pdf_pixels.py).

python -I tools/compare_pdf_glyphs.py <old.pdf> <new.pdf> [--tol 0.1] [--out report.txt]
For every page, extracts every character with its origin (MuPDF rawdict). Reports pages whose character sequence
differs, and the largest glyph displacement in points over all pages. Exit code 0 only if every page has the same
characters in the same order and no glyph moved more than --tol points (default 0.1 pt, about 0.035 mm).
"""
import argparse
import sys

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser()
ap.add_argument("old")
ap.add_argument("new")
ap.add_argument("--tol", type=float, default=0.1)
ap.add_argument("--out", default=None)
a = ap.parse_args()


def chars(page):
    out = []
    for b in page.get_text("rawdict")["blocks"]:
        for ln in b.get("lines", []):
            for sp in ln["spans"]:
                for c in sp["chars"]:
                    out.append((c["c"], c["origin"][0], c["origin"][1], sp["font"], round(sp["size"], 3)))
    return out


A, B = pymupdf.open(a.old), pymupdf.open(a.new)
lines = ["old: %s (%d pages)" % (a.old, len(A)), "new: %s (%d pages)" % (a.new, len(B)), "tolerance: %.3f pt" % a.tol]
textdiff, moved, worst = [], 0, (0.0, None)
nch = 0
for i in range(min(len(A), len(B))):
    ca, cb = chars(A[i]), chars(B[i])
    sa = "".join(c[0] for c in ca)
    sb = "".join(c[0] for c in cb)
    if sa != sb or [c[3:] for c in ca] != [c[3:] for c in cb]:
        k = next((j for j in range(min(len(sa), len(sb))) if sa[j] != sb[j]), min(len(sa), len(sb)))
        textdiff.append("p. %d: text or font differs near %r / %r" % (i + 1, sa[max(0, k - 20):k + 20], sb[max(0, k - 20):k + 20]))
        continue
    pm = 0.0
    for x, y in zip(ca, cb):
        d = max(abs(x[1] - y[1]), abs(x[2] - y[2]))
        nch += 1
        if d > a.tol:
            moved += 1
        if d > pm:
            pm = d
        if d > worst[0]:
            worst = (d, "p. %d, character %r" % (i + 1, x[0]))
lines.append("pages compared: %d; characters compared: %d" % (min(len(A), len(B)), nch))
lines.append("pages with different text or fonts: %d" % len(textdiff))
lines += textdiff[:50]
lines.append("characters moved more than %.3f pt: %d" % (a.tol, moved))
lines.append("largest displacement: %.4f pt (%s)" % (worst[0], worst[1]))
ok = len(A) == len(B) and not textdiff and moved == 0
lines.append("RESULT: %s" % ("SAME TEXT, WITHIN TOLERANCE" if ok else "OUTSIDE TOLERANCE OR TEXT DIFFERS"))
text = "\n".join(lines)
print(text)
if a.out:
    open(a.out, "w", encoding="utf-8").write(text + "\n")
sys.exit(0 if ok else 1)
