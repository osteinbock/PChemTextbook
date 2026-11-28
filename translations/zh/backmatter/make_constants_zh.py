"""The simplified-Chinese constants page (translations/zh/build/gen/frontmatter_constants.tex), without
editing the English script. ZH-T2 (front-matter translator, Claude Opus 5.5), 2026-11-26, on the model
of the constants part of translations/es/backmatter/make_back_es.py.

Usage: python -I backmatter/make_constants_zh.py      (run from translations/zh; build_zh.ps1 does,
before tools/make_wrappers.py, which inputs the page when it exists and lists the English page as a
fallback otherwise)

The English generator book/compute/make_constants.py runs unchanged, in this process, with open()
redirected: its write into book/src/ goes to build/gen/en/ (book/ is never written; any other write
into book/ stops the run). Its English page is then put into Chinese with
backmatter/strings_constants_zh.py (page title, prose, headings, column heads, "exact", row names).
Every English string must be in the table: a missing one stops the run and is listed, and so does a
Chinese string whose digits differ from the English (CLAUDE.md rule 1: no number is typed or changed;
the numbers in the cells are the English generator's, printed by siunitx with the Chinese settings of
strings_zh.NUMBERS). A Chinese page with English words left outside commands and math stops the run too.
"""
import builtins
import contextlib
import io
import os
import re
import runpy
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # translations/zh
ROOT = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(ROOT, "book")
sys.path.insert(0, HERE)
import strings_zh as S  # noqa: E402
GEN = os.path.join(HERE, S.BUILD_DIR, "gen")
EN = os.path.join(GEN, "en")
os.makedirs(EN, exist_ok=True)
sys.path.insert(0, os.path.join(HERE, "backmatter"))
sys.path.insert(0, os.path.join(BOOK, "compute"))
sys.stdout.reconfigure(encoding="utf-8")
import strings_constants_zh as C  # noqa: E402

PROBLEMS = []
_open = builtins.open


class _Out(io.StringIO):
    def reconfigure(self, **k):      # the English scripts set stdout to UTF-8
        pass


def run_english(script):
    """Run book/compute/<script> in this process; a write to book/src/<f> goes to build/gen/en/<f>."""
    def opener(file, mode="r", *a, **k):
        p = os.path.abspath(file) if isinstance(file, str) else file
        if isinstance(p, str) and any(c in mode for c in "wax+"):
            if p.startswith(os.path.join(BOOK, "src") + os.sep):
                p = os.path.join(EN, os.path.basename(p))
            elif os.path.normcase(p).startswith(os.path.normcase(BOOK)):
                raise SystemExit("make_constants_zh: %s would write into book/: %s" % (script, p))
        return _open(p, mode, *a, **k)
    old = sys.argv
    sys.argv = [os.path.join(BOOK, "compute", script)]
    out = _Out()
    try:
        with contextlib.redirect_stdout(out):
            try:
                runpy.run_path(sys.argv[0], init_globals={"open": opener}, run_name="__main__")
            except SystemExit as e:
                if e.code not in (None, 0):
                    raise SystemExit("make_constants_zh: %s stopped: %s\n%s" % (script, e.code, out.getvalue()))
    finally:
        sys.argv = old
    return out.getvalue()


DIGITS = re.compile(r"\d+")


def same_digits(en, zh, where):
    """A Chinese string carries exactly the digit groups of its English string."""
    if sorted(DIGITS.findall(en)) != sorted(DIGITS.findall(zh)):
        PROBLEMS.append((where + " (digits differ from the English)", "%s  ->  %s" % (en[:90], zh[:90])))


MASK = re.compile(r"\$[^$]*\$|\d+")


def mask(s):
    """(s with each $...$ group and each digit run replaced by {0}, {1}, ..., the pieces)."""
    pieces = []

    def one(m):
        pieces.append(m.group(0))
        return "{%d}" % (len(pieces) - 1)
    return MASK.sub(one, s), pieces


def unmask(skel, pieces, where):
    used = sorted(int(i) for i in re.findall(r"\{(\d+)\}", skel))
    if used != list(range(len(pieces))):
        raise SystemExit("make_constants_zh: %s uses other placeholders than its English key: %r" % (where, skel))
    return re.sub(r"\{(\d+)\}", lambda m: pieces[int(m.group(1))], skel)


