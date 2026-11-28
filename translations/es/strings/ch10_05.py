"""Spanish strings for Section 10.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch10/ch10_05.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch10_05
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_05_falloff.pdf, ch10_05_falloff.svg
    "high-pressure\nlimit, $k_∞$":
        "límite de\nalta presión, $k_∞$",
    #   as received: "low-pressure limit, $k_0$\n(slope 1)"
    "low-pressure limit, $k_0$\n(slope #0)":
        "límite de\nbaja presión, $k_0$\n(pendiente #0)",   # three lines: on two, the first line ran into the vertical axis
    "Lindemann":
        "Lindemann",
    "evaluated":
        "recomendada",
    "Pressure of N$_2$, $p$/bar":
        "Presión de N$_2$, $p$/bar",
    "Rate constant, $k$/s$^{-1}$":
        "Constante de velocidad, $k$/s$^{-1}$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "1 bar"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch10_05_falloff.csv
    "Pressure of N2/bar":
        "Presión de N2/bar",
    "Evaluated rate constant/s-1":
        "Constante de velocidad recomendada/s-1",
    "Lindemann rate constant/s-1":
        "Constante de velocidad de Lindemann/s-1",
    "Low-pressure limit k0/s-1":
        "Límite de baja presión k0/s-1",
    "High-pressure limit/s-1":
        "Límite de alta presión/s-1",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s105-fig-alt (157 characters)
    # Log-log graph of the N2O5 dissociation rate constant against N2 pressure: it levels off at
    # high pressure and falls in proportion to pressure at low pressure.
    "s105-fig-alt":
        "Ejes logarítmicos: la constante de velocidad de disociación del N2O5 se estabiliza a presión de nitrógeno alta y crece en proporción a ella a presión baja.",
    # s105-fig-long (888 characters)
    # numbers: #0=0.0001, #1=100, #2=298, #3=0.0001, #4=1, #5=6.90, #6=1, #7=2.3, #8=0.0001,
    # #9=0.001, #10=1, #11=4.45, #12=1, #13=6.1, #14=100, #15=0.023, #16=6.75, #17=1
    # Both axes are logarithmic. The horizontal axis is the pressure of nitrogen from #0 to #1
    # bar, and the vertical axis the first-order rate constant of N2O5 dissociating into NO2 and
    # NO3 at #2 kelvin, from #3 to #4 per second. Dotted lines mark the high-pressure limit, #5
    # × 10⁻² per second, and the low-pressure limit, a line of slope #6 that is proportional to
    # pressure; each is drawn where it stands apart from the curves. The solid evaluated curve
    # rises from #7 × 10⁻⁴ per second at #8 bar, bends over between about #9 and #10 bar, and
    # reaches #11 × 10⁻² per second at #12 bar, marked by a dashed vertical line, and #13 × 10⁻²
    # per second at #14 bar. The dashed Lindemann curve follows the two limits more closely,
    # turns over in a narrower range around #15 bar, where the two limits are equal, and lies
    # above the evaluated curve there, at #16 × 10⁻² per second at #17 bar.
    "s105-fig-long":
        "Ambos ejes son logarítmicos. El eje horizontal representa la presión de nitrógeno, de #0 a #1 bar, y el eje vertical, la constante de velocidad de primer orden de la disociación del pentaóxido de dinitrógeno en dióxido de nitrógeno y trióxido de nitrógeno a #2 kelvin, de #3 a #4 por segundo. Unas líneas punteadas marcan el límite de alta presión, #5 × 10⁻² por segundo, y el límite de baja presión, una recta de pendiente #6 proporcional a la presión; cada una se dibuja donde se separa de las curvas. La curva continua recomendada sube desde #7 × 10⁻⁴ por segundo, a #8 bar, se curva entre aproximadamente #9 y #10 bar y llega a #11 × 10⁻² por segundo, a #12 bar (marcado con una línea vertical discontinua), y a #13 × 10⁻² por segundo, a #14 bar. La curva discontinua de Lindemann sigue más de cerca los dos límites, se curva en un intervalo más estrecho alrededor de #15 bar, donde los dos límites son iguales, y allí queda por encima de la curva recomendada, con #16 × 10⁻² por segundo, a #17 bar.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

