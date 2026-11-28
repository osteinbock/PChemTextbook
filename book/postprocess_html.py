"""Post-process LaTeXML's split output (one page per section) into the accessible HTML edition.

Usage: python -I postprocess_html.py html

Per page:
- lang en-US, viewport, book stylesheet; LaTeXML logo removed
- book contents (sidebar) in a <details> with a labeled <nav>; page navigation labeled
- chapter band: visible gold number hidden from screen readers, which hear "Chapter 1: Gases"
- chapter opener: "Sections" list built from LaTeXML's in-page chapter contents
- box titles (h6) re-leveled one below the heading they sit under
- worked-example steps (Method, Answer, Your turn) as headings one below the box title (D50)
- practice and challenge numbers linked forward to their solutions (PC-225)
- SVG <object> -> <img alt>; U+FFFD -> thin space; slash fractions without operator spacing
- figure long description + CSV data table in <details>; wide figures (figure*) full width
- tables: header cells scoped, row headers for label columns, math-only headers with a text name
- the charge of a polyatomic ion takes the whole formula as its base (PC-814); start page as index.html
- inline math and the punctuation after it kept on one line
"""
import csv
import glob
import html as htmllib
import os
import re
import sys
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8")
DIR = sys.argv[1]


def common(h):
    h = h.replace('<html lang="en">', '<html lang="en-US">', 1)
    if 'name="viewport"' not in h:
        h = h.replace("<head>", '<head>\n<meta name="viewport" content="width=device-width, initial-scale=1">', 1)
    h = h.replace("</head>", '<link rel="stylesheet" href="opchem.css" type="text/css">\n</head>', 1)
    h = re.sub(r'<div class="ltx_page_logo">.*?</div>\s*(?=</footer>)', "", h, flags=re.S)
    h = h.replace('<div class="ltx_page_main">', '<div class="ltx_page_main" role="main">', 1)
    h = re.sub(r"<mtext>�</mtext>", "<mtext> </mtext>", h)
    h = h.replace("�", " ")
    h = re.sub(r"<mo>/</mo>", '<mo lspace="0" rspace="0">/</mo>', h)
    h = re.sub(r'<mo stretchy="false">/</mo>', '<mo stretchy="false" lspace="0" rspace="0">/</mo>', h)
    # LaTeXML links the book's start page as "./", which opens a directory listing when the HTML is
    # read from disk: name the file (PC-896, 2026-11-22)
    h = re.sub(r'href="\./(#[^"]*)?"', lambda m: f'href="index.html{m.group(1) or ""}"', h)
    return h


def navigation(h):
    # sidebar contents: collapsible, one labeled landmark (no nested <nav>)
    m = re.search(r'<nav class="ltx_page_navbar">(.*?)</nav>\s*</nav>', h, flags=re.S)
    if m:
        inner = m.group(1).replace('<nav class="ltx_TOC">', '<div class="ltx_TOC">', 1) + "</div>"
        h = h[:m.start()] + ('<nav class="ltx_page_navbar" aria-label="Book contents">'
                             '<details><summary>Book contents</summary>' + inner +
                             '</details></nav>') + h[m.end():]
    # an empty sidebar (a page with no contents list, as on the title page of a one-chapter build)
    # is an unnamed landmark that duplicates the TOC's: drop it (headless audit, 2026-11-15)
    h = re.sub(r'<nav class="ltx_page_navbar">\s*</nav>', "", h)
    # previous / up / next links: visible labels, inside labeled navs
    for rel, word in (("up", "Up"), ("prev", "Previous"), ("next", "Next")):
        h = re.sub(r'(<a [^>]*rel="%s"[^>]*>)' % rel, r'\1<span class="navword">%s:</span> ' % word, h)
    h = re.sub(r'<header class="ltx_page_header">\s*<div class="ltx_align_center">(.*?)</div>\s*</header>',
               r'<nav class="pagenav" aria-label="Previous and next (top)">\1</nav>', h, flags=re.S)
    h = re.sub(r'<footer class="ltx_page_footer">\s*<div class="ltx_align_center">(.*?)</div>\s*</footer>',
               r'<nav class="pagenav" aria-label="Previous and next (bottom)">\1</nav>', h, flags=re.S)
    # the contents page's own list
    h = h.replace('<nav class="ltx_TOC ltx_list_toc ltx_toc_toc">',
                  '<nav class="ltx_TOC ltx_list_toc ltx_toc_toc" aria-label="Contents">')
    h = re.sub(r"<h6([^>]*ltx_title_contents[^>]*)>(.*?)</h6>", r"<h2\1>\2</h2>", h, flags=re.S)
    return h


def chapter_band(h):
    def band(m):
        num, title = m.group(2), m.group(3).strip()
        return (f'<h1{m.group(1)}><span class="visually-hidden">Chapter {num}: </span>'
                f'<span class="chapnum" aria-hidden="true">{num}</span> '
                f'<span class="chaptitle">{title}</span></h1>')
    return re.sub(r'<h1([^>]*ltx_title_chapter[^>]*)>\s*<span class="ltx_tag ltx_tag_chapter">'
                  r'Chapter (\d+)\s*</span>(.*?)</h1>', band, h, flags=re.S)