def flexible(pattern):
    """A PHRASES pattern with each literal space matching any run of whitespace (a line break in the
    English output)."""
    return re.compile(pattern.replace(" ", r"\s+"))


# English words that must not be left on the Chinese page (outside commands, math and URLs)
ENGLISH = re.compile(r"(?<![\\A-Za-z0-9-])(?:the|and|of|from|with|by|at|for|in|as|per|table|rows?|value|"
                     r"values|used|standard|energy|constant|constants|combinations?|conversions?|exact|"
                     r"means|each|reads|quantity|unit|relative|uncertainty|book|full|text)(?![\w-])", re.I)


def check_left(text):
    t = re.sub(r"(?m)^%.*$", "", text)
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})?", " ", t)
    t = re.sub(r"\\(?:url|ref|label|SI|si|num)\{[^}]*\}(?:\{[^}]*\})?|\$[^$]*\$|\\[A-Za-z]+", " ", t)
    t = re.sub(r"\bS\[[^\]]*\]|p\{[^}]*\}|@\{\}|>\{[^}]*\}", " ", t)
    for m in ENGLISH.finditer(t):
        PROBLEMS.append(("English left", t[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")))


def constants():
    run_english("make_constants.py")
    t = _open(os.path.join(EN, "frontmatter_constants.tex"), encoding="utf-8").read()
    en_t = t
    # 1. phrases (prose, headings, column heads), each exactly once
    for en, zh in C.PHRASES:
        rx = flexible(en)
        found = rx.findall(t)
        if len(found) != 1:
            PROBLEMS.append(("phrase found %d times" % len(found), en[:90]))
            continue
        m = rx.search(t)
        new = m.expand(zh)
        same_digits(m.group(0), new, "phrase")
        t = t[:m.start()] + new + t[m.end():]
    # 2. the page title on the heading lines
    en_title, zh_title = C.TITLE
    n_title = t.count(en_title)
    if n_title != 4:          # \chapter*, \opchemcontentsline, \markboth twice
        PROBLEMS.append(("page title found %d times, expected 4" % n_title, en_title))
    t = t.replace(en_title, zh_title)
    # 3. table rows: the name in the first cell; "exact" in the uncertainty column
    out = []
    for line in t.splitlines():
        if line.startswith("%"):
            out.append("% Chinese: translations/zh/backmatter/make_constants_zh.py from book/compute/make_constants.py "
                       "(strings: backmatter/strings_constants_zh.py); do not edit.")
            continue
        if " & " in line and line.endswith("\\\\") and not line.startswith("\\begin"):
            cells = line[:-2].split(" & ")
            name = cells[0]
            if name not in C.HEADS:
                key, pieces = mask(name)
                if key in C.NAMES and C.NAMES[key]:
                    cells[0] = unmask(C.NAMES[key], pieces, "row name %r" % key)
                    same_digits(name, cells[0], "row name")
                else:
                    PROBLEMS.append(("row name not in strings_constants_zh.NAMES", key))
            cells = [C.EXACT if c.strip() == "exact" else c for c in cells]
            line = " & ".join(cells) + "\\\\"
        out.append(line)
    text = "\n".join(out) + "\n"
    # every number of the English page is on the Chinese page, in order
    if DIGITS.findall(re.sub(r"(?m)^%.*$", "", en_t)) != DIGITS.findall(re.sub(r"(?m)^%.*$", "", text)):
        PROBLEMS.append(("numbers of the page differ from the English page", ""))
    check_left(text)
    return text


text = constants()
if PROBLEMS:
    stale = os.path.join(GEN, "frontmatter_constants.tex")
    if os.path.exists(stale):          # never leave an older Chinese page for make_wrappers.py to input
        os.remove(stale)
    for w, k in PROBLEMS:
        print("problem (%s): %s" % (w, k))
    raise SystemExit("make_constants_zh: %d problem(s); the Chinese constants page was not written" % len(PROBLEMS))
with _open(os.path.join(GEN, "frontmatter_constants.tex"), "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
print("make_constants_zh: constants page -> %s/gen/frontmatter_constants.tex" % S.BUILD_DIR)
