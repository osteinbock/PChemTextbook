"""Chinese pass over the HTML pages, run after the English postprocess_html.py (translations/zh).
Copied from translations/es/postprocess_es.py (2026-11-23) and adapted by ZH-P, 2026-11-26.

Usage: python -I translations/zh/postprocess_zh.py <html dir> --lang-only
       python -I translations/zh/postprocess_zh.py <html dir> [--fallbacks FILE]

--lang-only (before the English post-processor): sets the page language, <html lang="zh-Hans">
(strings_zh.LANG_HTML), so that book/postprocess_html.py picks its language-keyed words (TOCWORD,
SUBWORD; tools/run_postprocess_html.py adds the Chinese ones in memory).
The main pass (after it):
- adds the Chinese style: the font stack (the book's Latin fonts first, then system CJK fonts, no web
  font: every current desktop and phone system has a simplified-Chinese font), line height, strict
  line breaking, Chinese text in italic from a sans face (Chinese has no italic);
- R55: every Han run in italic text is wrapped in <span class="zh-up"> and set upright (upright_han);
- removes white space between two Chinese characters (a source line break inside Chinese text, which
  browsers may show as a space; print does the same, zh_spaces.lua);
- gives the English words that \\en marks (class opchem-en) lang="en" (WCAG 3.1.2);
- replaces the interface words (strings_zh.HTML_UI, HTML_UI_RE) and the words the English binding
  hard-codes (Key idea, Derivation, Example); a TODO name stays English inside <span lang="en">;
- figure data tables: a true minus;
- start page (index.html): the PILOT mark (an inline SVG, aria-hidden, behind the text) and the pilot
  sentence (strings_zh.PILOT_SENTENCE; while TODO the English placeholder in lang="en").
Any English interface word left in what the build writes (navigation, disclosures) fails the pass;
other English words are counted while English source files or TODO strings are in the build.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strings_zh as S  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
DIR = sys.argv[1]
CJKC = "\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef"
CJK = re.compile("[%s]" % CJKC)
SERIF_CJK = '"Noto Serif SC", "Noto Serif CJK SC", "Source Han Serif SC", "Songti SC", STSong, SimSun, serif'
SANS_CJK = '"Noto Sans SC", "Noto Sans CJK SC", "Source Han Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif'
CSS = ('<style>/* simplified-Chinese edition (translations/zh/postprocess_zh.py) */\n'
       ':root { --serif: "TeX Gyre Termes", "Times New Roman", Times, %s;\n'
       '  --sans: "TeX Gyre Heros", Arial, Helvetica, %s; }\n'
       'body { line-height: 1.7; line-break: strict; }\n'
       'em, i, .ltx_font_italic { font-family: "TeX Gyre Termes", "Times New Roman", Times, %s; }\n'
       '/* R55: Han never slants. Han runs in italic text are wrapped in .zh-up (upright_han below):\n'
       '   upright, in the sans face (Hei), as in print; Latin around them keeps its italic. Second line\n'
       '   of defense: no synthesized oblique in italic contexts (CJK fonts have no italic). */\n'
       '.zh-up { font-style: normal; font-family: %s; }\n'
       'em, i, .ltx_font_italic, .ltx_emph, .keyidea { font-synthesis: weight; }\n'
       'h1, h2, h3, h4, h5, h6 { overflow-wrap: break-word; }\n'
       '.ltx_page_main { position: relative; z-index: 0; }\n'
       '.pilot-mark { position: absolute; top: 4rem; left: 0; right: 0; z-index: -1; overflow: hidden;\n'
       '  pointer-events: none; }\n'
       '.pilot-mark svg { display: block; width: 100%%; height: auto; }\n'
       '.pilot-note { font-weight: bold; }\n'
       '/* R33 (B5): a formula and the full-width mark next to it stay on one line (math_nobr); an\n'
       '   inline block no wider than the line, so a formula wider than the screen with its mark still\n'
       '   reflows (the mark then goes below it) instead of widening the page */\n'
       '.zh-nobr { display: inline-block; max-width: 100%%; text-indent: 0; }\n'
       '/* R57 (B4): first-line indent of two Chinese characters in body paragraphs, also the first after a\n'
       '   heading; only the first text block of a paragraph (the text after a display continues it); not\n'
       '   in boxes, lists, captions, the opener or the start page title block */\n'
       ':is(.ltx_chapter, .ltx_section, .ltx_subsection, .ltx_subsubsection, .ltx_paragraph, .ltx_appendix)\n'
       '  > .ltx_para > .ltx_p:first-child:not(.keyidea) { text-indent: 2em; }\n'
       '</style>\n</head>') % (SERIF_CJK, SANS_CJK, SANS_CJK, SANS_CJK)
LEFT = re.compile(r">[^<]*\b(%s)\b[^<]*<" % S.ENGLISH_LEFT)
LEFT_ATTR = re.compile(r'\b(?:title|aria-label|alt)="[^"]*\b(%s)\b[^"]*"' % S.ENGLISH_LEFT)
INLINE = r"(?:<(?:/?(?:span|a|em|strong|b|i|sup|sub))\b[^>]*>)+"
NBSP = "\u00a0"
# PILOT mark color: #E8E8E8 as in print (tools/contrast_zh.py: body text 11.66:1, garnet 7.52:1 on it)
MARK = ('<div class="pilot-mark" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 420" '
        'focusable="false"><text x="300" y="250" text-anchor="middle" transform="rotate(-35 300 210)" '
        'font-family="TeX Gyre Heros, Arial, sans-serif" font-weight="700" font-size="190" fill="#E8E8E8">'
        '%s</text></svg></div>' % S.PILOT_MARK)


def set_lang(h):
    h = re.sub(r'<html lang="[A-Za-z\-]+"', '<html lang="%s"' % S.LANG_HTML, h, count=1)
    return h.replace('<meta name="keywords" lang="en"', '<meta name="keywords" lang="%s"' % S.LANG_HTML)


if "--lang-only" in sys.argv:
    pages = sorted(glob.glob(os.path.join(DIR, "*.html")))
    for path in pages:
        h = open(path, encoding="utf-8").read()
        open(path, "w", encoding="utf-8").write(set_lang(h))
    print("postprocess_zh --lang-only: %d pages set to lang=%s" % (len(pages), S.LANG_HTML))
    sys.exit(0)


def outside(h, func):
    """Apply func to the parts of h outside <math>, <script>, <style> and <pre>."""
    parts = re.split(r"(<(math|script|style|pre)\b.*?</\2>)", h, flags=re.S)
    out = []
    i = 0
    while i < len(parts):
        out.append(func(parts[i]))
        if i + 1 < len(parts):
            out.append(parts[i + 1])
        i += 3
    return "".join(out)


def cjk_spaces(h):
    """White space between two Chinese characters, also across inline tags, is removed."""
    n = [0]

    def text(t):
        def sub(pat, rep, s):
            s2, k = re.subn(pat, rep, s)
            n[0] += k
            return s2
        t = sub(r"(?<=[%s])[ \t\r\n]+(?=[%s])" % (CJKC, CJKC), "", t)
        t = sub(r"(?<=[%s])[ \t\r\n]+(%s)(?=[%s])" % (CJKC, INLINE, CJKC), r"\1", t)
        t = sub(r"(?<=[%s])(%s)[ \t\r\n]+(?=[%s])" % (CJKC, INLINE, CJKC), r"\1", t)
        return t
    body = h.split("<body", 1)
    if len(body) == 2:
        h = body[0] + "<body" + outside(body[1], text)
    return h, n[0]


def lang_en(h):
    """English words in the Chinese text (\\en, opchem-html-zh.tex: class opchem-en) get lang="en"."""
    count = [0]

    def tag(m):
        s = m.group(0)
        if re.search(r"\slang=", s):
            return s
        count[0] += 1
        return s[:-1] + ' lang="en">'
    h = re.sub(r'<[a-z][a-z0-9]*\b[^>]*\bclass="[^"]*\bopchem-en\b[^"]*"[^>]*>', tag, h)
    return h, count[0]


def binding_words(h):
    """The words book/opchemhtml.sty.ltxml hard-codes: Key idea, and Derivation/Example before a number."""
    k = S.NAMES["Key idea"]
    h = h.replace('<span class="ltx_text keyidea-label">Key idea</span>',
                  '<span class="ltx_text keyidea-label">%s</span>' % k if k else
                  '<span class="ltx_text keyidea-label" lang="en">Key idea</span>')
    # opener labels (binding and book/postprocess_html.py): "Why it matters." -> 本章导读： (glossary 1e,
    # R35: a full-width colon for the English period)
    for en in ("Why it matters", "Sections", "Before you start"):
        if S.NAMES[en]:
            h = h.replace('openerlabel">%s.' % en, 'openerlabel">%s：' % S.NAMES[en])
    for en in ("Derivation", "Example"):
        form = S.NUMBERED[en]
        if form:
            h = re.sub(r">%s%s(\d+\.\d+)" % (en, NBSP), lambda m: ">%s%s%s" % (form[0], m.group(1), form[1]), h)
            # "In Derivation 10.1" (位于 from HTML_UI, glossary 1e) -> 位于推导 10.1; "Derivation 10.1" -> 推导 10.1
            h = re.sub(r'title="(位于 |In )?%s (\d+\.\d+)' % en,
                       lambda m: 'title="%s%s%s%s' % ("位于" if m.group(1) else "", form[0], m.group(2), form[1]), h)
        else:
            h = h.replace(">%s%s" % (en, NBSP), '><span lang="en">%s</span>%s' % (en, NBSP))
    return h


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
ITALIC_CLASS = re.compile(r'\bclass="[^"]*\b(?:ltx_font_italic|ltx_emph|keyidea)\b')
UPRIGHT_CLASS = re.compile(r'\bclass="[^"]*\b(?:ltx_font_upright|zh-up)\b')
TOKEN = re.compile(r"(<(math|script|style|pre|svg)\b.*?</\2>|<!--.*?-->|<[^>]+>)", re.S)
# a run of Han (with full-width marks); the marks Chinese shares with English (“ ” ‘ ’ — … ·) join a
# run only next to Han, as zh_punct.lua takes them from Noto in print
SHARED = "‘’“”—…·"
HAN_RUN = re.compile("[%s%s]*[%s][%s%s]*" % (CJKC, SHARED, CJKC, CJKC, SHARED))


def upright_han(h):
    """R55 (style_zh.md): Han characters are never slanted. Every run of Han inside italic text
    (em, i, .ltx_font_italic, .ltx_emph, the key idea .keyidea) is wrapped in <span class="zh-up">,
    which the CSS sets upright in the sans face (Hei), as print sets Chinese in \\textit from Noto Sans
    SC. Latin text in the same span keeps its italic; math, svg and lang="en" spans are left alone."""
    body = h.split("<body", 1)
    if len(body) != 2:
        return h, 0
    parts = TOKEN.split(body[1])          # text, tag, group 2 (math/script/... or None), text, ...
    out, stack, n = [], [], 0
    i = 0
    while i < len(parts):
        text = parts[i]
        if text and stack and stack[-1][1]:
            text, k = HAN_RUN.subn(lambda m: '<span class="zh-up">%s</span>' % m.group(0), text)
            n += k
        out.append(text)
        if i + 1 < len(parts):
            tag = parts[i + 1]
            out.append(tag)
            m = re.match(r"<(/?)([A-Za-z][A-Za-z0-9]*)\b", tag)
            if m and not parts[i + 2]:        # an ordinary tag (math, svg, script, style, pre: skipped whole)
                name = m.group(2).lower()
                if m.group(1):
                    while stack:
                        if stack.pop()[0] == name:
                            break
                elif name not in VOID and not tag.endswith("/>"):
                    italic = stack[-1][1] if stack else False
                    if name in ("em", "i") or ITALIC_CLASS.search(tag):
                        italic = True
                    if UPRIGHT_CLASS.search(tag) or re.search(r'\slang="en', tag):
                        italic = False
                    stack.append((name, italic))
        i += 3
    return body[0] + "<body" + "".join(out), n


def figdata(h):
    """The cells of the figure data tables: a true minus."""
    def table(m):
        return re.sub(r"(<td[^>]*>)-(?=\d)", "\\1\u2212", m.group(0))
    return re.sub(r'<table class="figdata">.*?</table>', table, h, flags=re.S)


CLOSING = "。，、；：？！）》”"
OPENING = "（《“"


def label_colons(h):
    """B2 (R35, R28): the full-width colon of strings_zh.LABEL_SEP after a box label with its number
    (例题 10.4：…, written by the binding as "Example 10.4:&nbsp;"), after a caption number (图 10.7：…,
    LaTeXML "Figure 10.7: ") and in the tooltips that repeat them; no space after it."""
    sep = S.LABEL_SEP
    n = [0]

    def sub(pat, rep, s):
        s2, k = re.subn(pat, rep, s)
        n[0] += k
        return s2
    # box titles: <h3 class="... ltx_title_theorem">例题 10.4:&nbsp;标题 (any label with a colon there)
    h = sub(r'(ltx_title_theorem">[^<:]*?):[  ]', r"\1" + sep, h)
    # captions: <span class="ltx_tag ltx_tag_figure">图 10.7: </span>
    h = sub(r'(ltx_tag_(?:figure|table)">[^<:]*?\d):[  ]*(?=</span>)', r"\1" + sep, h)
    # tooltips: title="推导 10.1: …", title="位于例题 10.4: …"
    h = sub(r'(title="[^"]*?(?:%s|%s)[  ]?\d+\.\d+):[  ]' % (S.NAMES["Derivation"], S.NAMES["Example"]),
            r"\1" + sep, h)
    return h, n[0]


MATH_PUNCT = re.compile(r"([%s]?)(<math\b(?:(?!<math\b).)*?</math>)([%s]?)" % (OPENING, CLOSING), re.S)


def math_nobr(h):
    """B5 (R33) in HTML: Chrome breaks between an inline <math> (an atomic inline) and the punctuation
    after it, so that 。 or ， starts a line, and between （ and a formula; a U+2060 word joiner does not
    stop it (tested 2026-11-26). The formula and the mark next to it are wrapped in
    <span class="zh-nobr">, an inline block no wider than the line (white-space: nowrap widened the
    page at 320 px where formula and mark together are wider than the screen)."""
    n = [0]

    def wrap(m):
        if not m.group(1) and not m.group(3):
            return m.group(0)
        n[0] += 1
        return '<span class="zh-nobr">%s%s%s</span>' % (m.group(1), m.group(2), m.group(3))
    return MATH_PUNCT.sub(wrap, h), n[0]


def chapter_titles(h):
    """B7: "第 10 章 反应速率与基元反应" in every tooltip; cjk_spaces had removed the space after 章 in
    some (第 10 章反应速率…). Only inside title attributes; prose such as 第 10 章讨论 is untouched."""
    return re.sub(r'title="[^"]*"', lambda m: re.sub(r"(第 \d+ 章)(?=[%s])" % CJKC, r"\1 ", m.group(0)), h)


def start_page(h):
    """The PILOT mark and the pilot sentence under the start page's title."""
    if 'class="pilot-mark"' in h:
        return h
    m = re.search(r"</h1>", h)
    if not m:
        return h
    if S.PILOT_SENTENCE:
        note = '<p class="ltx_p pilot-note">%s</p>' % S.PILOT_SENTENCE
    else:
        note = '<p class="ltx_p pilot-note" lang="en">%s</p>' % S.PILOT_SENTENCE_EN
    return h[:m.end()] + "\n" + MARK + "\n" + note + h[m.end():]


