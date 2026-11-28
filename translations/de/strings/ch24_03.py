"""German strings for Section 24.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch24/ch24_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch24_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch24_03_fid.pdf, ch24_03_fid.svg
    "envelope, decay time #0 ms": "Einhüllende, Abklingzeit #0 ms",
    "Time after the pulse, $t$/ms": "Zeit nach dem Puls, $t$/ms",
    "Signal (arbitrary units)": "Signal\n(willkürliche Einheiten)",
    "water\n#0 ppm, #1 Hz": "Wasser\n#0 ppm, #1 Hz",
    "fat (CH$_2$)\n#0 ppm, #1 Hz": "Fett (CH$_2$)\n#0 ppm, #1 Hz",
    "Frequency in the rotating frame/Hz": "Frequenz im rotierenden Koordinatensystem/Hz",
    "Fourier transform (relative)": "Fourier-Transformierte (relativ)",
    # ch24_03_epr.pdf, ch24_03_epr.svg
    "intensity": ("Intensität", {"fontsize": 7}),
    "Field from the center of the pattern, ($B$ − $B_\\mathrm{c}$)/$a$":
        "Feld relativ zur Mitte des Musters, ($B$ − $B_\\mathrm{c}$)/$a$",
    "First derivative of absorption": "Erste Ableitung der Absorption",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "(a)", "(b)", "a"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch24_03_epr.csv
    "first derivative of absorption (relative)": "erste Ableitung der Absorption (relativ)",
    # ch24_03_fid.csv
    "panel": "Teilbild",
    "t/ms or ν/Hz": "t/ms oder ν/Hz",
    "signal or transform (relative)": "Signal oder Transformierte (relativ)",
    # ch24_03_fid.csv (body)
    "(b) transform": "(b) Transformierte",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s243-fig2-alt (116 characters)
    "s243-fig2-alt": (
        "Diagramm eines berechneten freien Induktionszerfalls von Wasser und Fett und seiner "
        "Fourier-Transformierten mit zwei getrennten Linien."
    ),
    # s243-fig2-long (751 characters)
    "s243-fig2-long": (
        "Zwei berechnete Teilbilder, bei #0 T in einem Koordinatensystem, das sich mit der Frequenz "
        "von δ = #1 dreht. Teilbild (a) zeigt das Signal gegen die Zeit nach dem Puls, von #2 bis "
        "#3 ms. Die durchgezogene Kurve schwingt schnell und unregelmäßig, weil sie die Summe "
        "zweier Kosinusfunktionen ist, mit #4 Hz für Wasser und #5 Hz für Fett, bei doppelt so "
        "viel Wasser wie Fett; eine gestrichelte Einhüllende zeigt, dass die Schwingung mit einer "
        "Abklingzeit von #6 ms exponentiell schrumpft und am rechten Rand fast verschwunden ist. "
        "Teilbild (b) zeigt die Fourier-Transformierte der gesamten Aufzeichnung von #7 ms gegen die "
        "Frequenz im rotierenden Koordinatensystem, von #8 bis #9 Hz. Sie ist flach bis auf zwei "
        "schmale Maxima: die Wasserlinie bei #10 Hz (#11 ppm) und die halb so hohe Fettlinie bei "
        "#12 Hz (#13 ppm). Jedes Maximum hat eine Halbwertsbreite von etwa #14 Hz."
    ),
    # s243-fig3-alt (125 characters)
    "s243-fig3-alt": (
        "Diagramm eines berechneten ESR-Spektrums des Methylradikals: vier Ableitungslinien im "
        "gleichen Abstand a, mit den Intensitäten #0:#1:#2:#3."
    ),
    # s243-fig3-long (726 characters)
    "s243-fig3-long": (
        "Berechnetes ESR-Spektrum in der ersten Ableitung. Die waagerechte Achse ist das Feld, "
        "gemessen von der Mitte des Musters aus in Einheiten der Hyperfeinkopplungskonstante a, "
        "von #0 bis #1; die senkrechte Achse ist die Ableitung der Absorption in relativen "
        "Einheiten. Vier Linien erscheinen bei #2; #3; #4 und #5, jede als Auf-und-ab-Ausschlag "
        "gezeichnet, der an der Lage der Linie durch null geht. Die beiden äußeren Ausschläge sind "
        "klein und die beiden inneren dreimal so groß, und Marken unter der Achse geben die "
        "Intensitäten #6, #7, #8 und #9 an. Diese Intensitäten sind die Flächen unter den "
        "Absorptionslinien; weil alle Linien dieselbe Breite haben, stehen die Ausschläge der "
        "Ableitung im selben Verhältnis. Pfeile über der Kurve zeigen, dass benachbarte Linien "
        "den Abstand a haben."
    ),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch24_03_frame": [
        ("{$\\symbfit{M}$ before\\\\the pulse}", "{$\\symbfit{M}$ vor\\\\dem Puls}"),
        ("{$\\symbfit{M}$ after a\\\\90° pulse}", "{$\\symbfit{M}$ nach einem\\\\90°-Puls}"),
        ("{$\\symbfit{B}_0$\\\\static\\\\field}", "{$\\symbfit{B}_0$\\\\statisches\\\\Feld}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
