"""Indonesian pass over the HTML pages, run after the English postprocess_html.py (translations/id).
Copied from the Spanish postprocess_es.py (2026-11-23, itself from the German one) and adapted by the
Indonesian pilot pipeline (ID-P), 2026-11-26.

Usage: python -I translations/id/postprocess_id.py <html dir> --lang-only      (before postprocess_html.py)
       python -I translations/id/postprocess_id.py <html dir> [--fallbacks FILE] (after it)

--lang-only sets <html lang="id"> on every page and stops: the English post-processor reads the page
language for its spoken subscript word ("q sub R") and its contents label, so it must see "id"
(book/postprocess_html.py SUBWORD and TOCWORD have no "id" entry yet: proposed diff in
checks/pipeline_report.md; until it lands, this pass replaces the English "sub" itself).

The English post-processor (book/postprocess_html.py, unchanged) matches some English words that
LaTeXML or the binding writes (Chapter N, Before you start.), so the Indonesian HTML keeps those until
it has run. This pass then
- checks the page language (lang="id", strings_id.LANG_HTML); running text hyphenates (CSS),
  headings may break a long word instead of widening a 320 px page;
- gives the English words that \\en marks (class opchem-en) lang="en" (WCAG 3.1.2);
- replaces the interface words (strings_id.HTML_UI; a word still TODO stays English) and the words the
  English binding hard-codes (Key idea, box labels Derivation and Example), in text and in titles;
- the spoken subscript word: " sub " in aria-label, data-label and title attributes becomes
  strings_id.SUBWORD while book/postprocess_html.py has no "id" entry;
- comma build: joins a decimal number that LaTeXML's siunitx writes as <mn>340</mn><mo>,</mo><mn>7</mn>
  into one <mn>340,7</mn>, and writes the numbers of the figure data tables with a decimal comma (the
  CSV files keep the point); both builds use a true minus;
- index page: letter groups with headings (A to Z; strings_id.index_symbols(), index_numbers());
- start page (index.html): the PILOT mark, a decorative word behind the page (aria-hidden, the word
  in CSS generated content so it is never text), and the pilot sentence (strings_id.PILOT_NOTE; the
  English placeholder with lang="en" until the decider writes it), unless the page already has it.
Any English interface word left in text or in a title, aria-label or alt attribute fails the pass,
unless English source files or strings are in the build (--fallbacks): then they are counted.
"""
import glob
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strings_id as S  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
DIR = sys.argv[1]
pages = sorted(glob.glob(os.path.join(DIR, "*.html")))

if "--lang-only" in sys.argv:
    n = 0
    for path in pages:
        h = open(path, encoding="utf-8").read()
        h2 = re.sub(r'<html lang="en(-US)?"', '<html lang="%s"' % S.LANG_HTML, h, count=1)
        if h2 != h:
            n += 1
            open(path, "w", encoding="utf-8").write(h2)
    print("postprocess_id --lang-only: lang=%s set on %d of %d pages" % (S.LANG_HTML, n, len(pages)))
    sys.exit(0)

CSS = ('<style>/* Indonesian edition (postprocess_id.py) */ .ltx_p, .ltx_caption, figcaption, '
       'details p { hyphens: auto; -webkit-hyphens: auto; } '
       'h1.ltx_title_chapter .chaptitle { min-width: 0; } '
       'h1, h2, h3, h4, h5, h6 { overflow-wrap: break-word; } '
       '.ltx_toclist, .ltx_ref_title { overflow-wrap: break-word; hyphens: auto; -webkit-hyphens: auto; } '
       'h2.indexletter { font-size: 1.1rem; margin: 1em 0 0.3em; } '
       # the PILOT mark: fixed to the screen, clipped to it (never widens the page), behind everything
       '.pilot-mark { position: fixed; inset: 0; overflow: hidden; z-index: -1; pointer-events: none; '
       'display: flex; align-items: center; justify-content: center; } '
       '.pilot-mark::before { content: attr(data-word); transform: rotate(-52deg); font-family: var(--sans); '
       'font-weight: 700; font-size: 26vmin; line-height: 1; color: #%s; white-space: nowrap; } '
       # forced colors (Windows contrast themes) would draw the word in the text color: hide it there
       # (build_check B3, ID-F 2026-11-26); the pilot sentence stays in the text
       '@media (forced-colors: active) { .pilot-mark { display: none; } } '
       '.pilot-note { font-weight: 700; }</style>\n</head>' % S.WATERMARK_COLOR)
LEFT = re.compile(r">[^<]*\b(%s)\b[^<]*<" % S.ENGLISH_LEFT)
LEFT_ATTR = re.compile(r'\b(?:title|aria-label|alt)="[^"]*\b(%s)\b[^"]*"' % S.ENGLISH_LEFT)


