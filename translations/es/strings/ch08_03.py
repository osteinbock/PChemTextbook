"""Spanish strings for Section 8.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch08/ch08_03.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch08_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch08_03_fractions.pdf, ch08_03_fractions.svg
    "acetic acid": ("ácido acético", {"dx": -0.08, "dy": -0.08}),
    "acetate": "acetato",
    "buffer range": "intervalo de\namortiguación",
    "Fraction of the acid in each form": "Fracción del ácido en cada forma",
    # ch08_03_agcl.pdf, ch08_03_agcl.svg
    "with KNO$_3$ (inert ions)": "con KNO$_3$ (iones inertes)",
    "with NaCl (common ion)": "con NaCl (ion común)",
    "pure water": "agua pura",
    "Molality of added salt, $b$/(mmol kg$^{-1}$)": "Molalidad de la sal añadida, $b$/(mmol kg$^{-1}$)",
    "Free Ag$^{+}$ molality, $b_{\\mathrm{Ag}^{+}}$/(mol kg$^{-1}$)": "Molalidad del Ag$^{+}$ libre, $b_{\\mathrm{Ag}^{+}}$/(mol kg$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "p$K_\\mathrm{a}$ = 4.76", "pH"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch08_03_agcl.csv
    "Molality of added salt/(mmol kg-1)": "Molalidad de la sal añadida/(mmol kg-1)",
    "Free Ag+ with KNO3/(mol kg-1)": "Ag+ libre con KNO3/(mol kg-1)",
    "Free Ag+ with NaCl/(mol kg-1)": "Ag+ libre con NaCl/(mol kg-1)",
    # ch08_03_fractions.csv
    "Fraction as acetic acid": "Fracción como ácido acético",
    "Fraction as acetate": "Fracción como acetato",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s83-f1-alt (134 characters)
    # numbers: #0=4.76
    # Graph against pH: the fractions of acetic acid and acetate cross at one half at pH #0, and
    # each pH unit changes their ratio tenfold.
    "s83-f1-alt": (
        'Gráfica frente al pH: las fracciones de ácido acético y acetato valen un medio a pH #0; cada unidad de pH multiplica o divide su cociente por diez.'),
    # s83-f1-long (572 characters)
    # numbers: #0=2, #1=8, #2=0, #3=1, #4=1, #5=4.76, #6=3.76, #7=5.76, #8=9.1, #9=2, #10=0.17,
    # #11=8, #12=0.06
    # Two curves on a pH axis from #0 to #1 and a fraction axis from #2 to #3. The fraction
    # present as acetic acid, a solid line, starts near #4 at low pH and falls in an S-shaped
    # curve; the fraction present as acetate, a dashed line, rises as its mirror image. The two
    # cross at one half at pH #5, the pKa, marked by a dotted vertical line, with a dotted
    # horizontal line at one half. A shaded band from pH #6 to #7 marks the buffer range; at its
    # edges the minor form makes up #8 percent. At pH #9 only #10 percent is acetate, and at pH
    # #11 only #12 percent remains acetic acid.
    "s83-f1-long": (
        'Dos curvas sobre un eje de pH de #0 a #1 y un eje de fracción de #2 a #3. '
        'La fracción presente como ácido acético, una línea continua, empieza cerca de #4 a pH bajo y baja describiendo una curva en forma de S; la fracción presente como acetato, una línea discontinua, sube como su imagen especular. '
        'Las dos se cruzan en el valor un medio a pH #5, el pKa, marcado con una línea punteada vertical, con una línea punteada horizontal en el valor un medio. '
        'Una banda sombreada entre pH #6 y #7 marca el intervalo de amortiguación; en sus bordes, la forma minoritaria supone el #8 por ciento. '
        'A pH #9, solo el #10 por ciento es acetato, y a pH #11 solo queda como ácido acético el #12 por ciento.'),
    # s83-f2-alt (148 characters)
    # numbers: #0=600
    # Graph of free silver-ion molality over AgCl, logarithmic axis: added potassium nitrate
    # raises it slightly, sodium chloride lowers it about #0-fold.
    "s83-f2-alt": (
        'Molalidad del ion plata libre sobre cloruro de plata, eje logarítmico: el nitrato de potasio la eleva un poco; el cloruro de sodio la divide por unos #0.'),
    # s83-f2-long (759 characters)
    # numbers: #0=0, #1=10, #2=10, #3=8, #4=10, #5=4, #6=1.3, #7=10, #8=5, #9=1.5, #10=10,
    # #11=5, #12=10, #13=1.9, #14=10, #15=7, #16=1, #17=2.3, #18=10, #19=8, #20=10
    # Two curves against the molality of added salt, from #0 to #1 millimoles per kilogram, with
    # the molality of free silver ion over solid silver chloride, chloride complexes neglected,
    # on a logarithmic axis from #2 to the minus #3 to #4 to the minus #5 moles per kilogram.
    # Both start at the value in pure water, #6 times #7 to the minus #8 moles per kilogram,
    # marked by an open circle at zero added salt. With potassium nitrate, a solid line, the
    # molality rises slowly and reaches #9 times #10 to the minus #11 moles per kilogram at #12
    # millimoles per kilogram. With sodium chloride, a dashed line, it falls steeply at first,
    # to #13 times #14 to the minus #15 at #16 millimole per kilogram, and then more slowly, to
    # #17 times #18 to the minus #19 at #20 millimoles per kilogram.
    "s83-f2-long": (
        'Dos curvas en función de la molalidad de la sal añadida, de #0 a #1 milimoles por kilogramo, con la molalidad del ion plata libre en equilibrio con cloruro de plata sólido, despreciando los complejos de cloruro, en un eje logarítmico que va desde #2 elevado a menos #3 hasta #4 elevado a menos #5 moles por kilogramo. '
        'Ambas parten del valor en agua pura, #6 por #7 elevado a menos #8 moles por kilogramo, marcado con un círculo vacío en el punto sin sal añadida. '
        'Con nitrato de potasio, una línea continua, la molalidad sube lentamente y alcanza #9 por #10 elevado a menos #11 moles por kilogramo, en #12 milimoles por kilogramo. '
        'Con cloruro de sodio, una línea discontinua, baja de forma pronunciada al principio, hasta #13 por #14 elevado a menos #15, en #16 milimol por kilogramo, y luego más despacio, hasta #17 por #18 elevado a menos #19, en #20 milimoles por kilogramo.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

