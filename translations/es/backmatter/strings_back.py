"""Spanish strings of the generated front and back matter (backmatter/make_back_es.py).

Owner: the build (infrastructure agent of the full Spanish run, Opus 5.5, 2026-11-24), on the model
of translations/de/backmatter/strings_back.py. Terms from spec/termbase_es_book.md 0.3 (frozen at
6a96b512): constante de los gases ideales, constante de Planck reducida, radio de Bohr, magnetón de
Bohr, constante de estructura fina, número de onda, atmósfera estándar, incertidumbre, capacidad
calorífica molar, potencial estándar de reducción as the table's subject, electrodo estándar de
hidrógeno, coeficiente de temperatura, energía de ionización, símbolo de término, longitud de enlace
en el equilibrio, constante rotacional; otherwise the names of the CEM Spanish SI brochure and
CODATA usage. Unit names in words: joule, watt (R18). Numbers are never here (siunitx and the
English generators print them); make_back_es.py checks that every string keeps the English digits.
The card names and quantity labels of the data collections, and the full image-credit texts, are
in strings_data.py.
"""

# ---- constants page (book/compute/make_constants.py) --------------------------------------------
# applied in order to every line (exact substrings)
CONSTANTS_PHRASES = [
    ("Physical constants", "Constantes físicas"),
    ("{\\raggedright Each row reads as an equation: ", "{\\raggedright Cada fila se lee como una ecuación: "),
    ("$ means $", "$ significa $"),
    ("The relative uncertainty is the estimated uncertainty divided by the value of the constant, "
     "using values recommended by CODATA.",
     "La incertidumbre relativa es la incertidumbre estimada dividida entre el valor de la constante; "
     "los valores son los recomendados por CODATA."),
    ("\\subsection*{Constants}", "\\subsection*{Constantes}"),
    ("\\subsection*{Combinations at ", "\\subsection*{Combinaciones a "),
    ("\\subsection*{Conversions}", "\\subsection*{Conversiones}"),
    ("Constant & Quantity/unit & {CODATA 2022 value} & Relative uncertainty & {In this book}\\\\",
     "Constante & Magnitud/unidad & {Valor CODATA 2022} & Incertidumbre relativa & {En este libro}\\\\"),
    ("Combination & Quantity/unit & {Full value} & Relative uncertainty & {In this book}\\\\",
     "Combinación & Magnitud/unidad & {Valor completo} & Incertidumbre relativa & {En este libro}\\\\"),
    ("Conversion & Quantity/unit & {Full value} & Relative uncertainty & {In this book}\\\\",
     "Conversión & Magnitud/unidad & {Valor completo} & Incertidumbre relativa & {En este libro}\\\\"),
    ("{\\tablenote{The text uses the values in the last column and carries more digits only inside a",
     "{\\tablenote{El texto usa los valores de la última columna y solo arrastra más cifras dentro de un"),
    ("calculation that needs them. An exact value has no uncertainty; an ellipsis means that its",
     "cálculo que las necesita. Un valor exacto no tiene incertidumbre; los puntos suspensivos indican que sus"),
    ("digits continue.}\\par}", "cifras continúan.}\\par}"),
]
CONSTANTS_HEADS = ("Constante", "Combinación", "Conversión")
CONSTANTS_EXACT = "exacto"
CONSTANT_NAMES = {
    "Cesium-133 hyperfine frequency": "Frecuencia hiperfina del cesio-133",
    "Speed of light in vacuum": "Velocidad de la luz en el vacío",
    "Planck constant": "Constante de Planck",
    "Elementary charge": "Carga elemental",
    "Boltzmann constant": "Constante de Boltzmann",
    "Avogadro constant": "Constante de Avogadro",
    "Luminous efficacy": "Eficacia luminosa",
    "Reduced Planck constant": "Constante de Planck reducida",
    "Gas constant": "Constante de los gases ideales",
    "Faraday constant": "Constante de Faraday",
    "Electron mass": "Masa del electrón",
    "Proton mass": "Masa del protón",
    "Atomic mass constant": "Constante de masa atómica",
    "Vacuum permittivity": "Permitividad del vacío",
    "Bohr radius": "Radio de Bohr",
    "Hartree energy": "Energía de Hartree",
    "Rydberg constant": "Constante de Rydberg",
    "Fine-structure constant": "Constante de estructura fina",
    "Bohr magneton": "Magnetón de Bohr",
    "Electron $g$-factor": "Factor $g$ del electrón",
    "Molar thermal energy": "Energía térmica molar",
    "Thermal energy per molecule": "Energía térmica por molécula",
    "The same in electron volts": "La misma en electronvoltios",
    "Thermal voltage": "Tensión térmica",
    "Energy per tenfold change in $K$": "Energía por cada factor de diez en $K$",
    "Thermal energy as a wavenumber": "Energía térmica como número de onda",
    "Ideal-gas molar volume, $p^\\circ=\\SI{1}{\\bar}$": "Volumen molar del gas ideal, $p^\\circ=\\SI{1}{\\bar}$",
    "Electron volt as a molar energy": "Electronvoltio como energía molar",
    "Molar energy per wavenumber": "Energía molar por número de onda",
    "Photon energy times wavelength": "Producto de la energía del fotón y la longitud de onda",
    "Second radiation constant": "Segunda constante de radiación",
    "Hartree energy in electron volts": "Energía de Hartree en electronvoltios",
    "Hartree energy as a molar energy": "Energía de Hartree como energía molar",
    "Standard atmosphere": "Atmósfera estándar",
}

