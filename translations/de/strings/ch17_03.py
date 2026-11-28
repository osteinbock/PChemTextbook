"""German strings for Section 17.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch17/ch17_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch17_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch17_03_levels.pdf, ch17_03_levels.svg
    "mean": "Mittel",
    "to 3s": ("nach\n3s", {"linespacing": 1.0}),   # one line touched the D1 arrow
    "Relative level, $\\Delta\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$":
        "Relative Lage, $\\Delta\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",
    "(a) sodium 3p": "(a) Natrium 3p",
    #   as received: "(b) hydrogen, $\\mathbf{\\mathit{n}}$ = 2"
    "(b) hydrogen, $\\mathbf{\\mathit{n}}$ = #0": "(b) Wasserstoff, $\\mathbf{\\mathit{n}}$ = #0",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$^{2}$P$_{3/2}$", "$^{2}$P$_{1/2}$", "D2\n589.1583\nnm", "D1\n589.7558\nnm", "2p
#   $^{2}$P$_{3/2}$", "2p $^{2}$P$_{1/2}$", "2s $^{2}$S$_{1/2}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch17_03_levels.csv
    "Atom": "Atom",
    "Level": "Niveau",
    "Measured level/cm−1": "Gemessenes Niveau/cm−1",
    "Relative to the p mean/cm−1": "Relativ zum p-Mittel/cm−1",
    # ch17_03_levels.csv (body)
    "sodium": "Natrium",
    "3p mean (weighted #0:#1)": "3p-Mittel (gewichtet #0:#1)",
    # "hydrogen": "Wasserstoff",  (common.py)
    "2p mean (weighted #0:#1)": "2p-Mittel (gewichtet #0:#1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s173-sg-night (21 characters)
    # numbers: #0=7, #1=8, #2=1922
    "s173-sg-night": "#0. auf den #1. Februar #2",  # "In der Nacht vom 7. auf den 8. Februar 1922"
    # s173-sg-hours (5 characters)
    "s173-sg-hours": "acht",  # "acht Stunden lang"
    # s173-sg-recv (13 characters)
    # numbers: #0=1, #1=1922
    "s173-sg-recv": "#0. März #1",  # "am 1. März 1922"
    # s173-fig-alt (151 characters)
    # numbers: #0=17.2, #1=0.366
    # Level diagrams: sodium's 3p splits into two levels #0 reciprocal centimeters apart,
    # hydrogen's 2p into two levels #1 reciprocal centimeters apart.
    "s173-fig-alt": "Niveauschemata: Das 3p-Niveau des Natriums spaltet sich in zwei Niveaus im Abstand von #0 "
                    "reziproken Zentimetern auf, 2p des Wasserstoffs im Abstand von #1.",
    # s173-fig-long (781 characters)
    # numbers: #0=24, #1=10, #2=3, #3=2, #4=5.732, #5=1, #6=2, #7=11.464, #8=589.1583, #9=3,
    # #10=2, #11=589.7558, #12=1, #13=2, #14=2, #15=0.3, #16=0.2, #17=3, #18=2, #19=0.122,
    # #20=1, #21=2, #22=0.244, #23=0.209, #24=1, #25=2
    # Each panel plots levels relative to the weighted mean of the two p levels, marked by a
    # short dashed line at zero on the left. Panel a, sodium 3p, has a vertical axis from minus
    # #0 to plus #1 reciprocal centimeters. The level with j = #2/#3 lies at plus #4 and the
    # level with j = #5/#6 at minus #7. A downward arrow labeled D2, #8 nanometers, leaves the j
    # = #9/#10 level, and an arrow labeled D1, #11 nanometers, leaves the j = #12/#13 level;
    # both point toward the 3s ground level below the panel. Panel b, hydrogen n = #14, has an
    # axis from minus #15 to plus #16 reciprocal centimeters. The 2p level with j = #17/#18 lies
    # at plus #19 and the 2p level with j = #20/#21 at minus #22; the single 2s level, drawn on
    # the left, lies at minus #23, just above the 2p level with j = #24/#25.
    "s173-fig-long": "Jedes Teilbild zeigt die Niveaus relativ zum gewichteten Mittel der beiden "
                     "p-Niveaus, markiert durch eine kurze gestrichelte Linie bei null links. "
                     "Teilbild a, Natrium 3p, hat eine senkrechte Achse von minus #0 bis plus #1 "
                     "reziproken Zentimetern. Das Niveau mit j = #2/#3 liegt bei plus #4, das Niveau "
                     "mit j = #5/#6 bei minus #7. Ein Pfeil nach unten, beschriftet mit D2, #8 "
                     "Nanometer, geht vom Niveau j = #9/#10 aus, und ein Pfeil, beschriftet mit D1, "
                     "#11 Nanometer, vom Niveau j = #12/#13; beide zeigen zum 3s-Grundniveau "
                     "unterhalb des Teilbilds. Teilbild b, Wasserstoff n = #14, hat eine Achse von "
                     "minus #15 bis plus #16 reziproken Zentimetern. Das 2p-Niveau mit j = #17/#18 "
                     "liegt bei plus #19, das 2p-Niveau mit j = #20/#21 bei minus #22; das einzelne "
                     "2s-Niveau, links gezeichnet, liegt bei minus #23, knapp über dem 2p-Niveau mit "
                     "j = #24/#25.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch17_03_sg": [
        ("{oven}", "{Ofen}"),
        ("{slits}", "{Spalte}"),
        ("{sharp pole}", "{scharfer Pol}"),
        ("{grooved pole}", "{Pol mit Rinne}"),
        ("{magnet}", "{Magnet}"),
        ("{plate}", "{Platte}"),
        ("{magnet seen\\\\along the beam}", "{Magnet in\\\\Strahlrichtung}"),
        ("{(a) expected}", "{(a) erwartet}"),
        ("{a continuous\\\\band}", "{ein durchgehendes\\\\Band}"),
        ("{(b) observed}", "{(b) beobachtet}"),
        ("{two separate\\\\traces}", "{zwei getrennte\\\\Spuren}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

