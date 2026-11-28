"""German strings for Section 2.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch02/ch02_02.py; filled by the Chapter 2 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch02_02
"""
from common import TODO  # noqa: F401

FIG = {
    "one step\n−$w$ = #0 kJ": "ein Schritt\n−$w$ = #0 kJ",
    "reversible (isotherm)\n−$w$ = #0 kJ": "reversibel (Isotherme)\n−$w$ = #0 kJ",
    # line broken after "verschenkte": the one-line German ran into the right frame in panel (b)
    "work given up\n#0 kJ": "verschenkte\nArbeit, #0 kJ",
    "Pressure/bar": "Druck/bar",
    "two steps\n−$w$ = #0 kJ": "zwei Schritte\n−$w$ = #0 kJ",
}

CSV = {
    "Pressure on the isotherm/bar": "Druck auf der Isotherme/bar",
    "External pressure, one step/bar": "Außendruck, ein Schritt/bar",
    "External pressure, two steps/bar": "Außendruck, zwei Schritte/bar",
}

VALUES = {
    "w22-fig-alt": (
        "Zwei p-V-Diagramme: Eine einstufige Expansion verschenkt #0 kJ der reversiblen Arbeit, "
        "eine zweistufige nur #1 kJ."),
    "w22-fig-long": (
        "In beiden Teilbildern zeigt die waagerechte Achse das Volumen von #0 bis #1 L und die "
        "senkrechte Achse den Druck von #2 bis #3 bar. Eine durchgezogene Kurve ist die Isotherme "
        "von #4 mol idealem Gas bei #5 K; sie fällt vom Anfangszustand i, #6 L und #7 bar, zum "
        "Endzustand f, #8 L und #9 bar; die Fläche unter ihr, #10 kJ, ist die reversible Arbeit. "
        "In Teilbild (a) fällt der gestrichelte Außendruck sofort auf #11 bar. Die nicht "
        "schraffierte Fläche darunter, #12 kJ, ist die Arbeit, die das Gas verrichtet, und der "
        "schraffierte Bereich zwischen ihm und der Isotherme, #13 kJ, ist die verschenkte Arbeit. "
        "In Teilbild (b) fällt der Außendruck zuerst auf #14 bar, bis das Gas #15 L erreicht, und "
        "dann auf #16 bar; das Gas verrichtet #17 kJ, und der schraffierte Bereich schrumpft auf "
        "#18 kJ."),
}

TIKZ = {
    "ch02_02_piston": [
        ("{external pressure, $p_\\mathrm{ex}$}", "{Außendruck, $p_\\mathrm{ex}$}"),
        ("{gas, pressure $p$}", "{Gas, Druck $p$}"),
        ("{volume swept out, d$V$}", "{überstrichenes Volumen, d$V$}"),
        ("inner sep=1.5pt] {piston}", "inner sep=1.5pt] {Kolben}"),
    ],
}
TIKZ_KEEP = []
