import os
"""The simplified-Chinese string table of the pilot build (translations/zh): every Chinese word the build
itself writes, and the build's language settings, in one place. Copied from translations/es/strings_es.py
and adapted by ZH-P (build-pipeline agent), 2026-11-26.

Read by tools/make_wrappers.py (it writes the words into the generated wrappers, so the print overlay
opchem-zh.sty and the HTML overlay opchem-html-zh.tex never hard-code a Chinese word), by
postprocess_zh.py (HTML interface words), by cover/make_cover_zh.py and by the Python tools.

TODO entries: the box and feature names, the cover and title words and the pilot sentence are the
decider's (shared brief: "box names ... decided by the language's decider"). Until the decider writes
them, an entry is TODO (None): the build prints the English word, tagged as English, and lists every
such entry as an English fallback ("string ..."), so the gate fails until all are filled.
The interface words marked "ZH-P proposal" are ordinary words a Chinese web page or book uses
(from memory, not verified; no native input today): the decider confirms or replaces them.
Figure strings are not here: strings/common.py and strings/<section>.py.
"""
import re

TODO = None

# ---- settings -----------------------------------------------------------------------------------
# Decimal marker: the point (Chinese uses the point; ZH-P choice, the decider confirms). There is no
# comma build in this pipeline; COMMA stays for the tools copied from Spanish.
COMMA = False
DECIMAL = "."
BUILD_DIR = "build"
# Language tags. PDF /Lang and HTML lang: "zh-Hans" (script subtag: simplified Chinese, whatever the
# region; W3C and BCP 47 practice for text in simplified characters, from memory, not verified).
# "zh-CN" (mainland region) is the alternative; both pass veraPDF (smoke test 2026-11-26).
LANG_PDF = "zh-Hans"
LANG_HTML = "zh-Hans"
# babel: the zh-Hans locale (babel-zh-Hans.ini: linebreaking = c, intraspace 0 .1 0), imported and made
# the main language by opchem-zh.sty; English stays loaded (american) for \en{...}.
BABEL_LOCALE = "zh-Hans"
# Fonts: Noto Serif SC and Noto Sans SC (SIL OFL 1.1; BUILD.md) as luaotfload fallbacks of the book's
# TeX Gyre Termes and Heros: Latin letters, digits and math stay as in the English book.
FONT_DIR = os.path.join(os.environ.get("OPCHEM_TOOLS", os.path.join(os.path.expanduser("~"), "tools")), "fonts", "noto-cjk") + os.sep
FONTS = {"serif": "NotoSerifSC-Regular.otf", "serifbold": "NotoSerifSC-Bold.otf",
         "sans": "NotoSansSC-Regular.otf", "sansbold": "NotoSansSC-Bold.otf",
         # Matplotlib figures only (compute/zh_harness.py): TrueType outlines, because Matplotlib embeds
         # fonttype 42 in the TrueType slot (B1; static instances of the google/fonts TTF, BUILD.md)
         "sans_ttf": "NotoSansSC-Regular.ttf", "sansbold_ttf": "NotoSansSC-Bold.ttf"}
# Number switches (ZH-N, research_norms.md §3; the decider confirms; each a one-line change here):
# - group_min: digit groups (thin space, never a comma) from 5 digits (12 400; 1721 ungrouped: the English
#   rule, allowed by GB/T 15835) or 4 (PEP school books: 6 398);
# - group_decimals: also group decimals (0.008 0, PEP) or not (0.0080). Applies to siunitx numbers;
#   \val outside siunitx (tools/zh_values.py) follows group_min, never groups decimals;
# - unit_product: "dot" kJ·mol⁻¹ (Chinese practice, GB 3100 allows both) or "space" kJ mol⁻¹ (English book);
# - range_phrase, range_units: ranges in \SIrange/\qtyrange "10 K～15 K" (GB/T 15834: ～, U+FF5E; the
#   unit on both ends, "repeat") or "single" (10～15 K).
# Values set by ZH-R from the rules (style_zh.md 0.2, 2026-11-26): group_min 5 and group_decimals False
# (R16: integer-only grouping, siunitx group-digits=integer); unit_product "space" (R18, provisional:
# OS Part A item 2, recommendation (a); "dot" only together with the hand-written units in math, never
# alone); range_units "single" (R22: a～b K; a percent range repeats the sign, set per unit if one occurs).
# unit_product "dot" since 2026-11-26 (OS decided Part A item 2; ZH-F3): the one switch reaches siunitx
# (sisetup below), the units typed by hand in math, \mathrm{cm^3\,molecule^{-1}\,s^{-1}} (tex_unit_products,
# applied by tools/make_wrappers.py to a copy of each source in build/gen/src/), and the figure and table
# texts (text_unit_products, applied by compute/run_zh.py).
NUMBERS = {"group_min": 5, "group_decimals": False, "unit_product": "dot", "range_phrase": "～",
           "range_units": "single"}

