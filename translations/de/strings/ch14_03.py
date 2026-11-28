"""German strings for Section 14.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch14/ch14_03.py; German by the Chapter 14 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch14_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch14_03_orth
    "Function value": "Funktionswert",
    "sin $x$ · sin #0$x$; total area #1": "sin $x$ · sin #0$x$; Gesamtfläche #1",
    "Product": "Produkt",
    "Angle, $x$": "Winkel, $x$",
    # ch14_03_outcomes
    "expectation value\n#0 $\\mathit{ħ}\\mathit{k}$": "Erwartungswert\n#0 $\\mathit{ħ}\\mathit{k}$",
    "Momentum found, $p$/($\\mathit{ħ}\\mathit{k}$)": "Gemessener Impuls, $p$/($\\mathit{ħ}\\mathit{k}$)",
    "Probability": "Wahrscheinlichkeit",
}

CSV = {
    # ch14_03_orth.csv
    "x (multiples of π)": "x (Vielfache von π)",
    # ch14_03_outcomes.csv
    "Momentum found, p/(ħk)": "Gemessener Impuls, p/(ħk)",
    "Probability": "Wahrscheinlichkeit",
    "Note": "Anmerkung",
    "possible outcome": "mögliches Ergebnis",
    "expectation value, not an outcome": "Erwartungswert, kein Ergebnis",
}

VALUES = {
    "s143-fig1-alt":
        "Diagramm von sin x, sin 2x und ihrem Produkt über eine volle Umdrehung: Das Produkt hat "
        "zwei positive und zwei negative Bögen gleicher Fläche.",
    "s143-fig1-long":
        "Zwei Teilbilder haben eine gemeinsame waagerechte Achse, den Winkel x von #0 bis #1π, "
        "mit Teilstrichen bei Vielfachen von π/#2. Teilbild (a) zeigt sin x als durchgezogene "
        "Kurve, eine volle Welle, die bei π/#4 auf #3 steigt und bei #6π/#7 auf #5 fällt, und "
        "sin 2x als gestrichelte Kurve, zwei volle Wellen im selben Bereich. Teilbild (b) zeigt "
        "ihr Produkt als durchgezogene Kurve mit vier Bögen, jeder eine Vierteldrehung breit. Der "
        "erste Bogen, von #8 bis π/#9, liegt oberhalb der Achse und hat die Fläche #10; der zweite "
        "und der dritte liegen unterhalb, jeder mit der Fläche #11; der vierte liegt wieder "
        "oberhalb, mit der Fläche #12. Die Bögen oberhalb der Achse sind hell, die unterhalb "
        "dunkler schattiert, und jeder ist mit seiner Fläche samt Vorzeichen beschriftet. Die "
        "Flächen ergeben zusammen #13; das Integral des Produkts über die volle Umdrehung "
        "verschwindet also.",
    "s143-fig2-alt":
        "Balkendiagramm der Impulsergebnisse: −ħk mit der Wahrscheinlichkeit #0, +ħk mit #1 und "
        "dazwischen der Erwartungswert, an dem kein Balken steht.",
    "s143-fig2-long":
        "Die waagerechte Achse zeigt den bei einer Messung gefundenen Impuls in Einheiten von ħk, "
        "von #0 bis #1, die senkrechte Achse die Wahrscheinlichkeit dieses Ergebnisses, von #2 bis "
        "#3. Nur zwei Balken stehen auf der Achse: bei #4 mit der Höhe #5 und bei +#6 mit der "
        "Höhe #7. Eine gestrichelte senkrechte Linie bei #8 markiert den Erwartungswert des "
        "Impulses für die Wellenfunktion, die proportional zu #9 exp(ikx) + #10 exp(−ikx) ist. "
        "Sie liegt zwischen den beiden Balken, näher am höheren, bei einem Wert, den keine "
        "einzelne Messung liefert.",
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
