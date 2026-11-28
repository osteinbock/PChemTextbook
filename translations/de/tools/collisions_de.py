"""Find the German word-order trap in a built PDF: two numbers, a unit and a number, or an equation
number and a formula standing side by side without a word between them ("bei 298 K 19,2 kJ",
"Gl. 7.8 0,400", "das Produkt RT 2,479 kJ"). A net for the language checkers, not a judge: it lists
candidates with their line, and some hits are fine (table rows, coordinates).

Usage: python -I translations/de/tools/collisions_de.py translations/de/de_ch07.pdf [more.pdf ...]
Needs pdftotext (MiKTeX or Git's mingw64). Orchestrator, 2026-11-22.
"""
import re
import subprocess
import sys
sys.stdout.reconfigure(encoding="utf-8")

NUM = r"[−\-]?\d+(?:[  ]\d{3})*(?:,\d+)?"
UNIT = r"(?:K|kJ|J|mol|bar|Pa|kPa|MPa|atm|s|min|h|nm|pm|cm|m|g|kg|L|mL|V|mV|eV|Hz|MHz|GHz|°C|%)"
PATTERNS = [
    ("unit then number", re.compile(r"(?<![\w,])" + NUM + r"\s?" + UNIT + r"(?:−1|−2|⁻¹|⁻²)?\s+" + NUM + r"(?=\s?(?:" + UNIT + r"|\b))")),
    ("equation number then formula or number", re.compile(r"(?<![\w])(?:Gl\.|Gleichung)\s+\d+\.\d+\s+(?![A-Za-zäöüßÄÖÜ]{2,})(?:[−\-]?\d|[A-Za-zΔαβγδεθλμνπρστφχψω�])")),
    ("section/figure number then number", re.compile(r"\b(?:Abschnitt|Abbildung|Tabelle|Beispiel)\s+\d+\.\d+\s+[−\-]?\d")),
    ("symbol then number", re.compile(r"(?<=[\s(])(?:[A-Z][a-z]?|[a-zΔ]|RT|kT|ΔH|ΔG|ΔS|ΔU)\s+" + NUM + r"\s?" + UNIT + r"\b")),
]


def scan(pdf):
    text = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"], capture_output=True).stdout
    text = text.decode("utf-8", errors="replace")
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for name, pat in PATTERNS:
            for m in pat.finditer(line):
                hits.append((i, name, line[max(0, m.start() - 40):m.end() + 25].strip()))
    return hits


if __name__ == "__main__":
    total = 0
    for pdf in sys.argv[1:]:
        hits = scan(pdf)
        total += len(hits)
        print("== %s: %d candidates" % (pdf, len(hits)))
        for i, name, line in hits:
            print("  line %d [%s]: %s" % (i, name, line))
    sys.exit(0)
