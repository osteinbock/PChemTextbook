"""German strings for Section 6.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch06/ch06_02.py; German filled by the Chapter 6 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch06_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib) ----
FIG = {
    # ch06_02_mu_t, ch06_02_three, ch06_02_lowp
    # all three figures show water: Eis, Wasser, Dampf ("Flüssigkeit" crossed the line in _three)
    # B7 (book build): in _three, left of the crossing and below the band
    "liquid": ("Wasser", {"only": "ch06_02_three", "dx": -20, "dy": -0.6}),
    "ice": "Eis",
    "Chemical potential,\n$\\mu_\\mathrm{H_2O}$/(kJ mol$^{-1}$)":
        "Chemisches Potential,\n$\\mu_\\mathrm{H_2O}$/(kJ mol$^{-1}$)",
    "vapor": "Dampf",
    # ch06_02_lowp
    "ice and liquid\nequal": "Eis und Wasser\ngleich",
}

# ---- CSV cells with English words ----
CSV = {
    "Ice, chemical potential/(kJ mol−1)": "Eis, chemisches Potential/(kJ mol−1)",
    "Liquid, chemical potential/(kJ mol−1)": "Flüssigkeit, chemisches Potential/(kJ mol−1)",
    "Vapor, chemical potential/(kJ mol−1)": "Dampf, chemisches Potential/(kJ mol−1)",
    "not plotted": "nicht dargestellt",
}

# ---- alt texts, long descriptions, word values ----
VALUES = {
    "s62-fig1-alt": "Zwei Diagramme des chemischen Potentials von Wasser gegen T: Eis und "
                    "Flüssigkeit schneiden sich bei #0 K, Flüssigkeit und Dampf bei #1 K.",
    "s62-fig1-long": (
        "Teilbild a zeigt Temperaturen von #0 bis #1 K und chemische Potentiale von #2 bis #3 kJ "
        "pro Mol, mit flüssigem Wasser an seinem Normalschmelzpunkt als Nullpunkt. Zwei nahezu "
        "geradlinige Kurven fallen von links nach rechts und schneiden sich bei #4 K. Die gestrichelte "
        "Linie für Eis fällt um #5 J pro Mol und Kelvin, die durchgezogene für die Flüssigkeit um "
        "#6; bei #7 K liegt Eis #8 J pro Mol unter der Flüssigkeit, bei #9 K die Flüssigkeit #10 J "
        "pro Mol unter dem Eis. Teilbild b zeigt #11 bis #12 K und #13 bis #14 kJ pro Mol. Die "
        "durchgezogene Linie für die Flüssigkeit fällt um etwa #15 J pro Mol und Kelvin, die "
        "strichpunktierte für den Dampf um etwa #16, und sie schneiden sich bei #17 K. Ein blasses "
        "Band folgt in jedem Teilbild der jeweils untersten Linie."),
    "s62-fig0-alt": "Chemische Potentiale von Eis, flüssigem Wasser und Wasserdampf gegen die "
                    "Temperatur bei #0 atm: erst liegt Eis am tiefsten, dann die Flüssigkeit, dann "
                    "der Dampf.",
    "s62-fig0-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte das chemische "
        "Potential von #2 bis #3 kJ pro Mol, mit flüssigem Wasser an seinem Normalschmelzpunkt als "
        "Nullpunkt. Alle drei Linien fallen von links nach rechts. Die strichpunktierte Linie für "
        "den Dampf fällt am steilsten, von #4 kJ pro Mol am linken Rand auf #5 am rechten. Die "
        "durchgezogene Linie für die Flüssigkeit fällt von #6 auf #7, die gestrichelte für Eis, die "
        "flachste, von #8 auf #9. Eis und Flüssigkeit schneiden sich bei #10 K, Flüssigkeit und "
        "Dampf bei #11 K; beide Schnittpunkte sind durch Punkte markiert. Ein blasses Band folgt "
        "der jeweils untersten Linie: Eis unterhalb von #12 K, Flüssigkeit zwischen den "
        "Schnittpunkten, Dampf oberhalb von #13 K."),
    "s62-fig2-alt": "Chemisches Potential von Wasser gegen T bei #0 Pa: Die Dampflinie schneidet "
                    "die Eislinie bei #1 K; die Flüssigkeit liegt nie am tiefsten.",
    "s62-fig2-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte das chemische "
        "Potential von #2 bis #3 kJ pro Mol, mit flüssigem Wasser an seinem Tripelpunkt als "
        "Nullpunkt. Die gestrichelte Linie für Eis und die durchgezogene für die Flüssigkeit fallen "
        "flach und dicht beieinander und schneiden sich bei #4 K. Die strichpunktierte Linie für "
        "den Dampf fällt etwa #5-mal so steil wie die Eislinie. Sie schneidet die Eislinie bei "
        "#6 K, und bei #7 K liegt sie #8 kJ pro Mol unter dem Punkt, an dem sich Eis und "
        "Flüssigkeit treffen. Die Flüssigkeitslinie trifft die Dampflinie bei #9 K, wo das Eis noch "
        "tiefer liegt; die Flüssigkeit liegt also nie am tiefsten. Ein blasses Band folgt der "
        "jeweils untersten Linie: Eis unterhalb des Schnittpunkts, Dampf oberhalb."),
}

TIKZ = {
}
TIKZ_KEEP = []
