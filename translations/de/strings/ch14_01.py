"""German strings for Section 14.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch14/ch14_01.py; German by the Chapter 14 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch14_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch14_01_plane
    "real part": "Realteil",
    "imaginary part": "Imaginärteil",
    "unit circle": "Einheitskreis",
    "radius #0": "Radius #0",
    # ch14_01_stationary
    "Real part of Ψ": "Realteil von Ψ",
    "same at\nevery time": "zu jeder Zeit\ngleich",
    "Density, |Ψ|²": "Dichte, |Ψ|²",
    "Position, $x$/nm": "Ort, $x$/nm",
}

CSV = {
    # ch14_01_stationary.csv
    "real part of Ψ at ωt = #0": "Realteil von Ψ bei ωt = #0",
    "real part of Ψ at ωt = π/#0": "Realteil von Ψ bei ωt = π/#0",
    "real part of Ψ at ωt = #0π/#1": "Realteil von Ψ bei ωt = #0π/#1",
    "|Ψ|² at every time": "|Ψ|² zu jeder Zeit",
}

VALUES = {
    "s141-fig1-alt":
        "Diagramm der komplexen Ebene: ein Punkt z = a + ib, sein Spiegelbild z* unterhalb der "
        "reellen Achse und der Einheitskreis, auf dem exp(iθ) liegt.",
    # The English writes z = 1.6 + 1.2i; "1.2i" is not a placeholder, so the German writes ib
    # (b = #2 is given in the same sentence) instead of typing 1,2i by hand.
    "s141-fig1-long":
        "Ein waagerechter Pfeil ist die reelle Achse, ein senkrechter die imaginäre Achse; sie "
        "schneiden sich im Ursprung. Ein gefüllter Punkt markiert die Zahl z mit dem Realteil "
        "a = #1, abgelesen auf der waagerechten Achse, und dem Imaginärteil b = #2 auf der "
        "senkrechten, also z = #0 + ib. Ein offener Punkt markiert ihre konjugiert komplexe Zahl "
        "z* = #3 − ib, an der reellen Achse gespiegelt. Eine durchgezogene Linie vom Ursprung zu z "
        "hat die Länge |z| = #4, den Betrag, und bildet mit der reellen Achse den Winkel θ = #5 "
        "Radiant. Ein gestrichelter Kreis mit dem Radius #6 ist der Einheitskreis. Wo die Linie zu "
        "z ihn schneidet, liegt exp(iθ), dessen Projektionen auf die beiden Achsen cos θ = #7 und "
        "sin θ = #8 sind; also ist z = #9 exp(iθ).",
    "s141-fig2-alt":
        "Zwei Diagramme einer stehenden Welle als stationärer Zustand: Ihr Realteil schrumpft und "
        "kehrt sich mit der Zeit um, |Ψ|² behält seine Form.",
    "s141-fig2-long":
        "Beide Teilbilder haben eine gemeinsame waagerechte Achse des Orts, die zwei Wellenlängen "
        "der stehenden Welle sin kx überspannt, von #0 bis etwa #1 Nanometer, für ein freies "
        "Elektron von #2 Elektronenvolt (Wellenlänge #3 Nanometer). Teilbild (a) zeigt den "
        "Realteil von Ψ, sin kx cos ωt, zu vier Zeiten. Bei ωt = #4 (durchgezogen) ist er eine "
        "Sinuswelle der Höhe #5; bei ωt = π/#6 (gestrichelt) hat er dieselbe Form mit der Höhe "
        "#7; bei ωt = π/#8 (strichpunktiert) ist er überall null; bei ωt = #9π/#10 (gepunktet) "
        "ist er umgekehrt, mit der Höhe #11. Die Knoten bleiben an denselben Stellen. Teilbild (b) "
        "zeigt die Dichte |Ψ|² = sin² kx, eine einzige Kurve mit Buckeln der Höhe #12 zwischen "
        "den Knoten, zu jeder Zeit gleich. Eine volle Umdrehung dauert #13 Femtosekunden.",
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
