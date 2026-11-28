"""Write the German build files from the English ones (translations/de/build/gen/).

Usage:
  python -I tools/make_wrappers.py --chapters 1,10 [--job de_ch01_10] [--aux FILE ...] [--draft]
  python -I tools/make_wrappers.py --book [--job de_book] [--draft]
Run from translations/de (build_de.ps1 does). book/ is read, never written.

Written to build/gen/ (generated; translators write src/, never these):
- <job>_print.tex, <job>_html.tex: the wrappers, from book/book_print.tex and book/book_html.tex.
  Their preambles are kept, so every fix of the English edition reaches the German one; only what
  the language needs is changed, and each change is checked to apply once: PDF language de-DE,
  babel with ngerman as main language, opchem-de.sty after opchem-print (print), the German
  overlay opchem-html-de.tex (HTML), the German macros (macros/common.tex, then macros/chNN.tex),
  the data cards' column heads, the PDF title, the German cover, the German body.
- body_<job>.tex: the order of contents. For --book, book/src/book_body.tex with German semester
  and part pages (strings_de.BOOK_PARTS) and the German front and back matter; for --chapters,
  the listed chapters, their solutions and the index (no front matter, no divider pages).
- chNN.tex: each chapter, from book/src/chNN.tex. For each section the English values
  (book/compute/out/chNN_SS.tex), then the German overrides of the figure runner
  (build/compute/out/chNN_SS_de.tex, when it exists) and the German number forms
  (build/compute/out/chNN_SS_devals.tex, tools/de_values.py); then opener, sections, summary and
  practice. Search order for every source file: the German one (src/<name>.tex) first, then the
  English one (../../book/src/<name>.tex) as a fallback.
- solutions_<job>.tex: from book/src/solutions.tex ("Lösungen"), the listed chapters only.
- extlabels_<job>.tex: for a chapter build, the numbers of every label the build does not define,
  from the snapshot of the last complete English aux (build/english_aux/, tools/aux_snapshot.py; plus --aux files); \\ref prints them as
  plain numbers (P10.4 -> Ü10.4, C10.2 -> V10.2). Empty for the book.
- fallbacks_<job>.txt: every English file the build uses in place of a German one (sources,
  generated back matter, figures not in build/figures). The final book build must have none.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # translations/de
ROOT = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(ROOT, "book")
GEN = os.path.join(HERE, "build", "gen")
sys.path.insert(0, HERE)
import strings_de as S  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--chapters", default="")
ap.add_argument("--book", action="store_true")
ap.add_argument("--job", default="")
ap.add_argument("--aux", action="append", default=[])
ap.add_argument("--draft", action="store_true", help="a label missing from the aux prints ??")
args = ap.parse_args()
if args.book == bool(args.chapters):
    raise SystemExit("make_wrappers: give either --book or --chapters N,M")
CHAPTERS = sorted({int(c) for c in re.split(r"[,\s]+", args.chapters) if c}) if args.chapters else None
JOB = args.job or ("de_book" if args.book else "de_ch" + "_".join("%02d" % c for c in CHAPTERS))
os.makedirs(GEN, exist_ok=True)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(name, text):
    with open(os.path.join(GEN, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def once(t, old, new):
    if t.count(old) != 1:
        raise SystemExit("make_wrappers: expected once, found %d: %r" % (t.count(old), old[:70]))
    return t.replace(old, new)


def nocomment(t):
    return re.sub(r"(?<!\\)%.*", "", t)


FALLBACKS = []          # (kind, path) of every English file used in place of a German one
USED = []               # every source file the body inputs (German or English), for labels and figures


def balanced(t):
    """Braces balanced outside comments and escapes, and every \\begin has its \\end."""
    t = re.sub(r"\\[{}%]", "", t)
    t = re.sub(r"%.*", "", t)
    depth = 0
    for c in t:
        depth += {"{": 1, "}": -1}.get(c, 0)
        if depth < 0:
            return False
    return depth == 0 and len(re.findall(r"\\begin\{", t)) == len(re.findall(r"\\end\{", t))


def source(name):
    """\\input path of a source file: German first, English as a fallback."""
    de = os.path.join(HERE, "src", name + ".tex")
    if os.path.exists(de) and args.draft and not balanced(read(de)):
        # a draft of the whole book while translators are still writing: a German file with
        # unbalanced braces (half written) is replaced by the English one, and listed
        print("make_wrappers: draft: src/%s.tex has unbalanced braces; the English file is used" % name)
        FALLBACKS.append(("source", "book/src/%s.tex (German src/%s.tex unbalanced)" % (name, name)))
    elif os.path.exists(de):
        USED.append(de)
        return "src/" + name
    en = os.path.join(BOOK, "src", name + ".tex")
    if not os.path.exists(en):
        raise SystemExit("make_wrappers: neither src/%s.tex nor book/src/%s.tex exists" % (name, name))
    USED.append(en)
    FALLBACKS.append(("source", "book/src/%s.tex" % name))
    return "../../book/src/" + name


def generated(name, english):
    """A generated German file in build/gen (back matter), else the English one."""
    if os.path.exists(os.path.join(GEN, name + ".tex")):
        return "build/gen/" + name
    FALLBACKS.append(("generated", "book/src/%s.tex (German build/gen/%s.tex not written)" % (english, name)))
    return "../../book/src/" + english


def words(v):
    """The English values of a section that are words (alt texts, long descriptions, "seven"):
    they need German overrides from the figure runner."""
    t = read(os.path.join(BOOK, "compute", "out", v + ".tex"))
    return [k for k, val in re.findall(r"\\opchemsetval\{([^}]*)\}\{(.*)\}", t) if re.search(r"[A-Za-z]{3}", val)
            and not re.fullmatch(r"[\d.eE+\-]+", val)]


# ---- chapters --------------------------------------------------------------------------------
def chapter(n):
    t = read(os.path.join(BOOK, "src", "ch%02d.tex" % n))
    out = ["%% Generated by translations/de/tools/make_wrappers.py from book/src/ch%02d.tex; do not edit." % n,
           "% German sources first (src/), the English ones as a fallback (../../book/src/)."]
    for line in t.splitlines():
        if line.lstrip().startswith("%"):
            continue
        m = re.match(r"^\s*\\input\{compute/out/([^}]+)\}\s*$", line)
        if m:
            v = m.group(1)
            out.append("\\input{../../book/compute/out/%s}" % v)
            if os.path.exists(os.path.join(HERE, "build", "compute", "out", v + "_de.tex")):
                out.append("\\input{build/compute/out/%s_de}" % v)
            elif re.match(r"ch\d\d_\d\d$", v) and words(v):
                FALLBACKS.append(("values", "German figure texts and word values of %s "
                                  "(build/compute/out/%s_de.tex not written)" % (v, v)))
            if not os.path.exists(os.path.join(HERE, "build", "compute", "out", v + "_devals.tex")):
                raise SystemExit("make_wrappers: build/compute/out/%s_devals.tex missing: run tools/de_values.py" % v)
            out.append("\\input{build/compute/out/%s_devals}" % v)
            continue
        m = re.match(r"^\s*\\input\{src/([^}]+)\}\s*$", line)
        if m:
            out.append("\\input{%s}" % source(m.group(1)))
            continue
        if "\\input" in line:
            raise SystemExit("make_wrappers: unexpected input in ch%02d.tex: %r" % (n, line))
        out.append(line)
    write("ch%02d.tex" % n, "\n".join(out).rstrip() + "\n")


def solutions(chapters):
    t = read(os.path.join(BOOK, "src", "solutions.tex"))
    out = ["% Generated by translations/de/tools/make_wrappers.py from book/src/solutions.tex; do not edit."]
    keep = False
    for line in t.splitlines():
        if line.lstrip().startswith("%") or not line.strip():
            continue
        if line.startswith("\\opchemchapterstar{Solutions}"):
            out.append(line.replace("{Solutions}", "{%s}" % S.BOOK_WORDS["Solutions"]))
            continue
        m = re.match(r"^\\solutionschapter\{(\d+)\}", line)
        if m:
            keep = chapters is None or int(m.group(1)) in chapters
            if keep:
                out += ["", line]
            continue
        m = re.match(r"^\\input\{src/([^}]+)\}\s*$", line)
        if m:
            if keep:
                out.append("\\input{%s}" % source(m.group(1)))
            continue
        raise SystemExit("make_wrappers: unexpected line in solutions.tex: %r" % line)
    write("solutions_%s.tex" % JOB, "\n".join(out) + "\n")


def german_title(n):
    """The German title of Chapter n from its opener, if translated."""
    p = os.path.join(HERE, "src", "ch%02d_opener.tex" % n)
    if os.path.exists(p):
        m = re.search(r"\\chapteropener\{%d\}\{([^}]*)\}" % n, nocomment(read(p)))
        if m:
            return m.group(1)
    return None


def divider_text(s):
    """The English text of a semester or part page in German (strings_de.BOOK_PARTS)."""
    def chap0(m):
        return "%s 0\\enspace %s" % (S.BOOK_WORDS["Chapter"], german_title(0) or S.CHAPTER0_TITLE)
    s = re.sub(r"Chapter 0\\enspace [A-Za-z ]+", chap0, s)
    for en, de in sorted(S.BOOK_PARTS.items(), key=lambda x: -len(x[0])):
        s = re.sub(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(en), de, s)
    s = re.sub(r"\bPart ([IVX]+)\\enspace", r"%s \1\\enspace" % S.BOOK_WORDS["Part"], s)
    s = re.sub(r"\bChapters (\d+--\d+)", r"%s \1" % S.BOOK_WORDS["Chapters"], s)
    left = re.findall(r"\b(?:Chapters?|Part|%s)\b" % "|".join(map(re.escape, S.BOOK_PARTS)), s)
    if left:
        raise SystemExit("make_wrappers: English left on a divider page: %r in %r" % (left, s))
    return s


def book_body():
    t = read(os.path.join(BOOK, "src", "book_body.tex"))
    out = ["% Generated by translations/de/tools/make_wrappers.py from book/src/book_body.tex; do not edit."]
    lines = [l for l in t.splitlines() if not l.lstrip().startswith("%")]
    body = "\n".join(nocomment(l).rstrip() for l in lines)
    # semester and part pages: whole commands, possibly over several lines
    pat = re.compile(r"\\(semester|opchempart)\{([^{}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", re.S)
    body = pat.sub(lambda m: "\\%s{%s}{%s}" % (m.group(1), divider_text(m.group(2)) if m.group(1) == "opchempart"
                                               else m.group(2), divider_text(m.group(3))), body)
    for line in body.splitlines():
        m = re.match(r"^\s*\\input\{src/([^}]+)\}\s*$", line)
        if not m:
            out.append(line)
            continue
        name = m.group(1)
        if re.match(r"^ch\d\d$", name):
            n = int(name[2:])
            chapter(n)
            out.append("\\input{build/gen/%s}" % name)
        elif name == "frontmatter_constants":
            out.append("\\input{%s}" % generated("frontmatter_constants", "frontmatter_constants"))
            # the table of the English-word subscripts kept in the German edition (stil_de.md §4a)
            if os.path.exists(os.path.join(GEN, "frontmatter_subscripts.tex")):
                out.append("\\input{build/gen/frontmatter_subscripts}")
            else:
                FALLBACKS.append(("generated", "build/gen/frontmatter_subscripts.tex not written (page left out)"))
        elif name in ("data", "credits"):
            out.append("\\input{%s}" % generated(name, name))
        elif name == "solutions":
            solutions(None)
            out.append("\\input{build/gen/solutions_%s}" % JOB)
        else:
            out.append("\\input{%s}" % source(name))
    return "\n".join(out).rstrip() + "\n"


def chapters_body(chapters):
    out = ["%% Generated by translations/de/tools/make_wrappers.py: German chapter build, Chapters %s."
           % ", ".join(map(str, chapters)),
           "\\input{build/gen/extlabels_%s}" % JOB, "\\mainmatter"]
    for n in chapters:
        if not os.path.exists(os.path.join(BOOK, "src", "ch%02d.tex" % n)):
            raise SystemExit("make_wrappers: book/src/ch%02d.tex does not exist" % n)
        chapter(n)
        out.append("\\input{build/gen/ch%02d}" % n)
    solutions(chapters)
    out += ["", "\\backmatter", "\\input{build/gen/solutions_%s}" % JOB, "\\printindex"]
    return "\n".join(out) + "\n"


body = book_body() if args.book else chapters_body(CHAPTERS)
write("body_%s.tex" % JOB, body)

# ---- labels of the rest of the book (chapter builds) -----------------------------------------
DEF = re.compile(r"\\(?:label|practiceitem|challengeitem)\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref)\*?\{([^}]+)\}")
own, refs = set(), set()
for p in USED:
    t = nocomment(read(p))
    own |= set(DEF.findall(t))
    refs |= set(REF.findall(t))
ext_lines = ["% Generated by translations/de/tools/make_wrappers.py; do not edit."]
missing = []
if not args.book:
    # the snapshot of the last complete English aux (tools/aux_snapshot.py refreshes it when
    # book/book_print.aux is complete and quiet), never the aux an English build is rewriting
    import subprocess
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "tools", "aux_snapshot.py")], check=False)
    snap = os.path.join(HERE, "build", "english_aux", "book_print.aux")
    if not os.path.exists(snap) and not args.draft:
        raise SystemExit("make_wrappers: no snapshot of a complete English aux yet (build/english_aux/); "
                         "run python -I tools/aux_snapshot.py --wait, or pass --aux FILE or --draft")
    auxes = ([snap] if os.path.exists(snap) else []) + [os.path.abspath(a) for a in args.aux]
    num = {}
    NEW = re.compile(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", re.M)
    for a in auxes:              # later files fill in what the book's aux lacks; the book's wins
        if os.path.exists(a):
            for k, v in NEW.findall(read(a)):
                if a == snap or k not in num:
                    num[k] = v
    ext_lines.append("%% From %s" % " + ".join(os.path.relpath(a, ROOT).replace(os.sep, "/") for a in auxes
                                              if os.path.exists(a)))
    for lab in sorted(refs - own):
        if lab not in num:
            missing.append(lab)
            ext_lines.append("\\opchemextlabel{%s}{??}" % lab)
            continue
        v = num[lab]
        if lab.startswith("prc-"):
            v = re.sub(r"^P(?=\d)", "Ü", v)
        elif lab.startswith("chl-"):
            v = re.sub(r"^C(?=\d)", "V", v)
        ext_lines.append("\\opchemextlabel{%s}{%s}" % (lab, v))
write("extlabels_%s.tex" % JOB, "\n".join(ext_lines) + "\n")
if missing and not args.draft:
    raise SystemExit("make_wrappers: %d label(s) not in the English aux (stale or running English build? "
                     "pass --aux or --draft): %s" % (len(missing), ", ".join(missing[:12])))

# ---- figures not yet German ------------------------------------------------------------------
FIG = re.compile(r"\\figimage(?:wide)?\{([^}]+)\}")
figs = []
for p in USED:
    for name in FIG.findall(nocomment(read(p))):
        if not os.path.exists(os.path.join(HERE, "build", "figures", name + ".pdf")):
            FALLBACKS.append(("figure", "book/figures/%s.pdf/.svg" % name))
        figs.append(name)

# ---- wrappers --------------------------------------------------------------------------------
macros = ["macros/common"] + sorted("macros/" + f[:-4] for f in os.listdir(os.path.join(HERE, "macros"))
                                    if f.endswith(".tex") and f != "common.tex")
MACROS = "\n".join("\\input{%s}" % m for m in macros)
# index forms of inflected \term entries (tools/index_forms.py; opchem-de.sty, opchem-html-de.tex)
import subprocess  # noqa: E402
subprocess.run([sys.executable, "-I", os.path.join(HERE, "tools", "index_forms.py")], check=True)
MACROS += "\n\\input{build/gen/indexforms}"
if args.book:
    title = S.BOOK_WORDS["Title"]
else:
    title = "%s, %s %s" % (S.BOOK_WORDS["Title"].split(":")[0],
                           S.BOOK_WORDS["Chapter" if len(CHAPTERS) == 1 else "Chapters"],
                           ", ".join(map(str, CHAPTERS)))
gen_note = "%% Generated by translations/de/tools/make_wrappers.py from book/%s; do not edit.\n"

t = read(os.path.join(BOOK, "book_print.tex"))
t = re.sub(r"lang\s*=\s*en-US", "lang        = de-DE", t, count=1)
# babel-metadata=tagging: \foreignlanguage (\engl, opchem-de.sty) opens a tagged Span with /Lang en-US
# (babel's tagbabel.def; WCAG 3.1.2, checks/lang_parts.md)
t = once(t, "\\usepackage{opchem-print}",
         "\\PassOptionsToPackage{ngerman,main=ngerman,babel-metadata=tagging}{babel}\n\\usepackage{opchem-print}\n"
         "\\usepackage{opchem-de}\n" + MACROS)
# double braces: pdfmanagement reads pdftitle as a comma list, so one pair splits the XMP title (2026-11-26)
t, k = re.subn(r"\\hypersetup\{pdftitle=\{\{[^}]*\}\}\}", lambda m: "\\hypersetup{pdftitle={{%s}}}" % title, t, count=1)
assert k == 1, "pdftitle"
t = once(t, "\\toprule Quantity & Value & Source & Used in\\\\\\midrule",
         "\\toprule %s\\\\\\midrule" % " & ".join(S.BOOK_WORDS[w] for w in ("Quantity", "Value", "Source", "Used in")))
pre, rest = t.split("\\begin{document}", 1)
if args.book:
    rest = once(rest, "\\input{src/book_body}", "\\input{build/gen/body_%s}" % JOB)
    if os.path.exists(os.path.join(HERE, "cover", "cover_de.pdf")):
        rest = once(rest, "{cover/cover_final.pdf}", "{cover/cover_de.pdf}")
    else:
        FALLBACKS.append(("cover", "book/cover/cover_final.pdf (translations/de/cover/cover_de.pdf missing)"))
    rest = once(rest, "\\renewcommand{\\thepage}{Cover}", "\\renewcommand{\\thepage}{%s}" % S.BOOK_WORDS["Cover"])
    rest = once(rest, "\\renewcommand{\\thepage}{Cover verso}",
                "\\renewcommand{\\thepage}{%s}" % S.BOOK_WORDS["Cover verso"])
    t = pre + "\\begin{document}" + rest
else:
    assert "\\input{src/book_body}" in rest
    t = pre + "\\begin{document}\n\\input{build/gen/body_%s}\n\\end{document}\n" % JOB
write(JOB + "_print.tex", gen_note % "book_print.tex" + t)

h = read(os.path.join(BOOK, "book_html.tex"))
h = once(h, "\\title{Physical Chemistry: A living, adaptable textbook}", "\\title{%s}" % title)
h = once(h, "\\begin{document}", "\\input{opchem-html-de}\n" + MACROS + "\n\\begin{document}")
h = once(h, "\\input{src/book_body}", "\\input{build/gen/body_%s}" % JOB)
write(JOB + "_html.tex", gen_note % "book_html.tex" + h)

# ---- report ----------------------------------------------------------------------------------
seen, lines = set(), []
for kind, path in FALLBACKS:
    if (kind, path) not in seen:
        seen.add((kind, path))
        lines.append("%-9s %s" % (kind, path))
write("fallbacks_%s.txt" % JOB, "\n".join(lines) + ("\n" if lines else ""))
print("make_wrappers: %s (%s): %d source files, %d figures, %d outside labels%s, %d English fallbacks"
      % (JOB, "book" if args.book else "Chapters " + ", ".join(map(str, CHAPTERS)), len(USED), len(figs),
         len(ext_lines) - 2 if not args.book else 0, " (%d missing: ??)" % len(missing) if missing else "",
         len(lines)))
counts = {}
for kind, _ in seen:
    counts[kind] = counts.get(kind, 0) + 1
if counts:
    print("  fallbacks by kind: " + ", ".join("%s %d" % kv for kv in sorted(counts.items())) +
          "; list: build/gen/fallbacks_%s.txt" % JOB)
