"""German strings for Section 14.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch14/ch14_04.py; German by the Chapter 14 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch14_04
"""
from common import TODO  # noqa: F401

FIG = {
    # ch14_04_packets
    "Position, $x$/nm": "Ort, $x$/nm",
    "Probability density,\n$|\\psi|^2$/nm$^{-1}$": "Wahrscheinlichkeitsdichte,\n$|\\psi|^2$/nm$^{-1}$",
    "Momentum, $p$/(10$^{-24}$ kg m s$^{-1}$)": "Impuls, $p$/(10$^{-24}$ kg m s$^{-1}$)",
    "Probability density per unit\nmomentum/(10$^{24}$ kg$^{-1}$ m$^{-1}$ s)":
        "Wahrscheinlichkeitsdichte\ndes Impulses/(10$^{24}$ kg$^{-1}$ m$^{-1}$ s)",
}

CSV = {
    # ch14_04_packets.csv
    "|ψ|²/nm⁻¹ for σ = #0 nm": "|ψ|²/nm⁻¹ für σ = #0 nm",
    "density per 10⁻²⁴ kg m s⁻¹ for σ = #0 nm": "Dichte pro 10⁻²⁴ kg m s⁻¹ für σ = #0 nm",
}

VALUES = {
    "s144-fig1-alt":
        "Zwei Diagramme: Das gaußförmige Paket, das im Ort halb so breit ist, ist im Impuls "
        "doppelt so breit.",
    "s144-fig1-long":
        "Teilbild (a) zeigt die gegen den Ort aufgetragene Wahrscheinlichkeitsdichte, von #0 bis "
        "#1 nm, für zwei gaußförmige Wellenfunktionen. Das Paket der Breite #2 nm (durchgezogene "
        "Linie) erreicht ein Maximum von #3 pro Nanometer; das Paket der Breite #4 nm "
        "(gestrichelte Linie) ist doppelt so breit und erreicht ein Maximum von #5 pro Nanometer. "
        "Teilbild (b) zeigt die Wahrscheinlichkeitsdichte des Impulses, von #6 bis #7 in "
        "Einheiten von 10⁻²⁴ kg m s⁻¹, für dieselben beiden Zustände. Hier ist die Reihenfolge "
        "umgekehrt: Das schmale Paket ergibt die breite, flache Kurve mit einer Unschärfe von #8, "
        "das breite Paket die schmale, hohe Kurve mit einer Unschärfe von #9, in denselben "
        "Einheiten. Punkte markieren auf jeder Kurve den Abstand einer Unschärfe zu beiden Seiten "
        "der Mitte. Für beide Zustände ist das Produkt der beiden Unschärfen gleich, nämlich die "
        "Hälfte der reduzierten Planck-Konstante.",
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
