"""Spanish strings for Section 8.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch08/ch08_02.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch08_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch08_02_ammonia.pdf, ch08_02_ammonia.svg
    #   as received: "converter,\n700 K"
    "converter,\n#0 K": "reactor,\n#0 K",
    "tabulated": "valores tabulados",
    "constant $\\Delta_\\mathrm{r}H$°": "$\\Delta_\\mathrm{r}H$° constante",
    #   as received: "Inverse temperature, 1000 K/$T$"
    "Inverse temperature, #0 K/$T$": "Temperatura inversa, #0 K/$T$",
    # "Equilibrium constant, ln $K$": "Constante de equilibrio, ln $K$",  (common.py)
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch08_02_ammonia.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Standard reaction Gibbs energy/(kJ mol-1), tabulated": "Energía libre estándar de reacción/(kJ mol-1), valor tabulado",
    "ln K, tabulated": "ln K, valor tabulado",
    "ln K, line with constant reaction enthalpy": "ln K, recta con entalpía de reacción constante",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s82-fig-alt (137 characters)
    # Graph of ln of the equilibrium constant K of the ammonia synthesis against 1/T: nearly a
    # straight line, falling as the temperature rises.
    "s82-fig-alt": (
        'Gráfica de ln K de la síntesis del amoníaco en función de 1/T: casi una recta; K disminuye al aumentar la temperatura.'),
    # s82-fig-long (727 characters)
    # numbers: #0=1000, #1=0.9, #2=3.5, #3=300, #4=400, #5=500, #6=700, #7=1000, #8=3, #9=2,
    # #10=−17, #11=15, #12=−14.9, #13=1000, #14=−9.3, #15=700, #16=13.2, #17=298.15, #18=455,
    # #19=298.15, #20=298.15, #21=−12.8, #22=1000
    # The horizontal axis is the inverse temperature, #0 kelvin divided by T, from #1 to #2; a
    # second scale along the top gives the temperature itself, #3, #4, #5, #6 and #7 kelvin. The
    # vertical axis is the natural logarithm of the equilibrium constant K of N2 + #8 H2 to #9
    # NH3, from #10 to #11. Nine tabulated points rise from #12 at #13 kelvin (left) through #14
    # at #15 kelvin, where a dotted vertical line marks the converter temperature, to #16 at #17
    # kelvin (right); ln K passes through zero near #18 kelvin. A dashed straight line, computed
    # with the constant reaction enthalpy at #19 kelvin, passes through the #20 kelvin point and
    # runs above the points at high temperature, reaching #21 at #22 kelvin.
    "s82-fig-long": (
        'El eje horizontal representa la temperatura inversa, #0 kelvin dividido por T, de #1 a #2; una segunda escala en el borde superior indica la propia temperatura: #3, #4, #5, #6 y #7 kelvin. '
        'El eje vertical representa el logaritmo natural de la constante de equilibrio K de la síntesis del amoníaco, en la que #8 moles de hidrógeno por mol de nitrógeno dan #9 moles de amoníaco, de #10 a #11. '
        '#W0 puntos tabulados suben desde #12, a #13 kelvin (a la izquierda), pasando por #14, a #15 kelvin, donde una línea punteada vertical marca la temperatura del reactor, hasta #16, a #17 kelvin (a la derecha); ln K pasa por cero cerca de #18 kelvin. '
        'Una recta discontinua, calculada con la entalpía de reacción a #19 kelvin, tomada como constante, pasa por el punto de #20 kelvin y queda por encima de los puntos a alta temperatura, hasta alcanzar #21, a #22 kelvin.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

