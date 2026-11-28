"""Spanish strings for Section 20.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch20/ch20_03.py. Spanish filled by the Chapter 20 translator (es_tr20, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch20_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch20_03_scf.pdf, ch20_03_scf.svg
    "tolerance, $10^{-6}$ $E_\\mathrm{h}$": "tolerancia, $10^{-6}$ $E_\\mathrm{h}$",
    "Round of the iteration": "Ciclo de la iteración",
    "Size of the change in energy\nfrom the previous round/$E_\\mathrm{h}$": "Cambio de energía respecto\ndel ciclo anterior/$E_\\mathrm{h}$",
    # ch20_03_sto.pdf, ch20_03_sto.svg
    "Distance from the nucleus, $r$/$a_0$": "Distancia al núcleo, $r$/$a_0$",
    "Function value": "Valor de la función",
    "Slater, e$^{-r}$": "Slater, e$^{-r}$",
    #   as received: "1 Gaussian"
    "#0 Gaussian": "#0 gaussiana",
    #   as received: "2 Gaussians"
    "#0 Gaussians": "#0 gaussianas",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$r$/$a_0$", "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch20_03_scf.csv
    "Round": "Ciclo",
    "Energy/hartree": "Energía/hartree",
    "Size of the change from the previous round/millihartree": "Tamaño del cambio respecto del ciclo anterior/milihartree",
    # ch20_03_sto.csv
    "Slater exp(-r)": "Slater exp(-r)",
    "#0 Gaussian fit": "ajuste con gaussianas, N = #0",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s203-he-Nbestw (5 characters)
    "s203-he-Nbestw": "ocho",  # auto from "eight": check the grammar in context
    # s203-it-Nw (4 characters)
    "s203-it-Nw": "cuatro",  # auto from "four": check the grammar in context
    # s203-p5-sign-1b1 (3 characters)
    # low
    "s203-p5-sign-1b1": "baja",
    # s203-p5-sign-3a1 (3 characters)
    # low
    "s203-p5-sign-3a1": "baja",
    # s203-p5-sign-1b2 (3 characters)
    # low
    "s203-p5-sign-1b2": "baja",
    # s203-p5-sign-2a1 (4 characters)
    # high
    "s203-p5-sign-2a1": "alta",
    # s203-fig1-alt (139 characters)
    # Graph on a logarithmic axis: the change in helium's energy from one round of the iteration
    # to the next shrinks by a nearly constant factor.
    "s203-fig1-alt": (
        "Gráfica en un eje logarítmico: el cambio de la energía del helio de un ciclo de la "
        "iteración al siguiente disminuye en una proporción casi constante."),
    # s203-fig1-long (759 characters)
    # numbers: #0=1, #1=9, #2=1, #3=104, #4=0.07, #5=5, #6=6, #7=−2.8552
    # The horizontal axis shows the round of the iteration, from #0 to #1; the vertical axis, on
    # a logarithmic scale, shows by how much the energy of helium in a basis of four Gaussian
    # functions fell from the round before, in hartrees. Round #2 lowers the total energy of
    # helium below the value computed with the starting orbital, that of a lone electron with no
    # repulsion, by #3 millihartrees. The
    # points fall on a nearly straight line, each about #4 times the one before, so that every
    # round gains about one decimal place. A dotted horizontal line marks the tolerance of one
    # microhartree; the round #5 point lies above it and the round #6 point below it, where an
    # iteration with this tolerance would stop; the later points show the iteration converging
    # further. The converged energy is #7 hartrees.
    "s203-fig1-long": (
        "El eje horizontal representa el ciclo de la iteración, de #0 a #1; el eje vertical, en "
        "escala logarítmica, representa cuánto bajó la energía del helio, en una base de #w0 "
        "funciones gaussianas, respecto del ciclo anterior, en hartrees. Tras el ciclo #2, la energía "
        "total del helio queda #3 milihartrees por debajo del valor calculado con el orbital de "
        "partida, el de un electrón solo sin repulsión. Los puntos caen sobre una recta casi perfecta, cada uno de aproximadamente "
        "#4 veces el valor del anterior, de modo que cada ciclo gana aproximadamente una cifra "
        "decimal. Una línea horizontal punteada marca la tolerancia de un microhartree; el "
        "punto del ciclo #5 queda por encima de ella y el del ciclo #6, por debajo, donde se "
        "detendría una iteración con esta tolerancia; los puntos posteriores muestran que la "
        "iteración sigue convergiendo. La energía convergida es de #7 hartrees."),
    # s203-fig2-alt (147 characters)
    # Two graphs of a Slater function and Gaussian fits: three Gaussians follow it closely, but
    # only the Slater function has a sharp peak at the nucleus.
    "s203-fig2-alt": (
        "Dos gráficas de una función de Slater y de ajustes gaussianos: tres gaussianas la "
        "siguen de cerca, pero solo ella tiene un pico agudo en el núcleo."),
    # s203-fig2-long (643 characters)
    # numbers: #0=0, #1=1, #2=0, #3=4, #4=0, #5=0.5, #6=1, #7=0.46, #8=0.69, #9=0.81, #10=1.1,
    # #11=2.6, #12=0.012, #13=0.5
    # Panel (a) plots function values from #0 to #1 against the distance from the nucleus from
    # #2 to #3 bohr radii; panel (b) enlarges the region from #4 to #5 bohr radii. The solid
    # line is the 1s Slater function e to the minus r, which starts at #6 with a sharp point and
    # falls exponentially. The dashed, dash-dot and dotted lines are least-squares fits by one,
    # two and three Gaussian functions. At the nucleus they reach only #7, #8 and #9, each with
    # a flat top. The one-Gaussian fit lies above the Slater function between #10 and #11 bohr
    # radii and below it elsewhere, while the three-Gaussian fit stays within #12 of it beyond
    # #13 bohr radii.
    "s203-fig2-long": (
        "El panel (a) representa valores de la función, de #0 a #1, en función de la distancia "
        "al núcleo, de #2 a #3 radios de Bohr; el panel (b) amplía la región de #4 a #5 radios "
        "de Bohr. La línea continua es la función de Slater 1s, e elevado a menos r, que parte "
        "de #6 con un punto anguloso y decae exponencialmente. Las líneas discontinua, de trazo "
        "y punto y punteada son ajustes por mínimos cuadrados con una, dos y tres funciones "
        "gaussianas. En el núcleo llegan solo a #7, #8 y #9, respectivamente, cada una con una "
        "cima plana. El ajuste con una gaussiana queda por encima de la función de Slater entre "
        "#10 y #11 radios de Bohr y por debajo en el resto, mientras que el ajuste con tres "
        "gaussianas se aparta menos de #12 de ella a más de #13 radios de Bohr."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

# Other files the script writes (not translated): compute\ch20\ch20_03_he_basis.json
