"""German strings for Section 18.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch18/ch18_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch18_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch18_03_ie.pdf, ch18_03_ie.svg
    "3d metals": "3d-Metalle",
    "Atomic number, $Z$": "Ordnungszahl, $Z$",
    "First ionization energy/eV": "Erste Ionisierungsenergie/eV",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "He", "Ne", "Ar", "Kr", "Li", "Na", "K", "H", "B", "O", "Al", "S", "Ga"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch18_03_ie.csv
    "Atomic number Z": "Ordnungszahl Z",
    "Element": "Element",
    "First ionization energy (eV)": "Erste Ionisierungsenergie (eV)",
    "Ground configuration": "Grundkonfiguration",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s183-cr-par-stored (3 characters)
    "s183-cr-par-stored": "sechs",  # auto from "six": check the grammar in context
    # s183-cr-par-bu (4 characters)
    "s183-cr-par-bu": "vier",  # auto from "four": check the grammar in context
    # s183-period-1 (3 characters)
    "s183-period-1": "zwei",  # auto from "two": check the grammar in context
    # s183-period-2 (5 characters)
    "s183-period-2": "acht",  # auto from "eight": check the grammar in context
    # s183-period-3 (5 characters)
    "s183-period-3": "acht",  # auto from "eight": check the grammar in context
    # s183-fig-alt (149 characters)
    # numbers: #0=1, #1=36
    # Graph of the measured first ionization energy against atomic number from #0 to #1: a peak
    # at each noble gas and a sharp drop to the next alkali metal.
    "s183-fig-alt": "Gemessene erste Ionisierungsenergie gegen die Ordnungszahl von #0 bis #1: ein Maximum bei jedem Edelgas, ein steiler Abfall zum nächsten Alkalimetall.",
    # s183-fig-long (867 characters)
    # numbers: #0=1, #1=36, #2=0, #3=27, #4=24.587, #5=21.565, #6=15.760, #7=14.000, #8=5.392,
    # #9=5.139, #10=4.341, #11=8.298, #12=9.323, #13=13.618, #14=14.534, #15=5.999, #16=9.394,
    # #17=6.561
    # The horizontal axis shows the atomic number from #0 (hydrogen) to #1 (krypton), with ticks
    # at the noble gases; the vertical axis shows the first ionization energy from #2 to #3 eV,
    # measured except for hydrogen's calculated value. The joined points form four sawteeth. The
    # noble gases, filled squares, are the peaks: helium #4 eV, neon #5 eV, argon #6 eV and
    # krypton #7 eV. Each of the first three drops to an alkali metal, an open triangle: lithium
    # #8 eV, sodium #9 eV and potassium #10 eV, the lowest value. Labeled dips interrupt the
    # rise: boron (#11 eV) below beryllium (#12 eV), oxygen (#13 eV) below nitrogen (#14 eV),
    # aluminum and sulfur in the next period, and gallium (#15 eV) below zinc (#16 eV). From
    # scandium to zinc, the stretch bracketed as the 3d metals, the values climb slowly, from
    # #17 eV, with small steps down.
    "s183-fig-long": "Die waagerechte Achse zeigt die Ordnungszahl von #0 (Wasserstoff) bis #1 (Krypton), mit Teilstrichen bei den Edelgasen; die senkrechte Achse zeigt die erste Ionisierungsenergie von #2 bis #3 eV; alle Werte sind gemessen, mit Ausnahme des berechneten Werts für Wasserstoff. Die verbundenen Punkte bilden vier Sägezähne. Die Edelgase, gefüllte Quadrate, sind die Maxima: Helium #4 eV, Neon #5 eV, Argon #6 eV und Krypton #7 eV. Jedes der ersten drei fällt zu einem Alkalimetall ab, einem offenen Dreieck: Lithium #8 eV, Natrium #9 eV und Kalium #10 eV, der tiefste Wert. Beschriftete Einbrüche unterbrechen den Anstieg: Bor (#11 eV) unter Beryllium (#12 eV), Sauerstoff (#13 eV) unter Stickstoff (#14 eV), Aluminium und Schwefel in der nächsten Periode und Gallium (#15 eV) unter Zink (#16 eV). Von Scandium bis Zink, dem als 3d-Metalle markierten Abschnitt, steigen die Werte langsam, von #17 eV an, mit kleinen Stufen nach unten.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

