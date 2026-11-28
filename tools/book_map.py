"""Write work/book_map.md: what the written chapters of the book already contain, section by section.

Usage: python -I tools/book_map.py [book dir]      (default: book/; output: work/book_map.md)

For every chapter in src/book_body.tex whose sections are not all placeholders, in book order,
and for every real section (not "% PLACEHOLDER"): number, title and label; Key idea;
subsections; every numbered equation (label and the equation in short LaTeX); figures and
tables (label, first sentence of the caption); Worked examples, Derivations, Quick examples,
Math notes, Common misconceptions, In practice, A look back and Try it boxes (title, or the
first sentence where a box has no title); the terms it defines (\\term, \\opchemterm); the
registry entries its compute script names (species, materials, kinetics, nuclides, history);
and the number of practice items and challenges. Numbers (Eq. 2.4, Figure 10.2, P5.3) come from
book_print.aux of the last full print build; an item missing from it shows "?".
In the short text, \\val{key} (a computed value) is written #, and \\ref{label} as its number.
Regenerate at every chapter merge (OS, 2026-11-14: "all agents should be aware of the
existence and content of chapters 0-12").
"""
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, "book")
OUT = os.path.join(ROOT, "work", "book_map.md")
MARK = "% PLACEHOLDER"


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def strip_comments(s):
    return re.sub(r"(?<!\\)%.*", "", s)


def group(s, i, open_="{", close="}"):
    """Contents of the group whose opening brace is at s[i] (or the first one after i)."""
    while i < len(s) and s[i] in " \t\r\n":
        i += 1
    if i >= len(s) or s[i] != open_:
        return None, i
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == open_:
            depth += 1
        elif c == close:
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)


def args(s, cmd):
    """Every first argument of \\cmd{...} in s, in order."""
    out = []
    for m in re.finditer(r"\\%s\*?(?![A-Za-z])" % re.escape(cmd), s):
        g, _ = group(s, m.end())
        if g is not None:
            out.append(g)
    return out


# ---------------------------------------------------------------- labels and numbers
def aux_numbers(aux):
    out = {}
    if not os.path.exists(aux):
        return out
    for line in read(aux).splitlines():
        if line.startswith("\\newlabel{"):
            name, j = group(line, len("\\newlabel"))
            rest, _ = group(line, j)
            if rest is not None:
                num, _ = group(rest, 0)
                out[name] = num
    return out


NUM = {}


def num(label):
    return NUM.get(label, "?") if label else "?"


# ---------------------------------------------------------------- text cleaning
UNITS = {"kelvin": "K", "mole": "mol", "joule": "J", "kilo": "k", "mega": "M", "milli": "m",
         "micro": "µ", "nano": "n", "centi": "c", "per": "/", "litre": "L", "liter": "L",
         "bar": "bar", "pascal": "Pa", "second": "s", "metre": "m", "meter": "m", "gram": "g",
         "atm": "atm", "percent": "%", "hour": "h", "minute": "min", "watt": "W", "volt": "V",
         "newton": "N", "degreeCelsius": "°C", "electronvolt": "eV", "hertz": "Hz",
         "cubic": "cubic", "square": "square", "coulomb": "C", "ampere": "A", "day": "d"}


def units(u):
    words = re.findall(r"\\([A-Za-z]+)|([^\\\s{}]+)", u)
    out = []
    for w, lit in words:
        out.append(UNITS.get(w, w) if w else lit)
    s = " ".join(out)
    s = re.sub(r"\b(k|M|m|µ|n|c) (?=[A-Za-z])", r"\1", s)  # kilo joule -> kJ
    return s.replace(" / ", "/")


def replace_cmd(s, cmd, fn, nargs=1):
    """Replace \\cmd{a}{b}... (nargs groups) by fn(a, b, ...)."""
    out, pos = [], 0
    pat = re.compile(r"\\%s(?![A-Za-z])" % re.escape(cmd))
    while True:
        m = pat.search(s, pos)
        if not m:
            break
        j, parts = m.end(), []
        if cmd in ("SI", "si", "num") and j < len(s) and s[j] == "[":
            _, j = group(s, j, "[", "]")
        for _ in range(nargs):
            g, j = group(s, j)
            if g is None:
                break
            parts.append(g)
        if len(parts) < nargs:
            out.append(s[pos:m.end()])
            pos = m.end()
            continue
        out.append(s[pos:m.start()])
        out.append(fn(*parts))
        pos = j
    out.append(s[pos:])
    return "".join(out)


def prose(s):
    """LaTeX prose -> short plain text (math kept as $...$)."""
    s = strip_comments(s)
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = replace_cmd(s, "val", lambda k: "#")
    s = replace_cmd(s, "SI", lambda a, u: "%s %s" % (a, units(u)), 2)
    s = replace_cmd(s, "si", lambda u: units(u))
    s = replace_cmd(s, "num", lambda a: a)
    s = replace_cmd(s, "ref", lambda k: num(k))
    s = replace_cmd(s, "texorpdfstring", lambda a, b: a, 2)
    for c in ("textit", "textbf", "emph", "term", "opchemterm", "textup", "mbox", "text",
              "textsf", "textrm", "index"):
        s = replace_cmd(s, c, (lambda a: "") if c == "index" else (lambda a: a))
    s = s.replace("~", " ").replace("---", "—").replace("--", "–").replace("\\%", "%")
    s = re.sub(r"\\(enspace|quad|qquad|noindent|par|smallskip|medskip|centering|,|;|!| )(?![A-Za-z])",
               " ", s)
    s = s.replace("\\\\", " ")
    return " ".join(s.split())


