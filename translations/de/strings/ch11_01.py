"""German strings for Section 11.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch11/ch11_01.py; filled by the Chapter 11 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch11_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch11_01_energy.pdf, ch11_01_energy.svg
    "threshold of\nOH + CH$_4$": "Schwelle von\nOH + CH$_4$",
    "Threshold energy, $E_{\\mathrm{min}}$/(kJ mol$^{-1}$)": "Schwellenenergie, $E_{\\mathrm{min}}$/(kJ mol$^{-1}$)",
    "Fraction of collisions above $E_{\\mathrm{min}}$": "Anteil der Stöße oberhalb von $E_{\\mathrm{min}}$",
    # ch11_01_surface.pdf, ch11_01_surface.svg
    "Distance A–B (B–C bond lengths)": "Abstand A–B (B–C-Bindungslängen)",
    "Distance B–C (B–C bond lengths)": "Abstand B–C (B–C-Bindungslängen)",
    "reactants\nA + BC": "Reaktanten\nA + BC",
    "products AB + C": "Produkte AB + C",
    "plateau:\nall three\napart": "Plateau:\nalle drei\ngetrennt",
    "activated\ncomplex": "Über-\ngangs-\nzustand",
    "activated complex": "Übergangszustand",
    "reactants": "Reaktanten",
    "products": "Produkte",
    "Reaction coordinate": "Reaktionskoordinate",
    "Potential energy": "Potentielle Energie",
}

CSV = {
    # ch11_01_energy.csv
    "Fraction at #0 K": "Anteil bei #0 K",
    # ch11_01_surface.csv
    "Reaction coordinate (model units)": "Reaktionskoordinate (Modelleinheiten)",
    "A–B distance (B–C bond lengths)": "Abstand A–B (B–C-Bindungslängen)",
    "B–C distance (B–C bond lengths)": "Abstand B–C (B–C-Bindungslängen)",
    "Potential energy above the reactant valley (B–C bond energies)":
        "Potentielle Energie über dem Tal der Reaktanten (B–C-Bindungsenergien)",
}

VALUES = {
    "s111-fig1-alt": "Anteil der Stöße über einer Schwellenenergie: Erwärmen von #0 auf #1 Kelvin hebt ihn "
                     "an der Schwelle von OH plus Methan auf das #2-Fache.",
    "s111-fig1-long": (
        "Die waagerechte Achse zeigt die Schwellenenergie von #0 bis #1 Kilojoule pro Mol, die senkrechte "
        "Achse auf logarithmischer Skala von #2 bis #3 den Anteil der Stöße, deren Energie entlang der "
        "Verbindungslinie der Mittelpunkte sie übersteigt. Beide Kurven beginnen bei der Energie null "
        "beim Wert #4 und fallen auf dieser Skala als Geraden ab. Die durchgezogene Linie für #5 K fällt "
        "steil, auf #6 bei #7 Kilojoule pro Mol; die gestrichelte Linie für #8 K fällt weniger steil, "
        "auf #9. Eine gepunktete senkrechte Linie markiert #10 Kilojoule pro Mol, die Schwelle der "
        "Reaktion von OH mit Methan. Dort ist die durchgezogene Linie auf #11 gefallen (ein Kreis) und "
        "die gestrichelte auf #12 (ein Quadrat), das #13-Fache."),
    "s111-fig2-alt": "Höhenlinienkarte einer Modell-Atomübertragung mit gestricheltem Weg über einen Pass; "
                     "die Energie entlang des Wegs ist am Übergangszustand maximal.",
    "s111-fig2-long": (
        "Teilbild (a) ist eine Höhenlinienkarte mit Linien gleicher Energie, mit dem Abstand A–B nach "
        "rechts und dem Abstand B–C nach oben, beide von #0 bis #1 Bindungslängen. Ein langes Tal "
        "verläuft am unteren Rand, wo B und C gebunden sind und A weit entfernt ist (Reaktanten, "
        "A + BC), ein zweites am linken Rand nach oben, wo A und B gebunden sind (Produkte, AB + C). "
        "Der Bereich oben rechts, in dem alle drei Atome getrennt sind, ist ein Plateau #2 "
        "B–C-Bindungsenergie über dem Tal der Reaktanten. Ein gestrichelter Weg kommt entlang des Tals "
        "der Reaktanten herein, knickt ab und verlässt die Karte das Tal der Produkte hinauf. Am Knick "
        "markiert ein Punkt den Übergangszustand, die Passhöhe, #3 Bindungsenergien hoch, wo beide "
        "Abstände #4 Bindungslängen betragen. Teilbild (b) zeigt die Energie entlang des Wegs: Sie "
        "steigt von der Höhe der Reaktanten (gepunktete Linie) zu einem einzigen Maximum am "
        "Übergangszustand und fällt wieder ab."),
}

TIKZ = {
}
TIKZ_KEEP = []
