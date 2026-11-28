"""Regression check of the hidden text names of math-only table headers (2.1.1 HTML audit, 2026-11-25).

Usage: python -I work/v211/header_alt_test.py <html-dir> [--expect]

Loads the header functions of book/postprocess_html.py (without running its page loop), recomputes
the hidden text of every math-only header cell in <html-dir> from its MathML, and prints old -> new.
With --expect, it also asserts the labels the accessibility audit named (English edition): exit 1 on a
mismatch.
"""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(ROOT, "book", "postprocess_html.py"), encoding="utf-8").read()
src = src[:src.index("pages = sorted(")]
ns = {"__name__": "pp"}
sys.argv = [sys.argv[0], sys.argv[1]] + sys.argv[2:]
exec(compile(src, "postprocess_html.py", "exec"), ns)

EXPECT = {"Ch24.S1.html": ["¹H", "²H", "¹³C", "¹⁴N", "¹⁵N", "¹⁹F", "³¹P"],
          "Chx5.Sx2.html": ["¹²C¹⁶O", "¹⁶O¹H", "¹H₂⁺"],
          "Ch25.S2.html": ["ν̃ sub e /cm⁻¹"], "Ch25.S3.html": ["q sub R"], "Ch27.S1.html": ["q sub R,lost"]}

bad = 0
seen = {}
for path in sorted(glob.glob(os.path.join(sys.argv[1], "*.html"))):
    h = open(path, encoding="utf-8").read()
    lm = re.search(r'<html lang="([a-z]+)', h)
    ns["LANG"][0] = lm.group(1) if lm else "en"
    for m in re.finditer(r'<th\b[^>]*>((?:(?!</th>).)*?)<span class="visually-hidden">([^<]*)</span></th>', h, flags=re.S):
        inner, old = m.group(1), m.group(2)
        if "<math" not in inner:
            continue
        new = ns["math_text"](re.sub(r'<math aria-hidden="true"', "<math", inner))
        name = os.path.basename(path)
        seen.setdefault(name, []).append(new)
        if new != old:
            print(f"{name}: {old!r} -> {new!r}")
if "--expect" in sys.argv:
    for name, labels in EXPECT.items():
        for lab in labels:
            if lab not in seen.get(name, []):
                print(f"MISSING {name}: {lab!r} (found {seen.get(name, [])[:12]})")
                bad += 1
    print("expected labels:", "OK" if not bad else f"{bad} missing")
sys.exit(1 if bad else 0)
