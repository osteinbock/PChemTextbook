"""Spanish strings for Section 4.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch04/ch04_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch04_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch04_01_microstates.pdf, ch04_01_microstates.svg
    "Fraction in the left half, $N_\\mathrm{L}/N$": "Fracción en la mitad izquierda, $N_\\mathrm{L}/N$",
    "Relative count, $W/W_\\mathrm{even}$": "Recuento relativo, $W/W_\\mathrm{even}$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$N$ = 10", "$N$ = 1000"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch04_01_microstates.csv
    "Molecules N": "Moléculas N",
    "Number in left half": "Número en la mitad izquierda",
    "Fraction in left half": "Fracción en la mitad izquierda",
    "W relative to the even split": "W relativo al reparto a partes iguales",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s41-fig-alt (147 characters)
    # numbers: #0=10, #1=1000
    # Graph of relative numbers of microstates against the fraction in the left half: a broad
    # peak at one half for #0 molecules, a narrow spike for #1.
    "s41-fig-alt": (
        'Número relativo de microestados en función de la fracción en la mitad izquierda: pico ancho centrado en un medio para #0 moléculas, pico agudo para #1.'),
    # s41-fig-long (614 characters)
    # numbers: #0=0, #1=1, #2=0, #3=1, #4=1, #5=10, #6=0.19, #7=0, #8=1, #9=0.0040, #10=1000,
    # #11=0.019, #12=0.44, #13=0.56
    # The horizontal axis shows the fraction of the molecules that are in the left half, from #0
    # to #1, and the vertical axis the number of microstates divided by its value at the even
    # split, from #2 to #3. Both curves peak at #4 at a fraction of one half. The solid curve
    # for #5 molecules, with circles at the eleven possible fractions, is broad: it falls to
    # half its peak about #6 from the center, and at fractions #7 and #8 it is still #9. The
    # dashed curve for #10 molecules is a narrow spike that falls to half its peak only #11 from
    # the center and is below a thousandth of its peak outside fractions #12 to #13.
    "s41-fig-long": (
        'El eje horizontal representa la fracción de las moléculas que están en la mitad izquierda, de #0 a #1, y el eje vertical, el número de microestados dividido entre su valor en el reparto a partes iguales, de #2 a #3. Ambas curvas alcanzan su máximo, #4, en una fracción de un medio. La curva continua para #5 moléculas, con círculos en las once fracciones posibles, es ancha: baja a la mitad de su máximo a unos #6 del centro, y en las fracciones #7 y #8 todavía vale #9. La curva discontinua para #10 moléculas es un pico agudo que baja a la mitad de su máximo a solo #11 del centro y queda por debajo de una milésima de su máximo fuera del intervalo de fracciones entre #12 y #13.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch04_01_arrangements": [
        ("{left}", "{izq.}"),
        ("{right}", "{der.}"),
        # no English words (stay unless you add them):
        #   "{\\L}", "{\\R}"
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

# Other files the script writes (not translated): figures\src\ch04_01_values.tex
