"""German strings for Section 2.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch02/ch02_04.py; filled by the Chapter 2 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch02_04
"""
from common import TODO  # noqa: F401

FIG = {
    "adiabat": "Adiabate",
    "isotherm, #0 K": "Isotherme, #0 K",
}

CSV = {
    "Isotherm (#0 K), pressure/bar": "Isotherme (#0 K), Druck/bar",
    "Adiabat, pressure/bar": "Adiabate, Druck/bar",
    "Adiabat, temperature/K": "Adiabate, Temperatur/K",
}

VALUES = {
    # German sentence (caption of the adiabat figure): „auf ein vier Mal so großes Volumen“
    "s24-fg-kword": "vier",
    "s24-fig-alt": (
        "Diagramm des Drucks gegen das Volumen: Die Adiabate durch einen gemeinsamen Anfangspunkt "
        "ist steiler als die Isotherme und endet tiefer."),
    "s24-fig-long": (
        "Die waagerechte Achse zeigt das Volumen von #0 bis #1 L, die senkrechte Achse den Druck "
        "von #2 bis #3 bar. Beide Kurven gelten für #4 mol Luft und gehen durch den markierten "
        "Zustand i bei #5 L und #6 bar. Die gestrichelte Isotherme bei #7 K verläuft von #8 bar "
        "bei #9 L hinab auf #10 bar bei #11 L. Die durchgezogene Adiabate ist dort, wo sich die "
        "beiden im Zustand i schneiden, steiler als die Isotherme. Sie beginnt höher, bei #12 bar "
        "bei #13 L, schneidet die Isotherme im Zustand i und fällt auf #14 bar bei #15 L, wo sich "
        "das Gas auf #16 K abgekühlt hat. Punkte markieren den Zustand i und die beiden "
        "Endzustände beim größten Volumen."),
}

TIKZ = {
}
TIKZ_KEEP = []
