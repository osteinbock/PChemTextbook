"""German strings for Section 19.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch19/ch19_03.py; German by the Chapter 19 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch19_03
"""
from common import TODO  # noqa: F401

FIG = {
}

CSV = {
    "Orbital that lost the electron": "Orbital, das das Elektron verloren hat",
    "Energy to reach the ion state/eV": "Energie bis zum Ionenzustand/eV",
    "#0πu (lower of two states)": "#0πu (tieferer von zwei Zuständen)",
    "#0πu (upper of two states)": "#0πu (höherer von zwei Zuständen)",
    "#0σg (lower of two states)": "#0σg (tieferer von zwei Zuständen)",
}

VALUES = {
    # „mit … der Bindungsordnung null“ (19.3, Kurzbeispiel)
    "s193-bo-ne2": "null",
    # „und ein Elektron ist ungepaart“ (Lösung Ü, Superoxid)
    "s193-unp-o2m-w": "ein",
    # „der Bindungsordnung 2 und keinen ungepaarten Elektronen“ (Lösung Ü, C2)
    "s193-unp-c2-w": "keinen",
    # „was zwei ungepaarte Elektronen … ergibt“ (Lösung Ü, C2)
    "s193-unp-c2-unmixed-w": "zwei",
    "s193-fig-pes-alt": (
        "Ionisierungsenergien als Niveaus: N₂ gibt am leichtesten ein σ-Elektron ab, O₂ weit "
        "leichter ein antibindendes π-Elektron."),
    "s193-fig-pes-long": (
        "Waagerechte Niveaus an einer senkrechten Achse der Ionisierungsenergie von #0 eV oben bis "
        "#1 eV unten, sodass die am festesten gebundenen Elektronen am tiefsten erscheinen. Links "
        "N₂: drei Niveaus, bei #2 eV (Elektron aus #3σg entfernt), #4 eV (aus #5πu) und #6 eV "
        "(aus #7σu). Rechts O₂: vier Niveaus, bei #8 eV (aus #9πg), zwei bei #10 und #11 eV "
        "(beide aus #12πu) und #13 eV (aus #14σg). In N₂ ist ein #15σg-Elektron leichter zu "
        "entfernen als ein #16πu-Elektron, in O₂ schwerer. Die erste Ionisierungsenergie von O₂ "
        "liegt um #17 eV unter der von N₂."),
}

TIKZ = {
    "ch19_03_mo": [
        ("{Energy (schematic)}", "{Energie (schematisch)}"),
    ],
}
TIKZ_KEEP = []
