"""Spanish strings for Section 24.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch24/ch24_01.py; Spanish filled by the Chapter 24 translator (es_tr24), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch24_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch24_01_levels.pdf, ch24_01_levels.svg
    "Magnetic field, $B_0$/T": "Campo magnético, $B_0$/T",
    "Energy, $E$/(10$^{-25}$ J)": "Energía, $E$/(10$^{-25}$ J)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "β, ¹H", "α, ¹H", "β, ¹³C", "α, ¹³C", "400.2 MHz", "60.0 MHz"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch24_01_levels.csv
    "Field B0/T": "Campo B0/T",
    "E(alpha, 1H)/(1e-25 J)": "E(alfa, 1H)/(1e-25 J)",
    "E(beta, 1H)/(1e-25 J)": "E(beta, 1H)/(1e-25 J)",
    "E(alpha, 13C)/(1e-25 J)": "E(alfa, 13C)/(1e-25 J)",
    "E(beta, 13C)/(1e-25 J)": "E(beta, 13C)/(1e-25 J)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s241-lb-jan (12 characters)
    # numbers: #0=1946
    "s241-lb-jan": "enero de #0",  # "en enero de 1946"
    # s241-lb-feb (13 characters)
    # numbers: #0=1946
    "s241-lb-feb": "febrero de #0",  # "en febrero de 1946"
    # s241-fig-alt (150 characters)
    # numbers: #0=4
    # Graph of energy against magnetic field: the two levels of hydrogen-1 fan out in proportion
    # to the field, those of carbon-13 about #0 times more slowly.
    "s241-fig-alt": "Energía en función del campo: los dos niveles del hidrógeno-1 se separan en "
                    "proporción al campo; los del carbono-13, con la pendiente dividida entre unos #0.",
    # s241-fig-long (658 characters)
    # numbers: #0=0, #1=24, #2=10, #3=25, #4=3.6, #5=3.6, #6=3.39, #7=24, #8=3.98, #9=0.851,
    # #10=1.41, #11=60.0, #12=9.40, #13=400.2
    "s241-fig-long": "El eje horizontal representa el campo magnético, de #0 a #1 teslas; el eje vertical, "
                     "la energía en unidades de #2 elevado a menos #3 joules, de menos #4 a más #5, con "
                     "una línea punteada en cero. Dos rectas continuas del hidrógeno-1 parten juntas de "
                     "campo cero; el nivel beta sube y el nivel alfa baja en proporción al campo, hasta "
                     "llegar a más y menos #6, a #7 teslas. Dos rectas discontinuas del carbono-13 hacen "
                     "lo mismo con la pendiente dividida entre #8, hasta llegar a más y menos #9. Una "
                     "barra vertical corta con topes abarca la diferencia del hidrógeno-1 a #10 teslas, "
                     "rotulada #11 megahertz, y una flecha vertical doble la abarca a #12 teslas, "
                     "rotulada #13 megahertz.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
