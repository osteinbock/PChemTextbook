"""German strings for Section 7.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch07/ch07_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch07_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch07_01_vpartial.pdf, ch07_01_vpartial.svg
    "pure ethanol": 'reines Ethanol',
    "minimum": 'Minimum',
    "Ethanol, $V_\\mathrm{B}$/(cm$^3$ mol$^{-1}$)": 'Ethanol, $V_\\mathrm{B}$/(cm$^3$ mol$^{-1}$)',
    "pure water": 'reines Wasser',
    "maximum": 'Maximum',
    "Water, $V_\\mathrm{A}$/(cm$^3$ mol$^{-1}$)": 'Wasser, $V_\\mathrm{A}$/(cm$^3$ mol$^{-1}$)',
    "Mole fraction of ethanol, $x_\\mathrm{B}$": 'Stoffmengenanteil des Ethanols, $x_\\mathrm{B}$',
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch07_01_vpartial.csv
    "Mole fraction of ethanol, xB": 'Stoffmengenanteil des Ethanols, xB',
    "Ethanol, VB/(cm3 mol-1)": 'Ethanol, VB/(cm3 mol-1)',
    "Water, VA/(cm3 mol-1)": 'Wasser, VA/(cm3 mol-1)',
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s71-fig-alt (138 characters)
    # Two-panel graph against the mole fraction of ethanol: where ethanol's partial molar volume
    # falls to a minimum, water's rises to a maximum.
    "s71-fig-alt": 'Zwei Diagramme gegen den Stoffmengenanteil des Ethanols: Wo das partielle molare Volumen des Ethanols ein Minimum hat, hat das des Wassers ein Maximum.',
    # s71-fig-long (874 characters)
    # numbers: #0=0, #1=1, #2=25, #3=55.1, #4=53.1, #5=0.06, #6=58.69, #7=1, #8=18.07, #9=18.11,
    # #10=13.8
    # Both panels share a horizontal axis, the mole fraction of ethanol from #0 to #1, at #2 °C.
    # Panel (a), solid line: the partial molar volume of ethanol starts at #3 cm³ mol⁻¹ in very
    # dilute solution, falls to a minimum of #4 cm³ mol⁻¹ at a mole fraction of #5, then rises
    # steadily and meets a dotted line at #6 cm³ mol⁻¹, the molar volume of pure ethanol, at
    # mole fraction #7. Panel (b), dashed line: the partial molar volume of water starts at #8
    # cm³ mol⁻¹, the molar volume of pure water marked by a dotted line, rises slightly to a
    # maximum of #9 cm³ mol⁻¹ at the same mole fraction where ethanol's has its minimum, then
    # falls, steeply at first, then more gently through a shoulder in the middle of the range,
    # and most steeply near pure ethanol, reaching #10 cm³ mol⁻¹ in nearly pure ethanol. Both
    # lines are computed from a formula fitted to measured densities.
    "s71-fig-long": 'Beide Felder haben dieselbe waagerechte Achse, den Stoffmengenanteil des Ethanols von #0 bis #1, bei #2 °C. Feld (a), durchgezogene Linie: Das partielle molare Volumen des Ethanols beginnt in sehr verdünnter Lösung bei #3 cm³ mol⁻¹, fällt bei einem Stoffmengenanteil von #5 auf ein Minimum von #4 cm³ mol⁻¹, steigt dann gleichmäßig an und trifft beim Stoffmengenanteil #7 eine gepunktete Linie bei #6 cm³ mol⁻¹, das molare Volumen von reinem Ethanol. Feld (b), gestrichelte Linie: Das partielle molare Volumen des Wassers beginnt bei #8 cm³ mol⁻¹, dem molaren Volumen von reinem Wasser, das eine gepunktete Linie markiert, steigt leicht auf ein Maximum von #9 cm³ mol⁻¹ beim selben Stoffmengenanteil, bei dem das des Ethanols sein Minimum hat, und fällt dann, zuerst steil, dann flacher über eine Schulter in der Mitte des Bereichs und am steilsten nahe reinem Ethanol, wo es in nahezu reinem Ethanol #10 cm³ mol⁻¹ erreicht. Beide Linien sind aus einer an gemessene Dichten angepassten Formel berechnet.',
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

