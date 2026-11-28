"""German generated back matter and front-matter pages (translations/de/build/gen/), without
editing the English scripts.

Usage: python -I backmatter/make_back_de.py [--extract]     (run from translations/de)

The English generators book/compute/make_constants.py, make_data.py and make_credits.py run
unchanged, in this process, with open() redirected: what they would write into book/ goes to
build/gen/en/ (book/ is never written; any other write into book/ stops the run). Their English
output is then put into German with the string tables:
- backmatter/strings_back.py: headings, prose, column heads, constant names, the image-credit words
  and modifications, the subscript page (owner: the build, agent A);
- backmatter/strings_data.py: card names and quantity labels of the data collections.
Every English string must be in a table: a missing one stops the run and is listed (--extract
writes the missing ones to backmatter/strings_data_missing.py, to be translated and moved into
strings_data.py). Numbers are never in the tables: siunitx prints the decimal comma of \\num and
\\SI; a bare decimal in a template is a template error.

Written:
  build/gen/frontmatter_constants.tex   the constants page
  build/gen/frontmatter_subscripts.tex  "Indizes aus dem Englischen" (from spec/stil_de.md §4a)
  build/gen/data.tex                    the data collections
  build/gen/credits.tex                 the image credits
  build/gen/registry.csv, registry.json the registry download of the HTML edition (as in English)
"""
import builtins
import contextlib
import io
import os
import re
import runpy
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # translations/de
ROOT = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(ROOT, "book")
GEN = os.path.join(HERE, "build", "gen")
EN = os.path.join(GEN, "en")
os.makedirs(EN, exist_ok=True)
sys.path.insert(0, os.path.join(HERE, "backmatter"))
sys.path.insert(0, os.path.join(BOOK, "compute"))
sys.stdout.reconfigure(encoding="utf-8")
import strings_back as B  # noqa: E402
try:
    import strings_data as SD  # noqa: E402
except ImportError:
    SD = None
EXTRACT = "--extract" in sys.argv
PROBLEMS = []
WARNINGS = []

# ---- run an English generator with its writes redirected ---------------------------------------
_open = builtins.open


class _Out(io.StringIO):
    def reconfigure(self, **k):      # the English scripts set stdout to UTF-8
        pass


def run_english(script, argv=(), redirect=None, tolerate=None):
    """Run book/compute/<script> in this process; a write to book/src/<f> goes to build/gen/en/<f>."""
    def opener(file, mode="r", *a, **k):
        p = os.path.abspath(file) if isinstance(file, str) else file
        if isinstance(p, str) and any(c in mode for c in "wax+"):
            if p.startswith(os.path.join(BOOK, "src") + os.sep):
                p = os.path.join(EN, os.path.basename(p))
            elif redirect and p in redirect:
                p = redirect[p]
            elif os.path.normcase(p).startswith(os.path.normcase(BOOK)):
                raise SystemExit("make_back_de: %s would write into book/: %s" % (script, p))
        return _open(p, mode, *a, **k)
    old = sys.argv
    sys.argv = [os.path.join(BOOK, "compute", script)] + list(argv)
    out = _Out()
    try:
        with contextlib.redirect_stdout(out):
            try:
                runpy.run_path(sys.argv[0], init_globals={"open": opener}, run_name="__main__")
            except SystemExit as e:
                if e.code not in (None, 0) and tolerate and tolerate in out.getvalue():
                    WARNINGS.append("%s exited with %s (as in the English build, which uses its output): %s"
                                    % (script, e.code, "; ".join(l for l in out.getvalue().splitlines()
                                                                 if l.startswith("problem:"))))
                elif e.code not in (None, 0):
                    raise SystemExit("make_back_de: %s stopped: %s\n%s" % (script, e.code, out.getvalue()))
    finally:
        sys.argv = old
    return out.getvalue()


def read(p):
    with _open(p, encoding="utf-8") as f:
        return f.read()


