"""German strings for Section 10.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch10/ch10_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch10_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_02_first.pdf, ch10_02_first.svg
    "one half-life": TODO,
    "two": TODO,
    "three": TODO,
    "Fraction remaining": TODO,
    #   as received: "next dose, 8 h"
    "next dose, #0 h": TODO,
    # "Time, $t$/h": "Zeit, $t$/h",  (common.py)
    "Fraction remaining\n(logarithmic axis)": TODO,
    # ch10_02_orders.pdf, ch10_02_orders.svg
    "Ozone,\n[O$_3$]/(nmol L$^{-1}$)": TODO,
    # "Time, $t$/s": "Zeit, $t$/s",  (common.py)
    "Logarithm,\nln([O$_3$]/(nmol L$^{-1}$))": TODO,
    "Reciprocal,\n(nmol L$^{-1}$)/[O$_3$]": TODO,
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "(a)", "(b)", "(c)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch10_02_first.csv
    # "Time/h": "Zeit/h",  (common.py)
    "Fraction of the dose remaining": TODO,
    "log10 of the fraction remaining": TODO,
    # ch10_02_orders.csv
    # "Time/s": "Zeit/s",  (common.py)
    "[O3]/(nmol L-1)": TODO,
    "ln([O3]/(nmol L-1))": TODO,
    "#0/[O3] in L nmol-1": TODO,
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s102-f1-alt (149 characters)
    # Two graphs of the fraction of an amoxicillin dose remaining against time: an exponential
    # curve on linear axes, a straight line on a logarithmic axis.
    "s102-f1-alt": TODO,
    # s102-f1-long (666 characters)
    # numbers: #0=0, #1=8, #2=0, #3=1, #4=1, #5=1.02, #6=2.04, #7=3.06, #8=0.5, #9=0.25,
    # #10=0.125, #11=0.001, #12=1, #13=1, #14=0.00439, #15=8, #16=3.40
    # Two panels share the horizontal axis, time from #0 to #1 hours; the model treats the dose
    # as absorbed at once, at time zero. Panel a: the vertical axis is the fraction of the dose
    # remaining, from #2 to #3, on a linear scale. The curve starts at #4 and falls ever more
    # slowly toward zero. Dotted lines mark the end of the first three half-lives, at #5, #6,
    # and #7 hours, where the fraction is #8, #9, and #10. Panel b: the vertical axis is
    # logarithmic, from #11 to #12, with one tick per factor of ten. The same decay is a
    # straight line falling from #13 at time zero to #14 at #15 hours, the time of the next
    # dose; every factor of ten takes the same #16 hours.
    "s102-f1-long": TODO,
    # s102-f2-alt (148 characters)
    # Three graphs of one computed ozone decay: concentration and its logarithm curve against
    # time, while the reciprocal concentration is a straight line.
    "s102-f2-alt": TODO,
    # s102-f2-long (613 characters)
    # numbers: #0=0, #1=300, #2=30, #3=1.61, #4=0.26, #5=0.48, #6=−1.35, #7=0.62, #8=3.87
    # Three panels, a and b side by side above c, each with time from #0 to #1 seconds on the
    # horizontal axis and points every #2 seconds. Each panel also has a dashed straight line
    # from the first point to the last. Panel a: ozone concentration in nanomoles per liter
    # falls from #3 to #4; the points sag well below the dashed line in the middle. Panel b: the
    # natural logarithm of the concentration falls from #5 to #6; the points still sag below the
    # line. Panel c: the reciprocal concentration, in liters per nanomole, rises from #7 to #8,
    # and every point lies on the dashed line, as second order requires.
    "s102-f2-long": TODO,
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

