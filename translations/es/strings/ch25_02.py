"""Spanish strings for Section 25.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch25/ch25_02.py. Spanish filled by the Chapter 25 translator (es_tr25), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch25_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch25_02_two.pdf, ch25_02_two.svg
    #   as received: "6: all six states"
    "#0: all six states": "#0: los seis estados",
    #   as received: "4: ground-level states"
    "#0: ground-level states": "#0: estados del nivel fundamental",
    #   as received: "ceiling: 1/3"
    "ceiling: #0/#1": "techo: #0/#1",
    #   as received: "2100 K (flame): 21.5%"
    "#0 K (flame): #1%": "#0 K (llama): #1 %",
    "#0 K:\n#1%": "#0 K:\n#1 %",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Atoms in the upper level/%": "Átomos en el nivel superior/%",
    "Partition function, ": "Función de partición, ",
    # ch25_02_ladder.pdf, ch25_02_ladder.svg
    "Vibrational level, $v$": "Nivel vibracional, $v$",
    "nitrogen": "nitrógeno",
    "iodine": "yodo",
    "Fraction of molecules": "Fracción de moléculas",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "298 K:\n0.701%", "(b)", "q", "E", "$v$ = 1: 0.000011"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch25_02_ladder.csv
    "fraction N2 (#0 K)": "fracción de N2 (#0 K)",
    "fraction I2 (#0 K)": "fracción de I2 (#0 K)",
    # ch25_02_two.csv
    "upper level (%)": "nivel superior (%)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s252-cl-g0-w (4 characters)
    "s252-cl-g0-w": "cuatro",  # auto from "four": checked in context (estados)
    # s252-cl-g1-w (3 characters)
    "s252-cl-g1-w": "dos",  # auto from "two": checked in context
    # s252-cl-gsum-w (3 characters)
    "s252-cl-gsum-w": "seis",  # auto from "six": checked in context
    # s252-cl-ceil-frac (9 characters)
    # one third
    "s252-cl-ceil-frac": "un tercio",
    # s252-o2-gx-w (5 characters)
    "s252-o2-gx-w": "tres",  # auto from "three": checked in context
    # s252-o2-ga-w (3 characters)
    "s252-o2-ga-w": "dos",  # auto from "two": checked in context
    # s252-h2o-n (5 characters)
    "s252-h2o-n": "tres",  # auto from "three": checked in context (modos)
    # s252-fig1-alt (140 characters)
    # numbers: #0=4, #1=6
    # Two graphs for the chlorine atom: as it is heated, its partition function climbs from #0
    # toward #1 and its upper-level share toward one third.
    "s252-fig1-alt": (
        "Dos gráficas del átomo de cloro: al calentarlo, su función de partición sube de #0 hacia #1 "
        "y la fracción en el nivel superior, hacia un tercio."),
    # s252-fig1-long (693 characters)
    # numbers: #0=0, #1=6000, #2=298, #3=2100, #4=3.6, #5=6.6, #6=4, #7=200, #8=635, #9=5,
    # #10=1830, #11=5.62, #12=6000, #13=4, #14=6, #15=0, #16=42, #17=0.701, #18=298, #19=21.5,
    # #20=2100, #21=28.8, #22=6000, #23=33.3
    # Both panels share a horizontal axis of temperature from #0 to #1 K, with dotted vertical
    # lines at #2 K and #3 K. Panel (a): the electronic partition function of the chlorine atom,
    # on a vertical axis from #4 to #5, stays at #6 up to about #7 K, rises most steeply near #8
    # K, passes #9 at #10 K, and reaches #11 at #12 K; dashed horizontal lines mark the
    # low-temperature limit #13 and the high-temperature limit #14. Panel (b): the percentage of
    # atoms in the upper level, on a vertical axis from #15 to #16, is near zero at low
    # temperature, #17 percent at #18 K, #19 percent at #20 K and #21 percent at #22 K, and
    # approaches a dashed line at one third (#23 percent) without reaching it.
    "s252-fig1-long": (
        "Ambos paneles comparten un eje horizontal de temperatura de #0 a #1 K, con líneas verticales "
        "punteadas en #2 K y en #3 K. Panel (a): la función de partición electrónica del átomo de "
        "cloro, en un eje vertical de #4 a #5, se mantiene en #6 hasta aproximadamente #7 K, sube con "
        "la máxima pendiente cerca de #8 K, pasa por #9, a #10 K, y alcanza #11, a #12 K; unas líneas "
        "horizontales discontinuas marcan el límite de baja temperatura, #13, y el de alta temperatura, "
        "#14. Panel (b): el porcentaje de átomos en el nivel superior, en un eje vertical de #15 a #16, "
        "es casi cero a baja temperatura; vale #17 por ciento, a #18 K; #19 por ciento, a #20 K, y "
        "#21 por ciento, a #22 K, y se acerca a una línea discontinua en un tercio (#23 por ciento) sin "
        "alcanzarla."),
    # s252-fig2-alt (122 characters)
    # numbers: #0=0
    # Bar graphs at room temperature: nitrogen has all its molecules in v = #0, iodine spreads
    # its molecules over several levels.
    "s252-fig2-alt": (
        "Diagramas de barras a temperatura ambiente: el nitrógeno tiene todas sus moléculas en v = #0; "
        "el yodo las reparte entre varios niveles."),
    # s252-fig2-long (489 characters)
    # numbers: #0=0, #1=1.0, #2=0, #3=7, #4=298, #5=0, #6=0.99999, #7=1, #8=0.000011, #9=0.355,
    # #10=0.645, #11=0.229, #12=0.081, #13=0.029, #14=0, #15=3, #16=5
    # Two bar graphs side by side share a vertical axis, the fraction of molecules from #0 to
    # #1, and each has a horizontal axis of the vibrational level v from #2 to #3, at #4 K.
    # Panel (a), nitrogen: a single bar at v = #5 reaches #6; the bar at v = #7, labeled #8, and
    # all higher bars are too short to see. Panel (b), iodine: the bars fall by the same factor,
    # #9, from each level to the next, with fractions #10, #11, #12, #13 for v = #14 to #15, and
    # are still visible at v = #16.
    "s252-fig2-long": (
        "Dos diagramas de barras, uno junto a otro, comparten un eje vertical, la fracción de moléculas "
        "de #0 a #1, y cada uno tiene un eje horizontal del nivel vibracional v de #2 a #3, a #4 K. "
        "Panel (a), nitrógeno: una sola barra, en v = #5, alcanza #6; la barra de v = #7, rotulada #8, y "
        "todas las barras superiores son demasiado cortas para verse. Panel (b), yodo: las barras "
        "disminuyen de cada nivel al siguiente, multiplicándose por el mismo factor, #9, con las "
        "fracciones #10, #11, #12 y #13 para los niveles de v = #14 a v = #15, y aún se ven en "
        "v = #16."),
    # s252-p5-n (4 characters)
    "s252-p5-n": "cuatro",  # auto from "four": checked in context (modos normales)
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
