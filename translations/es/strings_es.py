"""The Spanish string table of the build (translations/es): every Spanish word the build itself
writes, and the build's language settings, in one place.

Read by tools/make_wrappers.py (it writes the words into the generated wrappers, so the print overlay
opchem-es.sty and the HTML overlay opchem-html-es.tex never hard-code a Spanish word), by
postprocess_es.py (HTML interface words) and by the Python tools (decimal marker, build folder).
The box and feature names follow spec/estilo_es.md §9 (OS 17, decided 2026-11-23 with OS's "I agree
on your main recommendations"); when a name changes there, change it here only and rebuild.
Brought in line with estilo_es.md 0.2 and os_review_es.md Part C on 2026-11-23 (translator of 10.4):
Por qué importa, Idea errónea frecuente, Una mirada al pasado.
Figure strings are not here: strings/common.py and strings/<section>.py.
Owner: the build (infrastructure agent, 2026-11-23).
"""
import os
import re

# ---- settings -----------------------------------------------------------------------------------
# Decimal marker (estilo_es.md R13, OS 3): the point by default; the comma build is a switch,
# build_es.ps1 -Comma, which sets OPCHEM_ES_COMMA=1 for every tool. The two builds keep separate
# trees (build/ and build_comma/), so neither overwrites the other's figures or values.
COMMA = os.environ.get("OPCHEM_ES_COMMA", "") == "1"
DECIMAL = "," if COMMA else "."
BUILD_DIR = "build_comma" if COMMA else "build"
LANG_PDF = "es"            # \DocumentMetadata lang (R54; "es-419" if OS prefers to mark Latin America)
LANG_HTML = "es"
# Sine as "sen" (R46, OS 8); also arcsin -> arcsen. The tangent stays "tan" (Latin America).
OPERATORS = {"sin": "sen", "arcsin": "arcsen"}
# babel (R55): spanish.ldf is installed (MiKTeX babel-spanish 5.0q). es-noshorthands switches off every
# active character (it implies es-nodecimaldot: no comma for "." in math, es-noquoting, es-notilde),
# es-nolayout keeps the English book's layout (section numbers, lists), es-tabla gives "Tabla".
# Tested 2026-11-23: PDF/UA-2 pass, sen tagged as an operator in MathML.
BABEL_OPTIONS = "spanish,main=spanish,es-noshorthands,es-nolayout,es-tabla"

MINUS = "−"
NNBSP = " "   # narrow no-break space: digit groups and "20 %" in plain text (alt texts, figures)

# ---- names of the book's features (estilo_es.md §9) -----------------------------------------------
# key: the English as the English style writes it; value: Spanish. tools/make_wrappers.py turns these
# into \opchemes... macros (build/gen/<job>_words.tex) that both overlays use.
NAMES = {
    "Derivation": "Deducción",
    "Example": "Ejemplo",
    "Quick example": "Ejemplo breve",
    "Common misconception": "Idea errónea frecuente",   # estilo_es.md 0.2 (0.1: "Error frecuente")
    "In practice": "En la práctica",
    "A look back": "Una mirada al pasado",  # estilo_es.md 0.2 (0.1: "Retrospectiva")
    "Math": "Matemáticas",                 # run-in label of a Math note (never "Mate")
    "Key idea": "Idea clave",
    "Why it matters": "Por qué importa",   # estilo_es.md 0.2 (0.1: "Para qué sirve")
    "Before you start": "Conocimientos previos",
    "Sections": "Secciones",
    "Chapter summary": "Resumen del capítulo",
    "Practice and challenges": "Práctica y retos",
    "Your turn": "Ahora usted",            # \step{Ahora usted} in the sources (Method: Método,
                                           # Answer: Resolución; the translators write those)
    "Try it in the web edition": "Pruébelo en la edición web",
    "Try it": "Pruébelo",
    "Solutions": "Soluciones",
    "Section": "Sección",
    "Chapter": "Capítulo",
    "Chapters": "Capítulos",
    "Part": "Parte",
    "Figure": "Figura",
    "Table": "Tabla",
    "Contents": "Contenido",
    "Index": "Índice alfabético",
    "Back matter": "Apéndices",            # not in estilo_es.md §9 yet (provisional)
    "Run LaTeX again": "vuelva a compilar con LaTeX",
    "Semester": "Semestre",                # semester pages and their contents lines (book build)
}
# ---- book structure (tools/make_wrappers.py --book): semester and part pages, title, cover --------
# Part titles and Chapter 0 (estilo_es.md R50a; os_review_es.md Part C, OS 29; the accent of
# "Espectroscopia" is a native-reviewer question, Part B 20)
BOOK_PARTS = {
    "Thermodynamics": "Termodinámica",
    "Kinetics": "Cinética",
    "Quantum mechanics": "Mecánica cuántica",
    "Spectroscopy": "Espectroscopia",
    "Statistical mechanics": "Mecánica estadística",
}
# Chapter 0 on the semester page, until src/ch00_opener.tex gives the Spanish title
CHAPTER0_TITLE = "Fundamentos"
# PDF and HTML title of the whole book (R50a: title and subtitle)
BOOK_TITLE = "Fisicoquímica: Un libro de texto vivo y adaptable"
# page labels of the cover and its blank back (the English "Cover", "Cover verso"); provisional
COVER_WORDS = {"Cover": "Cubierta", "Cover verso": "Reverso de la cubierta"}
# labels of practice items and challenges: P10.4 (práctica), R10.2 (reto)
PRACTICE_LETTER = "P"
CHALLENGE_LETTER = "R"
# PDF title of a section or chapter build: "<TITLE>, secciones 10.4, 14.1, 25.1 (piloto)"
TITLE = "Fisicoquímica"
BUILD_TITLE_WORDS = {"section": "sección", "sections": "secciones", "chapter": "capítulo",
                     "chapters": "capítulos", "pilot": "piloto"}
