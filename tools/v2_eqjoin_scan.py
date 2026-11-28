"""Find split displays that fit one print line, measure them, and convert them to eqchain (pass 15).

Usage:
  python -I tools/v2_eqjoin_scan.py [TREE] [--chapters 12,15] [--probe DIR] [--json FILE]
                                    [--skip FILE] [--apply] [--md FILE]

TREE is a book tree with src/, compute/out/ and opchem-print.sty (default: book).

Background (OS [067], [092], [101], [140]; triage pass 15; 2026-11-22). Many displays were set as
align or align* with a line break only so that the HTML edition reflows at 320 px (WCAG 1.4.10;
spec/formatting.md, "Equations must reflow at 320 px"). In print the break is unneeded and often
strands a single factor. The environments eqchain (one number) and eqchain* (none) print the chain
on one line (equation / equation*) and set it as align / align* in the HTML edition, broken at
each \\eqbreak (opchem-print.sty and book_html.tex describe the mechanism).

1. Scan. Every align and align* in src/chNN_*.tex (section, practice and solution files) is read
   and classified. A candidate is ONE relation chain: two or more rows; no comment, \\intertext or
   nested alignment (cases, matrices, array, aligned); at most one & per row; nothing before the
   & of a continuation row (otherwise the rows are separate equations); each continuation row
   starts (after & and an optional \\quad or \\qquad) with a relation or a binary operator, or the
   row before it ends with one; no step annotation (\\text after \\quad, a "(...)" remark); no
   \\left. / \\right. split across rows; align* has no number, align at most one (one label).
2. Probe (--probe DIR). Each candidate's joined form (the rows with "&\\qquad", "&\\quad", "&",
   \\notag and \\label removed, exactly what print sets) is typeset with opchem-print.sty in a
   LuaLaTeX probe document, inside the boxes and lists that hold it in the book (Worked example,
   Derivation, Math note, itemize ...; their \\small type and narrower \\linewidth), and measured
   against the width available there: \\linewidth, less the label column of a practice or
   challenge item, less the equation number and a quad for a numbered chain (TeX's rule for
   \\eqno). A candidate fits when it leaves at least 2 pt.
3. Derivation steps stay as they are: a symbolic chain (no \\val, \\SI or \\num) with two or more
   continuation rows that start with a relation (a = b \\\\ = c \\\\ = d), each line one step the
   reader should see. A numerical chain (values substituted, then the result) and a break inside
   one side of a relation (a row that starts with + or \\times) are joined. --skip FILE lists more
   candidates to leave alone (one "file:line" per line, "#" comments).
4. --apply rewrites the fitting candidates that are not skipped as eqchain / eqchain* in TREE:
   each row separator \\\\ becomes \\eqbreak, \\notag and \\nonumber go, the \\label moves to the
   end, "& \\quad" is written "&\\quad". The HTML is unchanged (the same align rows); print sets
   one line.

Output: one line per display that is a candidate, with its measured width, then counts by chapter
and by reason for the others. --json writes every record; --md writes the candidate table.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LUALATEX = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "MiKTeX", "miktex", "bin",
                        "x64", "lualatex.exe")

# environments that hold a display in the book and change its width or type size
BOXES_TITLED = {"example", "derivation", "practice", "lookback"}
BOXES_PLAIN = {"quick", "misconception", "mathnote"}
LISTS = {"itemize", "enumerate", "description"}
CONTEXT = BOXES_TITLED | BOXES_PLAIN | LISTS
NESTED = re.compile(r"\\begin\{(cases|array|[pbvBV]?matrix|smallmatrix|aligned|alignedat|split|"
                    r"gathered|tabular|substack)\}|\\substack")
RELATIONS = ["=", "<", ">", "\\approx", "\\simeq", "\\sim", "\\le", "\\leq", "\\ge", "\\geq",
             "\\ll", "\\gg", "\\equiv", "\\propto", "\\ne", "\\neq", "\\to", "\\rightarrow",
             "\\longrightarrow", "\\Rightarrow", "\\cong", "\\lesssim", "\\gtrsim", "\\approxeq"]
BINOPS = ["+", "-", "\\times", "\\cdot", "\\pm", "\\mp", "\\div", "\\otimes"]
OPS = RELATIONS + BINOPS


def strip_comments(t):
    """Comment text replaced by spaces of the same length (offsets stay valid)."""
    out = []
    for line in t.split("\n"):
        m = re.search(r"(?<!\\)%", line)
        out.append(line if not m else line[:m.start()] + " " * (len(line) - m.start()))
    return "\n".join(out)


def top_level(s, pattern):
    """Matches of pattern at brace depth 0 and not escaped by a backslash."""
    res, depth, i = [], 0, 0
    rx = re.compile(pattern)
    while i < len(s):
        c = s[i]
        if c == "\\":
            m = rx.match(s, i)
            if depth == 0 and m and m.group(0).startswith("\\"):
                res.append(m)
                i = m.end()
                continue
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif depth == 0:
            m = rx.match(s, i)
            if m:
                res.append(m)
                i = m.end()
                continue
        i += 1
    return res


def rows_of(body):
    """Rows (text, separator) of an align body, split at top-level \\\\ (with * or [..])."""
    seps = top_level(body, r"\\\\\*?(?:\s*\[[^\]]*\])?")
    rows, pos = [], 0
    for m in seps:
        rows.append((body[pos:m.start()], m.group(0)))
        pos = m.end()
    rows.append((body[pos:], ""))
    if not rows[-1][0].strip() and len(rows) > 1:
        rows.pop()
        rows[-1] = (rows[-1][0], "")
    return rows


def amps(row):
    return top_level(row, r"&")


def starts_with_op(s):
    s = re.sub(r"^(\s|\\quad|\\qquad|\{\}|\\;|\\,|\\!|\\hphantom\{[^{}]*\}|\\phantom\{[^{}]*\})*", "", s)
    for op in sorted(OPS, key=len, reverse=True):
        if s.startswith(op) and (not op[-1].isalpha() or not s[len(op):len(op) + 1].isalpha()):
            return True
    return False


def ends_with_op(s):
    s = re.sub(r"(\s|\\notag|\\nonumber|\\label\{[^{}]*\})*$", "", s)
    for op in sorted(OPS, key=len, reverse=True):
        if s.endswith(op):
            return True
    return False


def chapter_of(fn):
    m = re.match(r"ch(\d\d)", os.path.basename(fn))
    return int(m.group(1)) if m else None


def context_stack(clean, pos):
    """Boxes and lists open at offset pos (from \\begin / \\end in the comment-free text)."""
    st = []
    for m in re.finditer(r"\\(begin|end)\{([A-Za-z*]+)\}", clean[:pos]):
        kind, name = m.groups()
        if name not in CONTEXT:
            continue
        if kind == "begin":
            st.append(name)
        elif name in st:
            del st[len(st) - 1 - st[::-1].index(name)]
    return st


def joined(rows):
    """The one-line body that print sets (what opchem-print.sty's eqchain does to the body)."""
    s = " ".join(r for r, _ in rows)
    s = re.sub(r"\\label\{[^{}]*\}", "", s)
    s = re.sub(r"\\(notag|nonumber)(?![A-Za-z])", "", s)
    s = re.sub(r"&\s*\\qquad(?![A-Za-z])", "", s)
    s = re.sub(r"&\s*\\quad(?![A-Za-z])", "", s)
    s = s.replace("&", "")
    return re.sub(r"\s+", " ", s).strip()


def analyze(env, body):
    """(reason or None, info) for one align/align* body (comments already checked)."""
    info = {}
    if re.search(r"\\(intertext|shortintertext)", body):
        return "intertext", info
    if NESTED.search(body):
        return "nested alignment", info
    rows = rows_of(body)
    info["rows"] = len(rows)
    if len(rows) < 2:
        return "one row", info
    labels = re.findall(r"\\label\{([^{}]*)\}", body)
    numbered = [not re.search(r"\\(notag|nonumber)(?![A-Za-z])", r) for r, _ in rows]
    nnum = sum(numbered) if env == "align" else 0
    info["labels"] = labels
    if env == "align" and nnum == 0:
        return "align without a number", info
    if nnum > 1 or len(labels) > 1:
        return "several numbers", info
    for i, (r, _) in enumerate(rows):
        a = amps(r)
        if len(a) > 1:
            return "several columns", info
        if re.search(r"\\q?quad\s*\\(text|mbox|textrm)|\\text\{\s*\(|\\qquad\s*\(", r):
            return "annotated steps", info
        if re.search(r"\\(left|right)\.", r):
            return "delimiters split across rows", info
        if len(re.findall(r"\\left(?![a-z])", r)) != len(re.findall(r"\\right(?![a-z])", r)):
            return "delimiters split across rows", info
        if len(re.findall(r"\\[bB]igg?l", r)) != len(re.findall(r"\\[bB]igg?r", r)):
            return "delimiters split across rows", info
        if i == 0:
            continue
        if not a:
            return "continuation row without &", info
        if r[:a[0].start()].strip() and not re.fullmatch(r"\s*(\\notag|\\nonumber)?\s*",
                                                         r[:a[0].start()]):
            return "separate equations", info
        if not (starts_with_op(r[a[0].end():]) or ends_with_op(rows[i - 1][0])):
            return "not one chain", info
    # derivation steps: a symbolic chain (no computed value) with two or more continuation rows
    # that start with a relation, each line one step (a = b \\ = c \\ = d)
    rel = 0
    for r, _ in rows[1:]:
        t = re.sub(r"^(\s|\\quad|\\qquad|\{\})*", "", r[amps(r)[0].end():])
        if any(t.startswith(op) and not (op[-1].isalpha() and t[len(op):len(op) + 1].isalpha())
               for op in RELATIONS):
            rel += 1
    info["relation_rows"] = rel
    info["steps"] = rel >= 2 and not re.search(r"\\(val|SI|num)\{", body)
    return None, info


def scan(tree, chapters=None):
    recs = []
    for fn in sorted(glob.glob(os.path.join(tree, "src", "ch[0-9][0-9]_*.tex"))):
        ch = chapter_of(fn)
        if chapters and ch not in chapters:
            continue
        with open(fn, encoding="utf-8", newline="") as f:   # offsets as in the file (CRLF kept)
            raw = f.read()
        clean = strip_comments(raw)
        for m in re.finditer(r"\\begin\{(align\*?)\}", clean):
            env = m.group(1)
            e = clean.find("\\end{%s}" % env, m.end())
            if e < 0:
                continue
            body_raw = raw[m.end():e]
            rec = {"file": os.path.basename(fn), "chapter": ch,
                   "line": raw.count("\n", 0, m.start()) + 1,
                   "end_line": raw.count("\n", 0, e) + 1, "env": env,
                   "start": m.start(), "end": e + len("\\end{%s}" % env),
                   "kind": ("practice" if fn.endswith("_practice.tex") else
                            "solutions" if fn.endswith("_solutions.tex") else "section"),
                   "context": context_stack(clean, m.start())}
            if body_raw != clean[m.end():e]:
                rec["reason"] = "comment in the display"
            else:
                reason, info = analyze(env, body_raw)
                rec.update(info)
                rec["reason"] = reason
                if reason is None:
                    rec["joined"] = joined(rows_of(body_raw))
            recs.append(rec)
    return recs


PROBE_HEAD = r"""\DocumentMetadata{lang=en-US,pdfversion=2.0,pdfstandard=ua-2,tagging=on,
  tagging-setup={math/setup=mathml-SE}}
\documentclass[10pt,twocolumn,letterpaper,openany]{book}
\usepackage{opchem-print}
\makeatletter
\newcommand{\eqprobe}[3]{% id, numbered (0/1), practice item (0/1); the math follows in \eqprobebody
  \par\noindent\SuspendTagging{eqprobe}%
  \setbox0\hbox{$\displaystyle\eqprobebody$}%
  \setbox2\hbox{\normalfont(\thechapter.88)}%
  \opchem@setpclabelwd
  \dimen0=\linewidth
  \ifnum#3=1 \advance\dimen0 by -\opchem@pclabelwd\fi
  \ifnum#2=1 \advance\dimen0 by -\wd2 \advance\dimen0 by -1em \fi
  \typeout{EQPROBE|#1|\the\wd0|\the\dimen0}%
  \ResumeTagging{eqprobe}\par}
\makeatother
"""


def probe(tree, recs, outdir):
    cands = [r for r in recs if r.get("reason") is None]
    os.makedirs(outdir, exist_ok=True)
    lines = [PROBE_HEAD]
    for fn in sorted(glob.glob(os.path.join(tree, "compute", "out", "*.tex"))):
        lines.append("\\input{compute/out/%s}" % os.path.splitext(os.path.basename(fn))[0])
    lines.append("\\begin{document}")
    for i, r in enumerate(cands):
        lines.append("\\setcounter{chapter}{%d}" % r["chapter"])
        opened = []
        for c in r["context"]:
            if c in BOXES_TITLED:
                lines.append("\\begin{%s}{Probe}" % c)
            elif c in LISTS:
                lines.append("\\begin{%s}\\item" % c)
            else:
                lines.append("\\begin{%s}" % c)
            opened.append(c)
        lines.append("\\def\\eqprobebody{%s}" % r["joined"])
        lines.append("\\eqprobe{%d}{%d}{%d}" % (i, 1 if r["env"] == "align" else 0,
                                               1 if r["kind"] == "practice" else 0))
        for c in reversed(opened):
            lines.append("\\end{%s}" % c)
    lines.append("\\end{document}")
    tex = os.path.join(outdir, "eqjoin_probe.tex")
    with open(tex, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    env = dict(os.environ, MIKTEX_LUALATEX_LUALATEX_MAXSTRINGS="2000000",
               MIKTEX_LUALATEX_LUALATEX_HASHEXTRA="2000000")
    subprocess.run([LUALATEX, "-interaction=nonstopmode", "-output-directory=" + outdir, tex],
                   cwd=tree, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
    log = os.path.join(outdir, "eqjoin_probe.log")
    with open(log, encoding="utf-8", errors="replace") as f:
        txt = f.read()
    errors = re.findall(r"^! .*", txt, flags=re.M)
    got = {}
    for m in re.finditer(r"EQPROBE\|(\d+)\|([\d.]+)pt\|(-?[\d.]+)pt", txt.replace("\n", "")):
        got[int(m.group(1))] = (float(m.group(2)), float(m.group(3)))
    for i, r in enumerate(cands):
        if i in got:
            w, avail = got[i]
            r["width_pt"], r["avail_pt"] = round(w, 1), round(avail, 1)
            r["fits"] = w <= avail - 2.0
        else:
            r["fits"] = False
            r["probe_error"] = True
    return errors


def apply_file(path, recs):
    """Rewrite the given candidates (records of this file) as eqchain / eqchain*."""
    with open(path, encoding="utf-8", newline="") as f:   # the file's own line ends (CRLF or LF)
        raw = f.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    for r in sorted(recs, key=lambda r: -r["start"]):
        env = r["env"]
        seg = raw[r["start"]:r["end"]]
        head = "\\begin{%s}" % env
        tail = "\\end{%s}" % env
        assert seg.startswith(head) and seg.endswith(tail), (path, r["line"])
        body = seg[len(head):-len(tail)]
        rows = rows_of(body)
        label = re.findall(r"\\label\{[^{}]*\}", body)
        out = []
        for k, (row, sep) in enumerate(rows):
            row = re.sub(r"\s*\\label\{[^{}]*\}", "", row)
            row = re.sub(r"\s*\\(notag|nonumber)(?![A-Za-z])", "", row)
            row = re.sub(r"&\s+\\(q?quad)(?![A-Za-z])", r"&\\\1", row)
            row = row.rstrip()
            if row.endswith("\\"):      # a control space "\ " at the end of the row stays
                row += " "
            out.append(row + ("\\eqbreak" if k < len(rows) - 1 else ""))
        indent = re.match(r"\r?\n?([ \t]*)", body).group(1) or "  "
        new_env = "eqchain" if env == "align" else "eqchain*"
        text = "\\begin{%s}" % new_env + "".join(out)
        if label:
            text += nl + indent + label[0]
        text += nl + "\\end{%s}" % new_env
        raw = raw[:r["start"]] + text + raw[r["end"]:]
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(raw)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tree", nargs="?", default=os.path.join(ROOT, "book"))
    ap.add_argument("--chapters")
    ap.add_argument("--probe", help="folder for the probe build (measure the joined widths)")
    ap.add_argument("--json")
    ap.add_argument("--skip", help="file:line list of candidates to leave as they are")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--md")
    a = ap.parse_args()
    chapters = None
    if a.chapters:
        chapters = set()
        for part in a.chapters.split(","):
            lo, _, hi = part.partition("-")
            chapters.update(range(int(lo), int(hi or lo) + 1))
    recs = scan(a.tree, chapters)
    skip = set()
    if a.skip:
        with open(a.skip, encoding="utf-8") as f:
            for line in f:
                line = line.split("#")[0].strip()
                if line:
                    skip.add(line)
    errors = probe(a.tree, recs, a.probe) if a.probe else []
    cands = [r for r in recs if r.get("reason") is None]
    for r in cands:
        r["skip"] = r.get("steps") or "%s:%d" % (r["file"], r["line"]) in skip
    for r in cands:
        w = ("%6.1f/%6.1f pt %s" % (r["width_pt"], r["avail_pt"], "fits" if r["fits"] else "too wide")
             if "width_pt" in r else ("probe error" if r.get("probe_error") else "not measured"))
        print("%s:%d %s %d rows [%s] %s%s" % (r["file"], r["line"], r["env"], r["rows"],
              ",".join(r["context"]) or "-", w, " SKIP (steps)" if r["skip"] else ""))
    print()
    print("displays read: %d (align* and align); candidates: %d" % (len(recs), len(cands)))
    reasons = {}
    for r in recs:
        if r.get("reason"):
            reasons[r["reason"]] = reasons.get(r["reason"], 0) + 1
    for k, v in sorted(reasons.items(), key=lambda kv: -kv[1]):
        print("  not a candidate, %s: %d" % (k, v))
    if a.probe:
        conv = [r for r in cands if r.get("fits") and not r["skip"]]
        print("fit the print column: %d; skipped as steps: %d; to convert: %d" % (
            sum(1 for r in cands if r.get("fits")), sum(1 for r in cands if r.get("fits") and r["skip"]),
            len(conv)))
        bych = {}
        for r in conv:
            bych[r["chapter"]] = bych.get(r["chapter"], 0) + 1
        print("by chapter: " + ", ".join("%d: %d" % kv for kv in sorted(bych.items())))
        if errors:
            print("probe errors (%d): %s" % (len(errors), "; ".join(errors[:5])))
        if a.apply:
            byfile = {}
            for r in conv:
                byfile.setdefault(r["file"], []).append(r)
            for fn, rs in sorted(byfile.items()):
                apply_file(os.path.join(a.tree, "src", fn), rs)
                print("applied %s: %d" % (fn, len(rs)))
        if a.md:
            with open(a.md, "w", encoding="utf-8") as f:
                f.write("| file:line | env | rows | context | width/avail (pt) | action |\n")
                f.write("| --- | --- | --- | --- | --- | --- |\n")
                for r in cands:
                    act = ("skip (steps)" if r["skip"] and r.get("fits") else
                           "convert" if r.get("fits") else "too wide")
                    f.write("| %s:%d | %s | %d | %s | %s/%s | %s |\n" % (
                        r["file"], r["line"], r["env"], r["rows"], ",".join(r["context"]) or "-",
                        r.get("width_pt", "?"), r.get("avail_pt", "?"), act))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(recs, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
