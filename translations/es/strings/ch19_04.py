"""Spanish strings for Section 19.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch19/ch19_04.py; filled by the translator of Chapter 19 (es_tr19, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch19_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch19_04_levels.pdf, ch19_04_levels.svg
    "σ*, antibonding": "σ*, antienlazante",
    #   as received: "1π, F lone pairs"
    "#0π, F lone pairs": "#0π, pares\nsolitarios del F",
    "σ, bonding": "σ, enlazante",
    #   as received: "71% on F"
    "#0% on F": "#0 % en el F",
    "Energy, $E$/eV": "Energía, $E$/eV",
    # ch19_04_ionic.pdf, ch19_04_ionic.svg
    #   as received: "2.07%, negative end on C"
    "#0%, negative end on C": "#0 %, extremo negativo en el C",
    "#0%": "#0 %",
    "Dipole moment, $\\mu$/D": "Momento dipolar, $\\mu$/D",
    "measured $\\mu$": "$\\mu$ medido",
    "ionic limit $eR$": "límite iónico $eR$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "H 1s", "F 2p", "CO", "HI", "HBr", "HCl", "HF", "NaCl", "KCl", "LiF"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch19_04_ionic.csv
    "Molecule": "Molécula",
    "Bond length R/pm": "Longitud de enlace R/pm",
    "Measured dipole moment/D": "Momento dipolar medido/D",
    "Ionic limit eR/D": "Límite iónico eR/D",
    "Percent ionic character": "Porcentaje de carácter iónico",
    # ch19_04_levels.csv
    "Level": "Nivel",
    "Energy E/eV": "Energía E/eV",
    # ch19_04_levels.csv (body)
    "sigma*, antibonding": "sigma*, antienlazante",
    "H 1s (minus chi_M of H)": "H 1s (menos chi_M del H)",
    "F 2p and 1pi lone pairs (minus chi_M of F)": "F 2p y pares solitarios 1pi (menos chi_M del F)",
    "sigma, bonding": "sigma, enlazante",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s194-lev-alt (121 characters)
    # Level diagram for HF: the bonding level lies below the fluorine level and the antibonding
    # level above the hydrogen level.
    "s194-lev-alt": (
        "Diagrama de niveles del fluoruro de hidrógeno: el nivel enlazante queda bajo el nivel del "
        "flúor, y el antienlazante, sobre el del hidrógeno."),
    # s194-lev-long (561 characters)
    # numbers: #0=−15, #1=−3, #2=−7.18, #3=−10.41, #4=−12.70, #5=71, #6=−4.89, #7=1
    # Energy-level diagram with energy in electronvolts on the vertical axis, from #0 to #1. On
    # the left, the hydrogen 1s level at #2 eV; on the right, the fluorine 2p level at #3 eV. In
    # the middle, the bonding σ level at #4 eV, below both atomic levels and holding two
    # electrons, #5 percent on fluorine; the antibonding σ* level at #6 eV, above both; and a
    # dashed #7π level at the height of the fluorine level for the two fluorine lone pairs,
    # which find no partner on hydrogen. Dotted lines join each molecular level to the atomic
    # levels it comes from.
    "s194-lev-long": (
        "Diagrama de niveles de energía con la energía en electronvoltios en el eje vertical, de "
        "#0 a #1. A la izquierda, el nivel 1s del hidrógeno, a #2 eV; a la derecha, el nivel 2p "
        "del flúor, a #3 eV. En el centro, el nivel σ enlazante, a #4 eV, por debajo de ambos "
        "niveles atómicos, con dos electrones, un #5 por ciento en el flúor; el nivel σ* "
        "antienlazante, a #6 eV, por encima de ambos, y un nivel #7π discontinuo, a la altura del "
        "nivel del flúor, para los dos pares solitarios del flúor, que no encuentran pareja en el "
        "hidrógeno. Líneas punteadas unen cada nivel molecular con los niveles atómicos de los que "
        "procede."),
    # s194-fig-alt (151 characters)
    # numbers: #0=2, #1=84
    # Bar chart of measured dipole moments against the ionic limit eR for eight diatomic
    # molecules, from #0 percent of the limit for CO to #1 percent for LiF.
    "s194-fig-alt": (
        "Dipolos medidos frente al límite iónico en ocho moléculas diatómicas: del #0 por ciento en el "
        "monóxido de carbono al #1 por ciento en el fluoruro de litio."),
    # s194-fig-long (715 characters)
    # numbers: #0=0, #1=16, #2=83.7, #3=41.5, #4=5.80, #5=2.07
    # Horizontal bars for eight diatomic molecules, sorted from top to bottom by the measured
    # dipole moment as a percentage of the ionic limit. The horizontal axis is the dipole moment
    # in debye, from #0 to #1. For each molecule a wide dashed-outline bar shows the ionic limit
    # eR, the dipole of charges plus e and minus e at the measured bond length, and a narrow
    # solid bar inside it shows the measured dipole moment, with the percentage written at the
    # right. The three alkali halides lie near four fifths of the limit, LiF highest at #2
    # percent. The hydrogen halides fall from #3 percent for HF to #4 percent for HI. CO lies
    # lowest, at #5 percent, with its negative end on carbon. The data table gives every value.
    "s194-fig-long": (
        "Barras horizontales de ocho moléculas diatómicas, ordenadas de arriba abajo según el "
        "momento dipolar medido como porcentaje del límite iónico. El eje horizontal representa el "
        "momento dipolar en debye, de #0 a #1. Para cada molécula, una barra ancha de contorno "
        "discontinuo muestra el límite iónico eR, el dipolo de dos cargas más e y menos e a la "
        "longitud de enlace medida, y una barra estrecha continua dentro de ella muestra el momento "
        "dipolar medido, con el porcentaje escrito a la derecha. Los tres haluros alcalinos quedan "
        "cerca de las cuatro quintas partes del límite, y el fluoruro de litio es el más alto, con "
        "un #2 por ciento. Los haluros de hidrógeno bajan del #3 por ciento del fluoruro de "
        "hidrógeno al #4 por ciento del yoduro de hidrógeno. El monóxido de carbono queda el más "
        "bajo, con un #5 por ciento, y su extremo negativo está en el carbono. La tabla de datos da "
        "todos los valores."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

