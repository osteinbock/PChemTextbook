"""Spanish strings for Section 16.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch16/ch16_02.py; Spanish by the Chapter 16 translator (es_tr16), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch16_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch16_02_cones.pdf, ch16_02_cones.svg
    "Component perpendicular to the axis, in units of ħ": "Componente perpendicular al eje, en unidades de ħ",
    "Component along the axis, $L_z$/ħ": "Componente a lo largo del eje, $L_z$/ħ",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "z", "$m_l$ = 2", "$m_l$ = 1", "$m_l$ = 0", "$m_l$ = −1", "$m_l$ = −2"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch16_02_cones.csv
    "component perpendicular to z/ħ": "componente perpendicular a z/ħ",
    "angle to the z axis/°": "ángulo con el eje z/°",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s162-fig2-alt (139 characters)
    # numbers: #0=2, #1=2, #2=1, #3=0, #4=−1, #5=−2
    # Side view of the vector model for l = #0: five arrows of equal length end at heights #1,
    # #2, #3, #4, and #5 on the z axis, none along the axis.
    "s162-fig2-alt":
        "Vista lateral del modelo vectorial para l = #0: cinco flechas de igual longitud terminan a "
        "alturas #1, #2, #3, #4 y #5 del eje z, ninguna sobre el eje.",
    # s162-fig2-long (784 characters)
    # numbers: #0=−2, #1=2, #2=−2, #3=2, #4=2.45, #5=2, #6=2, #7=1, #8=0, #9=−1, #10=−2,
    # #11=35.3, #12=65.9, #13=90.0, #14=114.1, #15=144.7, #16=35.3, #17=0
    # The vertical axis is the component along the z axis in units of ħ, with ticks from #0 to
    # #1, and the horizontal axis the component perpendicular to it, with ticks from #2 to #3. A
    # dotted circle about the origin has the radius #4, the length of the angular momentum for l
    # = #5 in units of ħ. Five solid arrows run from the origin to the circle and end at heights
    # #6, #7, #8, #9, and #10, labeled with their values of m sub l. Each arrow is one edge of a
    # cone about the z axis; the dashed lines show the cone's other edge and its rim, seen from
    # the side. The arrows make the angles #11, #12, #13, #14, and #15 degrees with the z axis,
    # and the #16-degree angle of the top arrow is marked. The arrow for m sub l = #17 lies
    # flat, along the horizontal axis. No arrow points along the axis.
    "s162-fig2-long":
        "El eje vertical representa la componente a lo largo del eje z en unidades de ħ, con marcas de "
        "#0 a #1, y el eje horizontal, la componente perpendicular a él, con marcas de #2 a #3. Una "
        "circunferencia punteada centrada en el origen tiene el radio #4, la longitud del momento "
        "angular para l = #5 en unidades de ħ. Cinco flechas continuas van del origen a la "
        "circunferencia y terminan a las alturas #6, #7, #8, #9 y #10, rotuladas con sus valores de m "
        "sub l. Cada flecha es un lado de un cono alrededor del eje z; las líneas discontinuas muestran "
        "el otro lado del cono y su borde, vistos de perfil. Las flechas forman con el eje z ángulos "
        "de #11, #12, #13, #14 y #15 grados, y está marcado el ángulo de #16 grados de la flecha "
        "superior. La flecha para m sub l = #17 queda tendida a lo largo del eje horizontal. Ninguna "
        "flecha apunta a lo largo del eje.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch16_02_cross": [
        ("{area\\\\$ab\\sin\\theta$}", "{área\\\\$ab\\mathop{\\mathrm{sen}}\\theta$}"),
        ("{$\\symbfit{a}\\times\\symbfit{b}$\\\\out of the page}",
         "{$\\symbfit{a}\\times\\symbfit{b}$\\\\hacia fuera\\\\de la página}"),
        # the sine is "sen" (estilo_es R46)
        ("{$b\\sin\\theta$}", "{$b\\mathop{\\mathrm{sen}}\\theta$}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

