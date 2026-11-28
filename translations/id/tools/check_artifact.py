"""Check that the PILOT watermark of a page is an artifact (translations/id; ID-P, 2026-11-26).

Usage: python -I tools/check_artifact.py <pdf> <page>[,<page>...]|all [--color E7DCC4]

Reads the page's content stream (pypdf) and follows the marked-content stack (BMC/BDC ... EMC) and
the fill color (rg, sc, scn). Every text-showing operator painted in the watermark color
(strings_id.WATERMARK_COLOR, default E7DCC4; no other text of the book has it) must lie inside an
/Artifact sequence. The other text operators of the page are counted, with how many of them are
artifacts (running heads and page numbers are, by design). Pages are counted from 1. Exit code 1 if
a page has no watermark text or a watermark text outside an artifact.
"""
import sys

from pypdf import PdfReader
from pypdf.generic import ContentStream

sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
color = "E7DCC4"
if "--color" in sys.argv:
    color = sys.argv[sys.argv.index("--color") + 1]
    args.remove(color)
want = [int(color[i:i + 2], 16) / 255 for i in (0, 2, 4)]
pdf = args[0]
r = PdfReader(pdf)
# "all": every page; pages without watermark text are skipped, and at least one must have it
ALL = args[1] == "all"
pages = range(1, len(r.pages) + 1) if ALL else [int(p) for p in args[1].split(",")]
bad, found = 0, 0
for pno in pages:
    page = r.pages[pno - 1]
    cs = ContentStream(page.get_contents(), r)
    stack, fill, saved = [], None, []
    mark_in, mark_out, real_in, real = 0, 0, 0, 0
    for operands, op in cs.operations:
        if op in (b"BMC", b"BDC"):
            stack.append(str(operands[0]))
        elif op == b"EMC":
            if stack:
                stack.pop()
        elif op == b"q":
            saved.append(fill)
        elif op == b"Q":
            fill = saved.pop() if saved else None
        elif op in (b"rg", b"sc", b"scn") and len(operands) == 3:
            try:
                fill = [float(x) for x in operands]
            except (TypeError, ValueError):
                fill = None
        elif op in (b"g",):
            fill = [float(operands[0])] * 3
        elif op in (b"Tj", b"TJ", b"'", b'"'):
            art = "/Artifact" in stack
            if fill is not None and all(abs(a - b) < 0.006 for a, b in zip(fill, want)):
                mark_in += art
                mark_out += not art
            else:
                real += 1
                real_in += art
    if ALL and mark_in + mark_out == 0:
        continue
    found += 1
    ok = mark_in > 0 and mark_out == 0
    print("page %d: watermark text operators %d inside /Artifact, %d outside; other text operators %d "
          "(%d of them artifacts: running heads and page numbers are, by design) -> %s"
          % (pno, mark_in, mark_out, real, real_in, "PASS" if ok else "FAIL"))
    bad += not ok
if ALL:
    print("check_artifact: %d of %d pages carry the watermark%s" % (found, len(r.pages), "" if found else ": FAIL"))
    bad += not found
sys.exit(1 if bad else 0)
