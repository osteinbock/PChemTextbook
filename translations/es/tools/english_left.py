"""Find English left in a built Spanish edition: the print PDF (text per page) and the HTML folder
(page text, long descriptions, alt and aria-label attributes). Written 2026-11-24 after the pilot,
where the openers of Chapters 14 and 25 stayed English and no gate failed (OS, 2026-11-24).

Two checks. (1) A *segment* (a sentence, or a heading or caption line) is reported when it holds
three or more English function words (STOP below, counted as occurrences). Words that are also
Spanish words are left out of STOP, so Spanish text cannot reach the threshold through them
(EXCLUDED documents why). (2) A title of the English book (chapteropener, opchempart, section,
subsection and box titles; plain text, two words or more) found verbatim on a page or in an HTML
file: titles have too few function words for (1).

Skipped, because they are not running text or are English on purpose:
  - HTML: <script>, <style>, <math> (MathML and its LaTeX alttext), and every element with
    lang="en..." (the \\en{...} spans, WCAG 3.1.2); in <pre>/<code> (Try it code) only the comment
    text after "#" is scanned, since code keywords (for, in, and, not, is) are English by design.
  - PDF: the tagged structure is not read (pdftotext gives plain text), so the words inside \\en{...}
    in translations/es/src/*.tex are collected and removed from the page text before counting.
  - Hits matching a line of the allowlist (--allow FILE; default translations/es/checks/english_allow.txt):
    each line "regex | reason", searched in the hit segment; "#" lines are comments; a line without a
    reason is an error.

Usage: python -I translations/es/tools/english_left.py <pdf> <html_dir> [--allow FILE] [--max N]
       (either argument may be "-" to skip it). Exit code 1 if any hit is not on the allowlist.
Needs pdftotext (MiKTeX or Git's mingw64).
"""
import glob
import os
import re
import subprocess
import sys
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ES = os.path.dirname(HERE)

# English function words that are not Spanish words (lowercase; matched case-insensitively).
STOP = set("""
the and of is are was were be been being which that with for from this these those its it by as an
at on to or not have had can could would should will shall may might must do does did than then
when where while there their they them we our you your he she his her him who whom whose what
how why if but into onto upon about between through over under after before because since such
each every both either neither only also very more most less least other another same any some
all nor just even though although whether here once again above below off out up down
""".split())
# Left out on purpose (Spanish words, or symbols and subscripts in the extracted PDF math):
EXCLUDED = {
    "a": "Spanish preposition", "no": "Spanish negation", "has": "Spanish verb (haber)",
    "he": "Spanish verb (haber)", "me": "Spanish pronoun", "son": "Spanish verb (ser)",
    "e": "Spanish conjunction", "o": "Spanish conjunction", "u": "Spanish conjunction",
    "en": "Spanish preposition", "con": "Spanish preposition", "un": "Spanish article",
    "us": "kept out: rare in English text, appears as microsecond unit (us) in extracted text",
    "in": "kept out: subscript in [J]_in and units (in.) in extracted math; 'in' alone also Latin (in vitro)",
    "so": "kept out: rare as a function word, appears in E_so (spin-orbit) subscripts",
    "i": "imaginary unit", "s": "unit second", "m": "unit meter",
    "one": "kept out: number word, rare signal alone",
}
for w in EXCLUDED:
    STOP.discard(w)

WORD = re.compile(r"[A-Za-zÀ-ÿ'’]+")


# Element symbols that are also English function words when capitalized (3He, As, In, At, Be, No):
# written with a capital they are counted as symbols, not words.
ELEMENTS = {"He", "As", "In", "At", "Be", "No", "Os", "I"}


# URLs, also a URL's second line in the PDF (a file name with _ & =), are not text
URL = re.compile(r"\S*(?:https?:\s?//|www\.|doi:)\S*|\S*\w[_&=]\w\S*")


def en_count(seg):
    n = 0
    seg = URL.sub(" ", seg)            # a URL is not text (File:Reflections_on_the_Motive_Power_of_Heat)
    for w in WORD.findall(seg):
        if w.isupper() and len(w) > 1:      # acronyms (IS, AN, ON as labels) are not function words
            continue
        if w in ELEMENTS:
            continue
        if w.lower() in STOP:
            n += 1
    return n


