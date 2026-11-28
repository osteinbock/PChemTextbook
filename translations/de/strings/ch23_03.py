"""German strings for Section 23.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch23/ch23_03.py; filled by the Chapter 23 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch23_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch23_03_inversion.pdf, ch23_03_inversion.svg
    "upper laser level": "oberes Laserniveau",
    "lower laser level": "unteres Laserniveau",
    "lifetime of the\nupper level": "Lebensdauer des\noberen Niveaus",
    "Time after the pump is switched on, $t$/μs": "Zeit nach dem Einschalten der Pumpe, $t$/μs",
    "Fraction of all atoms": "Anteil aller Atome",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch23_03_inversion.csv
    "Time/µs": "Zeit/µs",
    "Upper, N₂/N": "Oberes Niveau, N₂/N",
    "Lower, N₁/N": "Unteres Niveau, N₁/N",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s233-ruby-date (12 characters)
    # numbers: #0=16, #1=1960
    "s233-ruby-date": "#0. Mai #1",  # „Am 16. Mai 1960 zündeten …“ (ch23_03.tex)
    # s233-fig2-alt (149 characters)
    "s233-fig2-alt": (
        "Zwei Besetzungen gegen die Zeit: Das obere Laserniveau füllt sich über einige hundert "
        "Mikrosekunden, das untere bleibt unter einem Hundertstel davon."),
    # s233-fig2-long (722 characters)
    # numbers: #0=0, #1=500, #2=0.00001, #3=0.5, #4=0.060, #5=100, #6=0.090, #7=500, #8=0.010,
    # #9=0.00060, #10=100, #11=0.00090, #12=500
    "s233-fig2-long": (
        "Die waagerechte Achse zeigt die Zeit nach dem Einschalten der Pumpe, von #0 bis #1 "
        "Mikrosekunden; die senkrechte Achse, logarithmisch von #2 bis #3, zeigt den Anteil aller "
        "Atome in einem Niveau. Die durchgezogene Kurve, das obere Laserniveau, steigt von null an, "
        "erreicht bei #5 Mikrosekunden den Wert #4 (eine gepunktete senkrechte Linie markiert "
        "t = 1/k21, die Lebensdauer dieses Niveaus) und flacht dann ab; bei #7 Mikrosekunden "
        "erreicht sie #6. Die gestrichelte Kurve, das untere Laserniveau, steigt ebenso an, enthält "
        "aber weniger Atome, nie mehr als das #8-Fache der Besetzung des oberen Niveaus, ein "
        "Verhältnis, dem sie sich beim Füllen der Niveaus nähert: bei #10 Mikrosekunden den Wert "
        "#9 und bei #12 Mikrosekunden den Wert #11. Das obere Niveau enthält daher während der "
        "ganzen Zeit mehr Atome als das untere."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch23_03_schemes": [
        ("{Energy (schematic)}", "{Energie (schematisch)}"),
        ("{\\textbf{(a)} three-level laser}", "{\\textbf{(a)} Dreiniveaulaser}"),
        ("{2\\enspace pump band}", "{2\\enspace Pumpband}"),
        ("{1\\enspace upper laser\\\\[-1pt]\\phantom{1\\enspace}level}",
         "{1\\enspace oberes\\\\[-1pt]\\phantom{1\\enspace}Laserniveau}"),
        ("{0\\enspace ground level,\\\\[-1pt]\\phantom{0\\enspace}lower laser\\\\[-1pt]\\phantom{0\\enspace}level}",
         "{0\\enspace Grundniveau,\\\\[-1pt]\\phantom{0\\enspace}unteres\\\\[-1pt]\\phantom{0\\enspace}Laserniveau}"),
        ("{pump}", "{Pumpen}", 2),
        ("{fast}", "{schnell}", 3),
        # two lines: "Laser, langsam" in one line is as long as the gap between levels 1 and 2 in (b)
        ("anchor=north] at (1.12,1.3) {laser, slow}",
         "anchor=north,align=center] at (1.12,1.3) {Laser,\\\\langsam}"),
        ("anchor=north] at (0.97,1.78) {laser, slow}",
         "anchor=north,align=center] at (0.97,1.78) {Laser,\\\\langsam}"),
        ("{\\textbf{(b)} four-level laser}", "{\\textbf{(b)} Vierniveaulaser}"),
        ("{3\\enspace pump band}", "{3\\enspace Pumpband}"),
        ("{2\\enspace upper laser\\\\[-1pt]\\phantom{2\\enspace}level}",
         "{2\\enspace oberes\\\\[-1pt]\\phantom{2\\enspace}Laserniveau}"),
        ("{1\\enspace lower laser\\\\[-1pt]\\phantom{1\\enspace}level}",
         "{1\\enspace unteres\\\\[-1pt]\\phantom{1\\enspace}Laserniveau}"),
        ("{0\\enspace ground level}", "{0\\enspace Grundniveau}"),
    ],
}
TIKZ_KEEP = ["Laser"]   # English words that are also correct German in a TikZ label
