"""German strings for Section 10.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch10/ch10_02.py; German by the Chapter 10 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch10_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch10_02_first.pdf, ch10_02_first.svg
    "one half-life": "eine Halbwertszeit",
    "two": "zwei",
    "three": "drei",
    "Fraction remaining": "Verbleibender Anteil",
    "next dose, #0 h": "nächste Dosis, #0 h",
    "Fraction remaining\n(logarithmic axis)": "Verbleibender Anteil\n(logarithmische Achse)",
    # ch10_02_orders.pdf, ch10_02_orders.svg
    "Ozone,\n[O$_3$]/(nmol L$^{-1}$)": "Ozon,\n[O$_3$]/(nmol L$^{-1}$)",
    "Logarithm,\nln([O$_3$]/(nmol L$^{-1}$))": "Logarithmus,\nln([O$_3$]/(nmol L$^{-1}$))",
    "Reciprocal,\n(nmol L$^{-1}$)/[O$_3$]": "Kehrwert,\n(nmol L$^{-1}$)/[O$_3$]",
}

CSV = {
    "Fraction of the dose remaining": "Verbleibender Anteil der Dosis",
    "log10 of the fraction remaining": "log10 des verbleibenden Anteils",
    "[O3]/(nmol L-1)": "[O3]/(nmol L-1)",
    "ln([O3]/(nmol L-1))": "ln([O3]/(nmol L-1))",
    "#0/[O3] in L nmol-1": "#0/[O3] in L nmol-1",
}

VALUES = {
    "s102-f1-alt": (
        "Verbleibender Anteil einer Amoxicillin-Dosis gegen die Zeit: auf linearen Achsen eine "
        "Exponentialkurve, auf logarithmischer Achse eine Gerade."),
    "s102-f1-long": (
        "Zwei Teilbilder haben dieselbe waagerechte Achse, die Zeit von #0 bis #1 Stunden; das "
        "Modell behandelt die Dosis als sofort bei der Zeit null aufgenommen. Teilbild a: Die "
        "senkrechte Achse ist der verbleibende Anteil der Dosis, von #2 bis #3, linear geteilt. "
        "Die Kurve beginnt bei #4 und fällt immer langsamer gegen null. Gepunktete Linien markieren "
        "das Ende der ersten drei Halbwertszeiten, bei #5; #6 und #7 Stunden, wo der Anteil #8; #9 "
        "und #10 beträgt. Teilbild b: Die senkrechte Achse ist logarithmisch, von #11 bis #12, mit "
        "einem Teilstrich je Faktor zehn. Derselbe Zerfall ist eine Gerade, die von #13 bei der "
        "Zeit null auf #14 bei #15 Stunden fällt, der Zeit der nächsten Dosis; jeder Faktor zehn "
        "braucht dieselben #16 Stunden."),
    "s102-f2-alt": (
        "Drei Auftragungen eines berechneten Ozonabbaus: Konzentration und Logarithmus sind gegen "
        "die Zeit gekrümmt; der Kehrwert der Konzentration ist eine Gerade."),
    "s102-f2-long": (
        "Drei Teilbilder, a und b nebeneinander über c, jedes mit der Zeit von #0 bis #1 Sekunden "
        "auf der waagerechten Achse und Punkten alle #2 Sekunden. Jedes Teilbild hat außerdem eine "
        "gestrichelte Gerade vom ersten zum letzten Punkt. Teilbild a: Die Ozonkonzentration in "
        "Nanomol pro Liter fällt von #3 auf #4; in der Mitte hängen die Punkte deutlich unter der "
        "gestrichelten Linie durch. Teilbild b: Der natürliche Logarithmus der Konzentration fällt "
        "von #5 auf #6; die Punkte hängen noch immer unter der Linie durch. Teilbild c: Der "
        "Kehrwert der Konzentration, in Litern pro Nanomol, steigt von #7 auf #8, und jeder Punkt "
        "liegt auf der gestrichelten Linie, wie es die zweite Ordnung verlangt."),
}

TIKZ = {
}
TIKZ_KEEP = []
