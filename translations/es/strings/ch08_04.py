"""Spanish strings for Section 8.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch08/ch08_04.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch08_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch08_04_ammonia.pdf, ch08_04_ammonia.svg
    "industrial\nrange": "intervalo\nindustrial",
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
    "Ammonia mole fraction, $x$(NH$_3$)": "Fracción molar de amoníaco, $x$(NH$_3$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "600 K", "700 K", "800 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch08_04_ammonia.csv
    # "Pressure/bar": "Presión/bar",  (common.py)
    "x(NH3) at #0 K": "x(NH3) a #0 K",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s84-q-side1 (5 characters)
    # above
    "s84-q-side1": "por encima de",
    # s84-q-side2 (5 characters)
    # below
    "s84-q-side2": "por debajo de",
    # s84-q-side3 (5 characters)
    # below
    "s84-q-side3": "por debajo de",
    # s84-q-nreal (3 characters)
    "s84-q-nreal": "dos",  # auto from "two": check the grammar in context
    # s84-fig-alt (151 characters)
    # Graph of equilibrium ammonia mole fraction against pressure on a logarithmic axis: the
    # fraction rises with pressure and is lower at higher temperature.
    "s84-fig-alt": (
        'Gráfica de la fracción molar de amoníaco en el equilibrio frente a la presión, eje logarítmico: sube con la presión y es menor a mayor temperatura.'),
    # s84-fig-long (674 characters)
    # numbers: #0=1, #1=1000, #2=0, #3=1, #4=1, #5=3, #6=1, #7=600, #8=0.55, #9=200, #10=0.76,
    # #11=1000, #12=700, #13=0.30, #14=200, #15=0.57, #16=1000, #17=800, #18=0.14, #19=200,
    # #20=0.38, #21=1000, #22=150, #23=300
    # The horizontal axis shows the total pressure from #0 to #1 bar on a logarithmic scale, the
    # vertical axis the mole fraction of ammonia from #2 to #3. Three curves, computed for a
    # feed of nitrogen and hydrogen in the ratio #4 to #5 treated as ideal gases, rise from near
    # zero at #6 bar. The solid curve for #7 kelvin lies highest, reaching #8 at #9 bar and #10
    # at #11 bar. The dashed curve for #12 kelvin reaches #13 at #14 bar, marked by a filled
    # circle, the converter conditions, and #15 at #16 bar. The dash-dot curve for #17 kelvin
    # lies lowest, with #18 at #19 bar and #20 at #21 bar. A shaded band from #22 to #23 bar
    # marks the pressures of industrial converters.
    "s84-fig-long": (
        'El eje horizontal representa la presión total, de #0 a #1 bar, en escala logarítmica, y el eje vertical, la fracción molar de amoníaco, de #2 a #3. '
        'Tres curvas, calculadas para una alimentación de nitrógeno e hidrógeno en la proporción #4 a #5 tratados como gases ideales, parten de casi cero, en #6 bar, y suben. '
        'La curva continua, para #7 kelvin, es la más alta: alcanza #8, a #9 bar, y #10, a #11 bar. '
        'La curva discontinua, para #12 kelvin, alcanza #13, a #14 bar, punto marcado con un círculo relleno, las condiciones del reactor, y #15, a #16 bar. '
        'La curva de trazo y punto, para #17 kelvin, es la más baja, con #18, a #19 bar, y #20, a #21 bar. '
        'Una banda sombreada entre #22 y #23 bar marca las presiones de los reactores industriales.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