def opener_sections(h):
    if 'class="ltx_theorem opener"' not in h:
        return h
    m = re.search(r'<nav class="ltx_TOC">\s*<ol class="ltx_toclist ltx_toclist_chapter">(.*?)</ol>\s*</nav>',
                  h, flags=re.S)
    if not m:
        raise SystemExit("postprocess: chapter page without its contents list")
    items = re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', m.group(1), flags=re.S)
    links = " · ".join(
        f'<a href="{href}">{" ".join(re.sub(r"<[^>]+>", " ", t).split())}</a>'
        for href, t in items if "ltx_tag_ref" in t)  # numbered sections only
    para = (f'<div class="ltx_para"><p class="ltx_p"><span class="ltx_text openerlabel">'
            f'Sections.</span> {links}</p></div>\n')
    h = h[:m.start()] + h[m.end():]  # the opener list replaces LaTeXML's in-page list
    k = h.find('openerlabel">Before you start.')
    starts = [s.start() for s in re.finditer(r'<div[^>]*class="ltx_para[^"]*"', h[:max(k, 0)])]
    if k < 0 or not starts:
        raise SystemExit("postprocess: could not place the section list in the chapter opener")
    return h[:starts[-1]] + para + h[starts[-1]:]


TOCWORD = {"en": "Contents", "de": "Inhalt", "es": "Contenido"}


def toc_labels(h):
    """A page's own contents list (title page, part pages, front and back matter) is a bare <nav>
    with no name: name it by the page's heading, "Contents: Part I Thermodynamics", so a landmark list
    tells the lists apart (2.1.1 HTML audit, 2026-11-25). Runs after opener_sections(), which needs the
    bare markup of a chapter page."""
    if '<nav class="ltx_TOC">' not in h:
        return h
    t = re.search(r"<h1\b[^>]*>(.*?)</h1>", h, flags=re.S)
    title = cell_text(re.sub(r'<span class="ltx_tag[^"]*">(.*?)</span>', r"\1 ", t.group(1))) if t else ""
    word = TOCWORD.get(LANG[0], "Contents")
    label = f"{word}: {title}" if title else word
    return h.replace('<nav class="ltx_TOC">',
                     f'<nav class="ltx_TOC" aria-label="{htmllib.escape(label, quote=True)}">')


# The translations run this file too, on their own HTML under translations/ (their own pass then adds their
# links); the language list below is for the English start page only.
TRANSLATION = os.sep + "translations" + os.sep in os.path.abspath(DIR) + os.sep


def languages(h):
    """English start page: links to the other editions, which sit in folders beside the English pages on the
    site (de/, es/, es-coma/; 2.1.1, 2026-11-25). Each link text carries its language (WCAG 3.1.2)."""
    if "edition-languages" in h:
        return h
    m = re.search(r"</h1>", h)
    if not m:
        return h
    nav = ('\n<nav class="edition-languages" aria-label="Other editions"><p class="ltx_p">Other editions: '
           '<a href="de/index.html" hreflang="de" lang="de">Deutsch</a> · '
           '<a href="es/index.html" hreflang="es" lang="es">Español</a> · '
           '<a href="es-coma/index.html" hreflang="es" lang="es">Español, con coma decimal</a></p></nav>')
    return h[:m.end()] + nav + h[m.end():]


def box_levels(h):
    level = [1]

    def fix(m):
        n, attrs, body = int(m.group(1)), m.group(2), m.group(3)
        if "ltx_title_theorem" in attrs:
            n = min(level[0] + 1, 6)
        else:
            level[0] = n
        return f"<h{n}{attrs}>{body}</h{n}>"
    return re.sub(r"<h(\d)([^>]*)>(.*?)</h\1>", fix, h, flags=re.S)


def step_headings(h):
    """Method, Answer and Your turn of a worked example become headings one level below the
    example's title (D50, PC-864, 2026-11-21), so a screen reader can jump from the problem to Your
    turn; opchem.css keeps them run-in, on one line with the paragraph they open. Runs after
    box_levels(), which sets the title's level."""
    out, pos, level = [], 0, 4
    for m in re.finditer(r'<h(\d)[^>]*ltx_title_theorem[^>]*>|<p class="ltx_p"><span class="ltx_text step">(.*?)</span>\s*',
                         h, flags=re.S):
        if m.group(1):
            level = min(int(m.group(1)) + 1, 6)
            continue
        out.append(h[pos:m.start()])
        out.append(f'<h{level} class="ltx_title step">{m.group(2)}</h{level}><p class="ltx_p">')
        pos = m.end()
    out.append(h[pos:])
    return "".join(out)


def solution_links(h):
    """PC-225 (2026-11-21): each practice item's and challenge's number links forward to its solution,
    and the solution's number, which links back to the item, is the target (id sol-<label>)."""
    h = re.sub(r'<span class="ltx_text itemnum">(<a href="[^"#]*#((?:prc|chl)-[\w-]+)")',
               r'<span class="ltx_text itemnum" id="sol-\2">\1', h)

    def item(m):
        label, num = m.group(2), m.group(4)
        page = SOLUTIONS.get(label)
        if not page:
            return m.group(0)
        return (f'{m.group(1)}{m.group(3)}<a href="{page}#sol-{label}" class="ltx_ref" '
                f'title="Solution of {num}">{num}</a></span>')
    return re.sub(r'(id="((?:prc|chl)-[\w-]+)" class="ltx_theorem pcitem">)(\s*<div[^>]*class="ltx_para">\s*'
                  r'<p class="ltx_p"><span class="ltx_text itemnum">)([^<]+)</span>', item, h)


