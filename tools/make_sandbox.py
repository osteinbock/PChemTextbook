"""Create a writer's build sandbox: a copy of book/ as sandboxes/sNS, with its own section marked.

Usage: python -I tools/make_sandbox.py 1.2 [1.3 ...]
Copies book/ without build outputs (html/, PDFs of the book, logs, aux files), then runs
tools/chapter_files.py on the copy with --own N.S, so the chapter file includes the section's
summary and its practice and challenges once the writer replaces its placeholder. Refuses to
overwrite a sandbox.

Short-book sandboxes (2026-11-14; OS: "no real need to always rebuild thermo and kinetics"):
  python -I tools/make_sandbox.py 13.1 --short III
  python -I tools/make_sandbox.py 13.1 --short 13-20 --name s131_try
  python -I tools/make_sandbox.py --short 13 --name c13          (no own section: a chapter's
                                                                 checker or editor sandbox)
  options: --short CHAPTERS   chapter list ("13", "13-20", "13,15") or part ("III", "quantum")
           --name NAME        sandbox folder under sandboxes/ (needed for more than one section
                              or for none)
           --plan FILE        a chapter plan for a chapter that has none in work/ yet (copied to
                              chapter_plans/ in the sandbox; tools/chapter_files.py reads it)
The sandbox's src/book_body.tex then holds the front matter, the semester and part pages of the
listed chapters (an omitted part still counts, so Part III stays Part III), the listed chapters
and the back matter (solutions of the listed chapters only, credits, index). Chapter numbers come
from each opener (\\chapteropener{13}...), and equation, figure, table and box counters restart
with each chapter, so every number inside the short book is the full book's number.
References to the other chapters are resolved from src/short_refs.tex, written here from
book/book_print.aux (the last full print build): \\ref{label} of an outside label prints its
number as plain text, without a link, in both editions. A label the short book defines itself
always wins. book/book_print.aux must come from a full build of the current book/src; this
script warns about labels in book/src that the aux file lacks.
The full book in book/ is never changed. Details: work/short_sandbox_2026-11-14.md.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(ROOT, "book")
SKIP = {"html", "LaTeXML.cache", "xdv", "__pycache__"}
SKIP_EXT = (".aux", ".log", ".toc", ".idx", ".ilg", ".ind", ".out", ".xdv")

# Parts of the book (spec/formatting.md, section 1), used for parts that src/book_body.tex does
# not list yet: (semester, roman numeral, title, first chapter, last chapter)
PARTS = [(1, "I", "Thermodynamics", 1, 9), (1, "II", "Kinetics", 10, 12),
         (2, "III", "Quantum mechanics", 13, 20), (2, "IV", "Spectroscopy", 21, 24),
         (2, "V", "Statistical mechanics", 25, 27)]


def ignore(d, names):
    out = [n for n in names if n in SKIP or n.endswith(SKIP_EXT)]
    if os.path.abspath(d) == BOOK:
        out += [n for n in names if n.startswith("book_print") and n.endswith(".pdf")]
        out += [n for n in names if n.endswith("-luamml-mathml.html")]
    return out


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def parse_chapters(spec):
    """'13', '13-20', '13,15', 'III' or a part title ('quantum') -> sorted chapter numbers."""
    for _, roman, title, a, b in PARTS:
        if spec.upper() == roman or title.lower().startswith(spec.lower()):
            return list(range(a, b + 1))
    out = set()
    for piece in spec.split(","):
        a, _, b = piece.partition("-")
        out.update(range(int(a), int(b or a) + 1))
    return sorted(out)


def group(s, i):
    """The brace group starting at s[i] == '{' -> (contents, index after the group)."""
    assert s[i] == "{", s[i:i + 40]
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
    raise ValueError("unbalanced braces")


def skip_ws(s, i):
    while i < len(s) and s[i] in " \t\r\n":
        i += 1
    return i


def body_items(body):
    """Split book_body.tex into ('text', s), ('semester', n, s), ('part', title, s),
    ('chapter', n, s) and ('back', s) items, in order."""
    items, pos = [], 0
    pat = re.compile(r"\\semester\{|\\opchempart\{|\\input\{src/ch(\d\d)\}|\\backmatter")
    for m in pat.finditer(body):
        if m.start() < pos:
            continue
        line_start = body.rfind("\n", 0, m.start()) + 1
        if body[line_start:m.start()].lstrip().startswith("%"):
            continue  # inside a comment
        items.append(("text", body[pos:m.start()]))
        tok = m.group(0)
        if tok == "\\backmatter":
            items.append(("back", body[m.start():]))
            return items
        if tok.startswith("\\input"):
            items.append(("chapter", int(m.group(1)), tok))
            pos = m.end()
            continue
        a, j = group(body, m.end() - 1)
        b, j = group(body, skip_ws(body, j))
        kind = "semester" if tok.startswith("\\semester") else "part"
        items.append((kind, int(a) if kind == "semester" else a, body[m.start():j]))
        pos = j
    items.append(("text", body[pos:]))
    return items


def add_missing_parts(items, chapters):
    """Append the semester and part pages (from PARTS) of chapters that book_body lacks."""
    have_ch = {it[1] for it in items if it[0] == "chapter"}
    have_part = {it[1] for it in items if it[0] == "part"}
    have_sem = {it[1] for it in items if it[0] == "semester"}
    need = [c for c in chapters if c not in have_ch]
    if not need:
        return items
    extra = []
    for sem, roman, title, a, b in PARTS:
        if title in have_part or a > max(need):
            continue
        if sem not in have_sem:
            lines = ["Part %s\\enspace %s (Chapters %d--%d)" % (r, t, x, y)
                     for s2, r, t, x, y in PARTS if s2 == sem]
            extra.append(("semester", sem, "\\semester{%d}{%s}" % (sem, "\\\\\n  ".join(lines))))
            have_sem.add(sem)
        extra.append(("part", title, "\\opchempart{%s}{Chapters %d--%d}" % (title, a, b)))
        extra += [("chapter", c, "\\input{src/ch%02d}" % c) for c in need if a <= c <= b]
    back = [i for i, it in enumerate(items) if it[0] == "back"][0]
    return items[:back] + [("text", "\n")] + [x for it in extra for x in (it, ("text", "\n"))] \
        + items[back:]


def short_body(items, chapters):
    """Keep the front matter, the dividers of the listed chapters and the listed chapters."""
    keep = set(chapters)
    out = ["%% Short book (tools/make_sandbox.py --short): Chapters %s of the full book.\n"
           % ", ".join(map(str, chapters)),
           "% References to other chapters print their numbers from src/short_refs.tex.\n"]
    for k, it in enumerate(items):
        kind = it[0]
        if kind in ("semester", "part"):
            # the chapters of this divider: up to the next semester (or part, for a part)
            stop = ("semester",) if kind == "semester" else ("semester", "part", "back")
            mine = []
            for nxt in items[k + 1:]:
                if nxt[0] in stop or nxt[0] == "back":
                    break
                if nxt[0] == "chapter":
                    mine.append(nxt[1])
            if keep & set(mine):
                out.append(it[2])
            elif kind == "part":
                out.append("\\addtocounter{part}{1}%% %s (not in this short book)"
                           % it[1])
            else:
                out.append("%% Semester %d page (not in this short book)" % it[1])
        elif kind == "chapter":
            out.append(it[2] if it[1] in keep else "%% %s (not in this short book)" % it[2])
        elif kind == "text":
            out.append(it[1])
        else:
            out.append(it[1])
    text = "".join(out)
    # the label file before anything that may hold a \ref (the front matter too)
    return text.replace("\\frontmatter", "\\input{src/short_refs}\n\\frontmatter", 1)


def aux_labels(aux):
    """\\newlabel{name}{{number}{page}...} lines of a print build -> {name: number}."""
    out = {}
    for line in read(aux).splitlines():
        if not line.startswith("\\newlabel{"):
            continue
        name, j = group(line, len("\\newlabel"))
        rest, _ = group(line, j)
        number, _ = group(rest, 0)
        out[name] = number
    return out


DEF = re.compile(r"\\(?:label|practiceitem|challengeitem)\{([^}]+)\}")


def defined_labels(files):
    out = set()
    for p in files:
        out.update(DEF.findall(read(p)))
    return out


REFS_HEAD = r"""% Generated by tools/make_sandbox.py --short from book/book_print.aux (STAMP); do not edit.
% Labels of the chapters outside this short book, with their numbers in the full book.
% \ref{label} of such a label prints the number as plain text, without a link (there is no
% target in the short book); a label the short book defines itself always wins.
\makeatletter
\newcommand\opchemextlabel[2]{\expandafter\gdef\csname opchem@ext@#1\endcsname{#2}}
\ifdefined\opchemdividerlist
  % HTML edition (LaTeXML; \opchemdividerlist exists only in opchemhtml.sty.ltxml)
  \let\opchem@innerref\ref
  \def\ref{\@ifstar{\opchem@ref*}{\opchem@ref{}}}
  \def\opchem@ref#1#2{\ifcsname opchem@ext@#2\endcsname\csname opchem@ext@#2\endcsname
    \else\opchem@innerref#1{#2}\fi}
\else
  % print edition (LuaLaTeX): a label of this build (r@label, read from the .aux) wins
  \NewCommandCopy\opchem@innerref\ref
  \DeclareRobustCommand\ref{\@ifstar{\opchem@ref*}{\opchem@ref{}}}
  \def\opchem@ref#1#2{\ifcsname r@#2\endcsname\opchem@innerref#1{#2}%
    \else\ifcsname opchem@ext@#2\endcsname\csname opchem@ext@#2\endcsname
    \else\opchem@innerref#1{#2}\fi\fi}
\fi
\makeatother
"""


def short_build_figures(sb, chapters):
    """Restrict the sandbox's build_figures.ps1 to the listed chapters' scripts and figures."""
    p = os.path.join(sb, "build_figures.ps1")
    s = read(p)
    rx = "^ch(%s)_" % "|".join("%02d" % c for c in chapters)
    a = "Get-ChildItem compute -Recurse -Filter 'ch*.py' |"
    b = "foreach ($f in Get-ChildItem *.tex | Where-Object {"
    if a not in s or b not in s:
        print("warning: build_figures.ps1 changed; left it building every chapter")
        return
    s = s.replace(a, a + " Where-Object { $_.BaseName -match $short } |", 1)
    s = s.replace(b, b + " $_.BaseName -match $short -and", 1)
    s = s.replace("Set-Location $PSScriptRoot",
                  "Set-Location $PSScriptRoot\n$short = '%s'  # short book: these chapters only "
                  "(tools/make_sandbox.py)" % rx, 1)
    write(p, s)


def plan_file(c, plans):
    """The plan of Chapter c: a --plan file, else work/chNN/chapter_plan.json, else None."""
    for pf in plans:
        if json.loads(read(pf))["chapter"] == c:
            return pf
    pf = os.path.join(ROOT, "work", "ch%02d" % c, "chapter_plan.json")
    return pf if os.path.exists(pf) else None


def prepare_short(sb, chapters, plans):
    """Before tools/chapter_files.py: the chapter list, local plans, stub openers."""
    src = os.path.join(sb, "src")
    write(os.path.join(sb, "short_book.json"), json.dumps({"chapters": chapters}) + "\n")
    if plans:
        os.makedirs(os.path.join(sb, "chapter_plans"), exist_ok=True)
        for pf in plans:
            plan = json.loads(read(pf))
            shutil.copy(pf, os.path.join(sb, "chapter_plans", "ch%02d.json" % plan["chapter"]))
    for c in chapters:
        pf = plan_file(c, plans)
        op = os.path.join(src, "ch%02d_opener.tex" % c)
        if not os.path.exists(op):
            title = json.loads(read(pf)).get("title", "Chapter %d" % c)
            write(op, "%% STUB written by tools/make_sandbox.py --short: no opener in book/src yet.\n"
                  "\\chapteropener{%d}{%s}%%\n{(Why it matters: to come.)}%%\n{(To come.)}\n"
                  % (c, title))


def finish_short(sb, chapters):
    """After tools/chapter_files.py: the short book_body, the label file, figure builds."""
    src = os.path.join(sb, "src")
    # the short book's order of contents
    body = read(os.path.join(BOOK, "src", "book_body.tex"))
    items = add_missing_parts(body_items(body), chapters)
    write(os.path.join(src, "book_body.tex"), short_body(items, chapters))
    # labels of the other chapters, from the full print build
    aux = os.path.join(BOOK, "book_print.aux")
    if not os.path.exists(aux):
        raise SystemExit("book/book_print.aux missing: run a full print build of book/ first")
    labels = aux_labels(aux)
    chapter_file = re.compile(r"ch(\d\d)[_.]")
    outside = [n for n in sorted(os.listdir(os.path.join(BOOK, "src"))) if n.endswith(".tex")
               and chapter_file.match(n) and int(chapter_file.match(n).group(1)) not in chapters]
    own_labels = defined_labels(os.path.join(src, n) for n in os.listdir(src) if n.endswith(".tex")
                                and (chapter_file.match(n) is None
                                     or int(chapter_file.match(n).group(1)) in chapters))
    book_outside = defined_labels(os.path.join(BOOK, "src", n) for n in outside)
    missing = sorted(book_outside - set(labels))
    if missing:
        print("warning: %d label(s) in book/src missing from book/book_print.aux (stale build?): %s"
              % (len(missing), ", ".join(missing[:8])))
    ext = {k: v for k, v in labels.items() if k not in own_labels}
    odd = [k for k, v in ext.items() if not re.fullmatch(r"[A-Z]?\d+(\.\d+)*", v)]
    if odd:
        print("warning: unusual label numbers:", ", ".join("%s=%s" % (k, ext[k]) for k in odd[:8]))
    stamp = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(aux)))
    lines = [REFS_HEAD.replace("STAMP", stamp)] +["\\opchemextlabel{%s}{%s}" % (k, v) for k, v in ext.items()]
    write(os.path.join(src, "short_refs.tex"), "\n".join(lines) + "\n")
    short_build_figures(sb, chapters)
    print("short book: Chapters %s; %d outside labels from book_print.aux (%s)"
          % (", ".join(map(str, chapters)), len(ext), stamp))


def main(argv):
    opts = {"--short": None, "--name": None}
    plans, secs, i = [], [], 0
    while i < len(argv):
        a = argv[i]
        if a in opts:
            opts[a] = argv[i + 1]
            i += 2
        elif a == "--plan":
            plans.append(os.path.abspath(argv[i + 1]))
            i += 2
        else:
            secs.append(a)
            i += 1
    chapters = parse_chapters(opts["--short"]) if opts["--short"] else None
    if plans and not chapters:
        raise SystemExit("--plan needs --short")
    if chapters:
        unplanned = [c for c in chapters if plan_file(c, plans) is None]
        if unplanned:
            print("left out (no chapter plan in work/ yet):",
                  ", ".join("Chapter %d" % c for c in unplanned))
        chapters = [c for c in chapters if c not in unplanned]
        if not chapters:
            raise SystemExit("no listed chapter has a plan")
    if opts["--name"]:
        if len(secs) > 1:
            raise SystemExit("--name makes one sandbox: give at most one section")
        jobs = [(opts["--name"], secs)]
    elif secs:
        jobs = [("s%d%d" % tuple(int(x) for x in sec.split(".")), [sec]) for sec in secs]
    else:
        raise SystemExit(__doc__)
    for name, own in jobs:
        sb = os.path.join(ROOT, "sandboxes", name)
        if os.path.exists(sb):
            raise SystemExit("sandbox exists: " + sb)
        shutil.copytree(BOOK, sb, ignore=ignore)
        if chapters:
            for sec in own:
                if int(sec.split(".")[0]) not in chapters:
                    raise SystemExit("section %s is outside the short book" % sec)
            prepare_short(sb, chapters, plans)
        cmd = [sys.executable, "-I", os.path.join(ROOT, "tools", "chapter_files.py"), sb]
        subprocess.run(cmd + (["--own"] + own if own else []), check=True)
        if chapters:
            finish_short(sb, chapters)
        print("sandbox", sb)


main(sys.argv[1:])
