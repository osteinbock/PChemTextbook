"""Spanish strings for Section 14.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch14/ch14_03.py; Spanish by the Chapter 14 translator (es_tr14), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch14_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch14_03_orth.pdf, ch14_03_orth.svg
    "sin $x$": "sen $x$",
    #   as received: "sin 2$x$"
    "sin #0$x$": "sen #0$x$",
    "Function value": "Valor de la función",
    #   as received: "sin $x$ · sin 2$x$; total area 0.000"
    "sin $x$ · sin #0$x$; total area #1": "sen $x$ · sen #0$x$; área total #1",
    "Product": "Producto",
    "Angle, $x$": "Ángulo, $x$",
    # ch14_03_outcomes.pdf, ch14_03_outcomes.svg
    #   as received: "expectation value\n−0.28 $\\mathit{ħ}\\mathit{k}$"
    "expectation value\n#0 $\\mathit{ħ}\\mathit{k}$": "valor esperado\n#0 $\\mathit{ħ}\\mathit{k}$",
    "Momentum found, $p$/($\\mathit{ħ}\\mathit{k}$)": "Momento medido, $p$/($\\mathit{ħ}\\mathit{k}$)",
    "Probability": "Probabilidad",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "(b)", "π/2", "π", "3π/2", "2π"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch14_03_orth.csv
    "x (multiples of π)": "x (múltiplos de π)",
    "sin x": "sen x",
    "sin 2x": "sen 2x",
    "sin x · sin 2x": "sen x · sen 2x",
    # ch14_03_outcomes.csv
    "Momentum found, p/(ħk)": "Momento medido, p/(ħk)",
    "Probability": "Probabilidad",
    "Note": "Nota",
    # ch14_03_outcomes.csv (body)
    "possible outcome": "resultado posible",
    "expectation value, not an outcome": "valor esperado, no es un resultado",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s143-fig1-alt (128 characters)
    # Graph of sin x, sin 2x, and their product over one full turn: the product has two positive
    # and two negative lobes of equal area.
    "s143-fig1-alt":
        "Gráfica de sen x, sen 2x y su producto en una vuelta completa: el producto tiene dos "
        "lóbulos positivos y dos negativos de igual área.",
    # s143-fig1-long (718 characters)
    # numbers: #0=0, #1=2, #2=2, #3=1, #4=2, #5=−1, #6=3, #7=2, #8=0, #9=2, #10=0.667,
    # #11=−0.667, #12=0.667, #13=0.000
    # Two panels share a horizontal axis, the angle x from #0 to #1π, with ticks at multiples of
    # π/#2. Panel (a) shows sin x as a solid curve, one full wave rising to #3 at π/#4 and
    # falling to #5 at #6π/#7, and sin 2x as a dashed curve, two full waves in the same range.
    # Panel (b) shows their product as a solid curve with four lobes, each a quarter turn wide.
    # The first lobe, from #8 to π/#9, lies above the axis and has area #10; the second and
    # third lie below it, each with area #11; the fourth lies above it again with area #12. The
    # lobes above the axis are shaded pale and those below it darker, and each is labeled with
    # its signed area. The areas add to #13, so the integral of the product over the full turn
    # vanishes.
    "s143-fig1-long":
        "Dos paneles comparten un eje horizontal, el ángulo x, de #0 a #1π, con marcas en múltiplos "
        "de π/#2. El panel (a) muestra sen x como una curva continua, una onda completa que sube "
        "hasta #3, en π/#4, y baja hasta #5, en #6π/#7, y sen 2x como una curva discontinua, dos "
        "ondas completas en el mismo intervalo. El panel (b) muestra su producto como una curva "
        "continua con cuatro lóbulos, cada uno de un cuarto de vuelta de ancho. El primer lóbulo, "
        "de #8 a π/#9, está por encima del eje y tiene un área de #10; el segundo y el tercero están "
        "por debajo, cada uno con un área de #11; el cuarto vuelve a estar por encima, con un área "
        "de #12. Los lóbulos situados por encima del eje están sombreados en tono claro y los "
        "situados por debajo, en tono más oscuro, y cada uno lleva rotulada su área con signo. Las "
        "áreas suman #13, de modo que la integral del producto a lo largo de la vuelta completa se "
        "anula.",
    # s143-fig2-alt (134 characters)
    # numbers: #0=0.64, #1=0.36
    # Bar chart of momentum outcomes: −ħk with probability #0, +ħk with #1, and the expectation
    # value between them, where no bar stands.
    "s143-fig2-alt":
        "Diagrama de barras de los resultados del momento: −ħk con probabilidad #0, +ħk con #1, y el "
        "valor esperado entre ambos, donde no hay barra.",
    # s143-fig2-long (492 characters)
    # numbers: #0=−1.8, #1=1.8, #2=0, #3=0.82, #4=−1, #5=0.64, #6=1, #7=0.36, #8=−0.28, #9=3,
    # #10=4
    # The horizontal axis shows the momentum found in a measurement, in units of ħk, from #0 to
    # #1, and the vertical axis the probability of that result, from #2 to #3. Only two bars
    # stand on the axis: at #4, with height #5, and at +#6, with height #7. A dashed vertical
    # line at #8 marks the expectation value of the momentum for the wavefunction proportional
    # to #9 exp(ikx) + #10 exp(−ikx). It lies between the two bars, nearer the taller one, at a
    # value that no single measurement returns.
    "s143-fig2-long":
        "El eje horizontal representa el momento medido, en unidades de ħk, de #0 a #1, y el eje "
        "vertical la probabilidad de ese resultado, de #2 a #3. Sobre el eje hay solo dos barras: "
        "una en #4, de altura #5, y otra en +#6, de altura #7. Una línea discontinua vertical en #8 "
        "marca el valor esperado del momento para la función de onda proporcional a "
        "#9 exp(ikx) + #10 exp(−ikx). Está entre las dos barras, más cerca de la más alta, en un "
        "valor que no da ninguna medición individual.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
