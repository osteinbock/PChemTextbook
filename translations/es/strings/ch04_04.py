"""Spanish strings for Section 4.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch04/ch04_04.py. Filled by the translator of Chapter 4 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch04_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch04_04_heptane.pdf, ch04_04_heptane.svg
    "Debye extrapolation": "extrapolación de Debye",
    "crystal": "cristal",
    "liquid": "líquido",
    "melting": "fusión",
    "area = entropy gained\nwithin each phase": "área = entropía ganada\ndentro de cada fase",
    "Heat capacity over $T$,\n$(C_{p,\\mathrm{m}}/T)$/(J K$^{-2}$ mol$^{-1}$)":
        "Capacidad calorífica dividida\nentre $T$, $(C_{p,\\mathrm{m}}/T)$/(J K$^{-2}$ mol$^{-1}$)",
    #   as received: "fusion\n+76.81"
    "fusion\n+#0": "fusión\n+#0",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Molar entropy,\n$S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)":
        "Entropía molar,\n$S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "182.56 K", "298.15 K", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch04_04_heptane.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Phase": "Fase",
    "Origin of Cp,m": "Origen de Cp,m",
    # ch04_04_heptane.csv (body)
    "crystal": "cristal",
    "T^3 law from the #0 K point": "ley T^3 desde el punto a #0 K",
    "measured": "medida",
    "liquid": "líquido",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s44-fig-alt (150 characters)
    "s44-fig-alt": (
        'Dos gráficas del n-heptano: el área bajo la capacidad calorífica dividida entre la temperatura, más '
        'un escalón en la fusión, da su entropía absoluta.'),
    # s44-fig-long (772 characters)
    # numbers: #0=0, #1=310, #2=0, #3=1.3, #4=0, #5=0.590, #6=20, #7=1.01, #8=60, #9=0.81,
    # #10=182.56, #11=1.11, #12=0.75, #13=298.15, #14=0, #15=380, #16=148.6, #17=76.81,
    # #18=225.4, #19=327.45, #20=298.15
    "s44-fig-long": (
        'Ambos paneles comparten un eje horizontal de temperatura, de #0 a #1 K. El panel (a) '
        'representa la capacidad calorífica molar dividida entre la temperatura, de #2 a #3 J por '
        'kelvin al cuadrado y por mol. Una curva discontinua, la extrapolación de Debye, sube como T '
        'al cuadrado (la ley de Debye de T al cubo) desde cero, a #4 K, hasta #5, a #6 K. Los puntos '
        'medidos del cristal la continúan, alcanzan un máximo ancho de #7 cerca de #8 K y bajan '
        'hasta #9 en el punto de fusión, #10 K, marcado con una línea punteada. El líquido empieza '
        'más arriba, en #11, y baja hasta #12, a #13 K. El área sombreada bajo los puntos es la '
        'entropía ganada dentro de cada fase. El panel (b) representa la entropía molar, de #14 a #15 '
        'J por kelvin y por mol. Sube desde cero hasta #16 en el punto de fusión, salta #17 hasta '
        '#18 y vuelve a subir hasta #19, a #20 K.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