# label of each practice item and challenge -> the page of its solution (PC-225), read before the
# pages are changed: a solution's number links back to its item as <a href="page#label">
SOLUTIONS = {}
for _p in sorted(glob.glob(os.path.join(DIR, "*.html"))):
    for _lab in re.findall(r'<span class="ltx_text itemnum"><a href="[^"#]*#((?:prc|chl)-[\w-]+)"',
                           open(_p, encoding="utf-8").read()):
        SOLUTIONS[_lab] = os.path.basename(_p)


def images(h):
    def obj_to_img(m):
        attrs = m.group(1)
        src = re.search(r'data="([^"]+)"', attrs).group(1)
        alt = " ".join(htmllib.unescape(re.search(r'aria-label="([^"]*)"', attrs).group(1)).split())
        cls = re.search(r'class="([^"]*)"', attrs)
        return '<img src="{}" alt="{}" class="{}">'.format(
            src, htmllib.escape(alt, quote=True), cls.group(1) if cls else "")
    return re.sub(r'<object type="image/svg\+xml"([^>]*)>.*?</object>', obj_to_img, h, flags=re.S)


def tables(h):
    """A table wider than the screen scrolls; give its figure focus and a name (WCAG 2.1.1)."""
    # <figure> takes its accessible name from its caption; role="region" is not allowed on it
    def fix(m):
        return m.group(0).replace(m.group(1), m.group(1) + ' tabindex="0"', 1)
    h = re.sub(r'(<figure id="[^"]+" class="ltx_table")[^>]*>.*?</figure>', fix, h, flags=re.S)

    # A table outside a float, marked with \lxWithClass{opchem-scroll} (the constants page,
    # 2026-11-15; LaTeXML puts the class on the paragraph that holds the table), becomes a
    # focusable scroll region named after the heading above it.
    def wrap(m):
        heads = re.findall(r"<h\d[^>]*>(.*?)</h\d>", h[:m.start()], flags=re.S)
        name = "Table"
        if heads:
            t = re.sub(r"<annotation.*?</annotation(-xml)?>", "", heads[-1], flags=re.S)
            name = " ".join(htmllib.unescape(re.sub(r"<[^>]+>", " ", t)).split())
        return (f'<div{m.group(1)} class="ltx_para opchem-scroll table-scroll" role="region" '
                f'tabindex="0" aria-label="{htmllib.escape(name, quote=True)}">')
    return re.sub(r'<div( id="[^"]*")? class="ltx_para opchem-scroll">', wrap, h)


def header_rows(h):
    """A LaTeXML table whose header cells hold text and math can come out with no header row at all
    (no thead, no th; Table 18.1, build check of 18.4, 2026-11-15): make the first row of such a table
    column headers, so that screen readers announce them with the data cells."""
    def fix(m):
        t = m.group(0)
        if "<th" in t:
            return t
        def head(r):
            row = re.sub(r"<td(\s|>)", r'<th scope="col"\1', r.group(0))
            return row.replace("</td>", "</th>")
        return re.sub(r'<tr class="ltx_tr">.*?</tr>', head, t, count=1, flags=re.S)
    return re.sub(r'<table class="ltx_tabular.*?</table>', fix, h, flags=re.S)


def datacards(h):
    """Data collections (back matter): in each card's table the quantity is the row header and the
    other cells are data (LaTeXML guesses the first two columns as row headers); every data cell
    carries its column name, which opchem.css shows when a phone stacks the rows (2026-11-15)."""
    if "datacard" not in h:
        return h
    names = ("Value", "Source", "Used in")

    def row(m):
        cells = re.findall(r"<(th|td)([^>]*)>(.*?)</\1>", m.group(0), flags=re.S)
        if len(cells) != 4 or 'scope="col"' in m.group(0):  # the header row (header_rows made it)
            return m.group(0)
        out = ['<th scope="row"%s>%s</th>' % (cells[0][1], cells[0][2])]
        for (tag, attrs, body), name in zip(cells[1:], names):
            attrs = re.sub(r"\s*ltx_th(_row)?\b", "", attrs)
            out.append('<td%s data-label="%s">%s</td>' % (attrs, name, body))
        return '<tr class="ltx_tr">' + "".join(out) + "</tr>"

    def card(m):
        k = m.group(0).index('<tbody class="ltx_tbody">')
        return m.group(0)[:k] + re.sub(r'<tr class="ltx_tr">.*?</tr>', row, m.group(0)[k:], flags=re.S)
    h = re.sub(r'<div class="ltx_theorem box datacard">.*?<tbody class="ltx_tbody">.*?</tbody>',
               card, h, flags=re.S)

    # PC-828 (2026-11-22): a one-row card has no thead (LaTeXML guesses none), so on a phone its
    # header row stacked as data: move the header row into a thead, as on the other cards
    def thead(m):
        t = m.group(0)
        if "<thead" in t:
            return t
        return re.sub(r'(<tbody class="ltx_tbody">\s*)(<tr class="ltx_tr">\s*<th scope="col".*?</tr>)',
                      r'<thead class="ltx_thead">\2</thead>\1', t, count=1, flags=re.S)
    h = re.sub(r'<div class="ltx_theorem box datacard">(?:(?!</table>).)*</table>', thead, h, flags=re.S)

    # 2.1.1 HTML audit: the header cells of every card's thead get scope="col", as in the other tables
    def scope(m):
        return re.sub(r"<th(?![^>]*\bscope=)(?=[\s>])", '<th scope="col"', m.group(0))
    h = re.sub(r'<thead class="ltx_thead">.*?</thead>', scope, h, flags=re.S)

    # PC-827 (2026-11-22): each card's table is named by the card's title
    n = [0]

    def name(m):
        n[0] += 1
        cid = f"card-{n[0]}"
        return (f'{m.group(1)} id="{cid}"{m.group(2)}'
                f'<table aria-labelledby="{cid}" class="ltx_tabular')
    return re.sub(r'(<div class="ltx_theorem box datacard">\s*<h\d)( class="ltx_title ltx_title_theorem">'
                  r'(?:(?!<table\b).)*)<table class="ltx_tabular', name, h, flags=re.S)