# a unit symbol with an optional power, in TeX math (cm^3, s^{-1}) and in plain text (cm³, s⁻¹, cm$^3$)
_UNIT = r"(?:cm|mL|L|mol|molecule|kJ|J|K|s|kg|g|m|bar|Pa|atm|eV)"
_TEX_UNIT = _UNIT + r"(?:\^(?:\d|\{-?\d+\}))?"
_TEX_PRODUCT = re.compile(r"\\mathrm\{(%s(?:\\,%s)+)\}" % (_TEX_UNIT, _TEX_UNIT))
_TXT_UNIT = _UNIT + r"(?:[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+|\$\^\{?-?\d+\}?\$)?"
# a space between two units, the second one with a negative power (cm³ molecule⁻¹ s⁻¹, kJ mol⁻¹)
_TXT_PRODUCT = re.compile(r"(?<![A-Za-z])(%s) (?=%s(?:⁻|\$\^\{-))" % (_TXT_UNIT, _UNIT))


# The dot is set close, kJ·mol⁻¹, with no math space on either side (ZH-F3, 2026-11-26): as Chinese books
# print it, and because the binary spacing of {}\cdot{} (0.22 em each side, also in LaTeXML's MathML)
# widened A = (2.0 ± 0.2) × 10⁻¹² cm³·molecule⁻¹·s⁻¹ past the 320 px screen. UNIT_DOT is the print form
# (an ordinary atom, siunitx and hand-typed units alike); html_unit_dots closes the HTML form.
UNIT_DOT = "{\\cdot}"


def tex_unit_products(t):
    """The units typed by hand in math with the half-high dot when unit_product is "dot":
    \\mathrm{cm^3\\,molecule^{-1}\\,s^{-1}} -> \\mathrm{cm^3{\\cdot}molecule^{-1}{\\cdot}s^{-1}} (UNIT_DOT, the
    form siunitx prints too); only a \\mathrm{...} made of unit symbols and \\, changes."""
    if NUMBERS["unit_product"] != "dot":
        return t
    return _TEX_PRODUCT.sub(lambda m: "\\mathrm{%s}" % m.group(1).replace("\\,", UNIT_DOT), t)


# a dot before a unit: siunitx's units carry class="ltx_unit"; units typed by hand are known by name
_HTML_DOT = re.compile(r'<mo lspace="0\.222em" rspace="0\.222em">\u22c5</mo>'
                       r'(?=(?:<msup>)?<mi\b(?:[^>]*class="ltx_unit"[^>]*>|[^>]*>%s</mi>))' % _UNIT)


def html_unit_dots(h):
    """LaTeXML writes every dot as a binary operator, <mo lspace="0.222em" rspace="0.222em">⋅</mo>; a dot
    followed by a unit symbol (cm³·molecule⁻¹, kJ·mol⁻¹) is set close, as in print (postprocess_zh.py).
    Returns (html, count)."""
    if NUMBERS["unit_product"] != "dot":
        return h, 0
    return _HTML_DOT.subn('<mo lspace="0em" rspace="0em">\u22c5</mo>', h)


def text_unit_products(s):
    """Figure and table texts: cm³ molecule⁻¹ s⁻¹ -> cm³·molecule⁻¹·s⁻¹ when unit_product is "dot". A label
    with Matplotlib math text and Chinese is drawn in Noto Sans SC (compute/zh_harness.py zh_font), whose
    U+00B7 is a full-width mark; there the dot is the math font's, $\\mathrm{·}$ (cm$^3$$\\mathrm{·}$molecule$^{-1}$)."""
    if NUMBERS["unit_product"] != "dot" or not s:
        return s
    dot = "$\\mathrm{·}$" if "$" in s else "·"
    prev = None
    while prev != s:                 # overlapping pairs (cm³ molecule⁻¹ s⁻¹) need a second pass
        prev, s = s, _TXT_PRODUCT.sub(lambda m: m.group(1) + dot, s)
    return s
MINUS = "−"
NNBSP = " "   # narrow no-break space: digit groups in plain text (alt texts, figures)

