"""German strings for Section 18.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch18/ch18_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch18_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch18_01_energy.pdf, ch18_01_energy.svg
    #   as received: "best Gaussian\n−0.4244 at 0.2829"
    "best Gaussian\n#0 at #1": "beste Gauß-Funktion\n#0 bei #1",
    #   as received: "exact ground state, −0.5"
    "exact ground state, #0": "exakter Grundzustand, #0",
    "Gaussian trial function": "Gauß-Testfunktion",
    "Exponent of the Gaussian, $\\alpha a_0^2$": "Exponent der Gauß-Funktion, $\\alpha a_0^2$",
    "Energy, $E$/$E_\\mathrm{h}$": "Energie, $E$/$E_\\mathrm{h}$",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch18_01_energy.csv
    "Exponent, α a₀²": "Exponent, α a₀²",
    "Energy of the Gaussian, E/Eₕ": "Energie der Gauß-Funktion, E/Eₕ",
    "Exact ground state, E/Eₕ": "Exakter Grundzustand, E/Eₕ",
    "Marker": "Markierung",
    # ch18_01_energy.csv (body)
    "open circle, minimum": "offener Kreis, Minimum",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s181-fig-alt (133 characters)
    # Graph of the energy of a Gaussian trial function for hydrogen against its exponent: the
    # curve's minimum stays above the exact energy.
    "s181-fig-alt": "Energie einer Gauß-Testfunktion für Wasserstoff gegen ihren Exponenten: Das Minimum der Kurve bleibt über der exakten Energie.",
    # s181-fig-long (541 characters)
    # numbers: #0=0, #1=1.5, #2=−0.6, #3=0.35, #4=0, #5=0, #6=−0.4244, #7=0.2829, #8=0.30,
    # #9=1.5, #10=−0.5, #11=0.0756, #12=15.1
    # A curve on an exponent axis, α a₀², from #0 to #1 and an energy axis, E/Eₕ, from #2 to #3.
    # The solid curve, the energy of the Gaussian trial function, starts at #4 for an exponent
    # of #5, falls steeply to a minimum of #6 at #7, marked by an open circle, and then rises
    # nearly in a straight line to #8 at #9. A dashed horizontal line at #10 marks the exact
    # ground-state energy of hydrogen with a fixed nucleus. The curve never reaches the dashed
    # line; at its minimum it lies #11 Eₕ above it, #12 percent of the exact energy.
    "s181-fig-long": "Eine Kurve über einer Exponentenachse, α a₀², von #0 bis #1, und einer Energieachse, E/Eₕ, von #2 bis #3. Die durchgezogene Kurve, die Energie der Gauß-Testfunktion, beginnt bei #4 für den Exponenten #5, fällt steil zu einem Minimum von #6 bei #7, markiert durch einen offenen Kreis, und steigt dann fast geradlinig auf #8 bei #9. Eine gestrichelte waagerechte Linie bei #10 markiert die exakte Grundzustandsenergie von Wasserstoff mit festgehaltenem Kern. Die Kurve erreicht die gestrichelte Linie nie; in ihrem Minimum liegt sie #11 Eₕ darüber, #12 Prozent der exakten Energie.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

