"""Spanish strings for Section 14.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch14/ch14_02.py; Spanish by the Chapter 14 translator (es_tr14), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch14_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch14_02_density.pdf, ch14_02_density.svg
    #   as received: "area\nbetween\n−$\\sigma$ and +$\\sigma$\n= 0.683"
    "area\nbetween\n−$\\sigma$ and +$\\sigma$\n= #0": "área\nentre\n−$\\sigma$ y +$\\sigma$\n= #0",
    # ch14_02_density.pdf, ch14_02_density.svg, ch14_02_packet.pdf, ch14_02_packet.svg
    "Position, $x$/nm": "Posición, $x$/nm",
    # ch14_02_density.pdf, ch14_02_density.svg
    "Probability density, $|\\psi|^2$/nm$^{-1}$": "Densidad de probabilidad,\n$|\\psi|^2$/nm$^{-1}$",
    # ch14_02_packet.pdf, ch14_02_packet.svg
    "real part of $\\psi$": "parte real de $\\psi$",
    #   as received: "Value relative to its peak at $x$ = 0"
    "Value relative to its peak at $x$ = #0": "Valor relativo a su máximo en $x$ = #0",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "−$\\sigma$", "+$\\sigma$", "$|\\psi|^2$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch14_02_density.csv, ch14_02_packet.csv
    "Position, x/nm": "Posición, x/nm",
    # ch14_02_density.csv
    "Probability density/nm⁻¹": "Densidad de probabilidad/nm⁻¹",
    "Inside −σ to +σ": "Entre −σ y +σ",
    # ch14_02_density.csv (body)
    "no": "no",
    "yes": "sí",
    # ch14_02_packet.csv
    "Real part of ψ relative to its value at x = #0": "Parte real de ψ relativa a su valor en x = #0",
    "Probability density relative to its peak": "Densidad de probabilidad relativa a su máximo",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s142-sol-nth (5 characters)
    # fifth
    "s142-sol-nth": "quinta",   # "La quinta conferencia Solvay" (14.2, Una mirada al pasado)
    # s142-mc-in (4 characters)
    "s142-mc-in": "cuatro",     # "una densidad cuatro veces la de una sola"
    # s142-mc-out (4 characters)
    "s142-mc-out": "cero",
    # s142-mc-sum (3 characters)
    "s142-mc-sum": "dos",       # "dos veces la densidad de una sola rendija"
    # s142-fig1-alt (117 characters)
    # numbers: #0=0.683
    # Graph of a bell-shaped probability density centered at zero; the shaded area between −σ
    # and +σ is #0 of the total.
    "s142-fig1-alt":
        "Gráfica de una densidad de probabilidad en forma de campana centrada en cero; el área "
        "sombreada entre −σ y +σ es #0 del total.",
    # s142-fig1-long (590 characters)
    # numbers: #0=−0.4, #1=0.4, #2=0, #3=4.6, #4=0.10, #5=4.0, #6=0, #7=2.4, #8=0.54, #9=2,
    # #10=0.4, #11=0.683, #12=0.317
    # The horizontal axis shows the position x from #0 to #1 nanometers and the vertical axis
    # the probability density in inverse nanometers, from #2 to #3. The solid curve is a
    # Gaussian bell centered at zero with width σ = #4 nanometers. It peaks at #5 per nanometer
    # at x = #6, has fallen to about #7 at ±σ and to #8 at ±#9σ, and is close to zero, but not
    # zero, at ±#10 nanometers. The region between the dotted lines at −σ and +σ is shaded and
    # labeled with its area, #11, the probability of finding the particle there. The unshaded
    # tails on both sides together hold the remaining #12.
    "s142-fig1-long":
        "El eje horizontal representa la posición x, de #0 a #1 nanómetros, y el eje vertical la "
        "densidad de probabilidad en nanómetros inversos, de #2 a #3. La curva continua es una "
        "campana de Gauss centrada en cero, de anchura σ = #4 nanómetros. Alcanza su máximo, #5 por "
        "nanómetro, en x = #6; ha bajado hasta unos #7 en ±σ y hasta #8 en ±#9σ, y en ±#10 "
        "nanómetros está cerca de cero, pero no es cero. La región entre las líneas punteadas "
        "situadas en −σ y +σ está sombreada y rotulada con su área, #11, la probabilidad de "
        "encontrar allí la partícula. Las colas sin sombrear de ambos lados contienen juntas el "
        "resto, #12.",
    # s142-fig2-alt (148 characters)
    # Graph of a wave packet: the real part of ψ oscillates between positive and negative
    # values, while the probability density is a smooth positive bell.
    "s142-fig2-alt":
        "Gráfica de un paquete de ondas: la parte real de ψ oscila entre valores positivos y "
        "negativos, y su densidad es una campana suave y positiva.",
    # s142-fig2-long (712 characters)
    # numbers: #0=−0.4, #1=0.4, #2=0, #3=−1.05, #4=1.15, #5=0.050, #6=4, #7=0.10, #8=1, #9=4.0,
    # #10=0.35, #11=14.3
    # The horizontal axis shows the position x from #0 to #1 nanometers and the vertical axis
    # each function relative to its value at x = #2, from #3 to #4; a dotted line marks zero.
    # The thin curve, the real part of ψ, oscillates with a wavelength of #5 nanometers inside
    # the Gaussian envelope exp(−x²/#6σ²), with σ = #7 nanometers: it starts at #8 at the center
    # and swings between positive and negative values, with #9 wavelengths between −σ and +σ,
    # and its swings fade out beyond about ±#10 nanometers. The thick curve, the probability
    # density, is a smooth bell that is positive everywhere and never oscillates; it is narrower
    # than the envelope of the thin curve and is the same density as in Figure #11.
    "s142-fig2-long":
        "El eje horizontal representa la posición x, de #0 a #1 nanómetros, y el eje vertical cada "
        "función relativa a su valor en x = #2, de #3 a #4; una línea punteada marca el cero. La "
        "curva fina, la parte real de ψ, oscila con una longitud de onda de #5 nanómetros dentro de "
        "la envolvente gaussiana exp(−x²/#6σ²), con σ = #7 nanómetros: parte de #8 en el centro y "
        "oscila entre valores positivos y negativos, con #9 longitudes de onda entre −σ y +σ, y sus "
        "oscilaciones se desvanecen más allá de unos ±#10 nanómetros. La curva gruesa, la densidad "
        "de probabilidad, es una campana suave, positiva en todas partes, que nunca oscila; es más "
        "estrecha que la envolvente de la curva fina y es la misma densidad que la de la figura #11.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
