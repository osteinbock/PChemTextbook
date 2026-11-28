"""Spanish strings for Section 14.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch14/ch14_04.py; Spanish by the Chapter 14 translator (es_tr14), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch14_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch14_04_packets.pdf, ch14_04_packets.svg
    "Position, $x$/nm": "Posición, $x$/nm",
    "Probability density,\n$|\\psi|^2$/nm$^{-1}$": "Densidad de probabilidad,\n$|\\psi|^2$/nm$^{-1}$",
    "Momentum, $p$/(10$^{-24}$ kg m s$^{-1}$)": "Momento, $p$/(10$^{-24}$ kg m s$^{-1}$)",
    "Probability density per unit\nmomentum/(10$^{24}$ kg$^{-1}$ m$^{-1}$ s)":
        "Densidad de probabilidad\ndel momento/(10$^{24}$ kg$^{-1}$ m$^{-1}$ s)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$\\sigma$ = 0.10 nm", "$\\sigma$ = 0.20 nm", "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch14_04_packets.csv
    "|ψ|²/nm⁻¹ for σ = #0 nm": "|ψ|²/nm⁻¹ para σ = #0 nm",
    "density per 10⁻²⁴ kg m s⁻¹ for σ = #0 nm": "densidad por 10⁻²⁴ kg m s⁻¹ para σ = #0 nm",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s144-fig1-alt (102 characters)
    # Two-panel graph: the Gaussian packet that is twice as narrow in position is twice as wide
    # in momentum.
    "s144-fig1-alt":
        "Gráfica de dos paneles: el paquete gaussiano que tiene la mitad de anchura en la posición "
        "tiene el doble de anchura en el momento.",
    # s144-fig1-long (739 characters)
    # numbers: #0=−0.8, #1=0.8, #2=0.10, #3=4.0, #4=0.20, #5=2.0, #6=−2, #7=2, #8=0.53, #9=0.26
    # Panel (a) plots the probability density against position, from #0 to #1 nm, for two
    # Gaussian wavefunctions. The packet of width #2 nm (solid line) peaks at #3 per nanometer;
    # the packet of width #4 nm (dashed line) is twice as wide and peaks at #5 per nanometer.
    # Panel (b) plots the probability density of the momentum, from #6 to #7 in units of 10⁻²⁴
    # kg m s⁻¹, for the same two states. Here the order is reversed: the narrow packet gives the
    # wide, low curve with a spread of #8, and the wide packet gives the narrow, tall curve with
    # a spread of #9, in the same units. Dots mark one spread on either side of the center on
    # every curve. For both states the product of the two spreads is the same, half the reduced
    # Planck constant.
    "s144-fig1-long":
        "El panel (a) representa la densidad de probabilidad en función de la posición, de #0 a "
        "#1 nm, para dos funciones de onda gaussianas. El paquete de anchura #2 nm (línea continua) "
        "alcanza un máximo de #3 por nanómetro; el paquete de anchura #4 nm (línea discontinua) es "
        "el doble de ancho y alcanza un máximo de #5 por nanómetro. El panel (b) representa la "
        "densidad de probabilidad del momento, de #6 a #7 en unidades de 10⁻²⁴ kg m s⁻¹, para los "
        "mismos dos estados. Aquí el orden se invierte: el paquete estrecho da la curva ancha y baja, "
        "con una dispersión de #8, y el paquete ancho da la curva estrecha y alta, con una dispersión "
        "de #9, en las mismas unidades. En cada curva, unos puntos marcan una dispersión a cada lado "
        "del centro. Para ambos estados, el producto de las dos dispersiones es el mismo: la mitad de "
        "la constante de Planck reducida.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
