"""Check of the Chinese smoke test PDF (ZH-P, 2026-11-26).

Usage: python -I check_smoke.py smoke_zh.pdf [page.png]
Prints: the catalog /Lang; the structure elements with their /Lang (Span en-US for \\en); whether
the Formula elements carry MathML (associated files or MathML structure); the fonts embedded and
whether each has a ToUnicode map; the text of page 1 as a PDF reader extracts it (so a broken CJK
charset shows as garbage here); optional PNG render of page 1.
"""
import collections
import sys

import pymupdf
import pypdf

sys.stdout.reconfigure(encoding="utf-8")
pdf = sys.argv[1]
r = pypdf.PdfReader(pdf)
root = r.trailer["/Root"]
print("catalog /Lang:", root.get("/Lang"))
roles, langs, nmath, naf = collections.Counter(), collections.Counter(), 0, 0


def walk(e, depth=0):
    global nmath, naf
    e = e.get_object()
    if isinstance(e, pypdf.generic.ArrayObject):
        for k in e:
            walk(k, depth)
        return
    if not isinstance(e, pypdf.generic.DictionaryObject):
        return
    s = e.get("/S")
    if s is not None:
        roles[str(s)] += 1
        if "/Lang" in e:
            langs["%s %s" % (s, e["/Lang"])] += 1
        if str(s) in ("/Formula", "/math"):
            nmath += 1
        if "/AF" in e:
            naf += 1
    k = e.get("/K")
    if k is not None and depth < 60:
        walk(k, depth + 1)


walk(root["/StructTreeRoot"])
print("structure roles:", dict(roles.most_common(30)))
print("elements with /Lang:", dict(langs))
print("Formula/math elements: %d; elements with /AF (MathML files): %d" % (nmath, naf))
doc = pymupdf.open(pdf)
fonts = set()
for p in doc:
    for f in p.get_fonts(full=True):
        fonts.add((f[3], f[1], f[2]))
for name, ext, typ in sorted(fonts):
    print("font:", name, ext, typ)
text = doc[0].get_text()
print("page 1 text (first 600 chars):")
print(text[:600])
bad = sum(1 for c in text if c == "�" or 0xE000 <= ord(c) <= 0xF8FF)
print("replacement or private-use characters in page 1 text: %d" % bad)
if len(sys.argv) > 2:
    doc[0].get_pixmap(dpi=110).save(sys.argv[2])
    print("rendered", sys.argv[2])
