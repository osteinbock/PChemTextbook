"""German strings for Section 10.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch10/ch10_05.py; German by the Chapter 10 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch10_05
"""
from common import TODO  # noqa: F401

FIG = {
    # ch10_05_falloff.pdf, ch10_05_falloff.svg
    "high-pressure\nlimit, $k_∞$": "Hochdruck-\ngrenzwert, $k_∞$",
    "low-pressure limit, $k_0$\n(slope #0)": "Niederdruckgrenzwert,\n$k_0$ (Steigung #0)",   # B10 (book build): two lines
    "Lindemann": "Lindemann",
    "evaluated": "empfohlen",
    "Pressure of N$_2$, $p$/bar": "Druck des N$_2$, $p$/bar",
    "Rate constant, $k$/s$^{-1}$": "Geschwindigkeitskonstante, $k$/s$^{-1}$",
}

CSV = {
    "Pressure of N2/bar": "Druck des N2/bar",
    "Evaluated rate constant/s-1": "Empfohlene Geschwindigkeitskonstante/s-1",
    "Lindemann rate constant/s-1": "Lindemann-Geschwindigkeitskonstante/s-1",
    "Low-pressure limit k0/s-1": "Niederdruckgrenzwert k0/s-1",
    "High-pressure limit/s-1": "Hochdruckgrenzwert/s-1",
}

VALUES = {
    "s105-fig-alt": (
        "Doppelt-logarithmisch: Geschwindigkeitskonstante der N2O5-Dissoziation gegen den "
        "N2-Druck, konstant bei hohem, proportional zum Druck bei niedrigem Druck."),
    "s105-fig-long": (
        "Beide Achsen sind logarithmisch. Die waagerechte Achse ist der Druck des Stickstoffs von "
        "#0 bis #1 bar, die senkrechte Achse die Geschwindigkeitskonstante erster Ordnung der "
        "Dissoziation von N2O5 in NO2 und NO3 bei #2 Kelvin, von #3 bis #4 pro Sekunde. Gepunktete "
        "Linien markieren den Hochdruckgrenzwert, #5 × 10⁻² pro Sekunde, und den "
        "Niederdruckgrenzwert, eine Gerade der Steigung #6, die proportional zum Druck ist; jede ist "
        "dort gezeichnet, wo sie sich von den Kurven abhebt. Die durchgezogene empfohlene Kurve "
        "steigt von #7 × 10⁻⁴ pro Sekunde bei #8 bar an, biegt zwischen etwa #9 und #10 bar um und "
        "erreicht bei #12 bar, markiert durch eine gestrichelte senkrechte Linie, den Wert "
        "#11 × 10⁻² pro Sekunde und bei #14 bar den Wert #13 × 10⁻² pro Sekunde. Die gestrichelte "
        "Lindemann-Kurve folgt den beiden Grenzwerten enger, biegt in einem schmaleren Bereich um "
        "#15 bar um, wo die beiden Grenzwerte gleich sind, und liegt dort über der empfohlenen "
        "Kurve, bei #17 bar mit #16 × 10⁻² pro Sekunde."),
}

TIKZ = {
}
TIKZ_KEEP = ["Lindemann"]