fallback_sources = 0
if "--fallbacks" in sys.argv:
    fb = sys.argv[sys.argv.index("--fallbacks") + 1]
    if os.path.exists(fb):
        fallback_sources = sum(1 for l in open(fb, encoding="utf-8") if l.startswith(("source", "generated", "string")))
bad, strict, pages, tot = [], [], sorted(glob.glob(os.path.join(DIR, "*.html"))), [0, 0, 0, 0, 0]
for path in pages:
    name = os.path.basename(path)
    h = open(path, encoding="utf-8").read()
    h = set_lang(h)
    if ('lang="%s"' % S.LANG_HTML) not in h[:300]:
        bad.append((name, "no lang"))
    h = h.replace("</head>", CSS, 1)
    for en, zh in S.HTML_UI:
        if zh is not None:
            h = h.replace(en, zh)
    for pat, rep in S.HTML_UI_RE:
        h = re.sub(pat, rep, h)
    h = binding_words(h)
    h, ncol = label_colons(h)
    h, nsp = cjk_spaces(h)
    h = chapter_titles(h)
    h, nwj = math_nobr(h)
    h, ndot = S.html_unit_dots(h)         # unit dots set close, as in print (R18)
    tot[3] += ncol
    tot[4] += nwj
    h, nen = lang_en(h)
    h, nup = upright_han(h)               # after lang_en: lang="en" spans are skipped
    tot[2] += nup
    h = figdata(h)
    if name == "index.html":
        h = start_page(h)
    open(path, "w", encoding="utf-8").write(h)
    tot[0] += nsp
    tot[1] += nen
    if len(pages) <= 25:
        print("%-16s spaces between Chinese characters removed: %3d  English spans: %d" % (name, nsp, nen))
    body = re.sub(r"<(script|style|math)\b.*?</\1>", "", h, flags=re.S)
    body = re.sub(r'<([a-z0-9]+)\b[^>]*\blang="en"[^>]*>.*?</\1>', "", body, flags=re.S)   # tagged English
    for m in LEFT.finditer(body):
        bad.append((name, m.group(1), m.group(0)[:100]))
    for m in LEFT_ATTR.finditer(body):
        bad.append((name, m.group(1), m.group(0)[:100]))
    for pat in S.HTML_STRICT:             # words the build writes: never allowed, fallbacks or not
        for m in re.finditer(pat, h):
            strict.append((name, m.group(0)[:100]))
print("Chinese pass: %d pages; spaces between Chinese characters removed %d; English spans lang=en %d; "
      "Han runs in italic set upright (R55) %d; full-width label colons (R35) %d; formulas kept on the line "
      "of the mark next to them (R33) %d" % (len(pages), tot[0], tot[1], tot[2], tot[3], tot[4]))
for s in strict:
    print("English interface word left:", s)
if strict:
    print("Chinese pass: %d English interface words in what the build writes" % len(strict))
    sys.exit(1)
if fallback_sources and bad:
    per = {}
    for b in bad:
        per[b[0]] = per.get(b[0], 0) + 1
    print("English words left: %d on %d pages (expected with %d English fallback file(s) or TODO string(s) in "
          "this build); most: %s" % (len(bad), len(per), fallback_sources,
                                     ", ".join("%s %d" % kv for kv in sorted(per.items(), key=lambda x: -x[1])[:8])))
    sys.exit(0)
for b in bad:
    print("English left:", b)
print("Chinese pass: %d problems" % len(bad))
sys.exit(1 if bad else 0)
