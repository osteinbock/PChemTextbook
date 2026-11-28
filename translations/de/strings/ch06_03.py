"""German strings for Section 6.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch06/ch06_03.py; German filled by the Chapter 6 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch06_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib) ----
FIG = {
    # ch06_03_vapor
    "normal boiling point": "Normalsiedepunkt",
    "computed line": "berechnete Gerade",
    "Vapor pressure, ln($p$*/$p$°)": "Dampfdruck, ln($p$*/$p$°)",
    "Departure from\nthe line/%": "Abweichung von\nder Geraden/%",
}

# ---- CSV cells with English words ----
CSV = {
    "Measured vapor pressure/bar": "Gemessener Dampfdruck/bar",
    "ln(p*/p0), measured": "ln(p*/p0), gemessen",
    "ln(p*/p0), computed line": "ln(p*/p0), berechnete Gerade",
    "Departure of the measured pressure from the line/%":
        "Abweichung des gemessenen Drucks von der Geraden/%",
}

# ---- alt texts, long descriptions, word values ----
VALUES = {
    "s63-fig-alt": "Auftragung des Logarithmus des Dampfdrucks gegen 1/T für Wasser: Die Messpunkte "
                   "liegen fast auf einer Geraden und fallen an beiden Enden unter sie.",
    "s63-fig-long": (
        "Zwei Teilbilder teilen sich die waagerechte Achse, #0 K/T von #1 (etwa #2 K, links) bis #3 "
        "(etwa #4 K, rechts). Teilbild a: Die senkrechte Achse ist der natürliche Logarithmus des "
        "Quotienten aus Dampfdruck und #5 bar, von #6 bis #7. Die Messpunkte reichen von #8 am "
        "Tripelpunkt bei #9 K bis #10 bei #11 K nahe dem kritischen Punkt. Eine gestrichelte "
        "Gerade, berechnet mit der Verdampfungsenthalpie am Normalsiedepunkt, geht durch den Punkt "
        "für #12 K, wo der Logarithmus #13 beträgt. Teilbild b: Die senkrechte Achse ist die "
        "Abweichung des gemessenen Drucks von der Geraden in Prozent, negativ unterhalb der "
        "Geraden, von #14 bis #15. Die Kurve weicht höchstens um #16 Prozent von null ab, solange die "
        "Temperatur höchstens #17 K vom Siedepunkt entfernt ist, und fällt auf #18 Prozent bei "
        "#19 K, auf #20 Prozent bei #21 K und auf #22 Prozent am Tripelpunkt."),
}

TIKZ = {
}
TIKZ_KEEP = []
