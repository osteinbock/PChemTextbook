"""The Indonesian string table of the build (translations/id): every Indonesian word the build itself
writes, and the build's language settings, in one place. Pilot pipeline (ID-P), 2026-11-26, copied
from translations/es/strings_es.py and adapted.

Read by tools/make_wrappers.py (it writes the words into the generated wrappers, so the print overlay
opchem-id.sty and the HTML overlay opchem-html-id.tex never hard-code an Indonesian word), by
postprocess_id.py (HTML interface words), by cover/make_cover_id.py and by the Python tools (decimal
marker, digit groups, build folder).

TODO entries. A value None is a word the decider has not chosen yet. Until it is chosen, the build
prints the English word, lists it as a fallback (kind "string", build/gen/fallbacks_<job>.txt; the
gate fails on any fallback) and the Indonesian pass does not treat that English word as an error.
The comment after a None entry is a suggestion for the decider, marked "from memory, not verified"
unless it names its evidence; it is never used by the build. Fill a value, rebuild, and the word
reaches print, HTML and the checks at once.

Evidence used here: babel's indonesian.ldf (MiKTeX babel-indonesian v1.0n, 2025/06/01, opened
2026-11-26 at %LOCALAPPDATA%/Programs/MiKTeX/tex/latex/babel-indonesian/indonesian.ldf) defines the
captions Bab, Gambar, Tabel, Bagian, Daftar Isi, Indeks, lihat, lihat juga. Those are filled below as
provisional values (babel's choice, not yet the decider's).
Owner: the build. Figure strings are not here: strings/common.py and strings/<section>.py.
"""
import os
import re

# ---- settings -----------------------------------------------------------------------------------
# Decimal marker: the comma (confirmed by the norms research, termwork/research_norms.md: EYD V,
# PUPI III.14, teaching sources; the decider confirms). The other marker is a switch:
# build_id.ps1 -Point (or -Comma when the default is the point)
# sets OPCHEM_ID_MARKER for every tool. Each marker has its own tree, build_comma/ or build_point/,
# so neither build overwrites the other's figures or values.
DEFAULT_MARKER = "comma"          # decider: "comma" or "point"
MARKER = os.environ.get("OPCHEM_ID_MARKER", DEFAULT_MARKER)
if MARKER not in ("comma", "point"):
    raise SystemExit("strings_id: OPCHEM_ID_MARKER must be comma or point, not %r" % MARKER)
COMMA = MARKER == "comma"
DECIMAL = "," if COMMA else "."
BUILD_DIR = "build_" + MARKER
# job names carry the marker only when it is not the default (id_pilot, id_pilot_point)
JOB_SUFFIX = "" if MARKER == DEFAULT_MARKER else "_" + MARKER

# Digit groups: a thin no-break space between groups of three, from five digits (12 400; 1721 and
# 2026 stay ungrouped). Norms research (2026-11-26, I2): SI Brochure and PUPI III.14 ("dipisahkan
# oleh spasi"), as the German and Spanish editions. Never a point: the point is the general Indonesian
# thousands separator (EYD), so "12.400" beside decimal commas would be ambiguous, and in the point
# build it would read as a decimal. There is deliberately no switch for point groups.
GROUP = "thin"
GROUP_MIN_DIGITS = 5
GROUP_TEX = "\\,"                                     # in TeX (text and math): 12\,400
NNBSP = "\u202f"                                      # narrow no-break space (plain text: alt texts)
GROUP_TEXT = NNBSP                                     # in plain text: 12 400
MINUS = "\u2212"
# Percent: "5%" without a space (norms research I3: the EYD example; practice 73 : 0 and 101 : 16;
# provisional, the decider confirms). True would write a narrow no-break space (the SI form).
PERCENT_SPACE = False

# Identifiers are not numbers (spec/style_id.md R1a, 0.2, after the external review IDR-02): a \val
# whose value is a software version is printed exactly as in English in both builds, never "1,11"
# (the German and Spanish 2.1.1 print Psi4 1.11 as "1,11"). tools/id_values.py writes no Indonesian
# form for these keys. The four keys of v2.1.1, and any later key ending in -ver or -version.
PROTECTED_VALUE_KEYS = ("s203-psi-version", "s204-psi4-ver", "s213-psi-ver", "s225-psi4-ver")
PROTECTED_VALUE_RE = re.compile(r"-(?:ver|version)$")


