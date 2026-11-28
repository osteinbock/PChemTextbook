"""German strings for Section 8.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch08/ch08_04.py; filled by the Chapter 8 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch08_04
"""
from common import TODO  # noqa: F401

FIG = {
    # ch08_04_ammonia.pdf, ch08_04_ammonia.svg
    "industrial\nrange": "industrieller\nBereich",
    "Ammonia mole fraction, $x$(NH$_3$)": "Stoffmengenanteil, $x$(NH$_3$)",
}

CSV = {
    # ch08_04_ammonia.csv
    "x(NH3) at #0 K": "x(NH3) bei #0 K",
}

VALUES = {
    # word values in ch08_04.tex: "liegt damit \val{s84-q-side1} $K$", "noch immer \val{s84-q-side3} $K$"
    "s84-q-side1": "über",
    "s84-q-side2": "unter",
    "s84-q-side3": "unter",
    "s84-q-nreal": "zwei",
    "s84-fig-alt": "Ammoniakanteil im Gleichgewicht gegen den Druck, logarithmische Achse: Er steigt mit dem "
                   "Druck und ist bei höherer Temperatur kleiner.",
    "s84-fig-long": (
        "Die waagerechte Achse zeigt den Gesamtdruck von #0 bis #1 bar auf einer logarithmischen Skala, "
        "die senkrechte Achse den Stoffmengenanteil des Ammoniaks von #2 bis #3. Drei Kurven, berechnet "
        "für ein Einsatzgemisch aus Stickstoff und Wasserstoff im Verhältnis #4 zu #5, als ideale Gase "
        "behandelt, steigen von nahe null bei #6 bar an. Die durchgezogene Kurve für #7 Kelvin liegt am "
        "höchsten und erreicht #8 bei #9 bar und #10 bei #11 bar. Die gestrichelte Kurve für #12 Kelvin "
        "erreicht #13 bei #14 bar, markiert durch einen gefüllten Kreis, die Reaktorbedingungen, und #15 "
        "bei #16 bar. Die strichpunktierte Kurve für #17 Kelvin liegt am tiefsten, mit #18 bei #19 bar "
        "und #20 bei #21 bar. Ein schattiertes Band von #22 bis #23 bar markiert die Drücke "
        "industrieller Reaktoren."),
}

TIKZ = {
}
TIKZ_KEEP = []
