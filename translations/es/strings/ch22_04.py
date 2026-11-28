"""Spanish strings for Section 22.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch22/ch22_04.py. Spanish by the Chapter 22 translator (es_tr22), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch22_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_04_hcl.pdf, ch22_04_hcl.svg, ch22_04_raman.pdf, ch22_04_raman.svg
    "Relative height": "Altura relativa",
    # ch22_04_hcl.pdf, ch22_04_hcl.svg
    "Wavenumber, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$": "Número de onda, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",
    "P branch": "rama P",
    "R branch": "rama R",
    "band origin": "origen de banda",
    "gap": ("hueco", {"dy": 0.15}),
    # ch22_04_raman.pdf, ch22_04_raman.svg
    "laser line\n(cut off)": "línea del láser\n(cortada)",
    "Raman shift, $\\Delta\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$": "Desplazamiento Raman, $\\Delta\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",
    "anti-Stokes": "anti-Stokes",
    "Stokes": "Stokes",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "(b)", "P(2)", "P(1)", "R(0)", "R(1)", "H$^{35}$Cl", "H$^{37}$Cl", "6B̃", "4B̃"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch22_04_hcl.csv
    "Molecule": "Molécula",
    "Line": "Línea",
    # ch22_04_hcl.csv, ch22_04_raman.csv
    "Relative height": "Altura relativa",
    # ch22_04_hcl.csv (body)
    "HCl with chlorine-37": "HCl con cloro-37",
    "HCl with chlorine-35": "HCl con cloro-35",
    # ch22_04_raman.csv
    "Side": "Lado",
    "Lower level J": "J del nivel inferior",
    # ch22_04_raman.csv (body)
    "anti-Stokes": "anti-Stokes",
    "Stokes": "Stokes",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s224-ns-per-w (5 characters)
    "s224-ns-per-w": "tres",  # auto from "three": check the grammar in context
    # s224-ns-all-w (4 characters)
    "s224-ns-all-w": "nueve",  # auto from "nine": check the grammar in context
    # s224-ns-sym-w (3 characters)
    "s224-ns-sym-w": "seis",  # auto from "six": check the grammar in context
    # s224-ns-anti-w (5 characters)
    "s224-ns-anti-w": "tres",  # auto from "three": check the grammar in context
    # s224-ns-ratio-w (5 characters)
    # twice
    "s224-ns-ratio-w": "el doble",
    # s224-n2-jread-w (3 characters)
    "s224-n2-jread-w": "diez",  # auto from "ten": check the grammar in context
    # s224-ns-pairs-w (5 characters)
    "s224-ns-pairs-w": "tres",  # auto from "three": check the grammar in context
    # s224-c3-h-per-w (3 characters)
    "s224-c3-h-per-w": "dos",  # auto from "two": check the grammar in context
    # s224-c3-h-all-w (4 characters)
    "s224-c3-h-all-w": "cuatro",  # auto from "four": check the grammar in context
    # s224-c3-h-sym-w (5 characters)
    "s224-c3-h-sym-w": "tres",  # auto from "three": check the grammar in context
    # s224-c3-h-anti-w (3 characters)
    "s224-c3-h-anti-w": "uno",  # auto from "one": check the grammar in context
    # s224-fig1-alt (144 characters)
    # Stick spectrum of the HCl infrared band: two combs of lines with an empty gap at the band
    # origin, every line doubled by chlorine's two isotopes.
    "s224-fig1-alt":
        "Banda infrarroja del cloruro de hidrógeno en barras: dos peines con un hueco en el origen, "
        "y cada línea duplicada por los isótopos del cloro.",
    # s224-fig1-long (718 characters)
    # numbers: #0=2600, #1=3120, #2=2885.98, #3=3, #4=41.15, #5=1, #6=0, #7=2836, #8=2934, #9=2,
    # #10=1, #11=0, #12=1, #13=2
    # Two panels of vertical sticks against wavenumber in reciprocal centimeters, increasing to
    # the right. Panel a spans #0 to #1 and shows the whole band: the P branch below the band
    # origin at #2 and the R branch above it, each a comb whose sticks rise to a maximum at J =
    # #3 and fall away; no line sits at the origin, where a gap of #4 separates P(#5) from
    # R(#6). The R lines close up and the P lines spread apart away from the center. Panel b
    # enlarges #7 to #8 around P(#9), P(#10), R(#11) and R(#12). Each solid stick of HCl with
    # chlorine-35 has a dashed partner from chlorine-37, marked by an open circle, about #13
    # reciprocal centimeters to its left and about a third as tall. Computed from the measured
    # constants.
    "s224-fig1-long":
        "Dos paneles de barras verticales en función del número de onda, en centímetros recíprocos, "
        "que crece hacia la derecha. El panel a abarca de #0 a #1 y muestra la banda completa: la rama "
        "P por debajo del origen de banda, situado en #2, y la rama R por encima, cada una un peine "
        "cuyas barras suben hasta un máximo en J = #3 y luego decaen; no hay ninguna línea en el "
        "origen, donde un hueco de #4 separa P(#5) de R(#6). Las líneas R se juntan y las líneas P se "
        "separan al alejarse del centro. El panel b amplía la zona de #7 a #8 en torno a P(#9), "
        "P(#10), R(#11) y R(#12). Cada barra continua del cloruro de hidrógeno con cloro-35 tiene una "
        "compañera discontinua del cloro-37, marcada con un círculo vacío, unos #13 centímetros "
        "recíprocos a su izquierda y de aproximadamente un tercio de su altura. Calculado a partir de "
        "las constantes medidas.",
    # s224-fig2-alt (136 characters)
    # Stick spectrum of the rotational Raman lines of nitrogen on both sides of the laser line,
    # evenly spaced and alternating strong and weak.
    "s224-fig2-alt":
        "Líneas Raman rotacionales del nitrógeno, en barras, a ambos lados de la línea del láser: "
        "equiespaciadas y alternativamente intensas y débiles.",
    # s224-fig2-long (733 characters)
    # numbers: #0=−125, #1=125, #2=11.94, #3=7.96, #4=6
    # Vertical sticks against the Raman shift, from #0 to +#1 reciprocal centimeters. A tall
    # cut-off stick at zero marks the laser line. On each side a comb of lines starts #2 from
    # the laser line and continues in equal steps of #3: the anti-Stokes lines on the left, at
    # negative shift, and the Stokes lines on the right, at positive shift. Their heights rise
    # to a maximum near J = #4 and then fall, and they alternate; near the maximum each line
    # from an even J is about twice as tall as its neighbors from odd J. Each anti-Stokes line
    # is shorter than its Stokes partner, the more so the farther from the laser line, down to
    # about half at the edges. Computed from the measured rotational constant and the nuclear
    # spin of nitrogen-14.
    "s224-fig2-long":
        "Barras verticales en función del desplazamiento Raman, de #0 a +#1 centímetros recíprocos. Una "
        "barra alta y cortada en cero marca la línea del láser. A cada lado, un peine de líneas empieza "
        "a #2 de la línea del láser y continúa en escalones iguales de #3: las líneas anti-Stokes a la "
        "izquierda, con desplazamiento negativo, y las líneas Stokes a la derecha, con desplazamiento "
        "positivo. Sus alturas suben hasta un máximo cerca de J = #4 y luego bajan, y alternan; cerca "
        "del máximo, cada línea que parte de un J par mide aproximadamente el doble que sus vecinas de "
        "J impar. Cada línea anti-Stokes es más baja que su compañera Stokes, tanto más cuanto más "
        "lejos está de la línea del láser, hasta aproximadamente la mitad en los bordes. Calculado a "
        "partir de la constante rotacional medida y del espín nuclear del nitrógeno-14.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