def table_names(h):
    """PC-736 (2026-11-22): a numbered table is named by its caption (aria-labelledby), so a screen
    reader announces "Table 10.1: …" on entering it. A float with two tables (the halves of Table
    D.1) names each half by its caption and its first and last row labels, so the two differ."""
    def fig(m):
        f = m.group(0)
        cap = re.search(r'<figcaption( id="[^"]*")?', f)
        tabs = re.findall(r'<table class="ltx_tabular', f)
        if not cap or not tabs:
            return f
        fid = m.group(1) + "-caption"
        if not cap.group(1):
            f = f.replace("<figcaption", f'<figcaption id="{fid}"', 1)
        else:
            fid = cap.group(1)[5:-1]
        if len(tabs) == 1:
            return f.replace('<table class="ltx_tabular', f'<table aria-labelledby="{fid}" class="ltx_tabular', 1)
        tag = re.search(r'<span class="ltx_tag ltx_tag_table">(.*?)</span>', f, flags=re.S)
        captext = cell_text(tag.group(1)).rstrip(": ") if tag else "Table"

        def one(t):
            heads = [math_text(x) for x in re.findall(r'<th scope="row"[^>]*>(.*?)</th>', t.group(0), flags=re.S)]
            label = f"{captext}, rows {heads[0]} to {heads[-1]}" if heads else captext
            return t.group(0).replace('<table class="ltx_tabular',
                                      f'<table aria-label="{htmllib.escape(label, quote=True)}" class="ltx_tabular', 1)
        return re.sub(r'<table class="ltx_tabular.*?</table>', one, f, flags=re.S)
    return re.sub(r'<figure id="([^"]+)" class="ltx_table"[^>]*>.*?</figure>', fig, h, flags=re.S)


def cell_text(body):
    """The text a cell shows: tags and math annotations dropped, invisible operators removed."""
    t = re.sub(r"<annotation.*?</annotation(-xml)?>", "", body, flags=re.S)
    t = htmllib.unescape(re.sub(r"<[^>]+>", "", t))
    return " ".join(re.sub("[⁡-⁤]", "", t).split())


