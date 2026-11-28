"""German strings for Section 4.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch04/ch04_03.py; filled by the Chapter 4 translator (2026-11-22).
Subscripts hot/cold become w/k (stil_de.md §4a, D18).
Check: python -I translations/de/compute/run_de.py ch04_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch04_03_cycle.pdf, ch04_03_cycle.svg
    "isotherm at $T_\\mathrm{hot}$,\n$q_\\mathrm{hot}$ absorbed": "Isotherme bei $T_\\mathrm{w}$,\n$q_\\mathrm{w}$ aufgenommen",
    "adiabat, gas cools": "Adiabate,\nGas wird kälter",
    "adiabat,\ngas warms": ("Adiabate,\nGas wird\nwärmer", {"y": 3.0, "fontsize": 7, "linespacing": 1.05}),
    "isotherm at $T_\\mathrm{cold}$, heat released": "Isotherme bei $T_\\mathrm{k}$, Wärme abgegeben",
    "net work, $-w$\n= enclosed area": "Nettoarbeit, $-w$\n= eingeschlossene Fläche",
}

CSV = {
    # ch04_03_cycle.csv
    "Step": "Schritt",
    # ch04_03_cycle.csv (body)
    "#0 to #1, isotherm": "#0 nach #1, Isotherme",
    "#0 to #1, adiabat": "#0 nach #1, Adiabate",
    "back at #0": "zurück bei #0",
}

VALUES = {
    "s43-flow-alt": "Zwei Energieflussdiagramme: Ein Kraftwerk wandelt #0 Prozent seiner Wärme in Arbeit um; "
                    "eine Wärmepumpe gibt Arbeit plus Wärme der Außenluft als Wärme ab.",
    "s43-flow-long": "Zwei Teilbilder, jedes mit einem heißen Reservoir oben, einem kalten Reservoir unten und "
                     "der Maschine dazwischen; die Breite der Pfeile ist proportional zu den Energien. "
                     "Teilbild (a), ein Kohlekraftwerk: Ein Pfeil mit der Beschriftung q w, #0 Prozent, führt "
                     "vom heißen Reservoir (brennende Kohle) nach unten in die Maschine; ein Pfeil mit der "
                     "Beschriftung minus w, #1 Prozent, verlässt sie nach rechts als Arbeit; ein Pfeil mit der "
                     "Beschriftung minus q k, #2 Prozent, führt nach unten in das kalte Reservoir (Kühlwasser "
                     "und Luft). Teilbild (b), eine Wärmepumpe: Ein Pfeil mit der Beschriftung q k, #3 "
                     "Prozent, führt vom kalten Reservoir (Außenluft) nach oben in die Pumpe; ein Pfeil mit "
                     "der Beschriftung w, #4 Prozent, tritt von rechts als elektrische Arbeit ein; ein Pfeil "
                     "mit der Beschriftung minus q w, #5 Prozent, führt nach oben in das heiße Reservoir (das "
                     "Haus). In beiden Teilbildern ist die Arbeit gleich dem Unterschied der beiden Wärmen.",
    "s43-fig-cycle-alt": "p-V-Diagramm eines Carnot-Prozesses: Zwei Isothermen und zwei Adiabaten umschließen eine "
                         "schattierte Fläche, die Nettoarbeit des Gases je Zyklus.",
    "s43-fig-cycle-long": "Die waagerechte Achse zeigt das Volumen von #0 bis #1 L, die senkrechte Achse den "
                          "Druck von #2 bis #3 bar. Der Zyklus von #4 mol eines einatomigen idealen Gases "
                          "läuft im Uhrzeigersinn durch vier markierte Zustände. Von Zustand #5 (#6 L, #7 bar) "
                          "fällt die durchgezogene Isotherme bei #8 K zu Zustand #9 (#10 L, #11 bar), während "
                          "das Gas Wärme aufnimmt. Eine strichpunktierte Adiabate fällt dann steiler zu Zustand "
                          "#12 (#13 L, #14 bar), während sich das Gas abkühlt. Die gestrichelte Isotherme bei "
                          "#15 K führt zurück zu Zustand "
                          "#16 (#17 L, #18 bar), während das Gas Wärme abgibt, und eine zweite Adiabate steigt "
                          "steil zu Zustand #19 an, während sich das Gas erwärmt. Die schattierte, von den vier "
                          "Kurven eingeschlossene Fläche "
                          "ist die vom Gas verrichtete Nettoarbeit, #20 kJ je Zyklus.",
}

TIKZ = {
    "ch04_03_flows": [
        ("{hot reservoir\\\\burning coal}", "{heißes Reservoir\\\\brennende Kohle}"),
        ("{cold reservoir\\\\cooling water, air}", "{kaltes Reservoir\\\\Kühlwasser, Luft}"),
        ("\\node at (1.0,2.5) {engine};", "\\node[font=\\scriptsize] at (1.0,2.5) {Maschine};"),
        ("{$q_\\mathrm{hot}$, 100\\%}", "{$q_\\mathrm{w}$, 100\\,\\%}"),
        ("{$-q_\\mathrm{cold}$, \\facpct\\%}", "{$-q_\\mathrm{k}$, \\facpct\\,\\%}"),
        ("{hot reservoir\\\\house}", "{heißes Reservoir\\\\Haus}"),
        ("{cold reservoir\\\\outdoor air}", "{kaltes Reservoir\\\\Außenluft}"),
        ("\\node[align=center] at (1.0,2.5) {heat\\\\pump};",
         "\\node[align=center,font=\\scriptsize] at (1.0,2.5) {Wärme-\\\\pumpe};"),
        ("{$-q_\\mathrm{hot}$, 100\\%}", "{$-q_\\mathrm{w}$, 100\\,\\%}"),
        ("{$q_\\mathrm{cold}$, \\fbcpct\\%}", "{$q_\\mathrm{k}$, \\fbcpct\\,\\%}"),
        ("{$-w$, \\fawpct\\%}", "{$-w$, \\fawpct\\,\\%}"),
        ("{$w$, \\fbwpct\\%}", "{$w$, \\fbwpct\\,\\%}"),
        # B4 (book build): "Maschine" unbroken needs a slightly larger circle in both panels
        ("(1.0,2.5) circle (0.55)", "(1.0,2.5) circle (0.6)", 2),
    ],
}
TIKZ_KEEP = []