# ---- names of the book's features: TODO for the decider ---------------------------------------------
# key: the English as the English style writes it; value: Chinese. tools/make_wrappers.py turns these
# into \opchemzh... macros (build/gen/<job>_words.tex) that both overlays use.
# Values: strings_glossary_zh.md 0.2 §1b, copied by ZH-W (2026-11-26); all provisional [native] except
# Example (approved).
NAMES = {
    "Derivation": "推导",
    "Example": "例题",
    "Quick example": "小算例",
    "Common misconception": "常见误区",
    "In practice": "实际应用",
    "A look back": "历史回顾",
    "Math": "数学",                    # run-in label of a Math note
    "Key idea": "要点",
    "Why it matters": "为何重要",
    "Before you start": "预备知识",
    "Sections": "本章各节",            # opener field
    "Chapter summary": "本章小结",
    "Practice and challenges": "练习与挑战",
    "Your turn": "练习",               # \step{...} of a worked example (Method, Answer: the translators');
                                       # style_zh.md 0.3 §9 (rerun 2, 2026-12-01; was 练一练)
    "Try it in the web edition": "在线版中可动手试试",
    "Try it": "动手试试",
    "Solutions": "解答",
    "Run LaTeX again": "请重新运行 LaTeX",   # glossary 1b; only in a broken build, never in a finished PDF (B7)
    # interface words (ZH-P proposal, from memory, not verified)
    "Figure": "图",
    "Table": "表",
    "Contents": "目录",
    "Index": "索引",
    "Part": "部分",                     # printed 第二部分: number from PART_NUMERALS (strings_glossary_zh 1d)
    "Back matter": "书后部分",          # glossary 1b, provisional [native] (not 附录, "appendix")
}
# Part numerals (strings_glossary_zh.md 1d, R34): "Part II" -> 第二部分, never 部分 II. No part page is in
# the pilot build; a full-book overlay prints part_label(roman), not \partname followed by the numeral.
PART_NUMERALS = {"I": "一", "II": "二", "III": "三", "IV": "四", "V": "五"}


def part_label(roman):
    """第二部分 for "II"."""
    return "第%s%s" % (PART_NUMERALS[roman], NAMES["Part"])


# Separator between a box label or caption number and its title (R35, R28; B2, ZH-F 2026-11-26): the
# full-width colon, no space after it: 例题 10.4：由两个温度求活化能, 图 10.7：……
LABEL_SEP = "："

# Numbered forms: (prefix, suffix) around the number, with a no-break space (U+00A0) where R32 puts a
# space between Han and a digit (R34; strings_glossary_zh.md 1c; tex_words writes it as ~).
NUMBERED = {
    "Chapter": ("第 ", " 章"),   # Chapter 10 -> 第 10 章 (solutions headings)
    "Section": ("", " 节"),           # Section 10.4 -> 10.4 节 (practice group headings) [native]
    "Derivation": ("推导 ", ""),  # Derivation 10.1 -> 推导 10.1 (glossary 1c, provisional [native])
    "Example": ("例题 ", ""),     # Example 10.2 -> 例题 10.2 (glossary 1c, approved)
}
# labels of practice items and challenges: P10.4, C10.2 (glossary 1d: Latin letters kept, provisional [native])
PRACTICE_LETTER = "P"
CHALLENGE_LETTER = "C"
# index letter groups (print: makeindex headings; HTML: postprocess). Chinese headwords sort by the
# pinyin key the translator writes, \term[huohua neng]{活化能}; groups A-Z by that key.
INDEX_SYMBOLS = "符号"           # glossary 1d, provisional
INDEX_NUMBERS = "数字"           # glossary 1d, provisional

# ---- title, cover, PILOT mark ----------------------------------------------------------------------
TITLE = "物理化学"               # short title; PDF title of a section build: 物理化学：10.4 节（试译版）
BOOK_TITLE = "物理化学：持续更新、可改编的教科书"   # PDF and HTML title of the whole book (glossary 1d; ZH-T2, 2026-11-26)
# provisional (strings_glossary_zh.md 1d; OS Part A item 1): Chinese order, number before 节
BUILD_TITLE_WORDS = {"section": "节", "sections": "节", "pilot": "试译版"}
# cover lines (cover/make_cover_zh.py): title line(s), subtitle, "Started by Oliver Steinbock".
# title2 is "" on purpose: the Chinese title is one line (glossary 1d), not a TODO.
# Cover lines, alt text, page labels and the pilot sentence: glossary 1d, copied by ZH-T2 (2026-11-26).
COVER_LINES = {"title1": "物理化学", "title2": "", "subtitle": "持续更新、可改编的教科书",
               "started": "由 Oliver Steinbock 发起"}
