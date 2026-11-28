"""Base forms for German index entries (translations/de; build tool).

Usage: python -I tools/index_forms.py [--report]      (run from translations/de)

A German \\term{...} is written in the form the sentence needs ("chemischen Austausch", "Spinechos"),
and \\term puts exactly that text into the index. This tool pairs, file by file, the German \\term
entries with the English ones they replace (same order, as the translator rules require), looks up the
English term in the locked term base (spec/termbase_de_book.md, columns English | German) and writes
build/gen/indexforms.tex with one \\opchemindexform{shown text}{index form} line wherever the shown text
differs from the term base's form. Both German builds read that file; \\term then indexes the term
base's form (opchem-de.sty, opchem-html-de.tex). An explicit index key or form written by the translator
(\\term[key]{...}, or \\opchemterm plus \\index) is never changed.
--report lists every German \\term whose text is not a term-base form, with the term-base form when
the pairing finds one, and counts them.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(os.path.dirname(os.path.dirname(HERE)), "book")
sys.stdout.reconfigure(encoding="utf-8")
TERM = re.compile(r"\\term(?:\[([^\]]*)\])?\{((?:[^{}]|\{[^{}]*\})*)\}")


def nocomment(t):
    return re.sub(r"(?<!\\)%.*", "", t)


def termbase():
    """{english (lowercase): german} from the term base tables; "a; b" pairs split when the counts agree."""
    out, german = {}, set()
    for line in open(os.path.join(HERE, "spec", "termbase_de_book.md"), encoding="utf-8"):
        if not line.startswith("| ") or line.startswith("| ---") or line.startswith("| Englisch"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        en, de = cells[0], re.sub(r"\s*\(.*?\)", "", cells[1])
        ens = [e.strip() for e in re.split(r"[;,/]", en) if e.strip()]
        des = [d.strip() for d in re.split(r"[;,/]", de) if d.strip()]
        for d in des:
            german.add(d.lower())
        if len(ens) == len(des):
            for e, d in zip(ens, des):
                out.setdefault(e.lower(), d)
        elif len(des) == 1:
            for e in ens:
                out.setdefault(e.lower(), des[0])
    return out, german


def inflection(shown, base):
    """True if base is the same words as shown with other endings only (erste -> erster,
    Aktivitätskoeffizienten -> Aktivitätskoeffizient), never a plural for a singular, a cut-off
    compound ("Verdampfungs-") or another term."""
    a, b = shown.split(), base.split()
    if len(a) != len(b) or base.endswith("-"):
        return False
    for x, y in zip(a, b):
        if x == y:
            continue
        k = 0
        while k < min(len(x), len(y)) and x[k].lower() == y[k].lower():
            k += 1
        if k < max(len(x), len(y)) - 3 or k < 3:
            return False
        if y[0].isupper() and len(y) > len(x) and y[k:] in ("en", "n", "e"):
            return False             # a noun made plural: keep the singular that is shown
    return True


# Index forms of inflected \term entries the term base has no row for, so that the pairing finds none
# (book build flags B19, 2026-11-22: checks/book_build.md "Entries still not in base form" and
# checks/book_build_flags.md B19). Shown text -> index form; written with the paired forms.
EXTRA = {
    "stöchiometrischen Koeffizienten": "stöchiometrischer Koeffizient",
    "unimolekularen": "unimolekular",
    "bimolekularen": "bimolekular",
    "erste Ficksche Gesetz": "erstes Ficksches Gesetz",
    "zweite Ficksche Gesetz": "zweites Ficksches Gesetz",
    "bindende Orbital": "bindendes Orbital",
    "stimulierten Emission": "stimulierte Emission",
    "Lambert-Beersche Gesetz": "Lambert-Beersches Gesetz",
    "sphärischen Kreisel": "sphärischer Kreisel",
    "symmetrischen Valenzschwingung": "symmetrische Valenzschwingung",
    "Freiheitsgrade": "Freiheitsgrad",     # Ch. 7.4 (phase rule); one headword with Ch. 22.5's subentry
}


def plain(s):
    return " ".join(re.sub(r"\\-|[{}]", "", s).split())


def main():
    tb, german = termbase()
    forms, report, pairs, mismatch = {}, [], 0, []
    for f in sorted(os.listdir(os.path.join(HERE, "src"))):
        en_path = os.path.join(BOOK, "src", f)
        if not f.endswith(".tex") or not os.path.exists(en_path):
            continue
        de = TERM.findall(nocomment(open(os.path.join(HERE, "src", f), encoding="utf-8").read()))
        en = TERM.findall(nocomment(open(en_path, encoding="utf-8").read()))
        if len(de) != len(en):
            mismatch.append("%s (%d German, %d English)" % (f, len(de), len(en)))
        for i, (key, text) in enumerate(de):
            if key:
                continue                          # the translator chose the index form
            shown = plain(text)
            if shown.lower() in german:
                continue                          # a term-base form
            base = None
            if len(de) == len(en):
                base = tb.get(plain(en[i][1]).lower())
                pairs += 1
            if base and base.lower() != shown.lower() and "$" not in shown and inflection(shown, base):
                forms[shown] = base
            report.append((f, shown, plain(en[i][1]) if len(de) == len(en) else "?", base or ""))
    for shown, base in EXTRA.items():
        forms.setdefault(shown, base)
    lines =["% Generated by translations/de/tools/index_forms.py from src/ and spec/termbase_de_book.md; "
             "do not edit.", "% \\opchemindexform{text as shown}{index form (term base)}"]
    for shown, base in sorted(forms.items()):
        lines.append("\\opchemindexform{%s}{%s}" % (shown, base))
    os.makedirs(os.path.join(HERE, "build", "gen"), exist_ok=True)
    with open(os.path.join(HERE, "build", "gen", "indexforms.tex"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    if "--report" in sys.argv:
        for r in report:
            print("%-24s %-40s <- %-36s %s" % r)
        for m in mismatch:
            print("term count differs:", m)
    print("index_forms: %d German \\term not in term-base form; %d mapped to a term-base form "
          "(build/gen/indexforms.tex); %d files with a different \\term count" % (len(report), len(forms), len(mismatch)))


main()
