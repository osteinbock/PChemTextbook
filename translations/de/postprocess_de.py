"""German pass over the HTML pages, run after the English postprocess_html.py (translations/de).

Usage: python -I translations/de/postprocess_de.py <html dir>

The English post-processor (book/postprocess_html.py, unchanged) matches some English words that
LaTeXML or the binding writes (Chapter N, Before you start.), so the German HTML keeps those until
it has run. This pass then
- sets the page language to German (lang="de"); running text hyphenates (CSS), and the long
  compounds of headings get soft hyphens (strings_de.SOFT_HYPHENS), because a heading wider than a
  320 px screen widens the page (build check B3);
- gives the English words that \\engl marks (class opchem-en) lang="en" (WCAG 3.1.2);
- replaces the interface words (strings_de.HTML_UI) and the words the English binding hard-codes
  (Key idea, box labels Derivation and Example), in text and in title attributes (B6);
- joins a decimal number that LaTeXML's siunitx writes as <mn>340</mn><mo>,</mo><mn>7</mn> into one
  <mn>340,7</mn>, when the formula's alttext shows the same digits with a bare comma (B1);
- writes the numbers in the figure data tables with a decimal comma and a true minus (the CSV files
  keep the decimal point, stil_de.md D2) (B2).
Every page with a data table must get its numbers converted; any English interface word left in
text or in a title, aria-label or alt attribute fails the pass.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strings_de as S  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
DIR = sys.argv[1]
NBSP = " "
CSS = ('<style>/* German edition (postprocess_de.py) */ .ltx_p, .ltx_caption, figcaption, '
       'details p { hyphens: auto; -webkit-hyphens: auto; } '
       'h1.ltx_title_chapter .chaptitle { min-width: 0; } '
       # a long compound without a soft hyphen (strings_de.SOFT_HYPHENS) breaks instead of widening
       # a 320 px page; the list gives the good break points
       'h1, h2, h3, h4, h5, h6 { overflow-wrap: break-word; } '
       # the same for the contents lists (navigation and the full contents of the customizing
       # page): a subsection entry is about 140 px wide at 320 px ("Standardreaktionsentropien")
       '.ltx_toclist, .ltx_ref_title { overflow-wrap: break-word; hyphens: auto; -webkit-hyphens: auto; } '
       'h2.indexletter { font-size: 1.1rem; margin: 1em 0 0.3em; }</style>\n</head>')

BINDING = [
    ('<span class="ltx_text keyidea-label">Key idea</span>', '<span class="ltx_text keyidea-label">Kernaussage</span>'),
    (">Derivation" + NBSP, ">Herleitung" + NBSP),
    (">Example" + NBSP, ">Beispiel" + NBSP),
    ('title="In Derivation ', 'title="In Herleitung '),
    ('title="Derivation ', 'title="Herleitung '),
    ('title="In Example ', 'title="In Beispiel '),
    ('title="Example ', 'title="Beispiel '),
]
WORDS = (r"Key idea|Why it matters|Before you start|Sections\.|Derivation|Example|Long description|"
         r"Book contents|Previous|Next|Chapter|Section|Figure|Table|Practice and challenges|Solutions?|"
         r"Your turn|Method|Answer")
LEFT = re.compile(r">[^<]*\b(%s)\b[^<]*<" % WORDS)
LEFT_ATTR = re.compile(r'\b(?:title|aria-label|alt)="[^"]*\b(%s)\b[^"]*"' % WORDS)


def soft_hyphens(h):
    def head(m):
        body = m.group(3)
        for word, split in S.SOFT_HYPHENS.items():
            body = body.replace(word, split.replace("|", "­"))
        return "<h%s%s>%s</h%s>" % (m.group(1), m.group(2), body, m.group(1))
    return re.sub(r"<h(\d)([^>]*)>(.*?)</h\1>", head, h, flags=re.S)


def lang_en(h):
    """English words in the German text (\\engl, opchem-html-de.tex: class opchem-en) get lang="en"
    (WCAG 2.1 SC 3.1.2, Language of Parts; checks/lang_parts.md)."""
    count = [0]

    def tag(m):                     # the binding writes lang="en" itself; count every element
        s = m.group(0)
        count[0] += 1
        if re.search(r"\slang=", s):
            return s
        return s[:-1] + ' lang="en">'
    h = re.sub(r'<[a-z][a-z0-9]*\b[^>]*\bclass="[^"]*\bopchem-en\b[^"]*"[^>]*>', tag, h)
    return h, count[0]


def join_decimals(h):
    """<mn>A</mn><mo>,</mo><mn>B</mn> -> <mn>A,B</mn> inside a formula whose alttext has A,B."""
    count = [0]

    def formula(m):
        f = m.group(0)
        alt = re.search(r"""alttext=(?:"([^"]*)"|'([^']*)')""", f)   # single quotes when it holds a quote
        if not alt:
            return f
        plain = re.sub(r"%\s*", "", alt.group(1) if alt.group(1) is not None else alt.group(2))   # LaTeXML wraps long alttext with % and a newline
        plain = plain.replace("\\,", "").replace("{,}", ",").replace(" ", "")

        def one(n):
            a, b = n.group(1), n.group(2)
            if (re.sub(r"\s", "", a) + "." + b) in plain:   # siunitx: \num{A.B}, \SI{A.B}{..} in the source
                count[0] += 1
                return "<mn>%s,%s</mn>" % (a, b)
            if (a.replace(" ", "").replace(" ", "") + "," + b) in plain:
                count[0] += 1
                return "<mn>%s,%s</mn>" % (a, b)
            return n.group(0)
        return re.sub(r"<mn>([\d  ]+)</mn>\s*<mo[^>]*>,</mo>\s*<mn>(\d+)</mn>", one, f)
    h = re.sub(r"<math\b.*?</math>", formula, h, flags=re.S)
    return h, count[0]


