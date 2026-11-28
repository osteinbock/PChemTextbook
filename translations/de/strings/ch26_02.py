"""German strings for Section 26.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch26/ch26_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch26_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch26_02_routes.pdf, ch26_02_routes.svg
    'count ': 'Abzählung ',
    'Carbon monoxide': 'Kohlenstoffmonoxid',
    'Ice': 'Eis',
    'Excess entropy, Δ': 'Entropieüberschuss, Δ',
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "R", " ln 2", " ln(3/2)", "S", "/(J K⁻¹ mol⁻¹)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch26_02_routes.csv
    'Crystal': 'Kristall',
    'Measured excess/(J K⁻¹ mol⁻¹)': 'Gemessener Überschuss/(J K⁻¹ mol⁻¹)',
    'Uncertainty/(J K⁻¹ mol⁻¹)': 'Unsicherheit/(J K⁻¹ mol⁻¹)',
    'Count': 'Abzählung',
    'Count value/(J K⁻¹ mol⁻¹)': 'Wert der Abzählung/(J K⁻¹ mol⁻¹)',
    # ch26_02_routes.csv (body)
    'carbon monoxide': 'Kohlenstoffmonoxid',
    'not available': 'nicht angegeben',
    'ice': 'Eis',
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s262-c1-ice-pauling-in (3 characters)
    "s262-c1-ice-pauling-in": "ja",  # auto from "yes": check the grammar in context
    # s262-fig-alt (135 characters)
    # numbers: #0=3, #1=2, #2=2
    # Bar chart: the measured excess of statistical over calorimetric entropy is close to R
    # ln(#0/#1) for ice and somewhat below R ln #2 for CO.
    's262-fig-alt': 'Balkendiagramm: Der gemessene Überschuss der statistischen über die kalorimetrische Entropie liegt bei Eis nahe R ln(#0/#1), bei CO etwas unter R ln #2.',
    # s262-fig-long (474 characters)
    # numbers: #0=0, #1=7, #2=4.6, #3=2, #4=5.763, #5=3.4, #6=0.2, #7=3, #8=2, #9=3.37
    # Two bars on a vertical axis of entropy difference, statistical minus calorimetric, from #0
    # to #1 joules per kelvin per mole. The first bar, carbon monoxide, reaches #2; a dashed
    # line above it marks the count for fully random orientations, R ln #3 = #4. The second bar,
    # ice, reaches #5 with an error bar of plus or minus #6; the dashed line for Pauling's
    # count, R ln(#7/#8) = #9, lies inside the error bar. The bars are measured differences; the
    # lines are computed counts.
    's262-fig-long': 'Zwei Balken auf einer senkrechten Achse der Entropiedifferenz, statistisch minus kalorimetrisch, von #0 bis #1 Joule pro Kelvin und Mol. Der erste Balken, Kohlenstoffmonoxid, reicht bis #2; eine gestrichelte Linie darüber markiert die Abzählung für völlig zufällige Orientierungen, R ln #3 = #4. Der zweite Balken, Eis, reicht bis #5, mit einem Fehlerbalken von plus oder minus #6; die gestrichelte Linie für Paulings Abzählung, R ln(#7/#8) = #9, liegt innerhalb des Fehlerbalkens. Die Balken sind gemessene Differenzen, die Linien berechnete Abzählungen.',
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

