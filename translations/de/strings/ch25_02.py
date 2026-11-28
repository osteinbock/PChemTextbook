"""German strings for Section 25.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch25/ch25_02.py. German filled by the Chapter 25 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch25_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch25_02_two.pdf, ch25_02_two.svg
    #   as received: "6: all six states"
    "#0: all six states": "#0: alle sechs Zustände",
    #   as received: "4: ground-level states"
    "#0: ground-level states": "#0: Zustände des Grundniveaus",
    #   as received: "ceiling: 1/3"
    "ceiling: #0/#1": "Obergrenze: #0/#1",
    #   as received: "2100 K (flame): 21.5%"
    "#0 K (flame): #1%": "#0 K (Flamme): #1 %",
    "#0 K:\n#1%": "#0 K:\n#1 %",
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    "Atoms in the upper level/%": "Atome im oberen Niveau/%",
    "Partition function, ": "Zustandssumme, ",
    # ch25_02_ladder.pdf, ch25_02_ladder.svg
    "Vibrational level, $v$": "Schwingungsniveau, $v$",
    # "nitrogen": "Stickstoff",  (common.py)
    "iodine": "Iod",
    "Fraction of molecules": "Anteil der Moleküle",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "(a)", "298 K:\n0.701%", "(b)", "q", "E", "$v$ = 1: 0.000011"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch25_02_ladder.csv
    "fraction N2 (#0 K)": "Anteil N2 (#0 K)",
    "fraction I2 (#0 K)": "Anteil I2 (#0 K)",
    # ch25_02_two.csv
    "upper level (%)": "oberes Niveau (%)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s252-cl-g0-w (4 characters)
    "s252-cl-g0-w": "vier",  # auto from "four": check the grammar in context
    # s252-cl-g1-w (3 characters)
    "s252-cl-g1-w": "zwei",  # auto from "two": check the grammar in context
    # s252-cl-gsum-w (3 characters)
    "s252-cl-gsum-w": "sechs",  # auto from "six": check the grammar in context
    # s252-cl-ceil-frac (9 characters)
    # one third
    "s252-cl-ceil-frac": "ein Drittel",
    # s252-o2-gx-w (5 characters)
    "s252-o2-gx-w": "drei",  # auto from "three": check the grammar in context
    # s252-o2-ga-w (3 characters)
    "s252-o2-ga-w": "zwei",  # auto from "two": check the grammar in context
    # s252-h2o-n (5 characters)
    "s252-h2o-n": "drei",  # auto from "three": check the grammar in context
    # s252-fig1-alt (140 characters)
    # numbers: #0=4, #1=6
    # Two graphs for the chlorine atom: as it is heated, its partition function climbs from #0
    # toward #1 and its upper-level share toward one third.
    "s252-fig1-alt": ("Zwei Diagramme zum Chloratom: Beim Erwärmen steigt seine Zustandssumme von #0 in "
        "Richtung #1 und sein Anteil im oberen Niveau gegen ein Drittel."),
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
        "Beide Teilbilder haben eine gemeinsame waagerechte Achse, die Temperatur von #0 bis #1 K, "
        "mit gepunkteten senkrechten Linien bei #2 K und #3 K. Teilbild (a): Die elektronische "
        "Zustandssumme des Chloratoms, auf einer senkrechten Achse von #4 bis #5, bleibt bis etwa "
        "#7 K bei #6, steigt nahe #8 K am steilsten, überschreitet #9 bei #10 K und erreicht #11 bei "
        "#12 K; gestrichelte waagerechte Linien markieren den Tieftemperaturgrenzwert #13 und den "
        "Hochtemperaturgrenzwert #14. Teilbild (b): Der Anteil der Atome im oberen Niveau in "
        "Prozent, auf einer senkrechten Achse von #15 bis #16, ist bei tiefer Temperatur nahe null, "
        "beträgt #17 Prozent bei #18 K, #19 Prozent bei #20 K und #21 Prozent bei #22 K und nähert "
        "sich einer gestrichelten Linie bei einem Drittel (#23 Prozent), ohne sie zu erreichen."),
    # s252-fig2-alt (122 characters)
    # numbers: #0=0
    # Bar graphs at room temperature: nitrogen has all its molecules in v = #0, iodine spreads
    # its molecules over several levels.
    "s252-fig2-alt": ("Balkendiagramme bei Raumtemperatur: Stickstoff hat alle Moleküle in v = #0, Iod "
        "verteilt seine Moleküle über mehrere Niveaus."),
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
        "Zwei Balkendiagramme nebeneinander teilen sich eine senkrechte Achse, den Anteil der "
        "Moleküle von #0 bis #1, und jedes hat eine waagerechte Achse, das Schwingungsniveau v von "
        "#2 bis #3, bei #4 K. Teilbild (a), Stickstoff: Ein einzelner Balken bei v = #5 reicht bis "
        "#6; der Balken bei v = #7, beschriftet mit #8, und alle höheren Balken sind zu kurz, um "
        "sichtbar zu sein. Teilbild (b), Iod: Die Balken schrumpfen von jedem Niveau zum nächsten "
        "auf das #9-Fache, mit den Anteilen #10; #11; #12 und #13 für v = #14 bis #15, und sind bei "
        "v = #16 noch sichtbar."),
    # s252-p5-n (4 characters)
    "s252-p5-n": "vier",  # auto from "four": check the grammar in context
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

