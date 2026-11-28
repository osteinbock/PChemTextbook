"""German strings for Section 15.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch15/ch15_01.py; German by the Chapter 15 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch15_01
"""
from common import TODO  # noqa: F401

FIG = {
    "Position in the box, x": "Ort im Kasten, x",
    "Energy, E/(h²/8mL²)": "Energie, E/(h²/8mL²)",
    "dotted: classical, 1/L": "gepunktet: klassisch, 1/L",
    "Probability density, |ψ$_n$|²L": "Wahrscheinlichkeitsdichte, |ψ$_n$|²L",
}

CSV = {
    "classical, #0": "klassisch, #0",
}

VALUES = {
    "s151-c3-atoms": "sieben",
    "s151-c3-C": "fünf",
    "s151-c3-bonds": "sechs",
    "s151-c3-Nw": "acht",
    "s151-p4-nb": "sechs",
    "s151-fig1-alt": (
        "Energieniveaus eines Teilchens im Kasten bei #0, #1, #2 und #3 Einheiten, jedes mit "
        "seiner Welle, die pro Stufe einen Knoten mehr hat."),
    "s151-fig1-long": (
        "Die waagerechte Achse ist der Ort x im Kasten, von der Wand bei #0 über L/#1 bis zur "
        "Wand bei L; schattierte Streifen jenseits der Wände markieren den Bereich, den das "
        "Teilchen nicht betreten kann. Die senkrechte Achse ist die Energie in Einheiten von "
        "h²/8mL², von #2 bis #3. Vier gepunktete waagerechte Linien markieren die Niveaus n = #4 "
        "bis #5 bei #6, #7, #8 und #9 Einheiten, die Abstände betragen also nacheinander #10, #11 "
        "und #12 Einheiten. Auf jedem Niveau ist seine Wellenfunktion als Sinuswelle gezeichnet, "
        "die an beiden Wänden null ist: eine halbe Wellenlänge für n = #13 (durchgezogen), eine "
        "volle Wellenlänge für n = #14 (gestrichelt), anderthalb für n = #15 (strichpunktiert) "
        "und zwei für n = #16 (gepunktet). Die Höhe jeder Kurve ist in willkürlichem Maßstab "
        "gezeichnet, unabhängig von der Energieachse. Offene Kreise markieren die Knoten im "
        "Inneren des Kastens: keinen für n = #17, einen bei L/#18 für n = #19, zwei bei L/#20 und "
        "2L/#21 für n = #22 und drei bei L/#23, L/#24 und 3L/#25 für n = #26."),
    "s151-fig2-alt": (
        "Zwei Diagramme der Wahrscheinlichkeitsdichte im Kasten: für n = #0 ein Bogen in der "
        "Mitte, für n = #1 rasche Schwankungen um den klassischen Wert."),
    "s151-fig2-long": (
        "Beide Teilbilder haben dieselbe waagerechte Achse, den Ort x im Kasten von #0 bis L, und "
        "zeigen die Wahrscheinlichkeitsdichte mal L, von #1 bis #2, mit einer gepunkteten "
        "waagerechten Linie bei #3 für das klassische Teilchen, das überall im Kasten mit "
        "gleicher Wahrscheinlichkeit anzutreffen ist. Teilbild (a), n = #4: ein einzelner glatter "
        "Bogen, null an beiden Wänden und #5 in der Mitte; das Teilchen ist also nahe der Mitte "
        "doppelt so oft anzutreffen wie das klassische Teilchen und nahe den Wänden selten. "
        "Teilbild (b), n = #6, gestrichelt: #7 schmale Bögen derselben Höhe #8, getrennt durch #9 "
        "Nullstellen im Inneren des Kastens. Über jedes Intervall gemittelt, das breiter ist als "
        "einige Bögen, liegt die Dichte nahe der gepunkteten Linie bei #10."),
}

TIKZ = {
}
TIKZ_KEEP = []
