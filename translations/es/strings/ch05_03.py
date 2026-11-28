"""Spanish strings for Section 5.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch05/ch05_03.py. Filled by the translator of Chapter 5 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch05_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch05_03_pressure.pdf, ch05_03_pressure.svg
    "ideal gas": "gas ideal",
    "liquid water": "agua líquida",
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
    "Rise in molar Gibbs energy,\n($G_\\mathrm{m}-G_\\mathrm{m}$°)/(kJ mol$^{-1}$)":
        "Aumento de energía libre de Gibbs molar,\n($G_\\mathrm{m}-G_\\mathrm{m}$°)/(kJ mol$^{-1}$)",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch05_03_pressure.csv
    # "Pressure/bar": "Presión/bar",  (common.py)
    "Ideal gas, (Gm − Gm°)/(kJ mol−1)": "Gas ideal, (Gm − Gm°)/(kJ mol−1)",
    "Liquid water, (Gm − Gm°)/(kJ mol−1)": "Agua líquida, (Gm − Gm°)/(kJ mol−1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s53-S-ratio (3 characters): "una dispersión de solo un factor de seis"
    "s53-S-ratio": "seis",
    # s53-e3-ratio (5 characters): "disminuye unas siete veces esa cantidad"
    "s53-e3-ratio": "siete",
    # s53-fig-alt (144 characters)
    # numbers: #0=298.15
    # Graph of molar Gibbs energy against pressure at #0 K: the ideal-gas curve climbs by
    # kilojoules per mole, while liquid water stays near zero.
    "s53-fig-alt": (
        'Energía libre de Gibbs molar en función de la presión a #0 K: la curva del gas ideal sube '
        'varios kilojoules por mol; la del agua líquida, casi nada.'),
    # s53-fig-long (496 characters)
    # numbers: #0=0, #1=300, #2=1, #3=−1, #4=16, #5=298.15, #6=5.71, #7=10, #8=14.1, #9=300,
    # #10=0.54, #11=300
    "s53-fig-long": (
        'El eje horizontal representa la presión, de #0 a #1 bar, y el eje vertical el aumento de la '
        'energía libre de Gibbs molar sobre su valor a #2 bar, de #3 a #4 kJ por mol, ambos a #5 K. '
        'La curva continua del gas ideal sube con fuerte pendiente a baja presión y después cada vez '
        'más despacio, siguiendo el logaritmo de la presión: llega a #6 kJ por mol, a #7 bar, y a '
        '#8 kJ por mol, a #9 bar. La línea discontinua del agua líquida es recta y queda cerca del '
        'eje: llega solo a #10 kJ por mol, a #11 bar.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
