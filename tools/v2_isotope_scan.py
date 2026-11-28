"""List every isotope prescript in the LaTeX sources that should become \\isotope{A}{X} (PC-335).

Usage:
  python -I tools/v2_isotope_scan.py [TREE] [--chapters 2,13,22] [--apply] [--md FILE]

TREE is a book tree with src/ (default: book). The book has one isotope macro since version 2
(OS decision 2026-11-15, built 2026-11-21 in opchem-print.sty and opchemhtml.sty.ltxml):
\\isotope{35}{Cl} is chlorine-35, the mass number a prescript of the element symbol, in text or
math. It gives one MathML <mmultiscripts> in both editions; the forms it replaces put the mass
number on an empty base ({}^{35}\\mathrm{Cl}, $^{35}$Cl) or, worse, on the atom before it
(\\mathrm{H}^{35}\\mathrm{Cl} reads "H to the 35, Cl").

Each site is classified:
  convert   an isotope; the proposed replacement is printed (and written with --apply)
  term      a term symbol such as {}^{2}\\mathrm{P}_{3/2} or {}^{3}\\mathrm{S}: the prescript is a
            multiplicity, smaller than the atomic number of an element of that symbol; left alone
  check     looks like an isotope but sits where a macro cannot go or the form is unusual: in alt
            text or a long description (write Unicode superscripts there, e.g. ³⁵Cl), in a
            heading (needs \\texorpdfstring), in \\term or \\index (needs a sort key), or a
            nuclide with an atomic-number subscript; the editor decides

Rule for isotope against term symbol: an isotope's mass number A is at least the atomic number Z of
its element (A >= Z); a term symbol's multiplicity 2S+1 is small and its letter (S, P, D, F, G, H,
I) is either no element (D, G) or an element with Z larger than the multiplicity (S 16, P 15,
F 9, I 53). Only H is both: {}^{1}H and {}^{2}H are taken as isotopes, but flagged "check" when
a J subscript follows.

--apply rewrites the "convert" sites in place (only in TREE; run it on a sandbox, never on book/)
and prints how many it changed per file. Comment lines are never changed.
"""
import argparse
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

Z = {s: i + 1 for i, s in enumerate(
    "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br "
    "Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho "
    "Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu".split())}
Z["D"] = None  # deuterium as a symbol never carries a mass number; D in a term symbol is L = 2

NUM = r"(?:\{(\d{1,3})\}|(\d))"          # ^{35} or ^5
ELEM_RM = r"\\(?:mathrm|text|textrm)\{([A-Z][a-z]?)([^{}]*)\}"   # \mathrm{Cl} or \mathrm{O_2}
PATTERNS = [
    # 1. a second isotope right after an atom: \mathrm{H}^{35}\mathrm{Cl}
    ("after-atom", re.compile(r"(\\(?:mathrm|text)\{[A-Za-z]+\}|[A-Z][a-z]?)\^" + NUM + ELEM_RM)),
    # 2a. a nuclide with its atomic number: {}^{14}_{6}\mathrm{C} (listed for a decision)
    ("nuclide", re.compile(r"(\{\})?\^" + NUM + r"_\{?\d{1,3}\}?" + ELEM_RM)),
    # 2. a math prescript on an empty base: {}^{35}\mathrm{Cl}, ^{35}\mathrm{Cl}
    ("math", re.compile(r"(\{\})?\^" + NUM + ELEM_RM)),
    # 3. text form: $^{35}$Cl, ${}^{35}$Cl, \textsuperscript{35}Cl
    ("text", re.compile(r"\$(?:\{\})?\^" + NUM + r"\$([A-Z][a-z]?)(?![a-z])")),
    ("textsup", re.compile(r"\\textsuperscript\{(\d{1,3})\}()([A-Z][a-z]?)(?![a-z])")),
]
CONTEXTS = [  # (macro, which arguments) where \isotope must not go or needs care
    (r"\\figimage(?:wide)?", (2, 3), "alt text or long description: write Unicode (e.g. ³⁵Cl)"),
    (r"\\figphoto(?:\[[^\]]*\])?", (2, 3), "alt text or long description: write Unicode (e.g. ³⁵Cl)"),
    (r"\\lookbackimage", (2,), "alt text: write Unicode (e.g. ³⁵Cl)"),
    (r"\\(?:sub)*section\*?", (1,), "heading: \\texorpdfstring{\\isotope{A}{X}}{...} for the bookmark"),
    (r"\\chapteropener", (2,), "chapter title: \\texorpdfstring needed"),
    (r"\\term(?:\[[^\]]*\])?", (1,), "index entry: add a sort key, \\term[chlorine-35]{...}"),
    (r"\\index", (1,), "index entry: sort key needed"),
]


def strip_comments(line):
    return re.sub(r"(?<!\\)%.*", "", line)


def arg_spans(text, start):
    """Spans (begin, end) of the brace groups that follow position start."""
    spans, i = [], start
    while i < len(text):
        while i < len(text) and text[i] in " \t\r\n":
            i += 1
        if i >= len(text) or text[i] != "{":
            break
        depth, j = 0, i
        while j < len(text):
            if text[j] == "\\":
                j += 2
                continue
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        spans.append((i, j))
        i = j + 1
    return spans


def special_regions(text):
    out = []
    for mac, which, why in CONTEXTS:
        for m in re.finditer(mac, text):
            spans = arg_spans(text, m.end())
            for k in which:
                if k <= len(spans):
                    out.append((spans[k - 1][0], spans[k - 1][1], why))
    return out


