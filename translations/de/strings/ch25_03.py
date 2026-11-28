"""German strings for Section 25.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch25/ch25_03.py. German filled by the Chapter 25 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch25_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch25_03_qr.pdf, ch25_03_qr.svg
    "Reduced temperature, $T$/Θ$_\\mathrm{R}$": "Reduzierte Temperatur, $T$/Θ$_\\mathrm{R}$",
    "Rotational partition function, $q_\\mathrm{R}$": "Rotationszustandssumme, $q_\\mathrm{R}$",
    "sum over levels": ("Summe über\ndie Niveaus", {"dx": 0.2}),
    "$T$/Θ$_\\mathrm{R}$ (integral)": "$T$/Θ$_\\mathrm{R}$ (Integral)",
    # ch25_03_para.pdf, ch25_03_para.svg
    "hydrogen boils": "Wasserstoff siedet",
    "nitrogen boils": "Stickstoff siedet",
    "high-temperature limit": "Hochtemperaturgrenzwert",
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    "Equilibrium para-hydrogen/%": "Parawasserstoff im Gleichgewicht/%",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$q_\\mathrm{R}$ = 1"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch25_03_para.csv
    "Temperature, T/K": "Temperatur, T/K",
    "Para-hydrogen at equilibrium, computed (%)": "Parawasserstoff im Gleichgewicht, berechnet (%)",
    "Para-hydrogen at equilibrium, tabulated (%)": "Parawasserstoff im Gleichgewicht, tabelliert (%)",
    # ch25_03_qr.csv
    "Reduced temperature, T/ΘR": "Reduzierte Temperatur, T/ΘR",
    "qR, sum over levels": "qR, Summe über die Niveaus",
    "qR, integral T/ΘR": "qR, Integral T/ΘR",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s253-ch4-c3axes (4 characters)
    "s253-ch4-c3axes": "vier",  # auto from "four": check the grammar in context
    # s253-ch4-c2 (5 characters)
    "s253-ch4-c2": "drei",  # auto from "three": check the grammar in context
    # s253-f1-alt (132 characters)
    # numbers: #0=1
    # Graph of the rotational partition function against T/ΘR: the sum over levels starts at #0
    # and runs just above the straight line T/ΘR.
    "s253-f1-alt": ("Rotationszustandssumme gegen T/ΘR: Die Summe über die Niveaus beginnt bei #0 "
        "und verläuft knapp über der Geraden T/ΘR."),
    # s253-f1-long (636 characters)
    # numbers: #0=0, #1=10, #2=0, #3=11, #4=1, #5=0.3, #6=5, #7=5.35, #8=6.5, #9=10, #10=10.3,
    # #11=3.3, #12=1
    # The horizontal axis is the reduced temperature T/ΘR from #0 to #1; the vertical axis is
    # the rotational partition function from #2 to #3. The solid curve, the sum over the levels
    # of a heteronuclear rigid rotor, starts at #4 at low temperature, where only the lowest
    # level is populated, and bends upward into a nearly straight line. The dashed line is the
    # integral T/ΘR, which starts at zero. At higher reduced temperature, the two run parallel,
    # the sum higher by about #5: at T/ΘR = #6 the sum is #7 and the integral #8 percent below
    # it, and at T/ΘR = #9 the sum is #10 and the integral #11 percent below it. A dotted line
    # marks qR = #12.
    "s253-f1-long": (
        "Die waagerechte Achse ist die reduzierte Temperatur T/ΘR von #0 bis #1, die senkrechte "
        "Achse die Rotationszustandssumme von #2 bis #3. Die durchgezogene Kurve, die Summe über die "
        "Niveaus eines heteronuklearen starren Rotors, beginnt bei tiefer Temperatur, wo nur das "
        "tiefste Niveau besetzt ist, bei #4 und biegt nach oben in einen nahezu geradlinigen Verlauf "
        "ein. Die gestrichelte Linie ist das Integral T/ΘR, das bei null beginnt. Bei höherer "
        "reduzierter Temperatur verlaufen beide parallel, die Summe um etwa #5 höher: Bei T/ΘR = #6 "
        "beträgt die Summe #7, und das Integral liegt #8 Prozent darunter; bei T/ΘR = #9 beträgt die "
        "Summe #10, und das Integral liegt #11 Prozent darunter. Eine gepunktete Linie markiert "
        "qR = #12."),
    # s253-f2-alt (144 characters)
    # numbers: #0=99, #1=25, #2=1, #3=25, #4=200
    # Graph of equilibrium percent para-hydrogen against temperature: above #0 percent below #1
    # K, within #2 point of the #3 percent limit above #4 K.
    "s253-f2-alt": ("Anteil des Parawasserstoffs im Gleichgewicht gegen die Temperatur: über #0 Prozent "
        "unter #1 K, über #4 K bis auf #2 Punkt am Grenzwert #3 Prozent."),
    # s253-f2-long (681 characters)
    # numbers: #0=0, #1=400, #2=0, #3=105, #4=99, #5=25, #6=99.8, #7=20.37, #8=50, #9=77.35,
    # #10=1, #11=25, #12=200, #13=0.1
    # The horizontal axis is the temperature from #0 to #1 K; the vertical axis is the
    # percentage of hydrogen molecules in the para form at equilibrium, from #2 to #3. The solid
    # curve, computed from the rigid-rotor levels, stays above #4 percent up to #5 K, is #6
    # percent at the boiling point of hydrogen, #7 K, falls steeply through #8 percent at the
    # boiling point of nitrogen, #9 K, and comes within #10 percentage point of the dashed
    # horizontal line at #11 percent, the high-temperature limit, above #12 K. Open circles, the
    # tabulated values computed from the measured levels, lie on the curve within about #13
    # percentage point. Dotted vertical lines mark the two boiling points.
    "s253-f2-long": (
        "Die waagerechte Achse ist die Temperatur von #0 bis #1 K, die senkrechte Achse der Anteil "
        "der Wasserstoffmoleküle in der Paraform im Gleichgewicht, in Prozent von #2 bis #3. Die "
        "durchgezogene Kurve, berechnet aus den Niveaus des starren Rotors, bleibt bis #5 K über #4 "
        "Prozent, beträgt #6 Prozent am Siedepunkt von Wasserstoff (#7 K), fällt steil, durchläuft "
        "#8 Prozent am Siedepunkt von Stickstoff (#9 K) und kommt oberhalb von #12 K bis auf #10 "
        "Prozentpunkt an die gestrichelte waagerechte Linie bei #11 Prozent heran, den "
        "Hochtemperaturgrenzwert. Offene Kreise, die aus den gemessenen Niveaus berechneten "
        "tabellierten Werte, liegen bis auf etwa #13 Prozentpunkte auf der Kurve. Gepunktete "
        "senkrechte Linien markieren die beiden Siedepunkte."),
    # s253-p3-bz-c2 (3 characters)
    "s253-p3-bz-c2": "sechs",  # auto from "six": check the grammar in context
    # s253-p3-bf3-c2 (5 characters)
    "s253-p3-bf3-c2": "drei",  # auto from "three": check the grammar in context
    # s253-p3-c2h4-c2 (5 characters)
    "s253-p3-c2h4-c2": "drei",  # auto from "three": check the grammar in context
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

