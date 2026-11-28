"""Digit groups in the decimal-point build (copied from the Spanish tools/digit_groups_es.py by ID-P,
2026-11-26; the Spanish lesson: build_flags B1, 2026-11-25), and in the HTML of either build (ID-F,
2026-11-26, after the Indonesian build check B1).

The Indonesian edition never separates digit groups with a comma or a point: 15 000 (thin space),
never 15,000. In the Spanish book build of 2026-11-25 five English values written 15{,}000 printed as
"15,000" (12 places) and no gate check saw it. This check reads the PDF text per page (pdftotext) and fails on any
digit-comma-three-digits group (\\d,\\d{3} not followed by a digit). Run it on the decimal-point
build only: in the comma build "8,314" is a decimal comma.

--html DIR (either build): style_id.md R16 leaves four-digit integers ungrouped (1721), and the HTML
must print what the PDF prints. In the pilot build of 2026-11-26 the HTML's siunitx binding grouped
21 four-digit numbers (<mn>1 721</mn>) while the PDF printed 1721. This mode reads every page's MathML
numbers (<mn>) and its text outside formulas and fails on a four-digit integer part split by a space
(1 721, -1 721, 1 721,5). With --point it also fails on a comma group (15,000) in an <mn>.

ALLOW below lists the lines that may hold such a group, each with its reason: only verbatim English
quotations in the sources pages (a database field quoted as the source writes it), never a value
the book prints as its own.

Usage: python -I translations/id/tools/digit_groups_id.py <pdf>   (exit code 1 on any hit)
       python -I translations/id/tools/digit_groups_id.py --html <dir> [--point]
Needs pdftotext (MiKTeX or Git's mingw64) for the PDF mode.
"""
import glob
import html as htmllib
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
GROUP = re.compile(r"\d,\d{3}(?!\d)")
ALLOW = []   # the Spanish entry was for its data-sources page, which the pilot does not have
SP = "     "
# a four-digit integer part split as d<space>ddd, not part of a longer grouped number
FOUR = re.compile(r"(?<![\d%s,.])\d[%s]\d{3}(?![\d]|[%s]\d)" % (SP, SP, SP))
FOUR_TEXT = re.compile(r"(?<![\d%s,.])\d[    ]\d{3}(?![\d]|[%s]\d)" % (SP, SP))


def html_mode(d, point):
    pages = sorted(glob.glob(os.path.join(d, "*.html")))
    hits = 0
    for p in pages:
        h = open(p, encoding="utf-8").read()
        name = os.path.basename(p)
        for m in re.finditer(r"<mn\b[^>]*>([^<]*)</mn>", h):
            t = htmllib.unescape(m.group(1))
            if FOUR.search(t) or (point and GROUP.search(t)):
                hits += 1
                print("DIGIT GROUP HTML %s: <mn>%s</mn>" % (name, t))
        body = re.sub(r"<(script|style|math)\b.*?</\1>", " ", h, flags=re.S)
        body = htmllib.unescape(re.sub(r"<[^>]+>", " ", body))
        for m in FOUR_TEXT.finditer(body):
            hits += 1
            s = body[max(0, m.start() - 30):m.end() + 10].replace("\n", " ")
            print("DIGIT GROUP HTML %s (text): %s" % (name, s.strip()))
    print("digit_groups_id --html: %d pages, %d grouped four-digit numbers%s"
          % (len(pages), hits, " or comma groups" if point else ""))
    return 1 if hits else 0


def main(argv):
    if argv[:1] == ["--html"] and len(argv) in (2, 3):
        return html_mode(argv[1], "--point" in argv[2:])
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
    print("digit_groups_id: %d pages, %d comma groups%s"
          % (len(pages), hits, " (%d allowed quotations)" % allowed if allowed else ""))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
