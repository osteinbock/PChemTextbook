"""Spanish strings for Section 13.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch13/ch13_03.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch13_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch13_03_levels.pdf, ch13_03_levels.svg
    "limit": "límite",
    #   as received: "Energy above the level $n$ = 2, ($E_n-E_2$)/eV"
    "Energy above the level $n$ = #0, ($E_n-E_2$)/eV": (
        "Energía sobre el nivel $n$ = #0, ($E_n-E_2$)/eV"),
    # ch13_03_solids.pdf, ch13_03_solids.svg
    # "Temperature, $T$/K (logarithmic scale)": "Temperatura, $T$/K (escala logarítmica)",  (common.py)
    #   as received: "Heat capacity over 3$R$, $C_{p,\\mathrm{m}}/3R$"
    "Heat capacity over #0$R$, $C_{p,\\mathrm{m}}/3R$": (
        "Capacidad calorífica entre #0$R$, $C_{p,\\mathrm{m}}/3R$"),
    "lead": "plomo",
    "copper": "cobre",
    "graphite": "grafito",
    "classical value": "valor clásico",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "656.3 nm", "486.1 nm", "434.0 nm", "410.2 nm", "397.0 nm", "388.9 nm", "383.5 nm", "$n$ =
#   2", "$n$ = 3", "$n$ = 4", "$n$ = 5", "$n$ = 6", "$n$ = 7", "$n$ = 8", "$n$ = 9"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch13_03_levels.csv
    "Level n": "Nivel n",
    "Energy above n = 2/eV (computed from the fit)": (
        "Energía sobre n = 2/eV (calculada con el ajuste)"),
    "Wavelength of the line from n to 2/nm (measured in air)": (
        "Longitud de onda de la línea de n a 2/nm (medida en el aire)"),
    # ch13_03_levels.csv (body)
    "limit": "límite",
    # ch13_03_solids.csv
    "Solid": "Sólido",
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Cp,m/(J K-1 mol-1) (measured, JANAF)": "Cp,m/(J K-1 mol-1) (medida, JANAF)",
    "Cp,m/3R (measured)": "Cp,m/3R (medida)",
    "Einstein CV,m/3R (computed)": "CV,m/3R de Einstein (calculada)",
    # ch13_03_solids.csv (body)
    "graphite": "grafito",
    "copper": "cobre",
    "lead": "plomo",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s133-nlines-W (5 characters)
    "s133-nlines-W": "Siete",  # auto from "Seven": check the grammar in context
    # s133-nlines-w (5 characters)
    "s133-nlines-w": "siete",  # auto from "seven": check the grammar in context
    # s133-ncomp-w (5 characters)
    "s133-ncomp-w": "tres",  # auto from "three": check the grammar in context
    # s133-nfit-cu-w (4 characters)
    "s133-nfit-cu-w": "cuatro",  # auto from "four": check the grammar in context
    # s133-p5-nmore-w (3 characters)
    "s133-p5-nmore-w": "seis",  # auto from "six": check the grammar in context
    # s133-fig-lev-alt (139 characters)
    # numbers: #0=3, #1=9, #2=2
    # Energy-level diagram of hydrogen: seven downward arrows from levels n = #0 to #1 all end
    # on level n = #2, and the levels crowd toward a limit.
    "s133-fig-lev-alt": (
        "Niveles de energía del hidrógeno: siete flechas bajan de los niveles n = #0 a #1 al "
        "nivel n = #2, y los niveles se apiñan hacia un límite."),
    # s133-fig-lev-long (694 characters)
    # numbers: #0=2, #1=0, #2=3.4, #3=2, #4=0, #5=3, #6=1.89, #7=4, #8=2.55, #9=5, #10=2.86,
    # #11=6, #12=3.02, #13=7, #14=3.12, #15=8, #16=3.19, #17=9, #18=3.23, #19=3.40, #20=3,
    # #21=9, #22=2, #23=656.3, #24=486.1, #25=434.0, #26=410.2, #27=397.0, #28=388.9, #29=383.5,
    # #30=2
    # The vertical axis gives the energy above the level n = #0, from #1 to about #2
    # electronvolts. Horizontal lines mark the levels n = #3 at #4, n = #5 at #6, n = #7 at #8,
    # n = #9 at #10, n = #11 at #12, n = #13 at #14, n = #15 at #16, and n = #17 at #18
    # electronvolts, and a dashed line marks the limit at #19. The gaps between neighboring
    # levels shrink upward. Seven arrows, one from each level n = #20 to #21, point down to the
    # level n = #22 and are labeled with the measured wavelengths of the lines: #23, #24, #25,
    # #26, #27, #28, and #29 nanometers. The longest arrow belongs to the shortest wavelength.
    # Level n = #30 is the lower level of every line shown, not the lowest level of the atom.
    "s133-fig-lev-long": (
        "El eje vertical da la energía sobre el nivel n = #0, de #1 a unos #2 electronvoltios. "
        "Unas líneas horizontales marcan los niveles n = #3, en #4; n = #5, en #6; n = #7, en "
        "#8; n = #9, en #10; n = #11, en #12; n = #13, en #14; n = #15, en #16, y n = #17, en "
        "#18 electronvoltios, y una línea discontinua marca el límite, en #19. Las "
        "separaciones entre niveles vecinos disminuyen hacia arriba. Siete flechas, una desde "
        "cada nivel de n = #20 a #21, apuntan hacia abajo, al nivel n = #22, y están rotuladas "
        "con las longitudes de onda medidas de las líneas: #23, #24, #25, #26, #27, #28 y #29 "
        "nanómetros. La flecha más larga corresponde a la longitud de onda más corta. El nivel "
        "n = #30 es el nivel inferior de todas las líneas representadas, no el nivel más bajo "
        "del átomo."),
    # s133-fig-sol-alt (135 characters)
    # numbers: #0=1, #1=100, #2=300, #3=2000
    # Graph of heat capacity over 3R against temperature: lead is near #0 from #1 K, copper
    # reaches it near #2 K, graphite only near #3 K.
    "s133-fig-sol-alt": (
        "Capacidad calorífica dividida entre 3R: el plomo está cerca de #0 desde #1 K; el cobre lo "
        "alcanza hacia #2 K, y el grafito, solo hacia #3 K."),
    # s133-fig-sol-long (880 characters)
    # numbers: #0=60, #1=2400, #2=0, #3=1.25, #4=1, #5=0.98, #6=100, #7=1, #8=1.14, #9=500,
    # #10=0.64, #11=100, #12=0.98, #13=298, #14=1.04, #15=500, #16=0.067, #17=100, #18=0.34,
    # #19=298, #20=0.87, #21=1000, #22=1.01, #23=2000, #24=230, #25=100, #26=300, #27=1170,
    # #28=0.001, #29=100
    # The horizontal axis gives the temperature on a logarithmic scale from #0 to #1 kelvin; the
    # vertical axis gives the measured constant-pressure molar heat capacity divided by 3R, from
    # #2 to #3, with a dotted line at #4, the classical value. Lead (filled triangles) lies at
    # #5 at #6 kelvin and rises slightly above #7, to #8 at #9 kelvin. Copper (open squares)
    # rises from #10 at #11 kelvin to #12 at #13 kelvin and #14 at #15 kelvin. Graphite (open
    # circles) rises from #16 at #17 kelvin through #18 at #19 kelvin and #20 at #21 kelvin to
    # #22 at #23 kelvin. The two curves are computed from Einstein's model. A dashed curve, with
    # an Einstein temperature of #24 kelvin, follows the copper points from #25 to #26 kelvin,
    # and a solid curve with #27 kelvin follows the graphite points near room temperature but
    # falls to #28 at #29 kelvin, far below the measured point.
    "s133-fig-sol-long": (
        "El eje horizontal da la temperatura en escala logarítmica, de #0 a #1 kelvin; el eje "
        "vertical da la capacidad calorífica molar a presión constante medida, dividida entre "
        "3R, de #2 a #3, con una línea punteada en #4, el valor clásico. El plomo (triángulos "
        "rellenos) está en #5, a #6 kelvin, y sube algo por encima de #7, hasta #8, a #9 "
        "kelvin. El cobre (cuadrados vacíos) sube desde #10, a #11 kelvin, hasta #12, a #13 "
        "kelvin, y #14, a #15 kelvin. El grafito (círculos vacíos) sube desde #16, a #17 "
        "kelvin, pasando por #18, a #19 kelvin, y por #20, a #21 kelvin, hasta #22, a #23 "
        "kelvin. Las dos curvas están calculadas con el modelo de Einstein. Una curva "
        "discontinua, con una temperatura de Einstein de #24 kelvin, sigue los puntos del "
        "cobre de #25 a #26 kelvin, y una curva continua, con #27 kelvin, sigue los puntos del "
        "grafito cerca de la temperatura ambiente, pero cae hasta #28, a #29 kelvin, muy por "
        "debajo del punto medido."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

