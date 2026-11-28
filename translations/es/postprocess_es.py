"""Spanish pass over the HTML pages, run after the English postprocess_html.py (translations/es).
Copied from the German postprocess_de.py (2026-11-22) and adapted by the build agent, 2026-11-23.

Usage: python -I translations/es/postprocess_es.py <html dir> [--fallbacks FILE]

The English post-processor (book/postprocess_html.py, unchanged) matches some English words that
LaTeXML or the binding writes (Chapter N, Before you start.), so the Spanish HTML keeps those until
it has run. This pass then
- sets the page language to Spanish (lang="es", strings_es.LANG_HTML); running text hyphenates
  (CSS), headings do not (estilo_es.md R30) and may break a long word instead of widening a 320 px page;
- gives the English words that \\en marks (class opchem-en) lang="en" (WCAG 3.1.2; R54);
- replaces the interface words (strings_es.HTML_UI) and the words the English binding hard-codes
  (Key idea, box labels Derivation and Example), in text and in title attributes;
- comma build only (OPCHEM_ES_COMMA=1): joins a decimal number that LaTeXML's siunitx writes as
  <mn>340</mn><mo>,</mo><mn>7</mn> into one <mn>340,7</mn>, and writes the numbers of the figure
  data tables with a decimal comma (the CSV files keep the point, R15); both builds use a true minus;
- index page: letter groups with headings (Símbolos, Números, A to Z; accents fold to the base letter,
  ñ after n).
Any English interface word left in text or in a title, aria-label or alt attribute fails the pass,
unless English source files are in the build (--fallbacks): then they are counted.
"""
import glob
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strings_es as S  # noqa: E402
# original titles of data sources in another language than English (French), printed untagged:
# not English left (backmatter/strings_sources.py, 2.1.1)
sys.path.insert(0, os.path.join(HERE, "backmatter"))
try:
    from strings_sources import SOURCES_NOT_ENGLISH  # noqa: E402
except ImportError:
    SOURCES_NOT_ENGLISH = []

sys.stdout.reconfigure(encoding="utf-8")
DIR = sys.argv[1]
CSS = ('<style>/* Spanish edition (postprocess_es.py) */ .ltx_p, .ltx_caption, figcaption, '
       'details p { hyphens: auto; -webkit-hyphens: auto; } '
       'h1.ltx_title_chapter .chaptitle { min-width: 0; } '
       'h1, h2, h3, h4, h5, h6 { overflow-wrap: break-word; } '
       '.ltx_toclist, .ltx_ref_title { overflow-wrap: break-word; hyphens: auto; -webkit-hyphens: auto; } '
       'h2.indexletter { font-size: 1.1rem; margin: 1em 0 0.3em; }</style>\n</head>')
LEFT = re.compile(r">[^<]*\b(%s)\b[^<]*<" % S.ENGLISH_LEFT)
LEFT_ATTR = re.compile(r'\b(?:title|aria-label|alt)="[^"]*\b(%s)\b[^"]*"' % S.ENGLISH_LEFT)


def soft_hyphens(h):
    def head(m):
        body = m.group(3)
        for word, split in S.SOFT_HYPHENS.items():
            body = body.replace(word, split.replace("|", "­"))
        return "<h%s%s>%s</h%s>" % (m.group(1), m.group(2), body, m.group(1))
    return re.sub(r"<h(\d)([^>]*)>(.*?)</h\1>", head, h, flags=re.S)


def lang_en(h):
    """English words in the Spanish text (\\en, opchem-html-es.tex: class opchem-en) get lang="en"."""
    count = [0]

    def tag(m):
        s = m.group(0)
        if re.search(r"\slang=", s):
            return s
        count[0] += 1
        return s[:-1] + ' lang="en">'
    h = re.sub(r'<[a-z][a-z0-9]*\b[^>]*\bclass="[^"]*\bopchem-en\b[^"]*"[^>]*>', tag, h)
    return h, count[0]


def join_decimals(h):
    """<mn>A</mn><mo>,</mo><mn>B</mn> -> <mn>A,B</mn> inside a formula whose alttext has A.B or A,B."""
    count = [0]

    def formula(m):
        f = m.group(0)
        alt = re.search(r"""alttext=(?:"([^"]*)"|'([^']*)')""", f)
        if not alt:
            return f
        plain = re.sub(r"%\s*", "", alt.group(1) if alt.group(1) is not None else alt.group(2))
        plain = plain.replace("\\,", "").replace("{,}", ",").replace(" ", "")

        def one(n):
            a, b = n.group(1), n.group(2)
            a0 = re.sub(r"[\s  ]", "", a)
            if (a0 + "." + b) in plain or (a0 + "," + b) in plain:
                count[0] += 1
                return "<mn>%s,%s</mn>" % (a, b)
            return n.group(0)
        return re.sub(r"<mn>([\d   ]+)</mn>\s*<mo[^>]*>,</mo>\s*<mn>(\d+)</mn>", one, f)
    h = re.sub(r"<math\b.*?</math>", formula, h, flags=re.S)
    return h, count[0]


