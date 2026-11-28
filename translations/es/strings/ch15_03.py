"""Spanish strings for Section 15.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch15/ch15_03.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch15_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch15_03_levels.pdf, ch15_03_levels.svg, ch15_03_classical.pdf, ch15_03_classical.svg
    "Scaled displacement, $y$": "Desplazamiento escalado, $y$",
    # ch15_03_levels.pdf, ch15_03_levels.svg
    "Energy, $E$/ħω": "Energía, $E$/ħω",
    "potential energy": "energía potencial",
    # ch15_03_classical.pdf, ch15_03_classical.svg
    "Probability density": "Densidad de probabilidad",
    #   as received: "quantum,\n$v$ = 0"
    "quantum,\n$v$ = #0": "cuántica,\n$v$ = #0",
    "classical": "clásica",
    "forbidden": "prohibida",
    #   as received: "quantum, $v$ = 15"
    "quantum, $v$ = #0": "cuántica, $v$ = #0",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$v$ = 0", "$v$ = 1", "$v$ = 2", "$v$ = 3", "$v$ = 4", "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch15_03_classical.csv
    "classical, E = ħω/#0": "clásica, E = ħω/#0",
    "classical, E = #0ħω": "clásica, E = #0ħω",
    # ch15_03_levels.csv
    "ψ#0 (normalized)": "ψ#0 (normalizada)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s153-fig1-alt (130 characters)
    # Energy-level diagram: five equally spaced levels in a parabolic well, each carrying a
    # wavefunction that extends past the parabola.
    "s153-fig1-alt":
        "Diagrama de niveles: cinco niveles igualmente espaciados en un pozo parabólico, cada uno con una "
        "función de onda que sobrepasa la parábola.",
    # s153-fig1-long (771 characters)
    # numbers: #0=−4.4, #1=4.4, #2=0, #3=6.2, #4=2, #5=0.5, #6=1.5, #7=2.5, #8=3.5, #9=4.5,
    # #10=0, #11=4, #12=1.00, #13=1.73, #14=2.24, #15=2.65, #16=3.00, #17=0, #18=4, #19=4
    # The horizontal axis is the scaled displacement y from #0 to #1; the vertical axis is the
    # energy in units of ħω from #2 to #3. A dashed parabola, the potential energy y²/#4, rises
    # from zero at the center. Horizontal lines at #5, #6, #7, #8, and #9 mark the levels v =
    # #10 to #11; each ends at the parabola, at the classical turning points y = ±#12, ±#13,
    # ±#14, ±#15, and ±#16, marked by dots. On each level a solid curve shows the wavefunction
    # of that level, drawn with the level as its baseline. Each curve's height is drawn to an
    # arbitrary scale, separate from the energy axis. The v = #17 curve is a single bell; each
    # higher curve crosses its baseline once more, up to #18 times for v = #19. Every curve
    # continues a short way outside the parabola before it dies away.
    "s153-fig1-long":
        "El eje horizontal es el desplazamiento escalado y, de #0 a #1; el eje vertical es la energía en "
        "unidades de ħω, de #2 a #3. Una parábola discontinua, la energía potencial y²/#4, sube desde cero en"
        " el centro. Unas líneas horizontales en #5, #6, #7, #8 y #9 marcan los niveles v = #10 a #11; cada "
        "una termina en la parábola, en los puntos de retorno clásicos y = ±#12, ±#13, ±#14, ±#15 y ±#16, "
        "marcados con puntos. Sobre cada nivel, una curva continua muestra la función de onda de ese nivel, "
        "dibujada con el nivel como línea de base. La altura de cada curva se dibuja a una escala arbitraria,"
        " independiente del eje de energía. La curva de v = #17 es una sola campana; cada curva superior "
        "cruza su línea de base una vez más, hasta #18 veces para v = #19. Todas las curvas continúan un poco"
        " fuera de la parábola antes de extinguirse.",
    # s153-fig2-alt (143 characters)
    # numbers: #0=15
    # Two graphs of probability density: the ground state peaks at the center where a classical
    # spring is rarest; at v = #0 the two agree on average.
    "s153-fig2-alt":
        "Densidades de probabilidad: la cuántica del estado fundamental es máxima en el centro, "
        "donde la clásica es mínima; para v = #0 coinciden en promedio.",
    # s153-fig2-long (832 characters)
    # numbers: #0=−3, #1=3, #2=0.56, #3=0.32, #4=1, #5=16, #6=−7.2, #7=7.2, #8=15, #9=16,
    # #10=5.57, #11=5
    # Both panels plot probability density against the scaled displacement y. Panel (a), from y
    # = #0 to #1: the solid quantum ground-state density is a bell with its peak of #2 at the
    # center; the dashed classical density for the same energy is lowest at the center, #3, and
    # rises without limit toward the turning points at y = ±#4, marked by dotted lines. The
    # shaded regions beyond them, where a classical spring of that energy cannot go, hold #5
    # percent of the quantum probability. Panel (b), from y = #6 to #7, shows v = #8: the solid
    # quantum density oscillates through #9 peaks between the turning points at y = ±#10,
    # smallest near the center and largest near the turning points, and the dashed classical
    # curve runs through the middle of the oscillations. Only #11 percent of the quantum
    # probability lies beyond the turning points.
    "s153-fig2-long":
        "Ambos paneles representan la densidad de probabilidad en función del desplazamiento escalado y. "
        "Panel (a), de y = #0 a #1: la densidad cuántica del estado fundamental (línea continua) es una "
        "campana con su máximo, #2, en el centro; la densidad clásica para la misma energía (línea "
        "discontinua) es mínima en el centro, donde vale #3, y crece sin límite hacia los puntos de retorno, "
        "en y = ±#4, marcados con líneas punteadas. Las regiones sombreadas más allá de ellos, adonde un "
        "resorte clásico de esa energía no puede llegar, contienen el #5 por ciento de la probabilidad "
        "cuántica. Panel (b), de y = #6 a #7, para v = #8: la densidad cuántica (línea continua) oscila "
        "pasando por #9 máximos entre los puntos de retorno, en y = ±#10, menores cerca del centro y mayores "
        "cerca de los puntos de retorno, y la curva clásica discontinua pasa por en medio de las "
        "oscilaciones. Solo el #11 por ciento de la probabilidad cuántica está más allá de los puntos de "
        "retorno.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

