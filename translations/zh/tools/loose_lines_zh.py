"""Loose Chinese lines in a print PDF (B3 of the pilot's build check; ZH-F, 2026-11-26).

Usage: python -I tools/loose_lines_zh.py <pdf> [--limit 0.2] [--list]

For every text line (PyMuPDF) with at least three pairs of adjacent Chinese characters, the gap
between two adjacent Chinese characters is the left edge of the second minus the right edge of the
first, in em of the first; a line is loose when the median gap exceeds the limit (0.2 em, the build
checker's measure). Prints the count of such lines (and with --list each line with its page label).
A measure for OS and the build checker, not a gate check.

Second line (ZH-F3, 2026-11-26): the gaps at a boundary between a Chinese character and a Latin
letter, digit or formula character (either order; the typed space, about 0.25 em when the line is
set solid), with their median and how many exceed 0.4 em (the wide gaps around numbers OS saw).
"""
import re
import statistics
import sys

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
HAN = re.compile("[㐀-鿿豈-﫿]")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
limit = float(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 0.2
if "--limit" in sys.argv:
    args.remove(sys.argv[sys.argv.index("--limit") + 1])
doc = pymupdf.open(args[0])
total = loose = 0
gaps_all = []
bounds = []
LATIN = re.compile(r"[0-9A-Za-zΑ-ω𝐀-𝟿)(]")
for pno, page in enumerate(doc):
    label = page.get_label() or str(pno + 1)
    d = page.get_text("rawdict")
    for b in d["blocks"]:
        for line in b.get("lines", []):
            chars = [c for s in line["spans"] for c in s["chars"]]
            sizes = {id(c): s["size"] for s in line["spans"] for c in s["chars"]}
            gaps = []
            for a, c in zip(chars, chars[1:]):
                if HAN.match(a["c"]) and HAN.match(c["c"]):
                    gaps.append((c["bbox"][0] - a["bbox"][2]) / sizes[id(a)])
            vis = [c for c in chars if not c["c"].isspace()]
            for a, c in zip(vis, vis[1:]):
                if (HAN.match(a["c"]) and LATIN.match(c["c"])) or (LATIN.match(a["c"]) and HAN.match(c["c"])):
                    g = (c["bbox"][0] - a["bbox"][2]) / sizes[id(a if HAN.match(a["c"]) else c)]
                    if g > 0.1:                  # a typed space (none: about 0)
                        bounds.append(g)
            if len(gaps) < 3:
                continue
            total += 1
            med = statistics.median(gaps)
            gaps_all.append(med)
            if med > limit:
                loose += 1
                if "--list" in sys.argv:
                    print("p%d (%s) median Han gap %.2f em: %s" % (pno + 1, label, med,
                                                                  "".join(c["c"] for c in chars)[:60]))
print("lines with >=3 Han pairs: %d; median Han-Han gap > %.2f em: %d; > 0.1 em: %d"
      % (total, limit, loose, sum(1 for g in gaps_all if g > 0.1)))
if bounds:
    print("Chinese-Latin boundary spaces: %d; median %.2f em; > 0.40 em: %d; > 0.50 em: %d"
          % (len(bounds), statistics.median(bounds), sum(1 for g in bounds if g > 0.4),
             sum(1 for g in bounds if g > 0.5)))
