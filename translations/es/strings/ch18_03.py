"""Spanish strings for Section 18.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch18/ch18_03.py. Filled by the translator of Chapter 18 (es_tr18), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch18_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch18_03_ie.pdf, ch18_03_ie.svg
    "3d metals": "metales 3d",
    "Atomic number, $Z$": "Número atómico, $Z$",
    "First ionization energy/eV": "Primera energía de ionización/eV",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "He", "Ne", "Ar", "Kr", "Li", "Na", "K", "H", "B", "O", "Al", "S", "Ga"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch18_03_ie.csv
    "Atomic number Z": "Número atómico Z",
    "Element": "Elemento",
    "First ionization energy (eV)": "Primera energía de ionización (eV)",
    "Ground configuration": "Configuración fundamental",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s183-cr-par-stored (3 characters)
    "s183-cr-par-stored": "seis",  # "tiene seis electrones desapareados": checked in context
    # s183-cr-par-bu (4 characters)
    "s183-cr-par-bu": "cuatro",  # "solo cuatro": checked in context
    # s183-period-1 (3 characters)
    "s183-period-1": "dos",  # "tiene dos elementos": checked in context
    # s183-period-2 (5 characters)
    "s183-period-2": "ocho",  # "tienen ocho cada uno": checked in context
    # s183-period-3 (5 characters)
    "s183-period-3": "ocho",  # not used in the Spanish text of 18.3 (as in the English)
    # s183-fig-alt (149 characters)
    # numbers: #0=1, #1=36
    # Graph of the measured first ionization energy against atomic number from #0 to #1: a peak
    # at each noble gas and a sharp drop to the next alkali metal.
    "s183-fig-alt":
        "Primera energía de ionización medida en función del número atómico, de #0 a #1: un máximo en cada "
        "gas noble y una caída brusca al alcalino siguiente.",
    # s183-fig-long (867 characters)
    # numbers: #0=1, #1=36, #2=0, #3=27, #4=24.587, #5=21.565, #6=15.760, #7=14.000, #8=5.392,
    # #9=5.139, #10=4.341, #11=8.298, #12=9.323, #13=13.618, #14=14.534, #15=5.999, #16=9.394,
    # #17=6.561
    # The horizontal axis shows the atomic number from #0 (hydrogen) to #1 (krypton), with ticks
    # at the noble gases; the vertical axis shows the first ionization energy from #2 to #3 eV,
    # measured except for hydrogen's calculated value. The joined points form four sawteeth. The
    # noble gases, filled squares, are the peaks: helium #4 eV, neon #5 eV, argon #6 eV and
    # krypton #7 eV. Each of the first three drops to an alkali metal, an open triangle: lithium
    # #8 eV, sodium #9 eV and potassium #10 eV, the lowest value. Labeled dips interrupt the
    # rise: boron (#11 eV) below beryllium (#12 eV), oxygen (#13 eV) below nitrogen (#14 eV),
    # aluminum and sulfur in the next period, and gallium (#15 eV) below zinc (#16 eV). From
    # scandium to zinc, the stretch bracketed as the 3d metals, the values climb slowly, from
    # #17 eV, with small steps down.
    "s183-fig-long":
        "El eje horizontal representa el número atómico, de #0 (hidrógeno) a #1 (criptón), con marcas en los "
        "gases nobles; el eje vertical representa la primera energía de ionización, de #2 a #3 eV, medida "
        "salvo el valor calculado del hidrógeno. Los puntos unidos forman cuatro dientes de sierra. Los gases "
        "nobles, cuadrados rellenos, son los máximos: helio, #4 eV; neón, #5 eV; argón, #6 eV, y criptón, "
        "#7 eV. Después de cada uno de los tres primeros, la curva cae hasta un metal alcalino, un triángulo "
        "vacío: litio, #8 eV; sodio, #9 eV, y potasio, #10 eV, el valor más bajo. Unas caídas rotuladas "
        "interrumpen la subida: el boro (#11 eV) por debajo del berilio (#12 eV), el oxígeno (#13 eV) por "
        "debajo del nitrógeno (#14 eV), el aluminio y el azufre en el período siguiente, y el galio (#15 eV) "
        "por debajo del zinc (#16 eV). Del escandio al zinc, el tramo señalado con una llave como metales 3d, "
        "los valores suben lentamente desde #17 eV, con pequeños escalones hacia abajo.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
