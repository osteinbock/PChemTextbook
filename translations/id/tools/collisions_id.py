"""Find two numbers, a unit and a number, or a reference number and a formula standing side by side
without a word between them ("a 298 K 19.2 kJ", "ecuación 7.8 0.400", "figura 10.3 2.5"), in a
built PDF. A net for the language checkers, not a judge: it lists candidates with their line; some
hits are fine (table rows, coordinates).
From the German tools/collisions_de.py (2026-11-22; build agent 2026-11-23). Indonesian reference words
checked on the pilot PDFs by the infrastructure agent of the full Indonesian run, 2026-11-24: the
words the translators write before \\ref (estilo_es.md R32: lowercase, in full, "ec." only in
parentheses) are sección/secciones, ecuación/ecuaciones, ec., figura(s), tabla(s), ejemplo(s),
deducción, capítulo, and the item labels P10.4 / R10.2; --words counts them in the PDF text, so a
reference word the patterns miss shows up as a word with many numbers but no pattern.

Usage: python -I translations/id/tools/collisions_id.py [--words] es_fix10_04.pdf [more.pdf ...]
Needs pdftotext (MiKTeX or Git's mingw64).
"""
import collections
import re
import subprocess
import sys
sys.stdout.reconfigure(encoding="utf-8")

NUM = r"[−\-]?\d+(?:[  ]\d{3})*(?:[.,]\d+)?"
UNIT = r"(?:K|kJ|J|mol|bar|Pa|kPa|MPa|atm|s|min|h|nm|pm|cm|m|g|kg|L|mL|V|mV|eV|Hz|MHz|GHz|°C|%)"
EQ = r"(?:ec\.|[Ee]cuaci[oó]n(?:es)?)"
REF = (r"(?:[Ss]ecci[oó]n(?:es)?|[Ff]iguras?|[Tt]ablas?|[Ee]jemplos?|[Dd]educci[oó]n(?:es)?|"
       r"[Ee]jemplo breve)")
LETTERS = r"[A-Za-záéíóúñÁÉÍÓÚÑ]"
PATTERNS = [
    ("unit then number", re.compile(r"(?<![\w,])" + NUM + r"\s?" + UNIT + r"(?:−1|−2|⁻¹|⁻²)?\s+" + NUM + r"(?=\s?(?:" + UNIT + r"|\b))")),
    ("equation number then formula or number", re.compile(r"(?<![\w])" + EQ + r"\s+\(?\d+\.\d+\)?\s+(?!" + LETTERS + r"{2,}|[aeouy]\s)(?:[−\-]?\d|[A-Za-zΔαβγδεθλμνπρστφχψω�])")),
    ("section/figure number then number", re.compile(r"\b" + REF + r"\s+\d+\.\d+\s+[−\-]?\d")),
    ("chapter number then number", re.compile(r"\b[Cc]ap[ií]tulos?\s+\d+\s+[−\-]?\d")),
    ("item number then number", re.compile(r"(?<![\w.])[PR]\d+\.\d+\s+[−\-]?\d")),
    ("symbol then number", re.compile(r"(?<=[\s(])(?:[A-Z][a-z]|[B-DF-NP-TV-XZ]|[b-df-np-tv-xzΔ]|RT|kT|ΔH|ΔG|ΔS|ΔU)\s+" + NUM + r"\s?" + UNIT + r"\b")),
]
# (one-letter Indonesian words a, e, o, u, y, also capitalized at a sentence start, are not symbols:
# "a 298 K 19.2 kJ" is caught by the
# unit pattern, "a 298 K" alone is Indonesian)
# a word right before a number of the form N.N (a cross-reference), to check the reference words
REFWORD = re.compile(r"(" + LETTERS + r"+\.?)\s+\(?\d+\.\d+\b")
KNOWN = re.compile(r"^(?:" + EQ + "|" + REF + r"|[Cc]ap[ií]tulos?)$")


def text_of(pdf):
    out = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"], capture_output=True).stdout
    return out.decode("utf-8", errors="replace")


def scan(text):
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for name, pat in PATTERNS:
            for m in pat.finditer(line):
                hits.append((i, name, line[max(0, m.start() - 40):m.end() + 25].strip()))
    return hits


def words(text):
    """Words before an N.N number: the reference words the patterns know, and the others."""
    c = collections.Counter(m.group(1) for m in REFWORD.finditer(text))
    known = {w: n for w, n in c.items() if KNOWN.match(w)}
    other = {w: n for w, n in c.items() if not KNOWN.match(w) and n >= 2}
    return known, other


if __name__ == "__main__":
    show_words = "--words" in sys.argv
    total = 0
    for pdf in [a for a in sys.argv[1:] if a != "--words"]:
        text = text_of(pdf)
        hits = scan(text)
        total += len(hits)
        print("== %s: %d candidates" % (pdf, len(hits)))
        for i, name, line in hits:
            print("  line %d [%s]: %s" % (i, name, line))
        if show_words:
            known, other = words(text)
            print("  reference words the patterns know: " + ", ".join("%s %d" % kv for kv in sorted(known.items())))
            print("  other words before N.N (twice or more): " + ", ".join("%s %d" % kv for kv in
                                                                         sorted(other.items(), key=lambda kv: -kv[1])))
    sys.exit(0)
