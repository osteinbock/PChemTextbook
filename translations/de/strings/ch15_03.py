"""German strings for Section 15.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch15/ch15_03.py; German by the Chapter 15 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch15_03
"""
from common import TODO  # noqa: F401

FIG = {
    "Scaled displacement, $y$": "Skalierte Auslenkung, $y$",
    "Energy, $E$/ħω": "Energie, $E$/ħω",
    "potential energy": "potentielle Energie",
    "Probability density": "Wahrscheinlichkeitsdichte",
    "quantum,\n$v$ = #0": "quanten-\nmechanisch,\n$v$ = #0",
    "classical": "klassisch",
    "forbidden": "verboten",
    "quantum, $v$ = #0": "quantenmechanisch, $v$ = #0",
}

CSV = {
    "classical, E = ħω/#0": "klassisch, E = ħω/#0",
    "classical, E = #0ħω": "klassisch, E = #0ħω",
    "ψ#0 (normalized)": "ψ#0 (normiert)",
}

VALUES = {
    "s153-fig1-alt": (
        "Energieniveaudiagramm: fünf äquidistante Niveaus in einer parabolischen Mulde, jedes "
        "mit einer Wellenfunktion, die über die Parabel hinausreicht."),
    "s153-fig1-long": (
        "Die waagerechte Achse ist die skalierte Auslenkung y von #0 bis #1, die senkrechte die "
        "Energie in Einheiten von ħω von #2 bis #3. Eine gestrichelte Parabel, die potentielle "
        "Energie y²/#4, steigt von null in der Mitte an. Waagerechte Linien bei #5; #6; #7; #8 "
        "und #9 markieren die Niveaus v = #10 bis #11; jede endet an der Parabel, an den "
        "klassischen Umkehrpunkten y = ±#12; ±#13; ±#14; ±#15 und ±#16, die durch Punkte markiert "
        "sind. Auf jedem Niveau zeigt eine durchgezogene Kurve die Wellenfunktion dieses Niveaus, "
        "mit dem Niveau als Grundlinie gezeichnet. Die Höhe jeder Kurve ist in willkürlichem "
        "Maßstab gezeichnet, unabhängig von der Energieachse. Die Kurve für v = #17 ist eine "
        "einzelne Glocke; jede höhere Kurve kreuzt ihre Grundlinie einmal mehr, bis zu #18-mal "
        "für v = #19. Jede Kurve setzt sich ein kurzes Stück außerhalb der Parabel fort, bevor "
        "sie abklingt."),
    "s153-fig2-alt": (
        "Zwei Dichtediagramme: Der Grundzustand ist in der Mitte am dichtesten, wo eine "
        "klassische Feder am seltensten ist; bei v = #0 stimmen beide im Mittel überein."),
    "s153-fig2-long": (
        "Beide Teilbilder zeigen die Wahrscheinlichkeitsdichte gegen die skalierte Auslenkung y. "
        "Teilbild (a), von y = #0 bis #1: Die durchgezogene quantenmechanische Dichte des "
        "Grundzustands ist eine Glocke mit ihrem Maximum von #2 in der Mitte; die gestrichelte "
        "klassische Dichte für dieselbe Energie ist in der Mitte am kleinsten, #3, und wächst zu "
        "den Umkehrpunkten bei y = ±#4, die gepunktete Linien markieren, über alle Grenzen. Die "
        "schattierten Bereiche jenseits davon, in die eine klassische Feder dieser Energie nicht "
        "gelangen kann, enthalten #5 Prozent der quantenmechanischen Wahrscheinlichkeit. "
        "Teilbild (b), von y = #6 bis #7, zeigt v = #8: Die durchgezogene quantenmechanische "
        "Dichte schwingt mit #9 Maxima zwischen den Umkehrpunkten bei y = ±#10, am kleinsten nahe "
        "der Mitte und am größten nahe den Umkehrpunkten, und die gestrichelte klassische Kurve "
        "verläuft mitten durch die Schwingungen. Nur #11 Prozent der quantenmechanischen "
        "Wahrscheinlichkeit liegen jenseits der Umkehrpunkte."),
}

TIKZ = {
}
TIKZ_KEEP = []
