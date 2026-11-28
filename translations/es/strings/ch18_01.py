"""Spanish strings for Section 18.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch18/ch18_01.py. Filled by the translator of Chapter 18 (es_tr18), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch18_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch18_01_energy.pdf, ch18_01_energy.svg
    #   as received: "best Gaussian\n−0.4244 at 0.2829"
    "best Gaussian\n#0 at #1": "mejor gaussiana\n#0 en #1",
    #   as received: "exact ground state, −0.5"
    "exact ground state, #0": "estado fundamental exacto, #0",
    "Gaussian trial function": "función de prueba gaussiana",
    "Exponent of the Gaussian, $\\alpha a_0^2$": "Exponente de la gaussiana, $\\alpha a_0^2$",
    "Energy, $E$/$E_\\mathrm{h}$": "Energía, $E$/$E_\\mathrm{h}$",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch18_01_energy.csv
    "Exponent, α a₀²": "Exponente, α a₀²",
    "Energy of the Gaussian, E/Eₕ": "Energía de la gaussiana, E/Eₕ",
    "Exact ground state, E/Eₕ": "Estado fundamental exacto, E/Eₕ",
    "Marker": "Marcador",
    # ch18_01_energy.csv (body)
    "open circle, minimum": "círculo vacío, mínimo",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s181-fig-alt (133 characters)
    # Graph of the energy of a Gaussian trial function for hydrogen against its exponent: the
    # curve's minimum stays above the exact energy.
    "s181-fig-alt":
        "Gráfica de la energía de una función de prueba gaussiana para el hidrógeno en función de su "
        "exponente: el mínimo queda por encima de la energía exacta.",
    # s181-fig-long (541 characters)
    # numbers: #0=0, #1=1.5, #2=−0.6, #3=0.35, #4=0, #5=0, #6=−0.4244, #7=0.2829, #8=0.30,
    # #9=1.5, #10=−0.5, #11=0.0756, #12=15.1
    # A curve on an exponent axis, α a₀², from #0 to #1 and an energy axis, E/Eₕ, from #2 to #3.
    # The solid curve, the energy of the Gaussian trial function, starts at #4 for an exponent
    # of #5, falls steeply to a minimum of #6 at #7, marked by an open circle, and then rises
    # nearly in a straight line to #8 at #9. A dashed horizontal line at #10 marks the exact
    # ground-state energy of hydrogen with a fixed nucleus. The curve never reaches the dashed
    # line; at its minimum it lies #11 Eₕ above it, #12 percent of the exact energy.
    "s181-fig-long":
        "Una curva sobre un eje de exponente, α a₀², de #0 a #1, y un eje de energía, E/Eₕ, de #2 a #3. La "
        "curva continua, la energía de la función de prueba gaussiana, empieza en #4 para un exponente de #5, "
        "baja bruscamente hasta un mínimo de #6, en #7, marcado con un círculo vacío, y después sube casi en "
        "línea recta hasta #8, en #9. Una línea horizontal discontinua en #10 marca la energía exacta del "
        "estado fundamental del hidrógeno con el núcleo fijo. La curva nunca alcanza la línea discontinua; en "
        "su mínimo queda #11 Eₕ por encima de ella, un #12 por ciento de la energía exacta.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
