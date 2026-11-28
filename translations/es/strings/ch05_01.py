"""Spanish strings for Section 5.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch05/ch05_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch05_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch05_01_lime.pdf, ch05_01_lime.svg
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Energy/(kJ mol$^{-1}$)": "Energía/(kJ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "Δ$_\\mathrm{r}$$H$°", "$T$Δ$_\\mathrm{r}$$S$°", "Δ$_\\mathrm{r}$$G$°", "1117 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch05_01_lime.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Standard reaction enthalpy/(kJ mol-1)": "Entalpía estándar de reacción/(kJ mol-1)",
    "T times standard reaction entropy/(kJ mol-1)": "T por la entropía estándar de reacción/(kJ mol-1)",
    "Standard reaction Gibbs energy/(kJ mol-1)": "Energía libre estándar de reacción/(kJ mol-1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s51-fig-alt (145 characters)
    # numbers: #0=1117
    # Graph against temperature for calcium carbonate decomposition: the reaction Gibbs energy,
    # enthalpy minus T times entropy, crosses zero at #0 K.
    "s51-fig-alt": (
        'Gráfica en función de T para la descomposición del carbonato de calcio: la energía libre de reacción, entalpía menos T por entropía, se anula a #0 K.'),
    # s51-fig-long (675 characters)
    # numbers: #0=300, #1=1500, #2=80, #3=260, #4=179.0, #5=48.1, #6=300, #7=240.3, #8=1500,
    # #9=130.9, #10=300, #11=1117, #12=61.3, #13=1500
    # Three straight lines on a temperature axis from #0 to #1 K and an energy axis from minus
    # #2 to #3 kJ per mole. The standard reaction enthalpy, a solid line, stays flat at #4 kJ
    # per mole. The product of temperature and standard reaction entropy, a dashed line, rises
    # from #5 kJ per mole at #6 K to #7 kJ per mole at #8 K. The standard reaction Gibbs energy,
    # a dash-dot line, is their difference; it falls from #9 kJ per mole at #10 K, crosses zero
    # at #11 K, where a dotted vertical line marks the crossing, and reaches minus #12 kJ per
    # mole at #13 K. Below the crossing the enthalpy line lies above the entropy line; above it
    # the entropy line lies higher.
    "s51-fig-long": (
        'Tres rectas sobre un eje de temperatura de #0 a #1 K y un eje de energía de menos #2 a #3 kJ por mol. La entalpía estándar de reacción, una línea continua, se mantiene horizontal en #4 kJ por mol. El producto de la temperatura por la entropía estándar de reacción, una línea discontinua, sube desde #5 kJ por mol, a #6 K, hasta #7 kJ por mol, a #8 K. La energía libre estándar de reacción, una línea de trazo y punto, es su diferencia; baja desde #9 kJ por mol, a #10 K, pasa por cero a #11 K, donde una línea vertical punteada marca el cruce, y llega a menos #12 kJ por mol, a #13 K. Por debajo del cruce, la línea de la entalpía queda por encima de la de la entropía; por encima del cruce, la línea de la entropía queda más alta.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

