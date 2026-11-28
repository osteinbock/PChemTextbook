"""Spanish strings for Section 15.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch15/ch15_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch15_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch15_01_levels.pdf, ch15_01_levels.svg, ch15_01_classical.pdf, ch15_01_classical.svg
    "Position in the box, x": "Posición en la caja, x",
    # ch15_01_levels.pdf, ch15_01_levels.svg
    "Energy, E/(h²/8mL²)": "Energía, E/(h²/8mL²)",
    # ch15_01_classical.pdf, ch15_01_classical.svg
    "dotted: classical, 1/L": "punteada: clásica, 1/L",
    "Probability density, |ψ$_n$|²L": "Densidad de probabilidad, |ψ$_n$|²L",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "n = 1", "n = 2", "n = 3", "n = 4", "L/2", "L", "(a)", "(b)", "n = 20", "L/4", "3L/4"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch15_01_classical.csv
    "classical, #0": "clásica, #0",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s151-c3-atoms (5 characters)
    "s151-c3-atoms": "siete",  # auto from "seven": check the grammar in context
    # s151-c3-C (4 characters)
    "s151-c3-C": "cinco",  # auto from "five": check the grammar in context
    # s151-c3-bonds (3 characters)
    "s151-c3-bonds": "seis",  # auto from "six": check the grammar in context
    # s151-c3-Nw (5 characters)
    "s151-c3-Nw": "ocho",  # auto from "eight": check the grammar in context
    # s151-p4-nb (3 characters)
    "s151-p4-nb": "seis",  # auto from "six": check the grammar in context
    # s151-fig1-alt (137 characters)
    # numbers: #0=1, #1=4, #2=9, #3=16
    # Energy-level diagram of a particle in a box: levels at #0, #1, #2, and #3 units, each
    # drawn with its wave, which has one more node per step.
    "s151-fig1-alt":
        "Diagrama de niveles de energía de una partícula en una caja: niveles en #0, #1, #2 y #3 unidades, "
        "cada uno con su onda, que suma un nodo por peldaño.",
    # s151-fig1-long (828 characters)
    # numbers: #0=0, #1=2, #2=0, #3=18, #4=1, #5=4, #6=1, #7=4, #8=9, #9=16, #10=3, #11=5,
    # #12=7, #13=1, #14=2, #15=3, #16=4, #17=1, #18=2, #19=2, #20=3, #21=3, #22=3, #23=4, #24=2,
    # #25=4, #26=4
    # The horizontal axis is the position x across the box, from the wall at #0 through L/#1 to
    # the wall at L; shaded strips beyond the walls mark the region the particle cannot enter.
    # The vertical axis is the energy in units of h²/8mL², from #2 to #3. Four dotted horizontal
    # lines mark the levels n = #4 to #5 at #6, #7, #8, and #9 units, so the gaps grow as #10,
    # #11, and #12 units. On each level its wavefunction is drawn as a sine wave that is zero at
    # both walls: half a wavelength for n = #13 (solid), one full wavelength for n = #14
    # (dashed), one and a half for n = #15 (dash-dot), and two for n = #16 (dotted). Each
    # curve's height is drawn to an arbitrary scale, separate from the energy axis. Open circles
    # mark the nodes inside the box: none for n = #17, one at L/#18 for n = #19, two at L/#20
    # and 2L/#21 for n = #22, and three at L/#23, L/#24, and 3L/#25 for n = #26.
    "s151-fig1-long":
        "El eje horizontal es la posición x a lo largo de la caja, desde la pared en #0, pasando por L/#1, "
        "hasta la pared en L; unas franjas sombreadas más allá de las paredes marcan la región en la que la "
        "partícula no puede entrar. El eje vertical es la energía en unidades de h²/8mL², de #2 a #3. Cuatro "
        "líneas horizontales punteadas marcan los niveles n = #4 a #5, en #6, #7, #8 y #9 unidades, de modo "
        "que las separaciones crecen: #10, #11 y #12 unidades. Sobre cada nivel se dibuja su función de onda "
        "como una onda sinusoidal que vale cero en ambas paredes: media longitud de onda para n = #13 (línea "
        "continua), una longitud de onda completa para n = #14 (discontinua), una y media para n = #15 (de "
        "trazo y punto) y dos para n = #16 (punteada). La altura de cada curva se dibuja a una escala "
        "arbitraria, independiente del eje de energía. Unos círculos vacíos marcan los nodos dentro de la "
        "caja: ninguno para n = #17, uno en L/#18 para n = #19, dos en L/#20 y 2L/#21 para n = #22, y tres en"
        " L/#23, L/#24 y 3L/#25 para n = #26.",
    # s151-fig2-alt (149 characters)
    # numbers: #0=1, #1=20
    # Two graphs of probability density across a box: for n = #0, one hump at the center; for n
    # = #1, fast ripples that average to the flat classical value.
    "s151-fig2-alt":
        "Densidad de probabilidad en una caja: para n = #0, un lóbulo central; para n = #1, ondulaciones"
        " rápidas cuyo promedio es el valor clásico constante.",
    # s151-fig2-long (639 characters)
    # numbers: #0=0, #1=0, #2=2, #3=1, #4=1, #5=2, #6=20, #7=20, #8=2, #9=19, #10=1
    # Both panels share a horizontal axis, the position x across the box from #0 to L, and plot
    # the probability density times L, from #1 to #2, with a dotted horizontal line at #3 for
    # the classical particle, which is equally likely to be anywhere in the box. Panel (a), n =
    # #4: a single smooth hump, zero at both walls and #5 at the center, so the particle is
    # found near the center twice as often as the classical particle and rarely near the walls.
    # Panel (b), n = #6, dashed: #7 narrow humps of the same height #8, separated by #9 zeros
    # inside the box. Averaged over any interval wider than a few humps, the density lies close
    # to the dotted line at #10.
    "s151-fig2-long":
        "Ambos paneles comparten un eje horizontal, la posición x a lo largo de la caja de #0 a L, y "
        "representan la densidad de probabilidad multiplicada por L, de #1 a #2, con una línea horizontal "
        "punteada en #3 para la partícula clásica, que puede encontrarse con igual probabilidad en cualquier "
        "punto de la caja. Panel (a), n = #4: un solo lóbulo suave, que vale cero en ambas paredes y #5 en el"
        " centro, de modo que la partícula se encuentra cerca del centro el doble de veces que la partícula "
        "clásica y rara vez cerca de las paredes. Panel (b), n = #6, línea discontinua: #7 lóbulos estrechos "
        "de la misma altura, #8, separados por #9 ceros dentro de la caja. Promediada sobre cualquier "
        "intervalo más ancho que unos cuantos lóbulos, la densidad queda cerca de la línea punteada en #10.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

