"""German strings for Section 12.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch12/ch12_02.py; German by the Chapter 12 translator, 2026-11-22.
"cleft height" is "Spaltbreite" (checks/ch12/notes.md, item 4).
Check: python -I translations/de/compute/run_de.py ch12_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch12_02_gauss
    "Distance from the starting layer, $x$/µm": "Abstand von der Ausgangsschicht, $x$/µm",
    "Concentration relative to\nthe peak at #0 s": "Konzentration relativ zum\nMaximum bei #0 s",
    # ch12_02_times
    "#0 year": "#0 Jahr",
    "glutamate, cleft": "Glutamat, Spalt",
    "GFP, cytoplasm": "GFP, Cytoplasma",
    "oxygen,\nwater": ("Sauerstoff,\nWasser", {"x": 4.5e-3}),   # B12: inside the right frame
    "Distance, $x$": "Strecke, $x$",
    "Diffusion time, $t$/s": "Diffusionszeit, $t$/s",
}

CSV = {
    # ch12_02_gauss.csv
    "relative concentration at #0 s": "relative Konzentration bei #0 s",
    "at #0 s": "bei #0 s",
    # ch12_02_times.csv
    "Distance": "Strecke",
    "Time, glutamate in the synaptic cleft": "Zeit, Glutamat im synaptischen Spalt",
    "Time, oxygen in water": "Zeit, Sauerstoff in Wasser",
    "Time, GFP in cytoplasm": "Zeit, GFP im Cytoplasma",
    "#0 days": "#0 Tage",
    "#0 years": "#0 Jahre",
}

VALUES = {
    "s122-fig1-alt": (
        "Drei Glockenprofile von Sauerstoff in Wasser: Von #0 bis #1 s wird die Glocke "
        "je Verzehnfachung der Zeit etwa dreimal so breit; ihr Maximum sinkt."),
    "s122-fig1-long": (
        "Die waagerechte Achse zeigt den Abstand von der Ausgangsschicht von #0 bis #1 Mikrometer, "
        "die senkrechte die Konzentration relativ zum Maximum bei #2 s, von #3 bis #4. Alle drei "
        "Kurven sind symmetrische Glocken mit der Mitte bei null, berechnet für einen "
        "Diffusionskoeffizienten von #5 × 10⁻⁹ Quadratmetern pro Sekunde. Die durchgezogene Kurve "
        "bei #6 s ist eine schmale Spitze der Höhe #7 mit Punkten bei ±#8 Mikrometern, ihrer "
        "quadratisch gemittelten Breite. Die gestrichelte Kurve bei #9 s hat die Höhe #10 und "
        "Punkte bei ±#11 Mikrometern. Die strichpunktierte Kurve bei #12 s hat die Höhe #13 und "
        "Punkte bei ±#14 Mikrometern; bei ±#15 Mikrometern beträgt sie noch etwa #16 Prozent ihres "
        "eigenen Maximums."),
    "s122-fig2-alt": (
        "Diffusionszeit gegen Strecke, doppelt-logarithmisch: Geraden der Steigung #0; synaptischer "
        "Spalt: unter einer Mikrosekunde; ein Zentimeter Wasser: Stunden."),
    "s122-fig2-long": (
        "Die waagerechte Achse zeigt die Strecke von #0 Nanometern bis #1 Meter, die senkrechte "
        "die Diffusionszeit von 10⁻⁸ bis 10¹¹ Sekunden, beide logarithmisch. Gepunktete "
        "waagerechte Linien markieren #2 Mikrosekunde, #3 Sekunde, #4 Stunde und #5 Jahr. Drei "
        "Geraden mit der Steigung #6 geben t = x²/2D wieder. Die durchgezogene Gerade für Glutamat "
        "im synaptischen Spalt (D = #7 × 10⁻¹⁰ Quadratmeter pro Sekunde) trägt einen Kreis bei der "
        "Spaltbreite von #8 Nanometern, bei #9 Mikrosekunden. Die gestrichelte Gerade für "
        "Sauerstoff in Wasser (D = #10 × 10⁻⁹) trägt Quadrate bei #11 Mikrometern (#12 "
        "Millisekunden) und bei #13 Zentimeter (#14 Stunden). Die strichpunktierte Gerade für GFP "
        "im Cytoplasma (D = #15 × 10⁻¹¹) liegt am höchsten und trägt ein Dreieck bei #16 "
        "Mikrometern (#17 Sekunden). Für #18 Meter braucht Sauerstoff #19 Jahre."),
}

TIKZ = {
}
TIKZ_KEEP = []
