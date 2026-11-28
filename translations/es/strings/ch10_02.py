"""Spanish strings for Section 10.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch10/ch10_02.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch10_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_02_first.pdf, ch10_02_first.svg
    "one half-life":
        "una semivida",
    "two":
        "dos",
    "three":
        "tres",
    "Fraction remaining":
        "Fracción restante",
    #   as received: "next dose, 8 h"
    "next dose, #0 h":
        "dosis siguiente, #0 h",
    # "Time, $t$/h": "Tiempo, $t$/h",  (common.py)
    "Fraction remaining\n(logarithmic axis)":
        "Fracción restante\n(eje logarítmico)",
    # ch10_02_orders.pdf, ch10_02_orders.svg
    "Ozone,\n[O$_3$]/(nmol L$^{-1}$)":
        "Ozono,\n[O$_3$]/(nmol L$^{-1}$)",
    # "Time, $t$/s": "Tiempo, $t$/s",  (common.py)
    "Logarithm,\nln([O$_3$]/(nmol L$^{-1}$))":
        "Logaritmo,\nln([O$_3$]/(nmol L$^{-1}$))",
    "Reciprocal,\n(nmol L$^{-1}$)/[O$_3$]":
        "Inverso,\n(nmol L$^{-1}$)/[O$_3$]",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "(b)", "(c)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch10_02_first.csv
    # "Time/h": "Tiempo/h",  (common.py)
    "Fraction of the dose remaining":
        "Fracción restante de la dosis",
    "log10 of the fraction remaining":
        "log10 de la fracción restante",
    # ch10_02_orders.csv
    # "Time/s": "Tiempo/s",  (common.py)
    "[O3]/(nmol L-1)":
        "[O3]/(nmol L-1)",
    "ln([O3]/(nmol L-1))":
        "ln([O3]/(nmol L-1))",
    "#0/[O3] in L nmol-1":
        "#0/[O3] en L nmol-1",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s102-f1-alt (149 characters)
    # Two graphs of the fraction of an amoxicillin dose remaining against time: an exponential
    # curve on linear axes, a straight line on a logarithmic axis.
    "s102-f1-alt":
        "Dos gráficas de la fracción restante de una dosis de amoxicilina en función del tiempo: curva exponencial en ejes lineales, recta en eje logarítmico.",
    # s102-f1-long (666 characters)
    # numbers: #0=0, #1=8, #2=0, #3=1, #4=1, #5=1.02, #6=2.04, #7=3.06, #8=0.5, #9=0.25,
    # #10=0.125, #11=0.001, #12=1, #13=1, #14=0.00439, #15=8, #16=3.40
    # Two panels share the horizontal axis, time from #0 to #1 hours; the model treats the dose
    # as absorbed at once, at time zero. Panel a: the vertical axis is the fraction of the dose
    # remaining, from #2 to #3, on a linear scale. The curve starts at #4 and falls ever more
    # slowly toward zero. Dotted lines mark the end of the first three half-lives, at #5, #6,
    # and #7 hours, where the fraction is #8, #9, and #10. Panel b: the vertical axis is
    # logarithmic, from #11 to #12, with one tick per factor of ten. The same decay is a
    # straight line falling from #13 at time zero to #14 at #15 hours, the time of the next
    # dose; every factor of ten takes the same #16 hours.
    "s102-f1-long":
        "Dos paneles comparten el eje horizontal, el tiempo, de #0 a #1 horas; el modelo considera que la dosis se absorbe de una vez, en el instante cero. Panel a: el eje vertical representa la fracción restante de la dosis, de #2 a #3, en escala lineal. La curva empieza en #4 y baja cada vez más despacio hacia cero. Unas líneas punteadas marcan el final de las tres primeras semividas, a las #5, #6 y #7 horas, donde la fracción vale #8, #9 y #10. Panel b: el eje vertical es logarítmico, de #11 a #12, con una marca por cada factor de diez. El mismo decaimiento es una recta que baja desde #13 en el instante cero hasta #14 a las #15 horas, el momento de la dosis siguiente; cada factor de diez ocupa las mismas #16 horas.",
    # s102-f2-alt (148 characters)
    # Three graphs of one computed ozone decay: concentration and its logarithm curve against
    # time, while the reciprocal concentration is a straight line.
    "s102-f2-alt":
        "Tres gráficas de un decaimiento calculado del ozono en función del tiempo: la concentración y su logaritmo se curvan; su inverso da una recta.",
    # s102-f2-long (613 characters)
    # numbers: #0=0, #1=300, #2=30, #3=1.61, #4=0.26, #5=0.48, #6=−1.35, #7=0.62, #8=3.87
    # Three panels, a and b side by side above c, each with time from #0 to #1 seconds on the
    # horizontal axis and points every #2 seconds. Each panel also has a dashed straight line
    # from the first point to the last. Panel a: ozone concentration in nanomoles per liter
    # falls from #3 to #4; the points sag well below the dashed line in the middle. Panel b: the
    # natural logarithm of the concentration falls from #5 to #6; the points still sag below the
    # line. Panel c: the reciprocal concentration, in liters per nanomole, rises from #7 to #8,
    # and every point lies on the dashed line, as second order requires.
    "s102-f2-long":
        "Tres paneles, a y b uno al lado del otro sobre c, cada uno con el tiempo de #0 a #1 segundos en el eje horizontal y puntos cada #2 segundos. Cada panel tiene además una recta discontinua del primer punto al último. Panel a: la concentración de ozono en nanomoles por litro baja de #3 a #4; en la parte central, los puntos se hunden muy por debajo de la línea discontinua. Panel b: el logaritmo natural de la concentración baja de #5 a #6; los puntos todavía se hunden por debajo de la recta. Panel c: el inverso de la concentración, en litros por nanomol, sube de #7 a #8, y todos los puntos quedan sobre la línea discontinua, como exige el segundo orden.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