FOLD = {"ä": "a", "ö": "o", "ü": "u", "Ä": "a", "Ö": "o", "Ü": "u", "ß": "ss"}


def index_groups(h):
    """The index page: letter groups with a heading, as in print (tools/index_de.ist): "Symbole",
    "Zahlen", then A to Z, umlauts under their base letters. LaTeXML already sorts with the Unicode
    collation (ü with u); it writes one list without headings."""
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
    end = i                                    # after the closing </ul> of the index list
    groups, order = {}, []
    for it in items:
        ph = re.search(r'<span class="ltx_indexphrase">(.*?)</span><span class="ltx_indexrefs">', it, flags=re.S)
        text = re.sub(r"<math\b.*?</math>", "\x00", ph.group(1) if ph else "", flags=re.S)
        text = re.sub(r"<[^>]+>", "", text).strip()
        c = FOLD.get(text[:1], text[:1])
        key = c.upper() if c.isascii() and c.isalpha() else ("Zahlen" if c.isdigit() else "Symbole")
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append((text, it))
    for k in groups:     # "Zahlen" by the value of the leading number (90°-Puls before 180°-Puls)
        if k == "Zahlen":
            groups[k].sort(key=lambda ti: int(re.match(r"\d+", ti[0]).group()))
        groups[k] = [it for _, it in groups[k]]
    order.sort(key=lambda k: (0, "") if k == "Symbole" else (1, "") if k == "Zahlen" else (2, k))
    out = "".join('<h2 class="indexletter" id="index-%s">%s</h2>\n<ul class="ltx_indexlist">\n%s\n</ul>\n'
                  % (k.lower(), k, "\n".join(groups[k])) for k in order)
    return h[:m.start(1)] + m.group(1) + out + h[end:], len(order)


def figdata(h):
    """Decimal comma and true minus in the cells of the figure data tables (numbers only)."""
    count = [0]

    def cell(m):
        count[0] += 1
        return "%s%s%s,%s%s" % (m.group(1), m.group(2).replace("-", "−"), m.group(3), m.group(4), m.group(5))

    def table(m):
        t = re.sub(r"(<td[^>]*>)([\-−]?)(\d+)\.(\d+)((?:e[\-+]?\d+)?</td>)", cell, m.group(0))

        def unit(c):        # a number with a short unit, "1.5 ms" (a CSV text cell; agent B, note 5)
            count[0] += 1
            return c.group(1) + re.sub(r"(?<=\d)\.(?=\d)", ",", c.group(2)).replace("-", "−") + c.group(3)
        return re.sub(r"(<td[^>]*>)([\-−]?\d+(?:\.\d+)?(?:\s*[–-]\s*[\-−]?\d+(?:\.\d+)?)?)(\s+[A-Za-zµμ°%]{1,4}</td>)",
                      lambda c: unit(c) if "." in c.group(2) else c.group(0), t)
    return re.sub(r'<table class="figdata">.*?</table>', table, h, flags=re.S), count[0]


