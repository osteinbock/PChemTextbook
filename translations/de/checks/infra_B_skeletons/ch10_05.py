"""German strings for Section 10.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch10/ch10_05.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch10_05
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_05_falloff.pdf, ch10_05_falloff.svg
    "high-pressure\nlimit, $k_∞$": TODO,
    #   as received: "low-pressure limit, $k_0$\n(slope 1)"
    "low-pressure limit, $k_0$\n(slope #0)": TODO,
    "Lindemann": TODO,
    "evaluated": TODO,
    "Pressure of N$_2$, $p$/bar": TODO,
    "Rate constant, $k$/s$^{-1}$": TODO,
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "1 bar"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch10_05_falloff.csv
    "Pressure of N2/bar": TODO,
    "Evaluated rate constant/s-1": TODO,
    "Lindemann rate constant/s-1": TODO,
    "Low-pressure limit k0/s-1": TODO,
    "High-pressure limit/s-1": TODO,
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s105-fig-alt (157 characters)
    # Log-log graph of the N2O5 dissociation rate constant against N2 pressure: it levels off at
    # high pressure and falls in proportion to pressure at low pressure.
    "s105-fig-alt": TODO,
    # s105-fig-long (888 characters)
    # numbers: #0=0.0001, #1=100, #2=298, #3=0.0001, #4=1, #5=6.90, #6=1, #7=2.3, #8=0.0001,
    # #9=0.001, #10=1, #11=4.45, #12=1, #13=6.1, #14=100, #15=0.023, #16=6.75, #17=1
    # Both axes are logarithmic. The horizontal axis is the pressure of nitrogen from #0 to #1
    # bar, and the vertical axis the first-order rate constant of N2O5 dissociating into NO2 and
    # NO3 at #2 kelvin, from #3 to #4 per second. Dotted lines mark the high-pressure limit, #5
    # × 10⁻² per second, and the low-pressure limit, a line of slope #6 that is proportional to
    # pressure; each is drawn where it stands apart from the curves. The solid evaluated curve
    # rises from #7 × 10⁻⁴ per second at #8 bar, bends over between about #9 and #10 bar, and
    # reaches #11 × 10⁻² per second at #12 bar, marked by a dashed vertical line, and #13 × 10⁻²
    # per second at #14 bar. The dashed Lindemann curve follows the two limits more closely,
    # turns over in a narrower range around #15 bar, where the two limits are equal, and lies
    # above the evaluated curve there, at #16 × 10⁻² per second at #17 bar.
    "s105-fig-long": TODO,
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

