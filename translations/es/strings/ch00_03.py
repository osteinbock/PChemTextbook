"""Spanish strings for Section 0.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch00/ch00_03.py. Filled by the translator of Chapter 0, 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch00_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch00_03_pressure.pdf, ch00_03_pressure.svg
    #   as received: "1.1 km: 1 percent low"
    "#0 km: #1 percent low": "#0 km: #1 % por debajo",
    "standard\natmosphere": "atmósfera\nestándar",
    "exponential": "exponencial",
    "straight line": "recta",
    "Altitude, $h$/km": "Altitud, $h$/km",
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch00_03_pressure.csv
    "Altitude/km": "Altitud/km",
    "Pressure, exponential/bar": "Presión, exponencial/bar",
    "Pressure, straight line/bar": "Presión, recta/bar",
    "Pressure, standard atmosphere/bar": "Presión, atmósfera estándar/bar",
    "Marker": "Marcador",
    # ch00_03_pressure.csv (body)
    "open circle, straight line #0 percent low": "círculo vacío, recta #0 % por debajo",
    "square, U.S. Standard Atmosphere": "cuadrado, atmósfera estándar de EE. UU.",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s03-fr-date: "En una carta fechada el 7 de noviembre de 1773"
    # numbers: #0=7, #1=1773
    "s03-fr-date": "#0 de noviembre de #1",
    # s03-po-date: "fechada el 10 de enero de 1891"
    # numbers: #0=10, #1=1891
    "s03-po-date": "#0 de enero de #1",
    # s03-po-nature: "la publicó en Nature el 12 de marzo de 1891"
    # numbers: #0=12, #1=1891
    "s03-po-nature": "#0 de marzo de #1",
    # s03-fe-miles: "a unas diez millas" (feminine plural; no gender change)
    "s03-fe-miles": "diez",
    # s03-fig-alt (140 characters)
    # numbers: #0=1, #1=1.1
    "s03-fig-alt": (
        "Gráfica de la presión del aire en función de la altitud: cerca del suelo coinciden la "
        "exponencial y su recta, que queda un #0 por ciento por debajo a #1 km."),
    # s03-fig-long (614 characters)
    # numbers: #0=0, #1=3, #2=0.6, #3=1.05, #4=1.013, #5=288.15, #6=0.710, #7=3, #8=0.653,
    # #9=1.1, #10=0.876, #11=1, #12=1600, #13=0.835, #14=0.838
    "s03-fig-long": (
        "Dos curvas en un eje de altitud de #0 a #1 km y un eje de presión de #2 a #3 bar. Ambas "
        "parten de #4 bar en el suelo. La presión exponencial de una atmósfera isotérmica a #5 K, "
        "una línea continua, se curva suavemente hacia arriba mientras baja y alcanza #6 bar, a "
        "#7 km. Su aproximación lineal, una línea discontinua, baja con pendiente constante y "
        "alcanza allí #8 bar. Un círculo vacío sobre la línea discontinua, en #9 km y #10 bar, "
        "marca dónde la recta queda un #11 por ciento por debajo de la exponencial. Un cuadrado "
        "relleno a #12 m marca la atmósfera estándar de EE. UU., #13 bar, ligeramente por debajo "
        "de la exponencial, que allí da #14 bar."),
    # s03-sq-ratio: "aproximadamente cuatro veces ese error"
    "s03-sq-ratio": "cuatro",
    # s03-c2-k1: "es decir, aproximadamente una" (molécula, feminine)
    "s03-c2-k1": "una",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
