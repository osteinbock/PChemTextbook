"""Spanish strings for Section 25.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch25/ch25_03.py. Spanish filled by the Chapter 25 translator (es_tr25), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch25_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch25_03_qr.pdf, ch25_03_qr.svg
    "Reduced temperature, $T$/Θ$_\\mathrm{R}$": "Temperatura reducida, $T$/Θ$_\\mathrm{R}$",
    "Rotational partition function, $q_\\mathrm{R}$": "Función de partición rotacional, $q_\\mathrm{R}$",
    "sum over levels": ("suma sobre\nlos niveles", {"dx": 0.2}),
    "$T$/Θ$_\\mathrm{R}$ (integral)": "$T$/Θ$_\\mathrm{R}$ (integral)",
    # ch25_03_para.pdf, ch25_03_para.svg
    "hydrogen boils": "hierve el hidrógeno",
    "nitrogen boils": "hierve el nitrógeno",
    "high-temperature limit": "límite de alta temperatura",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Equilibrium para-hydrogen/%": "Parahidrógeno en el equilibrio/%",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$q_\\mathrm{R}$ = 1"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch25_03_para.csv
    "Temperature, T/K": "Temperatura, T/K",
    "Para-hydrogen at equilibrium, computed (%)": "Parahidrógeno en el equilibrio, calculado (%)",
    "Para-hydrogen at equilibrium, tabulated (%)": "Parahidrógeno en el equilibrio, tabulado (%)",
    # ch25_03_qr.csv
    "Reduced temperature, T/ΘR": "Temperatura reducida, T/ΘR",
    "qR, sum over levels": "qR, suma sobre los niveles",
    "qR, integral T/ΘR": "qR, integral T/ΘR",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s253-ch4-c3axes (4 characters)
    "s253-ch4-c3axes": "cuatro",  # auto from "four": checked in context (ejes)
    # s253-ch4-c2 (5 characters)
    "s253-ch4-c2": "tres",  # auto from "three": checked in context (medias vueltas)
    # s253-f1-alt (132 characters)
    # numbers: #0=1
    # Graph of the rotational partition function against T/ΘR: the sum over levels starts at #0
    # and runs just above the straight line T/ΘR.
    "s253-f1-alt": (
        "Gráfica de la función de partición rotacional en función de T/ΘR: la suma sobre los niveles "
        "empieza en #0 y va justo por encima de la recta T/ΘR."),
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
        "El eje horizontal es la temperatura reducida T/ΘR, de #0 a #1; el eje vertical es la función "
        "de partición rotacional, de #2 a #3. La curva continua, la suma sobre los niveles de un rotor "
        "rígido heteronuclear, empieza en #4 a baja temperatura, donde solo está poblado el nivel más "
        "bajo, y se curva hacia arriba hasta convertirse en una línea casi recta. La línea discontinua "
        "es la integral T/ΘR, que empieza en cero. A temperaturas reducidas mayores, las dos van "
        "paralelas, con la suma aproximadamente #5 por encima: para T/ΘR = #6, la suma vale #7 y la "
        "integral queda un #8 por ciento por debajo, y para T/ΘR = #9, la suma vale #10 y la integral "
        "queda un #11 por ciento por debajo. Una línea punteada marca qR = #12."),
    # s253-f2-alt (144 characters)
    # numbers: #0=99, #1=25, #2=1, #3=25, #4=200
    # Graph of equilibrium percent para-hydrogen against temperature: above #0 percent below #1
    # K, within #2 point of the #3 percent limit above #4 K.
    "s253-f2-alt": (
        "Porcentaje de parahidrógeno en el equilibrio frente a T: más del #0 por ciento por debajo de #1 K y a "
        "#2 punto del límite del #3 por ciento por encima de #4 K."),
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
        "El eje horizontal es la temperatura, de #0 a #1 K; el eje vertical es el porcentaje de "
        "moléculas de hidrógeno en la forma para en el equilibrio, de #2 a #3. La curva continua, "
        "calculada a partir de los niveles del rotor rígido, se mantiene por encima del #4 por ciento "
        "hasta #5 K; vale #6 por ciento en el punto de ebullición del hidrógeno, #7 K; baja "
        "bruscamente y pasa por el #8 por ciento en el punto de ebullición del nitrógeno, #9 K, y por "
        "encima de #12 K queda a menos de #10 punto porcentual de la línea horizontal discontinua del "
        "#11 por ciento, el límite de alta temperatura. Los círculos vacíos, los valores tabulados "
        "calculados a partir de los niveles medidos, quedan sobre la curva con diferencias de "
        "aproximadamente #13 puntos porcentuales como máximo. Unas líneas verticales punteadas marcan "
        "los dos puntos de ebullición."),
    # s253-p3-bz-c2 (3 characters)
    "s253-p3-bz-c2": "seis",  # auto from "six": checked in context (medias vueltas)
    # s253-p3-bf3-c2 (5 characters)
    "s253-p3-bf3-c2": "tres",  # auto from "three": checked in context
    # s253-p3-c2h4-c2 (5 characters)
    "s253-p3-c2h4-c2": "tres",  # auto from "three": checked in context
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
