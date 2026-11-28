"""Spanish strings for Section 10.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch10/ch10_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch10_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_01_tangent.pdf, ch10_01_tangent.svg
    #   as received: "slope −0.232 mmol L$^{-1}$ s$^{-1}$ at $t$ = 0"
    "slope #0 mmol L$^{-1}$ s$^{-1}$ at $t$ = #1":
        "pendiente #0 mmol L$^{-1}$ s$^{-1}$ en $t$ = #1",
    #   as received: "slope −0.0173 mmol L$^{-1}$ s$^{-1}$\nat $t$ = 20 s"
    "slope #0 mmol L$^{-1}$ s$^{-1}$\nat $t$ = #1 s":
        "pendiente #0 mmol L$^{-1}$ s$^{-1}$\nen $t$ = #1 s",
    # "Time, $t$/s": "Tiempo, $t$/s",  (common.py)
    "Concentration, [O$_2$]/(mmol L$^{-1}$)":
        "Concentración, [O$_2$]/(mmol L$^{-1}$)",
    # ch10_01_loglog.pdf, ch10_01_loglog.svg
    #   as received: "[NO]$_0$ varied,\n[O$_2$]$_0$ = 2.00 mmol L$^{-1}$:\nslope 2.00"
    "[NO]$_0$ varied,\n[O$_2$]$_0$ = #0 mmol L$^{-1}$:\nslope #1":
        "[NO]$_0$ variable,\n[O$_2$]$_0$ = #0 mmol L$^{-1}$:\npendiente #1",
    #   as received: "[O$_2$]$_0$ varied,\n[NO]$_0$ = 2.00 mmol L$^{-1}$:\nslope 1.00"
    "[O$_2$]$_0$ varied,\n[NO]$_0$ = #0 mmol L$^{-1}$:\nslope #1":
        "[O$_2$]$_0$ variable,\n[NO]$_0$ = #0 mmol L$^{-1}$:\npendiente #1",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "[O$_2$]", "ln([J]$_0$/(mmol L$^{-1}$))", "ln($v_0$/(μmol L$^{-1}$ s$^{-1}$))"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch10_01_loglog.csv
    "Run":
        "Experimento",
    "Series":
        "Serie",
    # ch10_01_loglog.csv (body)
    "[NO]#0 varied":
        "[NO]#0 variable",
    "[O2]#0 varied":
        "[O2]#0 variable",
    # ch10_01_tangent.csv
    # "Time/s": "Tiempo/s",  (common.py)
    "Slope d[O2]/dt/(mmol L−1 s−1)":
        "Pendiente d[O2]/dt/(mmol L−1 s−1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s101-fig1-alt (146 characters)
    # numbers: #0=2
    # Graph of oxygen concentration against time for #0 NO + O2: the curve falls ever more
    # slowly, and its tangent flattens as the reactants are used up.
    "s101-fig1-alt":
        "Concentración de oxígeno en función del tiempo para #0 monóxido de nitrógeno + oxígeno: la curva baja cada vez más despacio y su tangente se aplana.",
    # s101-fig1-long (632 characters)
    # numbers: #0=0, #1=60, #2=0, #3=2.2, #4=4.00, #5=2.00, #6=298, #7=2.00, #8=1.10, #9=10,
    # #10=0.842, #11=20, #12=0.518, #13=60, #14=−0.232, #15=20, #16=−0.0173, #17=13
    # The horizontal axis is time from #0 to #1 seconds, the vertical axis the concentration of
    # oxygen from #2 to #3 millimoles per liter, for a mixture of #4 mmol/L nitric oxide and #5
    # mmol/L oxygen at #6 kelvin. The solid curve starts at #7 mmol/L, falls steeply, reaches #8
    # mmol/L at #9 s and #10 mmol/L at #11 s, and flattens to #12 mmol/L at #13 s. Two dashed
    # straight lines touch the curve. The one at time zero has slope #14 mmol per liter per
    # second, minus the initial rate of reaction. The one at #15 s has slope #16 mmol per liter
    # per second, smaller in absolute value by a factor of about #17. Dots mark the two points of contact.
    "s101-fig1-long":
        "El eje horizontal representa el tiempo, de #0 a #1 segundos, y el eje vertical la concentración de oxígeno, de #2 a #3 milimoles por litro, para una mezcla de #4 mmol/L de monóxido de nitrógeno y #5 mmol/L de oxígeno a #6 kelvin. La curva continua empieza en #7 mmol/L y baja de forma pronunciada; vale #8 mmol/L a los #9 s y #10 mmol/L a los #11 s, y se aplana hasta #12 mmol/L a los #13 s. Dos rectas discontinuas tocan la curva. La del instante cero tiene una pendiente de #14 mmol por litro y por segundo, la velocidad inicial de reacción cambiada de signo. La de los #15 s tiene una pendiente de #16 mmol por litro y por segundo, cuyo valor absoluto es menor en un factor de aproximadamente #17. Unos puntos marcan dónde toca la curva cada tangente.",
    # s101-fig2-alt (133 characters)
    # numbers: #0=2, #1=1
    # Graph of ln of initial rate against ln of initial concentration: two straight lines, slope
    # #0 for nitric oxide and slope #1 for oxygen.
    "s101-fig2-alt":
        "Gráfica del ln de la velocidad inicial en función del ln de la concentración inicial: rectas de pendiente #0 (monóxido de nitrógeno) y #1 (oxígeno).",
    # s101-fig2-long (781 characters)
    # numbers: #0=−0.22, #1=2.30, #2=2.0, #3=6.6, #4=1, #5=2, #6=3, #7=1.00, #8=2.00, #9=4.00,
    # #10=2.00, #11=2.67, #12=4.06, #13=5.45, #14=2.00, #15=2, #16=4, #17=5, #18=2.00, #19=4.00,
    # #20=8.00, #21=2.00, #22=4.06, #23=4.75, #24=5.45, #25=1.00, #26=2
    # The horizontal axis is the natural logarithm of an initial concentration in millimoles per
    # liter, from #0 to #1; the vertical axis is the natural logarithm of the initial rate in
    # micromoles per liter per second, from #2 to #3. Filled circles on a solid line are runs
    # #4, #5, and #6, in which the nitric oxide concentration is #7, #8, and #9 mmol/L at #10
    # mmol/L oxygen; their logarithms of the rate are #11, #12, and #13, on a line of slope #14.
    # Open squares on a dashed line are runs #15, #16, and #17, in which the oxygen
    # concentration is #18, #19, and #20 mmol/L at #21 mmol/L nitric oxide; their logarithms of
    # the rate are #22, #23, and #24, on a line of slope #25. Run #26 belongs to both series and
    # shows a circle inside a square. Every point lies on its line.
    "s101-fig2-long":
        "El eje horizontal representa el logaritmo natural de una concentración inicial en milimoles por litro, de #0 a #1; el eje vertical, el logaritmo natural de la velocidad inicial en micromoles por litro y por segundo, de #2 a #3. Los círculos rellenos sobre una línea continua son los experimentos #4, #5 y #6, en los que la concentración de monóxido de nitrógeno es #7, #8 y #9 mmol/L, con #10 mmol/L de oxígeno; sus logaritmos de la velocidad son #11, #12 y #13, sobre una recta de pendiente #14. Los cuadrados vacíos sobre una línea discontinua son los experimentos #15, #16 y #17, en los que la concentración de oxígeno es #18, #19 y #20 mmol/L, con #21 mmol/L de monóxido de nitrógeno; sus logaritmos de la velocidad son #22, #23 y #24, sobre una recta de pendiente #25. El experimento #26 pertenece a ambas series y aparece como un círculo dentro de un cuadrado. Cada punto queda sobre su recta.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

