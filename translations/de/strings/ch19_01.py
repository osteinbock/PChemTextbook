"""German strings for Section 19.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch19/ch19_01.py; German by the Chapter 19 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch19_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch19_01_curve
    "two separated H atoms": "zwei getrennte H-Atome",
    "parabola, $k_\\mathrm{f}$": "Parabel, $k_\\mathrm{f}$",
    "zero-point\nlevel": "Nullpunkts-\nniveau",
    "Potential energy, $V$/eV": "Potentielle Energie, $V$/eV",
    # ch19_01_vb
    "from measured constants": "aus gemessenen Konstanten",
    "paired\nspins": "gepaarte\nSpins",
    "parallel spins": "parallele Spins",
}

CSV = {
    "Internuclear distance R/pm": "Kernabstand R/pm",
    "Potential energy V/eV (Morse form)": "Potentielle Energie V/eV (Morse-Form)",
    "Harmonic parabola V/eV": "Harmonische Parabel V/eV",
    "From measured constants (Morse form) E/eV": "Aus gemessenen Konstanten (Morse-Form) E/eV",
    "Paired spins, symmetric sum of two products E/eV":
        "Gepaarte Spins, symmetrische Summe zweier Produkte E/eV",
    "Parallel spins E/eV": "Parallele Spins E/eV",
}

VALUES = {
    "s191-fig1-alt": (
        "Potentielle Energie von H2 gegen den Kernabstand: Die Dissoziationsenergie ab dem "
        "Nullpunktsniveau ist kleiner als die Potentialtiefe."),
    "s191-fig1-long": (
        "Die waagerechte Achse zeigt den Kernabstand R von #0 bis #1 pm, die senkrechte die "
        "potentielle Energie V von #2 bis #3 eV. Eine gepunktete Linie bei null markiert zwei "
        "getrennte Wasserstoffatome. Die durchgezogene Kurve fällt von oberhalb des Diagramms "
        "steil ab, schneidet die Nulllinie bei #4 pm und erreicht ihr Minimum von #5 eV bei der "
        "Gleichgewichtsbindungslänge von #6 pm, die eine gepunktete senkrechte Linie markiert; "
        "dann steigt sie auf #7 eV bei #8 pm und nähert sich der Null; bei #10 pm liegt sie "
        "bei #9 eV. Eine gestrichelte Parabel mit der Kraftkonstante #11 N/m folgt der "
        "Kurve nahe dem Minimum und steigt auf der Seite großer Abstände über sie. Eine kurze "
        "waagerechte Linie #12 eV über dem Minimum, zwischen #13 und #14 pm, ist das "
        "Nullpunktsniveau. Zwei Doppelpfeile rechts vergleichen die Potentialtiefe, #15 eV vom "
        "Minimum bis null, mit der Dissoziationsenergie, #16 eV vom Nullpunktsniveau bis null."),
    "s191-fig2-alt": (
        "Energie von H2 gegen den Kernabstand: Gepaarte Spins ergeben eine flachere Mulde als "
        "die aus gemessenen Konstanten; parallele Spins stoßen sich ab."),
    "s191-fig2-long": (
        "Die waagerechte Achse zeigt den Kernabstand R von #0 bis #1 pm, die senkrechte die "
        "Energie von #2 bis #3 eV, bezogen auf zwei getrennte Wasserstoffatome, die eine "
        "gepunktete Linie bei null markiert. Die durchgezogene Kurve ist die aus gemessenen "
        "Konstanten berechnete Potentialmulde der Morse-Form mit ihrem Minimum von #4 eV bei "
        "#5 pm. Die gestrichelte Kurve, berechnet aus der spingepaarten Summe zweier Produkte von "
        "1s-Orbitalen des Wasserstoffs, liegt überall darüber und hat ein flacheres Minimum von "
        "#6 eV bei #7 pm. Die strichpunktierte Kurve für parallele Spins hat kein Minimum; sie "
        "tritt nahe #8 pm oben in das Diagramm ein und fällt stetig, über #9 eV bei #10 pm, bei "
        "großen Abständen gegen null."),
}

TIKZ = {
}
TIKZ_KEEP = []
