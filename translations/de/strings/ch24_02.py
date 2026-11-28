"""German strings for Section 24.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch24/ch24_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch24_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch24_02_ethanol.pdf, ch24_02_ethanol.svg
    "Chemical shift, δ/ppm": "Chemische Verschiebung, δ/ppm",
    "CH$_2$, 2H, quartet": "CH$_2$, 2H, Quartett",
    "CH$_3$, 3H,\ntriplet": "CH$_3$, 3H,\nTriplett",
    "OH, 1H,\nsingle line": "OH, 1H,\neinzelne Linie",
    # ch24_02_coal.pdf, ch24_02_coal.svg
    "$k$ = #0 s$^{-1}$, slow": "$k$ = #0 s$^{-1}$, langsam",
    "$k$ ≈ #0 s$^{-1}$,\ncoalescence": "$k$ ≈ #0 s$^{-1}$,\nKoaleszenz",
    "$k$ = #0 s$^{-1}$, fast": "$k$ = #0 s$^{-1}$, schnell",
    "Frequency from the midpoint/Hz": "Frequenz relativ zur Mitte/Hz",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "7 Hz", "CH$_2$", "CH$_3$", "$k$ = 20 s$^{-1}$", "$k$ = 300 s$^{-1}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch24_02_coal.csv
    "Frequency from the midpoint/Hz": "Frequenz relativ zur Mitte/Hz",
    "Height at k = #0 per second": "Höhe bei k = #0 pro Sekunde",
    "Height at k about #0 per second": "Höhe bei k etwa #0 pro Sekunde",
    # ch24_02_ethanol.csv
    "Group": "Gruppe",
    "Line position δ/ppm": "Lage der Linie δ/ppm",
    "Relative area (protons)": "Relative Fläche (Protonen)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s242-f1-alt (146 characters)
    "s242-f1-alt": (
        "Berechnetes Protonenspektrum von Ethanol: Quartett der Fläche #0 bei #1 ppm, "
        "Einzellinie der Fläche #2 bei #3 ppm, Triplett der Fläche #4 bei #5 ppm."
    ),
    # s242-f1-long (721 characters)
    "s242-f1-long": (
        "Berechnetes Protonen-NMR-Spektrum erster Ordnung von Ethanol in CDCl3 in einem "
        "Spektrometer mit #0 MHz, mit der chemischen Verschiebung auf der waagerechten Achse, die "
        "nach links von #1 bis #2 ppm zunimmt; eine senkrechte Achse ist nicht gezeichnet. Jede "
        "Linie hat eine gewählte Breite von #3 Hz. Auf der ganzen Achse sehen das CH2-Signal bei "
        "#4 ppm, die einzelne OH-Linie der Fläche #5 bei #6 ppm und das CH3-Signal bei #7 ppm wie "
        "schmale Spitzen aus. Zwei vergrößerte Teilbilder darüber zeigen die Struktur der "
        "Multipletts. Das linke Teilbild zeigt das CH2-Quartett: vier Linien bei #8; #9; #10 und "
        "#11 ppm mit Höhen im Verhältnis #12:#13:#14:#15, im Abstand von #16 Hz, Gesamtfläche "
        "#17. Das rechte Teilbild zeigt das CH3-Triplett: drei Linien bei #18; #19 und #20 ppm im "
        "Verhältnis #21:#22:#23, im Abstand von #24 Hz, Gesamtfläche #25."
    ),
    # s242-f2-alt (155 characters)
    "s242-f2-alt": (
        "Linienformen für zwei Plätze im Austausch: Zwei scharfe Linien verbreitern sich, "
        "fließen bei der Koaleszenz zusammen und werden zu einer schmalen Linie."
    ),
    # s242-f2-long (720 characters)
    "s242-f2-long": (
        "Fünf berechnete Spektren, von oben nach unten gestapelt, während die "
        "Geschwindigkeitskonstante k des Austauschs zunimmt, jedes auf dieselbe Höhe skaliert. "
        "Die waagerechte Achse reicht von plus #0 Hz links bis minus #1 Hz rechts der Mitte "
        "zwischen zwei Plätzen im Abstand von #2 Hz; jede Linie hat ohne Austausch eine gewählte "
        "Breite von #3 Hz. Bei k = #4 pro Sekunde, langsamer Austausch, stehen zwei scharfe "
        "Linien bei plus und minus #5 Hz. Bei k = #6 pro Sekunde sind sie breiter und haben "
        "begonnen, aufeinander zuzurücken. Bei k von etwa #7 pro Sekunde, der "
        "Koaleszenz-Geschwindigkeitskonstante (gestrichelte Kurve), sind sie zu einer breiten "
        "Bande mit abgeflachter Spitze verschmolzen. Bei k = #8 pro Sekunde steht eine verbreiterte "
        "Linie in der Mitte, und bei k = #9 pro Sekunde, schneller Austausch, eine scharfe Linie."
    ),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