def protected_value(key):
    """True for a \\val key whose value is an identifier (a version), not a quantity."""
    return key in PROTECTED_VALUE_KEYS or bool(PROTECTED_VALUE_RE.search(key))


LANG_PDF = "id"            # \DocumentMetadata lang (BCP 47: id = Indonesian)
LANG_HTML = "id"
# Operator names: none changed (Indonesian school and university texts write sin, cos, tan, lim;
# from memory, not verified: decider). A pair here, e.g. {"sin": "sin"}, renames \sin as in Spanish.
OPERATORS = {}
# babel: indonesian.ldf (MiKTeX babel-indonesian v1.0n) is installed; it defines no shorthands and no
# layout changes, only captions, \today and hyphenmins 2/2. Hyphenation: hyph-utf8 hyph-id.tex,
# registered as "indonesian" in MiKTeX's language.dat (checked 2026-11-26). The English style loads
# babel with "american"; this adds indonesian as the main language (\en{} switches to american).
BABEL_OPTIONS = "indonesian,main=indonesian"

# The word a screen reader hears before a letter subscript in a table heading or figure label
# (q_R: English "q sub R", German "Index", Spanish "subíndice"). Proposed: "indeks" (as the German;
# "x indeks i"); alternative "subskrip". From memory, not verified: decider and native reader.
# postprocess_id.py writes it until book/postprocess_html.py SUBWORD has an "id" entry.
SUBWORD = "indeks"

# ---- the PILOT mark (shared brief, OS 2026-11-26) --------------------------------------------------
WATERMARK = "PILOT"        # the word of the watermark (cover, small-print page, HTML start page)
# Watermark color: the palette's goldB (E7DCC4, book/opchem-print.sty). Text on it keeps at least
# 4.5:1: black 15.4, garnet 6.8, slate 10.5, slateB 5.5, cover brown 7.8 (tools/watermark_contrast.py).
WATERMARK_COLOR = "E7DCC4"
# The sentence on the small-print page and on the HTML start page that says this is a pilot
# translation of one section, not yet read by a native speaker. From the decider. Until then the
# build prints the English placeholder below, tagged as English, and lists it as a fallback.
# Filled by ID-T2 (front-matter translator), 2026-11-26, from spec/strings_glossary_id.md §1c (style_id.md R54.2).
PILOT_NOTE = ("Ini adalah terjemahan uji coba yang hanya mencakup bagian awal buku dan satu subbab. "
              "Terjemahan ini dibuat oleh agen kecerdasan buatan Claude dan belum dibaca oleh penutur asli "
              "bahasa Indonesia.")
PILOT_NOTE_PLACEHOLDER = ("This is a pilot translation of one section of the book; no native speaker "
                          "has read it yet.")

