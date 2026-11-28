"""German strings for Section 7.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch07/ch07_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch07_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch07_02_mixing.pdf, ch07_02_mixing.svg
    #   as received: "minimum, $-$ln 2"
    "minimum, $-$ln #0": 'Minimum, $-$ln #0',
    "sum,\n$\\Delta_\\mathrm{mix}G/nRT$": 'Summe,\n$\\Delta_\\mathrm{mix}G/nRT$',
    "Mole fraction of B, $x_\\mathrm{B}$": 'Stoffmengenanteil von B, $x_\\mathrm{B}$',
    "$\\Delta_\\mathrm{mix}G/nRT$ and its two terms": '$\\Delta_\\mathrm{mix}G/nRT$ und seine beiden Terme',
    # ch07_02_raoult.pdf, ch07_02_raoult.svg
    "total, $p$": 'gesamt, $p$',
    "benzene, $p_\\mathrm{C_6H_6}$": 'Benzol, $p_\\mathrm{C_6H_6}$',
    "toluene,\n$p_\\mathrm{C_7H_8}$": 'Toluol,\n$p_\\mathrm{C_7H_8}$',
    "circles: measured\ntotal pressure": 'Kreise: gemessener\nGesamtdruck',
    "Mole fraction of benzene in the liquid, $x_\\mathrm{C_6H_6}$": 'Stoffmengenanteil des Benzols, $x_\\mathrm{C_6H_6}$',
    "Vapor pressure, $p$/bar": 'Dampfdruck, $p$/bar',
    # ch07_02_deviation.pdf, ch07_02_deviation.svg
    # "ethanol": "Ethanol",  (common.py)
    "water": 'Wasser',
    "Henry": 'Henry',
    "Raoult": 'Raoult',
    "Mole fraction of ethanol in the liquid, $x_\\mathrm{ethanol}$": 'Stoffmengenanteil des Ethanols, $x_\\mathrm{Ethanol}$',
    "Partial pressure relative to the\npure liquid, $p_\\mathrm{J}/p_\\mathrm{J}^{*}$": 'Partialdruck relativ zur\nreinen Flüssigkeit, $p_\\mathrm{J}/p_\\mathrm{J}^{*}$',
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$x_\\mathrm{A}\\,\\ln x_\\mathrm{A}$", "$x_\\mathrm{B}\\,\\ln x_\\mathrm{B}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch07_02_deviation.csv
    "Mole fraction of ethanol in the liquid": 'Stoffmengenanteil des Ethanols in der Flüssigkeit',
    "Boiling point/K": 'Siedepunkt/K',
    "Ethanol, p/p*": 'Ethanol, p/p*',
    "Water, p/p*": 'Wasser, p/p*',
    # ch07_02_mixing.csv
    "Mole fraction of B": 'Stoffmengenanteil von B',
    "Gibbs energy of mixing / nRT": 'Freie Mischungsenthalpie / nRT',
    # ch07_02_raoult.csv
    "Mole fraction of benzene": 'Stoffmengenanteil des Benzols',
    "Benzene partial pressure (Raoult)/bar": 'Partialdruck Benzol (Raoult)/bar',
    "Toluene partial pressure (Raoult)/bar": 'Partialdruck Toluol (Raoult)/bar',
    "Total pressure (Raoult)/bar": 'Gesamtdruck (Raoult)/bar',
    "Total pressure measured/bar": 'Gesamtdruck gemessen/bar',
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s72-fig1-alt (143 characters)
    # Graph of the Gibbs energy of mixing of two ideal gases against composition: negative
    # throughout, lowest at equal amounts, steepest at the ends.
    "s72-fig1-alt": 'Diagramm der freien Mischungsenthalpie zweier idealer Gase gegen die Zusammensetzung: überall negativ, am tiefsten bei gleichen Stoffmengen.',
    # s72-fig1-long (641 characters)
    # numbers: #0=0, #1=1, #2=−0.78, #3=0.05, #4=−0.368, #5=0.632, #6=0.01, #7=−4.60, #8=2,
    # #9=−0.693
    # The horizontal axis shows the mole fraction of B from #0 to #1, the vertical axis the
    # Gibbs energy of mixing divided by nRT, from #2 to #3. A dotted line marks zero. A dashed
    # curve, the term xA ln xA of component A, starts at zero for pure A, dips to its lowest
    # value, #4, at a mole fraction of B of #5, and returns to zero for pure B. A dash-dot
    # curve, the term xB ln xB, is its mirror image. The solid curve is their sum: it is zero
    # only for the pure substances, falls steeply from both ends (its slope at a mole fraction
    # of B of #6 is already #7), and reaches its minimum, −ln #8 = #9, at equal amounts, marked
    # by a dot.
    "s72-fig1-long": 'Die waagerechte Achse zeigt den Stoffmengenanteil von B von #0 bis #1, die senkrechte Achse die freie Mischungsenthalpie, geteilt durch nRT, von #2 bis #3. Eine gepunktete Linie markiert null. Eine gestrichelte Kurve, der Term xA ln xA der Komponente A, beginnt bei null für reines A, sinkt bei einem Stoffmengenanteil von B von #5 auf ihren tiefsten Wert, #4, und kehrt für reines B zu null zurück. Eine strichpunktierte Kurve, der Term xB ln xB, ist ihr Spiegelbild. Die durchgezogene Kurve ist ihre Summe: Sie ist nur für die reinen Stoffe null, fällt von beiden Enden steil ab (ihre Steigung bei einem Stoffmengenanteil von B von #6 beträgt schon #7) und erreicht bei gleichen Stoffmengen ihr Minimum, −ln #8 = #9, das ein Punkt markiert.',
    # s72-fig2-alt (146 characters)
    # Graph of vapor pressures over benzene–toluene solutions: partial pressures and their sum
    # are straight lines; measured totals lie close to the sum.
    "s72-fig2-alt": 'Diagramm der Dampfdrücke über Benzol-Toluol-Lösungen: Partialdrücke und ihre Summe sind Geraden; die gemessenen Gesamtdrücke liegen nahe der Summe.',
    # s72-fig2-long (545 characters)
    # numbers: #0=0, #1=1, #2=0, #3=1.1, #4=0, #5=1.01, #6=0.389, #7=0, #8=0.389, #9=1.01, #10=3
    # The horizontal axis shows the mole fraction of benzene in the liquid from #0 to #1, the
    # vertical axis the vapor pressure from #2 to #3 bar. A dashed straight line, the partial
    # pressure of benzene, rises from #4 to #5 bar, the vapor pressure of pure benzene. A
    # dash-dot straight line, the partial pressure of toluene, falls from #6 bar for pure
    # toluene to #7. The solid line, their sum, runs straight from #8 to #9 bar. Eleven open
    # circles, the measured total pressures, lie on the solid line across the whole range,
    # within #10 percent of it.
    "s72-fig2-long": 'Die waagerechte Achse zeigt den Stoffmengenanteil des Benzols in der Flüssigkeit von #0 bis #1, die senkrechte Achse den Dampfdruck von #2 bis #3 bar. Eine gestrichelte Gerade, der Partialdruck des Benzols, steigt von #4 auf #5 bar, den Dampfdruck von reinem Benzol. Eine strichpunktierte Gerade, der Partialdruck des Toluols, fällt von #6 bar für reines Toluol auf #7. Die durchgezogene Linie, ihre Summe, verläuft gerade von #8 bis #9 bar. Elf offene Kreise, die gemessenen Gesamtdrücke, liegen über den ganzen Bereich auf der durchgezogenen Linie und weichen höchstens um #10 Prozent von ihr ab.',
    # s72-fig3-alt (132 characters)
    # Graph of ethanol and water partial pressures relative to the pure liquids: both lie above
    # Raoult's law except near the pure liquids.
    "s72-fig3-alt": 'Diagramm der Partialdrücke von Ethanol und Wasser relativ zu den reinen Flüssigkeiten: beide über dem Raoultschen Gesetz, außer nahe den reinen Stoffen.',
    # s72-fig3-long (781 characters)
    # numbers: #0=0, #1=1, #2=0, #3=1.1, #4=0, #5=0.61, #6=0.488, #7=0.488, #8=0.75, #9=0.512,
    # #10=2.5, #11=5
    # The horizontal axis shows the mole fraction of ethanol in the liquid from #0 to #1, the
    # vertical axis each component's partial pressure divided by the vapor pressure of the pure
    # liquid at the same temperature, from #2 to #3. Two dotted diagonals are Raoult's law. The
    # ethanol points, circles on a solid line, rise steeply from #4, reach #5 at an ethanol mole
    # fraction of #6 (Raoult: #7), and merge with the Raoult line near pure ethanol. The water
    # points, squares on a dashed line, start on the Raoult line near pure water, are #8 at the
    # same composition (Raoult: #9), and fall to zero at pure ethanol along a thin dashed Henry
    # line, slope #10 against the water mole fraction. A second Henry line, slope about #11,
    # runs from zero through the most dilute ethanol point only.
    "s72-fig3-long": 'Die waagerechte Achse zeigt den Stoffmengenanteil des Ethanols in der Flüssigkeit von #0 bis #1, die senkrechte Achse den Partialdruck jeder Komponente, geteilt durch den Dampfdruck der reinen Flüssigkeit bei derselben Temperatur, von #2 bis #3. Zwei gepunktete Diagonalen stellen das Raoultsche Gesetz dar. Die Punkte des Ethanols, Kreise auf einer durchgezogenen Linie, steigen von #4 aus steil an, erreichen bei einem Stoffmengenanteil des Ethanols von #6 den Wert #5 (Raoult: #7) und gehen nahe reinem Ethanol in die Raoult-Gerade über. Die Punkte des Wassers, Quadrate auf einer gestrichelten Linie, beginnen nahe reinem Wasser auf der Raoult-Geraden, liegen bei derselben Zusammensetzung bei #8 (Raoult: #9) und fallen zu reinem Ethanol hin entlang einer dünnen gestrichelten Henry-Geraden mit der Steigung #10 gegen den Stoffmengenanteil des Wassers auf null. Eine zweite Henry-Gerade mit einer Steigung von etwa #11 verläuft von null aus nur durch den verdünntesten Punkt des Ethanols.',
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

