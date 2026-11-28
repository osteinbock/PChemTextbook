"""German strings for Section 18.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch18/ch18_04.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch18_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch18_04_carbon.pdf, ch18_04_carbon.svg, ch18_04_helium.pdf, ch18_04_helium.svg
    "Energy above the ground level, $E$/eV": "Energie über dem Grundniveau, $E$/eV",
    # ch18_04_helium.pdf, ch18_04_helium.svg
    "Singlets": "Singuletts",
    "Triplets": "Tripletts",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "2s$^{2}\\,$2p$^{2}$", "$^{3}\\mathrm{P}$", "$^{1}\\mathrm{D}$", "$^{1}\\mathrm{S}$",
#   "$^{3}\\mathrm{P}_{0}$  0", "$^{3}\\mathrm{P}_{1}$  16.42 cm$^{-1}$", "$^{3}\\mathrm{P}_{2}$
#   43.41 cm$^{-1}$", "1s$^{2}$ $^{1}\\mathrm{S}_{0}$", "1s$^{1}\\,$2s$^{1}$
#   $^{1}\\mathrm{S}_{0}$", "1s$^{1}\\,$2p$^{1}$ $^{1}\\mathrm{P}_{1}$", "1s$^{1}\\,$2s$^{1}$
#   $^{3}\\mathrm{S}_{1}$", "1s$^{1}\\,$2p$^{1}$ $^{3}\\mathrm{P}_{2,1,0}$", "58.43 nm", "2059
#   nm", "1083 nm"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch18_04_carbon.csv, ch18_04_helium.csv
    "Level": "Niveau",
    "Energy/cm-1": "Energie/cm-1",
    # "Energy/eV": "Energie/eV",  (common.py)
    # ch18_04_carbon.csv
    "States": "Zustände",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s184-fig1-alt (142 characters)
    # Energy-level diagram of carbon: the 2s² 2p² configuration splits into the terms ³P, ¹D and
    # ¹S, and ³P splits into three closely spaced levels.
    "s184-fig1-alt": "Niveaudiagramm von Kohlenstoff: Die Konfiguration 2s² 2p² spaltet sich in die Terme ³P, ¹D und ¹S auf, der Term ³P in drei eng benachbarte Niveaus.",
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
    "s184-fig1-long": "Die senkrechte Achse gibt die Energie über dem Grundniveau in Elektronenvolt an, von #0 bis #1. In der linken Spalte steht eine einzelne Linie für die Konfiguration 2s² 2p², gezeichnet bei der mittleren Energie ihrer #2 Zustände, #3 eV. Gepunktete Linien fächern sich von ihr zu drei Termen in der mittleren Spalte auf: ³P unten, praktisch bei #4 eV, ¹D bei #5 eV und ¹S bei #6 eV. Von ³P führt ein zweiter Fächer zur rechten Spalte, welche die drei Niveaus des ³P-Terms in einem #7-fach vergrößerten Maßstab zeigt: ³P₀ bei #8, ³P₁ bei #9 cm⁻¹ und ³P₂ bei #10 cm⁻¹. Das tiefste Niveau von allen ist ³P₀.",
    # s184-fig2-alt (148 characters)
    # Energy-level diagram of helium: singlet and triplet levels in two columns, each triplet
    # below its singlet, with lines drawn only within each column.
    "s184-fig2-alt": "Energieniveaudiagramm von Helium: Singulett- und Triplettniveaus in zwei Spalten, jedes Triplett unter seinem Singulett, Linien nur innerhalb der Spalten.",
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
    "s184-fig2-long": "Die senkrechte Achse gibt die Energie über dem Grundniveau in Elektronenvolt an; sie ist zwischen #0 und #1 eV unterbrochen und reicht oberhalb der Unterbrechung von #2 bis #3 eV. Die linke Spalte enthält die Singulettniveaus: das Grundniveau 1s² ¹S₀ bei #4, 1s¹ 2s¹ ¹S₀ bei #5 eV und 1s¹ 2p¹ ¹P₁ bei #6 eV. Die rechte Spalte enthält die Triplettniveaus: 1s¹ 2s¹ ³S₁ bei #7 eV und 1s¹ 2p¹ ³P bei #8 eV. Jedes Triplettniveau liegt unter dem Singulettniveau derselben Konfiguration. Durchgezogene Pfeile in der Singulettspalte führen von 1s¹ 2p¹ ¹P₁ zum Grundniveau (#9 nm) und zu 1s¹ 2s¹ ¹S₀ (#10 nm); ein gestrichelter Pfeil in der Triplettspalte führt von 1s¹ 2p¹ ³P zu 1s¹ 2s¹ ³S₁ (#11 nm). Kein Pfeil verbindet die beiden Spalten.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

