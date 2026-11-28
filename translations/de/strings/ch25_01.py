"""German strings for Section 25.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch25/ch25_01.py. German filled by the Chapter 25 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch25_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch25_01_weights.pdf, ch25_01_weights.svg
    "most probable": "wahrscheinlichste",
    "Configuration (populations $N_0$, $N_1$, $N_2$, ...)": "Konfiguration (Besetzungen $N_0$, $N_1$, $N_2$, …)",
    "Weight, $W$": "Gewicht, $W$",
    # tick labels: "6,0,0,0,1" reads as decimal commas in German; semicolons, as "(7; 3)" (OS, provisional)
    "#0,#1,#2,#3,#4": ("#0; #1; #2; #3; #4", {"fontsize": 6.5}),
    "#0,#1,#2,#3": ("#0; #1; #2; #3", {"fontsize": 6.5}),
    "#0,#1,#2": "#0; #1; #2",
    "#0,#1": "#0; #1",
    # ch25_01_narrow.pdf, ch25_01_narrow.svg
    "Fraction in the ground level, $N_0/N$": "Anteil im Grundniveau, $N_0/N$",
    "Relative number of microstates": "Relative Zahl der Mikrozustände",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$N$ = 7", "$N$ = 70", "$N$ = 700"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch25_01_narrow.csv
    "Molecules N": "Moleküle N",
    "Quanta": "Quanten",
    "Molecules in the ground level N0": "Moleküle im Grundniveau N0",
    "Fraction N0/N": "Anteil N0/N",
    "Microstates relative to the peak": "Mikrozustände relativ zum Maximum",
    # ch25_01_weights.csv
    "Configuration": "Konfiguration",
    "Molecules in level #0": "Moleküle im Niveau #0",
    "Level #0": "Niveau #0",
    "Weight W": "Gewicht W",
    "Probability": "Wahrscheinlichkeit",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s251-fig2-alt (145 characters)
    # numbers: #0=4, #1=2, #2=1, #3=105
    # Bar chart of the weights of the five ways in which seven molecules can share four quanta:
    # the configuration #0, #1, #2 has the tallest bar, W = #3.
    "s251-fig2-alt": ("Balkendiagramm der Gewichte der fünf Arten, wie sieben Moleküle vier Quanten teilen "
        "können: Konfiguration (#0; #1; #2) hat den höchsten Balken, W = #3."),
    # s251-fig2-long (601 characters)
    # numbers: #0=0, #1=138.6, #2=6, #3=0, #4=0, #5=0, #6=1, #7=7, #8=5, #9=1, #10=0, #11=1,
    # #12=42, #13=5, #14=0, #15=2, #16=21, #17=4, #18=2, #19=1, #20=105, #21=3, #22=4, #23=35,
    # #24=4, #25=2, #26=1, #27=105, #28=210, #29=0.500, #30=7
    # Five bars, one for each configuration of seven molecules sharing four quanta on an evenly
    # spaced ladder. Each bar is labeled below by its populations, from the ground level up, and
    # its height is the weight W, the number of microstates, on a vertical axis from #0 to #1.
    # From left to right: #2, #3, #4, #5, #6 has W = #7; #8, #9, #10, #11 has W = #12; #13, #14,
    # #15 has W = #16; #17, #18, #19 has W = #20; #21, #22 has W = #23. The bar of #24, #25, #26
    # is drawn dark and marked most probable; it holds #27 of the #28 microstates, a share of
    # #29. The configuration in which one molecule holds all four quanta has the smallest
    # weight, #30.
    "s251-fig2-long": (
        "Fünf Balken, einer für jede Konfiguration von sieben Molekülen, die sich vier Quanten auf "
        "einer äquidistanten Leiter teilen. Jeder Balken ist unten mit seinen Besetzungen vom "
        "Grundniveau aufwärts beschriftet, und seine Höhe ist das Gewicht W, die Zahl der "
        "Mikrozustände, auf einer senkrechten Achse von #0 bis #1. Von links nach rechts: (#2; #3; "
        "#4; #5; #6) hat W = #7, (#8; #9; #10; #11) hat W = #12, (#13; #14; #15) hat W = #16, "
        "(#17; #18; #19) hat W = #20, (#21; #22) hat W = #23. Der Balken von (#24; #25; #26) ist dunkel gezeichnet "
        "und als wahrscheinlichste Konfiguration markiert; er enthält #27 der #28 Mikrozustände, "
        "einen Anteil von #29. Die Konfiguration, in der ein Molekül alle vier Quanten trägt, hat "
        "das kleinste Gewicht, #30."),
    # s251-fig3-alt (160 characters)
    # numbers: #0=7, #1=700
    # Graph of the relative number of microstates against the fraction of molecules in the
    # ground level: a broad set of points for #0 molecules, a narrow peak for #1.
    "s251-fig3-alt": ("Relative Zahl der Mikrozustände gegen den Anteil der Moleküle im Grundniveau: breit "
        "verteilte Punkte für #0 Moleküle, ein schmales Maximum für #1."),
    # s251-fig3-long (679 characters)
    # numbers: #0=0.4, #1=0.9, #2=0, #3=1.1, #4=4, #5=7, #6=7, #7=0.43, #8=0.57, #9=0.71,
    # #10=0.86, #11=0.57, #12=70, #13=0.63, #14=0.071, #15=700, #16=0.636, #17=0.624, #18=0.649,
    # #19=0.636
    # The horizontal axis shows the fraction of the molecules in the ground level, from #0 to
    # #1, and the vertical axis the number of microstates with that ground population divided by
    # its largest value, from #2 to #3. All three systems hold #4 quanta per #5 molecules. The
    # solid line with circles for #6 molecules has points at fractions #7, #8, #9, #10 and peaks
    # at #11. The dashed curve for #12 molecules peaks at #13 and is about #14 wide at half
    # height. The dash-dotted curve for #15 molecules is a narrow peak at #16, above half height
    # only from #17 to #18. A dotted vertical line marks #19, the fraction that the Boltzmann
    # distribution gives at the same energy.
    "s251-fig3-long": (
        "Die waagerechte Achse zeigt den Anteil der Moleküle im Grundniveau von #0 bis #1, die "
        "senkrechte Achse die Zahl der Mikrozustände mit dieser Besetzung des Grundniveaus, geteilt "
        "durch ihren größten Wert, von #2 bis #3. Alle drei Systeme haben #4 Quanten pro #5 "
        "Moleküle. Die durchgezogene Linie mit Kreisen für #6 Moleküle hat Punkte bei den Anteilen "
        "#7; #8; #9 und #10 und ihr Maximum bei #11. Die gestrichelte Kurve für #12 Moleküle hat ihr "
        "Maximum bei #13 und ist auf halber Höhe etwa #14 breit. Die strichpunktierte Kurve für #15 "
        "Moleküle ist ein schmales Maximum bei #16, das nur von #17 bis #18 über der halben Höhe "
        "liegt. Eine gepunktete senkrechte Linie markiert #19, den Anteil, den die "
        "Boltzmann-Verteilung bei derselben Energie ergibt."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

