"""Mine recurring phrases of the English book that are not defined terms (translations/de).

Usage: python -I translations/de/tools/mine_phrases.py
Semi-technical wording ("top of the barrier", "progress of the reaction", "error bar") is not
marked with \\term, yet a literal German rendering can be wrong (the pilot's "Gipfel der Barriere").
This lists every 2- to 4-word phrase of the running text (LaTeX, math and numbers stripped) that
occurs at least MIN times in the book, does not start or end with a function word, and is not
itself a defined term, with its count and the chapters it appears in. Writes
translations/de/termwork/phrases.md for an agent to sort into "needs a fixed German rendering" or not.
"""
import collections
import glob
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(os.path.dirname(os.path.dirname(HERE)), "book", "src")
MIN = 3
STOP = set("""a an the of to in on at by for with from and or but as is are was were be been being it its
this that these those which who whom whose what when where while than then there here so such not no
we our us you your they their them he she his her one two three each every all any some more most
less least very also only both either neither into onto over under about above below between through
per via if whether because since although though just same other another can could may might must
shall should will would do does did has have had i ii iii eq section figure table example derivation
chapter part page left right first second third new""".split())
TERM = re.compile(r"\\term(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}")


def plain(s):
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = re.sub(r"\\begin\{(equation|align|gather|multline)\*?\}.*?\\end\{\1\*?\}", " . ", s, flags=re.S)
    s = re.sub(r"\\\[.*?\\\]", " . ", s, flags=re.S)
    s = re.sub(r"\$[^$]*\$", " . ", s)
    s = re.sub(r"\\(?:label|ref|val|SI|si|num|cite|figimage|input|includegraphics)\{[^}]*\}(\{[^}]*\})*", " . ", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", s)
    s = re.sub(r"[{}~]", " ", s)
    return s.lower()


terms = set()
count = collections.Counter()
where = collections.defaultdict(set)
for path in sorted(glob.glob(os.path.join(BOOK, "ch[0-9][0-9]_*.tex"))):
    ch = os.path.basename(path)[2:4]
    text = open(path, encoding="utf-8").read()
    terms |= {plain(m.group(1)).strip() for m in TERM.finditer(text)}
    for chunk in re.split(r"[.,;:()\[\]!?\"“”]|\s-+\s|—", plain(text)):
        words = re.findall(r"[a-z][a-z'\-]*", chunk)
        for n in (2, 3, 4):
            for i in range(len(words) - n + 1):
                g = words[i:i + n]
                if g[0] in STOP or g[-1] in STOP or len(g[0]) < 3 or len(g[-1]) < 3:
                    continue
                p = " ".join(g)
                count[p] += 1
                where[p].add(ch)
rows = [(p, c) for p, c in count.items() if c >= MIN and p not in terms
        and not any(p in t or t in p for t in terms if len(t) > 6)]
rows.sort(key=lambda x: (-x[1], x[0]))
with open(os.path.join(HERE, "termwork", "phrases.md"), "w", encoding="utf-8") as f:
    f.write("# Recurring phrases that are not defined terms (count, chapters)\n\n")
    for p, c in rows:
        f.write("- %s (%d; ch %s)\n" % (p, c, ",".join(sorted(where[p]))))
print(len(rows), "phrases;", len(terms), "terms")
