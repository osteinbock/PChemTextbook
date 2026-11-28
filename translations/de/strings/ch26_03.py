"""German strings for Section 26.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch26/ch26_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch26_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch26_03_iodine.pdf, ch26_03_iodine.svg
    'line: computed from\npartition functions': 'Linie: berechnet aus\nZustandssummen',
    'circles: tabulated\n(JANAF)': 'Kreise: tabelliert\n(JANAF)',
    #   as received: "Inverse temperature, 1000 K/$T$"
    # "Inverse temperature, #0 K/$T$": "Inverse Temperatur, #0 K/$T$",  (common.py)
    # "Equilibrium constant, ln $K$": "Gleichgewichtskonstante, ln $K$",  (common.py)
    # ch26_03_iodine.pdf, ch26_03_iodine.svg, ch26_03_exchange.pdf, ch26_03_exchange.svg
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    # ch26_03_exchange.pdf, ch26_03_exchange.svg
    'ln $K$ (sum)': 'ln $K$ (Summe)',
    # "measured": "gemessen",  (common.py)
    'translation + rotation': 'Translation + Rotation',
    'vibration': 'Schwingung',
    'zero-point term': 'Nullpunktsterm',
    'Contribution to ln $K$': 'Beitrag zu ln $K$',
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "ln 4"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch26_03_exchange.csv, ch26_03_iodine.csv
    # "Temperature/K": "Temperatur/K",  (common.py)
    # ch26_03_exchange.csv
    'ln #0 (symmetry numbers)': 'ln #0 (Symmetriezahlen)',
    'translation and rotation mass terms': 'Massenterme von Translation und Rotation',
    'vibration term': 'Schwingungsterm',
    'zero-point term': 'Nullpunktsterm',
    'ln K (sum)': 'ln K (Summe)',
    'measured ln K (open square, mean of three)': 'gemessenes ln K (offenes Quadrat, Mittelwert aus drei)',
    'measured ln K, lowest of three': 'gemessenes ln K, kleinster von drei Werten',
    'measured ln K, highest of three': 'gemessenes ln K, größter von drei Werten',
    # ch26_03_iodine.csv
    'ln K, computed from partition functions': 'ln K, berechnet aus Zustandssummen',
    'ln K, tabulated (JANAF)': 'ln K, tabelliert (JANAF)',
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s263-f1-alt (148 characters)
    # numbers: #0=30
    # Graph of ln K for iodine dissociation against 1/T: a line computed from partition
    # functions runs through the tabulated points over #0 units of ln K.
    's263-f1-alt': 'Diagramm von ln K der Iod-Dissoziation gegen 1/T: Eine aus Zustandssummen berechnete Linie geht über #0 Einheiten von ln K durch die Tabellenwerte.',
    # s263-f1-long (692 characters)
    # numbers: #0=1000, #1=0.35, #2=2.05, #3=500, #4=700, #5=1000, #6=1500, #7=2500, #8=2,
    # #9=−26, #10=8, #11=5.6, #12=2500, #13=−24.1, #14=500, #15=1400, #16=1500, #17=200, #18=2,
    # #19=500, #20=15, #21=2500, #22=0
    # The horizontal axis is the inverse temperature, #0 kelvin divided by T, from #1 to #2; a
    # second scale along the top gives the temperature, #3, #4, #5, #6 and #7 kelvin. The
    # vertical axis is the natural logarithm of the equilibrium constant K of I2(g) to #8 I(g),
    # from #9 to #10. A solid line computed from partition functions falls from #11 at #12
    # kelvin (left) to #13 at #14 kelvin (right) and crosses zero between #15 and #16 kelvin,
    # nearly a straight line. Open circles, tabulated values every #17 kelvin, lie on the line
    # within the width of the markers; the line is #18 percent high at #19 kelvin and #20
    # percent high at #21 kelvin. A dotted horizontal line marks ln K = #22.
    's263-f1-long': 'Die waagerechte Achse ist die inverse Temperatur, #0 Kelvin geteilt durch T, von #1 bis #2; eine zweite Skala am oberen Rand gibt die Temperatur an, #3; #4; #5; #6 und #7 Kelvin. Die senkrechte Achse ist der natürliche Logarithmus der Gleichgewichtskonstante K von I2(g) zu #8 I(g), von #9 bis #10. Eine aus Zustandssummen berechnete durchgezogene Linie fällt von #11 bei #12 Kelvin (links) auf #13 bei #14 Kelvin (rechts) und geht zwischen #15 und #16 Kelvin durch null, nahezu eine Gerade. Offene Kreise, tabellierte Werte im Abstand von #17 Kelvin, liegen innerhalb der Symbolbreite auf der Linie; die Linie liegt bei #19 Kelvin um #18 Prozent und bei #21 Kelvin um #20 Prozent zu hoch. Eine gepunktete waagerechte Linie markiert ln K = #22.',
    # s263-f2-alt (128 characters)
    # numbers: #0=2, #1=4
    # Graph of the contributions to ln K of H2 + D2 to #0 HD against temperature: the zero-point
    # term fades and ln K rises toward ln #1.
    's263-f2-alt': 'Diagramm der Beiträge zu ln K von H2 + D2 zu #0 HD gegen die Temperatur: Der Nullpunktsterm klingt ab, und ln K steigt gegen ln #1.',
    # s263-f2-long (796 characters)
    # numbers: #0=150, #1=3000, #2=−0.6, #3=1.65, #4=4, #5=1.386, #6=0.105, #7=150, #8=0.060,
    # #9=298, #10=500, #11=−0.03, #12=3000, #13=−0.53, #14=150, #15=−0.26, #16=298, #17=−0.03,
    # #18=3000, #19=0.97, #20=150, #21=1.18, #22=298, #23=1.387, #24=3000, #25=4, #26=298.6
    # The horizontal axis is the temperature on a logarithmic scale from #0 to #1 kelvin; the
    # vertical axis is a contribution to ln K, from #2 to #3. A dotted horizontal line marks ln
    # #4 = #5, the symmetry-number value, and a thin solid line marks zero. The dashed
    # translation and rotation line falls from #6 at #7 kelvin to #8 at #9 kelvin and stays
    # there. The dash-dot vibration line lies on zero up to about #10 kelvin and falls to #11 at
    # #12 kelvin. The dotted zero-point line rises from #13 at #14 kelvin through #15 at #16
    # kelvin to #17 at #18 kelvin. The solid line, ln K, the sum of all four, rises from #19 at
    # #20 kelvin through #21 at #22 kelvin to #23 at #24 kelvin, just above ln #25. An open
    # square at #26 kelvin, the mean of three measurements, lies on it.
    's263-f2-long': 'Die waagerechte Achse ist die Temperatur auf einer logarithmischen Skala von #0 bis #1 Kelvin; die senkrechte Achse ist ein Beitrag zu ln K, von #2 bis #3. Eine gepunktete waagerechte Linie markiert ln #4 = #5, den Wert der Symmetriezahlen, und eine dünne durchgezogene Linie markiert null. Die gestrichelte Linie für Translation und Rotation fällt von #6 bei #7 Kelvin auf #8 bei #9 Kelvin und bleibt dort. Die strichpunktierte Linie der Schwingung liegt bis etwa #10 Kelvin auf null und fällt bis #12 Kelvin auf #11. Die gepunktete Linie des Nullpunktsterms steigt von #13 bei #14 Kelvin über #15 bei #16 Kelvin auf #17 bei #18 Kelvin. Die durchgezogene Linie, ln K, die Summe aller vier, steigt von #19 bei #20 Kelvin über #21 bei #22 Kelvin auf #23 bei #24 Kelvin, knapp über ln #25. Ein offenes Quadrat bei #26 Kelvin, der Mittelwert dreier Messungen, liegt auf ihr.',
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