def sort_key(text):
    """Spanish index order: accents fold to the base letter, ñ after n (n~ sorts after nz)."""
    t = text.lower().replace("ñ", "n~")
    t = unicodedata.normalize("NFKD", t)
    return "".join(c for c in t if not unicodedata.combining(c))


def index_groups(h):
    """The index page: letter groups with a heading, as in print (tools/index_es.ist)."""
    m = re.search(r'(<h1 class="ltx_title ltx_title_index">.*?</h1>\s*)<ul class="ltx_indexlist">', h, flags=re.S)
    if not m:
        return h, 0
    start = m.end()
    depth, i, items, item_start = 1, start, [], None
    tag = re.compile(r"<(/?)(ul|li)\b[^>]*>")
    while depth:
        t = tag.search(h, i)
        if not t:
            return h, 0
        close, name = t.group(1), t.group(2)
        if name == "li" and depth == 1 and not close:
            item_start = t.start()
        if name == "ul":
            depth += -1 if close else 1
        if name == "li" and close and depth == 1:
            items.append(h[item_start:t.end()])
        i = t.end()
    end = i
    groups, order = {}, []
    for it in items:
        ph = re.search(r'<span class="ltx_indexphrase">(.*?)</span><span class="ltx_indexrefs">', it, flags=re.S)
        text = re.sub(r"<math\b.*?</math>", "\x00", ph.group(1) if ph else "", flags=re.S)
        text = re.sub(r"<[^>]+>", "", text).strip()
        c = sort_key(text[:1])[:1] if text else ""
        if text[:1].lower() == "ñ":
            key = "Ñ"
        elif c.isascii() and c.isalpha():
            key = c.upper()
        else:
            key = S.INDEX_NUMBERS if c.isdigit() else S.INDEX_SYMBOLS
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append((text, it))
    for k in groups:
        if k == S.INDEX_NUMBERS:
            groups[k].sort(key=lambda ti: int(re.match(r"\d+", ti[0]).group()))
        else:
            groups[k].sort(key=lambda ti: sort_key(ti[0]))
        groups[k] = [it for _, it in groups[k]]
    order.sort(key=lambda k: (0, "") if k == S.INDEX_SYMBOLS else (1, "") if k == S.INDEX_NUMBERS
               else (2, "n~" if k == "Ñ" else k.lower()))
    out = "".join('<h2 class="indexletter" id="index-%s">%s</h2>\n<ul class="ltx_indexlist">\n%s\n</ul>\n'
                  % (sort_key(k).replace("~", "y").replace(" ", "-"), k, "\n".join(groups[k])) for k in order)
    return h[:m.start(1)] + m.group(1) + out + h[end:], len(order)


def figdata(h):
    """The cells of the figure data tables: a true minus; in the comma build a decimal comma."""
    count = [0]
    mark = S.DECIMAL

    def cell(m):
        count[0] += 1
        return "%s%s%s%s%s%s" % (m.group(1), m.group(2).replace("-", "−"), m.group(3), mark, m.group(4), m.group(5))

    def table(m):
        t = re.sub(r"(<td[^>]*>)([\-−]?)(\d+)\.(\d+)((?:e[\-+]?\d+)?</td>)", cell, m.group(0))

        def unit(c):
            count[0] += 1
            return c.group(1) + re.sub(r"(?<=\d)\.(?=\d)", mark, c.group(2)).replace("-", "−") + c.group(3)
        return re.sub(r"(<td[^>]*>)([\-−]?\d+(?:\.\d+)?(?:\s*[–-]\s*[\-−]?\d+(?:\.\d+)?)?)(\s+[A-Za-zµμ°%]{1,4}</td>)",
                      lambda c: unit(c) if "." in c.group(2) else c.group(0), t)
    return re.sub(r'<table class="figdata">.*?</table>', table, h, flags=re.S), count[0]