# ---- names of the book's features ----------------------------------------------------------------
# key: the English as the English style writes it; value: Indonesian, or None (TODO: decider).
# tools/make_wrappers.py turns these into \opchemid... macros (build_*/gen/<job>_words.tex).
NAMES = {
    # values from spec/strings_glossary_id.md 0.2 §1b (ID-W, 2026-11-26); status as the glossary gives it
    "Derivation": "Penurunan",                  # provisional [native]
    "Example": "Contoh Soal",                   # approved
    "Quick example": "Contoh Singkat",          # provisional [native]
    "Common misconception": "Miskonsepsi Umum",  # provisional [native]
    "In practice": "Dalam Praktik",             # provisional [native]
    "A look back": "Sekilas Sejarah",           # provisional [native]
    "Math": "Matematika",                       # provisional [native]; mixed case as the English "Math" (ID-F 2026-11-26)
    "Key idea": "Gagasan Kunci",                # provisional [native]
    "Why it matters": "Pendahuluan",            # glossary 0.3 §1b, style_id §9 (was Mengapa Ini Penting); provisional [native]
    "Before you start": "Pengetahuan Prasyarat",  # provisional [native]
    "Sections": "Subbab",                       # provisional [native]
    "Chapter summary": "Rangkuman Bab",         # approved
    "Practice and challenges": "Latihan dan Tantangan",  # provisional [native]
    "Your turn": "Giliran Anda",                # provisional [native]
    "Try it in the web edition": "Coba sendiri di edisi daring",  # provisional [native]
    "Try it": "Coba Sendiri",                   # provisional [native]
    "Solutions": "Pembahasan",                  # provisional [native]
    "Section": "Subbab",                        # approved
    "Chapter": "Bab",                   # babel indonesian.ldf \chaptername (provisional)
    "Chapters": "Bab",                          # approved (no plural marking)
    "Part": "Bagian",                   # babel indonesian.ldf \partname (provisional)
    "Figure": "Gambar",                 # babel indonesian.ldf \figurename (provisional)
    "Table": "Tabel",                   # babel indonesian.ldf \tablename (provisional)
    "Contents": "Daftar Isi",           # babel indonesian.ldf \contentsname (provisional)
    "Index": "Indeks",                  # babel indonesian.ldf \indexname (provisional)
    "Back matter": "Bagian Akhir",              # provisional [native]
    "Run LaTeX again": "Jalankan LaTeX lagi",   # provisional (a build message)
    "Semester": "Semester",             # the same word in Indonesian (KBBI; from memory, not verified)
}
# labels of practice items and challenges: P10.4 and C10.2 in English (TODO decider: letters)
PRACTICE_LETTER = "L"              # glossary §1c: L10.4 (latihan); provisional [native]
CHALLENGE_LETTER = "T"             # glossary §1c: T10.2 (tantangan); provisional [native]
# ---- book structure: part titles, title, cover ----------------------------------------------------
BOOK_PARTS = {
    "Thermodynamics": None,            # TODO decider (Termodinamika)
    "Kinetics": None,                  # TODO decider (Kinetika)
    "Quantum mechanics": None,         # TODO decider (Mekanika kuantum)
    "Spectroscopy": None,              # TODO decider (Spektroskopi)
    "Statistical mechanics": None,     # TODO decider (Mekanika statistik)
}
CHAPTER0_TITLE = None              # TODO decider (Dasar-dasar), until src/ch00_opener.tex exists
# Title, cover words, cover lines and cover alt text: filled by ID-T2, 2026-11-26, from
# spec/strings_glossary_id.md §1c (provisional [native]; R12, R53).
BOOK_TITLE = "Kimia Fisik: Buku Ajar yang Terus Diperbarui dan Dapat Diadaptasi"
TITLE = "Kimia Fisik"
# page labels of the cover and its blank back (the English "Cover", "Cover verso")
COVER_WORDS = {"Cover": "Sampul", "Cover verso": "Balik Sampul"}
# cover lines (cover/make_cover_id.py): the English cover has two title lines, the subtitle and
# "Started by Oliver Steinbock"; None keeps the English line (listed as a fallback). The English
# breaks its title only because PHYSICAL CHEMISTRY is too wide; the Indonesian title is one line,
# as the Spanish FISICOQUIMICA and the Chinese title (OS, 2026-11-26; ID-F2)
COVER_LINES = {"PHYSICAL CHEMISTRY": "KIMIA FISIK",
               "A living, adaptable textbook": "Buku Ajar yang Terus Diperbarui dan Dapat Diadaptasi",
               "Started by Oliver Steinbock": "Dirintis oleh Oliver Steinbock"}
COVER_ALT = ("Simulasi gelombang kimia di atas latar putih: pita emas yang berangsur menjadi merah, "
             "masing-masing bertepi gelap tipis, melengkung menjadi gelombang spiral yang pecah di kanan "
             "bawah, dengan pecahan yang lebih kecil di kiri bawah.")