ABBR = {"Eq", "Eqs", "Fig", "Figs", "e.g", "i.e", "vs", "approx", "Sect", "No", "cf", "al", "St",
        "Dr", "Mr", "ca", "Ref", "U.S", "U.K", "Jr", "Prof", "Vol"}


def first_sentence(s, limit=170):
    depth, math = 0, False
    for i, c in enumerate(s):
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == "$" and (i == 0 or s[i - 1] != "\\"):
            math = not math
        elif c in ".?!" and depth == 0 and not math:
            nxt = s[i + 1:i + 3]
            ends = nxt == "" or (nxt[0] == " " and (len(nxt) < 2 or nxt[1].isupper()
                                                    or nxt[1] in "($"))
            word = re.findall(r"[\w.]+$", s[:i])
            if ends and not (c == "." and word and word[0].rstrip(".") in ABBR):
                s = s[:i + 1]
                break
    return clip(s, limit)


def clip(s, limit):
    s = s.strip()
    return s if len(s) <= limit else s[:limit - 1].rstrip() + "…"


def short_math(s, limit=120):
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = re.sub(r"\\(notag|nonumber)(?![A-Za-z])", "", s)
    s = replace_cmd(s, "val", lambda k: "#")
    s = re.sub(r"\\begin\{(split|aligned)\}|\\end\{(split|aligned)\}", "", s)
    s = s.replace("&", "")
    s = re.sub(r"\\(quad|qquad)(?![A-Za-z])", " ", s)
    s = s.replace("\\\\", " ")
    s = " ".join(s.split()).strip().rstrip(",.;").strip()
    s = re.sub(r"\\[,;!]\s*$", "", s).strip()
    return clip(s, limit)


def split_rows(s):
    """Rows of an align-like body, split at top-level \\\\."""
    rows, depth, start, i = [], 0, 0, 0
    while i < len(s):
        c = s[i]
        if c == "\\" and s[i + 1:i + 2] == "\\" and depth == 0:
            rows.append(s[start:i])
            i += 2
            start = i
            continue
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        i += 1
    rows.append(s[start:])
    return [r for r in rows if r.strip()]


# ---------------------------------------------------------------- one section
ITEMS = ("equation", "align", "gather", "multline", "figure", "figure*", "table", "table*",
         "example", "derivation", "quick", "misconception", "mathnote", "practice", "lookback")
BOX = {"example": "Example", "derivation": "Derivation", "quick": "Quick example",
       "misconception": "Misconception", "mathnote": "Math note", "practice": "In practice",
       "lookback": "A look back"}


def environments(s):
    """(position, name, body) of every item environment, in order (nested ones too)."""
    out = []
    pat = re.compile(r"\\begin\{(%s)\}" % "|".join(re.escape(n) for n in ITEMS))
    for m in pat.finditer(s):
        name = m.group(1)
        end = s.find("\\end{%s}" % name, m.end())
        out.append((m.start(), name, s[m.end():end if end >= 0 else len(s)]))
    return out


def equations(name, body):
    """[(label or None, short LaTeX)] of the numbered equations of one environment."""
    if name == "equation":
        lab = re.findall(r"\\label\{([^}]*)\}", body)
        return [(lab[0] if lab else None, short_math(body))]
    out, acc = [], []
    for row in split_rows(body):
        acc.append(row)
        lab = re.findall(r"\\label\{([^}]*)\}", row)
        if lab:
            out.append((lab[0], short_math(" ".join(acc))))
            acc = []
        elif re.search(r"\\(notag|nonumber)(?![A-Za-z])", row):
            continue
        else:
            out.append((None, short_math(" ".join(acc))))
            acc = []
    return out


def registry_keys(script, data):
    if not os.path.exists(script):
        return {}
    code = read(script)
    lits = set(re.findall(r"[\"']([^\"'\\\n]{1,60})[\"']", code))
    # one-letter keys (atoms C, H, O) only where read as species("C", ...) or ["species"]["C"]:
    # elsewhere such strings are usually coefficient names (Shomate A-H) or plot labels
    lits = {k for k in lits if len(k) > 1 or re.search(
        r"species\(\s*[\"']%s[\"']|\[\"species\"\]\[[\"']%s[\"']" % (re.escape(k), re.escape(k)), code)}
    out = {}
    for grp in ("species", "materials", "kinetics", "nuclides", "history"):
        keys = sorted(k for k in lits if k in data.get(grp, {}) and not k.startswith("_"))
        if keys:
            out[grp] = keys
    return out


