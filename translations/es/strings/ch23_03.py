"""Spanish strings for Section 23.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch23/ch23_03.py; filled by the translator of Chapter 23 (es_tr23, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch23_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch23_03_inversion.pdf, ch23_03_inversion.svg
    "upper laser level": "nivel láser superior",
    "lower laser level": "nivel láser inferior",
    "lifetime of the\nupper level": "tiempo de vida del\nnivel superior",
    "Time after the pump is switched on, $t$/μs": "Tiempo desde el encendido del bombeo, $t$/μs",
    "Fraction of all atoms": "Fracción de todos los átomos",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch23_03_inversion.csv
    "Time/µs": "Tiempo/µs",
    "Upper, N₂/N": "Superior, N₂/N",
    "Lower, N₁/N": "Inferior, N₁/N",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s233-ruby-date (12 characters)
    # numbers: #0=16, #1=1960
    "s233-ruby-date": "#0 de mayo de #1",  # in "El #0 de mayo de #1, en los Hughes ..." (checked)
    # s233-fig2-alt (149 characters)
    # Graph of two populations against time: the upper laser level fills over a few hundred
    # microseconds while the lower one stays below a hundredth of it.
    "s233-fig2-alt": "Dos poblaciones en función del tiempo: el nivel láser superior se llena en "
                     "unos cientos de microsegundos; el inferior no llega a una centésima de él.",
    # s233-fig2-long (722 characters)
    # numbers: #0=0, #1=500, #2=0.00001, #3=0.5, #4=0.060, #5=100, #6=0.090, #7=500, #8=0.010,
    # #9=0.00060, #10=100, #11=0.00090, #12=500
    # The horizontal axis shows the time after the pump is switched on, from #0 to #1
    # microseconds; the vertical axis, logarithmic from #2 to #3, shows the fraction of all
    # atoms in a level. The solid curve, the upper laser level, rises from zero, reaches #4 at
    # #5 microseconds (a dotted vertical line marks t = 1/k21, the lifetime of this level) and
    # levels off, reaching #6 at #7 microseconds. The dashed curve, the lower laser level, rises
    # in the same way but holds fewer atoms, never more than #8 times the upper level's
    # population, a ratio it approaches as the levels fill: #9 at #10 microseconds and #11 at
    # #12 microseconds. The upper level therefore holds more atoms than the lower one
    # throughout.
    "s233-fig2-long": "El eje horizontal representa el tiempo transcurrido desde que se enciende el bombeo, "
                      "de #0 a #1 microsegundos; el eje vertical, logarítmico de #2 a #3, representa la "
                      "fracción de todos los átomos que hay en un nivel. La curva continua, el nivel láser "
                      "superior, sube desde cero, alcanza #4, a los #5 microsegundos (una línea punteada "
                      "vertical marca t = 1/k21, el tiempo de vida de este nivel), y se estabiliza: llega a "
                      "#6, a los #7 microsegundos. La curva discontinua, el nivel láser inferior, sube de la "
                      "misma manera pero contiene menos átomos, nunca más de #8 veces la población del "
                      "nivel superior, un cociente al que tiende a medida que los niveles se llenan: #9, a "
                      "los #10 microsegundos, y #11, a los #12 microsegundos. Por tanto, el nivel superior "
                      "contiene más átomos que el inferior en todo momento.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch23_03_schemes": [
        ("{Energy (schematic)}", "{Energía (esquema)}"),
        ("{\\textbf{(a)} three-level laser}", "{\\textbf{(a)} láser de tres niveles}"),
        # two lines: on one, "bombeo" ran into the pump band of panel (b)
        ("{2\\enspace pump band}", "{2\\enspace banda de\\\\[-1pt]\\phantom{2\\enspace}bombeo}"),
        ("{1\\enspace upper laser\\\\[-1pt]\\phantom{1\\enspace}level}",
         "{1\\enspace nivel láser\\\\[-1pt]\\phantom{1\\enspace}superior}"),
        ("{0\\enspace ground level,\\\\[-1pt]\\phantom{0\\enspace}lower laser\\\\[-1pt]\\phantom{0\\enspace}level}",
         # four lines: "nivel fundamental," on one line touched the levels of panel (b)
         "{0\\enspace nivel\\\\[-1pt]\\phantom{0\\enspace}fundamental,\\\\[-1pt]\\phantom{0\\enspace}nivel láser\\\\[-1pt]\\phantom{0\\enspace}inferior}"),
        ("{pump}", "{\\footnotesize bombeo}", 2),
        ("{fast}", "{rápida}", 3),
        ("{laser, slow}", "{láser, lenta}", 2),
        ("{\\textbf{(b)} four-level laser}", "{\\textbf{(b)} láser de cuatro niveles}"),
        ("{3\\enspace pump band}", "{3\\enspace banda de bombeo}"),
        ("{2\\enspace upper laser\\\\[-1pt]\\phantom{2\\enspace}level}",
         "{2\\enspace nivel láser\\\\[-1pt]\\phantom{2\\enspace}superior}"),
        ("{1\\enspace lower laser\\\\[-1pt]\\phantom{1\\enspace}level}",
         "{1\\enspace nivel láser\\\\[-1pt]\\phantom{1\\enspace}inferior}"),
        ("{0\\enspace ground level}", "{0\\enspace nivel fundamental}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
