"""Spanish strings for Section 22.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch22/ch22_05.py. Spanish by the Chapter 22 translator (es_tr22), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch22_05
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_05_earth.pdf, ch22_05_earth.svg
    #   as received: "CO$_2$ bend, 667 cm$^{-1}$"
    "CO$_2$ bend, #0 cm$^{-1}$": "flexión del CO$_2$, #0 cm$^{-1}$",
    #   as received: "CO$_2$ antisymmetric\nstretch, 2349 cm$^{-1}$"
    "CO$_2$ antisymmetric\nstretch, #0 cm$^{-1}$": ("estiramiento\nantisimétrico del\nCO$_2$, #0 cm$^{-1}$", {"dx": -420}),
    #   as received: "surface, 288 K"
    "surface, #0 K": "superficie, #0 K",
    #   as received: "air,\n217 K"
    "air,\n#0 K": "aire,\n#0 K",
    "Wavenumber, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$": "Número de onda, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",
    "Emitted power per area and\nwavenumber/(W m$^{-2}$ cm)": "Potencia emitida por área y\nnúmero de onda/(W m$^{-2}$ cm)",
    # ch22_05_modes.pdf, ch22_05_modes.svg
    #   as received: "$\\tilde{\\mathcal{\\nu}}_{1}$ symmetric stretch\n3657 cm$^{-1}$, infrared and Raman"
    "$\\tilde{\\mathcal{\\nu}}_{1}$ symmetric stretch\n#0 cm$^{-1}$, infrared and Raman": "$\\tilde{\\mathcal{\\nu}}_{1}$ estiramiento simétrico\n#0 cm$^{-1}$, infrarrojo y Raman",
    #   as received: "$\\tilde{\\mathcal{\\nu}}_{2}$ bend\n1595 cm$^{-1}$, infrared and Raman"
    "$\\tilde{\\mathcal{\\nu}}_{2}$ bend\n#0 cm$^{-1}$, infrared and Raman": "$\\tilde{\\mathcal{\\nu}}_{2}$ flexión\n#0 cm$^{-1}$, infrarrojo y Raman",
    #   as received: "$\\tilde{\\mathcal{\\nu}}_{3}$ antisymmetric stretch\n3756 cm$^{-1}$, infrared and Raman"
    "$\\tilde{\\mathcal{\\nu}}_{3}$ antisymmetric stretch\n#0 cm$^{-1}$, infrared and Raman": "$\\tilde{\\mathcal{\\nu}}_{3}$ estiramiento antisimétrico\n#0 cm$^{-1}$, infrarrojo y Raman",
    #   as received: "$\\tilde{\\mathcal{\\nu}}_{1}$ symmetric stretch\n1333 cm$^{-1}$, Raman only"
    "$\\tilde{\\mathcal{\\nu}}_{1}$ symmetric stretch\n#0 cm$^{-1}$, Raman only": "$\\tilde{\\mathcal{\\nu}}_{1}$ estiramiento simétrico\n#0 cm$^{-1}$, solo Raman",
    #   as received: "$\\tilde{\\mathcal{\\nu}}_{2}$ bend (one of a pair)\n667 cm$^{-1}$, infrared only"
    "$\\tilde{\\mathcal{\\nu}}_{2}$ bend (one of a pair)\n#0 cm$^{-1}$, infrared only": "$\\tilde{\\mathcal{\\nu}}_{2}$ flexión (una de un par)\n#0 cm$^{-1}$, solo infrarrojo",
    #   as received: "$\\tilde{\\mathcal{\\nu}}_{3}$ antisymmetric stretch\n2349 cm$^{-1}$, infrared only"
    "$\\tilde{\\mathcal{\\nu}}_{3}$ antisymmetric stretch\n#0 cm$^{-1}$, infrared only": "$\\tilde{\\mathcal{\\nu}}_{3}$ estiramiento antisimétrico\n#0 cm$^{-1}$, solo infrarrojo",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "H$_2$O", "O", "H", "CO$_2$", "C"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch22_05_earth.csv
    "Wavenumber/cm-1": "Número de onda/cm-1",
    "Blackbody at #0 K/(W m-2 cm)": "Cuerpo negro a #0 K/(W m-2 cm)",
    # ch22_05_modes.csv
    "Molecule": "Molécula",
    "Mode": "Modo",
    "Measured wavenumber/cm-1": "Número de onda medido/cm-1",
    "Atom": "Átomo",
    "Horizontal displacement (normalized)": "Desplazamiento horizontal (normalizado)",
    "Vertical displacement (normalized)": "Desplazamiento vertical (normalizado)",
    # ch22_05_modes.csv (body)
    "symmetric stretch": "estiramiento simétrico",
    "bend": "flexión",
    "antisymmetric stretch": "estiramiento antisimétrico",
    "bend (one of a pair)": "flexión (una de un par)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s225-fig2-alt (134 characters)
    # numbers: #0=667, #1=217, #2=0.33, #3=288
    # Graph of blackbody emission against wavenumber: at the CO₂ bend, #0 cm⁻¹, air at #1 K
    # emits #2 times as much as the #3 K surface.
    "s225-fig2-alt":
        "Emisión de cuerpo negro por número de onda: en la flexión del dióxido de carbono, #0 "
        "cm⁻¹, el aire a #1 K emite #2 veces lo que la superficie a #3 K.",
    # s225-fig2-long (754 characters)
    # numbers: #0=0, #1=3000, #2=0, #3=0.5, #4=288, #5=0.43, #6=565, #7=2000, #8=217, #9=11,
    # #10=426, #11=667, #12=0.41, #13=0.13, #14=0.33, #15=2349
    # The horizontal axis shows the wavenumber from #0 to #1 reciprocal centimeters and the
    # vertical axis the power emitted per square meter and per reciprocal centimeter, from #2 to
    # #3 watts. The solid curve, for a blackbody at #4 K, the mean temperature of Earth's
    # surface, rises from zero to a peak of #5 at #6 reciprocal centimeters and falls to almost
    # zero above #7. The dashed curve, for a blackbody at #8 K, the temperature of the air at #9
    # km, lies below it everywhere and peaks at #10 reciprocal centimeters. A dotted vertical
    # line marks the carbon dioxide bend at #11 reciprocal centimeters, where the two curves
    # reach #12 and #13, a ratio of #14. A second line marks the antisymmetric stretch at #15,
    # where both curves are close to zero.
    "s225-fig2-long":
        "El eje horizontal representa el número de onda, de #0 a #1 centímetros recíprocos, y el eje "
        "vertical, la potencia emitida por metro cuadrado y por centímetro recíproco, de #2 a #3 "
        "watts. La curva continua, para un cuerpo negro a #4 K, la temperatura media de la superficie "
        "terrestre, sube desde cero hasta un máximo de #5, a #6 centímetros recíprocos, y cae casi a "
        "cero por encima de #7. La curva discontinua, para un cuerpo negro a #8 K, la temperatura del "
        "aire a #9 km, queda por debajo de ella en todas partes y tiene su máximo en #10 centímetros "
        "recíprocos. Una línea vertical punteada marca la flexión del dióxido de carbono en #11 "
        "centímetros recíprocos, donde las dos curvas alcanzan #12 y #13, un cociente de #14. Una "
        "segunda línea marca el estiramiento antisimétrico en #15, donde ambas curvas están cerca de "
        "cero.",
    # s225-fig1-alt (111 characters)
    # Drawings of the three vibrations of water and three of carbon dioxide, with arrows showing
    # how each atom moves.
    "s225-fig1-alt":
        "Dibujos de las tres vibraciones del agua y de tres del dióxido de carbono, con flechas que "
        "muestran cómo se mueve cada átomo.",
    # s225-fig1-long (959 characters)
    # numbers: #0=5, #1=3657, #2=0.07, #3=1595, #4=0.10, #5=3756, #6=0.1, #7=1333, #8=667,
    # #9=0.38, #10=2349, #11=0.38
    # Water, bent, left; carbon dioxide, linear, right; rows: symmetric stretch, bend,
    # antisymmetric stretch. Water's three are infrared and Raman active; its oxygen arrows are
    # drawn #0 times enlarged. Symmetric stretch, #1 reciprocal centimeters: both hydrogens move
    # outward along their bonds; oxygen moves down about #2 times as far. Bend, #3: both
    # hydrogens swing up and inward, closing the angle; oxygen moves down #4 times as far.
    # Antisymmetric stretch, #5: one hydrogen moves out along its bond, the other in; oxygen
    # moves sideways, about #6 times as far. Carbon dioxide (stretch arrows above the atoms).
    # Symmetric stretch, #7, Raman only: both oxygens move outward equally; carbon stays still.
    # Bend, #8, infrared only: carbon moves up, both oxygens down, each #9 times as far; a twin
    # bend runs perpendicular to the page. Antisymmetric stretch, #10, infrared only: carbon
    # moves toward one oxygen, both oxygens the other way, #11 times as far.
    "s225-fig1-long":
        "El agua, angular, a la izquierda; el dióxido de carbono, lineal, a la derecha; filas: "
        "estiramiento simétrico, flexión y estiramiento antisimétrico. Los tres modos del agua son "
        "activos en el infrarrojo y en Raman; sus flechas del oxígeno están ampliadas #0 veces. "
        "Estiramiento simétrico, #1 centímetros recíprocos: ambos hidrógenos se mueven hacia fuera a lo "
        "largo de sus enlaces; el oxígeno se mueve hacia abajo, unas #2 veces la distancia de los "
        "hidrógenos. Flexión, #3: ambos hidrógenos giran hacia arriba y hacia dentro, cerrando el "
        "ángulo; el oxígeno se mueve hacia abajo #4 veces la distancia de los hidrógenos. "
        "Estiramiento antisimétrico, #5: un hidrógeno se mueve hacia fuera a lo largo de su enlace y el "
        "otro hacia dentro; el oxígeno se mueve lateralmente, unas #6 veces esa distancia. Dióxido de "
        "carbono (flechas de los estiramientos por encima de los átomos). Estiramiento simétrico, #7, "
        "solo Raman: ambos oxígenos se mueven hacia fuera por igual; el carbono permanece quieto. "
        "Flexión, #8, solo infrarrojo: el carbono se mueve hacia arriba y ambos oxígenos hacia abajo, "
        "cada uno #9 veces la distancia del carbono; una flexión gemela se produce perpendicularmente "
        "a la página. Estiramiento antisimétrico, #10, solo infrarrojo: el carbono se mueve hacia un "
        "oxígeno, y ambos oxígenos en sentido contrario, #11 veces la distancia del carbono.",
    # s225-p4-b-list (70 characters)
    # numbers: #0=3681, #1=3000, #2=2960, #3=2844, #4=1477, #5=1455, #6=1345, #7=1165, #8=1060,
    # #9=1033
    # #0, #1, #2, #3, #4 (two modes), #5, #6, #7, #8, #9
    "s225-p4-b-list": "#0, #1, #2, #3, #4 (dos modos), #5, #6, #7, #8, #9",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

