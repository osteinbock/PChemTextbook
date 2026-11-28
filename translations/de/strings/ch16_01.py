"""German strings for Section 16.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch16/ch16_01.py; filled by the Chapter 16 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch16_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch16_01_waves.pdf, ch16_01_waves.svg
    "constant": "konstant",
    "#0 wavelength": "#0 Wellenlänge",
    "#0 wavelengths": "#0 Wellenlängen",
    # ch16_01_levels.pdf, ch16_01_levels.svg
    # "Energy, $E$/eV": "Energie, $E$/eV",  (common.py)
}

CSV = {
    # ch16_01_levels.csv
    "Quantum number m sub l": "Quantenzahl m Index l",
    "Electrons in the ground state": "Elektronen im Grundzustand",
    # ch16_01_waves.csv
    "Angle around the ring/degree": "Winkel auf dem Ring/Grad",
}

VALUES = {
    "s161-fig1-alt": "Vier Ringe mit je einer Wellenlinie: Die Linie schließt sich mit null, "
                     "einer, zwei und drei ganzen Wellenlängen auf dem Ring.",
    "s161-fig1-long": (
        "Vier kleine Teilbilder, zwei mal zwei angeordnet, zeigen je einen gepunkteten Kreis, den "
        "Ring, und eine durchgezogene Wellenlinie um ihn, deren Abstand vom Ring proportional zum "
        "Kosinus aus Quantenzahl mal Winkel ist, dem Realteil des Ringzustands zu einem festen "
        "Zeitpunkt. Für die Quantenzahl #0 ist die Linie ein einfacher Kreis knapp außerhalb des "
        "Rings, mit „konstant“ beschriftet. Für #1 wölbt sie sich auf einer Seite nach außen und auf "
        "der anderen nach innen, eine Wellenlänge auf dem Ring. Für #2 hat sie zwei Wellenlängen "
        "und für #3 drei. In jedem Teilbild schließt die Linie nach einem vollen Umlauf glatt an "
        "sich selbst an."),
    "s161-fig2-alt": "Niveauschema des Ringmodells von Benzol: Sechs Elektronen besetzen die "
                     "drei tiefsten Zustände; ein Pfeil zeigt die Stufe von #0 nm zum nächsten "
                     "Paar.",
    "s161-fig2-long": (
        "Die senkrechte Achse zeigt die Energie von #0 bis etwa #1 Elektronenvolt. Ein einzelnes "
        "Niveau bei null gehört zur Quantenzahl #2. Darüber gehören Paare von Niveaus, "
        "nebeneinander gezeichnet, zu den Quantenzahlen plus und minus #3 bei #4 Elektronenvolt, "
        "plus und minus #5 bei #6 und plus und minus #7 bei #8; die Höhen wachsen also mit dem "
        "Quadrat der Quantenzahl. Je zwei Punkte, zwei Elektronen, sitzen auf dem Niveau bei null "
        "und auf jedem Niveau des ersten Paares, sechs insgesamt; dieses Paar ist mit HOMO "
        "beschriftet und das nächste Paar mit LUMO. Ein Pfeil vom ersten zum zweiten Paar ist mit "
        "#9 Elektronenvolt und #10 Nanometern beschriftet, der tiefsten Absorption des Modells."),
}

TIKZ = {
}
TIKZ_KEEP = []
