"""German strings for Section 16.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch16/ch16_03.py; filled by the Chapter 16 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch16_03
"""
from common import TODO  # noqa: F401

FIG = {
}

CSV = {
    # ch16_03_harmonics.csv
    "|Y|² for l = #0, m sub l = #1": "|Y|² für l = #0, m Index l = #1",
    "|Y|² for l = #0, m sub l = ±#1": "|Y|² für l = #0, m Index l = ±#1",
}

VALUES = {
    # „Im Juli 1970 berichteten Wilson, Jefferts und Penzias …“ (ch16_03.tex, Aus der Praxis)
    "s163-ip-month": "Juli",
    "s163-fig2-alt": "Sechs Polardiagramme quadrierter Kugelflächenfunktionen: eine Kugel für "
                     "l = #0, zwei Keulen oder ein Ring für l = #1, mehr Keulen und Knoten für l = #2.",
    "s163-fig2-long": (
        "Sechs Teilbilder zeigen das Betragsquadrat einer Kugelflächenfunktion als geschlossene "
        "Kurve in einer Ebene, die die senkrechte z-Achse enthält; der Abstand vom Mittelpunkt ist "
        "proportional zur Dichte in dieser Richtung. Jedes Teilbild ist auf sein eigenes Maximum "
        "skaliert, und gestrichelte Linien markieren Richtungen der Dichte null. Obere Reihe, "
        "l = #0: ein Kreis; l = #1, m Index l = #2: zwei Keulen längs z und eine waagerechte "
        "Knotenlinie; m Index l = ±#3: zwei Keulen zu beiden Seiten von z, der Schnitt durch einen "
        "Torus. Untere Reihe, l = #4, m Index l = #5: zwei große Keulen längs z und ein kleinerer "
        "Gürtel, mit Knotenrichtungen bei #6 und #7 Grad gegen +z; m Index l = ±#8: vier Keulen "
        "unter #9 Grad, mit der Dichte null längs z und in der waagerechten Ebene; "
        "m Index l = ±#10: ein flacherer Torus."),
    "s163-fig1-alt": "Schema der Kugelkoordinaten: ein Punkt im Abstand r vom Ursprung, sein "
                     "Polarwinkel θ gegen die z-Achse und sein Azimut φ in der xy-Ebene.",
    "s163-fig1-long": (
        "Drei zueinander senkrechte Achsen x, y und z treffen sich im Ursprung, z zeigt nach oben. "
        "Eine Strecke der Länge r führt vom Ursprung zu einem Punkt oberhalb der xy-Ebene, der als "
        "Punkt markiert ist. Der Polarwinkel θ ist als Bogen zwischen der positiven z-Achse und "
        "dieser Strecke markiert. Eine gestrichelte Linie fällt vom Punkt senkrecht auf die "
        "xy-Ebene, und eine zweite gestrichelte Linie verbindet den Ursprung mit ihrem Fußpunkt, "
        "der Projektion des Punkts auf die Ebene. Der Azimut φ ist als Bogen in der xy-Ebene "
        "markiert, von der positiven x-Achse bis zu dieser Projektion."),
}

TIKZ = {
    # no English words; listed so that the German build compiles its own copy (no fallback)
    "ch16_03_coords": [],
}
TIKZ_KEEP = []
