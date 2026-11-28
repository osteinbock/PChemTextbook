"""German strings for Section 20.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch20/ch20_03.py; German filled by the Chapter 20 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch20_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch20_03_scf.pdf, ch20_03_scf.svg
    "tolerance, $10^{-6}$ $E_\\mathrm{h}$": "Toleranz, $10^{-6}$ $E_\\mathrm{h}$",
    "Round of the iteration": "Runde der Iteration",
    "Size of the change in energy\nfrom the previous round/$E_\\mathrm{h}$":
        "Betrag der Energieänderung\ngegenüber der vorigen Runde/$E_\\mathrm{h}$",
    # ch20_03_sto.pdf, ch20_03_sto.svg
    "Function value": "Funktionswert",
    "Slater, e$^{-r}$": ("Slater, e$^{-r}$", {"fontsize": 6.5}),
    # B13 (book build): two lines each, inside the frame of panel (a)
    "#0 Gaussian": ("#0 Gauß-\nFunktion", {"fontsize": 6, "linespacing": 0.9}),
    "#0 Gaussians": ("#0 Gauß-\nFunktionen", {"fontsize": 6, "linespacing": 0.9}),
}

CSV = {
    # ch20_03_scf.csv
    "Round": "Runde",
    "Energy/hartree": "Energie/Hartree",
    "Size of the change from the previous round/millihartree":
        "Betrag der Änderung gegenüber der vorigen Runde/Millihartree",
    # ch20_03_sto.csv
    "Slater exp(-r)": "Slater exp(-r)",
    "#0 Gaussian fit": "Anpassung mit #0 Gauß-Funktion(en)",
}

VALUES = {
    "s203-he-Nbestw": "acht",
    "s203-it-Nw": "vier",
    "s203-p5-sign-1b1": "tief",
    "s203-p5-sign-3a1": "tief",
    "s203-p5-sign-1b2": "tief",
    "s203-p5-sign-2a1": "hoch",
    "s203-fig1-alt": "Auftragung auf logarithmischer Achse: Die Änderung der Energie des Heliums "
                     "von Runde zu Runde der Iteration schrumpft um einen fast konstanten Faktor.",
    "s203-fig1-long":
        "Die waagerechte Achse zeigt die Runde der Iteration, von #0 bis #1; die senkrechte Achse "
        "zeigt auf logarithmischer Skala, um wie viel die Energie des Heliums in einer Basis aus "
        "vier Gauß-Funktionen gegenüber der vorigen Runde gefallen ist, in Hartree. Runde #2 senkt "
        "die Gesamtenergie des Heliums um #3 Millihartree unter den Wert, den das Anfangsorbital "
        "ergibt, das Orbital eines einzelnen Elektrons ohne Abstoßung. Die Punkte liegen nahezu auf einer Geraden, jeder etwa beim #4-Fachen "
        "des vorigen, sodass jede Runde etwa eine Dezimalstelle gewinnt. Eine gepunktete waagerechte "
        "Linie markiert die Toleranz von einem Mikrohartree; der Punkt der Runde #5 liegt darüber "
        "und der Punkt der Runde #6 darunter, wo eine Iteration mit dieser Toleranz anhalten würde; "
        "die späteren Punkte zeigen, wie die Iteration weiter konvergiert. Die konvergierte Energie "
        "beträgt #7 Hartree.",
    "s203-fig2-alt": "Zwei Auftragungen einer Slater-Funktion und ihrer Gauß-Anpassungen: Drei "
                     "Gauß-Funktionen folgen ihr eng, aber nur sie hat am Kern eine Spitze.",
    "s203-fig2-long":
        "Teil (a) trägt Funktionswerte von #0 bis #1 gegen den Abstand vom Kern von #2 bis #3 "
        "Bohrschen Radien auf; Teil (b) vergrößert den Bereich von #4 bis #5 Bohrschen Radien. Die "
        "durchgezogene Linie ist die 1s-Slater-Funktion e hoch minus r, die bei #6 mit einer Spitze "
        "beginnt und exponentiell abfällt. Die gestrichelte, die strichpunktierte und die gepunktete "
        "Linie sind Anpassungen nach der Methode der kleinsten Quadrate durch eine, zwei und drei "
        "Gauß-Funktionen. Am Kern erreichen sie nur #7, #8 und #9, jede mit einer flachen Kuppe. Die "
        "Anpassung mit einer Gauß-Funktion liegt zwischen #10 und #11 Bohrschen Radien über der "
        "Slater-Funktion und sonst darunter, während die Anpassung mit drei Gauß-Funktionen jenseits "
        "von #13 Bohrschen Radien höchstens um #12 von ihr abweicht.",
}

TIKZ = {
}
TIKZ_KEEP = []
