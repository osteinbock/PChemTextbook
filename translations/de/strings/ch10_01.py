"""German strings for Section 10.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch10/ch10_01.py; German by the Chapter 10 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch10_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch10_01_tangent.pdf, ch10_01_tangent.svg
    "slope #0 mmol L$^{-1}$ s$^{-1}$ at $t$ = #1": "Steigung #0 mmol L$^{-1}$ s$^{-1}$ bei $t$ = #1",
    "slope #0 mmol L$^{-1}$ s$^{-1}$\nat $t$ = #1 s": "Steigung #0 mmol L$^{-1}$ s$^{-1}$\nbei $t$ = #1 s",
    "Concentration, [O$_2$]/(mmol L$^{-1}$)": "Konzentration, [O$_2$]/(mmol L$^{-1}$)",
    # ch10_01_loglog.pdf, ch10_01_loglog.svg
    "[NO]$_0$ varied,\n[O$_2$]$_0$ = #0 mmol L$^{-1}$:\nslope #1":
        "[NO]$_0$ variiert,\n[O$_2$]$_0$ = #0 mmol L$^{-1}$:\nSteigung #1",
    "[O$_2$]$_0$ varied,\n[NO]$_0$ = #0 mmol L$^{-1}$:\nslope #1":
        "[O$_2$]$_0$ variiert,\n[NO]$_0$ = #0 mmol L$^{-1}$:\nSteigung #1",
}

CSV = {
    "Run": "Versuch",
    "Series": "Reihe",
    "[NO]#0 varied": "[NO]#0 variiert",
    "[O2]#0 varied": "[O2]#0 variiert",
    "Slope d[O2]/dt/(mmol L−1 s−1)": "Steigung d[O2]/dt/(mmol L−1 s−1)",
}

VALUES = {
    "s101-fig1-alt": (
        "Auftragung der Sauerstoffkonzentration gegen die Zeit für #0 NO + O2: Die Kurve fällt "
        "immer langsamer, und ihre Tangente wird flacher."),
    "s101-fig1-long": (
        "Die waagerechte Achse ist die Zeit von #0 bis #1 Sekunden, die senkrechte Achse die "
        "Sauerstoffkonzentration von #2 bis #3 Millimol pro Liter, für eine Mischung aus #4 mmol/L "
        "Stickstoffmonoxid und #5 mmol/L Sauerstoff bei #6 Kelvin. Die durchgezogene Kurve beginnt "
        "bei #7 mmol/L, fällt steil ab, erreicht bei #9 s den Wert #8 mmol/L und bei #11 s den Wert "
        "#10 mmol/L und flacht bis #13 s auf #12 mmol/L ab. Zwei gestrichelte Geraden berühren die "
        "Kurve. Die bei der Zeit null hat die Steigung #14 Millimol pro Liter und Sekunde, die "
        "Anfangsgeschwindigkeit mit umgekehrtem Vorzeichen. Die bei #15 s hat die Steigung #16 "
        "Millimol pro Liter und Sekunde, dem Betrag nach um etwa den Faktor #17 kleiner. Punkte markieren die "
        "beiden Berührungspunkte."),
    "s101-fig2-alt": (
        "Auftragung von ln der Anfangsgeschwindigkeit gegen ln der Anfangskonzentration: zwei "
        "Geraden, Steigung #0 für Stickstoffmonoxid und #1 für Sauerstoff."),
    "s101-fig2-long": (
        "Die waagerechte Achse ist der natürliche Logarithmus einer Anfangskonzentration in "
        "Millimol pro Liter, von #0 bis #1; die senkrechte Achse ist der natürliche Logarithmus "
        "der Anfangsgeschwindigkeit in Mikromol pro Liter und Sekunde, von #2 bis #3. Gefüllte "
        "Kreise auf einer durchgezogenen Linie sind die Versuche #4, #5 und #6, in denen die "
        "Stickstoffmonoxidkonzentration #7; #8 und #9 mmol/L bei #10 mmol/L Sauerstoff beträgt; "
        "die Logarithmen ihrer Geschwindigkeit sind #11; #12 und #13, auf einer Geraden der "
        "Steigung #14. Offene Quadrate auf einer gestrichelten Linie sind die Versuche #15, #16 "
        "und #17, in denen die Sauerstoffkonzentration #18; #19 und #20 mmol/L bei #21 mmol/L "
        "Stickstoffmonoxid beträgt; die Logarithmen ihrer Geschwindigkeit sind #22; #23 und #24, "
        "auf einer Geraden der Steigung #25. Versuch #26 gehört zu beiden Reihen und erscheint als "
        "Kreis in einem Quadrat. Jeder Punkt liegt auf seiner Geraden."),
}

TIKZ = {
}
TIKZ_KEEP = []