# PDF title of a section build: "<TITLE>, <section> 10.4 (<pilot>)"
BUILD_TITLE_WORDS = {"section": "Subbab", "sections": "Subbab", "chapter": "Bab",
                     "chapters": "Bab", "pilot": "uji coba"}  # glossary §1c; provisional
# column heads of a data card (book build only)
DATACARD = {"Quantity": None, "Value": None, "Source": None, "Used in": None}   # TODO decider


def word(table, en):
    """The Indonesian of en in table, or the English while the decider has not chosen it."""
    v = table.get(en)
    return v if v else en


def name(en):
    return word(NAMES, en)


def pending():
    """Every word of this table the build prints in English because no Indonesian is chosen yet:
    [(table, English)]. tools/make_wrappers.py lists them as fallbacks."""
    out = [("NAMES", en) for en, v in NAMES.items() if not v]
    for tab, d in (("BUILD_TITLE_WORDS", BUILD_TITLE_WORDS), ("COVER_WORDS", COVER_WORDS),
                   ("COVER_LINES", COVER_LINES)):
        out += [(tab, en) for en, v in d.items() if not v]
    for key, v in (("PRACTICE_LETTER", PRACTICE_LETTER), ("CHALLENGE_LETTER", CHALLENGE_LETTER),
                   ("TITLE", TITLE), ("BOOK_TITLE", BOOK_TITLE), ("PILOT_NOTE", PILOT_NOTE),
                   ("COVER_ALT", COVER_ALT), ("INDEX_SYMBOLS", INDEX_SYMBOLS),
                   ("INDEX_NUMBERS", INDEX_NUMBERS)):
        if not v:
            out.append((key, key))
    return out


def practice_letter():
    return PRACTICE_LETTER or "P"


def challenge_letter():
    return CHALLENGE_LETTER or "C"


def title():
    return TITLE or "Physical Chemistry"


def book_title():
    return BOOK_TITLE or "Physical Chemistry: A living, adaptable textbook"


def pilot_note_tex():
    """The pilot sentence as TeX: the decider's Indonesian, or the English placeholder in \\en{}."""
    return PILOT_NOTE if PILOT_NOTE else "\\en{%s}" % PILOT_NOTE_PLACEHOLDER


def pilot_note_html():
    if PILOT_NOTE:
        return PILOT_NOTE
    return '<span lang="en">%s</span>' % PILOT_NOTE_PLACEHOLDER