# ---- "Subíndices del inglés" (front matter, after the constants page; estilo_es.md R45, §6a) -----
SUBSCRIPTS_TITLE = "Subíndices del inglés"
SUBSCRIPTS_INTRO = (
    "La mayoría de los subíndices de este libro se leen como palabras españolas (vap, vaporización; "
    "fus, fusión; r, reacción) o son los de la IUPAC. Unos pocos abrevian palabras inglesas que no se "
    "leen como españolas; se conservan porque así se escriben en la bibliografía y en los programas de "
    "cálculo de todo el mundo. La tabla da para cada uno la palabra inglesa y su significado; el texto "
    "explica cada uno una vez, donde aparece por primera vez.")
SUBSCRIPTS_HEAD = ("Subíndice", "Palabra inglesa", "Significado")
# (subscript, English word, Spanish meaning), in the order of estilo_es.md R45; set upright on the
# page, the English word tagged as English (\en)
SUBSCRIPTS = [
    ("mix", "mixing", "mezcla"),
    ("rms", "root mean square", "media cuadrática"),
    ("IC", "internal conversion", "conversión interna"),
    ("ISC", "intersystem crossing", "cruce intersistemas"),
    ("JT", "Joule–Thomson", "Joule-Thomson (nombres propios)"),
    ("b", "boiling", "ebullición"),
    ("m", "melting", "fusión"),
    ("unf", "unfolding", "desplegamiento"),
    ("mp", "most probable", "más probable"),
    # added in the book-wide pass (2026-11-25): every other subscript the chapters explain "del inglés"
    ("f", "freezing", "congelación"),
    ("even", "even split", "reparto a partes iguales"),
    ("app", "apparent", "aparente"),
    ("u", "upper", "superior"),
    ("l", "lower", "inferior"),
    ("in", "incident", "incidente"),
    ("q", "quenching", "desactivación"),
    ("p", "pump", "bombeo"),
    ("ph", "photon", "fotón"),
    ("w", "white (matter)", "sustancia blanca"),
]

# ---- "Variantes regionales" (back matter; estilo_es.md R11, R12) ---------------------------------
VARIANTS_TITLE = "Variantes regionales"
VARIANTS_INTRO = (
    "Este libro usa una sola forma para cada término: la más extendida en los cursos universitarios, "
    "con preferencia por el uso de América Latina. Otras formas son habituales en algunos países o en "
    "otra tradición. La tabla reúne esos pares en orden alfabético: la forma de este libro, la otra "
    "forma, dónde se usa (si las fuentes lo indican) y la sección donde el texto nombra la otra forma, "
    "entre paréntesis, junto al término. Si el texto no nombra la otra forma, la columna Sección da la "
    "sección donde el término aparece por primera vez o, si no hay una, “–”. Cuando la forma de este "
    "libro es una entrada del índice alfabético, el índice remite de la otra forma a la de este libro "
    "con un “véase”.")