def edition_link(h):
    """Start page only: name this edition's decimal marker and link the other Spanish edition. The site
    holds one folder per edition, es/ (point) and es-coma/ (comma), side by side (OS, 2026-11-25), so a
    relative link works on the web and in a local copy that keeps the two folders together."""
    if S.COMMA:
        text = ('Esta edición escribe los decimales con coma (3,14). También hay una '
                '<a href="../es/index.html">edición con punto decimal (3.14)</a>.')
    else:
        text = ('Esta edición escribe los decimales con punto (3.14). También hay una '
                '<a href="../es-coma/index.html">edición con coma decimal (3,14)</a>.')
    other = ('Otras ediciones: <a href="../index.html" hreflang="en" lang="en">English</a> · '
             '<a href="../de/index.html" hreflang="de" lang="de">Deutsch</a>')
    m = re.search(r"</h1>", h)
    if not m or "edition-link" in h:
        return h
    return (h[:m.end()] + '\n<nav class="edition-languages" aria-label="Otras ediciones">'
            '<p class="ltx_p edition-link">%s %s</p></nav>' % (text, other) + h[m.end():])


fallback_sources = 0
if "--fallbacks" in sys.argv:
    fb = sys.argv[sys.argv.index("--fallbacks") + 1]
    if os.path.exists(fb):
        fallback_sources = sum(1 for l in open(fb, encoding="utf-8") if l.startswith(("source", "generated")))
bad, strict, pages, tot = [], [], sorted(glob.glob(os.path.join(DIR, "*.html"))), [0, 0, 0, 0]
for path in pages:
    name = os.path.basename(path)
    h = open(path, encoding="utf-8").read()
    h = re.sub(r'<html lang="en(-US)?"', '<html lang="%s"' % S.LANG_HTML, h, count=1)
    h = h.replace('<meta name="keywords" lang="en"', '<meta name="keywords" lang="%s"' % S.LANG_HTML)
    if ('lang="%s"' % S.LANG_HTML) not in h[:300]:
        bad.append((name, "no lang"))
    h = h.replace("</head>", CSS, 1)
    for en, es in S.HTML_UI + S.HTML_BINDING:
        h = h.replace(en, es)
    for pat, rep in S.HTML_UI_RE:
        h = re.sub(pat, rep, h)
    h = soft_hyphens(h)
    h, ngroups = index_groups(h)
    if ngroups:
        print("%-16s index: %d letter groups" % (name, ngroups))
    h, nen = lang_en(h)
    joined = 0
    if S.COMMA:
        h, joined = join_decimals(h)
    h, cells = figdata(h)
    if S.COMMA and cells == 0 and re.search(r'<table class="figdata">(?:(?!</table>).)*<td>[\-−]?\d+\.\d', h, flags=re.S):
        bad.append((name, "figure data table without converted numbers"))
    if name == "index.html":
        h = edition_link(h)
    open(path, "w", encoding="utf-8").write(h)
    split = len(re.findall(r"<mn>\d+</mn>\s*<mo[^>]*>,</mo>\s*<mn>\d+</mn>", h)) if S.COMMA else 0
    tot[0] += joined
    tot[1] += cells
    tot[2] += split
    tot[3] += nen
    if len(pages) <= 25 or split:
        print("%-16s decimals joined: %3d  data cells: %3d  still split: %d  English spans: %d"
              % (name, joined, cells, split, nen))
    body = re.sub(r"<(script|style|math)\b.*?</\1>", "", h, flags=re.S)
    body = re.sub(r'<([a-z0-9]+)\b[^>]*\blang="en"[^>]*>.*?</\1>', "", body, flags=re.S)   # tagged English
    for t in SOURCES_NOT_ENGLISH:
        body = body.replace(t, " ")
    for m in LEFT.finditer(body):
        bad.append((name, m.group(1), m.group(0)[:100]))
    for m in LEFT_ATTR.finditer(body):
        bad.append((name, m.group(1), m.group(0)[:100]))
    for pat in S.HTML_STRICT:             # words the build writes: never allowed, fallbacks or not
        for m in re.finditer(pat, h):
            strict.append((name, m.group(0)[:100]))
print("Spanish pass: %d pages; decimal marker %r; decimals joined %d, data cells %d, still split %d; "
      "English spans lang=en %d" % (len(pages), S.DECIMAL, tot[0], tot[1], tot[2], tot[3]))
for s in strict:
    print("English interface word left:", s)
if strict:
    print("Spanish pass: %d English interface words in what the build writes" % len(strict))
    sys.exit(1)
if fallback_sources and bad:
    per = {}
    for b in bad:
        per[b[0]] = per.get(b[0], 0) + 1
    print("English words left: %d on %d pages (expected with %d English fallback file(s) in this build); "
          "most: %s" % (len(bad), len(per), fallback_sources,
                        ", ".join("%s %d" % kv for kv in sorted(per.items(), key=lambda x: -x[1])[:8])))
    sys.exit(0)
for b in bad:
    print("English left:", b)
print("Spanish pass: %d problems" % len(bad))
sys.exit(1 if bad else 0)
