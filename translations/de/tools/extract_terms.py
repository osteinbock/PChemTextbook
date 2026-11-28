"""List every defined term of the English book, by part, for the German term-base research.

Usage: python -I translations/de/tools/extract_terms.py
Reads book/src/chNN_SS.tex (read only) and writes translations/de/termwork/terms_<part>.md: one line
per \\term (the term, its section, and the sentence it is defined in, LaTeX stripped), so that a
researcher sees each term in context. Parts: p0-1 (Chapters 0-9), p2 (10-12), p3 (13-20),
p4 (21-24), p5 (25-27).
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(os.path.dirname(os.path.dirname(HERE)), "book", "src")
OUT = os.path.join(HERE, "termwork")
os.makedirs(OUT, exist_ok=True)
PARTS = {"p0-1": range(0, 10), "p2": range(10, 13), "p3": range(13, 21), "p4": range(21, 25), "p5": range(25, 28)}
TERM = re.compile(r"\\term(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}")


def plain(s):
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = re.sub(r"\$[^$]*\$", "[math]", s)
    s = re.sub(r"\\(?:SI|si)\{[^}]*\}(\{[^}]*\})?", "[qty]", s)
    s = re.sub(r"\\val\{[^}]*\}", "[n]", s)
    s = re.sub(r"\\(?:term|textit|emph|textbf)(?:\[[^\]]*\])?\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"~?\\ref\{[^}]*\}", " N", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", s)
    s = s.replace("{", "").replace("}", "").replace("--", "–")
    return " ".join(s.split())


total = 0
for part, chs in PARTS.items():
    lines = ["# Terms defined in Chapters %d–%d (\\term entries), with their defining sentence" % (chs[0], chs[-1]), ""]
    n = 0
    for ch in chs:
        for path in sorted(glob.glob(os.path.join(BOOK, "ch%02d_[0-9][0-9].tex" % ch))):
            sec = os.path.basename(path)[2:7].replace("_", ".").lstrip("0") or "0"
            text = open(path, encoding="utf-8").read()
            for m in TERM.finditer(text):
                a = max(text.rfind(". ", 0, m.start()), text.rfind("\n\n", 0, m.start())) + 1
                b = text.find(". ", m.end())
                ctx = plain(text[a:b + 1 if b > 0 else m.end() + 200])[:300]
                lines.append("- **%s** (%s): %s" % (plain(m.group(1)), sec, ctx))
                n += 1
    with open(os.path.join(OUT, "terms_%s.md" % part), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(part, n)
    total += n
print("total", total)