def segments(text):
    """Split running text into sentences; a line ending without punctuation that is followed by a
    capitalized line (a heading or a label) closes a segment as well."""
    text = re.sub(r"-\n(?=[a-záéíóúñ])", "", text)           # hyphenation at line ends
    out, cur = [], []
    lines = text.split("\n")
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            if cur:
                out.append(" ".join(cur)); cur = []
            continue
        cur.append(s)
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        if not re.search(r"[,;(\-–—]$|\b(?:de|la|el|y|the|of|and|a|en)$", s) and nxt[:1].isupper() and len(s) < 90:
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    segs = []
    for block in out:
        segs += [p.strip() for p in re.split(r"(?<=[.!?;:])\s+(?=[A-ZÁÉÍÓÚÑ¿¡“(])", block) if p.strip()]
    return segs


# between two words of a tagged span: non-word characters, or a page break with up to three words
# of page number and running head on each side of it
GAP = r"\W*(?:(?:\w+\W*){0,3}?\f\W*(?:\w+\W*){0,3}?)?"


def tex_text(s):
    """The printed text of a TeX span, roughly (for matching it in pdftotext output)."""
    s = re.sub(r"\\url\{([^{}]*)\}", r"\1", s)
    s = s.replace("``", "“").replace("''", "”").replace("---", "—").replace("--", "–").replace("~", " ")
    s = re.sub(r"\\([&%#$_])", r"\1", s)
    s = re.sub(r"\\[A-Za-z]+\*?", " ", s)
    return " ".join(s.replace("{", "").replace("}", "").split())


def en_spans():
    """Text inside \\en{...} in the Spanish sources and in the generated pages (<build>/gen/*.tex:
    back matter, image credits, data sources), tagged English, removed from the PDF text before
    counting. Returned as patterns that allow a line break (or a hyphenation) between words, since
    pdftotext breaks long spans over lines (infrastructure agent, 2026-11-24)."""
    spans = set()
    files = glob.glob(os.path.join(ES, "src", "*.tex"))
    for b in ("build", "build_comma"):
        files += glob.glob(os.path.join(ES, b, "gen", "*.tex"))
    for f in files:
        t = open(f, encoding="utf-8").read()
        for m in re.finditer(r"\\en\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}", t):
            s = tex_text(m.group(1))
            if s:
                spans.add(s)
    # the span's words in order, anything but letters and digits between them: pdftotext breaks
    # URLs and lines with spaces ("10. 1021", "https: //") and may drop a dash ("1125–1166")
    # A long span (a citation) is also matched in pieces of five words: pdftotext's column order can
    # put other text inside it, and then the pieces before and after still go (a leftover of a few
    # words holds too few function words to count).
    pats = []
    for s in sorted(spans, key=len, reverse=True):
        words = re.findall(r"\w+", s)
        if not words:
            continue
        pats.append((words[0], re.compile(GAP.join(re.escape(w) for w in words))))
        if len(words) > 8:
            for i in range(0, len(words), 5):
                piece = words[i:i + 5] if len(words) - i >= 7 else words[i:]
                pats.append((piece[0], re.compile(GAP.join(re.escape(w) for w in piece))))
                if piece is words[i:] or len(words) - i < 7:
                    break
    return pats


TITLE = re.compile(r"\\(?:chapteropener\{\d+\}|opchempart|(?:sub)*section\*?|begin\{[a-z]+\})\{([^{}$\\%]+)\}")


def english_titles():
    """Plain-text titles of the English book (chapters, parts, sections, subsections, boxes) with at
    least two words: a title has too few function words for the count, so an untranslated one (the
    pilot's 'Wavefunctions, operators, and measurement') is found by exact match instead."""
    root = os.path.dirname(os.path.dirname(ES))
    titles = set()
    for f in glob.glob(os.path.join(root, "book", "src", "*.tex")):
        for m in TITLE.finditer(open(f, encoding="utf-8").read()):
            t = norm(m.group(1).replace("--", "–").replace("~", " "))
            if len(t.split()) >= 2:
                titles.add(t)
    return sorted(titles, key=len, reverse=True)


def norm(s):
    s = re.sub(r"-\n(?=[a-záéíóúñ])", "", s)
    return re.sub(r"\s+", " ", s).strip()


def title_hits(where, text, titles):
    t = norm(text)
    return [(where, "English title", x) for x in titles if x in t]


