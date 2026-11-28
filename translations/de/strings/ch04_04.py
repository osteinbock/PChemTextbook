"""German strings for Section 4.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch04/ch04_04.py; filled by the Chapter 4 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch04_04
"""
from common import TODO  # noqa: F401

FIG = {
    # ch04_04_heptane.pdf, ch04_04_heptane.svg
    "Debye extrapolation": "Debye-Extrapolation",
    "crystal": "Kristall",
    "liquid": ("Flüssigkeit", {"dx": 8, "dy": 0.13}),   # B5 (book build): above the markers
    "melting": "Schmelzen",
    "area = entropy gained\nwithin each phase": "Fläche = Entropiegewinn\ninnerhalb jeder Phase",
    "Heat capacity over $T$,\n$(C_{p,\\mathrm{m}}/T)$/(J K$^{-2}$ mol$^{-1}$)":
        "Wärmekapazität durch $T$,\n$(C_{p,\\mathrm{m}}/T)$/(J K$^{-2}$ mol$^{-1}$)",
    "fusion\n+#0": "Schmelzen\n+#0",
    "Molar entropy,\n$S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)": "Molare Entropie,\n$S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)",
}

CSV = {
    # ch04_04_heptane.csv
    "Phase": "Phase",
    "Origin of Cp,m": "Herkunft von Cp,m",
    # ch04_04_heptane.csv (body)
    "crystal": "Kristall",
    "T^3 law from the #0 K point": "T^3-Gesetz ab dem Punkt bei #0 K",
    "liquid": "Flüssigkeit",
}

VALUES = {
    "s44-fig-alt": "Zwei Diagramme für n-Heptan: Die Fläche unter Wärmekapazität durch Temperatur ergibt, mit "
                   "einer Stufe beim Schmelzen, die absolute Entropie.",
    "s44-fig-long": "Beide Teilbilder haben dieselbe waagerechte Achse, die Temperatur von #0 bis #1 K. "
                    "Teilbild (a) zeigt die molare Wärmekapazität geteilt durch die Temperatur, von #2 bis #3 "
                    "J pro Kelvin zum Quadrat und Mol. Eine gestrichelte Kurve, die Debye-Extrapolation, "
                    "steigt wie T zum Quadrat (das Debyesche T-hoch-drei-Gesetz) von null bei #4 K auf #5 bei "
                    "#6 K. Gemessene Punkte des Kristalls setzen sie fort, erreichen nahe #8 K ein breites "
                    "Maximum von #7 und fallen bis zum Schmelzpunkt, #10 K, durch eine gepunktete Linie "
                    "markiert, auf #9. Die Flüssigkeit beginnt höher, bei #11, und fällt bei #13 K auf #12. "
                    "Die schattierte Fläche unter den Punkten ist die innerhalb jeder Phase gewonnene "
                    "Entropie. Teilbild (b) zeigt die molare Entropie, von #14 bis #15 J pro Kelvin und Mol. "
                    "Sie steigt von null auf #16 am Schmelzpunkt, springt um #17 auf #18 und steigt wieder "
                    "auf #19 bei #20 K.",
}

TIKZ = {
}
TIKZ_KEEP = []
