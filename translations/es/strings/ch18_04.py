"""Spanish strings for Section 18.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch18/ch18_04.py. Filled by the translator of Chapter 18 (es_tr18), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch18_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch18_04_carbon.pdf, ch18_04_carbon.svg, ch18_04_helium.pdf, ch18_04_helium.svg
    "Energy above the ground level, $E$/eV": "Energía sobre el nivel fundamental, $E$/eV",
    # ch18_04_helium.pdf, ch18_04_helium.svg
    "Singlets": "Singletes",
    "Triplets": "Tripletes",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "2s$^{2}\\,$2p$^{2}$", "$^{3}\\mathrm{P}$", "$^{1}\\mathrm{D}$", "$^{1}\\mathrm{S}$",
#   "$^{3}\\mathrm{P}_{0}$  0", "$^{3}\\mathrm{P}_{1}$  16.42 cm$^{-1}$", "$^{3}\\mathrm{P}_{2}$
#   43.41 cm$^{-1}$", "1s$^{2}$ $^{1}\\mathrm{S}_{0}$", "1s$^{1}\\,$2s$^{1}$
#   $^{1}\\mathrm{S}_{0}$", "1s$^{1}\\,$2p$^{1}$ $^{1}\\mathrm{P}_{1}$", "1s$^{1}\\,$2s$^{1}$
#   $^{3}\\mathrm{S}_{1}$", "1s$^{1}\\,$2p$^{1}$ $^{3}\\mathrm{P}_{2,1,0}$", "58.43 nm", "2059
#   nm", "1083 nm"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch18_04_carbon.csv, ch18_04_helium.csv
    "Level": "Nivel",
    "Energy/cm-1": "Energía/cm-1",
    "Energy/eV": "Energía/eV",
    # ch18_04_carbon.csv
    "States": "Estados",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s184-fig1-alt (142 characters)
    # Energy-level diagram of carbon: the 2s² 2p² configuration splits into the terms ³P, ¹D and
    # ¹S, and ³P splits into three closely spaced levels.
    "s184-fig1-alt":
        "Diagrama de niveles de energía del carbono: la configuración 2s² 2p² se desdobla en los términos "
        "³P, ¹D y ¹S, y ³P, en tres niveles muy próximos.",
    # s184-fig1-long (559 characters)
    # numbers: #0=0, #1=3, #2=15, #3=0.60, #4=0, #5=1.26, #6=2.68, #7=100, #8=0, #9=16.42,
    # #10=43.41
    # The vertical axis gives the energy above the ground level in electronvolts, from #0 to #1.
    # In the left column a single line stands for the configuration 2s² 2p², drawn at the
    # average energy of its #2 states, #3 eV. Dotted lines fan out from it to three terms in the
    # middle column: ³P at the bottom, essentially at #4 eV, ¹D at #5 eV and ¹S at #6 eV. From
    # ³P a second fan leads to the right column, which shows the three levels of the ³P term on
    # a scale magnified #7 times: ³P₀ at #8, ³P₁ at #9 cm⁻¹ and ³P₂ at #10 cm⁻¹. The lowest
    # level of all is ³P₀.
    "s184-fig1-long":
        "El eje vertical da la energía sobre el nivel fundamental en electronvoltios, de #0 a #1. En la columna "
        "izquierda, una sola línea representa la configuración 2s² 2p², dibujada en la energía media de sus "
        "#2 estados, #3 eV. De ella parten en abanico líneas punteadas hacia tres términos en la columna "
        "central: ³P abajo, prácticamente en #4 eV; ¹D, en #5 eV, y ¹S, en #6 eV. Desde ³P, un segundo abanico "
        "lleva a la columna derecha, que muestra los tres niveles del término ³P en una escala ampliada #7 "
        "veces: ³P₀ en #8, ³P₁ en #9 cm⁻¹ y ³P₂ en #10 cm⁻¹. El nivel más bajo de todos es ³P₀.",
    # s184-fig2-alt (148 characters)
    # Energy-level diagram of helium: singlet and triplet levels in two columns, each triplet
    # below its singlet, with lines drawn only within each column.
    "s184-fig2-alt":
        "Diagrama de niveles de energía del helio: singletes y tripletes en dos columnas, cada triplete "
        "bajo su singlete, con líneas solo dentro de cada columna.",
    # s184-fig2-long (686 characters)
    # numbers: #0=0, #1=19.5, #2=19.5, #3=21.5, #4=0, #5=20.62, #6=21.22, #7=19.82, #8=20.96,
    # #9=58.43, #10=2059, #11=1083
    # The vertical axis gives the energy above the ground level in electronvolts; it is broken
    # between #0 and #1 eV and runs from #2 to #3 eV above the break. The left column holds the
    # singlet levels: the ground level 1s² ¹S₀ at #4, 1s¹ 2s¹ ¹S₀ at #5 eV and 1s¹ 2p¹ ¹P₁ at #6
    # eV. The right column holds the triplet levels: 1s¹ 2s¹ ³S₁ at #7 eV and 1s¹ 2p¹ ³P at #8
    # eV. Each triplet level lies below the singlet level of the same configuration. Solid
    # arrows in the singlet column run from 1s¹ 2p¹ ¹P₁ to the ground level (#9 nm) and to 1s¹
    # 2s¹ ¹S₀ (#10 nm); a dashed arrow in the triplet column runs from 1s¹ 2p¹ ³P to 1s¹ 2s¹ ³S₁
    # (#11 nm). No arrow joins the two columns.
    "s184-fig2-long":
        "El eje vertical da la energía sobre el nivel fundamental en electronvoltios; está interrumpido entre "
        "#0 y #1 eV y, por encima de la interrupción, va de #2 a #3 eV. La columna izquierda contiene los "
        "niveles singlete: el nivel fundamental 1s² ¹S₀, en #4; 1s¹ 2s¹ ¹S₀, en #5 eV, y 1s¹ 2p¹ ¹P₁, en #6 "
        "eV. La columna derecha contiene los niveles triplete: 1s¹ 2s¹ ³S₁, en #7 eV, y 1s¹ 2p¹ ³P, en #8 eV. "
        "Cada nivel triplete queda por debajo del nivel singlete de la misma configuración. En la columna de "
        "los singletes, unas flechas continuas van de 1s¹ 2p¹ ¹P₁ al nivel fundamental (#9 nm) y a 1s¹ 2s¹ ¹S₀ "
        "(#10 nm); en la columna de los tripletes, una flecha discontinua va de 1s¹ 2p¹ ³P a 1s¹ 2s¹ ³S₁ "
        "(#11 nm). Ninguna flecha une las dos columnas.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
