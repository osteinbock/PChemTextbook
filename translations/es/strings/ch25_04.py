"""Spanish strings for Section 25.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch25/ch25_04.py. Spanish filled by the Chapter 25 translator (es_tr25), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch25_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch25_04_n2.pdf, ch25_04_n2.svg
    "ideal gas,\nhypothetical": "gas ideal,\nhipotético",
    #   as received: "boils at\n77.35 K"
    "boils at\n#0 K": "hierve a\n#0 K",
    "translation": "traslación",
    "rotation": "rotación",
    "vibration": "vibración",
    "tables": "tablas",
    # "Temperature, $T$/K (logarithmic scale)": "Temperatura, $T$/K (escala logarítmica)",  (common.py)
    "Molar heat capacity, $C_{V,\\mathrm{m}}/R$": "Capacidad calorífica molar, $C_{V,\\mathrm{m}}/R$",
    # ch25_04_hydrogen.pdf, ch25_04_hydrogen.svg
    "equilibrium mixture": "mezcla en equilibrio",
    "para-hydrogen": "parahidrógeno",
    #   as received: "normal hydrogen\n(frozen 3 : 1 mixture)"
    "normal hydrogen\n(frozen #0 : #1 mixture)": ("hidrógeno normal\n(mezcla congelada #0 : #1)",
                                                  {"dx": -20, "dy": -0.12}),
    "points: tabulated (computed)": "puntos: tabulados (calculados)",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Rotational heat capacity, $C_{V,\\mathrm{m}}$(rot)/$R$":
        "Capacidad calorífica rotacional,\n$C_{V,\\mathrm{m}}$(rot)/$R$",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch25_04_hydrogen.csv, ch25_04_n2.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    # ch25_04_hydrogen.csv
    "Equilibrium mixture CV,m(rot)/R (computed)": "Mezcla en equilibrio CV,m(rot)/R (calculada)",
    "Para-hydrogen CV,m(rot)/R (computed)": "Parahidrógeno CV,m(rot)/R (calculada)",
    "Ortho-hydrogen CV,m(rot)/R (computed)": "Ortohidrógeno CV,m(rot)/R (calculada)",
    "Normal hydrogen, frozen #0:#1, CV,m(rot)/R (computed)":
        "Hidrógeno normal, congelado #0:#1, CV,m(rot)/R (calculada)",
    "Normal hydrogen (Cp,m − #0/#1 R)/R (tabulated, computed)":
        "Hidrógeno normal (Cp,m − #0/#1 R)/R (tabulada, calculada)",
    "Para-hydrogen (Cp,m − #0/#1 R)/R (tabulated, computed)":
        "Parahidrógeno (Cp,m − #0/#1 R)/R (tabulada, calculada)",
    # ch25_04_n2.csv
    "Translation CV,m/R (computed)": "Traslación CV,m/R (calculada)",
    "Rotation CV,m/R (computed)": "Rotación CV,m/R (calculada)",
    "Vibration CV,m/R (computed)": "Vibración CV,m/R (calculada)",
    "Total CV,m/R (computed)": "Total CV,m/R (calculada)",
    "Tabulated (Cp,m − R)/R (NIST-JANAF)": "Tabulada (Cp,m − R)/R (NIST-JANAF)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s254-fig1-alt (138 characters)
    # numbers: #0=3, #1=2, #2=3, #3=0.41, #4=1000
    # Graph of nitrogen's heat capacity against temperature: translation gives #0/#1 R, rotation
    # adds R near #2 K, vibration only #3 R at #4 K.
    "s254-fig1-alt": (
        "Capacidad calorífica del nitrógeno frente a T: la traslación da #0/#1 R, la rotación añade R "
        "cerca de #2 K y la vibración, solo #3 R, a #4 K."),
    # s254-fig1-long (811 characters)
    # numbers: #0=0.3, #1=6000, #2=0, #3=4.1, #4=3, #5=2, #6=5, #7=2, #8=7, #9=2, #10=1.5,
    # #11=1.1, #12=2.3, #13=1, #14=6, #15=0.41, #16=1000, #17=0.97, #18=6000, #19=77.35,
    # #20=100, #21=6000, #22=1000, #23=3.60, #24=6000, #25=3.47
    # The horizontal axis gives the temperature on a logarithmic scale from #0 to #1 kelvin; the
    # vertical axis gives the molar heat capacity at constant volume divided by R, from #2 to
    # #3, with dotted lines at #4/#5, #6/#7, and #8/#9. Three stacked bands, computed for a
    # rigid rotor and a harmonic oscillator, add up to the total, a solid line. Translation, the
    # lowest band, is #10 at every temperature. Rotation, hatched, overshoots to #11 near #12
    # kelvin and settles at #13 above about #14 kelvin. Vibration, the top band, reaches #15 at
    # #16 kelvin and #17 at #18 kelvin. A dashed line marks the boiling point, #19 kelvin; left
    # of it the gas is hypothetical. Open circles, tabulated values from #20 to #21 kelvin, lie
    # on the total up to #22 kelvin and rise above it to #23 at #24 kelvin, where the total is
    # #25.
    "s254-fig1-long": (
        "El eje horizontal da la temperatura en escala logarítmica, de #0 a #1 kelvin; el eje vertical "
        "da la capacidad calorífica molar a volumen constante dividida por R, de #2 a #3, con líneas "
        "punteadas en #4/#5, #6/#7 y #8/#9. Tres bandas apiladas, calculadas para un rotor rígido y un "
        "oscilador armónico, suman el total, una línea continua. La traslación, la banda inferior, vale "
        "#10 a toda temperatura. La rotación, rayada, sube transitoriamente hasta #11 cerca de #12 "
        "kelvin y se estabiliza en #13 por encima de unos #14 kelvin. La vibración, la banda superior, alcanza "
        "#15, a #16 kelvin, y #17, a #18 kelvin. Una línea discontinua marca el punto de ebullición, "
        "#19 kelvin; a su izquierda, el gas es hipotético. Los círculos vacíos, valores tabulados entre "
        "#20 y #21 kelvin, quedan sobre el total hasta #22 kelvin y suben por encima de él hasta #23, a "
        "#24 kelvin, donde el total vale #25."),
    # s254-fig2-alt (141 characters)
    # numbers: #0=49
    # Graph of the rotational heat capacity of hydrogen against temperature: the equilibrium
    # mixture peaks near #0 K, normal hydrogen rises slowly.
    "s254-fig2-alt": (
        "Capacidad calorífica rotacional del hidrógeno frente a T: la mezcla en equilibrio tiene un "
        "máximo cerca de #0 K; el hidrógeno normal sube despacio."),
    # s254-fig2-long (810 characters)
    # numbers: #0=20, #1=350, #2=0, #3=2.3, #4=1, #5=2.07, #6=49, #7=0.69, #8=150, #9=1,
    # #10=0.02, #11=50, #12=1.47, #13=170, #14=1.09, #15=300, #16=3, #17=1, #18=0.02, #19=60,
    # #20=0.96, #21=300
    # The horizontal axis gives the temperature from #0 to #1 kelvin; the vertical axis gives
    # the rotational part of the molar heat capacity divided by R, from #2 to #3, with a dotted
    # line at #4, the classical value. Three curves are computed for a rigid rotor. The solid
    # curve, the equilibrium mixture, rises to a sharp peak of #5 near #6 kelvin and falls to #7
    # at #8 kelvin before approaching #9. The dashed curve, para-hydrogen, is only #10 at #11
    # kelvin, peaks at #12 near #13 kelvin, and falls to #14 at #15 kelvin. The dash-dot curve,
    # normal hydrogen as a frozen #16 to #17 mixture of ortho and para, is only #18 at #19
    # kelvin and rises slowly to #20 at #21 kelvin. Open circles and open squares, tabulated
    # values for normal and para-hydrogen computed from the levels, lie on the dash-dot and
    # dashed curves.
    "s254-fig2-long": (
        "El eje horizontal da la temperatura, de #0 a #1 kelvin; el eje vertical da la parte rotacional "
        "de la capacidad calorífica molar dividida por R, de #2 a #3, con una línea punteada en #4, el "
        "valor clásico. Las tres curvas están calculadas para un rotor rígido. La curva continua, la "
        "mezcla en equilibrio, sube hasta un máximo pronunciado de #5 cerca de #6 kelvin y baja hasta "
        "#7, a #8 kelvin, antes de acercarse a #9. La curva discontinua, el parahidrógeno, vale solo "
        "#10, a #11 kelvin; tiene su máximo, #12, cerca de #13 kelvin, y baja hasta #14, a #15 kelvin. "
        "La curva de trazo y punto, el hidrógeno normal como mezcla congelada de orto y para en "
        "proporción de #16 a #17, vale solo #18, a #19 kelvin, y sube despacio hasta #20, a #21 kelvin. "
        "Los círculos vacíos y los cuadrados vacíos, valores tabulados para el hidrógeno normal y el "
        "parahidrógeno calculados a partir de los niveles, quedan sobre las curvas de trazo y punto y "
        "discontinua."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
