"""Spanish strings for Section 26.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch26/ch26_02.py. Spanish filled by the Chapter 26 translator (es_tr26), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch26_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch26_02_routes.pdf, ch26_02_routes.svg
    "count ": "recuento ",
    "Carbon monoxide": "Monóxido de carbono",
    "Ice": "Hielo",
    "Excess entropy, Δ": "Exceso de entropía, Δ",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "R", " ln 2", " ln(3/2)", "S", "/(J K⁻¹ mol⁻¹)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch26_02_routes.csv
    "Crystal": "Cristal",
    "Measured excess/(J K⁻¹ mol⁻¹)": "Exceso medido/(J K⁻¹ mol⁻¹)",
    "Uncertainty/(J K⁻¹ mol⁻¹)": "Incertidumbre/(J K⁻¹ mol⁻¹)",
    "Count": "Recuento",
    "Count value/(J K⁻¹ mol⁻¹)": "Valor del recuento/(J K⁻¹ mol⁻¹)",
    # ch26_02_routes.csv (body)
    "carbon monoxide": "monóxido de carbono",
    "not available": "no disponible",
    "ice": "hielo",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s262-c1-ice-pauling-in (3 characters); not printed in the text
    "s262-c1-ice-pauling-in": "sí",  # auto from "yes"
    # s262-fig-alt (135 characters)
    # numbers: #0=3, #1=2, #2=2
    "s262-fig-alt": (
        "Barras: el exceso de entropía estadística sobre la calorimétrica es cercano a R ln(#0/#1) "
        "en el hielo y algo menor que R ln #2 en el monóxido de carbono."),
    # s262-fig-long (474 characters)
    # numbers: #0=0, #1=7, #2=4.6, #3=2, #4=5.763, #5=3.4, #6=0.2, #7=3, #8=2, #9=3.37
    "s262-fig-long": (
        "Dos barras sobre un eje vertical de diferencia de entropía, estadística menos calorimétrica, "
        "de #0 a #1 joules por kelvin y por mol. La primera barra, el monóxido de carbono, alcanza #2; "
        "una línea discontinua por encima de ella marca el recuento para orientaciones completamente "
        "aleatorias, R ln #3 = #4. La segunda barra, el hielo, alcanza #5, con una barra de error de más "
        "o menos #6; la línea discontinua del recuento de Pauling, R ln(#7/#8) = #9, queda dentro de la "
        "barra de error. Las barras son diferencias medidas; las líneas son recuentos calculados."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
