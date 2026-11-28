"""German strings for Section 20.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch20/ch20_02.py; German filled by the Chapter 20 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch20_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch20_02_det.pdf, ch20_02_det.svg
    "Reduced energy, $x$ = ($E$ − α)/β": "Reduzierte Energie, $x$ = ($E$ − α)/β",
    "Determinant/β⁴": "Determinante/β⁴",
    "antibonding": "antibindend",
    "bonding": "bindend",
    # ch20_02_rings.pdf, ch20_02_rings.svg
    "benzene\n#0 π electrons": "Benzol\n#0 π-Elektronen",
    "cyclobutadiene\n#0 π electrons": "Cyclobutadien\n#0 π-Elektronen",
    "Energy, ($E$ − α)/|β|": "Energie, ($E$ − α)/|β|",
}

CSV = {
    # ch20_02_det.csv
    "Determinant/β⁴ = x⁴ − 3x² + #0": "Determinante/β⁴ = x⁴ − 3x² + #0",
    # ch20_02_rings.csv
    "Number of orbitals": "Zahl der Orbitale",
    "Electrons": "Elektronen",
    # ch20_02_rings.csv (body)
    "cyclobutadiene": "Cyclobutadien",
}

VALUES = {
    "s202-fig1-alt": "Auftragung der Säkulardeterminante des Butadiens gegen die reduzierte "
                     "Energie x: Die Kurve geht viermal durch null, bei den vier Orbitalenergien.",
    "s202-fig1-long":
        "Die waagerechte Achse zeigt die reduzierte Energie x = (E − α)/β von #0 bis #1; positive "
        "Werte von x sind bindend, weil β negativ ist. Die senkrechte Achse zeigt die Determinante "
        "geteilt durch β⁴, also x⁴ − 3x² + #2, von #3 bis #4. Eine dünne gepunktete Linie markiert "
        "die Null. Die Kurve ist symmetrisch zu x = #5: Sie hat bei x = #7 den Wert #6, sinkt nahe "
        "x = ±#9 auf #8 und steigt jenseits davon steil an. Offene Kreise markieren ihre vier "
        "Nullstellen bei x = #10, #11, #12 und #13, den Energien α ± #14β und α ± #15β der vier "
        "π-Orbitale des Butadiens, jede unter der Achse beschriftet. An jeder Nullstelle wechselt "
        "die Determinante das Vorzeichen.",
    "s202-fig2-alt": "Hückel-Niveauschemata: Die sechs π-Elektronen des Benzols füllen drei "
                     "bindende Orbitale, die letzten zwei des Cyclobutadiens ein nichtbindendes Paar.",
    "s202-fig2-long":
        "Die senkrechte Achse zeigt die Orbitalenergie relativ zu α in Einheiten von |β|, von #0 bis "
        "#1, mit den bindenden Niveaus unter der gepunkteten Linie bei α. Benzol, links, hat ein "
        "Niveau bei #2, ein entartetes Paar bei #3, ein entartetes Paar bei +#4 und ein Niveau bei "
        "+#5; seine sechs Elektronen, als gepaarte Pfeile nach oben und unten gezeichnet, füllen "
        "das Niveau bei #6 und das Paar bei #7. Cyclobutadien, rechts, hat ein Niveau bei #8, ein "
        "entartetes Paar bei #9 und ein Niveau bei +#10; zwei gepaarte Elektronen füllen das Niveau "
        "bei #11, und die beiden anderen besetzen die zwei nichtbindenden Orbitale bei #12. Sie sind "
        "je eines in jedem Orbital mit parallelen Spins gezeichnet, wie die Hundsche Regel sie "
        "anordnen würde; das Modell selbst legt ihre Spins nicht fest.",
}

TIKZ = {
}
TIKZ_KEEP = []
