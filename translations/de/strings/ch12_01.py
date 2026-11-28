"""German strings for Section 12.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch12/ch12_01.py; German by the Chapter 12 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch12_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch12_01_pressure
    "Amount of substance\nper volume, $(n/V)$/(mol L$^{-1}$)": "Stoffmenge pro\nVolumen, $(n/V)$/(mol L$^{-1}$)",
    "Viscosity ratio, $\\eta/\\eta$(#0 bar)": "Viskositätsverhältnis, $\\eta/\\eta$(#0 bar)",
    # ch12_01_temp
    "N$_2$, slope #0": "N$_2$, Steigung #0",
    "Ar, slope #0": "Ar, Steigung #0",
    "He, slope #0": "He, Steigung #0",
    "hard spheres,\nslope #0": "harte Kugeln,\nSteigung #0",
    "Viscosity ratio, $\\eta/\\eta$(#0 K)": "Viskositätsverhältnis, $\\eta/\\eta$(#0 K)",
}

CSV = {
    # ch12_01_pressure.csv
    "(n/V) of nitrogen/(mol L−1)": "(n/V) von Stickstoff/(mol L−1)",
    "(n/V) of argon/(mol L−1)": "(n/V) von Argon/(mol L−1)",
    "(n/V) of helium/(mol L−1)": "(n/V) von Helium/(mol L−1)",
    "η/η(#0 bar) of nitrogen": "η/η(#0 bar) von Stickstoff",
    "η/η(#0 bar) of argon": "η/η(#0 bar) von Argon",
    "η/η(#0 bar) of helium": "η/η(#0 bar) von Helium",
    # ch12_01_temp.csv
    "η of nitrogen/(µPa s)": "η von Stickstoff/(µPa s)",
    "η of argon/(µPa s)": "η von Argon/(µPa s)",
    "η of helium/(µPa s)": "η von Helium/(µPa s)",
    "η/η(#0 K) of nitrogen": "η/η(#0 K) von Stickstoff",
    "η/η(#0 K) of argon": "η/η(#0 K) von Argon",
    "η/η(#0 K) of helium": "η/η(#0 K) von Helium",
}

VALUES = {
    "s121-fig1-alt": (
        "Zwei Diagramme gegen den Druck: Von #0 bis #1 bar wächst die Dichte dreier Gase etwa "
        "auf das #2-Fache, ihre Viskosität ändert sich um höchstens #3 Prozent."),
    "s121-fig1-long": (
        "Beide Teilbilder haben eine gemeinsame waagerechte Achse, den Druck von #0 bis #1 bar. "
        "Teilbild (a) zeigt die Stoffmenge des Gases pro Volumen, n/V, in Mol pro Liter. Für alle "
        "drei Gase steigt sie entlang nahezu derselben Geraden von #2 bei #3 bar auf #4 für "
        "Argon, #5 für Stickstoff und #6 für Helium bei #7 bar. Teilbild (b) zeigt die Viskosität, "
        "geteilt durch ihren Wert bei #8 bar, von #9 bar bis #10 bar, auf einer senkrechten Achse "
        "von #11 bis #12. Argon (gestrichelt, Quadrate) und Stickstoff (durchgezogen, Kreise) "
        "steigen langsam und fast gemeinsam auf #13 und #14 bei #15 bar; Helium (strichpunktiert, "
        "Dreiecke) bleibt nahezu flach und erreicht #16. Eine gepunktete Linie markiert das "
        "Verhältnis #17."),
    "s121-fig2-alt": (
        "Diagramm mit logarithmischen Achsen: Von #0 bis #1 K steigt die Viskosität von "
        "Stickstoff, Argon und Helium steiler als die Wurzel der Temperatur."),
    "s121-fig2-long": (
        "Die waagerechte Achse zeigt die Temperatur, mit Daten von #0 bis #1 K, die senkrechte "
        "die Viskosität, geteilt durch ihren Wert bei #2 K, von #3 bis #4, beide logarithmisch; "
        "ein Potenzgesetz erscheint daher als Gerade, deren Steigung der Exponent ist. Die "
        "Beschriftungen stehen rechts neben dem Rahmen. Alle drei Gase gehen bei #6 K durch #5. "
        "Zwischen #7 und #8 K steigt das Verhältnis von #9 auf #10 für Argon (gestrichelt, "
        "Quadrate, Steigung #11), von #12 auf #13 für Stickstoff (durchgezogen, Kreise, Steigung "
        "#14) und von #15 auf #16 für Helium (strichpunktiert, Dreiecke, Steigung #17). Eine "
        "gepunktete Linie mit der Steigung #18, die Vorhersage für harte Kugeln, verläuft von #19 "
        "bis #20; oberhalb von #21 K liegt sie unter allen drei Kurven, unterhalb von #22 K "
        "darüber. Bei #23 K betragen die Viskositäten von Stickstoff, Argon und Helium #24; #25 "
        "und #26 Mikropascalsekunden."),
}

TIKZ = {
}
TIKZ_KEEP = []
