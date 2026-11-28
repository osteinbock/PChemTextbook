"""Compare two PDFs page by page, pixel for pixel, at the same resolution (2026-11-26, hidden-fix rebuild of 2.1.1).

python -I tools/compare_pdf_pixels.py <old.pdf> <new.pdf> [--dpi 100] [--out report.txt]
Renders every page of both files with MuPDF (pymupdf) at the given dpi and compares the raw RGB samples. Prints
the page counts, the number of identical pages, and for each differing page the number of differing pixels and
their bounding box. Exit code 0 only if the page counts are equal and every page is identical.
"""
import argparse
import sys

import pymupdf

ap = argparse.ArgumentParser()
ap.add_argument("old")
ap.add_argument("new")
ap.add_argument("--dpi", type=int, default=100)
ap.add_argument("--out", default=None)
a = ap.parse_args()

A, B = pymupdf.open(a.old), pymupdf.open(a.new)
lines = ["old: %s (%d pages)" % (a.old, len(A)), "new: %s (%d pages)" % (a.new, len(B)), "dpi: %d" % a.dpi]
same = 0
diff = []
for i in range(min(len(A), len(B))):
    pa = A[i].get_pixmap(dpi=a.dpi, alpha=False)
    pb = B[i].get_pixmap(dpi=a.dpi, alpha=False)
    if (pa.width, pa.height) != (pb.width, pb.height):
        diff.append("p. %d: size %dx%d vs %dx%d" % (i + 1, pa.width, pa.height, pb.width, pb.height))
        continue
    sa, sb = pa.samples, pb.samples
    if sa == sb:
        same += 1
        continue
    n, x0, y0, x1, y1 = 0, pa.width, pa.height, -1, -1
    w = pa.width
    for k in range(0, len(sa), 3):
        if sa[k:k + 3] != sb[k:k + 3]:
            n += 1
            p = k // 3
            x, y = p % w, p // w
            x0, y0, x1, y1 = min(x0, x), min(y0, y), max(x1, x), max(y1, y)
    diff.append("p. %d: %d pixels differ, box (%d,%d)-(%d,%d)" % (i + 1, n, x0, y0, x1, y1))
lines.append("identical pages: %d of %d" % (same, min(len(A), len(B))))
lines += diff
ok = len(A) == len(B) and not diff
lines.append("RESULT: %s" % ("IDENTICAL" if ok else "DIFFERENT"))
text = "\n".join(lines)
print(text)
if a.out:
    open(a.out, "w", encoding="utf-8").write(text + "\n")
sys.exit(0 if ok else 1)