def scan_pdf(pdf, spans, titles):
    raw = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"], capture_output=True).stdout
    whole = raw.decode("utf-8", errors="replace")
    whole = re.sub(r"-\n(?=[a-záéíóúñ])", "", whole)           # hyphenation at line ends
    # tagged English is removed from the whole text, so that a span running over a page break
    # (with the page number and running head between its words) is found; the page breaks stay
    for first, sp in spans:
        if first in whole:
            whole = sp.sub(lambda m: " " + "\f" * m.group(0).count("\f"), whole)
    pages = whole.split("\f")
    hits = []
    for p, text in enumerate(pages, 1):
        where = "%s p.%d" % (os.path.basename(pdf), p)
        hits += title_hits(where, text, titles)
        for seg in segments(text):
            if en_count(seg) >= 3:
                hits.append((where, "text", seg))
    return hits


class Extract(HTMLParser):
    SKIP = {"script", "style", "math"}
    BLOCK = {"p", "div", "li", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6", "figcaption", "caption",
             "summary", "dt", "dd", "title", "br", "tr", "section", "article", "nav", "header", "footer",
             "span"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []        # (tag, skip, code)
        self.buf = []
        self.attrs = []

    def skipping(self):
        return any(s for _, s, _ in self.stack)

    def coding(self):
        return any(c for _, _, c in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        skip = tag in self.SKIP or (a.get("lang") or "").lower().startswith("en")
        if not self.skipping() and not skip:
            for k in ("alt", "aria-label"):
                if a.get(k):
                    self.attrs.append((k, a[k]))
        if tag in ("img", "br", "meta", "link", "input", "hr", "col", "source", "area", "wbr"):
            if tag == "br":
                self.buf.append("\n")
            return
        if tag in self.BLOCK and tag != "span":
            self.buf.append("\n")
        self.stack.append((tag, skip, tag in ("pre", "code")))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        if tag in self.BLOCK and tag != "span":
            self.buf.append("\n\n")

    def handle_data(self, data):
        if self.skipping():
            return
        if self.coding():
            for line in data.split("\n"):
                if "#" in line:
                    self.buf.append("\n" + line.split("#", 1)[1] + "\n")
            return
        self.buf.append(data)


def scan_html(d, titles):
    hits = []
    for f in sorted(glob.glob(os.path.join(d, "*.html"))):
        x = Extract()
        x.feed(open(f, encoding="utf-8", errors="replace").read())
        name = os.path.basename(f)
        text = re.sub(r"[ \t\r]+", " ", "".join(x.buf))
        hits += title_hits(name, text, titles)
        for seg in segments(text):
            if en_count(seg) >= 3:
                hits.append((name, "text", seg))
        for k, v in x.attrs:
            for seg in segments(v):
                if en_count(seg) >= 3:
                    hits.append((name, k, seg))
    return hits


def load_allow(path):
    rules = []
    if not path or not os.path.exists(path):
        return rules
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if " | " not in line or not line.split(" | ", 1)[1].strip():
            sys.exit("allowlist %s line %d has no reason: %r" % (path, n, line))
        pat, reason = line.split(" | ", 1)
        rules.append((re.compile(pat.strip()), reason.strip()))
    return rules


def main(argv):
    allow = os.path.join(ES, "checks", "english_allow.txt")
    maxshow = 60
    args = []
    i = 0
    while i < len(argv):
        if argv[i] == "--allow":
            allow = argv[i + 1]; i += 2
        elif argv[i] == "--max":
            maxshow = int(argv[i + 1]); i += 2
        else:
            args.append(argv[i]); i += 1
    if len(args) != 2:
        sys.exit(__doc__)
    pdf, html = args
    rules = load_allow(allow)
    hits = []
    titles = english_titles()
    if pdf != "-":
        hits += scan_pdf(pdf, en_spans(), titles)
    if html != "-":
        hits += scan_html(html, titles)
    bad, ok = [], []
    for h in hits:
        r = next((r for r in rules if r[0].search(h[2])), None)
        (ok if r else bad).append((h, r))
    for (where, kind, seg), _ in bad[:maxshow]:
        print("ENGLISH LEFT  %s [%s]: %s" % (where, kind, seg[:220]))
    if len(bad) > maxshow:
        print("... and %d more" % (len(bad) - maxshow))
    for (where, kind, seg), r in ok:
        print("allowed       %s [%s]: %s  (%s)" % (where, kind, seg[:120], r[1]))
    per = {}
    for (where, _, _), _ in bad:
        k = where.split(" p.")[0]
        per[k] = per.get(k, 0) + 1
    print("English left: %d hits (%s), %d allowed" % (len(bad), ", ".join("%s %d" % kv for kv in per.items()) or "none", len(ok)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