SUB = str.maketrans("0123456789+−-()", "₀₁₂₃₄₅₆₇₈₉₊₋₋₍₎")
SUP = str.maketrans("0123456789+−-()", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁽⁾")


# The word a screen reader hears before a letter subscript (q_R: "q sub R"), by page language;
# set per page in the loop at the end (2.1.1 HTML audit, 2026-11-25)
SUBWORD = {"en": "sub", "de": "Index", "es": "subíndice"}
LANG = ["en"]
# combining marks for accents over a symbol (ν̃, x̄, Ĥ, ẋ)
ACCENT = {"~": "̃", "˜": "̃", "̃": "̃", "¯": "̄", "¯": "̄",
          "‾": "̄", "^": "̂", "ˆ": "̂", "˙": "̇", "˙": "̇"}


def _script(s, tr):
    """A script as Unicode sub- or superscript characters, or None if it has a character with no such
    form."""
    conv = s.translate(tr)
    ok = all(c not in "0123456789+−-()" for c in conv) and \
        all(c in "₀₁₂₃₄₅₆₇₈₉₊₋₍₎⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾" for c in conv)
    return conv if ok and s else None


def _sub(s):
    """A subscript: Unicode digits and signs (H₂O); a subscript of letters only (q_R, q_{R,lost},
    σ_v) with the word a screen reader would say ("q sub R"); any other (C_{2v}) run in as before."""
    if not s:
        return ""
    conv = _script(s, SUB)
    if conv is not None:
        return conv
    if re.fullmatch(r"[^\W\d_]+(?:[ ,][^\W\d_]+)*", s):
        return f" {SUBWORD.get(LANG[0], 'sub')} {s} "  # spaces collapsed by cell_text (k sub B T)
    return s


def _sup(s):
    """A superscript: Unicode digits and signs (²⁺); any other (°, ‡, id) run in as before."""
    conv = _script(s, SUP)
    return conv if conv is not None else s


def _mtext(el):
    """The text of a MathML element, with subscripts and superscripts of digits and signs written as
    Unicode sub- and superscripts (Ru(bpy)₃²⁺), letter subscripts with a spoken "sub" (q sub R),
    prescripts before their base (¹H, ¹²C¹⁶O; PC-737, 2.1.1 HTML audit), accents as combining marks
    (ν̃), others run in as before."""
    tag = el.tag.split("}")[-1]
    if tag in ("annotation", "annotation-xml"):
        return ""
    kids = list(el)
    if tag in ("msub", "msup", "msubsup") and len(kids) >= 2:
        out = _mtext(kids[0])
        maps = {"msub": [_sub], "msup": [_sup], "msubsup": [_sub, _sup]}[tag]
        for k, f in zip(kids[1:], maps):
            out += f(_mtext(k))
        return out
    if tag == "mmultiscripts" and kids:
        # base, then (sub, sup) pairs after it, then <mprescripts/> and (sub, sup) pairs before it
        tags = [k.tag.split("}")[-1] for k in kids]
        cut = tags.index("mprescripts") if "mprescripts" in tags else len(kids)
        post, pre = kids[1:cut], kids[cut + 1:]

        def pairs(ks):
            subs = "".join(_mtext(k) for k in ks[0::2])
            sups = "".join(_mtext(k) for k in ks[1::2])
            return subs, sups
        psub, psup = pairs(pre)
        qsub, qsup = pairs(post)
        base = _mtext(kids[0])
        out = _sup(psup) + (_sub(psub) if psub else "") + base
        if not base:  # scripts on an empty base ({}_2^+ after H): they belong to what precedes
            psub, psup = psub + qsub, psup + qsup
            return _sub(psub) + _sup(psup)
        return out + _sub(qsub) + _sup(qsup)
    if tag in ("mover", "munder") and len(kids) == 2:
        acc = _mtext(kids[1]).strip()
        if acc in ACCENT:
            return _mtext(kids[0]) + ACCENT[acc]
    return (el.text or "") + "".join(_mtext(k) + (k.tail or "") for k in kids)


def math_text(body):
    """cell_text(), but each math element's scripts kept as Unicode sub- and superscripts, so that a
    hidden text alternative does not fuse a count and a charge ("Ru(bpy)32+"; PC-737, 2026-11-22)."""
    def one(m):
        try:
            el = ET.fromstring(re.sub(r"<annotation.*?</annotation(-xml)?>", "", m.group(0), flags=re.S))
        except ET.ParseError:
            return m.group(0)
        return htmllib.escape(_mtext(el), quote=False)
    body = re.sub(r"<math\b.*?</math>", one, body, flags=re.S)
    for tag, tr in (("sub", SUB), ("sup", SUP)):  # text-mode scripts of the data generator (Cu²⁺)
        body = re.sub(r"<%s\b[^>]*>(.*?)</%s>" % (tag, tag), lambda s: (
            cell_text(s.group(1)).translate(tr) if re.fullmatch(r"[\d+−\-()]+", cell_text(s.group(1)))
            else s.group(1)), body, flags=re.S)
    return cell_text(body)


CHARGE = re.compile(r"^\d*[+−-]$")
GROUPING = {"⁢", "(", ")", "[", "]"}


def _upright(el):
    """An element of a chemical formula: an upright atom symbol, a count on one, or a group of them."""
    if el.tag == "mi":
        t = el.text or ""
        return el.get("mathvariant") == "normal" or (len(t) > 1 and el.get("mathvariant") is None)
    if el.tag == "msub":
        k = list(el)
        return len(k) == 2 and _upright(k[0]) and k[1].tag == "mn"
    if el.tag == "mrow":
        k = list(el)
        return bool(k) and any(_upright(c) for c in k) and all(
            _upright(c) or (c.tag == "mo" and (c.text or "") in GROUPING) for c in k)
    return False


def _regroup(row):
    """In one row of MathML, give the charge of a polyatomic ion the whole formula as its base."""
    changed = False
    kids = list(row)
    i = 0
    while i < len(kids):
        c = kids[i]
        parts = list(c)
        if c.tag in ("msup", "msubsup") and len(parts) == (2 if c.tag == "msup" else 3):
            script = "".join(parts[-1].itertext())
            base_ok = _upright(parts[0]) and (c.tag == "msup" or parts[1].tag == "mn")
            j = i
            while j > 0 and (_upright(kids[j - 1]) or (kids[j - 1].tag == "mo" and kids[j - 1].text == "⁢")):
                j -= 1
            while j < i and kids[j].tag == "mo":  # never start the base with an invisible times
                j += 1
            if CHARGE.match(script) and base_ok and j < i:
                if c.tag == "msubsup":
                    last = ET.Element("msub")
                    last.extend(parts[:2])
                else:
                    last = parts[0]
                base = ET.Element("mrow")
                base.extend(kids[j:i] + [last])
                new = ET.Element("msup")
                new.extend([base, parts[-1]])
                new.tail = c.tail
                for k in kids[j:i + 1]:
                    row.remove(k)
                row.insert(j, new)
                kids = list(row)
                i = j
                changed = True
        i += 1
    for c in list(row):
        changed = _regroup(c) or changed
    return changed


def ion_charges(h):
    """LaTeXML attaches the charge of H3O+, H2PO4- or Ru(bpy)3 2+ to the last atom or group only, so a
    screen reader hears "H sub 3, O plus". Give the charge the whole formula as its base:
    <msup><mrow>H₃ O</mrow><mo>+</mo></msup> (PC-814, 2026-11-22). Only upright formulas (\\mathrm)
    are touched; a coefficient, an operator or a state label ends the formula. Print is unchanged."""
    def one(m):
        s = m.group(0)
        if "<msup" not in s and "<msubsup" not in s:
            return s
        try:
            el = ET.fromstring(s)
        except ET.ParseError:
            return s
        if not _regroup(el):
            return s
        return ET.tostring(el, encoding="unicode", short_empty_elements=True)
    return re.sub(r'<math\b[^>]*alttext="[^"]*\\mathrm[^"]*"[^>]*>.*?</math>', one, h, flags=re.S)


def row_headers(h):
    """In a table with a header row, the first cell of each body row labels the row (a species of a
    character table, a nucleus, a process): make it a row header, th scope="row", so a screen
    reader moving down a column announces the row (21.2 B7, 2026-11-15). Only when no first cell of
    the body is a number (a column of temperatures is data, not labels); an empty first cell stays
    a data cell. Header cells get scope="col". Data cards are done by datacards()."""
    def table(m):
        t = m.group(0)
        if "<tbody" not in t:
            return t
        head, body = t.split("<tbody", 1)
        # a header row that header_rows() made sits in the tbody: count it as the head (Table 18.3)
        hr = re.match(r'([^>]*>\s*<tr class="ltx_tr">\s*<th scope="col"(?:(?!</tr>).)*</tr>)', body, flags=re.S)
        joiner = "<tbody"
        if hr and not re.search(r"<th\b", head):
            head, body, joiner = head + "<tbody" + hr.group(1), body[hr.end():], ""
        if not re.search(r"<th\b", head):
            return t
        head = re.sub(r"<th(?=[\s>])(?![^>]*\bscope=)([^>]*)>", r'<th scope="col"\1>', head)
        rows = re.findall(r'<tr class="ltx_tr">\s*<(td|th)([^>]*)>(.*?)</\1>', body, flags=re.S)
        texts = [cell_text(r[2]) for r in rows]
        first_head = re.search(r"<th\b[^>]*>(.*?)</th>", head, flags=re.S)
        labels = first_head and LABEL_COLUMN.match(cell_text(first_head.group(1)))
        if not rows or (not labels and
                        any(x and NUMCELL.match(x) and any(c.isdigit() for c in x) for x in texts)):
            return head + joiner + body

        def first(r):
            attrs, inner = r.group(2), r.group(3)
            if not cell_text(inner) or 'scope="row"' in attrs:
                return r.group(0)
            return f'<tr class="ltx_tr">\n<th scope="row"{attrs}>{inner}</th>'
        body = re.sub(r'<tr class="ltx_tr">\s*<(td|th)([^>]*)>(.*?)</\1>', first, body, flags=re.S)
        return head + joiner + body
    return re.sub(r'<table class="ltx_tabular.*?</table>', table, h, flags=re.S)


# A first column of numbers that names its rows (the run of an experiment, Table 10.1; the M_L of a
# microstate table, Table 18.3) is a column of row headers, not data (PC-734, 2026-11-22). Matched
# on the column's header text.
LABEL_COLUMN = re.compile(r"^(Run|Orbital, ?M ?L)\b")


def stray_row_headers(h):
    """LaTeXML guesses more than the first column of some tables as row headers (the "Straight plot"
    column of Table 10.2, "Color seen" of Table 13.1) and emits them as th without scope. In the body
    of a table only the row's label is a header: every other th there becomes a data cell (PC-735,
    2026-11-22). Runs after row_headers(), which scopes the first cells."""
    def cell(m):
        attrs = re.sub(r"\s*ltx_th(_row|_column)?\b", "", m.group(1) or "")
        return f"<td{attrs}>{m.group(2)}</td>"

    def table(m):
        t = m.group(0)
        if "<tbody" not in t:
            return t
        head, body = t.split("<tbody", 1)
        return head + "<tbody" + re.sub(r"<th(?![^>]*\bscope=)(\s[^>]*)?>(.*?)</th>", cell, body,
                                        flags=re.S)
    return re.sub(r'<table class="ltx_tabular.*?</table>', table, h, flags=re.S)


def math_headers(h):
    """A header cell that holds only math has no text that axe-core accepts (empty-table-header),
    which pushed writers to text headers (21.1, 21.2, 24.1). Give it the math's text in a visually
    hidden span, and hide the math itself from screen readers, so the header is announced once, as
    text ("C2v", "σv(xz)"), while sighted readers see the typeset math (2026-11-15)."""
    def fix(m):
        attrs, inner = m.group(1), m.group(2)
        if "<math" not in inner or "visually-hidden" in inner:
            return m.group(0)
        rest = re.sub(r"<math\b.*?</math>", "", inner, flags=re.S)
        if cell_text(rest):
            return m.group(0)
        text = math_text(inner)
        if not text:
            return m.group(0)
        inner = re.sub(r"<math\b", '<math aria-hidden="true"', inner)
        return (f'<th{attrs}>{inner}<span class="visually-hidden">'
                f'{htmllib.escape(text, quote=False)}</span></th>')
    return re.sub(r"<th\b([^>]*)>(.*?)</th>", fix, h, flags=re.S)


def math_punctuation(h):
    """A comma or period right after inline math wrapped to the start of the next line at 320 px
    (21.1 B8): LaTeXML puts the punctuation after the math element, where the browser may break.
    Keep the two together in a no-wrap span (2026-11-15)."""
    # (the math may not run past its own </math>, or the span would swallow the text up to the
    #  next math that has punctuation after it; the cells of an align display, whose math LaTeXML
    #  marks \displaystyle, are left alone: there the comma may still wrap, and a no-wrap span
    #  made a 22.4 display 7 px wider than a 320 px screen)
    def keep(m):
        if 'alttext="\\displaystyle' in m.group(1)[:m.group(1).find(">")]:
            return m.group(0)
        return f'<span class="mathpunct">{m.group(1)}{m.group(2)}</span>'
    return re.sub(r'(<math\b[^>]*\bdisplay="inline"[^>]*>(?:(?!</math>).)*</math>)([.,;:!?]+)',
                  keep, h, flags=re.S)


def chem(s):
    # electron configurations (1s2s, 1s 2p) are not formulas: no subscripts (build check of 18.4)
    if re.search(r"\d[spdf](?![a-z])", s):
        return htmllib.escape(s)
    return re.sub(r"([A-Za-z\)])(\d+)", r"\1<sub>\2</sub>", htmllib.escape(s))


def details(m):
    name = re.search(r"\bcsv-([\w-]+)", m.group(1)).group(1)
    csv_path = os.path.join(DIR, name + ".csv")
    # a wide figure (\figimagewide) keeps its mark for wide_figures()
    cls = "figdetails figwide" if re.search(r"\bfigwide\b", m.group(1)) else "figdetails"
    if not os.path.exists(csv_path):  # schematics and structures: long description only
        return (f'<details class="{cls}"><summary>Long description</summary>'
                f"<p>{m.group(2)}</p></details>")
    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head = "".join(f'<th scope="col">{htmllib.escape(c)}</th>' for c in rows[0])
    body = "".join("<tr>" + f'<th scope="row">{chem(r[0])}</th>'
                   + "".join(f"<td>{htmllib.escape(c)}</td>" for c in r[1:]) + "</tr>" for r in rows[1:])
    # the region label names the CSV file, so that two data figures on one page have distinct
    # landmarks (axe landmark-unique; writer of Section 2.3, 2026-11-11)
    table = (f'<div class="table-scroll" role="region" tabindex="0" '
             f'aria-label="Data plotted in the figure, file {name}.csv">'
             f'<table class="figdata"><caption>Data plotted in the figure '
             f'(<a href="{name}.csv">download as CSV</a>)</caption>'
             f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>")
    return (f'<details class="{cls}"><summary>Long description and data</summary>'
            f"<p>{m.group(2)}</p>{table}</details>")


def figures(h):
    h = re.sub(r'<p class="([^"]*\bfigdetails\b[^"]*)"[^>]*>(.*?)</p>', details, h, flags=re.S)
    h = re.sub(r'<div class="ltx_flex_figure">\s*<div class="ltx_flex_cell[^"]*">\s*(<img[^>]*>)\s*</div>'
               r'\s*<div class="ltx_flex_break"></div>\s*<div class="ltx_flex_cell[^"]*">\s*'
               r'(<details class="figdetails[^"]*">(?:(?!</figure>).)*?</details>)\s*</div>\s*'
               r'(?:<div class="ltx_flex_break"></div>\s*)?</div>', r"\1\2", h, flags=re.S)
    # (the match may not run past its own figure: LaTeXML adds a trailing flex break to some
    #  figures, and the old pattern then swallowed the next figure; image pass, 2026-11-12)
    # The disclosure goes right after the figure element: inside it, after the figcaption, it made
    # the figcaption neither the first nor the last child of the figure (PC-705, 2026-11-22)
    return re.sub(r'(<details class="figdetails[^"]*">.*?</details>)(.*?)(</figure>)', r"\2\3\1", h,
                  flags=re.S)


def wide_figures(h):
    """A wide figure (\\figimagewide, for figure*) uses the full width of the page, not the 30rem of a
    column figure; on a phone it keeps its natural size inside a focusable region that scrolls
    sideways, so its labels stay legible (21.1's flow chart had 5 px labels at 320 px) and the page
    never widens (2026-11-15)."""
    def fix(m):
        fig = m.group(0)
        fig = fig.replace('class="ltx_figure"', 'class="ltx_figure figwide"', 1)
        tag = re.search(r'<span class="ltx_tag ltx_tag_figure">(.*?)</span>', fig, flags=re.S)
        num = " ".join(re.sub(r"<[^>]+>", "", tag.group(1)).split()).rstrip(":") if tag else "Figure"
        label = htmllib.escape(f"{num}, wide figure (scrolls sideways on a narrow screen)", quote=True)
        return re.sub(r"(<img [^>]*>)", r'<div class="fig-scroll" role="region" tabindex="0" '
                      f'aria-label="{label}">' + r"\1</div>", fig, count=1)
    # figures() puts the figure's disclosure right after it (PC-705); a wide one is marked figwide
    return re.sub(r'<figure id="[^"]+" class="ltx_figure"[^>]*>(?:(?!</figure>).)*</figure>'
                  r'(?=<details class="figdetails figwide")', fix, h, flags=re.S)


def tryit(h):
    """Replace a Try-it marker with the slider widget; its script fills in plot and readout.
    Keyboard: native range input. Screen readers: labeled slider with aria-valuetext, a polite
    live readout, and an SVG plot whose aria-label is updated with the same sentence."""
    def widget(m):
        name, desc = m.group(1), m.group(2)
        return (f'<div class="ltx_theorem tryit" data-tryit="{name}">'
                f'<h6 class="ltx_title ltx_title_theorem">Try it</h6>'
                f'<p class="ltx_p">{desc}</p>'
                f'<p class="tryit-control"><label for="tryit-{name}-t">Temperature, K</label> '
                f'<input type="range" id="tryit-{name}-t"></p>'
                f'<p class="tryit-readout" aria-live="polite"></p>'
                f'<svg class="tryit-plot" viewBox="0 0 320 200" role="img" aria-label=""></svg>'
                f'<noscript><p>This interactive figure needs JavaScript; the figure above shows '
                f'the same distribution at three temperatures.</p></noscript></div>'
                f'<script src="{name}.js" defer></script>')
    return re.sub(r'<p class="ltx_p tryit-marker tryit-([\w-]+)">(.*?)</p>', widget, h, flags=re.S)


NUMCELL = re.compile(r"^[\s+\-−]*[\d.,\s]+(?:×\s*10[\-−]?\d+)?\s*$")


def numeric_cells(h):
    """Mark table cells that hold only a number, so opchem.css right-aligns them. LaTeXML turns
    siunitx decimal alignment off, so the web edition shows numbers right-aligned, not aligned
    on the decimal point (OS, 2026-11-12)."""
    def fix(m):
        attrs, body = m.group(1), m.group(2)
        if "ltx_eqn_cell" in attrs:
            return m.group(0)
        text = re.sub(r"<annotation.*?</annotation>", "", body, flags=re.S)
        text = htmllib.unescape(re.sub(r"<[^>]+>", "", text))
        text = re.sub("[⁡-⁤   ]", "", text)
        # a list of section numbers ("14.1, 14.2") is not a number (build check of 14.4)
        if not (NUMCELL.match(text) and any(c.isdigit() for c in text)) or re.search(r",\s", text):
            return m.group(0)
        if 'class="' in attrs:
            attrs = attrs.replace('class="', 'class="num ', 1)
        else:
            attrs += ' class="num"'
        return f"<td{attrs}>{body}</td>"
    return re.sub(r"<td([^>]*)>(.*?)</td>", fix, h, flags=re.S)


def step_labels(h):
    """The step label of a mechanism display, the second aligned column "(1, −1), fast" (D27,
    formatting.md §6), sat about 2 px after its reaction in LaTeXML's table (ch10 and ch23 build
    flag B1): mark its cell, and opchem.css sets it off by 2 em (2026-11-22)."""
    # (LaTeXML sets the label, \text{(1, $-1$), fast}, as a text span in its own cell)
    return re.sub(r'<td class="([^"]*\bltx_eqn_cell\b[^"]*)"(?=>\s*<span class="ltx_text ltx_markedasmath">\(\d)',
                  r'<td class="\1 steplabel"', h)


def standard_mark(h):
    """LaTeXML writes the superscript ^\\circ (the standard-state mark) as U+2218 RING OPERATOR,
    which screen readers announce as "ring operator"; the book never uses composition, so make
    it the degree-shaped mark U+00B0 (writer of Section 3.1, 2026-11-12)."""
    # every ring operator, not only superscripts: a bare $^\circ$ has no msup (editor of 3.1)
    return h.replace("<mo>∘</mo>", "<mo>°</mo>")


def listings(h):
    """LaTeXML sets a straight quote in verbatim and \\texttt as a curly one (optimize(’b3lyp’)),
    so a Psi4 input copied from the web edition fails (orchestrator, 2026-11-15, Section 20.4 HTML):
    put the straight quotes back in code. A listing wider than a phone scrolls: give it focus."""
    def code(m):
        return m.group(1) + m.group(2).replace("’", "'").replace("‘", "`") + m.group(3)
    h = re.sub(r'(<pre class="ltx_verbatim[^>]*>)(.*?)(</pre>)', code, h, flags=re.S)
    h = re.sub(r'(<span class="ltx_text ltx_font_typewriter"[^>]*>)([^<]*)(</span>)', code, h)
    # the visible text of a URL (image credits: File:Joule's_Apparatus); its href is already right
    h = re.sub(r'(<a [^>]*class="ltx_ref ltx_url[^>]*>)([^<]*)(</a>)', code, h)
    return re.sub(r'<pre class="ltx_verbatim(?![^>]*tabindex)', '<pre tabindex="0" class="ltx_verbatim', h)


pages = sorted(glob.glob(os.path.join(DIR, "*.html")))
for path in pages:
    h = open(path, encoding="utf-8").read()
    lm = re.search(r'<html lang="([a-z]+)', h)
    LANG[0] = lm.group(1) if lm else "en"
    for step in (common, navigation, chapter_band, opener_sections, toc_labels, tryit, box_levels, step_headings,
                 solution_links, images, ion_charges,
                 figures, wide_figures, tables, header_rows, datacards, row_headers, stray_row_headers,
                 table_names, math_headers,
                 numeric_cells, step_labels, standard_mark, listings, math_punctuation):
        h = step(h)
    if os.path.basename(path) == "index.html" and not TRANSLATION:
        h = languages(h)
    open(path, "w", encoding="utf-8").write(h)
    left = h.count("�") + h.count("<object")
    print(f"{os.path.basename(path):16s} h1: {len(re.findall(r'<h1', h))}  "
          f"box titles: {len(re.findall(r'ltx_title_theorem', h))}  leftovers: {left}")
