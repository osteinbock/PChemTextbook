"""German strings for Section 24.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch24/ch24_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch24_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch24_01_levels.pdf, ch24_01_levels.svg
    "Magnetic field, $B_0$/T": "Magnetfeld, $B_0$/T",
    "Energy, $E$/(10$^{-25}$ J)": "Energie, $E$/(10$^{-25}$ J)",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "β, ¹H", "α, ¹H", "β, ¹³C", "α, ¹³C", "400.2 MHz", "60.0 MHz"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch24_01_levels.csv
    "Field B0/T": "Feld B0/T",
    "E(alpha, 1H)/(1e-25 J)": "E(alpha, 1H)/(1e-25 J)",
    "E(beta, 1H)/(1e-25 J)": "E(beta, 1H)/(1e-25 J)",
    "E(alpha, 13C)/(1e-25 J)": "E(alpha, 13C)/(1e-25 J)",
    "E(beta, 13C)/(1e-25 J)": "E(beta, 13C)/(1e-25 J)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s241-lb-jan: "im Januar 1946" (ch24_01.tex, Rückblick)
    "s241-lb-jan": "Januar #0",
    # s241-lb-feb: "im Februar 1946"
    "s241-lb-feb": "Februar #0",
    # s241-fig-alt (150 characters)
    "s241-fig-alt": (
        "Energie gegen Magnetfeld: Die beiden Niveaus von Wasserstoff-1 fächern sich proportional "
        "zum Feld auf, die von Kohlenstoff-13 etwa #0-mal so langsam."
    ),
    # s241-fig-long (658 characters)
    "s241-fig-long": (
        "Die waagerechte Achse ist das Magnetfeld von #0 bis #1 Tesla; die senkrechte Achse ist "
        "die Energie in Einheiten von #2 hoch minus #3 Joule, von minus #4 bis plus #5, mit einer "
        "gepunkteten Linie bei null. Zwei durchgezogene Geraden für Wasserstoff-1 beginnen "
        "gemeinsam beim Feld null; das Niveau beta steigt und das Niveau alpha fällt proportional "
        "zum Feld, bis sie die Werte plus und minus #6 bei #7 Tesla erreichen. Zwei gestrichelte "
        "Geraden für Kohlenstoff-13 verlaufen ebenso, mit einer um den Faktor #8 kleineren "
        "Steigung, und erreichen plus und minus #9. Ein kurzer senkrechter Balken mit Endstrichen "
        "überspannt den Abstand von Wasserstoff-1 bei #10 Tesla, beschriftet mit #11 Megahertz, "
        "und ein senkrechter Doppelpfeil überspannt ihn bei #12 Tesla, beschriftet mit "
        "#13 Megahertz."
    ),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