COVER_ALT = ("白色背景上的模拟化学波：金色条带渐变为红色，每条都有细细的深色边缘，在右下方卷成一个正在破裂的螺旋波，"
             "左下方还有一些较小的碎片。")   # alt text of the cover art
COVER_WORDS = {"Cover": "封面", "Cover verso": "封面背面"}   # PDF page labels of the cover and its back
# The PILOT mark (shared brief, OS 2026-11-26): the word of the watermark stays "PILOT" (OS's word, a
# decorative artifact); the sentence in the text comes from the decider.
PILOT_MARK = "PILOT"
PILOT_SENTENCE = "这是一份试译稿：只翻译了书前部分和正文中的一节，由 Claude 智能体完成，尚未经母语为中文的读者审读。"
PILOT_SENTENCE_EN = ("This is a pilot translation of one section; no native speaker has read it yet.")

# ---- interface words of the HTML edition (postprocess_zh.py) ---------------------------------------
# (English as postprocess_html.py or LaTeXML writes it, Chinese or TODO). ZH-P proposals, from memory,
# not verified: the decider confirms.
HTML_UI = [
    ('aria-label="Book contents"', 'aria-label="全书目录"'),
    ('<summary>Book contents</summary>', '<summary>全书目录</summary>'),
    ('aria-label="Previous and next (top)"', 'aria-label="上一页和下一页（顶部）"'),
    ('aria-label="Previous and next (bottom)"', 'aria-label="上一页和下一页（底部）"'),
    ('<span class="navword">Up:</span>', '<span class="navword">上一级：</span>'),
    ('<span class="navword">Previous:</span>', '<span class="navword">上一页：</span>'),
    ('<span class="navword">Next:</span>', '<span class="navword">下一页：</span>'),
    ('aria-label="Contents"', 'aria-label="目录"'),
    ('<summary>Long description and data</summary>', '<summary>详细描述和数据</summary>'),
    ('<summary>Long description</summary>', '<summary>详细描述</summary>'),
    ('aria-label="Data plotted in the figure, file ', 'aria-label="图中数据，文件 '),
    ('<caption>Data plotted in the figure (<a href=', '<caption>图中数据（<a href='),
    ('>download as CSV</a>)</caption>', '>下载 CSV 文件</a>）</caption>'),
    ('title="Solution of ', 'title="解答：'),   # glossary 1e: title="解答：P10.4", provisional
    # LaTeXML's link tooltips "In <place>" (glossary 1e: 位于 …; B7). The space stays where R32 wants
    # one (位于 10.4 节); before a Chinese character postprocess_zh.cjk_spaces removes it (位于物理化学)
    ('title="In ', 'title="位于 '),
    (', wide figure (scrolls sideways on a narrow screen)"', '，宽图（在窄屏上可横向滚动）"'),
    ('<span class="ltx_text ltx_font_italic">see also </span>', '<span class="ltx_text ltx_font_italic">另见</span>'),
    ('<span class="ltx_text ltx_font_italic">see </span>', '<span class="ltx_text ltx_font_italic">见</span>'),
]
# regular expressions after HTML_UI: (pattern, replacement); "Chapter 10" in page titles and link titles
HTML_UI_RE = [
    (r'<span class="visually-hidden">Chapter (\d+): </span>',
     '<span class="visually-hidden">第 \\1 章：</span>'),
    (r'\bChapter (\d+)', '第 \\1 章'),
    (r'aria-label="目录: ', 'aria-label="目录：'),     # TOCWORD of the English post-processor, Chinese colon
]
# English interface words that must not be left on a Chinese page (postprocess_zh.py)
ENGLISH_LEFT = (r"Key idea|Why it matters|Before you start|Sections\.|Derivation|Example|Long description|"
                r"Book contents|Previous|Next|Chapter|Section|Figure|Table|Practice and challenges|Solutions?|"
                r"Your turn|Method|Answer|Try it")
# English interface words in the places the build itself writes (navigation, disclosures): these fail
# the Chinese pass even while English source files and TODO names are fallbacks
HTML_STRICT = [
    r'<summary>(?:Long description|Book contents)', r'class="navword">(?:Up|Previous|Next):',
    r'aria-label="[^"]*(?:Previous and next|Book contents|Data plotted|wide figure)',
    r'visually-hidden">Chapter ',
]


