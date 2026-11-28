"""Spanish strings for Section 9.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch09/ch09_02.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch09_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch09_02_harned.pdf, ch09_02_harned.svg
    #   as received: "tangent at 298.15 K,\nslope −0.646 mV K$^{-1}$"
    "tangent at #0 K,\nslope #1 mV K$^{-1}$": "tangente a #0 K,\npendiente #1 mV K$^{-1}$",
    "measured": "medidos",
    "fit": "ajuste",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Standard potential, $E$°/V": "Potencial estándar, $E$°/V",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch09_02_harned.csv
    "Temperature/°C": "Temperatura/°C",
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Standard potential, measured/V": "Potencial estándar, medido/V",
    "Standard potential, fit/V": "Potencial estándar, ajuste/V",
    "Tangent at #0 K/V": "Tangente a #0 K/V",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s92-fig-alt (130 characters)
    # Graph of the standard potential of the hydrogen–silver chloride cell against temperature:
    # it falls steadily as the cell is warmed.
    "s92-fig-alt": (
        'Gráfica del potencial estándar de la celda de hidrógeno-cloruro de plata en función de la temperatura: disminuye monótonamente al calentar la celda.'),
    # s92-fig-long (718 characters)
    # numbers: #0=265, #1=375, #2=0.155, #3=0.245, #4=17, #5=0.2366, #6=273, #7=0.1651, #8=368,
    # #9=273, #10=363, #11=−0.49, #12=−0.96, #13=368, #14=298.15, #15=0.22234, #16=−0.646,
    # #17=285, #18=315
    # The horizontal axis shows the temperature from #0 to #1 kelvin, the vertical axis the
    # standard potential from #2 to #3 V. #4 measured points (open circles) run from #5 V at #6
    # kelvin down to #7 V at #8 kelvin. A solid fit curve, drawn from #9 to #10 kelvin, passes
    # through all the points it spans and bends downward, its slope steepening from #11 to #12
    # mV per kelvin; the last point, at #13 kelvin, lies beyond its end. The point at #14
    # kelvin, #15 V, is filled, and a dashed straight line touches the curve there with a slope
    # of #16 mV per kelvin. The tangent and the curve stay within about a millivolt of each
    # other between #17 and #18 kelvin and separate at the ends of the range.
    "s92-fig-long": (
        'El eje horizontal representa la temperatura, de #0 a #1 kelvin, y el eje vertical, el potencial estándar, de #2 a #3 V. '
        'Hay #4 puntos medidos (círculos vacíos), que van desde #5 V, a #6 kelvin, hasta #7 V, a #8 kelvin. '
        'Una curva de ajuste continua, trazada de #9 a #10 kelvin, pasa por todos los puntos que abarca y se curva hacia abajo, y su pendiente se hace más pronunciada, de #11 a #12 mV por kelvin; el último punto, a #13 kelvin, queda más allá de su extremo. '
        'El punto a #14 kelvin, con #15 V, está relleno, y una recta discontinua toca allí la curva con una pendiente de #16 mV por kelvin. '
        'La tangente y la curva se mantienen a menos de un milivolt una de otra entre #17 y #18 kelvin y se separan en los extremos del intervalo.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

