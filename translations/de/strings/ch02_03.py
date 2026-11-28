"""German strings for Section 2.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch02/ch02_03.py; filled by the Chapter 2 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch02_03
"""
from common import TODO  # noqa: F401

FIG = {
    "Molar heat capacity,\n$C_{p,\\mathrm{m}}$/(J K$^{-1}$ mol$^{-1}$)":
        "Molare Wärmekapazität,\n$C_{p,\\mathrm{m}}$/(J K$^{-1}$ mol$^{-1}$)",
    "$H_\\mathrm{m}$, slope $\\frac{5}{2}R$": "$H_\\mathrm{m}$, Steigung $\\frac{5}{2}R$",
    "$U_\\mathrm{m}$, slope $\\frac{3}{2}R$": "$U_\\mathrm{m}$, Steigung $\\frac{3}{2}R$",
    "Molar energy/(kJ mol$^{-1}$)": "Molare Energie/(kJ mol$^{-1}$)",
}

CSV = {
    "Argon, Cp,m/(J K-1 mol-1)": "Argon, Cp,m/(J K-1 mol-1)",
    "Nitrogen, Cp,m/(J K-1 mol-1)": "Stickstoff, Cp,m/(J K-1 mol-1)",
    "Carbon dioxide, Cp,m/(J K-1 mol-1)": "Kohlenstoffdioxid, Cp,m/(J K-1 mol-1)",
    "Internal energy above T = #0/(kJ mol-1)": "Innere Energie über T = #0/(kJ mol-1)",
    "Enthalpy above T = #0/(kJ mol-1)": "Enthalpie über T = #0/(kJ mol-1)",
}

VALUES = {
    # German sentence (ch02_03_solutions, V2.x c): „nur … % über dem Wert aus (a)“
    "s23-p1-mid-dir": "über",
    "s23-fig-cp-alt": (
        "Diagramm der molaren Wärmekapazität gegen die Temperatur: Argon bleibt konstant, "
        "Stickstoff steigt leicht, Kohlenstoffdioxid um #0 Prozent."),
    "s23-fig-cp-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte Achse die "
        "molare Wärmekapazität bei konstantem Druck von #2 bis #3 Joule pro Kelvin und Mol. Zwei "
        "gepunktete waagerechte Linien markieren fünf Halbe R, #4, und sieben Halbe R, #5. Die "
        "strichpunktierte Kurve für Argon liegt bei jeder Temperatur auf der unteren Linie. Die "
        "gestrichelte Kurve für Stickstoff beginnt auf der oberen Linie, bei #6, und steigt "
        "langsam auf #7 bei #8 K. Die durchgezogene Kurve für Kohlenstoffdioxid beginnt höher, "
        "bei #9, und steigt zuerst steil, dann flacher auf #10 bei #11 K."),
    "s23-fig-uh-alt": (
        "Diagramm der molaren inneren Energie und Enthalpie eines einatomigen idealen Gases gegen "
        "die Temperatur: zwei Geraden, die Enthalpie steiler."),
    "s23-fig-uh-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte Achse die "
        "molare Energie von #2 bis #3 Kilojoule pro Mol, gemessen von der inneren Energie bei der "
        "Temperatur null. Beide Geraden beginnen im Ursprung. Die gestrichelte Gerade der inneren "
        "Energie steigt mit der Steigung drei Halbe R und erreicht #4 Kilojoule pro Mol bei #5 K. "
        "Die durchgezogene Gerade der Enthalpie steigt mit der Steigung fünf Halbe R und erreicht "
        "#6 Kilojoule pro Mol. Steigungsdreiecke zwischen #7 und #8 K zeigen Anstiege um #9 und "
        "#10 Kilojoule pro Mol über dieselben #11 K."),
}

TIKZ = {
}
TIKZ_KEEP = []
