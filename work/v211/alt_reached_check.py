"""Did every alt text and long description changed in 2.1.1 reach the built HTML? (2026-11-25)

Usage: python -I work/v211/alt_reached_check.py <out-dir with chNN_SS*.tex> <html-dir> [<base-commit>]

Reads every \\opchemsetval{key}{text} with a key ending in -alt or -long from the given compute/out folder whose
text changed since <base-commit> (default e070eff5; for a translation, the language's own compute/out), expands
\\val{} inside it from the same folder, and checks that the text, with TeX stripped, appears in some HTML page of
<html-dir> (as an alt attribute or in a long description). Prints the count checked and every miss; exit 1 on a miss.
"""
import glob
import html
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
outdir, htmldir = sys.argv[1], sys.argv[2]
base = sys.argv[3] if len(sys.argv) > 3 else "e070eff5"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SET = re.compile(r"\\opchemsetval\{([^}]+)\}\{(.*)\}\s*$")


def values(text):
    d = {}
    for line in text.splitlines():
        m = SET.match(line)
        if m:
            d[m.group(1)] = m.group(2)
    return d


now, old = {}, {}
for p in glob.glob(os.path.join(outdir, "*.tex")):
    now.update(values(open(p, encoding="utf-8").read()))
    rel = os.path.relpath(p, ROOT).replace("\\", "/")
    r = subprocess.run(["git", "show", f"{base}:{rel}"], cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8")
    if r.returncode == 0:
        old.update(values(r.stdout))


def plain(t):
    for _ in range(3):
        t = re.sub(r"\\val\{([^}]+)\}", lambda m: now.get(m.group(1), m.group(0)), t)
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", t)
    t = t.replace("{", "").replace("}", "").replace("~", " ")
    return " ".join(t.split())


pages = " ".join(" ".join(html.unescape(re.sub(r"<[^>]+>", " ", open(p, encoding="utf-8").read())).split())
                 + " " + " ".join(html.unescape(a) for a in re.findall(r'alt="([^"]*)"',
                                                                         open(p, encoding="utf-8").read()))
                 for p in glob.glob(os.path.join(htmldir, "*.html")))
QUOTES = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"'})  # LaTeXML curls straight quotes
pages = " ".join(pages.split()).translate(QUOTES)
changed = [k for k in now if (k.endswith("-alt") or k.endswith("-long")) and now[k] != old.get(k)]
miss = []
for k in sorted(changed):
    t = plain(now[k])
    probe = t.translate(QUOTES)[:60]  # the opening words: math-free in practice, and enough to tell old from new
    if probe not in pages:
        miss.append((k, probe))
print(f"changed alt texts and long descriptions checked: {len(changed)}; not found in the HTML: {len(miss)}")
for k, p in miss:
    print(f"  MISS {k}: {p!r}")
sys.exit(1 if miss else 0)