def classify(kind, mass, elem, rest, after):
    """'convert' | 'term' | 'check', with the replacement for convert/check."""
    z = Z.get(elem, 0)
    a = int(mass)
    if z is None or z == 0:
        return "term", None
    if a < z:
        return "term", None
    if elem == "H" and a <= 3 and re.match(r"\s*_\{?\s*\d+/\d+|\s*_\{?\\frac", after):
        return "check", None
    return "convert", None


def proposal(kind, m):
    if kind == "after-atom":
        prev, a1, a2, elem, rest = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        mass = a1 or a2
        tail = (r"\mathrm{%s}" % rest) if rest and not rest.startswith("_") else rest
        return mass, elem, rest, "%s\\isotope{%s}{%s}%s" % (prev, mass, elem, tail or "")
    if kind in ("math", "nuclide"):
        a1, a2, elem, rest = m.group(2), m.group(3), m.group(4), m.group(5)
        mass = a1 or a2
        tail = (r"\mathrm{%s}" % rest) if rest and not rest.startswith("_") else rest
        return mass, elem, rest, "\\isotope{%s}{%s}%s" % (mass, elem, tail or "")
    if kind == "text":
        mass = m.group(1) or m.group(2)
        return mass, m.group(3), "", "\\isotope{%s}{%s}" % (mass, m.group(3))
    mass = m.group(1)
    return mass, m.group(3), "", "\\isotope{%s}{%s}" % (mass, m.group(3))


def scan_file(path):
    raw = open(path, encoding="utf-8").read()
    # blank the comments (same length), so offsets match the file
    text = "\n".join(re.sub(r"(?<!\\)%.*", lambda c: " " * len(c.group(0)), ln) for ln in raw.split("\n"))
    regions = special_regions(text)
    taken, sites = [], []
    for kind, pat in PATTERNS:
        for m in pat.finditer(text):
            if any(s <= m.start() < e for s, e in taken):
                continue
            if kind in ("math", "nuclide") and not m.group(1):
                # ^{2}\mathrm{X} right after a symbol, digit or closing bracket is a power, not a prescript
                k = m.start() - 1
                while k >= 0 and text[k] in " \t":
                    k -= 1
                if k >= 0 and (text[k].isalnum() or text[k] in "})]"):
                    continue
            mass, elem, rest, new = proposal(kind, m)
            after = text[m.end():m.end() + 12]
            cls, _ = classify(kind, mass, elem, rest, after)
            if kind == "after-atom" and cls == "term":
                continue  # a power on a symbol (x^2\mathrm{...}), not a prescript
            why = ""
            for s, e, w in regions:
                if s < m.start() < e and cls == "convert":
                    cls, why = "check", w
            if kind == "nuclide" and cls == "convert":
                cls, why = "check", "nuclide with an atomic-number subscript; \\isotope has none"
            line = text.count("\n", 0, m.start()) + 1
            taken.append((m.start(), m.end()))
            sites.append({"line": line, "kind": kind, "class": cls, "old": m.group(0), "new": new,
                          "why": why, "start": m.start(), "end": m.end()})
    return raw, sorted(sites, key=lambda s: s["start"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tree", nargs="?", default="book")
    ap.add_argument("--chapters", default="")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--md", default="")
    args = ap.parse_args()
    src = os.path.join(args.tree, "src")
    if args.apply and os.path.normpath(os.path.abspath(args.tree)) == os.path.normpath(os.path.abspath("book")):
        raise SystemExit("--apply refuses to write into book/; run it on a sandbox")
    want = {int(c) for c in args.chapters.split(",") if c.strip()} if args.chapters else None
    files = sorted(glob.glob(os.path.join(src, "ch[0-9][0-9]*.tex")))
    out, totals = [], {"convert": 0, "term": 0, "check": 0}
    by_ch = {}
    for f in files:
        ch = int(os.path.basename(f)[2:4])
        if want and ch not in want:
            continue
        raw, sites = scan_file(f)
        if not sites:
            continue
        by_ch.setdefault(ch, []).append((f, sites))
        if args.apply:
            conv = [s for s in sites if s["class"] == "convert"]
            for s in reversed(conv):
                raw = raw[:s["start"]] + s["new"] + raw[s["end"]:]
            if conv:
                with open(f, "w", encoding="utf-8", newline="") as fh:
                    fh.write(raw)
                print("applied %3d  %s" % (len(conv), f))
    for ch in sorted(by_ch):
        n = {"convert": 0, "term": 0, "check": 0}
        for _, sites in by_ch[ch]:
            for s in sites:
                n[s["class"]] += 1
        for k in n:
            totals[k] += n[k]
        out.append("## Chapter %d: convert %d, check %d, term symbols left alone %d\n"
                   % (ch, n["convert"], n["check"], n["term"]))
        for f, sites in by_ch[ch]:
            for s in sites:
                if s["class"] == "term":
                    continue
                out.append("- `%s:%d` %s: `%s` -> `%s`%s" % (
                    os.path.basename(f), s["line"], s["class"], s["old"], s["new"],
                    (" (" + s["why"] + ")") if s["why"] else ""))
        out.append("")
    out.append("Total: convert %d, check %d, term symbols left alone %d"
               % (totals["convert"], totals["check"], totals["term"]))
    text = "\n".join(out)
    if args.md:
        with open(args.md, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# Isotope prescripts to convert to \\isotope (tools/v2_isotope_scan.py)\n\n" + text + "\n")
    print(text)


if __name__ == "__main__":
    main()
