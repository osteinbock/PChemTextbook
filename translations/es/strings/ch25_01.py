"""Spanish strings for Section 25.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-23 from
book/compute/ch25/ch25_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch25_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch25_01_weights.pdf, ch25_01_weights.svg
    "most probable": "más probable",
    "Configuration (populations $N_0$, $N_1$, $N_2$, ...)": "Configuración (poblaciones $N_0$, $N_1$, $N_2$, ...)",
    "Weight, $W$": "Peso, $W$",
    # ch25_01_narrow.pdf, ch25_01_narrow.svg
    "Fraction in the ground level, $N_0/N$": "Fracción en el nivel fundamental, $N_0/N$",
    "Relative number of microstates": "Número relativo de microestados",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$N$ = 7", "$N$ = 70", "$N$ = 700"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch25_01_narrow.csv
    "Molecules N": "Moléculas N",
    "Quanta": "Cuantos",
    "Molecules in the ground level N0": "Moléculas en el nivel fundamental N0",
    "Fraction N0/N": "Fracción N0/N",
    "Microstates relative to the peak": "Microestados relativos al máximo",
    # ch25_01_weights.csv
    "Configuration": "Configuración",
    "Molecules in level #0": "Moléculas en el nivel #0",
    "Level #0": "Nivel #0",
    "Weight W": "Peso W",
    "Probability": "Probabilidad",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s251-fig2-alt (145 characters)
    # numbers: #0=4, #1=2, #2=1, #3=105
    # Bar chart of the weights of the five ways in which seven molecules can share four quanta:
    # the configuration #0, #1, #2 has the tallest bar, W = #3.
    "s251-fig2-alt": (
        "Diagrama de barras de los pesos de las #w0 configuraciones de #w1 moléculas con #w2 "
        "cuantos: la de #0, #1, #2 tiene la barra más alta, W = #3."),
    # s251-fig2-long (601 characters)
    # numbers: #0=0, #1=138.6, #2=6, #3=0, #4=0, #5=0, #6=1, #7=7, #8=5, #9=1, #10=0, #11=1,
    # #12=42, #13=5, #14=0, #15=2, #16=21, #17=4, #18=2, #19=1, #20=105, #21=3, #22=4, #23=35,
    # #24=4, #25=2, #26=1, #27=105, #28=210, #29=0.500, #30=7
    # Five bars, one for each configuration of seven molecules sharing four quanta on an evenly
    # spaced ladder. Each bar is labeled below by its populations, from the ground level up, and
    # its height is the weight W, the number of microstates, on a vertical axis from #0 to #1.
    # From left to right: #2, #3, #4, #5, #6 has W = #7; #8, #9, #10, #11 has W = #12; #13, #14,
    # #15 has W = #16; #17, #18, #19 has W = #20; #21, #22 has W = #23. The bar of #24, #25, #26
    # is drawn dark and marked most probable; it holds #27 of the #28 microstates, a share of
    # #29. The configuration in which one molecule holds all four quanta has the smallest
    # weight, #30.
    "s251-fig2-long": (
        "#W0 barras, una por cada configuración de #w2 moléculas que comparten #w3 cuantos en "
        "una escalera de niveles igualmente espaciados. Cada barra está rotulada debajo con sus "
        "poblaciones, desde el nivel fundamental hacia arriba, y su altura es el peso W, el número de "
        "microestados, en un eje vertical de #0 a #1. De izquierda a derecha: #2, #3, #4, #5, #6 tiene "
        "W = #7; #8, #9, #10, #11 tiene W = #12; #13, #14, #15 tiene W = #16; #17, #18, #19 tiene "
        "W = #20; #21, #22 tiene W = #23. La barra de #24, #25, #26 está dibujada en color oscuro y "
        "marcada como la más probable; contiene #27 de los #28 microestados, una fracción de #29. La "
        "configuración en la que una molécula tiene los #w5 cuantos es la de menor peso, #30."),
    # s251-fig3-alt (160 characters)
    # numbers: #0=7, #1=700
    # Graph of the relative number of microstates against the fraction of molecules in the
    # ground level: a broad set of points for #0 molecules, a narrow peak for #1.
    "s251-fig3-alt": (
        "Número relativo de microestados frente a la fracción en el nivel fundamental: una distribución "
        "ancha de puntos para #0 moléculas y un pico estrecho para #1."),
    # s251-fig3-long (679 characters)
    # numbers: #0=0.4, #1=0.9, #2=0, #3=1.1, #4=4, #5=7, #6=7, #7=0.43, #8=0.57, #9=0.71,
    # #10=0.86, #11=0.57, #12=70, #13=0.63, #14=0.071, #15=700, #16=0.636, #17=0.624, #18=0.649,
    # #19=0.636
    # The horizontal axis shows the fraction of the molecules in the ground level, from #0 to
    # #1, and the vertical axis the number of microstates with that ground population divided by
    # its largest value, from #2 to #3. All three systems hold #4 quanta per #5 molecules. The
    # solid line with circles for #6 molecules has points at fractions #7, #8, #9, #10 and peaks
    # at #11. The dashed curve for #12 molecules peaks at #13 and is about #14 wide at half
    # height. The dash-dotted curve for #15 molecules is a narrow peak at #16, above half height
    # only from #17 to #18. A dotted vertical line marks #19, the fraction that the Boltzmann
    # distribution gives at the same energy.
    "s251-fig3-long": (
        "El eje horizontal representa la fracción de las moléculas en el nivel fundamental, de #0 a "
        "#1, y el eje vertical, el número de microestados con esa población del nivel fundamental "
        "dividido por su valor máximo, de #2 a #3. Los tres sistemas tienen #4 cuantos por cada #5 "
        "moléculas. La línea continua con círculos para #6 moléculas tiene puntos en las fracciones #7, "
        "#8, #9 y #10, y su máximo en #11. La curva discontinua para #12 moléculas tiene su máximo en "
        "#13 y una anchura a media altura de aproximadamente #14. La curva de trazo y punto para #15 "
        "moléculas es un pico estrecho en #16, que solo supera la media altura entre #17 y #18. Una "
        "línea punteada vertical marca #19, la fracción que da la distribución de Boltzmann a la misma "
        "energía."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