# column heads of a data card (book build only)
DATACARD = {"Quantity": "Magnitud", "Value": "Valor", "Source": "Fuente", "Used in": "Usado en"}

# ---- interface words of the HTML edition (postprocess_es.py) ---------------------------------------
HTML_UI = [
    # (English as postprocess_html.py or LaTeXML writes it, Spanish)
    ('<span class="visually-hidden">Chapter ', '<span class="visually-hidden">Capítulo '),
    ('<span class="ltx_text ltx_font_italic">see also </span>', '<span class="ltx_text ltx_font_italic">véase también </span>'),
    ('<span class="ltx_text ltx_font_italic">see </span>', '<span class="ltx_text ltx_font_italic">véase </span>'),
    ('openerlabel">Why it matters.', 'openerlabel">%s.' % NAMES["Why it matters"]),
    ('openerlabel">Sections.', 'openerlabel">%s.' % NAMES["Sections"]),
    ('openerlabel">Before you start.', 'openerlabel">%s.' % NAMES["Before you start"]),
    ('aria-label="Book contents"', 'aria-label="Contenido del libro"'),
    ('<summary>Book contents</summary>', '<summary>Contenido del libro</summary>'),
    ('aria-label="Previous and next (top)"', 'aria-label="Anterior y siguiente (arriba)"'),
    ('aria-label="Previous and next (bottom)"', 'aria-label="Anterior y siguiente (abajo)"'),
    ('<span class="navword">Up:</span>', '<span class="navword">Subir:</span>'),
    ('<span class="navword">Previous:</span>', '<span class="navword">Anterior:</span>'),
    ('<span class="navword">Next:</span>', '<span class="navword">Siguiente:</span>'),
    ('aria-label="Contents"', 'aria-label="%s"' % NAMES["Contents"]),
    ('<summary>Long description and data</summary>', '<summary>Descripción detallada y datos</summary>'),
    ('<summary>Long description</summary>', '<summary>Descripción detallada</summary>'),
    ('aria-label="Data plotted in the figure, file ', 'aria-label="Datos de la figura, archivo '),
    ('<caption>Data plotted in the figure (<a href=', '<caption>Datos de la figura (<a href='),
    ('>download as CSV</a>)</caption>', '>descargar como CSV</a>)</caption>'),
    ('title="Solution of ', 'title="Resolución de '),   # strings_glossary_es approved form
    ('data-label="Value"', 'data-label="%s"' % DATACARD["Value"]),
    ('data-label="Source"', 'data-label="%s"' % DATACARD["Source"]),
    ('data-label="Used in"', 'data-label="%s"' % DATACARD["Used in"]),
    (', wide figure (scrolls sideways on a narrow screen)"', ', figura ancha (se desplaza de lado en pantallas estrechas)"'),
    ('<h6 class="ltx_title ltx_title_theorem">Try it</h6>', '<h6 class="ltx_title ltx_title_theorem">%s</h6>' % NAMES["Try it"]),
    ('>Temperature, K</label>', '>Temperatura, K</label>'),
    ('This interactive figure needs JavaScript; the figure above shows the same distribution at three '
     'temperatures.', 'Esta figura interactiva necesita JavaScript; la figura anterior muestra la misma '
     'distribución a tres temperaturas.'),
]
# the words the English binding (book/opchemhtml.sty.ltxml) hard-codes; NBSP after the box word
NBSP = " "
HTML_BINDING = [
    ('<span class="ltx_text keyidea-label">Key idea</span>',
     '<span class="ltx_text keyidea-label">%s</span>' % NAMES["Key idea"]),
    (">Derivation" + NBSP, ">%s" % NAMES["Derivation"] + NBSP),
    (">Example" + NBSP, ">%s" % NAMES["Example"] + NBSP),
    ('title="In Derivation ', 'title="En la %s ' % NAMES["Derivation"].lower()),
    ('title="Derivation ', 'title="%s ' % NAMES["Derivation"]),
    ('title="In Example ', 'title="En el %s ' % NAMES["Example"].lower()),
    ('title="Example ', 'title="%s ' % NAMES["Example"]),
]
# regular expressions after HTML_UI: (pattern, replacement)
HTML_UI_RE = [
    (r'aria-label="(Tabla [^"]*?), rows ([^"]*?) to ([^"]*)"', r'aria-label="\1, filas \2 a \3"'),
    (r'\bChapter (\d+)', r'Capítulo \1'),     # page titles, breadcrumbs, link titles (LaTeXML)
    (r'\bPart ([IVX]+)\b', r'Parte \1'),
    (r'>Back matter<', '>%s<' % NAMES["Back matter"]),
    (r'title="In ', 'title="En '),            # LaTeXML link tooltips "In 16.1 … ‣ …" (checker Ch. 16, E26)
]
# index letter groups (HTML; print: tools/index_es.ist)
INDEX_SYMBOLS = "Símbolos"
INDEX_NUMBERS = "Números"
# English interface words that must not be left on a Spanish page (postprocess_es.py)
ENGLISH_LEFT = (r"Key idea|Why it matters|Before you start|Sections\.|Derivation|Example|Long description|"
                r"Book contents|Previous|Next|Chapter|Section|Figure|Table|Practice and challenges|Solutions?|"
                r"Your turn|Method|Answer|Try it")