# ---- interface words of the HTML edition (postprocess_id.py) ---------------------------------------
# (English as postprocess_html.py or LaTeXML writes it, Indonesian or None). A None pair is skipped
# (the English stays and is counted as pending in the Indonesian pass).
_UI = [
    ('<span class="visually-hidden">Chapter ', NAMES["Chapter"] and '<span class="visually-hidden">%s ' % NAMES["Chapter"]),
    ('<span class="ltx_text ltx_font_italic">see also </span>', '<span class="ltx_text ltx_font_italic">lihat juga </span>'),  # babel \alsoname
    ('<span class="ltx_text ltx_font_italic">see </span>', '<span class="ltx_text ltx_font_italic">lihat </span>'),  # babel \seename
    ('openerlabel">Why it matters.', NAMES["Why it matters"] and 'openerlabel">%s.' % NAMES["Why it matters"]),
    ('openerlabel">Sections.', NAMES["Sections"] and 'openerlabel">%s.' % NAMES["Sections"]),
    ('openerlabel">Before you start.', NAMES["Before you start"] and 'openerlabel">%s.' % NAMES["Before you start"]),
    # glossary §1d (ID-W, 2026-11-26): the HTML interface words
    ('aria-label="Book contents"', 'aria-label="Daftar isi buku"'),
    ('<summary>Book contents</summary>', '<summary>Daftar isi buku</summary>'),
    ('aria-label="Previous and next (top)"', 'aria-label="Sebelumnya dan berikutnya (atas)"'),
    ('aria-label="Previous and next (bottom)"', 'aria-label="Sebelumnya dan berikutnya (bawah)"'),
    ('<span class="navword">Up:</span>', '<span class="navword">Naik:</span>'),   # provisional [native]
    ('<span class="navword">Previous:</span>', '<span class="navword">Sebelumnya:</span>'),
    ('<span class="navword">Next:</span>', '<span class="navword">Berikutnya:</span>'),
    ('aria-label="Contents"', 'aria-label="%s"' % NAMES["Contents"]),
    ('aria-label="Contents: ', 'aria-label="%s: ' % NAMES["Contents"]),   # postprocess_html.toc_labels
    ('<summary>Long description and data</summary>', '<summary>Deskripsi lengkap dan data</summary>'),
    ('<summary>Long description</summary>', '<summary>Deskripsi lengkap</summary>'),
    ('aria-label="Data plotted in the figure, file ', 'aria-label="Data yang diplot dalam gambar, berkas '),
    ('<caption>Data plotted in the figure (<a href=', '<caption>Data yang diplot dalam gambar (<a href='),
    ('>download as CSV</a>)</caption>', '>unduh sebagai CSV</a>)</caption>'),
    ('title="Solution of ', 'title="Pembahasan '),   # provisional
    ('data-label="Value"', DATACARD["Value"] and 'data-label="%s"' % DATACARD["Value"]),
    ('data-label="Source"', DATACARD["Source"] and 'data-label="%s"' % DATACARD["Source"]),
    ('data-label="Used in"', DATACARD["Used in"] and 'data-label="%s"' % DATACARD["Used in"]),
    (', wide figure (scrolls sideways on a narrow screen)"', ', gambar lebar (dapat digeser ke samping pada layar sempit)"'),
    ('<h6 class="ltx_title ltx_title_theorem">Try it</h6>',
     NAMES["Try it"] and '<h6 class="ltx_title ltx_title_theorem">%s</h6>' % NAMES["Try it"]),
]
HTML_UI = [(en, idn) for en, idn in _UI if idn]
HTML_UI_PENDING = [en for en, idn in _UI if not idn]
# the words the English binding (book/opchemhtml.sty.ltxml) hard-codes; NBSP after the box word
NBSP = " "
_B = [
    ('<span class="ltx_text keyidea-label">Key idea</span>',
     NAMES["Key idea"] and '<span class="ltx_text keyidea-label">%s</span>' % NAMES["Key idea"]),
    (">Derivation" + NBSP, NAMES["Derivation"] and ">%s" % NAMES["Derivation"] + NBSP),
    (">Example" + NBSP, NAMES["Example"] and ">%s" % NAMES["Example"] + NBSP),
    # Indonesian has no grammatical gender: "In Derivation 10.2" -> "Dalam <name> 10.2" (TODO decider)
    ('title="In Derivation ', 'title="Dalam Penurunan '),     # glossary §1d, provisional
    ('title="Derivation ', NAMES["Derivation"] and 'title="%s ' % NAMES["Derivation"]),
    ('title="In Example ', 'title="Dalam Contoh Soal '),
    ('title="Example ', NAMES["Example"] and 'title="%s ' % NAMES["Example"]),
]
HTML_BINDING = [(en, idn) for en, idn in _B if idn]
# regular expressions after HTML_UI: (pattern, replacement)
HTML_UI_RE = [
    (r'aria-label="(Tabel [^"]*?), rows ([^"]*?) to ([^"]*)"', r'aria-label="\1, baris \2 sampai \3"'),   # glossary §1d
    (r'\bChapter (\d+)', r'%s \1' % NAMES["Chapter"]),     # page titles, breadcrumbs, link titles (LaTeXML)
    (r'\bPart ([IVX]+)\b', r'%s \1' % NAMES["Part"]),
    (r'>Back matter<', NAMES["Back matter"] and '>%s<' % NAMES["Back matter"]),
    (r'title="In ', 'title="Dalam '),                       # glossary §1d, provisional
]
HTML_UI_RE = [(p, r) for p, r in HTML_UI_RE if r]
# index letter groups (HTML; print: tools/index_id.ist)
INDEX_SYMBOLS = "Simbol"           # glossary §1c; provisional
INDEX_NUMBERS = "Angka"            # glossary §1c; provisional


