"""Spanish strings for Section 22.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch22/ch22_01.py; Spanish by the Chapter 22 translator (es_tr22), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch22_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_01_absorbance.pdf, ch22_01_absorbance.svg
    #   as received: "$A$ = 0.800 at 451.0 nm"
    "$A$ = #0 at #1 nm": "$A$ = #0 a #1 nm",
    #   as received: "ε = 139,500 L mol$^{-1}$ cm$^{-1}$\n$L$ = 1.00 cm\n[β-carotene] = $A$/ε$L$"
    "ε = #0 L mol$^{-1}$ cm$^{-1}$\n$L$ = #1 cm\n[β-carotene] = $A$/ε$L$":
        "ε = #0 L mol$^{-1}$ cm$^{-1}$\n$L$ = #1 cm\n[β-caroteno] = $A$/ε$L$",
    "Wavelength, λ/nm": "Longitud de onda, λ/nm",
    "Absorbance, $A$": "Absorbancia, $A$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "= 5.73 µmol L$^{-1}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch22_01_absorbance.csv
    "A (measured spectrum scaled to the solution of Example #0)":
        "A (espectro medido, escalado a la solución del ejemplo #0)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s221-fig2-alt (147 characters)
    # numbers: #0=0.800, #1=451.0
    # Graph of absorbance against wavelength: the measured band shape of beta-carotene, scaled
    # to peak at A = #0 at #1 nm, gives its concentration.
    "s221-fig2-alt":
        "Gráfica de absorbancia en función de la longitud de onda: la banda medida del "
        "betacaroteno, con máximo A = #0, a #1 nm, da su concentración.",
    # s221-fig2-long (686 characters)
    # numbers: #0=350, #1=600, #2=0, #3=0.95, #4=0.09, #5=351, #6=0.800, #7=451.0, #8=0.64,
    # #9=476, #10=550, #11=408, #12=491, #13=139,500, #14=1.00, #15=5.73
    "s221-fig2-long":
        "El eje horizontal representa la longitud de onda, de #0 a #1 nm, y el eje vertical, la "
        "absorbancia, de #2 a #3. La forma de la banda medida, escalada a esta solución y sombreada "
        "por debajo, sube desde aproximadamente #4, a #5 nm, hasta su máximo de #6, a #7 nm, "
        "marcado con un círculo vacío y con líneas punteadas hacia ambos ejes. Un segundo máximo, "
        "más bajo, de aproximadamente #8, está cerca de #9 nm, y la banda cae casi a cero hacia "
        "#10 nm; queda por encima de la mitad de su altura máxima entre aproximadamente #11 y #12 "
        "nm. Una nota junto a la banda da el coeficiente de absorción molar en el máximo, #13 "
        "litros por mol y por centímetro, el paso óptico, #14 centímetros, y la concentración que "
        "se deduce, A dividida por el producto de épsilon y L, #15 micromoles por litro.",
    # s221-fig1-alt (133 characters)
    "s221-fig1-alt":
        "Diagramas de niveles de la absorción, la emisión estimulada y la emisión espontánea entre "
        "dos niveles, y de las dispersiones de Rayleigh y Raman.",
    # s221-fig1-long (792 characters)
    "s221-fig1-long":
        "Fila superior: tres paneles con un nivel inferior y uno superior. Absorción: llega una "
        "flecha ondulada de fotón y una flecha continua apunta hacia arriba, del nivel inferior al "
        "superior. Emisión estimulada: llega un fotón, una flecha apunta hacia abajo y salen dos "
        "fotones. Emisión espontánea: no llega ningún fotón; una flecha apunta hacia abajo y sale "
        "un fotón. Fila inferior: dos paneles con un nivel más bajo, un primer nivel excitado justo "
        "encima y una línea discontinua muy por encima, que no es un nivel de la molécula. "
        "Dispersión de Rayleigh: una flecha sube hasta la línea discontinua y otra igual vuelve al "
        "nivel más bajo; el fotón que entra y el que sale valen ambos h nu. Dispersión Raman: la "
        "flecha de bajada termina en el primer nivel excitado, de modo que es más corta, y el fotón "
        "que sale vale h nu menos delta E, la separación entre los dos niveles más bajos.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch22_01_processes": [
        ("{upper}", "{superior}"),
        ("{lower}", "{inferior}"),
        ("{Absorption}", "{Absorción}"),
        ("{Stimulated\\\\emission}", "{Emisión\\\\estimulada}"),
        ("{Spontaneous\\\\emission}", "{Emisión\\\\espontánea}"),
        ("{first\\\\excited}", "{primer nivel\\\\excitado}"),
        ("{lowest}", "{más bajo}"),
        ("{Rayleigh scattering}", "{Dispersión\\\\de Rayleigh}"),
        ("{Raman scattering}", "{Dispersión\\\\Raman}"),
    ],
}
TIKZ_KEEP = ["Rayleigh"]   # English words that are also correct Spanish in a TikZ label