def todo_strings():
    """Every TODO entry of this table, as 'NAMES["Derivation"]', for the fallback list."""
    out = [f'NAMES["{k}"]' for k, v in NAMES.items() if v is None]
    out += [f'NUMBERED["{k}"]' for k, v in NUMBERED.items() if v is None]
    for name in ("PRACTICE_LETTER", "CHALLENGE_LETTER", "INDEX_SYMBOLS", "INDEX_NUMBERS", "TITLE",
                 "BOOK_TITLE", "COVER_ALT", "PILOT_SENTENCE"):
        if globals()[name] is None:
            out.append(name)
    for d in ("BUILD_TITLE_WORDS", "COVER_LINES", "COVER_WORDS"):
        out += [f'{d}["{k}"]' for k, v in globals()[d].items() if v is None]
    out += [f"HTML_UI {en!r}" for en, zh in HTML_UI if zh is None]
    return out


def word(en):
    """The Chinese name, or the English one tagged as English while the entry is TODO."""
    zh = NAMES[en]
    return zh if zh is not None else "\\en{%s}" % en


def cs_name(en):
    """The macro of a name: "Key idea" -> opchemzhKeyIdea."""
    return "opchemzh" + re.sub(r"[^A-Za-z]", "", en.title())


def tex_words():
    """The \\opchemzh... macros of the names and settings, for both overlays (tools/make_wrappers.py
    writes them to build/gen/<job>_words.tex). A TODO name prints the English inside \\en{...}."""
    lines = ["% Chinese words of the build, from translations/zh/strings_zh.py; do not edit.",
             "% A name in \\en{...} is still TODO in strings_zh.py (an English fallback)."]
    for en in NAMES:
        lines.append("\\def\\%s{%s}" % (cs_name(en), word(en)))
    for en, form in NUMBERED.items():
        if form is None:
            body = "\\en{%s}~#1" % en
        else:
            body = ("%s#1%s" % form).replace(" ", "~")
        lines.append("\\def\\%sN#1{%s}" % (cs_name(en), body))
    lines.append("\\def\\opchemzhP{%s}\\def\\opchemzhC{%s}" % (PRACTICE_LETTER or "P", CHALLENGE_LETTER or "C"))
    # the step word that \step compares with (opchem-print.sty \opchem@yourturn): plain text, no \en
    lines.append("\\def\\opchemzhYourTurnStep{%s}" % (NAMES["Your turn"] or "Your turn"))
    lines.append("\\def\\opchemzhPilotMark{%s}" % PILOT_MARK)
    lines.append("\\def\\opchemzhPilotSentence{%s}" % (PILOT_SENTENCE if PILOT_SENTENCE is not None
                                                       else "\\en{%s}" % PILOT_SENTENCE_EN))
    lines.append("\\def\\opchemzhmarker{.}")
    lines.append("\\def\\opchemzhLabelSep{%s}" % LABEL_SEP)
    lines.append("\\def\\opchemzhsisetup{%s}" % sisetup())
    return "\n".join(lines) + "\n"


def sisetup():
    """The siunitx options of NUMBERS, for both overlays (\\opchemzhsisetup in the words file)."""
    n = NUMBERS
    opts = ["output-decimal-marker={.}", "group-separator={\\,}", "group-minimum-digits=%d" % n["group_min"],
            "group-digits=%s" % ("all" if n["group_decimals"] else "integer"),
            "range-phrase={%s}" % n["range_phrase"], "range-units=%s" % n["range_units"]]
    if n["unit_product"] == "dot":
        opts.append("inter-unit-product={\\ensuremath{%s}}" % UNIT_DOT)
    return ",".join(opts)


def build_title(secs):
    """PDF title of a section build: 物理化学：10.4 节（试译版）; several sections 10.4、14.1 节. The English
    order while a word is still TODO."""
    w = BUILD_TITLE_WORDS
    word_s = w["section" if len(secs) == 1 else "sections"]
    if TITLE and word_s and w["pilot"]:
        return "%s：%s %s（%s）" % (TITLE, "、".join(secs), word_s, w["pilot"])
    return "%s, %s %s (%s)" % (TITLE or "Physical Chemistry", "Section" if len(secs) == 1 else "Sections",
                               ", ".join(secs), "pilot")


def cover_title():
    """PDF title of the cover PDF: 物理化学：封面（试译版） (ZH-F2, 2026-11-26; it was "物理化学: cover").
    The English form while a word is still TODO."""
    cover, pilot = COVER_WORDS["Cover"], BUILD_TITLE_WORDS["pilot"]
    if TITLE and cover and pilot:
        return "%s：%s（%s）" % (TITLE, cover, pilot)
    return "%s: cover" % (TITLE or "Physical Chemistry")
