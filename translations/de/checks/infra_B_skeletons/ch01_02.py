"""German strings for Section 1.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch01/ch01_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch01_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch01_02_mb_speeds.pdf, ch01_02_mb_speeds.svg
    #   as received: "area 0.34"
    "area #0": TODO,
    "Speed, $v$/(m s$^{-1}$)": TODO,
    "Distribution, $f$/(10$^{-3}$ s m$^{-1}$)": TODO,
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "298 K", "1000 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch01_02_mb_speeds.csv
    "Speed/(m s−1)": TODO,
    "f at #0 K/(10−3 s m−1)": TODO,
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s12-fig-alt (140 characters)
    # numbers: #0=298, #1=1000, #2=1000, #3=0.010, #4=0.34
    # Graph of nitrogen speed distributions: heating from #0 to #1 K raises the fraction faster
    # than #2 meters per second from #3 to #4.
    "s12-fig-alt": TODO,
    # s12-fig-long (738 characters)
    # numbers: #0=0, #1=2000, #2=0, #3=2.2, #4=298, #5=1.97, #6=421, #7=2, #8=1100, #9=1000,
    # #10=1.08, #11=770, #12=2000, #13=0.023, #14=1000, #15=1000, #16=0.34, #17=298, #18=0.010,
    # #19=1000
    # The horizontal axis shows speed from #0 to #1 meters per second and the vertical axis the
    # distribution f from #2 to #3 thousandths of a second per meter. The solid curve for #4 K
    # rises from zero to a peak of #5 thousandths at #6 meters per second and falls below #7
    # percent of its peak by #8 meters per second. The dashed curve for #9 K is lower and
    # broader, with a peak of #10 thousandths at #11 meters per second; at #12 meters per second
    # it is still #13 thousandths. A dotted vertical line marks #14 meters per second. To its
    # right, the shaded area under the #15 K curve is #16 and the hatched area under the #17 K
    # curve is #18; each is the fraction of molecules faster than #19 meters per second at that
    # temperature.
    "s12-fig-long": TODO,
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch01_02_cylinder": [
        ("{length $v_\\mathrm{rel}\\,\\Delta t$}", TODO),
        ("{center outside:\\\\no collision}", TODO),
        ("{cross-section\\\\$\\sigma=\\pi d^{\\,2}$}", TODO),
        ("{center inside:\\\\collision}", TODO),
    ],
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