# --fallbacks FILE (build_de.ps1): with English source files in the build, English words on the
# pages are expected; they are counted, not failed
fallback_sources = 0
if "--fallbacks" in sys.argv:
    fb = sys.argv[sys.argv.index("--fallbacks") + 1]
    if os.path.exists(fb):
        fallback_sources = sum(1 for l in open(fb, encoding="utf-8") if l.startswith(("source", "generated")))
bad, pages, tot = [], sorted(glob.glob(os.path.join(DIR, "*.html"))), [0, 0, 0]
tot_en = [0]
for path in pages:
    name = os.path.basename(path)
    h = open(path, encoding="utf-8").read()
    h = re.sub(r'<html lang="en(-US)?"', '<html lang="de"', h, count=1)
    h = h.replace('<meta name="keywords" lang="en"', '<meta name="keywords" lang="de"')   # German \term keywords
    if 'lang="de"' not in h[:300]:
        bad.append((name, "no lang"))
    h = h.replace("</head>", CSS, 1)
    for en, de in S.HTML_UI + BINDING:
        h = h.replace(en, de)
    for pat, rep in S.HTML_UI_RE:          # Chapter N, Part I (LaTeXML), table halves
        h = re.sub(pat, rep, h)
    h = soft_hyphens(h)
    h, ngroups = index_groups(h)
    if ngroups:
        print("%-16s index: %d letter groups" % (name, ngroups))
    h, nen = lang_en(h)
    tot_en[0] += nen
    h, joined = join_decimals(h)
    h, cells = figdata(h)
    if cells == 0 and re.search(r'<table class="figdata">(?:(?!</table>).)*<td>[\-−]?\d+\.\d', h, flags=re.S):
        bad.append((name, "figure data table without converted numbers"))
    if name == "index.html" and "edition-languages" not in h:
        # 2.1.1: links to the other editions, folders beside de/ on the site (English at the root)
        m_h1 = re.search(r"</h1>", h)
        if m_h1:
            h = (h[:m_h1.end()] + '\n<nav class="edition-languages" aria-label="Andere Ausgaben"><p class="ltx_p">'
                 'Andere Ausgaben: <a href="../index.html" hreflang="en" lang="en">English</a> · '
                 '<a href="../es/index.html" hreflang="es" lang="es">Español</a> · '
                 '<a href="../es-coma/index.html" hreflang="es" lang="es">Español, con coma decimal</a></p></nav>'
                 + h[m_h1.end():])
    open(path, "w", encoding="utf-8").write(h)
    split = len(re.findall(r"<mn>\d+</mn>\s*<mo[^>]*>,</mo>\s*<mn>\d+</mn>", h))
    tot[0] += joined
    tot[1] += cells
    tot[2] += split
    if len(pages) <= 25 or split:
        print("%-16s decimals joined: %3d  data cells: %3d  still split: %d" % (name, joined, cells, split))
    body = re.sub(r"<(script|style|math)\b.*?</\1>", "", h, flags=re.S)
    if re.search(r"<title>Quellen ‣", h):     # the data sources: citations stay as published
        body = re.sub(r'<p class="ltx_p"><span class="ltx_text itemnum">.*?</p>', "", body, flags=re.S)
    for m in LEFT.finditer(body):
        bad.append((name, m.group(1), m.group(0)[:100]))
    for m in LEFT_ATTR.finditer(body):
        bad.append((name, m.group(1), m.group(0)[:100]))
print("German pass: %d pages; decimals joined %d, data cells %d, still split %d; English spans lang=en %d"
      % (len(pages), tot[0], tot[1], tot[2], tot_en[0]))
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
print("German pass: %d problems" % len(bad))
sys.exit(1 if bad else 0)