def write(name, text):
    with _open(os.path.join(GEN, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def exact(table, s, where):
    """The German of an English string that must be in the table."""
    if s in table and table[s]:
        return table[s]
    PROBLEMS.append((where, s))
    return s


# ---- brace groups and masking --------------------------------------------------------------------
def group(s, i):
    assert s[i] == "{", s[i:i + 40]
    depth, j = 0, i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced: " + s[i:i + 60])


def args(s, i, n):
    out = []
    for _ in range(n):
        a, i = group(s, i)
        out.append(a)
    return out, i


MASK = re.compile(r"\$[^$]*\$|\\(?:SI|si|num|isotope|ref)\{[^{}]*\}(?:\{[^{}]*\})?")


def mask(s):
    """(skeleton with {0}, {1} ... in place of math and siunitx/isotope groups, the masked pieces)."""
    pieces = []

    def one(m):
        pieces.append(m.group(0))
        return "{%d}" % (len(pieces) - 1)
    return MASK.sub(one, s), pieces


def unmask(skel, pieces):
    used = {int(i) for i in re.findall(r"\{(\d+)\}", skel)}
    if used != set(range(len(pieces))):
        return None
    return re.sub(r"\{(\d+)\}", lambda m: pieces[int(m.group(1))], skel)


def template(table, s, where):
    """s with its math and numbers masked, looked up in table, and filled again."""
    k, pieces = mask(s)
    if SD is None or k not in table or not table[k]:
        PROBLEMS.append((where, k))
        return s
    de = unmask(table[k], pieces)
    if de is None:
        raise SystemExit("make_back_de: %s template uses other placeholders than %r: %r" % (where, k, table[k]))
    return de


ENGLISH = re.compile(r"(?<![\\A-Za-z0-9-])(?:the|and|of|from|with|by|at|for|table|rows?|continued|"
                     r"value|source|used|standard|molar|energy|constant|exact)(?![\w-])")


def check_left(text, where):
    """English words left in the text of a generated page (outside commands, math and URLs)."""
    t = "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in text.splitlines()
                  if not l.startswith(("\\begin{tabular}", "\\opchemconstantstable", "%")))
    t = re.sub(r"\\engl\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", " ", t)        # English marked as English
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}", " ", t)
    t = re.sub(r"\\url\{[^}]*\}|\$[^$]*\$|\\[A-Za-z]+", " ", t)
    for m in ENGLISH.finditer(t):
        PROBLEMS.append((where + " (English left)", t[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")))


# ---- 1. constants page ---------------------------------------------------------------------------
def constants():
    run_english("make_constants.py")
    t = read(os.path.join(EN, "frontmatter_constants.tex"))
    out = []
    for line in t.splitlines():
        if line.startswith("%"):
            out.append("% German: translations/de/backmatter/make_back_de.py from book/compute/make_constants.py.")
            continue
        new = line
        for en, de in B.CONSTANTS_PHRASES:
            new = new.replace(en, de)
        # a table row: the name before the first & ; "exact" in the uncertainty column
        if " & " in new and new.endswith("\\\\") and "\\toprule" not in new:
            cells = new[:-2].split(" & ")
            name = cells[0]
            if name in B.CONSTANT_NAMES:
                cells[0] = B.CONSTANT_NAMES[name]
            elif name not in B.CONSTANT_NAMES.values() and name not in B.CONSTANTS_HEADS:
                PROBLEMS.append(("constants row", name))
            cells = [B.CONSTANTS_EXACT if c == "exact" else c for c in cells]
            new = " & ".join(cells) + "\\\\"
        # the decimal in the example sentence: $...=1.381$ -> \num, so it gets the comma
        new = re.sub(r"=(\d+\.\d+)\$", r"=\\num{\1}$", new)
        out.append(new)
    text = "\n".join(out) + "\n"
    check_left(re.sub(r"(?m)^%.*$", "", text), "constants")
    write("frontmatter_constants.tex", text)


# ---- 2. subscripts page (stil_de.md §4a) ---------------------------------------------------------
def subscripts():
    stil = read(os.path.join(HERE, "spec", "stil_de.md"))
    sec = stil[stil.index("## 4a."):stil.index("## 3b.")]
    m = re.search(r"Betroffen \(.*?\):(.*?)Nicht erklärt werden", sec, re.S)
    if not m:
        raise SystemExit("make_back_de: stil_de.md §4a: the list after 'Betroffen' not found")
    listed = []
    # the list: "trs (109, Kap. 3, transition), vap (88, Kap. 3), ... ; r, f, c (reaction, ...)"
    body = re.sub(r"\([^()]*\)", "", m.group(1))           # drop the parentheses
    body = body.split(" werden bei ")[0]     # "r, f, c (...) werden bei Δ_r, ... erklärt, weil ..."
    for tok in re.split(r"[,;]", body):
        w = tok.strip().split()
        if w and re.fullmatch(r"[A-Za-z]{1,5}", w[0]):
            listed.append(w[0])
    have = [s for s, _, _ in B.SUBSCRIPTS]
    for s in listed:
        if s not in have and s not in B.SUBSCRIPTS_TRANSLATED:
            PROBLEMS.append(("subscripts: in stil_de.md §4a, not in strings_back.SUBSCRIPTS", s))
    for s in have:
        if s not in listed:
            PROBLEMS.append(("subscripts: in strings_back.SUBSCRIPTS, not in stil_de.md §4a", s))
    rows = [r"\textrm{%s} & \textit{%s} & %s\\" % (sym, en, de) for sym, en, de in B.SUBSCRIPTS]
    title = B.SUBSCRIPTS_TITLE
    lines = ["% Generated by translations/de/backmatter/make_back_de.py from translations/de/spec/stil_de.md, "
             "section 4a, and backmatter/strings_back.py; do not edit.",
             r"\clearpage\onecolumn",
             r"\chapter*{%s}\opchemcontentsline{%s}%%" % (title, title),
             r"\markboth{%s}{%s}%%" % (title, title),
             r"\thispagestyle{opener}", "",
             r"{\raggedright " + B.SUBSCRIPTS_INTRO + r"\par}", "",
             r"\begin{center}{\tablefont",
             r"\begin{tabular}{@{}lll@{}}",
             r"\toprule",
             r"%s & %s & %s\\" % B.SUBSCRIPTS_HEAD,
             r"\midrule"] + rows + [r"\bottomrule", r"\end{tabular}}\end{center}", ""]
    write("frontmatter_subscripts.tex", "\n".join(lines) + "\n")
    return len(rows)


# ---- 3. data collections -------------------------------------------------------------------------
def data():
    run_english("make_data.py", ["--files", GEN], tolerate="src/data.tex was written but must not be used")
    t = read(os.path.join(EN, "data.tex"))
    labels = getattr(SD, "LABELS", {}) if SD else {}
    names = getattr(SD, "NAMES", {}) if SD else {}
    out = []
    for line in t.splitlines():
        if line.startswith("%"):
            out.append("% German: translations/de/backmatter/make_back_de.py from book/compute/make_data.py.")
            continue
        m = re.match(r"^\\begin\{datacard\}(?=\{)", line)
        if m:
            (title,), _ = args(line, m.end(), 1)
            cont = title.endswith(" (continued)")
            if cont:
                title = title[:-len(" (continued)")]
            if "\\enspace " in title:
                formula, name = title.split("\\enspace ", 1)
                title = formula + "\\enspace " + exact(names, name, "card name")
            else:                                   # proteins and biochemical reactants: the name
                title = exact(names, title, "card name")
            out.append("\\begin{datacard}{%s}" % (title + (" " + B.DATA_WORDS["(continued)"] if cont else "")))
            continue
        m = re.match(r"^\\datarow(?=\{)", line)
        if m:
            (q, v, s, u), _ = args(line, m.end(), 4)
            q = template(labels, q, "quantity label")
            v = re.sub(r"^table, (\d+) rows?$", lambda x: B.DATA_WORDS["table, %s"
                       % ("1 row" if x.group(1) == "1" else "N rows")].replace("N", x.group(1)), v)
            for en, de in B.DATA_UNITS.items():       # unit words written out by the registry
                v = v.replace(en, de)
            if re.search(r"\\mathrm\{[^}]*(?:per|hour|day|year|minute)", v):
                PROBLEMS.append(("data unit word", v))
            if v == "parameter set":
                v = B.DATA_WORDS["parameter set"]
            out.append("\\datarow{%s}{%s}{%s}{%s}" % (q, v, s, u))
            continue
        m = re.match(r"^\\(datachapter|datasection|datatables|datapart)(?=\{)", line)
        if m:
            (h,), j = args(line, m.end(), 1)
            out.append("\\%s{%s}%s" % (m.group(1), exact(B.DATA_HEADINGS, h, "heading"), line[j:]))
            continue
        m = re.match(r"^\\(caption|tablenote)(?=\{)", line)
        if m:
            (c,), j = args(line, m.end(), 1)
            out.append("\\%s{%s}%s" % (m.group(1), exact(B.DATA_PROSE, c, m.group(1)), line[j:]))
            continue
        if line.startswith("\\datasource"):
            # citations stay as published (the book says so on the sources page), tagged English;
            # an entry in the book's own words is German (strings_back.SOURCES; 2.1.1)
            (key,), j = args(line, len("\\datasource"), 1)
            src = line[j:]
            if key in B.SOURCES:
                en, de = B.SOURCES[key]
                if src != en:
                    PROBLEMS.append(("data source: English changed, German in strings_back.SOURCES", src))
                out.append("\\datasource{%s}%s" % (key, de))
            elif src.strip():
                out.append("\\datasource{%s}\\engl{%s}" % (key, src))
            else:
                out.append(line)
            continue
        if " & " in line and line.endswith("\\\\"):
            cells = line[:-2].split(" & ")
            if line in B.DATA_PROSE or line[:-2] in B.DATA_PROSE:     # a head row
                out.append(B.DATA_PROSE.get(line) or B.DATA_PROSE[line[:-2]] + "\\\\")
                continue
            new = []
            for c in cells:
                c = re.sub(r"^([A-Z][a-z]?), ([a-z]+)$", lambda x: "%s, %s" % (x.group(1), exact(
                    names, x.group(2), "element name")), c)
                for en, de in B.DATA_PHASES.items():
                    c = c.replace(en, de)
                new.append(c)
            out.append(" & ".join(new) + "\\\\")
            continue
        if re.match(r"^[A-Za-z\\]", line) and not line.startswith(("\\begin", "\\end", "\\centering", "\\label",
                                                                    "\\tablefont", "\\toprule", "\\midrule",
                                                                    "\\bottomrule", "\\vspace", "\\makeatletter",
                                                                    "\\hfill")):
            # a paragraph of prose (the openings of the chapter, the sections and the tables)
            if line in B.DATA_PROSE:
                out.append(B.DATA_PROSE[line])
            elif line.startswith("\\noindent ") and line[len("\\noindent "):] in B.DATA_PROSE:
                out.append("\\noindent " + B.DATA_PROSE[line[len("\\noindent "):]])
            else:
                PROBLEMS.append(("data prose", line[:200]))
                out.append(line)
            continue
        out.append(line)
    text = "\n".join(out) + "\n"
    # every line is checked, the sources included: their English is inside \engl{...} (2.1.1; until
    # then the \datasource lines were left out of the check)
    check_left(text, "data")
    write("data.tex", text)
    for f in ("registry.csv", "registry.json"):         # written by make_data.py --files
        if not os.path.exists(os.path.join(GEN, f)):
            PROBLEMS.append(("registry file", f))


# ---- 4. image credits ----------------------------------------------------------------------------
def credits():
    run_english("make_credits.py")
    t = read(os.path.join(EN, "credits.tex"))
    out = []
    for line in t.splitlines():
        if line.startswith("%"):
            out.append("% German: translations/de/backmatter/make_back_de.py from book/compute/make_credits.py.")
            continue
        if line.startswith("\\opchemchapterstar{"):
            (h,), j = args(line, len("\\opchemchapterstar"), 1)
            out.append("\\opchemchapterstar{%s}%s" % (exact(B.CREDITS_HEADINGS, h, "credits heading"), line[j:]))
            continue
        m = re.match(r"^\\imagecredit(?=\{)", line)
        if not m:
            out.append(line)
            continue
        (where, text), j = args(line, m.end(), 2)
        where = where.replace("Section~\\ref", "Abschnitt~\\ref").replace("Figure~\\ref", "Abbildung~\\ref")
        # the whole credit in German (strings_data.CREDITS, keyed by the English text): titles of
        # works stay as published, the book's words (modified, license, source) become German
        de = exact(getattr(SD, "CREDITS", {}) if SD else {}, text, "image credit")
        if sorted(re.findall(r"\\url\{[^}]*\}", de)) != sorted(re.findall(r"\\url\{[^}]*\}", text)):
            PROBLEMS.append(("image credit: links differ from the English", text[:80]))
        out.append("\\imagecredit{%s}{%s}%s" % (where, de, line[j:]))
    write("credits.tex", "\n".join(out) + "\n")


n_sub = subscripts()
constants()
credits()
data()
for w in WARNINGS:
    print("warning:", w)
if PROBLEMS:
    seen = []
    for p in PROBLEMS:
        if p not in seen:
            seen.append(p)
    labels = [k for w, k in seen if w == "quantity label"]
    names = [k for w, k in seen if w in ("card name", "element name")]
    creds = [k for w, k in seen if w == "image credit"]
    if EXTRACT and (labels or names or creds):
        with _open(os.path.join(HERE, "backmatter", "strings_data_missing.py"), "w", encoding="utf-8") as f:
            f.write("# Missing German strings of the data collections and image credits (make_back_de.py "
                    "--extract); translate and move into strings_data.py.\n")
            f.write("NAMES = {\n" + "".join("    %r: \"\",\n" % k for k in names) + "}\n")
            f.write("LABELS = {\n" + "".join("    %r: \"\",\n" % k for k in labels) + "}\n")
            f.write("CREDITS = {\n" + "".join("    %r:\n        \"\",\n" % k for k in creds) + "}\n")
    kinds = {}
    for w, k in seen:
        kinds[w] = kinds.get(w, 0) + 1
    print("missing by kind: " + "; ".join("%s %d" % kv for kv in sorted(kinds.items())))
    shown = 0
    for w, k in seen:
        if w in ("quantity label", "card name", "element name", "image credit") and EXTRACT:
            continue                     # written to strings_data_missing.py
        if shown < 80:
            print("missing (%s): %s" % (w, k))
            shown += 1
    raise SystemExit("make_back_de: %d English string(s) without German (%d labels, %d names); see above"
                     % (len(seen), len(labels), len(names)))
print("make_back_de: constants page, subscripts page (%d rows), data collections, credits, registry files "
      "-> build/gen" % n_sub)
