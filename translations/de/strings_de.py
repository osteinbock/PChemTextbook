"""German strings of the build (translations/de): the interface words of the HTML edition
(postprocess_de.py), soft hyphens for long words in HTML headings, and the words of the book's
structure (tools/make_wrappers.py: part names, PDF title, data-card column heads).
Owner: the build (infrastructure agent A). The figure strings of the pilot moved to
strings/common.py and strings/ch10_04.py (agent B, 2026-11-22); every section's figure strings are
in strings/<section>.py. Back-matter strings: backmatter/strings_back.py, strings_data.py.
"""
import re

MINUS = "−"
NNBSP = " "   # narrow no-break space: digit groups and "20 %" in plain text (alt texts, figures)

# ---- soft hyphens for long compounds in HTML headings (build check B3: at 320 px a heading wider
# than the screen widens the page; browsers do not reliably hyphenate German headings) ----------
SOFT_HYPHENS = {
    "Reaktionsgeschwindigkeiten": "Reaktions|geschwindig|keiten",
    "Geschwindigkeitskonstanten": "Geschwindigkeits|konstanten",
    "Geschwindigkeitskonstante": "Geschwindigkeits|konstante",
    "Aktivierungsenergien": "Aktivierungs|energien",
    "Aktivierungsenergie": "Aktivierungs|energie",
    "Vertiefungsaufgaben": "Vertiefungs|aufgaben",
    "Reaktionsenergie": "Reaktions|energie",
}

# ---- interface words of the HTML edition (postprocess_de.py) -----------------------------------
HTML_UI = [
    # (English as postprocess_html.py or LaTeXML writes it, German)
    ('<span class="visually-hidden">Chapter ', '<span class="visually-hidden">Kapitel '),
    # index cross-references (LaTeXML writes \see as "see"; the print has babel's "siehe")
    ('<span class="ltx_text ltx_font_italic">see also </span>', '<span class="ltx_text ltx_font_italic">siehe auch </span>'),
    ('<span class="ltx_text ltx_font_italic">see </span>', '<span class="ltx_text ltx_font_italic">siehe </span>'),
    ('openerlabel">Why it matters.', 'openerlabel">Wozu das gut ist.'),
    ('openerlabel">Sections.', 'openerlabel">Abschnitte.'),
    ('openerlabel">Before you start.', 'openerlabel">Voraussetzungen.'),
    ('aria-label="Book contents"', 'aria-label="Inhalt des Buches"'),
    ('<summary>Book contents</summary>', '<summary>Inhalt des Buches</summary>'),
    ('aria-label="Previous and next (top)"', 'aria-label="Zurück und weiter (oben)"'),
    ('aria-label="Previous and next (bottom)"', 'aria-label="Zurück und weiter (unten)"'),
    ('<span class="navword">Up:</span>', '<span class="navword">Nach oben:</span>'),
    ('<span class="navword">Previous:</span>', '<span class="navword">Zurück:</span>'),
    ('<span class="navword">Next:</span>', '<span class="navword">Weiter:</span>'),
    ('aria-label="Contents"', 'aria-label="Inhalt"'),
    ('<summary>Long description and data</summary>', '<summary>Ausführliche Beschreibung und Daten</summary>'),
    ('<summary>Long description</summary>', '<summary>Ausführliche Beschreibung</summary>'),
    ('aria-label="Data plotted in the figure, file ', 'aria-label="Daten der Abbildung, Datei '),
    ('<caption>Data plotted in the figure (<a href=', '<caption>Daten der Abbildung (<a href='),
    ('>download as CSV</a>)</caption>', '>als CSV herunterladen</a>)</caption>'),
    ('title="Solution of ', 'title="Lösung von '),
    # whole book (2026-11-22): data cards, wide figures, two-part tables, try-it widgets
    ('data-label="Value"', 'data-label="Wert"'),
    ('data-label="Source"', 'data-label="Quelle"'),
    ('data-label="Used in"', 'data-label="Verwendet in"'),
    (', wide figure (scrolls sideways on a narrow screen)"', ', breite Abbildung (auf schmalen Bildschirmen seitlich scrollbar)"'),
    ('<h6 class="ltx_title ltx_title_theorem">Try it</h6>', '<h6 class="ltx_title ltx_title_theorem">Ausprobieren</h6>'),
    ('>Temperature, K</label>', '>Temperatur, K</label>'),
    ('This interactive figure needs JavaScript; the figure above shows the same distribution at three '
     'temperatures.', 'Diese interaktive Abbildung braucht JavaScript; die Abbildung darüber zeigt dieselbe '
     'Verteilung bei drei Temperaturen.'),
]
# regular expressions after HTML_UI: (pattern, replacement)
HTML_UI_RE = [
    (r'aria-label="(Tabelle [^"]*?), rows ([^"]*?) to ([^"]*)"', r'aria-label="\1, Zeilen \2 bis \3"'),
    (r'\bChapter (\d+)', r'Kapitel \1'),     # page titles, breadcrumbs, link titles (LaTeXML)
    (r'\bPart ([IVX]+)\b', r'Teil \1'),
    (r'>Back matter<', r'>Anhang<'),
]

# ---- book structure (tools/make_wrappers.py): semester and part pages, PDF title, cover pages ---
# Part names (OS to confirm): the term base's section headings (termbase_de_book.md B-E);
# "statistical mechanics" is "statistische Thermodynamik" there (heading E), as in German curricula.
BOOK_PARTS = {
    "Thermodynamics": "Thermodynamik",
    "Kinetics": "Kinetik",
    "Quantum mechanics": "Quantenmechanik",
    "Spectroscopy": "Spektroskopie",
    "Statistical mechanics": "Statistische Thermodynamik",
}
# Chapter 0 on the semester page, until src/ch00_opener.tex gives the German title
CHAPTER0_TITLE = "Grundlagen"
BOOK_WORDS = {
    "Title": "Physikalische Chemie: Ein lebendiges, anpassbares Lehrbuch",   # as on cover/cover_de.tex
    "Chapter": "Kapitel", "Chapters": "Kapitel", "Part": "Teil",
    "Solutions": "Lösungen",
    "Cover": "Umschlag", "Cover verso": "Umschlag innen",
    # column heads of a data card (book_print.tex, book_html.tex)
    "Quantity": "Größe", "Value": "Wert", "Source": "Quelle", "Used in": "Verwendet in",
}