# English interface words in the places the build itself writes (box titles, labels, navigation,
# disclosures): these fail the Spanish pass even while English source files are fallbacks
HTML_STRICT = [
    r'ltx_title_theorem">(?:Derivation|Example|Quick example|Common misconception|In practice|A look back|Try it)\b',
    r'keyidea-label">Key idea', r'mathlabel">Math\b', r'openerlabel">(?:Why it matters|Sections|Before you start)',
    r'<summary>(?:Long description|Book contents)', r'class="navword">(?:Up|Previous|Next):',
    r'aria-label="[^"]*(?:Previous and next|Book contents|Data plotted|wide figure)',
    r'title="(?:In )?(?:Derivation|Example|Solution of) ', r'visually-hidden">Chapter ',
    r'<h[1-6][^>]*>(?:Chapter summary|Practice and challenges|Solutions|Index|Back matter)<',
    r'ltx_title_paragraph">Section ',
]
# soft hyphens for long words in HTML headings (a heading wider than a 320 px screen widens the page)
SOFT_HYPHENS = {
    "espectrofotometría": "espectro|fotometría",
}


def cs_name(en):
    """The macro of a name: "Key idea" -> opchemesKeyIdea."""
    return "opchemes" + re.sub(r"[^A-Za-z]", "", en.title())


def tex_words():
    """The \\opchemes... macros of the names and settings, for both overlays (tools/make_wrappers.py
    writes them to build/gen/<job>_words.tex)."""
    lines = ["% Spanish words of the build, from translations/es/strings_es.py; do not edit."]
    for en, es in NAMES.items():
        lines.append("\\def\\%s{%s}" % (cs_name(en), es))
    lines.append("\\def\\opchemesP{%s}\\def\\opchemesC{%s}" % (PRACTICE_LETTER, CHALLENGE_LETTER))
    for en, es in DATACARD.items():
        lines.append("\\def\\opchemesdc%s{%s}" % (re.sub(r"[^A-Za-z]", "", en.title()).replace("UsedIn", "Usedin"), es))
    for en, es in OPERATORS.items():
        lines.append("\\def\\opchemes%s{%s}" % (en, es))
    # siunitx sets numbers in math: a bare "," would be punctuation there ("340, 7 K"), so the comma
    # build's marker is the group {,} (an ordinary character)
    lines.append("\\def\\opchemesmarker{%s}" % ("{,}" if COMMA else "."))
    return "\n".join(lines) + "\n"
