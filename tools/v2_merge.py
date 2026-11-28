"""Merge one chapter's version 2 edit from a sandbox into book/ (orchestrator tool, 2026-11-21).

python -I tools/v2_merge.py <sandbox> <NN> [<NN> ...] [--apply]

1. Refuses to run unless the tag v1.0 still names tag object c7cd05d... on commit a284f01... (v1 stays frozen).
2. Lists every file of the sandbox that differs from book/ or is new. Files whose name starts with chNN (in src/,
   compute/chNN/, compute/out/, figures/, figures/src/) are the chapter's and are copied with --apply; every other
   differing file (style files, book_body.tex, solutions.tex, short_refs.tex, third-party images, other chapters)
   is only listed, never copied.
"""
import filecmp
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "book")
TAG_OBJ = "c7cd05da0ee9d0e7040cd314bec87123f28f4667"
TAG_COMMIT = "a284f010d793b77dad8e30244aad89b58f1d2a3a"
SKIP_DIRS = {"html", "LaTeXML.cache", "xdv", "__pycache__", "sandboxes", ".git"}
SKIP_EXT = (".aux", ".log", ".toc", ".idx", ".ilg", ".ind", ".out", ".xdv", ".synctex.gz")
SKIP_FILES = {"book_body.tex", "short_refs.tex", "solutions.tex"}

def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()

if git("rev-parse", "v1.0") != TAG_OBJ or git("rev-parse", "v1.0^{commit}") != TAG_COMMIT:
    sys.exit("STOP: tag v1.0 has moved or is missing; version 1 must stay frozen")

args = [a for a in sys.argv[1:] if not a.startswith("--")]
apply = "--apply" in sys.argv
sand = os.path.abspath(args[0] if os.path.isabs(args[0]) else os.path.join(ROOT, args[0]))
chapters = ["%02d" % int(x) for x in args[1:]]
pat = re.compile(r"^ch(%s)(_|\.|$)" % "|".join(chapters))

copied, listed = [], []
for d, dirs, files in os.walk(sand):
    dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
    rel_d = os.path.relpath(d, sand)
    top = rel_d.split(os.sep)[0]
    if top not in ("src", "compute", "figures", "fonts", "cover") and rel_d != ".":
        continue
    for f in files:
        if f.endswith(SKIP_EXT) or (rel_d == "." and not f.endswith((".sty", ".ltxml", ".css", ".py", ".ps1"))):
            continue
        rel = os.path.normpath(os.path.join(rel_d, f))
        s, b = os.path.join(sand, rel), os.path.join(BOOK, rel)
        if os.path.exists(b) and filecmp.cmp(s, b, shallow=False):
            continue
        mine = bool(pat.match(f)) or bool(re.match(r"^compute[\\/]ch(%s)[\\/]" % "|".join(chapters), rel))
        if mine and f not in SKIP_FILES:
            copied.append(rel)
            if apply:
                os.makedirs(os.path.dirname(b), exist_ok=True)
                shutil.copy2(s, b)
        else:
            listed.append(rel + ("" if os.path.exists(b) else " (new)"))

print("v1.0 intact (%s)" % TAG_COMMIT[:7])
print(("COPIED" if apply else "WOULD COPY") + " %d chapter files:" % len(copied))
for r in sorted(copied):
    print("  " + r)
print("NOT MERGED (differ, not the chapter's; handle by hand): %d" % len(listed))
for r in sorted(listed):
    print("  " + r)
