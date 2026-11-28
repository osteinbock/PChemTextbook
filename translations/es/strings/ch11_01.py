"""Spanish strings for Section 11.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch11/ch11_01.py; filled by the translator of Chapter 11 (es_tr11, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch11_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch11_01_energy.pdf, ch11_01_energy.svg
    "threshold of\nOH + CH$_4$": "umbral de\nOH + CH$_4$",
    "Threshold energy, $E_{\\mathrm{min}}$/(kJ mol$^{-1}$)": "Energía umbral, $E_{\\mathrm{min}}$/(kJ mol$^{-1}$)",
    "Fraction of collisions above $E_{\\mathrm{min}}$": "Fracción de colisiones\npor encima de $E_{\\mathrm{min}}$",
    # ch11_01_surface.pdf, ch11_01_surface.svg
    "Distance A–B (B–C bond lengths)": "Distancia A–B (longitudes del enlace B–C)",
    "Distance B–C (B–C bond lengths)": "Distancia B–C (longitudes del enlace B–C)",
    "reactants\nA + BC": "reactivos\nA + BC",
    "products AB + C": "productos AB + C",
    "plateau:\nall three\napart": "meseta:\nlos tres\nseparados",
    "activated\ncomplex": "complejo\nactivado",
    "activated complex": "complejo activado",
    "reactants": "reactivos",
    "products": "productos",
    "Reaction coordinate": "Coordenada de reacción",
    "Potential energy": "Energía potencial",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "298 K", "400 K", "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch11_01_energy.csv
    "Fraction at #0 K": "Fracción a #0 K",
    # ch11_01_surface.csv
    "Reaction coordinate (model units)": "Coordenada de reacción (unidades del modelo)",
    "A–B distance (B–C bond lengths)": "Distancia A–B (longitudes del enlace B–C)",
    "B–C distance (B–C bond lengths)": "Distancia B–C (longitudes del enlace B–C)",
    "Potential energy above the reactant valley (B–C bond energies)":
        "Energía potencial sobre el valle de los reactivos (energías del enlace B–C)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s111-fig1-alt (132 characters)
    # numbers: #0=298, #1=400, #2=4.6
    "s111-fig1-alt": (
        "Fracción de colisiones por encima de una energía umbral: calentar de #0 a #1 kelvin la "
        "multiplica por #2 en el umbral de radical hidroxilo más metano."),
    # s111-fig1-long (660 characters)
    # numbers: #0=0, #1=30, #2=0.000001, #3=1, #4=1, #5=298, #6=0.0000055, #7=30, #8=400,
    # #9=0.00012, #10=14.8, #11=0.0026, #12=0.012, #13=4.6
    "s111-fig1-long": (
        "El eje horizontal representa la energía umbral, de #0 a #1 kilojoules por mol, y el eje "
        "vertical, en escala logarítmica de #2 a #3, la fracción de colisiones cuya energía a lo "
        "largo de la línea de centros la supera. Las dos curvas parten de #4 en la energía cero y "
        "bajan como rectas en esta escala. La línea continua, para #5 K, baja de forma "
        "pronunciada, hasta #6 en #7 kilojoules por mol; la línea discontinua, para #8 K, baja de "
        "forma menos pronunciada, hasta #9. Una línea punteada vertical marca #10 kilojoules por "
        "mol, el umbral de la reacción del radical hidroxilo con metano. Allí la línea continua ha bajado hasta "
        "#11 (un círculo) y la discontinua hasta #12 (un cuadrado), #13 veces ese valor."),
    # s111-fig2-alt (133 characters)
    "s111-fig2-alt": (
        "Mapa de curvas de nivel de un modelo de transferencia de átomo: un camino discontinuo "
        "cruza un punto de silla, con su máximo en el complejo activado."),
    # s111-fig2-long (788 characters)
    # numbers: #0=0.55, #1=3.6, #2=1, #3=0.22, #4=1.3
    "s111-fig2-long": (
        "El panel (a) es un mapa de curvas de igual energía con la distancia A–B en horizontal y "
        "la distancia B–C en vertical, ambas de #0 a #1 longitudes de enlace. Un valle alargado "
        "recorre el borde inferior, donde B y C están enlazados y A está lejos (reactivos, "
        "A + BC), y un segundo valle sube por el borde izquierdo, donde A y B están enlazados "
        "(productos, AB + C). La parte superior derecha, con los tres átomos separados, es una "
        "meseta situada #2 energía de enlace B–C por encima del valle de los reactivos. Un camino "
        "discontinuo llega a lo largo del valle de los reactivos, se curva y sale por el valle de "
        "los productos. En el recodo, un punto marca el complejo activado, situado en un punto de silla de "
        "#3 energías de enlace de altura, donde las dos distancias valen #4 longitudes de enlace. "
        "El panel (b) representa la energía a lo largo del camino, que sube desde el nivel de los "
        "reactivos (línea punteada) hasta un único máximo en el complejo activado y vuelve a "
        "bajar."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