VARIANTS_HEAD = ("En este libro", "Otra forma", "Dónde se usa", "Sección")
VARIANTS_FIRST_ROWS = 38          # the first table, under the introduction
VARIANTS_ROWS_PER_TABLE = 52      # a page in \tablefont under its heading (tested 2026-11-24: 41 rows fill two thirds)
# the term base's note on an equivalent (the parenthesis after it) -> the "Dónde se usa" cell;
# "" prints "–" (a note on the evidence, not a place). Every note must be here (make_back_es.py).
VARIANT_WHERE = {
    "": "",
    "Spain": "España",
    "Latin America": "América Latina",
    "WP title": "",
    "Spain; WP title": "España",
    "Mexico": "México",
    "Argentina": "Argentina",
    "Argentina, Colombia, Chile": "Argentina, Colombia, Chile",
    "IUPAC; WP title": "IUPAC",
    "Spain, Argentina": "España, Argentina",
    "Mexico, Argentina": "México, Argentina",
    "ES": "España",
    "Mexico, memory": "México",
    "Spain; once in the preface": "España",
    "Spain, Colombia; WP title": "España, Colombia",
    "Spain; WP title, Solvente→": "España",
    "Latin America, less common": "América Latina (menos frecuente)",
    "classroom; es.wikipedia and IUPAC advise against it": "uso en clase",
    "Mexico; OpenStax": "México",
    "Spain; RAE; OpenStax glossary": "España",
    "also correct; not the term, because 'razón' also means 'reason' in the same sentences": "",
    "mem": "",
    "Mexico, Chile, half of Spain": "México, Chile, parte de España",
    "IUPAC": "IUPAC",
    "Spain; WP Foco calórico": "España",
    "Spain; WP title Rendimiento térmico": "España",
    "IUPAC style": "IUPAC",
    "Spain, Colombia; WP→Mezcla ideal": "España, Colombia",
    "Spain; WP title Tampón químico": "España",
    "Mexican school usage": "México (enseñanza media)",
    "what most kinetics notes say": "apuntes de cinética",
    "WP title; OpenStax": "",
    "not searched": "",
    "Argentina, Chile": "Argentina, Chile",
    "WP title; Chile, Mexico": "Chile, México",
    "WP": "",
    "MX/LatAm": "México, América Latina",
    "WP title; Mexico": "México",
    "analytical chemistry": "química analítica",
    "Latin America, memory": "América Latina",
    "Mexican school level": "México (enseñanza media)",
    "REE, ESR": "",
    "STO": "",
    "Spain, chemistry": "España",
    "biology, physiology": "biología, fisiología",
    "systematic": "nombre sistemático",
    "still current in courses, Educación Química UNAM 2021": "cursos universitarios",
    # rows folded in during the full run (orchestrator); a new note stops make_back_es.py until it is here
    "Spain; named once at the first use, 1.1": "España",
}
# a note not in VARIANT_WHERE (added during the run): these region names, where the note has them;
# otherwise "–" (make_back_es.py prints a warning with the note)
VARIANT_REGIONS = [("Spain", "España"), ("Latin America", "América Latina"), ("Mexico", "México"),
                   ("Argentina", "Argentina"), ("Colombia", "Colombia"), ("Chile", "Chile"), ("Peru", "Perú"),
                   ("Venezuela", "Venezuela"), ("Cuba", "Cuba"), ("Uruguay", "Uruguay"), ("IUPAC", "IUPAC")]
# notes that mark an English term or acronym named once (R59b, R59c): not regional variants; the
# index leads from them to the Spanish headword (tools/index_forms.py)
VARIANT_NOT_REGIONAL = {"English, italic, lang=en", "English acronym"}
# rows whose cells do not split mechanically: English column of the term base -> the pairs
# (form of this book, other form, where)
VARIANT_ROWS = {
    "step (of a mechanism) / step (of a calculation)": [("etapa", "paso", "México")],
    "joule, watt, hertz (unit names in words)": [("joule", "julio", "España"), ("watt", "vatio", "España")],
    "heat reservoir ◆": [("reservorio térmico", "foco térmico", "España"),
                         ("reservorio caliente", "foco caliente", "España"),
                         ("reservorio frío", "foco frío", "España")],
    "cell potential ◆": [("potencial de celda", "fuerza electromotriz", "uso antiguo")],
    "amount (n, of a substance) (also: amount of substance / amount of gas; number of moles)":
        [("cantidad de sustancia", "número de moles", "uso en clase")],
    "open / filled circles ◆": [("círculos vacíos", "círculos abiertos", "")],
}

# ---- data collections (book/compute/make_data.py) -----------------------------------------------
DATA_HEADINGS = {
    "Data": "Datos",
    "Substances": "Sustancias",
    "Comparison tables": "Tablas comparativas",
    "Sources": "Fuentes",
}
DATA_WORDS = {
    "(continued)": "(continuación)",
    "table, 1 row": "tabla, 1 fila",
    "table, N rows": "tabla, N filas",
    "parameter set": "conjunto de parámetros",
}
DATA_PHASES = {"(s, diamond)": "(s, diamante)", "(s, graphite)": "(s, grafito)"}
from strings_prose import DATA_PROSE  # noqa: E402  (the long strings: backmatter/strings_prose.py)
# unit words in the value column (the registry's unit text, set upright by make_data.py)
DATA_UNITS = {r"$\mathrm{mm\,Hg\,per\,hour}$": r"$\mathrm{mm\,Hg}$ por hora"}

# ---- image credits (book/compute/make_credits.py) -----------------------------------------------
CREDITS_HEADINGS = {"Image credits": "Créditos de las imágenes"}
CREDITS_PROSE = {}
# the reference words of the first argument of \imagecredit, in this order
CREDITS_WHERE = [(", Figure~\\ref", ", figura~\\ref"), ("Section~\\ref", "Sección~\\ref"),
                 ("Figure~\\ref", "Figura~\\ref"), ("Chapter~\\ref", "Capítulo~\\ref")]
