"""Check of the 2.1.1 HTML audit fixes on an already built HTML folder (2026-11-25).

Usage: python -I work/v211/html_audit_fix_test.py <html-dir>

Applies the new steps of book/postprocess_html.py (toc_labels, the data-card column scope) to the
pages in memory, without writing them, and prints what would change: the label of every bare
contents <nav>, and the count of data-card header cells without scope before and after.
After a real build (where postprocess has run), the same script reports 0 bare navs and 0 unscoped.
"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(ROOT, "book", "postprocess_html.py"), encoding="utf-8").read()
src = src[:src.index("pages = sorted(")]
sys.argv = [sys.argv[0], sys.argv[1]]
ns = {"__name__": "pp"}
exec(compile(src, "postprocess_html.py", "exec"), ns)

bare = unscoped_before = unscoped_after = 0
for path in sorted(glob.glob(os.path.join(sys.argv[1], "*.html"))):
    h = open(path, encoding="utf-8").read()
    lm = re.search(r'<html lang="([a-z]+)', h)
    ns["LANG"][0] = lm.group(1) if lm else "en"
    if '<nav class="ltx_TOC">' in h:
        bare += 1
        h2 = ns["toc_labels"](h)
        print(os.path.basename(path), re.search(r'<nav class="ltx_TOC" aria-label="([^"]*)"', h2).group(1))
    if "datacard" in h:
        def count(x):
            heads = re.findall(r'<thead class="ltx_thead">.*?</thead>', x, flags=re.S)
            return sum(len(re.findall(r"<th(?![^>]*\bscope=)[\s>]", t)) for t in heads)
        unscoped_before += count(h)
        unscoped_after += count(ns["datacards"](h))
print(f"bare contents navs: {bare}; data-card header cells without scope: {unscoped_before} -> {unscoped_after}")
