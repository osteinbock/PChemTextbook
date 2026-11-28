"""German strings for Section 1.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch01/ch01_01.py; filled by the Chapter 1 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch01_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch01_01_charles.pdf, ch01_01_charles.svg
    "Celsius temperature, $\\theta$/°C": "Celsius-Temperatur, $\\theta$/°C",
}

CSV = {
    # ch01_01_charles.csv
    "Celsius temperature/°C": "Celsius-Temperatur/°C",
    "Molar volume at #0 bar/(L mol−1)": "Molares Volumen bei #0 bar/(L mol−1)",
}

VALUES = {
    "s11-fig-alt": "Molares Volumen von Stickstoff gegen die Celsius-Temperatur bei #0, #1 und "
                   "#2 bar: drei Geraden, die nahe #3 °C das Volumen null erreichen.",
    "s11-fig-long": "Die waagerechte Achse zeigt die Celsius-Temperatur von #0 bis #1 °C, die senkrechte Achse "
                    "das molare Volumen von #2 bis #3 L pro Mol. Eine gepunktete senkrechte Linie markiert #4 °C, "
                    "also #5 K. Die Punkte geben das molare Volumen von Stickstoff bei #6 Temperaturen von #7 bis "
                    "#8 °C an, bei #9 bar (Kreise, durchgezogene Linie), #10 bar (Quadrate, gestrichelte Linie) "
                    "und #11 bar (Dreiecke, strichpunktierte Linie). Bei #12 °C betragen die molaren Volumina "
                    "#13; #14 und #15 L pro Mol. Die Punkte jedes Drucks liegen auf einer Geraden, und je höher "
                    "der Druck, desto flacher die Gerade. Bis zum Volumen null verlängert, treffen die drei "
                    "Geraden die Temperaturachse bei #16; #17 und #18 °C, alle nahe der gepunkteten Linie.",
}

TIKZ = {
}
TIKZ_KEEP = []
