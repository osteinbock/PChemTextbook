"""German strings for Section 13.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch13/ch13_03.py; German filled by the Chapter 13 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch13_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch13_03_levels.pdf, ch13_03_levels.svg
    "limit": "Grenze",
    "Energy above the level $n$ = #0, ($E_n-E_2$)/eV": "Energie über dem Niveau $n$ = #0, ($E_n-E_2$)/eV",
    # ch13_03_solids.pdf, ch13_03_solids.svg
    "Heat capacity over #0$R$, $C_{p,\\mathrm{m}}/3R$": "Wärmekapazität durch #0$R$, $C_{p,\\mathrm{m}}/3R$",
    "lead": "Blei",
    "copper": "Kupfer",
    "graphite": "Graphit",
    "classical value": "klassischer Wert",
}

CSV = {
    # ch13_03_levels.csv
    "Level n": "Niveau n",
    "Energy above n = 2/eV (computed from the fit)": "Energie über n = 2/eV (aus der Anpassung berechnet)",
    "Wavelength of the line from n to 2/nm (measured in air)":
        "Wellenlänge der Linie von n nach 2/nm (in Luft gemessen)",
    # ch13_03_levels.csv (body)
    "limit": "Grenze",
    # ch13_03_solids.csv
    "Solid": "Festkörper",
    "Cp,m/(J K-1 mol-1) (measured, JANAF)": "Cp,m/(J K-1 mol-1) (gemessen, JANAF)",
    "Cp,m/3R (measured)": "Cp,m/3R (gemessen)",
    "Einstein CV,m/3R (computed)": "Einstein-CV,m/3R (berechnet)",
    # ch13_03_solids.csv (body)
    "graphite": "Graphit",
    "copper": "Kupfer",
    "lead": "Blei",
}

VALUES = {
    "s133-nlines-W": "Sieben",
    "s133-nlines-w": "sieben",
    "s133-ncomp-w": "drei",
    "s133-nfit-cu-w": "vier",
    "s133-p5-nmore-w": "sechs",
    "s133-fig-lev-alt": (
        "Niveaudiagramm des Wasserstoffs: Sieben Pfeile abwärts von den Niveaus n = #0 bis "
        "#1 enden alle auf n = #2; die Niveaus rücken zur Grenze zusammen."),
    "s133-fig-lev-long": (
        "Die senkrechte Achse gibt die Energie über dem Niveau n = #0 an, von #1 bis etwa #2 "
        "Elektronenvolt. Waagerechte Linien markieren die Niveaus n = #3 bei #4, n = #5 bei #6, "
        "n = #7 bei #8, n = #9 bei #10, n = #11 bei #12, n = #13 bei #14, n = #15 bei #16 und "
        "n = #17 bei #18 Elektronenvolt, und eine gestrichelte Linie markiert die Grenze bei #19. "
        "Die Abstände benachbarter Niveaus werden nach oben hin kleiner. Sieben Pfeile, je einer "
        "von jedem Niveau n = #20 bis #21, zeigen nach unten auf das Niveau n = #22 und sind mit "
        "den gemessenen Wellenlängen der Linien beschriftet: #23, #24, #25, #26, #27, #28 und #29 "
        "Nanometer. Der längste Pfeil gehört zur kürzesten Wellenlänge. Das Niveau n = #30 ist das "
        "untere Niveau jeder gezeigten Linie, nicht das tiefste Niveau des Atoms."),
    "s133-fig-sol-alt": (
        "Wärmekapazität durch 3R gegen die Temperatur: Blei liegt ab #1 K nahe #0, Kupfer "
        "erreicht den Wert nahe #2 K, Graphit erst nahe #3 K."),
    "s133-fig-sol-long": (
        "Die waagerechte Achse gibt die Temperatur auf logarithmischer Skala von #0 bis #1 Kelvin "
        "an; die senkrechte Achse gibt die gemessene molare Wärmekapazität bei konstantem Druck, "
        "geteilt durch 3R, von #2 bis #3 an, mit einer gepunkteten Linie bei #4, dem klassischen "
        "Wert. Blei (gefüllte Dreiecke) liegt bei #6 Kelvin bei #5 und steigt leicht über #7, auf "
        "#8 bei #9 Kelvin. Kupfer (offene Quadrate) steigt von #10 bei #11 Kelvin auf #12 bei #13 "
        "Kelvin und #14 bei #15 Kelvin. Graphit (offene Kreise) steigt von #16 bei #17 Kelvin über "
        "#18 bei #19 Kelvin und #20 bei #21 Kelvin auf #22 bei #23 Kelvin. Die beiden Kurven sind "
        "nach Einsteins Modell berechnet. Eine gestrichelte Kurve mit einer Einstein-Temperatur "
        "von #24 Kelvin folgt den Kupferpunkten von #25 bis #26 Kelvin, und eine durchgezogene "
        "Kurve mit #27 Kelvin folgt den Graphitpunkten nahe Raumtemperatur, fällt aber bei #29 "
        "Kelvin auf #28, weit unter den gemessenen Punkt."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
