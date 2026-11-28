"""Page-by-page text comparison of two book PDFs (2.1.1 release check, 2026-11-25).

Usage: python -I work/v211/pdf_diff.py <old.pdf> <new.pdf> <out.txt>
Writes, for every page whose text differs, the page number and the first differing words of each side.
"""
import difflib
import sys

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
a, b = pymupdf.open(sys.argv[1]), pymupdf.open(sys.argv[2])
out = []
n = 0
for i in range(max(len(a), len(b))):
    ta = a[i].get_text().split() if i < len(a) else []
    tb = b[i].get_text().split() if i < len(b) else []
    if ta == tb:
        continue
    n += 1
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    hunks = [op for op in sm.get_opcodes() if op[0] != "equal"]
    first = hunks[0]
    out.append(f"p. {i + 1} (PDF index): {len(hunks)} changes; first: "
               f"{' '.join(ta[first[1]:first[2]][:12])!r} -> {' '.join(tb[first[3]:first[4]][:12])!r}")
out.insert(0, f"{n} of {max(len(a), len(b))} pages differ")
open(sys.argv[3], "w", encoding="utf-8").write("\n".join(out) + "\n")
print(out[0])
