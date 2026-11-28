"""German strings for Section 7.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch07/ch07_05.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch07_05
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch07_05_ethw.pdf, ch07_05_ethw.svg
    "ideal solution (Raoult's law)": 'ideale Lösung (Raoultsches Gesetz)',
    # "ethanol": "Ethanol",  (common.py)
    "water": 'Wasser',
    "Mole fraction of ethanol in the liquid, $x_\\mathrm{ethanol}$": 'Stoffmengenanteil des Ethanols, $x_\\mathrm{Ethanol}$',
    "Activity coefficient": 'Aktivitätskoeffizient',
    # ch07_05_dh.pdf, ch07_05_dh.svg
    #   as received: "limiting law, $|z_+z_-|=1$"
    "limiting law, $|z_+z_-|=#0$": 'Grenzgesetz, $|z_+z_-|=#0$',
    #   as received: "Square root of ionic strength, $(I/b°)^{1/2}$"
    "Square root of ionic strength, $(I/b°)^{1/#0}$": 'Quadratwurzel der Ionenstärke, $(I/b°)^{1/#0}$',
    "Log of mean activity coefficient, $\\log_{10}\\,\\gamma_\\pm$": 'Logarithmus des mittleren\nAktivitätskoeffizienten, $\\log_{10}\\,\\gamma_\\pm$',
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "NaCl", "CaCl$_2$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch07_05_dh.csv
    "Salt": 'Salz',
    "Molality/(mol kg⁻¹)": 'Molalität/(mol kg⁻¹)',
    "Square root of I/b°": 'Quadratwurzel von I/b°',
    "Mean activity coefficient, measured": 'Mittlerer Aktivitätskoeffizient, gemessen',
    "log10 of mean activity coefficient, measured": 'log10 des mittleren Aktivitätskoeffizienten, gemessen',
    "log10 of mean activity coefficient, limiting law": 'log10 des mittleren Aktivitätskoeffizienten, Grenzgesetz',
    # ch07_05_ethw.csv
    "Mole fraction of ethanol, liquid": 'Stoffmengenanteil des Ethanols, Flüssigkeit',
    "Boiling point/K": 'Siedepunkt/K',
    "Mole fraction of ethanol, vapor": 'Stoffmengenanteil des Ethanols, Dampf',
    "Ethanol, activity coefficient": 'Ethanol, Aktivitätskoeffizient',
    "Water, activity coefficient": 'Wasser, Aktivitätskoeffizient',
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s75-ew-alt (140 characters)
    # numbers: #0=1, #1=1
    # Graph of activity coefficients against the mole fraction of ethanol: both lie above #0 and
    # each falls to #1 as its own component becomes pure.
    "s75-ew-alt": 'Diagramm der Aktivitätskoeffizienten gegen den Stoffmengenanteil des Ethanols: beide über #0, jeder fällt auf #1, wenn seine Komponente rein wird.',
    # s75-ew-long (558 characters)
    # numbers: #0=0, #1=1, #2=0.6, #3=5.6, #4=1, #5=5, #6=0.018, #7=1.26, #8=0.488, #9=1, #10=1,
    # #11=1.46, #12=0.488, #13=2.55, #14=0.972, #15=1
    # The horizontal axis shows the mole fraction of ethanol in the liquid from #0 to #1, the
    # vertical axis the activity coefficient from #2 to #3. A dotted horizontal line at #4 marks
    # the ideal solution. The ethanol coefficient (circles, solid line) is about #5 in the most
    # dilute mixture, x = #6, falls steeply to #7 at x = #8, and reaches #9 as the liquid
    # approaches pure ethanol. The water coefficient (squares, dashed line) is #10 at the
    # water-rich end, rises slowly to #11 at x = #12 and to #13 at x = #14. Both curves stay at
    # or above #15 everywhere.
    "s75-ew-long": 'Die waagerechte Achse zeigt den Stoffmengenanteil des Ethanols in der Flüssigkeit von #0 bis #1, die senkrechte Achse den Aktivitätskoeffizienten von #2 bis #3. Eine gepunktete waagerechte Linie bei #4 markiert die ideale Lösung. Der Koeffizient des Ethanols (Kreise, durchgezogene Linie) beträgt in der verdünntesten Mischung, x = #6, etwa #5, fällt steil auf #7 bei x = #8 und erreicht #9, wenn sich die Flüssigkeit reinem Ethanol nähert. Der Koeffizient des Wassers (Quadrate, gestrichelte Linie) beträgt am wasserreichen Ende #10, steigt langsam auf #11 bei x = #12 und auf #13 bei x = #14. Beide Kurven liegen überall bei oder über #15.',
    # s75-fig-alt (150 characters)
    # Graph of log mean activity coefficient against square root of ionic strength: NaCl and
    # CaCl2 meet their limiting-law lines near zero, then bend above.
    "s75-fig-alt": 'Diagramm von log γ± gegen die Wurzel der Ionenstärke: NaCl und CaCl2 folgen nahe null ihren Grenzgesetz-Geraden und weichen dann nach oben von ihnen ab.',
    # s75-fig-long (841 characters)
    # numbers: #0=0, #1=0.6, #2=−0.42, #3=0.02, #4=1, #5=1, #6=−0.510, #7=0.3, #8=−0.149,
    # #9=−0.279, #10=0.05, #11=0.15, #12=−0.239, #13=−0.395, #14=0.41, #15=0.1, #16=0.3,
    # #17=−0.286
    # The horizontal axis shows the square root of I/b° from #0 to #1, the vertical axis log10
    # of the mean activity coefficient from #2 to #3. A dotted line marks zero. Two straight
    # lines start at the origin: the limiting law for a #4:#5 salt (solid), slope #6, and for
    # CaCl2 (dashed), twice as steep. Measured NaCl values (circles) lie on the solid line at
    # the smallest ionic strengths and curve above it as the ionic strength grows; at #7 mol/kg
    # they reach #8 against #9 on the line. Measured CaCl2 values (squares) start on the dashed
    # line, fall faster than NaCl, and bend above their line; at #10 mol/kg of CaCl2 (ionic
    # strength #11 mol/kg) they reach #12 against #13 on the line, which leaves the bottom of
    # the plot near a square root of #14. The last squares, at #15 mol/kg (ionic strength #16
    # mol/kg), reach #17.
    "s75-fig-long": 'Die waagerechte Achse zeigt die Quadratwurzel von I/b° von #0 bis #1, die senkrechte Achse den dekadischen Logarithmus des mittleren Aktivitätskoeffizienten von #2 bis #3. Eine gepunktete Linie markiert null. Zwei Geraden beginnen im Ursprung: das Grenzgesetz für ein #4:#5-Salz (durchgezogen), Steigung #6, und für CaCl2 (gestrichelt), doppelt so steil. Gemessene Werte für NaCl (Kreise) liegen bei den kleinsten Ionenstärken auf der durchgezogenen Geraden und weichen mit wachsender Ionenstärke nach oben von ihr ab; bei #7 mol/kg erreichen sie #8, gegenüber #9 auf der Geraden. Gemessene Werte für CaCl2 (Quadrate) beginnen auf der gestrichelten Geraden, fallen schneller als die für NaCl und weichen nach oben von ihrer Geraden ab; bei #10 mol/kg CaCl2 (Ionenstärke #11 mol/kg) erreichen sie #12, gegenüber #13 auf der Geraden, die das Diagramm nahe einer Quadratwurzel von #14 nach unten verlässt. Die letzten Quadrate, bei #15 mol/kg (Ionenstärke #16 mol/kg), erreichen #17.',
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

