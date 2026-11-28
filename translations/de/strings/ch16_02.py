"""German strings for Section 16.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch16/ch16_02.py; filled by the Chapter 16 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch16_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch16_02_cones.pdf, ch16_02_cones.svg
    "Component perpendicular to the axis, in units of ħ": "Komponente quer zur Achse, in Einheiten von ħ",
    "Component along the axis, $L_z$/ħ": "Komponente längs der Achse, $L_z$/ħ",
}

CSV = {
    # ch16_02_cones.csv
    "component perpendicular to z/ħ": "Komponente senkrecht zu z/ħ",
    "angle to the z axis/°": "Winkel zur z-Achse/°",
}

VALUES = {
    "s162-fig2-alt": "Seitenansicht des Vektormodells für l = #0: Fünf gleich lange Pfeile enden "
                     "in den Höhen #1, #2, #3, #4 und #5 auf der z-Achse, keiner längs der Achse.",
    "s162-fig2-long": (
        "Die senkrechte Achse ist die Komponente längs der z-Achse in Einheiten von ħ, mit "
        "Teilstrichen von #0 bis #1, und die waagerechte Achse die Komponente senkrecht dazu, mit "
        "Teilstrichen von #2 bis #3. Ein gepunkteter Kreis um den Ursprung hat den Radius #4, den "
        "Betrag des Drehimpulses für l = #5 in Einheiten von ħ. Fünf durchgezogene Pfeile laufen "
        "vom Ursprung zum Kreis und enden in den Höhen #6, #7, #8, #9 und #10, beschriftet mit "
        "ihren Werten von m Index l. Jeder Pfeil ist eine Kante eines Kegels um die z-Achse; die "
        "gestrichelten Linien zeigen die andere Kante des Kegels und seinen Rand, von der Seite "
        "gesehen. Die Pfeile schließen mit der z-Achse die Winkel #11; #12; #13; #14 und #15 Grad "
        "ein, und der Winkel von #16 Grad des obersten Pfeils ist markiert. Der Pfeil für "
        "m Index l = #17 liegt flach, längs der waagerechten Achse. Kein Pfeil zeigt längs der "
        "Achse."),
}

TIKZ = {
    "ch16_02_cross": [
        ("{area\\\\$ab\\sin\\theta$}", "{Fläche\\\\$ab\\sin\\theta$}"),
        ("{$\\symbfit{a}\\times\\symbfit{b}$\\\\out of the page}",
         "{$\\symbfit{a}\\times\\symbfit{b}$\\\\aus der Seite heraus}"),
    ],
}
TIKZ_KEEP = []
