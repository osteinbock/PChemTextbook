"""Count decimal numbers split in the MathML structure elements of a tagged PDF (ZH-F2, 2026-11-26).

luamml writes each formula's MathML as PDF 2.0 structure elements (/S /mn, /mo, ... in the MathML
namespace) whose leaves point to marked content (MCIDs). A decimal written as one token is
<mn>286.0</mn>; a split one is the sibling run <mn>286</mn><mo>.</mo><mn>0</mn> (also when the second
number is the base of an msub/msup/msubsup). This script walks the structure tree with pypdf, collects
every such run, reads the text of the MCIDs involved with pdfplumber, and counts the runs whose mo is
"." (split points) or "," (split commas), and the mn tokens that already hold a decimal (whole).

Read-only. Usage: python -I tools/mathml_decimals_zh.py <file.pdf> [--list N]
"""
import re
import sys
from collections import defaultdict

import pdfplumber
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject

SCRIPTS = ("/msub", "/msup", "/msubsup")


def kids_of(elem):
    """Children of a structure element: struct elems (dicts with /S) and marked-content refs."""
    k = elem.get("/K")
    if k is None:
        return []
    items = list(k) if isinstance(k, ArrayObject) else [k]
    out = []
    for x in items:
        out.append(x.get_object() if isinstance(x, IndirectObject) else x)
    return out


def mcids(elem, page_default):
    """(page object number, MCID) pairs directly under elem (not in its child elements)."""
    pg = elem.get("/Pg")
    pg = pg.idnum if isinstance(pg, IndirectObject) else page_default
    res = []
    for x in kids_of(elem):
        if isinstance(x, int) and not isinstance(x, bool):
            res.append((pg, int(x)))
        elif isinstance(x, DictionaryObject) and x.get("/Type") == "/MCR":
            p = x.get("/Pg")
            res.append((p.idnum if isinstance(p, IndirectObject) else pg, int(x["/MCID"])))
    return res


def main():
    path = sys.argv[1]
    nlist = int(sys.argv[sys.argv.index("--list") + 1]) if "--list" in sys.argv else 0
    r = PdfReader(path)
    st = r.trailer["/Root"]["/StructTreeRoot"].get_object()
    pagenum = {p.indirect_reference.idnum: i for i, p in enumerate(r.pages)}

    runs = []        # (mn1 mcids, mo mcids, mn2 mcids)
    mns = []         # mcids of every mn (for the whole-decimal count)
    stack = [(st, None)]
    nelem = 0
    while stack:
        elem, pg = stack.pop()
        p = elem.get("/Pg")
        if isinstance(p, IndirectObject):
            pg = p.idnum
        kids = [x for x in kids_of(elem) if isinstance(x, DictionaryObject) and "/S" in x]
        for x in kids:
            stack.append((x, pg))
        nelem += 1
        if elem.get("/S") == "/mn":
            mns.append(mcids(elem, pg))
        for i in range(len(kids) - 2):
            a, b, c = kids[i], kids[i + 1], kids[i + 2]
            if a.get("/S") != "/mn" or b.get("/S") != "/mo":
                continue
            if c.get("/S") in SCRIPTS:
                base = [x for x in kids_of(c) if isinstance(x, DictionaryObject) and "/S" in x]
                c = base[0] if base else None
            if c is None or c.get("/S") != "/mn":
                continue
            runs.append((mcids(a, pg), mcids(b, pg), mcids(c, pg)))

    needed = defaultdict(set)
    for run in runs:
        for part in run:
            for pg, m in part:
                needed[pg].add(m)
    for part in mns:
        for pg, m in part:
            needed[pg].add(m)
    text = {}
    with pdfplumber.open(path) as pdf:
        for pg in sorted(needed, key=lambda q: pagenum.get(q, 0)):
            if pg not in pagenum:
                continue
            page = pdf.pages[pagenum[pg]]
            for ch in page.chars:
                m = ch.get("mcid")
                if m in needed[pg]:
                    text[(pg, m)] = text.get((pg, m), "") + ch["text"]

    def t(part):
        return "".join(text.get(x, "") for x in part)

    split = {".": [], ",": []}
    for a, b, c in runs:
        ta, tb, tc = t(a), t(b), t(c)
        if tb in split and re.search(r"\d$", ta) and re.match(r"\d", tc):
            pg = (a or b)[0][0]
            split[tb].append((pagenum.get(pg, -1) + 1, ta + tb + tc))
    whole = sum(1 for part in mns if re.search(r"\d\.\d", t(part)))
    print(f"{path}: {nelem} structure elements, {len(mns)} mn")
    print(f"split decimal points (mn mo['.'] mn): {len(split['.'])}")
    print(f"split decimal commas (mn mo[','] mn): {len(split[','])}")
    print(f"whole decimals (one mn holding digit.digit): {whole}")
    for sep in ".,":
        for pgno, s in split[sep][:nlist]:
            print(f"  p. {pgno}: {s}")


if __name__ == "__main__":
    main()
