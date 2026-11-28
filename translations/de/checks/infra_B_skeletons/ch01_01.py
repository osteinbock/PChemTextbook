"""German strings for Section 1.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch01/ch01_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch01_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch01_01_charles.pdf, ch01_01_charles.svg
    "Celsius temperature, $\\theta$/°C": TODO,
    # "Molar volume, $V_\\mathrm{m}$/(L mol$^{-1}$)": "Molares Volumen, $V_\\mathrm{m}$/(L mol$^{-1}$)",  (common.py)
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "2 bar", "4 bar", "6 bar", "−273.15 °C\n(0 K)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch01_01_charles.csv
    # "Temperature/K": "Temperatur/K",  (common.py)
    "Celsius temperature/°C": TODO,
    "Molar volume at #0 bar/(L mol−1)": TODO,
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s11-fig-alt (146 characters)
    # numbers: #0=2, #1=4, #2=6, #3=−273.15
    # Graph of the molar volume of nitrogen against Celsius temperature at #0, #1, and #2 bar:
    # three straight lines that reach zero volume near #3 °C.
    "s11-fig-alt": TODO,
    # s11-fig-long (654 characters)
    # numbers: #0=−300, #1=560, #2=0, #3=32, #4=−273.15, #5=0, #6=10, #7=−123, #8=427, #9=2,
    # #10=4, #11=6, #12=427, #13=29.1, #14=14.6, #15=9.72, #16=−272, #17=−270, #18=−269
    # The horizontal axis shows Celsius temperature from #0 to #1 °C, the vertical axis molar
    # volume from #2 to #3 L per mole. A dotted vertical line marks #4 °C, which is #5 K. Points
    # give the molar volume of nitrogen at #6 temperatures from #7 to #8 °C, at #9 bar (circles,
    # solid line), #10 bar (squares, dashed line), and #11 bar (triangles, dash-dot line). At
    # #12 °C the molar volumes are #13, #14, and #15 L per mole. The points at each pressure lie
    # on a straight line, and the higher the pressure, the less steep the line. Extended to zero
    # volume, the three lines meet the temperature axis at #16, #17, and #18 °C, all close to
    # the dotted line.
    "s11-fig-long": TODO,
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

