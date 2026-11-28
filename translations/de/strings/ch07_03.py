"""German strings for Section 7.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch07/ch07_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch07_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch07_03_freezing.pdf, ch07_03_freezing.svg
    "sucrose": 'Saccharose',
    "glucose": 'Glucose',
    "Molality of solute, $b_\\mathrm{B}$/(mol kg$^{-1}$)": 'Molalität des gelösten Stoffs, $b_\\mathrm{B}$/(mol kg$^{-1}$)',
    "Freezing-point depression, $\\Delta T$/K": 'Gefrierpunktserniedrigung, $\\Delta T$/K',
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "NaCl", "$2K_\\mathrm{f}b$", "$K_\\mathrm{f}b$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch07_03_freezing.csv
    "Molality/(mol kg-1)": 'Molalität/(mol kg-1)',
    "Glucose, depression/K": 'Glucose, Erniedrigung/K',
    "Sucrose, depression/K": 'Saccharose, Erniedrigung/K',
    "NaCl, depression/K": 'NaCl, Erniedrigung/K',
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s73-fig-alt (144 characters)
    # Graph of freezing-point depression against molality: glucose and sucrose follow one line
    # at low molality, sodium chloride nearly twice as steep.
    "s73-fig-alt": 'Diagramm der Gefrierpunktserniedrigung gegen die Molalität: Glucose und Saccharose folgen anfangs einer Geraden, Natriumchlorid fast doppelt so steil.',
    # s73-fig-long (880 characters)
    # numbers: #0=0, #1=2, #2=0, #3=8, #4=1.86, #5=0.564, #6=0.578, #7=0.3, #8=2, #9=3.99,
    # #10=4.57, #11=3.72, #12=25, #13=1.02, #14=0.3, #15=7.13, #16=2, #17=7.44
    # The horizontal axis shows the molality of the solute from #0 to #1 moles per kilogram of
    # water, the vertical axis the freezing-point depression from #2 to #3 K. Two dotted
    # straight lines from the origin are the dilute-solution results for one particle per
    # formula unit, slope #4 kelvin kilograms per mole, and for two particles, twice as steep.
    # The dash-dot curve for glucose and the dashed curve for sucrose lie on the lower line at
    # low molality, #5 and #6 K at #7 moles per kilogram, and both bend above it as the molality
    # grows, sucrose more strongly: at #8 moles per kilogram they reach #9 and #10 K against #11
    # K on the line. The solid curve for sodium chloride, estimated from measurements on its
    # solutions at #12 °C, runs a little below the upper line at every molality,#13 K at #14
    # moles per kilogram and #15 K at #16 moles per kilogram, against #17 K on the line.
    "s73-fig-long": 'Die waagerechte Achse zeigt die Molalität des gelösten Stoffs von #0 bis #1 Mol pro Kilogramm Wasser, die senkrechte Achse die Gefrierpunktserniedrigung von #2 bis #3 K. Zwei gepunktete Geraden vom Ursprung aus sind die Ergebnisse für verdünnte Lösungen bei einem Teilchen pro Formeleinheit, Steigung #4 Kelvin mal Kilogramm pro Mol, und bei zwei Teilchen, doppelt so steil. Die strichpunktierte Kurve für Glucose und die gestrichelte für Saccharose liegen bei kleiner Molalität auf der unteren Geraden, mit #5 und #6 K bei #7 Mol pro Kilogramm, und weichen mit wachsender Molalität beide nach oben von ihr ab, Saccharose stärker: Bei #8 Mol pro Kilogramm erreichen sie #9 und #10 K, gegenüber #11 K auf der Geraden. Die durchgezogene Kurve für Natriumchlorid, abgeschätzt aus Messungen an seinen Lösungen bei #12 °C, verläuft bei jeder Molalität etwas unter der oberen Geraden: #13 K bei #14 Mol pro Kilogramm und #15 K bei #16 Mol pro Kilogramm, gegenüber #17 K auf der Geraden.',
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

