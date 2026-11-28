"""Spanish strings for Section 10.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch10/ch10_03.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch10_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_03_relax.pdf, ch10_03_relax.svg
    "from pure α":
        "desde α pura",
    "from pure β":
        "desde β pura",
    "equilibrium":
        "equilibrio",
    # ch10_03_relax.pdf, ch10_03_relax.svg, ch10_03_chain.pdf, ch10_03_chain.svg
    # "Time, $t$/h": "Tiempo, $t$/h",  (common.py)
    # ch10_03_relax.pdf, ch10_03_relax.svg
    "Fraction in the β form":
        "Fracción en la forma β",
    # ch10_03_chain.pdf, ch10_03_chain.svg
    "Fraction of initial $^{99}$Mo":
        "Fracción del $^{99}$Mo inicial",
    #   as received: "Euler, Δ$t$ = 4 h (circles)"
    "Euler, Δ$t$ = #0 h (circles)":
        "Euler, Δ$t$ = #0 h (círculos)",
    #   as received: "Euler, Δ$t$ = 2 h (squares)"
    "Euler, Δ$t$ = #0 h (squares)":
        "Euler, Δ$t$ = #0 h (cuadrados)",
    "exact":
        "exacta",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$t = \\tau$", "$^{99}$Mo", "$^{99\\mathrm{m}}$Tc", "$^{99}$Tc", "$t_\\mathrm{max}$", "(a)",
#   "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch10_03_chain.csv, ch10_03_relax.csv
    # "Time/h": "Tiempo/h",  (common.py)
    # ch10_03_chain.csv
    "99Mo (exact)":
        "99Mo (exacta)",
    "99mTc (exact)":
        "99mTc (exacta)",
    "99Tc (exact)":
        "99Tc (exacta)",
    "99mTc, Euler step #0 h":
        "99mTc, paso de Euler de #0 h",
    # ch10_03_relax.csv
    "Fraction beta, from pure alpha":
        "Fracción beta, desde alfa pura",
    "Fraction beta, from pure beta":
        "Fracción beta, desde beta pura",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s103-fig1-alt (151 characters)
    # Graph of the fraction of lactose in the β form against time: curves started from pure α
    # and from pure β both close in on the same equilibrium fraction.
    "s103-fig1-alt":
        "Gráfica de la fracción de lactosa en la forma β en función del tiempo: las curvas que parten de α pura y de β pura convergen al mismo equilibrio.",
    # s103-fig1-long (606 characters)
    # numbers: #0=0, #1=5, #2=0, #3=1, #4=25, #5=0.615, #6=0.895, #7=0, #8=0.39, #9=0.608,
    # #10=4, #11=1, #12=0.76, #13=0.619, #14=4
    # The horizontal axis shows time from #0 to #1 hours, the vertical axis the fraction of the
    # dissolved lactose in the β form from #2 to #3, at #4 °C. A thin dotted horizontal line
    # marks the equilibrium fraction, #5, and a thin dotted vertical line the relaxation time,
    # #6 hours. The solid curve, started from pure α-lactose, rises from #7, reaches #8 at the
    # relaxation time and #9 after #10 hours. The dashed curve, started from pure β-lactose,
    # falls from #11, reaches #12 at the relaxation time and #13 after #14 hours. Both curves
    # close the remaining gap to equilibrium by the same factor in equal times.
    "s103-fig1-long":
        "El eje horizontal representa el tiempo, de #0 a #1 horas, y el eje vertical la fracción de la lactosa disuelta que está en la forma β, de #2 a #3, a #4 °C. Una línea punteada fina horizontal marca la fracción de equilibrio, #5, y una línea punteada fina vertical, el tiempo de relajación, #6 horas. La curva continua, que parte de α-lactosa pura, sube desde #7, llega a #8 en el tiempo de relajación y a #9 al cabo de #10 horas. La curva discontinua, que parte de β-lactosa pura, baja desde #11, llega a #12 en el tiempo de relajación y a #13 al cabo de #14 horas. Ambas curvas reducen la distancia que les queda hasta el equilibrio en el mismo factor en tiempos iguales.",
    # s103-fig2-alt (145 characters)
    # Two graphs: technetium-99m rises, peaks after about a day and follows its parent; Euler
    # steps track the exact curve, closer for the smaller step.
    "s103-fig2-alt":
        "Dos gráficas: el tecnecio-99m sube, culmina tras cerca de un día y sigue a su precursor; los pasos de Euler siguen la curva exacta, mejor si son menores.",
    # s103-fig2-long (860 characters)
    # numbers: #0=0, #1=72, #2=0.01, #3=1.5, #4=1, #5=0.47, #6=0.072, #7=22.8, #8=0.047, #9=72,
    # #10=0.48, #11=0, #12=48, #13=0, #14=0.085, #15=4, #16=2, #17=24, #18=0.0716, #19=0.0750,
    # #20=0.0734, #21=44, #22=4
    # Panel (a) shows fractions of the initial molybdenum-99 against time from #0 to #1 hours on
    # a logarithmic vertical axis from #2 to #3. The solid line for molybdenum-99 falls from #4
    # to #5. The dashed line for technetium-99m rises from zero, peaks at #6 at #7 hours (dotted
    # vertical line) and then falls parallel to the molybdenum line, to #8 at #9 hours. The
    # dash-dot line for technetium-99 rises to #10. Panel (b) shows technetium-99m alone from
    # #11 to #12 hours on a linear axis from #13 to #14: the exact curve as a solid line, Euler
    # values with a #15-hour step as open circles and with a #16-hour step as filled squares.
    # The points lie above the curve while technetium-99m builds up; at #17 hours the exact
    # value is #18, the Euler values #19 and #20. Past the peak they close in, and from #21
    # hours on the #22-hour points lie just below the curve.
    "s103-fig2-long":
        "El panel (a) representa fracciones del molibdeno-99 inicial en función del tiempo, de #0 a #1 horas, en un eje vertical logarítmico de #2 a #3. La línea continua del molibdeno-99 baja de #4 a #5. La línea discontinua del tecnecio-99m sube desde cero, alcanza un máximo de #6 a las #7 horas (línea punteada vertical) y luego baja paralela a la línea del molibdeno, hasta #8 a las #9 horas. La línea de trazo y punto del tecnecio-99 sube hasta #10. El panel (b) representa solo el tecnecio-99m, de #11 a #12 horas, en un eje lineal de #13 a #14: la curva exacta como línea continua, los valores de Euler con un paso de #15 horas como círculos vacíos y con un paso de #16 horas como cuadrados rellenos. Los puntos quedan por encima de la curva mientras el tecnecio-99m se acumula; a las #17 horas, el valor exacto es #18, y los valores de Euler, #19 y #20. Pasado el máximo se acercan a ella, y a partir de las #21 horas los puntos del paso de #22 horas quedan justo por debajo de la curva.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

