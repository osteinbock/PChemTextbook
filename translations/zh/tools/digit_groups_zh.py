"""Digit groups in the decimal-point build (the Spanish estilo_es.md R14; build_flags B1, 2026-11-25).

Spanish never separates digit groups with a comma or a point: 15 000 (thin space), never 15,000.
In the book build of 2026-11-25 five English values written 15{,}000 printed as "15,000" (12 places)
and no gate check saw it. This check reads the PDF text per page (pdftotext) and fails on any
digit-comma-three-digits group (\\d,\\d{3} not followed by a digit). Run it on the decimal-point
build only: in the comma build "8,314" is a decimal comma.

ALLOW below lists the lines that may hold such a group, each with its reason: only verbatim English
quotations in the sources pages (a database field quoted as the source writes it), never a value
the book prints as its own.

Usage: python -I translations/zh/tools/digit_groups_zh.py <pdf>   (exit code 1 on any hit)
Needs pdftotext (MiKTeX or Git's mingw64).
"""
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
GROUP = re.compile(r"\d,\d{3}(?!\d)")
ALLOW = [
    (re.compile(r"campo Range “Water: 2,120; bacteria"),
     "sources page: BioNumbers BNID 115123 range field quoted verbatim (English citation, "
     "book/registry/data.json), not a value of the book; the words before it Spanish since 2.1.1"),
]


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    raw = subprocess.run(["pdftotext", "-enc", "UTF-8", argv[0], "-"], capture_output=True).stdout
    pages = raw.decode("utf-8", errors="replace").split("\f")
    hits = allowed = 0
    for n, page in enumerate(pages, 1):
        for line in page.splitlines():
            if not GROUP.search(line):
                continue
            if any(a.search(line) for a, _ in ALLOW):
                allowed += 1
                continue
            hits += 1
            print("DIGIT GROUP PDF p. %d: %s" % (n, line.strip()[:160]))
    print("digit_groups_zh: %d pages, %d comma groups%s"
          % (len(pages), hits, " (%d allowed quotations)" % allowed if allowed else ""))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
