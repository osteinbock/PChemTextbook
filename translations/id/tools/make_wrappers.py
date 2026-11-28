"""Write the Indonesian build files from the English ones (translations/id/<build>/gen/).

Usage (run from translations/id; build_id.ps1 does):
  python -I tools/make_wrappers.py --sections 10.4,14.1,25.1 [--job NAME] [--aux FILE ...] [--draft]
  python -I tools/make_wrappers.py --chapters 10[,14] [--job NAME] [--aux FILE ...] [--draft]
  python -I tools/make_wrappers.py --pilot --sections 10.4 [--job NAME]      (the Indonesian pilot)
book/ is read, never written. <build> is build_comma/ or build_point/ (strings_id.BUILD_DIR, from
OPCHEM_ID_MARKER). Copied from the Spanish tools/make_wrappers.py (2026-11-23, itself adapted from the
German one) by ID-P, 2026-11-26. --pilot: the cover, the whole front matter (title, small print,
authors, preface, note to instructors, contents, constants page), then the chapters of --sections
with only those sections, their solutions and the index; no semester or part pages, no data
collections, no image credits. --book as in Spanish (not tested for Indonesian yet).
Words the decider has not chosen (strings_id.pending()) print in English and are listed as
fallbacks of kind "string".

Written to <build>/gen/ (generated; translators write src/, never these):
- <job>_print.tex, <job>_html.tex: the wrappers, from book/book_print.tex and book/book_html.tex.
  Their preambles are kept, so every fix of the English edition reaches the Indonesian one; only what
  the language needs is changed, each change checked to apply once: PDF language (strings_id.LANG_PDF),
  babel options (strings_id.BABEL_OPTIONS), the words file, opchem-id.sty after opchem-print (print),
  the overlay opchem-html-id.tex (HTML), the Indonesian macros (macros/common.tex, then macros/chNN.tex),
  the figure search path (Indonesian figures first), the PDF title, the body.
- <job>_words.tex: the Indonesian names and settings (strings_id.tex_words()).
- body_<job>.tex: for each chapter of the build, the English values of every section of the chapter
  (book/compute/out/chNN_SS.tex), then the Indonesian overrides of the figure runner
  (<build>/compute/out/chNN_SS_id.tex) and the Indonesian number forms (chNN_SS_idvals.tex); the chapter
  opener; the sections built, each after the counter settings that make its numbers those of the
  English book; the chapter summary; the practice items of those sections. Then the solutions of
  those sections and the index. Search order of every source: the Indonesian file
  (src/<name>.tex) first, then the English one (../../book/src/<name>.tex) as a fallback.
- extlabels_<job>.tex: the numbers of every label the build references but does not define, from
  the snapshot of the last complete English aux (english_aux/, tools/aux_snapshot.py; plus
  --aux files); \\ref prints them as plain numbers.
- labels_<job>.json: the English number of every label the build defines (the gate compares them
  with the Indonesian aux: every equation, figure, example and item keeps its English number).
- fallbacks_<job>.txt: every English file the build uses in place of an Indonesian one (sources,
  figures not in <build>/figures, sections whose figure texts and word values are still English,
  words of strings_id.py not chosen yet, the English constants page, the English cover).
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # translations/id
ROOT = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(ROOT, "book")
sys.path.insert(0, HERE)
import strings_id as S  # noqa: E402

B = S.BUILD_DIR                                   # "build" or "build_comma"
GEN = os.path.join(HERE, B, "gen")

ap = argparse.ArgumentParser()
ap.add_argument("--sections", default="")
ap.add_argument("--chapters", default="")
ap.add_argument("--book", action="store_true",
                help="the whole book (front matter, semester and part pages, back matter); with --sections "
                     "or --chapters, the book frame around those only (a test of the book build)")
ap.add_argument("--job", default="")
ap.add_argument("--aux", action="append", default=[])
ap.add_argument("--draft", action="store_true", help="a label missing from the aux prints ??")
ap.add_argument("--pilot", action="store_true", help="cover, front matter and the --sections only")
args = ap.parse_args()
if args.sections and args.chapters:
    raise SystemExit("make_wrappers: give --sections or --chapters, not both")
if args.pilot:
    if not args.sections:
        raise SystemExit("make_wrappers: --pilot needs --sections")
    args.book = True
if not args.book and not (args.sections or args.chapters):
    raise SystemExit("make_wrappers: give either --sections 10.4,14.1, --chapters 10,14 or --book")
if args.book and not (args.sections or args.chapters):
    args.chapters = ",".join(str(int(m)) for m in re.findall(
        r"^\s*\\input\{src/ch(\d\d)\}", open(os.path.join(BOOK, "src", "book_body.tex"), encoding="utf-8").read(), re.M))


def chapter_sections(n):
    p = os.path.join(BOOK, "src", "ch%02d.tex" % n)
    if not os.path.exists(p):
        raise SystemExit("make_wrappers: book/src/ch%02d.tex does not exist" % n)
    return [int(s) for s in re.findall(r"^\s*\\input\{src/ch%02d_(\d\d)\}" % n, open(p, encoding="utf-8").read(), re.M)]


SECTIONS = {}                                       # chapter -> sorted section numbers
if args.sections:
    for s in re.split(r"[,\s]+", args.sections):
        if not s:
            continue
        m = re.fullmatch(r"(\d+)\.(\d+)", s)
        if not m:
            raise SystemExit("make_wrappers: a section is written N.S (10.4), not %r" % s)
        c, k = int(m.group(1)), int(m.group(2))
        if k not in chapter_sections(c):
            raise SystemExit("make_wrappers: Section %d.%d is not in book/src/ch%02d.tex" % (c, k, c))
        SECTIONS.setdefault(c, set()).add(k)
else:
    for c in re.split(r"[,\s]+", args.chapters):
        if c:
            SECTIONS[int(c)] = set(chapter_sections(int(c)))
CHAPTERS = sorted(SECTIONS)
SECS = ["ch%02d_%02d" % (c, k) for c in CHAPTERS for k in sorted(SECTIONS[c])]
FULL = args.book and CHAPTERS == sorted(int(m) for m in re.findall(
    r"^\s*\\input\{src/ch(\d\d)\}", open(os.path.join(BOOK, "src", "book_body.tex"), encoding="utf-8").read(), re.M)) \
    and not args.sections
if args.pilot:
    default_job = "id_pilot"
elif args.book and FULL:
    default_job = "id_book"
elif args.book:
    default_job = "id_book_" + ("_".join(s[2:] for s in SECS) if args.sections
                                else "ch" + "_".join("%02d" % c for c in CHAPTERS))
elif args.sections:
    default_job = "id_" + "_".join(s[2:] for s in SECS)
else:
    default_job = "id_ch" + "_".join("%02d" % c for c in CHAPTERS)
JOB = args.job or (default_job + S.JOB_SUFFIX)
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


FALLBACKS = []          # (kind, path) of every English file used in place of an Indonesian one
USED = []               # every source file the body inputs (Indonesian or English)
COUNTERS = {}           # source path -> [(counter, start)]


def balanced(t):
    t = re.sub(r"\\[{}%]", "", t)
    t = re.sub(r"%.*", "", t)
    depth = 0
    for c in t:
        depth += {"{": 1, "}": -1}.get(c, 0)
        if depth < 0:
            return False
    return depth == 0 and len(re.findall(r"\\begin\{", t)) == len(re.findall(r"\\end\{", t))


def source(name):
    """(\\input path, real path) of a source file: Indonesian first, English as a fallback."""
    es = os.path.join(HERE, "src", name + ".tex")
    if os.path.exists(es) and args.draft and not balanced(read(es)):
        print("make_wrappers: draft: src/%s.tex has unbalanced braces; the English file is used" % name)
        FALLBACKS.append(("source", "book/src/%s.tex (Indonesian src/%s.tex unbalanced)" % (name, name)))
    elif os.path.exists(es):
        USED.append(es)
        return "src/" + name, es
    en = os.path.join(BOOK, "src", name + ".tex")
    if not os.path.exists(en):
        raise SystemExit("make_wrappers: neither src/%s.tex nor book/src/%s.tex exists" % (name, name))
    USED.append(en)
    FALLBACKS.append(("source", "book/src/%s.tex" % name))
    return "../../book/src/" + name, en


def words(v):
    """The English values of a section that are words (alt texts, long descriptions, "seven")."""
    t = read(os.path.join(BOOK, "compute", "out", v + ".tex"))
    return [k for k, val in re.findall(r"\\opchemsetval\{([^}]*)\}\{(.*)\}", t) if re.search(r"[A-Za-z]{3}", val)
            and not re.fullmatch(r"[\d.eE+\-]+", val)]


# ---- English label numbers (snapshot of the last complete English aux) --------------------------
subprocess.run([sys.executable, "-I", os.path.join(HERE, "tools", "aux_snapshot.py")], check=False)
SNAP = os.path.join(HERE, "english_aux", "book_print.aux")   # one snapshot for both markers
if not os.path.exists(SNAP) and not args.draft and not args.aux:
    raise SystemExit("make_wrappers: no snapshot of a complete English aux yet (english_aux/); "
                     "run python -I tools/aux_snapshot.py --wait, or pass --aux FILE or --draft")
AUXES = ([SNAP] if os.path.exists(SNAP) else []) + [os.path.abspath(a) for a in args.aux]
NUM = {}
NEWLABEL = re.compile(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", re.M)
for a in AUXES:              # later files fill in what the snapshot lacks; the snapshot wins
    if os.path.exists(a):
        for k, v in NEWLABEL.findall(read(a)):
            if a == SNAP or k not in NUM:
                NUM[k] = v

DEF = re.compile(r"\\(?:label|practiceitem|challengeitem)\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref)\*?\{([^}]+)\}")
# label prefix -> counter (book/src label conventions)
PREFIX = (("eq-", "equation"), ("fig-", "figure"), ("tab-", "table"), ("ex-", "example"),
          ("der-", "derivation"), ("prc-", "practiceitem"), ("chl-", "challengeitem"), ("sec-", "section"))


def counter_lines(path):
    """\\setcounter lines that start each counter of a source file one below the smallest number
    the English book gives its labels, so that Eq. 10.18, Figure 10.7, P10.23 keep their numbers."""
    best = {}
    for lab in DEF.findall(nocomment(read(path))):
        for pre, ctr in PREFIX:
            if lab.startswith(pre) and lab in NUM:
                m = re.match(r"[A-Z]?(\d+)\.(\d+)$", NUM[lab])
                if m:
                    n = int(m.group(2))
                    best[ctr] = min(best.get(ctr, n), n)
    return ["\\setcounter{%s}{%d}" % (c, n - 1) for c, n in sorted(best.items())]


def values(v):
    out = ["\\input{../../book/compute/out/%s}" % v]
    if os.path.exists(os.path.join(HERE, B, "compute", "out", v + "_id.tex")):
        out.append("\\input{%s/compute/out/%s_id}" % (B, v))
    elif v in SECS and words(v):
        FALLBACKS.append(("values", "Indonesian figure texts and word values of %s "
                          "(%s/compute/out/%s_id.tex not written: strings/%s.py)" % (v, B, v, v)))
    if not os.path.exists(os.path.join(HERE, B, "compute", "out", v + "_idvals.tex")):
        raise SystemExit("make_wrappers: %s/compute/out/%s_idvals.tex missing: run tools/id_values.py" % (B, v))
    out.append("\\input{%s/compute/out/%s_idvals}" % (B, v))
    return out


def chapter(n):
    """The body lines of Chapter n with only the sections of the build."""
    t = read(os.path.join(BOOK, "src", "ch%02d.tex" % n))
    keep = SECTIONS[n]
    out = ["%% Chapter %d: Sections %s" % (n, ", ".join("%d.%d" % (n, k) for k in sorted(keep)))]
    for line in t.splitlines():
        if line.lstrip().startswith("%") or not line.strip():
            continue
        m = re.match(r"^\s*\\input\{compute/out/([^}]+)\}\s*$", line)
        if m:
            out += values(m.group(1))
            continue
        m = re.match(r"^\s*\\input\{src/([^}]+)\}\s*$", line)
        if m:
            name = m.group(1)
            sm = re.match(r"ch\d\d_(\d\d)(?:_practice)?$", name)
            if sm and int(sm.group(1)) not in keep:
                continue
            path, real = source(name)
            if sm:
                out += counter_lines(real)
            out.append("\\input{%s}" % path)
            continue
        if "\\input" in line:
            raise SystemExit("make_wrappers: unexpected input in ch%02d.tex: %r" % (n, line))
        out.append(line)
    return out


def solutions():
    t = read(os.path.join(BOOK, "src", "solutions.tex"))
    out = []
    keep = False
    for line in t.splitlines():
        if line.lstrip().startswith("%") or not line.strip():
            continue
        if line.startswith("\\opchemchapterstar{Solutions}"):
            out.append(line.replace("{Solutions}", "{%s}" % S.name("Solutions")))
            continue
        m = re.match(r"^\\solutionschapter\{(\d+)\}", line)
        if m:
            keep = int(m.group(1)) in SECTIONS
            if keep:
                out.append(line)
            continue
        m = re.match(r"^\\input\{src/(ch(\d\d)_(\d\d)_solutions)\}\s*$", line)
        if m:
            if keep and int(m.group(3)) in SECTIONS[int(m.group(2))]:
                out.append("\\input{%s}" % source(m.group(1))[0])
            continue
        raise SystemExit("make_wrappers: unexpected line in solutions.tex: %r" % line)
    return out


GENERATED = []          # generated back-matter files the body inputs (for labels and references)


def generated(name, english):
    """\\input path of a generated Indonesian page in <build>/gen (frontmatter/make_front_id.py), else
    the English one, listed as a fallback."""
    p = os.path.join(GEN, name + ".tex")
    if os.path.exists(p):
        GENERATED.append(p)
        return "%s/gen/%s" % (B, name)
    FALLBACKS.append(("generated", "book/src/%s.tex (Indonesian %s/gen/%s.tex not written: frontmatter/make_front_id.py)"
                      % (english, B, name)))
    USED.append(os.path.join(BOOK, "src", english + ".tex"))
    return "../../book/src/" + english


def own_title(n):
    """The Indonesian title of Chapter n from its opener, if translated."""
    p = os.path.join(HERE, "src", "ch%02d_opener.tex" % n)
    if os.path.exists(p):
        m = re.search(r"\\chapteropener\{%d\}\{([^}]*)\}" % n, nocomment(read(p)))
        if m:
            return m.group(1)
    return None


def divider_text(s):
    """The English text of a semester or part page in Indonesian (strings_id.BOOK_PARTS)."""
    s = re.sub(r"Chapter 0\\enspace [A-Za-z ]+",
               lambda m: "%s 0\\enspace %s" % (S.name("Chapter"), own_title(0) or S.CHAPTER0_TITLE or "Foundations"), s)
    for en, idn in sorted(S.BOOK_PARTS.items(), key=lambda x: -len(x[0])):
        s = re.sub(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(en), idn or en, s)
    s = re.sub(r"\bPart ([IVX]+)\\enspace", r"%s \1\\enspace" % S.name("Part"), s)
    s = re.sub(r"\bChapters (\d+--\d+)", r"%s \1" % S.name("Chapters"), s)
    left = re.findall(r"\b(?:Chapters?|Part|%s)\b" % "|".join(re.escape(k) for k, v in S.BOOK_PARTS.items() if v), s)
    if left and all(S.BOOK_PARTS.values()) and S.NAMES["Chapters"]:
        raise SystemExit("make_wrappers: English left on a divider page: %r in %r" % (left, s))
    return s


def book_body():
    """book/src/book_body.tex with Indonesian front matter, semester and part pages and back matter.
    With --sections or --chapters, only those chapters, and only the semester and part pages that
    have one of them (a test of the book build). With --pilot: front matter, those sections, their
    solutions and the index only."""
    t = read(os.path.join(BOOK, "src", "book_body.tex"))
    lines = [l for l in t.splitlines() if not l.lstrip().startswith("%")]
    body = "\n".join(nocomment(l).rstrip() for l in lines)
    pat = re.compile(r"\\(semester|opchempart)\{([^{}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", re.S)
    body = pat.sub(lambda m: ("\\%s{%s}{%s}" % (m.group(1), divider_text(m.group(2)) if m.group(1) == "opchempart"
                                                else m.group(2), divider_text(m.group(3)))).replace("\n", " "), body)
    out = ["%% Generated by translations/id/tools/make_wrappers.py from book/src/book_body.tex (%s); do not edit."
           % JOB, "\\input{%s/gen/extlabels_%s}" % (B, JOB)]
    pending = {"semester": None, "opchempart": None}
    nparts = 0
    for line in body.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^\s*\\(semester|opchempart)\{", line)
        if m and args.pilot:
            continue                    # the pilot has no semester or part pages
        if m:
            pending[m.group(1)] = line
            if m.group(1) == "opchempart":
                # the English part number also when earlier parts are left out (a test of the book frame)
                nparts += 1
                pending["opchempart"] = "\\setcounter{part}{%d}%s" % (nparts - 1, line)
            if m.group(1) == "semester":
                pending["opchempart"] = None
            continue
        m = re.match(r"^\s*\\input\{src/([^}]+)\}\s*$", line)
        if not m:
            out.append(line)
            continue
        name = m.group(1)
        if re.fullmatch(r"ch\d\d", name):
            n = int(name[2:])
            if n not in SECTIONS:
                continue
            for k in ("semester", "opchempart"):
                if pending[k]:
                    out.append(pending[k])
                    pending[k] = None
            out += [""] + chapter(n)
        elif name == "frontmatter_constants":
            # the constants page, from frontmatter/make_front_id.py (no page of English subscripts yet:
            # whether the Indonesian edition keeps English subscripts is the decider's question)
            out.append("\\input{%s}" % generated("frontmatter_constants", "frontmatter_constants"))
        elif name in ("data", "credits"):
            if args.pilot:
                continue                # not in the pilot
            out.append("\\input{%s}" % generated(name, name))
        elif name == "solutions":
            out += solutions()
        elif name == "frontmatter_copyright":
            out.append("\\input{%s}" % copyright_page())
        else:
            path, real = source(name)
            out.append("\\input{%s}" % path)
            if name == "frontmatter_title" and not os.path.exists(os.path.join(HERE, "src", "frontmatter_version.tex")):
                # frontmatter_title inputs src/frontmatter_version (TeX finds the English one)
                FALLBACKS.append(("source", "book/src/frontmatter_version.tex"))
    for i, l in enumerate(out):
        if l.strip() == "\\printindex":
            out.insert(i, "\\input{%s/gen/index_see_%s}" % (B, JOB))   # "see" entries (tools/index_forms.py)
            break
    return out


PILOT_NOTE = re.compile(r"\\opchemidpilotnote\b")


def copyright_page():
    """The small-print page (frontmatter_copyright) with the PILOT sentence and watermark,
    \\opchemidpilotnote (opchem-id.sty), exactly once. The Indonesian file must carry it (the
    translator writes it where the page says who translated the book); while the English page is the
    fallback, a copy with the note after the suggested citation is written to <build>/gen/."""
    path, real = source("frontmatter_copyright")
    t = read(real)
    if real.startswith(os.path.join(HERE, "src")):
        n = len(PILOT_NOTE.findall(nocomment(t)))
        if n != 1:
            raise SystemExit("make_wrappers: src/frontmatter_copyright.tex must hold \\opchemidpilotnote "
                             "exactly once (found %d): the PILOT sentence and watermark" % n)
        return path
    anchor = "\\opchemdoiurl{\\opchemdoiversion}.\n"
    if t.count(anchor) < 1:
        raise SystemExit("make_wrappers: the English small-print page has no suggested citation to put the "
                         "pilot note after (book/src/frontmatter_copyright.tex changed?)")
    i = t.index(anchor) + len(anchor)
    t = ("%% Generated by translations/id/tools/make_wrappers.py: book/src/frontmatter_copyright.tex (English "
         "fallback) with the PILOT note; do not edit.\n" + t[:i] + "\n\\opchemidpilotnote\n" + t[i:])
    write("frontmatter_copyright_en.tex", t)
    GENERATED.append(os.path.join(GEN, "frontmatter_copyright_en.tex"))
    return "%s/gen/frontmatter_copyright_en" % B


if args.book:
    body = book_body()
else:
    body = ["%% Generated by translations/id/tools/make_wrappers.py (%s); do not edit." % JOB,
            "\\input{%s/gen/extlabels_%s}" % (B, JOB), "\\mainmatter"]
    for n in CHAPTERS:
        body += [""] + chapter(n)
    body += ["", "\\backmatter"] + solutions() + ["\\input{%s/gen/index_see_%s}" % (B, JOB), "\\printindex"]
write("body_%s.tex" % JOB, "\n".join(body) + "\n")

# ---- labels of the rest of the book, and the English numbers of the build's own labels -----------
own, refs = set(), set()
for p in USED + GENERATED:
    t = nocomment(read(p))
    own |= set(DEF.findall(t))
    refs |= set(REF.findall(t))
ext_lines = ["% Generated by translations/id/tools/make_wrappers.py; do not edit.",
             "%% From %s" % " + ".join(os.path.relpath(a, ROOT).replace(os.sep, "/") for a in AUXES
                                       if os.path.exists(a))]
missing = []


def own_number(lab, v):
    if lab.startswith("prc-"):
        return re.sub(r"^P(?=\d)", S.practice_letter(), v)
    if lab.startswith("chl-"):
        return re.sub(r"^C(?=\d)", S.challenge_letter(), v)
    return v


for lab in sorted(refs - own):
    if lab not in NUM:
        missing.append(lab)
        ext_lines.append("\\opchemextlabel{%s}{??}" % lab)
        continue
    ext_lines.append("\\opchemextlabel{%s}{%s}" % (lab, own_number(lab, NUM[lab])))
    if args.book and FULL:
        # the whole book defines every label it references: one it does not define (a label a
        # translator dropped) would print the English number without a link
        FALLBACKS.append(("label", "%s referenced but not defined in the Indonesian book (English number %s printed)"
                          % (lab, NUM[lab])))
write("extlabels_%s.tex" % JOB, "\n".join(ext_lines) + "\n")
with open(os.path.join(GEN, "labels_%s.json" % JOB), "w", encoding="utf-8") as f:
    json.dump({lab: own_number(lab, NUM[lab]) for lab in sorted(own) if lab in NUM}, f, indent=0,
              ensure_ascii=False)
if missing and not args.draft:
    raise SystemExit("make_wrappers: %d label(s) not in the English aux (stale or running English build? "
                     "pass --aux or --draft): %s" % (len(missing), ", ".join(missing[:12])))

# ---- figures not yet Indonesian ------------------------------------------------------------------
FIG = re.compile(r"\\figimage(?:wide)?\{([^}]+)\}")
figs = []
for p in USED:
    for name in FIG.findall(nocomment(read(p))):
        if not os.path.exists(os.path.join(HERE, B, "figures", name + ".pdf")):
            FALLBACKS.append(("figure", "book/figures/%s.pdf/.svg" % name))
        figs.append(name)

# ---- wrappers ------------------------------------------------------------------------------------
write("%s_words.tex" % JOB, S.tex_words())
# the makeindex style with the index headings of strings_id (tools/index_id.ist is the template)
ist = read(os.path.join(HERE, "tools", "index_id.ist"))
write("index_id.ist", ist.replace("@SYM@", S.index_symbols()).replace("@NUM@", S.index_numbers()))
macros = ["macros/common"] + sorted("macros/" + f[:-4] for f in os.listdir(os.path.join(HERE, "macros"))
                                    if f.endswith(".tex") and f != "common.tex")
# index forms of \term entries and the "see" entries (tools/index_forms.py; for Indonesian an empty
# stub until a term base exists; read by both overlays through \opchemindexform, and by the body
# before \printindex)
with open(os.path.join(GEN, "used_%s.txt" % JOB), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(p for p in USED if p.startswith(os.path.join(HERE, "src"))) + "\n")
subprocess.run([sys.executable, "-I", os.path.join(HERE, "tools", "index_forms.py"), "--job", JOB,
                "--used", os.path.join(GEN, "used_%s.txt" % JOB)], check=True)
MACROS = "\n".join("\\input{%s}" % m for m in macros) + "\n\\input{%s/gen/indexforms}" % B
WORDS = "\\input{%s/gen/%s_words}" % (B, JOB)
GRAPHICS = "\\graphicspath{{%s/figures/}{../../book/figures/}{../../book/figures/thirdparty/}}" % B
def W(en):
    return S.word(S.BUILD_TITLE_WORDS, en)


if args.book and FULL:
    title = S.book_title()
elif args.sections:
    secs = ["%d.%d" % (c, k) for c in CHAPTERS for k in sorted(SECTIONS[c])]
    title = "%s, %s %s" % (S.title(), W("section" if len(secs) == 1 else "sections"), ", ".join(secs))
    if args.pilot:
        title += " (%s)" % W("pilot")
else:
    title = "%s, %s %s" % (S.title(), W("chapter" if len(CHAPTERS) == 1 else "chapters"),
                           ", ".join(map(str, CHAPTERS)))
gen_note = "%% Generated by translations/id/tools/make_wrappers.py from book/%s; do not edit.\n"

t = read(os.path.join(BOOK, "book_print.tex"))
t, k = re.subn(r"lang\s*=\s*en-US", "lang        = %s" % S.LANG_PDF, t, count=1)
assert k == 1, "lang"
t = once(t, "\\usepackage{opchem-print}",
         "\\PassOptionsToPackage{%s}{babel}\n\\usepackage{opchem-print}\n%s\n\\usepackage{opchem-id}\n%s\n%s"
         % (S.BABEL_OPTIONS, WORDS, GRAPHICS, MACROS))
# the title in its own braces: pdfmanagement reads pdftitle as a comma list (one XMP dc:title entry per
# item), so "Kimia Fisik, Subbab 10.4 (uji coba)" became two entries (build_check B5, ID-F 2026-11-26)
t, k = re.subn(r"\\hypersetup\{pdftitle=\{\{[^}]*\}\}\}", lambda m: "\\hypersetup{pdftitle={{%s}}}" % title, t, count=1)  # the English template has double braces too (2026-11-26)
assert k == 1, "pdftitle"
t = once(t, "\\toprule Quantity & Value & Source & Used in\\\\\\midrule",
         "\\toprule %s\\\\\\midrule" % " & ".join(S.word(S.DATACARD, w) for w in ("Quantity", "Value", "Source", "Used in")))
# constants page: the English groups the decimals in threes (9.192 631 770); style_id.md R16 groups
# the integer part only (0,0080; 12 400,5), so the table gets group-digits=integer (ID-W, 2026-11-26)
t = once(t, "group-digits=decimal", "group-digits=integer")
pre, rest = t.split("\\begin{document}", 1)
if args.book:
    # the English document body: cover as the first page, its verso, then the book body
    rest = once(rest, "\\input{src/book_body}", "\\input{%s/gen/body_%s}" % (B, JOB))
    if os.path.exists(os.path.join(HERE, "cover", "cover_id.pdf")):
        rest = once(rest, "{cover/cover_final.pdf}", "{cover/cover_id.pdf}")
    else:
        FALLBACKS.append(("cover", "book/cover/cover_final.pdf (translations/id/cover/cover_id.pdf missing: "
                                   "cover/make_cover_id.py)"))
    rest = once(rest, "\\renewcommand{\\thepage}{Cover}", "\\renewcommand{\\thepage}{%s}" % S.word(S.COVER_WORDS, "Cover"))
    rest = once(rest, "\\renewcommand{\\thepage}{Cover verso}",
                "\\renewcommand{\\thepage}{%s}" % S.word(S.COVER_WORDS, "Cover verso"))
    t = pre + "\\begin{document}" + rest
else:
    assert "\\input{src/book_body}" in rest
    t = pre + "\\begin{document}\n\\input{%s/gen/body_%s}\n\\end{document}\n" % (B, JOB)
write(JOB + "_print.tex", gen_note % "book_print.tex" + t)

h = read(os.path.join(BOOK, "book_html.tex"))
h = once(h, "\\title{Physical Chemistry: A living, adaptable textbook}", "\\title{%s}" % title)
h = once(h, "\\begin{document}", "%s\n\\input{opchem-html-id}\n%s\n%s\n\\begin{document}" % (WORDS, GRAPHICS, MACROS))
h = once(h, "\\input{src/book_body}", "\\input{%s/gen/body_%s}" % (B, JOB))
h = once(h, "group-digits=decimal", "group-digits=integer")     # constants page, R16 (as print)
write(JOB + "_html.tex", gen_note % "book_html.tex" + h)

# ---- words of strings_id.py the decider has not chosen yet (printed in English) -------------------
for tab, en in S.pending():
    FALLBACKS.append(("string", "strings_id.%s: %s (TODO decider; the English is printed)" % (tab, en)))
# ---- report --------------------------------------------------------------------------------------
seen, lines = set(), []
for kind, path in FALLBACKS:
    if (kind, path) not in seen:
        seen.add((kind, path))
        lines.append("%-9s %s" % (kind, path))
write("fallbacks_%s.txt" % JOB, "\n".join(lines) + ("\n" if lines else ""))
print("make_wrappers: %s (%s; decimal marker %r): %d source files, %d figures, %d outside labels%s, "
      "%d English fallbacks" % (JOB, ", ".join(SECS), S.DECIMAL, len(USED), len(figs), len(ext_lines) - 2,
                                " (%d missing: ??)" % len(missing) if missing else "", len(lines)))
