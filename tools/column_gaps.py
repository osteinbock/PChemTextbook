"""List print-PDF columns that end well above the bottom of the text block.

Usage: python -I tools/column_gaps.py <pdf> [--pages a-b] [--threshold 10]

For each page of the two-column print edition and each column, the script finds how far
down the column's content reaches (the last text line, or a box, rule or graphic below it)
and lists every column whose content ends more than --threshold percent of the text height
above the bottom of the text block. Such a hole usually means that an unbreakable box, a
tall display or a float did not fit and moved on, and \\raggedbottom left the space empty.
The default, 10% (about six lines), is set by the editor-in-chief's example: the Chapter 6
gap he reported (2026-11-12) was 11% of the text height. Ordinary ragged-bottom columns end
less than about 5% short.

Not checked: the front matter (pages before the first semester, part or chapter page),
the back matter (from the first unnumbered chapter band after the chapters, such as
Solutions), semester and part pages, the last page of each chapter (the page before a
chapter opener, semester or part page), and a page followed by a float page. --pages
limits the report to printed page numbers a-b (the numbers in the running heads).

Output: printed page, column (L or R), gap in percent of the text height, and the first
words of the column's last text line; then the count. Exit code 0 always (it reports).

Uses PyMuPDF (import pymupdf). The page geometry is that of opchem-print.sty's \\geometry
line (change TOP and BOTTOM here if it changes): US letter, top and bottom margins 0.75 in,
so the text block runs from 54 pt to 738 pt (text height 684 pt); the running head lies
above it, the footer below. Page kinds are recognized by font size: semester and part
titles (36.7 pt), the chapter number in the band (27.5 pt), an unnumbered band (20.2 pt).
A float page is one whose columns are centered vertically (LaTeX's float-page default).
"""
import argparse
import re
import sys

import pymupdf

TOP, BOTTOM = 54.0, 738.0          # text block, PDF points from the top of the page
TEXT_HEIGHT = BOTTOM - TOP
SLACK = 3.0                        # tolerance at the block edges (descenders, rules)
CENTERED_TOL = 0.04                # float page: top and bottom gaps within 4% of each other


def text_lines(page):
    """(bbox, text, largest font size) for every non-empty text line of the page."""
    lines = []
    for b in page.get_text("dict", flags=0)["blocks"]:
        for line in b.get("lines", []):
            spans = [s for s in line["spans"] if s["text"].strip()]
            if spans:
                text = "".join(s["text"] for s in line["spans"]).strip()
                lines.append((line["bbox"], text, max(s["size"] for s in spans)))
    return lines


def page_kind(lines):
    """'divider' (semester or part page), 'opener' (numbered chapter band),
    'starred' (unnumbered band: Contents, Solutions, Image credits, Index) or 'text'."""
    sizes = [ln[2] for ln in lines]
    # sizes as set in the PDF (Heros is scaled by 0.92): divider title 36.7 pt,
    # chapter number 27.5 pt, band title 20.2 pt
    if any(sz >= 33 for sz in sizes):
        return "divider"
    if any(25 <= sz < 33 for sz in sizes):     # chapter number in the band
        return "opener"
    if any(18 <= sz < 25 for sz in sizes):     # band title without a number
        return "starred"
    return "text"


def column_content(page, lines):
    """Per column: list of (top, bottom, text) for text lines and (top, bottom, None)
    for drawings and images, inside the text block. Items that span both columns
    (chapter band, opener box, figure*, table*) count for both."""
    mid = page.rect.width / 2
    cols = {"L": [], "R": []}

    def add(x0, x1, y0, y1, text):
        if y1 < TOP - SLACK or y0 > BOTTOM + SLACK:
            return                                  # running head, footer, page edge
        if x0 < mid and x1 > mid:
            cols["L"].append((y0, y1, text))
            cols["R"].append((y0, y1, text))
        elif x1 <= mid:
            cols["L"].append((y0, y1, text))
        else:
            cols["R"].append((y0, y1, text))

    for (x0, y0, x1, y1), text, _ in lines:
        add(x0, x1, y0, y1, text)
    for kind, (x0, y0, x1, y1) in page.get_bboxlog():   # paths, images, shadings
        if "text" in kind:
            continue                                # text is taken line by line above
        if y1 - y0 > TEXT_HEIGHT * 0.9:             # full-height strips (divider pages)
            continue
        add(x0, x1, y0, y1, None)
    return cols


def is_float_page(cols):
    """A float page centers its floats: every non-empty column starts below the top and
    ends above the bottom by about the same amount."""
    found = False
    for items in cols.values():
        if not items:
            continue
        top = (min(i[0] for i in items) - TOP) / TEXT_HEIGHT
        bot = (BOTTOM - max(i[1] for i in items)) / TEXT_HEIGHT
        if top < 0.02 or bot < 0.02 or abs(top - bot) > CENTERED_TOL:
            return False
        found = True
    return found


def parse_range(s):
    m = re.fullmatch(r"(\d+)-(\d+)", s) or re.fullmatch(r"(\d+)", s)
    if not m:
        raise argparse.ArgumentTypeError("--pages expects a-b or a page number")
    a = int(m.group(1))
    b = int(m.group(2)) if m.lastindex == 2 else a
    return a, b


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pdf")
    ap.add_argument("--pages", type=parse_range, help="printed page numbers a-b")
    ap.add_argument("--threshold", type=float, default=10.0,
                    help="report gaps larger than this percent of the text height")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # Greek letters, minus signs

    doc = pymupdf.open(args.pdf)
    n = len(doc)
    kinds, cols = [], []
    for i in range(n):
        lines = text_lines(doc[i])
        kinds.append(page_kind(lines))
        cols.append(column_content(doc[i], lines))
    floatpage = [kinds[i] == "text" and is_float_page(cols[i]) for i in range(n)]

    # main matter: from the first divider or chapter opener to the first unnumbered
    # band (Solutions) after a chapter opener
    first = next((i for i, k in enumerate(kinds) if k in ("divider", "opener")), n)
    seen_chapter = False
    last = n
    for i in range(first, n):
        if kinds[i] == "opener":
            seen_chapter = True
        elif kinds[i] == "starred" and seen_chapter:
            last = i
            break

    hits = []
    for i in range(first, last):
        label = doc[i].get_label() or str(i + 1)
        if args.pages:
            if not label.isdigit() or not args.pages[0] <= int(label) <= args.pages[1]:
                continue
        if kinds[i] in ("divider", "starred") or floatpage[i]:
            continue
        nxt = i + 1
        if nxt >= last or kinds[nxt] in ("divider", "opener", "starred"):
            continue                                # last page of a chapter
        if floatpage[nxt]:
            continue
        for col in ("L", "R"):
            items = cols[i][col]
            if not items:
                gap, lastline = 100.0, "(empty column)"
            else:
                bottom = max(it[1] for it in items)
                gap = 100.0 * (BOTTOM - bottom) / TEXT_HEIGHT
                texts = [it for it in items if it[2]]
                lastline = max(texts, key=lambda it: it[1])[2] if texts else "(graphics only)"
            if gap > args.threshold:
                words = " ".join(lastline.split()[:8])
                hits.append((label, col, gap, words))

    for label, col, gap, words in hits:
        print(f"page {label:>4}  {col}  gap {gap:5.1f}%  last line: {words}")
    print(f"{len(hits)} column(s) with a gap over {args.threshold:g}% of the text height")
    return 0


if __name__ == "__main__":
    sys.exit(main())
