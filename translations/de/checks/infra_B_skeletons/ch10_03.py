"""German strings for Section 10.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch10/ch10_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch10_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_03_relax.pdf, ch10_03_relax.svg
    "from pure α": TODO,
    "from pure β": TODO,
    "equilibrium": TODO,
    # ch10_03_relax.pdf, ch10_03_relax.svg, ch10_03_chain.pdf, ch10_03_chain.svg
    # "Time, $t$/h": "Zeit, $t$/h",  (common.py)
    # ch10_03_relax.pdf, ch10_03_relax.svg
    "Fraction in the β form": TODO,
    # ch10_03_chain.pdf, ch10_03_chain.svg
    "Fraction of initial $^{99}$Mo": TODO,
    #   as received: "Euler, Δ$t$ = 4 h (circles)"
    "Euler, Δ$t$ = #0 h (circles)": TODO,
    #   as received: "Euler, Δ$t$ = 2 h (squares)"
    "Euler, Δ$t$ = #0 h (squares)": TODO,
    "exact": TODO,
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$t = \\tau$", "$^{99}$Mo", "$^{99\\mathrm{m}}$Tc", "$^{99}$Tc", "$t_\\mathrm{max}$", "(a)",
#   "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch10_03_chain.csv, ch10_03_relax.csv
    # "Time/h": "Zeit/h",  (common.py)
    # ch10_03_chain.csv
    "99Mo (exact)": TODO,
    "99mTc (exact)": TODO,
    "99Tc (exact)": TODO,
    "99mTc, Euler step #0 h": TODO,
    # ch10_03_relax.csv
    "Fraction beta, from pure alpha": TODO,
    "Fraction beta, from pure beta": TODO,
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s103-fig1-alt (151 characters)
    # Graph of the fraction of lactose in the β form against time: curves started from pure α
    # and from pure β both close in on the same equilibrium fraction.
    "s103-fig1-alt": TODO,
    # s103-fig1-long (606 characters)
    # numbers: #0=0, #1=5, #2=0, #3=1, #4=25, #5=0.615, #6=0.895, #7=0, #8=0.39, #9=0.608,
    # #10=4, #11=1, #12=0.76, #13=0.619, #14=4
    # The horizontal axis shows time from #0 to #1 hours, the vertical axis the fraction of the
    # dissolved lactose in the β form from #2 to #3, at #4 °C. A thin dotted horizontal line
    # marks the equilibrium fraction, #5, and a thin dotted vertical line the relaxation time,
    # #6 hours. The solid curve, started from pure α-lactose, rises from #7, reaches #8 at the
    # relaxation time and #9 after #10 hours. The dashed curve, started from pure β-lactose,
    # falls from #11, reaches #12 at the relaxation time and #13 after #14 hours. Both curves
    # close the remaining gap to equilibrium by the same factor in equal times.
    "s103-fig1-long": TODO,
    # s103-fig2-alt (145 characters)
    # Two graphs: technetium-99m rises, peaks after about a day and follows its parent; Euler
    # steps track the exact curve, closer for the smaller step.
    "s103-fig2-alt": TODO,
    # s103-fig2-long (860 characters)
    # numbers: #0=0, #1=72, #2=0.01, #3=1.5, #4=1, #5=0.47, #6=0.072, #7=22.8, #8=0.047, #9=72,
    # #10=0.48, #11=0, #12=48, #13=0, #14=0.085, #15=4, #16=2, #17=24, #18=0.0716, #19=0.0750,
    # #20=0.0734, #21=44, #22=4
    # Panel (a) shows fractions of the initial molybdenum-99 against time from #0 to #1 hours on
    # a logarithmic vertical axis from #2 to #3. The solid line for molybdenum-99 falls from #4
    # to #5. The dashed line for technetium-99m rises from zero, peaks at #6 at #7 hours (dotted
    # vertical line) and then falls parallel to the molybdenum line, to #8 at #9 hours. The
    # dash-dot line for technetium-99 rises to #10. Panel (b) shows technetium-99m alone from
    # #11 to #12 hours on a linear axis from #13 to #14: the exact curve as a solid line, Euler
    # values with a #15-hour step as open circles and with a #16-hour step as filled squares.
    # The points lie above the curve while technetium-99m builds up; at #17 hours the exact
    # value is #18, the Euler values #19 and #20. Past the peak they close in, and from #21
    # hours on the #22-hour points lie just below the curve.
    "s103-fig2-long": TODO,
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

