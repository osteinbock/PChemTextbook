"""Spanish generated front and back matter (translations/es/<build>/gen/), without editing the
English scripts. Adapted from the German backmatter/make_back_de.py (2026-11-22) by the
infrastructure agent of the full Spanish run, 2026-11-24.

Usage: python -I backmatter/make_back_es.py [--extract]     (run from translations/es; build_es.ps1
-Book does; <build> is build/ or build_comma/ as strings_es.BUILD_DIR says)

The English generators book/compute/make_constants.py, make_data.py and make_credits.py run
unchanged, in this process, with open() redirected: what they would write into book/ goes to
<build>/gen/en/ (book/ is never written; any other write into book/ stops the run). Their English
output is then put into Spanish with the string tables:
- backmatter/strings_back.py: headings, prose, column heads, constant names, the image-credit
  headings, the subscripts page, the regional-variants page (owner: the build);
- backmatter/strings_data.py: card names and quantity labels of the data collections, and the full
  image-credit texts; with backmatter/strings_sources.py, the data sources (2.1.1).
Every English string must be in a table: a missing one stops the run and is listed (--extract
writes the missing ones to backmatter/strings_data_missing.py, to be translated and moved into
strings_data.py). Numbers are never in the tables: siunitx prints the build's decimal marker of
\\num and \\SI, and every translated string must carry exactly the digits of its English string (a
typed or changed number stops the run).

Written to <build>/gen/:
  frontmatter_constants.tex    the constants page
  frontmatter_subscripts.tex   "Subíndices del inglés" (estilo_es.md R45, §6a)
  backmatter_variants.tex      "Variantes regionales" (estilo_es.md R12; from the term base's
                               "[once: yes]" equivalents)
  data.tex                     the data collections
  credits.tex                  the image credits
  registry.csv, registry.json  the registry download of the HTML edition (as in English: a data
                               file, its keys and words stay English, as the German D2)
"""
import builtins
import contextlib
import io
import os
import re
import runpy
import sys
import unicodedata

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # translations/es
ROOT = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(ROOT, "book")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "tools"))
import strings_es as S  # noqa: E402
import termbase_es as TB  # noqa: E402
GEN = os.path.join(HERE, S.BUILD_DIR, "gen")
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


def run_english(script, argv=(), tolerate=None):
    """Run book/compute/<script> in this process; a write to book/src/<f> goes to <build>/gen/en/<f>."""
    def opener(file, mode="r", *a, **k):
        p = os.path.abspath(file) if isinstance(file, str) else file
        if isinstance(p, str) and any(c in mode for c in "wax+"):
            if p.startswith(os.path.join(BOOK, "src") + os.sep):
                p = os.path.join(EN, os.path.basename(p))
            elif os.path.normcase(p).startswith(os.path.normcase(BOOK)):
                raise SystemExit("make_back_es: %s would write into book/: %s" % (script, p))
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
                    raise SystemExit("make_back_es: %s stopped: %s\n%s" % (script, e.code, out.getvalue()))
    finally:
        sys.argv = old
    return out.getvalue()


def read(p):
    with _open(p, encoding="utf-8") as f:
        return f.read()


