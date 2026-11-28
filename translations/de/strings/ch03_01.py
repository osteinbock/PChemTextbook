"""German strings for Section 3.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch03/ch03_01.py; filled by the Chapter 3 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch03_01
"""
from common import TODO  # noqa: F401

FIG = {
}

CSV = {
}

VALUES = {
    "s31-fig-levels-alt": (
        "Enthalpieniveaus von Wasser am Tripelpunkt: Der Sublimationspfeil von Eis zu Dampf ist "
        "so lang wie Schmelz- und Verdampfungspfeil zusammen."),
    "s31-fig-levels-long": (
        "Maßstabsgetreu gezeichnet, bei #0 K. Drei waagerechte Linien markieren die molare Enthalpie "
        "von Eis unten, von flüssigem Wasser etwas höher und von Wasserdampf weit über beiden. Links "
        "ist ein kurzer Pfeil aufwärts von Eis zu Flüssigkeit mit der Schmelzenthalpie beschriftet, "
        "#1 kJ pro Mol, und ein langer Pfeil aufwärts von Flüssigkeit zu Dampf, der dort beginnt, wo "
        "der erste endet, mit der Verdampfungsenthalpie, #2 kJ pro Mol. Rechts führt ein einziger "
        "Pfeil von Eis direkt zu Dampf; er ist mit der Sublimationsenthalpie beschriftet, #3 kJ pro "
        "Mol, der Summe der beiden anderen."),
}

TIKZ = {
    "ch03_01_levels": [
        ("{water vapor}", "{Wasserdampf}"),
        ("{liquid water}", "{flüssiges Wasser}"),
        ("{ice}", "{Eis}"),
        ("{$\\Delta_\\mathrm{fus}H=\\trnFus$ kJ mol$^{-1}$}",
         "{$\\Delta_\\mathrm{fus}H=\\DEtrnFus$ kJ mol$^{-1}$}"),
        ("{$\\Delta_\\mathrm{vap}H=$\\\\$\\trnVap$ kJ mol$^{-1}$}",
         "{$\\Delta_\\mathrm{vap}H=$\\\\$\\DEtrnVap$ kJ mol$^{-1}$}"),
        ("{$\\Delta_\\mathrm{sub}H=$\\\\$\\trnSub$ kJ mol$^{-1}$}",
         "{$\\Delta_\\mathrm{sub}H=$\\\\$\\DEtrnSub$ kJ mol$^{-1}$}"),
    ],
}
TIKZ_KEEP = []

# Other files the script writes (not translated): figures\src\ch03_01_values.tex
