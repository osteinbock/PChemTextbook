"""Spanish strings for Section 5.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch05/ch05_02.py. Filled by the translator of Chapter 5 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch05_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch05_02_jt.pdf, ch05_02_jt.svg
    "measured": "medido",
    "van der Waals": "van der Waals",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Joule–Thomson coefficient, $\\mu_\\mathrm{JT}$/(K bar$^{-1}$)":
        "Coeficiente de Joule-Thomson,\n$\\mu_\\mathrm{JT}$/(K bar$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "607 K", "852 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch05_02_jt.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Measured Joule–Thomson coefficient/(K bar−1)": "Coeficiente de Joule-Thomson medido/(K bar−1)",
    "Van der Waals Joule–Thomson coefficient/(K bar−1)":
        "Coeficiente de Joule-Thomson de van der Waals/(K bar−1)",
    # ch05_02_jt.csv (body)
    "no data": "sin datos",
    "#0 (measured inversion temperature, filled triangle)":
        "#0 (temperatura de inversión medida, triángulo relleno)",
    "#0 (van der Waals inversion temperature, filled square)":
        "#0 (temperatura de inversión de van der Waals, cuadrado relleno)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s52-f-alt (151 characters)
    # numbers: #0=852, #1=607
    # Graph of the Joule–Thomson coefficient of nitrogen against temperature: the van der Waals
    # estimate changes sign at #0 K, the measured values at #1 K.
    "s52-f-alt": (
        'Coeficiente de Joule-Thomson del nitrógeno en función de T: la estimación de '
        'van der Waals cambia de signo a #0 K, y los datos medidos, a #1 K.'),
    # s52-f-long (651 characters)
    # numbers: #0=125, #1=900, #2=1, #3=−0.1, #4=0.85, #5=25, #6=150, #7=700, #8=0.78, #9=150,
    # #10=0.21, #11=300, #12=607, #13=0.62, #14=240, #15=300, #16=0.24, #17=852
    "s52-f-long": (
        'El eje horizontal representa la temperatura, de #0 a #1 K, y el eje vertical el '
        'coeficiente de Joule-Thomson del nitrógeno a #2 bar, de #3 a #4 K por bar, con una línea '
        'punteada en cero. Los círculos vacíos, los valores medidos cada #5 K entre #6 y #7 K, bajan '
        'con fuerte pendiente desde #8 K por bar, a #9 K, hasta #10 K por bar, a #11 K, y luego se '
        'aplanan; pasan por cero a #12 K, punto que marca un triángulo relleno. La curva '
        'discontinua de van der Waals empieza más abajo, en #13 K por bar, corta los puntos medidos '
        'cerca de #14 K, queda ligeramente por encima de ellos a #15 K, con #16 K por bar, y baja '
        'más despacio a alta temperatura, de modo que solo pasa por cero a #17 K, punto que marca un '
        'cuadrado relleno.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
