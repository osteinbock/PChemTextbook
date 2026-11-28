"""Write the Chinese build files from the English ones (translations/zh/build/gen/).

Usage (run from translations/zh; build_zh.ps1 does):
  python -I tools/make_wrappers.py --sections 10.4 [--job NAME] [--aux FILE ...] [--draft] [--no-front]
  python -I tools/make_wrappers.py --chapters 10 [...]
book/ is read, never written. Copied from translations/es/tools/make_wrappers.py (2026-11-23) and
adapted by ZH-P, 2026-11-26. What differs from Spanish: every build is the pilot's frame, the cover,
the whole front matter (title, small print, authors, preface, note to instructors, contents,
constants), then the sections or chapters, their solutions and the index (no semester or part pages,
no back matter: the pilot holds Section 10.4 only; --no-front leaves cover and front matter out for
a quick test); the PILOT mark on the small-print page and the pilot sentence under it; the TODO
entries of strings_zh.py are English fallbacks; Chinese index headwords need a pinyin sort key.

Written to build/gen/ (generated; translators write src/, never these):
- <job>_print.tex, <job>_html.tex: the wrappers, from book/book_print.tex and book/book_html.tex.
  Their preambles are kept; only what the language needs is changed, each change checked to apply
  once: PDF language (strings_zh.LANG_PDF), the words file, opchem-zh.sty after opchem-print (print),
  the overlay opchem-html-zh.tex (HTML), the Chinese macros (macros/common.tex, then macros/chNN.tex),
  the figure search path (Chinese figures first), the PDF title, the cover, the body.
- <job>_words.tex: the Chinese names and settings (strings_zh.tex_words()).
- body_<job>.tex: cover pages (print wrapper), front matter, the chapters with only the sections built
  (English values, Chinese figure texts <build>/compute/out/chNN_SS_zh.tex, number forms
  chNN_SS_zhvals.tex; each section after the counter settings that give it the English numbers),
  chapter summary, practice items, solutions, index. Search order of every source: the Chinese file
  (src/<name>.tex) first, then the English one (../../book/src/<name>.tex) as a fallback.
- extlabels_<job>.tex, labels_<job>.json: as in Spanish (outside references; the gate's numbering check).
- index_zh.ist: the makeindex style (letter groups by the pinyin sort key).
- fallbacks_<job>.txt: every English file the build uses in place of a Chinese one (sources, figures,
  figure texts, generated pages, the cover) and every TODO entry of strings_zh.py.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # translations/zh
ROOT = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(ROOT, "book")
sys.path.insert(0, HERE)
import strings_zh as S  # noqa: E402

B = S.BUILD_DIR
GEN = os.path.join(HERE, B, "gen")
CJK = re.compile("[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef]")

ap = argparse.ArgumentParser()
ap.add_argument("--sections", default="")
ap.add_argument("--chapters", default="")
ap.add_argument("--job", default="")
ap.add_argument("--aux", action="append", default=[])
ap.add_argument("--draft", action="store_true", help="a label missing from the aux prints ??")
ap.add_argument("--no-front", action="store_true", help="no cover and no front matter (a quick test)")
ap.add_argument("--smoke", action="store_true",
                help="add the pipeline test paragraph smoke/smoke_paragraph.tex after each chapter opener")
args = ap.parse_args()
if bool(args.sections) == bool(args.chapters):
    raise SystemExit("make_wrappers: give --sections 10.4 or --chapters 10")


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


def chapter_sections(n):
    p = os.path.join(BOOK, "src", "ch%02d.tex" % n)
    if not os.path.exists(p):
        raise SystemExit("make_wrappers: book/src/ch%02d.tex does not exist" % n)
    return [int(s) for s in re.findall(r"^\s*\\input\{src/ch%02d_(\d\d)\}" % n, read(p), re.M)]


SECTIONS = {}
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
default_job = ("zh_" + "_".join(s[2:] for s in SECS)) if args.sections else \
    ("zh_ch" + "_".join("%02d" % c for c in CHAPTERS))
JOB = args.job or default_job
os.makedirs(GEN, exist_ok=True)

FALLBACKS = []          # (kind, path) of every English file or string used in place of a Chinese one
USED = []               # every source file the body inputs (Chinese or English)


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
    """(\\input path, real path) of a source file: Chinese first, English as a fallback."""
    zh = os.path.join(HERE, "src", name + ".tex")
    if os.path.exists(zh) and args.draft and not balanced(read(zh)):
        print("make_wrappers: draft: src/%s.tex has unbalanced braces; the English file is used" % name)
        FALLBACKS.append(("source", "book/src/%s.tex (Chinese src/%s.tex unbalanced)" % (name, name)))
    elif os.path.exists(zh):
        USED.append(zh)
        # units typed by hand in math take the unit-product switch of strings_zh.NUMBERS (R18, OS
        # 2026-11-26): the build inputs a copy with \cdot in build/gen/src/; src/ is never written
        t = read(zh)
        u = S.tex_unit_products(t)
        if u != t:
            os.makedirs(os.path.join(GEN, "src"), exist_ok=True)
            write(os.path.join("src", name + ".tex"), u)
            return "%s/gen/src/%s" % (B, name), zh
        return "src/" + name, zh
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
subprocess.run([sys.executable, "-I", os.path.join(HERE, "tools", "aux_snapshot.py"), "--quiet"], check=False)
SNAP = os.path.join(HERE, "build", "english_aux", "book_print.aux")
if not os.path.exists(SNAP) and not args.draft and not args.aux:
    raise SystemExit("make_wrappers: no snapshot of a complete English aux yet (build/english_aux/); "
                     "run python -I tools/aux_snapshot.py --wait, or pass --aux FILE or --draft")
AUXES = ([SNAP] if os.path.exists(SNAP) else []) + [os.path.abspath(a) for a in args.aux]
NUM = {}
NEWLABEL = re.compile(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", re.M)
for a in AUXES:
    if os.path.exists(a):
        for k, v in NEWLABEL.findall(read(a)):
            if a == SNAP or k not in NUM:
                NUM[k] = v

DEF = re.compile(r"\\(?:label|practiceitem|challengeitem)\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref)\*?\{([^}]+)\}")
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
    if os.path.exists(os.path.join(HERE, B, "compute", "out", v + "_zh.tex")):
        out.append("\\input{%s/compute/out/%s_zh}" % (B, v))
    elif v in SECS and words(v):
        FALLBACKS.append(("values", "Chinese figure texts and word values of %s "
                          "(%s/compute/out/%s_zh.tex not written: strings/%s.py)" % (v, B, v, v)))
    if not os.path.exists(os.path.join(HERE, B, "compute", "out", v + "_zhvals.tex")):
        raise SystemExit("make_wrappers: %s/compute/out/%s_zhvals.tex missing: run tools/zh_values.py" % (B, v))
    out.append("\\input{%s/compute/out/%s_zhvals}" % (B, v))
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
            if args.smoke and name.endswith("_opener"):
                # the pipeline test paragraph after the opener (--smoke; never in a real build)
                out.append("\\input{smoke/smoke_paragraph}")
                USED.append(os.path.join(HERE, "smoke", "smoke_paragraph.tex"))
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
            out.append(line.replace("{Solutions}", "{\\opchemzhSolutions}"))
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


def front_matter():
    """The front matter of book/src/book_body.tex (everything before \\mainmatter), with the PILOT
    mark on the small-print page and the pilot sentence under its text."""
    t = read(os.path.join(BOOK, "src", "book_body.tex"))
    head = t.split("\\mainmatter", 1)[0]
    out = []
    for line in nocomment(head).splitlines():
        line = line.rstrip()
        if not line.strip():
            continue
        m = re.match(r"^\s*\\input\{src/([^}]+)\}$", line)
        if not m:
            if line.strip() not in ("\\frontmatter", "\\tableofcontents"):
                raise SystemExit("make_wrappers: unexpected line in the front matter: %r" % line)
            out.append(line.strip())
            continue
        name = m.group(1)
        if name == "frontmatter_constants":
            # the Chinese constants page is generated (as Spanish backmatter/make_back_es.py) once its
            # strings exist; until then the English page is a fallback
            gp = os.path.join(GEN, "frontmatter_constants.tex")
            if os.path.exists(gp):
                out.append("\\input{%s/gen/frontmatter_constants}" % B)
                USED.append(gp)
            else:
                FALLBACKS.append(("generated", "book/src/frontmatter_constants.tex (the Chinese constants page "
                                               "is not generated yet)"))
                USED.append(os.path.join(BOOK, "src", "frontmatter_constants.tex"))
                out.append("\\input{../../book/src/frontmatter_constants}")
            continue
        path, real = source(name)
        if name == "frontmatter_copyright":
            # the title page is shipped by this \clearpage; the mark goes on the next page shipped,
            # the small-print page; the pilot sentence follows its text on the same page
            # \opchemzhpilotnote: the sentence in print (opchem-zh.sty); empty in HTML, where the start
            # page has it once, under the title (postprocess_zh.py; E17, ZH-F 2026-11-26)
            out += ["\\clearpage\\opchemzhpilotmark", "\\input{%s}" % path, "\\opchemzhpilotnote"]
            continue
        out.append("\\input{%s}" % path)
        if name == "frontmatter_title" and not os.path.exists(os.path.join(HERE, "src", "frontmatter_version.tex")):
            FALLBACKS.append(("source", "book/src/frontmatter_version.tex"))
    return out


body = ["%% Generated by translations/zh/tools/make_wrappers.py (%s); do not edit." % JOB,
        "\\input{%s/gen/extlabels_%s}" % (B, JOB)]
if not args.no_front:
    body += front_matter()
body.append("\\mainmatter")
for n in CHAPTERS:
    body += [""] + chapter(n)
body += ["", "\\backmatter"] + solutions() + ["\\printindex"]
write("body_%s.tex" % JOB, "\n".join(body) + "\n")

# ---- labels of the rest of the book, and the English numbers of the build's own labels -----------
own, refs = set(), set()
for p in USED:
    t = nocomment(read(p))
    own |= set(DEF.findall(t))
    refs |= set(REF.findall(t))
ext_lines = ["% Generated by translations/zh/tools/make_wrappers.py; do not edit.",
             "%% From %s" % " + ".join(os.path.relpath(a, ROOT).replace(os.sep, "/") for a in AUXES
                                       if os.path.exists(a))]
missing = []


def chinese_number(lab, v):
    if lab.startswith("prc-") and S.PRACTICE_LETTER:
        return re.sub(r"^P(?=\d)", S.PRACTICE_LETTER, v)
    if lab.startswith("chl-") and S.CHALLENGE_LETTER:
        return re.sub(r"^C(?=\d)", S.CHALLENGE_LETTER, v)
    return v


for lab in sorted(refs - own):
    if lab not in NUM:
        missing.append(lab)
        ext_lines.append("\\opchemextlabel{%s}{??}" % lab)
        continue
    ext_lines.append("\\opchemextlabel{%s}{%s}" % (lab, chinese_number(lab, NUM[lab])))
write("extlabels_%s.tex" % JOB, "\n".join(ext_lines) + "\n")
with open(os.path.join(GEN, "labels_%s.json" % JOB), "w", encoding="utf-8") as f:
    json.dump({lab: chinese_number(lab, NUM[lab]) for lab in sorted(own) if lab in NUM}, f, indent=0,
              ensure_ascii=False)
if missing and not args.draft:
    raise SystemExit("make_wrappers: %d label(s) not in the English aux (stale or running English build? "
                     "pass --aux or --draft): %s" % (len(missing), ", ".join(missing[:12])))

# ---- figures not yet Chinese ---------------------------------------------------------------------
FIG = re.compile(r"\\figimage(?:wide)?\{([^}]+)\}")
figs = []
for p in USED:
    for name in FIG.findall(nocomment(read(p))):
        if not os.path.exists(os.path.join(HERE, B, "figures", name + ".pdf")):
            FALLBACKS.append(("figure", "book/figures/%s.pdf/.svg" % name))
        figs.append(name)

# ---- index: Chinese headwords need a pinyin sort key, \term[huohua neng]{活化能} -----------------
TERM = re.compile(r"\\term(\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}")
nokey = []
for p in USED:
    if p.startswith(os.path.join(HERE, "src")):
        for opt, word in TERM.findall(nocomment(read(p))):
            if CJK.search(word) and not opt:
                nokey.append("%s: \\term{%s}" % (os.path.basename(p), word))
for k in nokey:
    print("make_wrappers: index entry without a pinyin sort key (write \\term[pinyin]{...}):", k)
heads = (S.INDEX_SYMBOLS or "Symbols", S.INDEX_NUMBERS or "Numbers")
write("index_zh.ist", "%% makeindex style of the Chinese build (tools/make_wrappers.py); do not edit.\n"
      "%% Letter groups by the sort key: the pinyin key of a Chinese headword (\\term[pinyin]{...}).\n"
      "headings_flag 1\nheading_prefix \"\\\\opchemindexletter{\"\nheading_suffix \"}\\n\"\n"
      "symhead_positive \"%s\"\nsymhead_negative \"%s\"\nnumhead_positive \"%s\"\nnumhead_negative \"%s\"\n"
      "%% headword and page numbers apart by a space (as the HTML index), not by the ASCII comma of the\n"
      "%% English style (review ZH-15, ZH-F2 2026-11-26; provisional, for the native reader)\n"
      "delim_0 \"\\\\quad \"\ndelim_1 \"\\\\quad \"\ndelim_2 \"\\\\quad \"\n"
      % (heads[0], heads[0], heads[1], heads[1]))

# ---- wrappers ------------------------------------------------------------------------------------
write("%s_words.tex" % JOB, S.tex_words())
macros = ["macros/common"] + sorted("macros/" + f[:-4] for f in os.listdir(os.path.join(HERE, "macros"))
                                    if f.endswith(".tex") and f != "common.tex")
MACROS = "\n".join("\\input{%s}" % m for m in macros)
WORDS = "\\input{%s/gen/%s_words}" % (B, JOB)
GRAPHICS = "\\graphicspath{{%s/figures/}{../../book/figures/}{../../book/figures/thirdparty/}}" % B
secs = ["%d.%d" % (c, k) for c in CHAPTERS for k in sorted(SECTIONS[c])]
title = S.build_title(secs)
gen_note = "%% Generated by translations/zh/tools/make_wrappers.py from book/%s; do not edit.\n"

t = read(os.path.join(BOOK, "book_print.tex"))
t, k = re.subn(r"lang\s*=\s*en-US", "lang        = %s" % S.LANG_PDF, t, count=1)
assert k == 1, "lang"
t = once(t, "\\usepackage{opchem-print}", "\\usepackage{opchem-print}\n%s\n\\usepackage{opchem-zh}\n%s\n%s"
         % (WORDS, GRAPHICS, MACROS))
# double braces: pdfmanagement reads pdftitle as a comma list, so one pair splits the XMP title (2026-11-26)
t, k = re.subn(r"\\hypersetup\{pdftitle=\{\{[^}]*\}\}\}", lambda m: "\\hypersetup{pdftitle={{%s}}}" % title, t, count=1)
assert k == 1, "pdftitle"
pre, rest = t.split("\\begin{document}", 1)
if args.no_front:
    t = pre + "\\begin{document}\n\\input{%s/gen/body_%s}\n\\end{document}\n" % (B, JOB)
else:
    rest = once(rest, "\\input{src/book_body}", "\\input{%s/gen/body_%s}" % (B, JOB))
    if os.path.exists(os.path.join(HERE, "cover", "cover_zh.pdf")):
        rest = once(rest, "{cover/cover_final.pdf}", "{cover/cover_zh.pdf}")
    else:
        FALLBACKS.append(("cover", "book/cover/cover_final.pdf (translations/zh/cover/cover_zh.pdf missing: "
                                   "cover/make_cover_zh.py)"))
    rest = once(rest, "\\renewcommand{\\thepage}{Cover}",
                "\\renewcommand{\\thepage}{%s}" % (S.COVER_WORDS["Cover"] or "Cover"))
    rest = once(rest, "\\renewcommand{\\thepage}{Cover verso}",
                "\\renewcommand{\\thepage}{%s}" % (S.COVER_WORDS["Cover verso"] or "Cover verso"))
    t = pre + "\\begin{document}" + rest
write(JOB + "_print.tex", gen_note % "book_print.tex" + t)

h = read(os.path.join(BOOK, "book_html.tex"))
h = once(h, "\\title{Physical Chemistry: A living, adaptable textbook}", "\\title{%s}" % title)
h = once(h, "\\begin{document}", "%s\n\\input{opchem-html-zh}\n%s\n%s\n\\begin{document}" % (WORDS, GRAPHICS, MACROS))
h = once(h, "\\input{src/book_body}", "\\input{%s/gen/body_%s}" % (B, JOB))
write(JOB + "_html.tex", gen_note % "book_html.tex" + h)

# ---- report --------------------------------------------------------------------------------------
for s in S.todo_strings():
    FALLBACKS.append(("string", "strings_zh.%s is TODO (the English word is printed)" % s))
seen, lines = set(), []
for kind, path in FALLBACKS:
    if (kind, path) not in seen:
        seen.add((kind, path))
        lines.append("%-9s %s" % (kind, path))
write("fallbacks_%s.txt" % JOB, "\n".join(lines) + ("\n" if lines else ""))
with open(os.path.join(GEN, "used_%s.txt" % JOB), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(USED) + "\n")
print("make_wrappers: %s (%s%s): %d source files, %d figures, %d outside labels%s, %d English fallbacks "
      "(%d strings TODO), %d index entries without a pinyin key"
      % (JOB, ", ".join(SECS), "" if args.no_front else ", cover and front matter", len(USED), len(figs),
         len(ext_lines) - 2, " (%d missing: ??)" % len(missing) if missing else "", len(lines),
         sum(1 for l in lines if l.startswith("string")), len(nokey)))
