"""List the /Lang entries of a tagged PDF (translations/id; ID-P, 2026-11-26).

Usage: python -I tools/pdf_lang_spans.py <pdf> [--text]

Prints the document /Lang and every structure element that carries its own /Lang (the \\en{} spans
are /Span with /Lang en-US), counted by tag and language. With --text, also the first 600 characters
of page 1 as pypdf extracts them (to see the decimal comma and the digit groups).
"""
import collections
import sys

from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")
r = PdfReader(sys.argv[1])
root = r.trailer["/Root"]
print("document /Lang:", root.get("/Lang"))
seen = collections.Counter()


def walk(node, depth=0):
    node = node.get_object()
    if isinstance(node, dict):
        if "/Lang" in node and "/S" in node:
            seen[(str(node["/S"]), str(node["/Lang"]))] += 1
        k = node.get("/K")
        if k is not None:
            walk(k, depth + 1)
    elif isinstance(node, list):
        for x in node:
            walk(x, depth + 1)


walk(root["/StructTreeRoot"])
for (tag, lang), n in sorted(seen.items()):
    print("%-8s /Lang %-6s %d" % (tag, lang, n))
if "--text" in sys.argv:
    print(r.pages[0].extract_text()[:600])