def section_map(path, practice, script, data):
    raw = read(path)
    s = strip_comments(raw)
    title = args(s, "section")[0]
    m = re.search(r"\\section\*?\{", s)
    lab = re.match(r"\s*\\label\{([^}]*)\}", s[group(s, m.end() - 1)[1]:])
    label = lab.group(1) if lab else None
    lines = ["### %s %s `%s`" % (num(label), prose(title), label)]
    ki = args(s, "keyidea")
    if ki:
        lines.append("Key idea: " + prose(ki[0]))
    subs = args(s, "subsection")
    if subs:
        lines.append("Subsections: " + "; ".join(prose(x) for x in subs))
    eqs, figs, boxes = [], [], []
    for pos, name, body in environments(s):
        if name in ("equation", "align", "gather", "multline"):
            for lab_, tex in equations(name, body):
                eqs.append("- Eq. %s `%s`: `%s`" % (num(lab_), lab_ or "no label", tex))
        elif name.startswith(("figure", "table")):
            cap = args(body, "caption")
            labs = re.findall(r"\\label\{([^}]*)\}", body)
            kind = "Figure" if name.startswith("figure") else "Table"
            figs.append("- %s %s `%s`: %s" % (kind, num(labs[0] if labs else None),
                                              labs[0] if labs else "no label",
                                              first_sentence(prose(cap[0])) if cap else ""))
        else:
            labs = re.findall(r"\\label\{([^}]*)\}", body)
            if name in ("example", "derivation", "practice", "lookback"):
                t, _ = group(body, 0)
                text = prose(t or "")
            elif name == "misconception":
                it = args(body, "textit")
                text = first_sentence(prose(it[0] if it else body), 140)
            else:
                text = first_sentence(prose(body), 140)
            ref = (" %s `%s`" % (num(labs[0]), labs[0])) if labs and name in ("example",
                                                                               "derivation") else ""
            boxes.append("- %s%s: %s" % (BOX[name], ref, text))
    for name, _ in [(n, 0) for n in args(s, "tryit")]:
        boxes.append("- Try it (web): %s" % name)
    lines += eqs + figs + boxes
    terms = []
    for t in args(s, "term") + args(s, "opchemterm"):
        t = prose(t)
        if t not in terms:
            terms.append(t)
    if terms:
        lines.append("Terms: " + ", ".join(terms))
    reg = registry_keys(script, data)
    if reg:
        lines.append("Registry: " + "; ".join("%s %s" % (g, ", ".join(k)) for g, k in reg.items()))
    if os.path.exists(practice):
        p = strip_comments(read(practice))
        lines.append("Practice: %d items, %d challenges" % (len(re.findall(r"\\practiceitem\{", p)),
                                                           len(re.findall(r"\\challengeitem\{", p))))
    return lines


def main():
    src = os.path.join(BOOK, "src")
    aux = os.path.join(BOOK, "book_print.aux")
    NUM.update(aux_numbers(aux))
    with open(os.path.join(BOOK, "registry", "data.json"), encoding="utf-8") as f:
        data = json.load(f)
    body = strip_comments(read(os.path.join(src, "book_body.tex")))
    chapters = [int(c) for c in re.findall(r"\\input\{src/ch(\d\d)\}", body)]
    stamp = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(aux))) \
        if os.path.exists(aux) else "missing"
    out = ["# Book map: what the book already contains",
           "",
           "Generated by `python -I tools/book_map.py` from `book/src` on %s; numbers from "
           "`book/book_print.aux` (%s). Do not edit; regenerate at every chapter merge."
           % (time.strftime("%Y-%m-%d %H:%M"), stamp),
           "",
           "Read this first. Open the sections you build on in `book/src`; cite them by label "
           "(`Section~\\ref{sec-...}`, `Eq.~\\ref{eq-...}`), never teach them again, and never "
           "reuse an earlier section's worked example. In the short forms, `#` is a computed "
           "value (`\\val{...}`) and a reference prints as its number. Registry lines list the "
           "data entries a section's script names (species by formula).",
           ""]
    nsec = 0
    for c in chapters:
        cc = "ch%02d" % c
        cf = os.path.join(src, cc + ".tex")
        if not os.path.exists(cf):
            continue
        stems = re.findall(r"\\input\{src/(%s_\d\d)\}" % cc, read(cf))
        real = [st for st in stems if os.path.exists(os.path.join(src, st + ".tex"))
                and MARK not in read(os.path.join(src, st + ".tex"))[:400]]
        if not real:
            continue
        op = os.path.join(src, cc + "_opener.tex")
        title = ""
        if os.path.exists(op):
            a = strip_comments(read(op))
            m = re.search(r"\\chapteropener\s*\{[^}]*\}", a)
            if m:
                title = prose(group(a, m.end())[0] or "")
        out += ["## Chapter %d %s" % (c, title), ""]
        for st in real:
            script = os.path.join(BOOK, "compute", cc, st + ".py")
            out += section_map(os.path.join(src, st + ".tex"),
                               os.path.join(src, st + "_practice.tex"), script, data)
            out.append("")
            nsec += 1
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("book map: %d sections, %d lines -> %s" % (nsec, len(out), OUT))


main()
