"""German strings for Section 19.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch19/ch19_02.py; German by the Chapter 19 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch19_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch19_02_curves
    "large set of functions": "großer Basissatz",
    "bonding": "bindend",
    "antibonding": "antibindend",
    "Energy relative to H + H$^+$, $(V-E_\\mathrm{1s})$/eV":
        "Energie bezogen auf H + H$^+$,\n$(V-E_\\mathrm{1s})$/eV",
    # ch19_02_orbitals
    "Density, ψ$^2$/$a_0^{-3}$": "Dichte, ψ$^2$/$a_0^{-3}$",
    "Difference/$a_0^{-3}$": "Differenz/$a_0^{-3}$",
    "bonding\norbital": "bindendes\nOrbital",
    "average of the two\natomic densities": "Mittelwert der beiden\natomaren Dichten",
    "bonding density\nminus the average": "bindende Dichte\nminus Mittelwert",
    "antibonding\norbital": "antibindendes\nOrbital",
    "node": "Knoten",
    "Position along the internuclear axis, $x$/pm": "Ort entlang der Kernverbindungsachse, $x$/pm",
}

CSV = {
    "Internuclear distance/pm": "Kernabstand/pm",
    "Bonding curve/eV": "Bindende Kurve/eV",
    "Antibonding curve/eV": "Antibindende Kurve/eV",
    "Minimum from a large set of functions/eV": "Minimum mit einem großen Basissatz/eV",
    "Position/pm": "Ort/pm",
    "Bonding density/a₀⁻³": "Bindende Dichte/a₀⁻³",
    "Antibonding density/a₀⁻³": "Antibindende Dichte/a₀⁻³",
    "Average atomic density/a₀⁻³": "Mittlere atomare Dichte/a₀⁻³",
    "Bonding minus average/a₀⁻³": "Bindend minus Mittelwert/a₀⁻³",
}

VALUES = {
    "s192-f1-alt": (
        "Diagramm der Energie gegen den Kernabstand: Die bindende Kurve hat nahe #0 pm eine flache "
        "Mulde; die antibindende bleibt über null."),
    "s192-f1-long": (
        "Die waagerechte Achse zeigt den Kernabstand von #0 bis #1 pm, die senkrechte die Energie, "
        "bezogen auf ein Wasserstoffatom und ein getrenntes Proton, von #2 bis #3 eV. Beide Kurven "
        "sind mit dem Zwei-Orbital-Modell berechnet. Die durchgezogene bindende Kurve beginnt bei "
        "#4 eV bei #5 pm, fällt bei etwa #6 pm unter null, erreicht bei #8 pm ein Minimum von "
        "#7 eV und steigt langsam gegen null an; bei #10 pm liegt sie bei #9 eV. Die gestrichelte "
        "antibindende Kurve tritt nahe #12 pm bei #11 eV in das Diagramm ein und fällt ohne "
        "Minimum stetig gegen null; bei #14 pm liegt sie noch #13 eV über null. Ein Punkt bei "
        "#15 pm und #16 eV markiert das Minimum einer Rechnung mit einem großen Basissatz, "
        "tiefer und weiter innen als das Minimum der bindenden Kurve."),
    "s192-f2-alt": (
        "Drei Diagramme der Dichte entlang der Bindungsachse: Das bindende Orbital "
        "gewinnt Dichte zwischen den Kernen, das antibindende hat einen Knoten."),
    "s192-f2-long": (
        "Alle drei Teilbilder haben dieselbe waagerechte Achse, den Ort entlang der "
        "Kernverbindungsachse von #0 bis #1 pm, mit den Kernen A und B bei #2 und #3 pm, für einen "
        "Kernabstand von #4 pm. Die Dichten sind in Einheiten des Kehrwerts der dritten Potenz des "
        "Bohrschen Radius angegeben. Die Teilbilder (a) und (c) reichen von #5 bis #6 und zeigen "
        "als strichpunktierte Linie den Mittelwert der Dichten der beiden 1s-Orbitale des "
        "Wasserstoffs, der an jedem Kern sein Maximum von #7 erreicht und in der Mitte auf #8 "
        "fällt. In Teilbild (a) beträgt die durchgezogene bindende Dichte #9 an den Kernen und "
        "#10 in der Mitte, nahe am Mittelwert. Teilbild (b), von #11 bis #12, zeigt die bindende "
        "Dichte minus den Mittelwert: etwa #13 an jedem Kern und #14 in der Mitte, positiv bis "
        "etwa #15 pm um die Mitte. In Teilbild (c) ist die gestrichelte antibindende Dichte an den "
        "Kernen mit #16 größer als der Mittelwert und fällt in der Mitte, am Knoten, auf null. "
        "Fern von den Kernen fallen alle Kurven gegen null."),
}

TIKZ = {
}
TIKZ_KEEP = []