def soft_hyphens(h):
    if not S.SOFT_HYPHENS:
        return h

    def head(m):
        body = m.group(3)
        for word, split in S.SOFT_HYPHENS.items():
            body = body.replace(word, split.replace("|", "­"))
        return "<h%s%s>%s</h%s>" % (m.group(1), m.group(2), body, m.group(1))
    return re.sub(r"<h(\d)([^>]*)>(.*?)</h\1>", head, h, flags=re.S)


def lang_en(h):
    """English words in the Indonesian text (\\en, opchem-html-id.tex: class opchem-en) get lang="en"."""
    count = [0]

    def tag(m):
        s = m.group(0)
        if re.search(r"\slang=", s):
            return s
        count[0] += 1
        return s[:-1] + ' lang="en">'
    h = re.sub(r'<[a-z][a-z0-9]*\b[^>]*\bclass="[^"]*\bopchem-en\b[^"]*"[^>]*>', tag, h)
    return h, count[0]


def subword(h):
    """The English post-processor's spoken subscript word in attributes ("q sub R"), while its SUBWORD
    table has no "id" entry; the decider's word from strings_id.SUBWORD."""
    if not S.SUBWORD:
        return h, 0
    count = [0]

    def attr(m):
        v, n = re.subn(r"(?<=\S) sub (?=\S)", " %s " % S.SUBWORD, m.group(2))
        count[0] += n
        return m.group(1) + v + '"'
    return re.sub(r'(\b(?:aria-label|data-label|title)=")([^"]*)"', attr, h), count[0]


def join_decimals(h):
    """<mn>A</mn><mo>,</mo><mn>B</mn> -> <mn>A,B</mn> inside a formula whose alttext has A.B or A,B."""
    count = [0]

    def formula(m):
        f = m.group(0)
        alt = re.search(r"""alttext=(?:"([^"]*)"|'([^']*)')""", f)
        if not alt:
            return f
        plain = re.sub(r"%\s*", "", alt.group(1) if alt.group(1) is not None else alt.group(2))
        plain = plain.replace("\\,", "").replace("{,}", ",").replace("{.}", "").replace(" ", "")

        def one(n):
            a, b = n.group(1), n.group(2)
            a0 = re.sub(r"[\s   .]", "", a)
            if (a0 + "." + b) in plain or (a0 + "," + b) in plain:
                count[0] += 1
                return "<mn>%s,%s</mn>" % (a, b)
            return n.group(0)
        return re.sub(r"<mn>([\d   .]+)</mn>\s*<mo[^>]*>,</mo>\s*<mn>(\d+)</mn>", one, f)
    h = re.sub(r"<math\b.*?</math>", formula, h, flags=re.S)
    return h, count[0]


def aria_decimals(h):
    """A decimal split by the MathML joining in an aria-label built from a caption ("298 , 15 K"):
    joined to 298,15 (build_check B2, ID-F 2026-11-26). Comma build only."""
    count = [0]

    def attr(m):
        v, n = re.subn(r"(\d) , (\d)", r"\1,\2", m.group(2))
        count[0] += n
        return m.group(1) + v + '"'
    return re.sub(r'(\baria-label=")([^"]*)"', attr, h), count[0]


def sort_key(text):
    """Indonesian index order: the Latin alphabet A to Z; accents (in names) fold to the base letter."""
    t = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def index_groups(h):
    """The index page: letter groups with a heading, as in print (tools/index_id.ist)."""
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
    sym, num = S.index_symbols(), S.index_numbers()
    for it in items:
        ph = re.search(r'<span class="ltx_indexphrase">(.*?)</span><span class="ltx_indexrefs">', it, flags=re.S)
        text = re.sub(r"<math\b.*?</math>", "\x00", ph.group(1) if ph else "", flags=re.S)
        text = re.sub(r"<[^>]+>", "", text).strip()
        c = sort_key(text[:1])[:1] if text else ""
        if c.isascii() and c.isalpha():
            key = c.upper()
        else:
            key = num if c.isdigit() else sym
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append((text, it))
    for k in groups:
        if k == num:
            groups[k].sort(key=lambda ti: int(re.match(r"\d+", ti[0]).group()))
        else:
            groups[k].sort(key=lambda ti: sort_key(ti[0]))
        groups[k] = [it for _, it in groups[k]]
    order.sort(key=lambda k: (0, "") if k == sym else (1, "") if k == num else (2, k.lower()))
    out = "".join('<h2 class="indexletter" id="index-%s">%s</h2>\n<ul class="ltx_indexlist">\n%s\n</ul>\n'
                  % (sort_key(k).replace(" ", "-"), k, "\n".join(groups[k])) for k in order)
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


