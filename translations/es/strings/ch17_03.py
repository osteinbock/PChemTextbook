"""Spanish strings for Section 17.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch17/ch17_03.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch17_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch17_03_levels.pdf, ch17_03_levels.svg
    "mean": "media",
    "to 3s": "a 3s",
    "Relative level, $\\Delta\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$": "Nivel relativo, $\\Delta\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",
    "(a) sodium 3p": "(a) sodio 3p",
    #   as received: "(b) hydrogen, $\\mathbf{\\mathit{n}}$ = 2"
    "(b) hydrogen, $\\mathbf{\\mathit{n}}$ = #0": "(b) hidrógeno, $\\mathbf{\\mathit{n}}$ = #0",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$^{2}$P$_{3/2}$", "$^{2}$P$_{1/2}$", "D2\n589.1583\nnm", "D1\n589.7558\nnm", "2p
#   $^{2}$P$_{3/2}$", "2p $^{2}$P$_{1/2}$", "2s $^{2}$S$_{1/2}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch17_03_levels.csv
    "Atom": "Átomo",
    "Level": "Nivel",
    "Measured level/cm−1": "Nivel medido/cm−1",
    "Relative to the p mean/cm−1": "Respecto de la media p/cm−1",
    # ch17_03_levels.csv (body)
    "sodium": "sodio",
    "3p mean (weighted #0:#1)": "media 3p (ponderada #0:#1)",
    "hydrogen": "hidrógeno",
    "2p mean (weighted #0:#1)": "media 2p (ponderada #0:#1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s173-sg-night (21 characters)
    # numbers: #0=7, #1=8, #2=1922
    "s173-sg-night": "del #0 al #1 de febrero de #2",  # auto from "February 7 to 8, 1922": check the grammar in context
    # s173-sg-hours (5 characters)
    "s173-sg-hours": "ocho",  # auto from "eight": check the grammar in context
    # s173-sg-recv (13 characters)
    # numbers: #0=1, #1=1922
    "s173-sg-recv": "#0 de marzo de #1",  # auto from "March 1, 1922": check the grammar in context
    # s173-fig-alt (151 characters)
    # numbers: #0=17.2, #1=0.366
    # Level diagrams: sodium's 3p splits into two levels #0 reciprocal centimeters apart,
    # hydrogen's 2p into two levels #1 reciprocal centimeters apart.
    "s173-fig-alt": "Diagramas de niveles: el 3p del sodio se desdobla en dos niveles separados por #0 centímetros recíprocos, y el 2p del hidrógeno, por #1.",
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
    "s173-fig-long": "Cada panel representa los niveles respecto de la media ponderada de los dos niveles p, marcada a la izquierda por una línea discontinua corta en cero. El panel a, sodio 3p, tiene un eje vertical desde menos #0 hasta más #1 centímetros recíprocos. El nivel con j = #2/#3 está en más #4, y el nivel con j = #5/#6, en menos #7. Una flecha hacia abajo rotulada D2, #8 nanómetros, sale del nivel j = #9/#10, y una flecha rotulada D1, #11 nanómetros, sale del nivel j = #12/#13; las dos apuntan hacia el nivel fundamental 3s, situado por debajo del panel. El panel b, hidrógeno n = #14, tiene un eje desde menos #15 hasta más #16 centímetros recíprocos. El nivel 2p con j = #17/#18 está en más #19, y el nivel 2p con j = #20/#21, en menos #22; el único nivel 2s, dibujado a la izquierda, está en menos #23, justo por encima del nivel 2p con j = #24/#25.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch17_03_sg": [
        ("{oven}", "{horno}"),
        ("{slits}", "{rendijas}"),
        ("{sharp pole}", "{polo afilado}"),
        ("{grooved pole}", "{polo ranurado}"),
        ("{magnet}", "{imán}"),
        ("{plate}", "{placa}"),
        ("{magnet seen\\\\along the beam}", "{imán visto a lo\\\\largo del haz}"),
        ("{(a) expected}", "{(a) esperado}"),
        ("{a continuous\\\\band}", "{una banda\\\\continua}"),
        ("{(b) observed}", "{(b) observado}"),
        ("{two separate\\\\traces}", "{dos huellas\\\\separadas}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

