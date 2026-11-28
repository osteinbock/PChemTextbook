"""German strings for Section 22.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch22/ch22_02.py; filled by the Chapter 22 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch22_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_02_co.pdf, ch22_02_co.svg
    #   as received: "Population relative to J = 0"
    "Population relative to J = #0": "Besetzung relativ zu J = #0",
    #   as received: "from J = 7"
    "from J = #0": "aus J = #0",
    "Relative line strength": "Relative Linienstärke",
    "Frequency/GHz": "Frequenz/GHz",
    "Wavenumber/cm$^{-1}$": "Wellenzahl/cm$^{-1}$",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "J = 1 ← 0", "(a)", "298 K", "J = 13 ← 12", "(b)", "300 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch22_02_co.csv
    "Line (upper J ← lower J)": "Linie (oberes J ← unteres J)",
    "Frequency, ν/GHz": "Frequenz, ν/GHz",
    "Wavenumber, ν̃/cm⁻¹": "Wellenzahl, ν̃/cm⁻¹",
    "Population of the lower level at #0 K, N/N₀": "Besetzung des unteren Niveaus bei #0 K, N/N₀",
    "Relative line strength at #0 K": "Relative Linienstärke bei #0 K",
    "Frequency measured or catalog-calculated": "Frequenz gemessen oder vom Katalog berechnet",
    # ch22_02_co.csv (body)
    # "measured": "gemessen",  (common.py)
    # "calculated": "berechnet",  (common.py)
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s222-ip-month (7 characters): "Bis Oktober 2026 hatten Astronomen ..."
    "s222-ip-month": "Oktober",
    # s222-fig-alt (140 characters)
    # numbers: #0=7, #1=13, #2=12
    "s222-fig-alt": (
        "Zwei Strichspektren von Kohlenstoffmonoxid: äquidistante Linien, deren Besetzungen bei "
        "J = #0 und deren Katalogstärken bei J = #1 ← #2 am größten sind."),
    # s222-fig-long (647 characters)
    # numbers: #0=0, #1=3600, #2=30, #3=1, #4=1, #5=0, #6=115.27, #7=115.3, #8=298, #9=0,
    # #10=8.9, #11=7, #12=2800, #13=300, #14=13, #15=12, #16=1500
    "s222-fig-long": (
        "Zwei übereinander angeordnete Felder haben eine gemeinsame Frequenzachse von #0 bis "
        "#1 GHz, mit der Wellenzahl in reziproken Zentimetern am oberen Rand. Jedes zeigt #2 "
        "senkrechte Striche für die Linien J ← J − #3 von Kohlenstoffmonoxid, von J = #4 ← #5 bei "
        "#6 GHz an aufwärts, im Abstand von etwa #7 GHz. Feld a, bei #8 K: Die Strichhöhen sind die "
        "Besetzungen der unteren Niveaus relativ zu J = #9, aus den gemessenen Konstanten "
        "berechnet; sie steigen auf ein Maximum von #10 für die Linie aus J = #11 und fallen "
        "oberhalb von etwa #12 GHz auf nahezu null. Feld b, bei #13 K: die relativen "
        "Linienstärken des Katalogs, aus gemessenen Konstanten berechnet; sie erreichen ihr "
        "Maximum bei der Linie J = #14 ← #15 nahe #16 GHz und fallen langsamer ab."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