def write(name, text):
    with _open(os.path.join(GEN, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


DIGITS = re.compile(r"\d+")


def same_digits(en, es, where):
    """A translated string carries exactly the digit groups of its English string (no number typed
    or changed by hand; CLAUDE.md rule 1)."""
    if sorted(DIGITS.findall(en)) != sorted(DIGITS.findall(es)):
        PROBLEMS.append((where + " (digits differ from the English)", "%s  ->  %s" % (en[:90], es[:90])))


def exact(table, s, where):
    """The Spanish of an English string that must be in the table."""
    if s in table and table[s]:
        same_digits(s, table[s], where)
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
    same_digits(re.sub(r"\{\d+\}", "", k), re.sub(r"\{\d+\}", "", table[k]), where)
    es = unmask(table[k], pieces)
    if es is None:
        raise SystemExit("make_back_es: %s template uses other placeholders than %r: %r" % (where, k, table[k]))
    return es


# English words that must not be left on a generated Spanish page (outside commands, math, URLs)
ENGLISH = re.compile(r"(?<![\\A-Za-z0-9-])(?:the|and|of|from|with|by|at|for|table|rows?|continued|"
                     r"value|source|used|standard|energy|constant|exact|see|section|figure)(?![\w-])", re.I)


def check_left(text, where):
    t = "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in text.splitlines()
                  if not l.startswith(("\\begin{tabular}", "\\opchemconstantstable", "%")))
    t = re.sub(r"\\en\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", " ", t)          # English marked as English
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}", " ", t)
    t = re.sub(r"\\(?:url|ref|label|opchemdatafile)\{[^}]*\}|\$[^$]*\$|\\[A-Za-z]+", " ", t)
    for m in ENGLISH.finditer(t):
        PROBLEMS.append((where + " (English left)", t[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")))


def heading_page(title, intro):
    return [r"\clearpage\onecolumn",
            r"\chapter*{%s}\opchemcontentsline{%s}%%" % (title, title),
            r"\markboth{%s}{%s}%%" % (title, title),
            r"\thispagestyle{opener}", "",
            r"{\raggedright " + intro + r"\par}", ""]


# ---- 1. constants page ---------------------------------------------------------------------------
def constants():
    run_english("make_constants.py")
    t = read(os.path.join(EN, "frontmatter_constants.tex"))
    out = []
    for line in t.splitlines():
        if line.startswith("%"):
            out.append("% Spanish: translations/es/backmatter/make_back_es.py from book/compute/make_constants.py.")
            continue
        new = line
        for en, es in B.CONSTANTS_PHRASES:
            if en in new:
                same_digits(en, es, "constants phrase")
                new = new.replace(en, es)
        # a table row: the name before the first & ; "exact" in the uncertainty column
        if " & " in new and new.endswith("\\\\") and "\\toprule" not in new:
            cells = new[:-2].split(" & ")
            name = cells[0]
            if name in B.CONSTANT_NAMES:
                same_digits(name, B.CONSTANT_NAMES[name], "constant name")
                cells[0] = B.CONSTANT_NAMES[name]
            elif name not in B.CONSTANT_NAMES.values() and name not in B.CONSTANTS_HEADS:
                PROBLEMS.append(("constants row", name))
            cells = [B.CONSTANTS_EXACT if c == "exact" else c for c in cells]
            new = " & ".join(cells) + "\\\\"
        # the decimal in the example sentence: $...=1.381$ -> \num, so the comma build gets the comma
        new = re.sub(r"=(\d+\.\d+)\$", r"=\\num{\1}$", new)
        out.append(new)
    text = "\n".join(out) + "\n"
    check_left(re.sub(r"(?m)^%.*$", "", text), "constants")
    write("frontmatter_constants.tex", text)


# ---- 2. subscripts page (estilo_es.md R45, §6a) --------------------------------------------------
def subscripts():
    est = read(os.path.join(HERE, "spec", "estilo_es.md"))
    m = re.search(r"\*\*R45\.\*\*(.*?)(?:\n\n|\n\*\*§6a)", est, re.S)
    if not m:
        raise SystemExit("make_back_es: estilo_es.md R45 not found")
    a = re.search(r"Affected:(.*?)\.\s*Counts", m.group(1), re.S)
    if not a:
        raise SystemExit("make_back_es: estilo_es.md R45: the list after 'Affected:' not found")
    body = re.sub(r"\([^()]*\)", "", a.group(1))
    body = re.sub(r"\*T\*<sub>[a-z]</sub>", "", body)
    listed = []
    for tok in re.split(r",|\band\b", body):
        for w in tok.split():
            if re.fullmatch(r"[A-Za-z]{1,5}", w) and w != "and":
                listed.append(w)
                break
    have = [s for s, _, _ in B.SUBSCRIPTS]
    for s in listed:
        if s not in have:
            PROBLEMS.append(("subscripts: in estilo_es.md R45, not in strings_back.SUBSCRIPTS", s))
    for s in have:
        if s not in listed:
            PROBLEMS.append(("subscripts: in strings_back.SUBSCRIPTS, not in estilo_es.md R45", s))
    rows = [r"\textrm{%s} & \textit{\en{%s}} & %s\\" % (sym, en, es) for sym, en, es in B.SUBSCRIPTS]
    # tables in \opchemconstantstable (book_print.tex, book_html.tex): header row tagged in the PDF,
    # a focusable scroll region in the HTML (a table wider than a phone; the reflow gate). Not inside
    # a center environment: there LaTeXML puts the class on the table, not on its paragraph, and the
    # post-processor does not make the region (tested 2026-11-24, es_infra_book)
    lines = (["% Generated by translations/es/backmatter/make_back_es.py from translations/es/spec/estilo_es.md "
              "R45 and backmatter/strings_back.py; do not edit."]
             + heading_page(B.SUBSCRIPTS_TITLE, B.SUBSCRIPTS_INTRO)
             + [r"\opchemconstantstable{\tablefont", r"\begin{tabular}{@{}lll@{}}", r"\toprule",
                r"%s & %s & %s\\" % B.SUBSCRIPTS_HEAD, r"\midrule"] + rows
             + [r"\bottomrule", r"\end{tabular}}", ""])
    text = "\n".join(lines) + "\n"
    check_left(text, "subscripts")
    write("frontmatter_subscripts.tex", text)
    return len(rows)


# ---- 3. regional variants (estilo_es.md R11, R12) ------------------------------------------------
def sort_key(s):
    t = "".join({"ñ": "n~", "Ñ": "n~"}.get(c, c) for c in s)
    t = unicodedata.normalize("NFKD", t)
    return "".join(c for c in t if not unicodedata.combining(c)).lower()


def book_files():
    """The Spanish source files in book order (opener, sections), for the section of first use."""
    out = []
    for n in range(0, 40):
        p = os.path.join(BOOK, "src", "ch%02d.tex" % n)
        if not os.path.exists(p):
            continue
        for name in re.findall(r"^\s*\\input\{src/([^}]+)\}", read(p), re.M):
            es = os.path.join(HERE, "src", name + ".tex")
            if os.path.exists(es):
                out.append((name, re.sub(r"(?<!\\)%.*", "", read(es)).lower()))
    return out


def section_of(name, n_only=False):
    m = re.match(r"ch(\d\d)_(\d\d)", name)
    if m:
        return "%d.%d" % (int(m.group(1)), int(m.group(2)))
    m = re.match(r"ch(\d\d)_opener", name)
    return "%d" % int(m.group(1)) if m else ""


def variants():
    files = book_files()
    pairs, notes_missing = [], []
    for r in TB.rows():
        items = TB.once_items(r["equiv"])
        if not items:
            continue
        over = B.VARIANT_ROWS.get(r["en"])
        if over is not None:
            todo = over                                     # [(preferred, equivalent, where)]
        else:
            pref = TB.strip_parens(r["pref"])
            todo = []
            for form, note, rest in items:
                if note in B.VARIANT_NOT_REGIONAL or re.fullmatch(r"[A-Z]{2,6}", form):
                    continue                                # English terms and acronyms: index only
                if note in B.VARIANT_WHERE:
                    where = B.VARIANT_WHERE[note]
                else:
                    # a note added during the run (rows folded in by the orchestrator): its region
                    # names, in the order of strings_back.VARIANT_REGIONS; listed as a warning so that
                    # a line can be added to VARIANT_WHERE
                    found = [es for en, es in B.VARIANT_REGIONS if re.search(r"\b%s\b" % re.escape(en), note)]
                    where = ", ".join(dict.fromkeys(found))
                    notes_missing.append("%s -> %s" % (note, where or "–"))
                todo.append((pref, TB.strip_parens(form), where))
        for pref, form, where in todo:
            sec = ""
            # where the Spanish text names it once (R11: "(también X)"), else the term base's section
            # of first use
            pat = re.compile(r"\(\s*también\s+(?:\\[a-z]+\{)*%s(?!\w)" % re.escape(form.lower()))
            for name, text in files:
                if pat.search(text):
                    sec = section_of(name)
                    break
            if not sec:
                m = re.fullmatch(r"(\d+)\.(\d\d)", r["sec"])
                if m:
                    sec = "%d.%d" % (int(m.group(1)), int(m.group(2)))
            pairs.append((pref, form, where or "–", sec or "–"))
    for n in sorted(set(notes_missing)):
        WARNINGS.append("variants: note not in strings_back.VARIANT_WHERE, region words used: %s" % n)
    pairs.sort(key=lambda p: (sort_key(p[0]), sort_key(p[1])))
    # term-base forms are plain text: a power ("ley T^3 de Debye") is set as math
    pairs = [tuple(re.sub(r"\b([A-Za-z])\^(\d)\b", r"$\1^\2$", c) for c in p) for p in pairs]
    # two term-base rows can give the same rendered row (matraz | balón, from "flask" and
    # "flask (round-bottom, evacuated)"): print it once (E01, 2.1.1 review, 2026-11-25)
    pairs = list(dict.fromkeys(pairs))
    lines = (["% Generated by translations/es/backmatter/make_back_es.py from translations/es/spec/termbase_es_book.md "
              "(\"[once: yes]\" equivalents) and backmatter/strings_back.py; do not edit."]
             + heading_page(B.VARIANTS_TITLE, B.VARIANTS_INTRO))
    # one table per page (a tabular does not break): the first, under the introduction, with
    # VARIANTS_FIRST_ROWS rows, the others of at most VARIANTS_ROWS_PER_TABLE rows, all about the same
    # length (none left with two rows)
    first = B.VARIANTS_FIRST_ROWS
    rest = pairs[first:]
    nt = -(-len(rest) // B.VARIANTS_ROWS_PER_TABLE)
    chunk = (-(-len(rest) // nt) if nt else 1) or 1
    bounds = [(0, min(first, len(pairs)))] + [(i, i + chunk) for i in range(first, len(pairs), chunk)]
    for i, j in bounds:
        if i >= len(pairs):
            break
        # a heading per table, "acoplamiento – coeficientes": the HTML scroll region of each table is
        # named after the heading above it, and two regions with one name fail axe (landmark-unique,
        # es_infra_book, 2026-11-24)
        last = pairs[min(j, len(pairs)) - 1][0]
        lines += [r"\subsection*{%s – %s}" % (pairs[i][0], last), r"\opchemconstantstable{\tablefont",
                  r"\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.30\textwidth}"
                  r">{\raggedright\arraybackslash}p{0.30\textwidth}"
                  r">{\raggedright\arraybackslash}p{0.24\textwidth}l@{}}",
                  r"\toprule", r"%s & %s & %s & %s\\" % B.VARIANTS_HEAD, r"\midrule"]
        lines += [r"%s & %s & %s & %s\\" % p for p in pairs[i:j]]
        lines += [r"\bottomrule", r"\end{tabular}}", r"\medskip", ""]
    text = "\n".join(lines) + "\n"
    check_left(text, "variants")
    write("backmatter_variants.tex", text)
    return pairs


# ---- 4. data collections -------------------------------------------------------------------------
def data():
    run_english("make_data.py", ["--files", GEN], tolerate="src/data.tex was written but must not be used")
    t = read(os.path.join(EN, "data.tex"))
    labels = getattr(SD, "LABELS", {}) if SD else {}
    names = getattr(SD, "NAMES", {}) if SD else {}
    out = []
    for line in t.splitlines():
        if line.startswith("%"):
            out.append("% Spanish: translations/es/backmatter/make_back_es.py from book/compute/make_data.py.")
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
            for en, es in B.DATA_UNITS.items():       # unit words written out by the registry
                v = v.replace(en, es)
            if re.search(r"\\mathrm\{[^}]*(?:per|hour|day|year|minute)", v):
                PROBLEMS.append(("data unit word", v))
            if v == "parameter set":
                v = B.DATA_WORDS["parameter set"]
            # the Used-in column: "10.4, 14.1" stays; a word in it is English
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
            # the book's words around each reference in Spanish; titles, quotations and English names
            # as published, each in its own \en{...} (estilo_es.md R59d; strings_sources.py). Until
            # 2.1.1 the whole entry was put in \en{...} and left out of check_left, which let English
            # connecting prose through (es 2.1 review, PDF pp. 599-602)
            (key,), j = args(line, len("\\datasource"), 1)
            src = line[j:]
            if src.strip():
                es = exact(getattr(SD, "SOURCES", {}) if SD else {}, src, "data source")
                if sorted(re.findall(r"\\url\{[^}]*\}", es)) != sorted(re.findall(r"\\url\{[^}]*\}", src)):
                    PROBLEMS.append(("data source: links differ from the English", src[:80]))
                out.append("\\datasource{%s}%s" % (key, es))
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
                for en, es in B.DATA_PHASES.items():
                    c = c.replace(en, es)
                new.append(c)
            out.append(" & ".join(new) + "\\\\")
            continue
        if re.match(r"^[A-Za-z\\]", line) and not line.startswith(("\\begin", "\\end", "\\centering", "\\label",
                                                                    "\\tablefont", "\\toprule", "\\midrule",
                                                                    "\\bottomrule", "\\vspace", "\\makeatletter",
                                                                    "\\hfill")):
            # a paragraph of prose (the openings of the chapter, the sections and the tables)
            if line in B.DATA_PROSE:
                out.append(exact(B.DATA_PROSE, line, "data prose"))
            elif line.startswith("\\noindent ") and line[len("\\noindent "):] in B.DATA_PROSE:
                out.append("\\noindent " + exact(B.DATA_PROSE, line[len("\\noindent "):], "data prose"))
            else:
                PROBLEMS.append(("data prose", line[:200]))
                out.append(line)
            continue
        out.append(line)
    text = "\n".join(out) + "\n"
    # every line is checked, the sources included (their English is inside \en{...}); titles in
    # another language than English are printed untagged and named in strings_sources.py
    checked = re.sub(r"\bCC BY(?:-SA)?\b", " ", text)          # license names (identifiers)
    for s in (getattr(SD, "SOURCES_NOT_ENGLISH", ()) if SD else ()):
        checked = checked.replace(s, " ")
    check_left(checked, "data")
    write("data.tex", text)
    for f in ("registry.csv", "registry.json"):         # written by make_data.py --files
        if not os.path.exists(os.path.join(GEN, f)):
            PROBLEMS.append(("registry file", f))


# ---- 5. image credits ----------------------------------------------------------------------------
def credits():
    run_english("make_credits.py")
    t = read(os.path.join(EN, "credits.tex"))
    out = []
    for line in t.splitlines():
        if line.startswith("%"):
            out.append("% Spanish: translations/es/backmatter/make_back_es.py from book/compute/make_credits.py.")
            continue
        if line.startswith("\\opchemchapterstar{"):
            (h,), j = args(line, len("\\opchemchapterstar"), 1)
            out.append("\\opchemchapterstar{%s}%s" % (exact(B.CREDITS_HEADINGS, h, "credits heading"), line[j:]))
            continue
        m = re.match(r"^\\imagecredit(?=\{)", line)
        if not m:
            if re.search(r"[A-Za-z]{3}", line) and not line.startswith(("\\", "}")):
                out.append(exact(B.CREDITS_PROSE, line, "credits prose"))
            else:
                out.append(line)
            continue
        (where, text), j = args(line, m.end(), 2)
        for en, es in B.CREDITS_WHERE:
            where = where.replace(en, es)
        if re.search(r"Section|Figure|Chapter|Table", where):
            PROBLEMS.append(("image credit: English reference word", where))
        # the whole credit in Spanish (strings_data.CREDITS, keyed by the English text): titles of
        # works stay as published (in \en{...}), the book's words (modified, license, source) are Spanish
        es = exact(getattr(SD, "CREDITS", {}) if SD else {}, text, "image credit")
        if sorted(re.findall(r"\\url\{[^}]*\}", es)) != sorted(re.findall(r"\\url\{[^}]*\}", text)):
            PROBLEMS.append(("image credit: links differ from the English", text[:80]))
        out.append("\\imagecredit{%s}{%s}%s" % (where, es, line[j:]))
    write("credits.tex", "\n".join(out) + "\n")


n_sub = subscripts()
n_var = len(variants())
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
    srcs = [k for w, k in seen if w == "data source"]
    if EXTRACT and (labels or names or creds or srcs):
        with _open(os.path.join(HERE, "backmatter", "strings_data_missing.py"), "w", encoding="utf-8") as f:
            f.write("# Missing Spanish strings of the data collections and image credits (make_back_es.py "
                    "--extract); translate and move into strings_data.py.\n")
            f.write("NAMES = {\n" + "".join("    %r: \"\",\n" % k for k in names) + "}\n")
            f.write("LABELS = {\n" + "".join("    %r: \"\",\n" % k for k in labels) + "}\n")
            f.write("CREDITS = {\n" + "".join("    %r:\n        \"\",\n" % k for k in creds) + "}\n")
            f.write("SOURCES = {    # move into strings_sources.py\n"
                    + "".join("    %r:\n        \"\",\n" % k for k in srcs) + "}\n")
    kinds = {}
    for w, k in seen:
        kinds[w] = kinds.get(w, 0) + 1
    print("missing by kind: " + "; ".join("%s %d" % kv for kv in sorted(kinds.items())))
    shown = 0
    for w, k in seen:
        if w in ("quantity label", "card name", "element name", "image credit", "data source") and EXTRACT:
            continue                     # written to strings_data_missing.py
        if shown < 80:
            print("missing (%s): %s" % (w, k))
            shown += 1
    raise SystemExit("make_back_es: %d English string(s) without Spanish (%d labels, %d names, %d credits, "
                     "%d sources); see above" % (len(seen), len(labels), len(names), len(creds), len(srcs)))
print("make_back_es: constants page, subscripts page (%d rows), regional variants (%d pairs), data collections, "
      "credits, registry files -> %s/gen" % (n_sub, n_var, S.BUILD_DIR))