def index_symbols():
    return INDEX_SYMBOLS or "Symbols"


def index_numbers():
    return INDEX_NUMBERS or "Numbers"


# English interface words that must not be left on an Indonesian page (postprocess_id.py)
ENGLISH_LEFT = (r"Key idea|Why it matters|Before you start|Sections\.|Derivation|Example|Long description|"
                r"Book contents|Previous|Next|Chapter|Section|Figure|Table|Practice and challenges|Solutions?|"
                r"Your turn|Method|Answer|Try it")
# English interface words in the places the build itself writes (box titles, labels, navigation,
# disclosures): these fail the Indonesian pass even while English source files are fallbacks, but
# only for the words that have an Indonesian value already (a word still TODO is a listed fallback).
_STRICT = [
    (r'ltx_title_theorem">Derivation\b', "Derivation"), (r'ltx_title_theorem">Example\b', "Example"),
    (r'ltx_title_theorem">Quick example\b', "Quick example"),
    (r'ltx_title_theorem">Common misconception\b', "Common misconception"),
    (r'ltx_title_theorem">In practice\b', "In practice"), (r'ltx_title_theorem">A look back\b', "A look back"),
    (r'ltx_title_theorem">Try it\b', "Try it"),
    (r'keyidea-label">Key idea', "Key idea"), (r'mathlabel">Math\b', "Math"),
    (r'openerlabel">Why it matters', "Why it matters"), (r'openerlabel">Sections', "Sections"),
    (r'openerlabel">Before you start', "Before you start"),
    (r'visually-hidden">Chapter ', "Chapter"),
    (r'<h[1-6][^>]*>Chapter summary<', "Chapter summary"),
    (r'<h[1-6][^>]*>Practice and challenges<', "Practice and challenges"),
    (r'<h[1-6][^>]*>Solutions<', "Solutions"), (r'<h[1-6][^>]*>Index<', "Index"),
    (r'<h[1-6][^>]*>Back matter<', "Back matter"), (r'ltx_title_paragraph">Section ', "Section"),
]
HTML_STRICT = [p for p, en in _STRICT if NAMES.get(en)]
# soft hyphens for long words in HTML headings (a heading wider than a 320 px screen widens the page)
SOFT_HYPHENS = {}


def cs_name(en):
    """The macro of a name: "Key idea" -> opchemidKeyIdea."""
    return "opchemid" + re.sub(r"[^A-Za-z]", "", en.title())


def tex_words():
    """The \\opchemid... macros of the names and settings, for both overlays (tools/make_wrappers.py
    writes them to build_*/gen/<job>_words.tex). A name still TODO prints its English word."""
    lines = ["% Indonesian words of the build, from translations/id/strings_id.py; do not edit."]
    for en in NAMES:
        lines.append("\\def\\%s{%s}" % (cs_name(en), name(en)))
    lines.append("\\def\\opchemidP{%s}\\def\\opchemidC{%s}" % (practice_letter(), challenge_letter()))
    for en in DATACARD:
        lines.append("\\def\\opchemiddc%s{%s}" % (re.sub(r"[^A-Za-z]", "", en.title()).replace("UsedIn", "Usedin"),
                                                  word(DATACARD, en)))
    for en, idn in OPERATORS.items():
        lines.append("\\def\\opchemid%s{%s}" % (en, idn))
    # siunitx sets numbers in math: a bare "," would be punctuation there ("340, 7 K"), so the comma
    # build's marker is the group {,} (an ordinary character)
    lines.append("\\def\\opchemidmarker{%s}" % ("{,}" if COMMA else "."))
    lines.append("\\def\\opchemidgroup{\\,}")
    lines.append("\\def\\opchemidgroupmin{%d}" % GROUP_MIN_DIGITS)
    lines.append("\\def\\opchemidwatermarkword{%s}" % WATERMARK)
    lines.append("\\def\\opchemidwatermarkhex{%s}" % WATERMARK_COLOR)    # print: opchem-id.sty
    lines.append("\\def\\opchemidpilotnotetext{%s}" % pilot_note_tex())
    return "\n".join(lines) + "\n"