def pilot_mark(h):
    """Start page: the decorative PILOT mark (aria-hidden; the word is CSS generated content, so it is
    neither read nor checked as text) and the pilot sentence under the title, unless the page shows the
    sentence already (the small-print page's \\opchemidpilotnote may land on the start page)."""
    if 'class="pilot-mark"' in h:
        return h, False
    mark = '<div class="pilot-mark" aria-hidden="true" data-word="%s"></div>\n' % S.WATERMARK
    h = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + mark, h, count=1)
    note = S.PILOT_NOTE or S.PILOT_NOTE_PLACEHOLDER
    if note in re.sub(r"<[^>]+>", "", h):
        return h, False
    m = re.search(r"</h1>", h)
    if not m:
        return h, False
    return h[:m.end()] + '\n<p class="ltx_p pilot-note">%s</p>' % S.pilot_note_html() + h[m.end():], True


fallbacks = 0
if "--fallbacks" in sys.argv:
    fb = sys.argv[sys.argv.index("--fallbacks") + 1]
    if os.path.exists(fb):
        fallbacks = sum(1 for l in open(fb, encoding="utf-8") if l.startswith(("source", "generated", "string")))
bad, strict, tot = [], [], [0, 0, 0, 0, 0]
for path in pages:
    name = os.path.basename(path)
    h = open(path, encoding="utf-8").read()
    h = re.sub(r'<html lang="en(-US)?"', '<html lang="%s"' % S.LANG_HTML, h, count=1)
    h = h.replace('<meta name="keywords" lang="en"', '<meta name="keywords" lang="%s"' % S.LANG_HTML)
    if ('lang="%s"' % S.LANG_HTML) not in h[:300]:
        bad.append((name, "no lang"))
    h = h.replace("</head>", CSS, 1)
    for en, idn in S.HTML_UI + S.HTML_BINDING:
        h = h.replace(en, idn)
    for pat, rep in S.HTML_UI_RE:
        h = re.sub(pat, rep, h)
    h = soft_hyphens(h)
    h, ngroups = index_groups(h)
    if ngroups:
        print("%-16s index: %d letter groups" % (name, ngroups))
    h, nen = lang_en(h)
    h, nsub = subword(h)
    joined = 0
    if S.COMMA:
        h, joined = join_decimals(h)
        h, naria = aria_decimals(h)
        joined += naria
    h, cells = figdata(h)
    if S.COMMA and cells == 0 and re.search(r'<table class="figdata">(?:(?!</table>).)*<td>[\-−]?\d+\.\d', h, flags=re.S):
        bad.append((name, "figure data table without converted numbers"))
    if name == "index.html":
        h, added = pilot_mark(h)
        print("%-16s PILOT mark %s; pilot sentence %s" % (name, "present" if 'class="pilot-mark"' in h else "MISSING",
                                                          "added" if added else "already on the page"))
    open(path, "w", encoding="utf-8").write(h)
    split = len(re.findall(r"<mn>\d+</mn>\s*<mo[^>]*>,</mo>\s*<mn>\d+</mn>", h)) if S.COMMA else 0
    for k, v in enumerate((joined, cells, split, nen, nsub)):
        tot[k] += v
    if len(pages) <= 25 or split:
        print("%-16s decimals joined: %3d  data cells: %3d  still split: %d  English spans: %d  sub words: %d"
              % (name, joined, cells, split, nen, nsub))
    body = re.sub(r"<(script|style|math)\b.*?</\1>", "", h, flags=re.S)
    body = re.sub(r'<([a-z0-9]+)\b[^>]*\blang="en"[^>]*>.*?</\1>', "", body, flags=re.S)   # tagged English
    for m in LEFT.finditer(body):
        bad.append((name, m.group(1), m.group(0)[:100]))
    for m in LEFT_ATTR.finditer(body):
        bad.append((name, m.group(1), m.group(0)[:100]))
    for pat in S.HTML_STRICT:             # words the build writes: never allowed, fallbacks or not
        for m in re.finditer(pat, h):
            strict.append((name, m.group(0)[:100]))
print("Indonesian pass: %d pages; decimal marker %r; decimals joined %d, data cells %d, still split %d; "
      "English spans lang=en %d; spoken subscript words %d" % (len(pages), S.DECIMAL, *tot))
for s in strict:
    print("English interface word left:", s)
if strict:
    print("Indonesian pass: %d English interface words in what the build writes" % len(strict))
    sys.exit(1)
if fallbacks and bad:
    per = {}
    for b in bad:
        per[b[0]] = per.get(b[0], 0) + 1
    print("English words left: %d on %d pages (expected with %d English fallback(s) in this build); "
          "most: %s" % (len(bad), len(per), fallbacks,
                        ", ".join("%s %d" % kv for kv in sorted(per.items(), key=lambda x: -x[1])[:8])))
    sys.exit(0)
for b in bad:
    print("English left:", b)
print("Indonesian pass: %d problems" % len(bad))
sys.exit(1 if bad else 0)
