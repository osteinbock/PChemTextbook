"""German strings for Section 7.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch07/ch07_04.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch07_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch07_04_benzene_toluene.pdf, ch07_04_benzene_toluene.svg, ch07_04_ethanol_water.pdf, ch07_04_ethanol_water.svg, ch07_04_eutectic.pdf, ch07_04_eutectic.svg
    "liquid": 'Flüssigkeit',
    # ch07_04_benzene_toluene.pdf, ch07_04_benzene_toluene.svg, ch07_04_ethanol_water.pdf, ch07_04_ethanol_water.svg
    "vapor": 'Dampf',
    # ch07_04_benzene_toluene.pdf, ch07_04_benzene_toluene.svg
    "liquid + vapor": ('Flüssigkeit + Dampf', {"fontsize": 7, "dx": -0.03}),
    # ch07_04_benzene_toluene.pdf, ch07_04_benzene_toluene.svg, ch07_04_ethanol_water.pdf, ch07_04_ethanol_water.svg
    # B9 (book build): in ethanol_water (a), level, below the solid curve where it falls steeply
    "liquid curve": ('Flüssigkeits-\nkurve', {"linespacing": 1.0, "only": "ch07_04_ethanol_water",
                                              "x": 0.08, "y": 354.3, "rotation": 0, "va": "top",
                                              "fontsize": 7}),
    "vapor curve": 'Dampfkurve',
    # ch07_04_benzene_toluene.pdf, ch07_04_benzene_toluene.svg
    "tie line": 'Konode',
    "Mole fraction of benzene, $x_\\mathrm{A}$ or $y_\\mathrm{A}$": 'Stoffmengenanteil des Benzols, $x_\\mathrm{A}$ oder $y_\\mathrm{A}$',
    # "Pressure, $p$/bar": "Druck, $p$/bar",  (common.py)
    # ch07_04_benzene_toluene.pdf, ch07_04_benzene_toluene.svg, ch07_04_ethanol_water.pdf, ch07_04_ethanol_water.svg, ch07_04_eutectic.pdf, ch07_04_eutectic.svg
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    # ch07_04_ethanol_water.pdf, ch07_04_ethanol_water.svg
    "azeotrope": 'Azeotrop',
    "liquid +\nvapor": ('Flüssigkeit\n+ Dampf', {"dx": -0.03}),   # B9: clear of the dashed curve
    "Mole fraction of ethanol, $x$ or $y$": 'Stoffmengenanteil des Ethanols, $x$ oder $y$',
    "azeotrope, $y = x$": 'Azeotrop, $y = x$',
    # ch07_04_eutectic.pdf, ch07_04_eutectic.svg
    "eutectic point": 'eutektischer Punkt',
    "liquid +\nsolid benzene": 'Flüssigkeit +\nfestes Benzol',
    "liquid +\nsolid\ncyclo-\nhexane": 'Flüssig-\nkeit +\nfestes\nCyclo-\nhexan',
    "solid benzene + solid cyclohexane": 'festes Benzol + festes Cyclohexan',
    "Mole fraction of benzene": 'Stoffmengenanteil des Benzols',
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "(a)", "360 K", "(b)", "1 atm"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch07_04_benzene_toluene.csv
    "Benzene in liquid, x_A": 'Benzol in der Flüssigkeit, x_A',
    "(a) Pressure at #0 K/bar": '(a) Druck bei #0 K/bar',
    "(a) Benzene in vapor at that pressure, y_A": '(a) Benzol im Dampf bei diesem Druck, y_A',
    "(b) Boiling temperature at #0 atm/K": '(b) Siedetemperatur bei #0 atm/K',
    "(b) Benzene in vapor at that temperature, y_A": '(b) Benzol im Dampf bei dieser Temperatur, y_A',
    "Row": 'Zeile',
    # ch07_04_benzene_toluene.csv (body)
    "curves": 'Kurven',
    "(b) distillation step #0": '(b) Destillationsstufe #0',
    # ch07_04_ethanol_water.csv
    "Ethanol in liquid, x": 'Ethanol in der Flüssigkeit, x',
    "Boiling temperature/K": 'Siedetemperatur/K',
    "Ethanol in vapor, y": 'Ethanol im Dampf, y',
    # ch07_04_ethanol_water.csv, ch07_04_eutectic.csv
    "Kind": 'Art',
    # ch07_04_ethanol_water.csv (body)
    "pure water": 'reines Wasser',
    # ch07_04_ethanol_water.csv, ch07_04_eutectic.csv (body)
    # "measured": "gemessen",  (common.py)
    # ch07_04_ethanol_water.csv (body)
    "pure ethanol": 'reines Ethanol',
    "azeotrope, interpolated where y = x": 'Azeotrop, interpoliert bei y = x',
    # ch07_04_eutectic.csv
    "Mole fraction of benzene": 'Stoffmengenanteil des Benzols',
    "Freezing temperature/K": 'Gefriertemperatur/K',
    "Solid that freezes out": 'ausfrierender Feststoff',
    # ch07_04_eutectic.csv (body)
    # "cyclohexane": "Cyclohexan",  (common.py)
    # "benzene": "Benzol",  (common.py)
    "both": 'beide',
    "measured eutectic point": 'gemessener eutektischer Punkt',
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s74-dist-n-word (4 characters)
    "s74-dist-n-word": "vier",  # auto from "four": check the grammar in context
    # s74-f1-alt (142 characters)
    # numbers: #0=1
    # Two phase diagrams of benzene and toluene: the vapor curve lies on the benzene-rich side
    # of the liquid curve, at one temperature and at #0 atm.
    "s74-f1-alt": 'Zwei Phasendiagramme von Benzol und Toluol (feste Temperatur; #0 atm): Die Dampfkurve liegt jeweils auf der benzolreichen Seite der Flüssigkeitskurve.',
    # s74-f1-long (726 characters)
    # numbers: #0=0, #1=1, #2=360, #3=0.4, #4=1.3, #5=0.490, #6=1.24, #7=0.866, #8=0.500,
    # #9=0.717, #10=1, #11=350, #12=390, #13=383.75, #14=353.22, #15=0.400, #16=0.96
    # Both panels have the mole fraction of benzene from #0 to #1 across. In panel (a), at #2 K
    # and #3 to #4 bar, the solid liquid curve is a straight line from #5 bar for pure toluene
    # to #6 bar for pure benzene, and the dashed vapor curve sags below it. Liquid lies above
    # the liquid curve, vapor below the vapor curve, and both between them. A tie line at #7 bar
    # joins a liquid with #8 benzene to a vapor with #9. In panel (b), at #10 atm and #11 to #12
    # K, the liquid curve falls from #13 K for toluene to #14 K for benzene and bows downward;
    # the vapor curve bows upward, with vapor above. A staircase of four steps, each across to
    # the vapor curve and down to the liquid curve, climbs from #15 to #16 benzene.
    "s74-f1-long": 'Beide Felder zeigen waagerecht den Stoffmengenanteil des Benzols von #0 bis #1. In Feld (a), bei #2 K und #3 bis #4 bar, ist die durchgezogene Flüssigkeitskurve eine Gerade von #5 bar für reines Toluol bis #6 bar für reines Benzol, und die gestrichelte Dampfkurve hängt unter ihr durch. Flüssigkeit liegt oberhalb der Flüssigkeitskurve, Dampf unterhalb der Dampfkurve und beides dazwischen. Eine Konode bei #7 bar verbindet eine Flüssigkeit mit dem Stoffmengenanteil #8 Benzol mit einem Dampf mit #9. In Feld (b), bei #10 atm und #11 bis #12 K, fällt die Flüssigkeitskurve von #13 K für Toluol auf #14 K für Benzol und ist nach unten gewölbt; die Dampfkurve ist nach oben gewölbt, mit dem Dampf darüber. Eine Treppe aus vier Stufen, jede waagerecht bis zur Dampfkurve und senkrecht hinab zur Flüssigkeitskurve, steigt von #15 bis #16 Benzol.',
    # s74-f2-alt (134 characters)
    # numbers: #0=1, #1=0.9
    # Measured boiling diagram of ethanol and water at #0 atm: the liquid and vapor curves meet
    # at a minimum near #1 ethanol, the azeotrope.
    "s74-f2-alt": 'Gemessenes Siedediagramm von Ethanol und Wasser bei #0 atm: Flüssigkeits- und Dampfkurve treffen sich in einem Minimum nahe #1 Ethanol, dem Azeotrop.',
    # s74-f2-long (793 characters)
    # numbers: #0=0, #1=1, #2=349.5, #3=378, #4=373.12, #5=0.018, #6=0.18, #7=0.80, #8=1.00,
    # #9=351.20, #10=351.50, #11=0.895, #12=351.26, #13=351.45
    # Panel (a) has the mole fraction of ethanol from #0 to #1 across and temperature from #2 to
    # #3 K up. Filled circles on a solid line give the boiling point of the liquid, open squares
    # on a dashed line the vapor composition at the same temperature. Both curves start at #4 K
    # for pure water. The liquid curve falls steeply at first while the vapor curve falls
    # gently, so a liquid with #5 ethanol gives a vapor with #6. Toward high ethanol content the
    # curves converge and flatten. Panel (b) enlarges #7 to #8 ethanol and #9 to #10 K. Below
    # the azeotropic ethanol mole fraction, the vapor squares lie to the right of the liquid
    # circles; above it, to the left. The curves meet at the azeotrope, #11 ethanol and #12 K,
    # the lowest temperature on the diagram, and rise to #13 K for pure ethanol.
    "s74-f2-long": 'Feld (a) zeigt waagerecht den Stoffmengenanteil des Ethanols von #0 bis #1 und senkrecht die Temperatur von #2 bis #3 K. Gefüllte Kreise auf einer durchgezogenen Linie geben den Siedepunkt der Flüssigkeit an, offene Quadrate auf einer gestrichelten Linie die Zusammensetzung des Dampfes bei derselben Temperatur. Beide Kurven beginnen bei #4 K für reines Wasser. Die Flüssigkeitskurve fällt zuerst steil, die Dampfkurve flach, sodass eine Flüssigkeit mit #5 Ethanol einen Dampf mit #6 liefert. Zu hohem Ethanolgehalt hin laufen die Kurven zusammen und werden flach. Feld (b) vergrößert den Bereich von #7 bis #8 Ethanol und #9 bis #10 K. Unterhalb des azeotropen Stoffmengenanteils des Ethanols liegen die Quadrate des Dampfes rechts von den Kreisen der Flüssigkeit, oberhalb davon links. Die Kurven treffen sich im Azeotrop bei #11 Ethanol und #12 K, der tiefsten Temperatur des Diagramms, und steigen für reines Ethanol auf #13 K.',
    # s74-f3-alt (137 characters)
    # Measured freezing diagram of benzene and cyclohexane: each freezing point falls as the
    # other liquid is added, down to the eutectic point.
    "s74-f3-alt": 'Gemessenes Schmelzdiagramm von Benzol und Cyclohexan: Jeder Gefrierpunkt sinkt, wenn die andere Flüssigkeit zugegeben wird, bis zum eutektischen Punkt.',
    # s74-f3-long (784 characters)
    # numbers: #0=0, #1=1, #2=223, #3=284, #4=0.271, #5=232.11
    # The horizontal axis shows the mole fraction of benzene from #0 to #1, the vertical axis
    # temperature from #2 to #3 K. Open squares joined by a dashed line, measured, fall from the
    # freezing point of pure cyclohexane at the left edge, near the top of the axis, as benzene
    # is added; here solid cyclohexane freezes out. Filled circles joined by a solid line,
    # measured, fall from the freezing point of pure benzene at the right edge as cyclohexane is
    # added; here solid benzene freezes out. The two lines meet at the eutectic point, a diamond
    # at #4 benzene and #5 K, which lies on a horizontal line at that temperature. Above the two
    # lines the mixture is liquid; between each line and the horizontal line, liquid coexists
    # with one solid; below the horizontal line both solids coexist.
    "s74-f3-long": 'Die waagerechte Achse zeigt den Stoffmengenanteil des Benzols von #0 bis #1, die senkrechte Achse die Temperatur von #2 bis #3 K. Gemessene offene Quadrate, die durch eine gestrichelte Linie verbunden sind, fallen vom Gefrierpunkt des reinen Cyclohexans am linken Rand, nahe dem oberen Ende der Achse, ab, wenn Benzol zugegeben wird; hier friert festes Cyclohexan aus. Gemessene gefüllte Kreise, die durch eine durchgezogene Linie verbunden sind, fallen vom Gefrierpunkt des reinen Benzols am rechten Rand ab, wenn Cyclohexan zugegeben wird; hier friert festes Benzol aus. Die beiden Linien treffen sich im eutektischen Punkt, einer Raute bei #4 Benzol und #5 K, die auf einer waagerechten Linie bei dieser Temperatur liegt. Oberhalb der beiden Linien ist die Mischung flüssig; zwischen jeder Linie und der waagerechten Linie steht Flüssigkeit mit einem Feststoff im Gleichgewicht; unterhalb der waagerechten Linie liegen beide Feststoffe nebeneinander vor.',
    # s74-p1-n-word (5 characters)
    "s74-p1-n-word": "acht",  # auto from "eight": check the grammar in context
    # s74-p1-Nhand-word (5 characters)
    "s74-p1-Nhand-word": "acht",  # auto from "eight": check the grammar in context
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

