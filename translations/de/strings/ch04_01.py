"""German strings for Section 4.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch04/ch04_01.py; filled by the Chapter 4 translator (2026-11-22).
W_even becomes W_max (OS item 34, lang_flags L25), as in the caption of fig-ch04-spo-narrow.
Check: python -I translations/de/compute/run_de.py ch04_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch04_01_microstates.pdf, ch04_01_microstates.svg
    "Fraction in the left half, $N_\\mathrm{L}/N$": "Anteil in der linken Hälfte, $N_\\mathrm{L}/N$",
    "Relative count, $W/W_\\mathrm{even}$": "Relative Anzahl, $W/W_\\mathrm{max}$",
}

CSV = {
    # ch04_01_microstates.csv
    "Molecules N": "Moleküle N",
    "Number in left half": "Anzahl in der linken Hälfte",
    "Fraction in left half": "Anteil in der linken Hälfte",
    "W relative to the even split": "W bezogen auf die gleichmäßige Aufteilung",
}

VALUES = {
    "s41-fig-alt": "Relative Zahl der Mikrozustände gegen den Anteil links: ein breites Maximum bei der "
                   "Hälfte für #0 Moleküle, eine schmale Spitze für #1.",
    "s41-fig-long": "Die waagerechte Achse zeigt den Anteil der Moleküle in der linken Hälfte, von #0 bis "
                    "#1, die senkrechte Achse die Zahl der Mikrozustände geteilt durch ihren Wert bei "
                    "gleichmäßiger Aufteilung, von #2 bis #3. Beide Kurven erreichen bei einem Anteil von "
                    "einer Hälfte ihr Maximum #4. Die durchgezogene Kurve für #5 Moleküle, mit Kreisen bei "
                    "den elf möglichen Anteilen, ist breit: Sie fällt etwa #6 von der Mitte entfernt auf "
                    "die Hälfte ihres Maximums, und bei den Anteilen #7 und #8 beträgt sie noch #9. Die "
                    "gestrichelte Kurve für #10 Moleküle ist eine schmale Spitze, die erst #11 von der Mitte "
                    "entfernt auf die Hälfte ihres Maximums fällt und außerhalb der Anteile #12 bis #13 "
                    "unter einem Tausendstel ihres Maximums liegt.",
}

TIKZ = {
    "ch04_01_arrangements": [
        ("{left}", "{links}"),
        ("{right}", "{rechts}"),
    ],
}
TIKZ_KEEP = []
