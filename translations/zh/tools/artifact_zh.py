"""Check that the PILOT mark of a Chinese build is an artifact (translations/zh; ZH-P, 2026-11-26).

Usage: python -I tools/artifact_zh.py <pdf> [--color E8E8E8] [--min-pages 1]
Reads every page's content stream (pypdf) and follows the marked-content stack (BMC/BDC ... EMC) and
the fill color (rg, g, sc, scn inside q/Q). Every text-showing operator (Tj, TJ, ', ") drawn in the
mark's color must sit inside a marked-content sequence tagged /Artifact; text in any other tag (or in
none) is a FAIL. Prints the pages that carry the mark. Exit 1 on a FAIL or when fewer than
--min-pages pages carry the mark.
"""
import sys

import pypdf
from pypdf.generic import NameObject

sys.stdout.reconfigure(encoding="utf-8")
pdf = sys.argv[1]
hexc = sys.argv[sys.argv.index("--color") + 1] if "--color" in sys.argv else "E8E8E8"
minp = int(sys.argv[sys.argv.index("--min-pages") + 1]) if "--min-pages" in sys.argv else 1
want = [int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def is_mark(color):
    if color is None:
        return False
    if len(color) == 1:
        color = color * 3
    return len(color) == 3 and all(abs(float(a) - b) < 0.004 for a, b in zip(color, want))


r = pypdf.PdfReader(pdf)
labels = list(r.page_labels) if hasattr(r, "page_labels") else []
marked, fails = [], []
for i, page in enumerate(r.pages):
    contents = page.get_contents()
    if contents is None:
        continue
    ops = pypdf.generic.ContentStream(contents, r).operations
    tags, color, gstack = [], None, []
    n_in, n_out = 0, 0
    for operands, op in ops:
        op = op.decode("latin-1") if isinstance(op, bytes) else op
        if op in ("BMC", "BDC"):
            tags.append(str(operands[0]))
        elif op == "EMC":
            if tags:
                tags.pop()
        elif op == "q":
            gstack.append(color)
        elif op == "Q":
            color = gstack.pop() if gstack else None
        elif op in ("rg", "g", "sc", "scn"):
            color = [float(x) for x in operands if not isinstance(x, NameObject)]
        elif op in ("Tj", "TJ", "'", '"') and is_mark(color):
            if "/Artifact" in tags:
                n_in += 1
            else:
                n_out += 1
    if n_in or n_out:
        lab = labels[i] if i < len(labels) else str(i + 1)
        marked.append(lab)
        print("page %d (label %s): %d mark text run(s) inside /Artifact, %d outside" % (i + 1, lab, n_in, n_out))
        if n_out:
            fails.append(lab)
print("artifact_zh: PILOT mark (#%s) on %d page(s): %s; %d page(s) with the mark outside an artifact"
      % (hexc, len(marked), ", ".join(marked) or "none", len(fails)))
sys.exit(1 if fails or len(marked) < minp else 0)
