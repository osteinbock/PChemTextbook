"""German strings for Section 1.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch01/ch01_03.py; filled by the Chapter 1 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch01_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch01_03_z_p.pdf, ch01_03_z_p.svg
    "ideal gas": "ideales Gas",
    "carbon dioxide, #0 K": "Kohlenstoffdioxid, #0 K",
    "helium": "Helium",
    # term base: compression factor = Realgasfaktor (common.py has "Kompressionsfaktor")
    "Compression factor, $Z$": "Realgasfaktor, $Z$",
}

CSV = {
    # ch01_03_b_t.csv
    "Nitrogen, B/(cm3 mol-1)": "Stickstoff, B/(cm3 mol-1)",
    "Argon, B/(cm3 mol-1)": "Argon, B/(cm3 mol-1)",
    # ch01_03_z_p.csv
    "Carbon dioxide #0 K, Z": "Kohlenstoffdioxid #0 K, Z",
    "Methane #0 K, Z": "Methan #0 K, Z",
    "Nitrogen #0 K, Z": "Stickstoff #0 K, Z",
    "Helium #0 K, Z": "Helium #0 K, Z",
}

VALUES = {
    "s13-fig-z-alt": "Realgasfaktor gegen Druck: Kohlenstoffdioxid und Methan sinken weit unter #0, "
                     "Stickstoff kaum, Helium steigt von Anfang an über #1.",
    "s13-fig-z-long": "Die waagerechte Achse zeigt den Druck von #0 bis #1 bar, die senkrechte Achse den "
                      "Realgasfaktor von #2 bis #3. Eine gepunktete waagerechte Linie markiert Z = #4, das "
                      "ideale Gas. Jede Kurve verbindet Werte im Abstand von #5 bar, durch Symbole markiert, "
                      "und alle vier beginnen bei #6. Die durchgezogene Kurve für Kohlenstoffdioxid bei #7 K "
                      "fällt steil auf #8 bei #9 bar und steigt dann auf #10 bei #11 bar. Die gestrichelte "
                      "Kurve für Methan bei #12 K fällt auf #13 bei #14 bar, kreuzt nahe #16 bar den Wert #15 "
                      "und erreicht #17. Die strichpunktierte Kurve für Stickstoff sinkt nur auf #18 und "
                      "steigt auf #19. Die gepunktete Kurve für Helium steigt fast geradlinig auf #20.",
    "s13-fig-b-alt": "Zweiter Virialkoeffizient gegen Temperatur: Für Stickstoff und Argon steigt B von stark "
                     "negativen Werten an und wird bei der Boyle-Temperatur null.",
    "s13-fig-b-long": "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte Achse den "
                      "zweiten Virialkoeffizienten von #2 bis #3 Kubikzentimetern pro Mol. Eine gepunktete "
                      "waagerechte Linie markiert B = #4. Beide Kurven steigen bei tiefer Temperatur steil an "
                      "und flachen bei hoher Temperatur ab. Die durchgezogene Kurve mit Kreisen für Stickstoff "
                      "verläuft von #5 bei #6 K bis #7 bei #8 K und geht bei #9 K durch null. Die gestrichelte "
                      "Kurve mit Quadraten für Argon liegt bei jeder Temperatur darunter, verläuft von #10 bis "
                      "#11 und geht bei #12 K durch null.",
}

TIKZ = {
    "ch01_03_potential": [
        ("{distance between centers}", "{Abstand der Mittelpunkte}"),
        ("{potential energy of the pair}", "{potentielle Energie des Paares}"),
        ("{zero: far apart}", "{null: weit entfernt}"),
        ("{repulsion:\\\\electron clouds overlap}", "{Abstoßung:\\\\Elektronenwolken überlappen}"),
        ("{attraction: dispersion and\\\\dipole forces}", "{Anziehung: Dispersions-\\\\und Dipolkräfte}"),
        # OS 2026-11-23: label and stick closer to the curve (farther left)
        ("\\draw[lead] (1.85,-0.75) -- (2.15,-1.35)", "\\draw[lead] (1.6,-0.8) -- (1.85,-1.35)"),
        ("{bottom of the well}", "{Boden der Potentialmulde}"),
    ],
}
TIKZ_KEEP = []
