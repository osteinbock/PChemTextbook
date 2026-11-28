"""Spanish strings for Section 1.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch01/ch01_03.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch01_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch01_03_z_p.pdf, ch01_03_z_p.svg
    "ideal gas": "gas ideal",
    #   as received: "carbon dioxide, 320 K"
    "carbon dioxide, #0 K": "dióxido de carbono, #0 K",
    "methane": "metano",
    # ch01_03_z_p.pdf, ch01_03_z_p.svg, ch01_03_b_t.pdf, ch01_03_b_t.svg
    "nitrogen": "nitrógeno",
    # ch01_03_z_p.pdf, ch01_03_z_p.svg
    "helium": "helio",
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
    # "Compression factor, $Z$": "Factor de compresibilidad, $Z$",  (common.py)
    # ch01_03_b_t.pdf, ch01_03_b_t.svg
    "argon": "argón",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Second virial coefficient,\n$B$/(cm$^{3}$ mol$^{-1}$)":
        "Segundo coeficiente del virial,\n$B$/(cm$^{3}$ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$T_\\mathrm{B}$ = 326 K", "$T_\\mathrm{B}$ = 409 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch01_03_b_t.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Nitrogen, B/(cm3 mol-1)": "Nitrógeno, B/(cm3 mol-1)",
    "Argon, B/(cm3 mol-1)": "Argón, B/(cm3 mol-1)",
    # ch01_03_z_p.csv
    # "Pressure/bar": "Presión/bar",  (common.py)
    "Carbon dioxide #0 K, Z": "Dióxido de carbono #0 K, Z",
    "Methane #0 K, Z": "Metano #0 K, Z",
    "Nitrogen #0 K, Z": "Nitrógeno #0 K, Z",
    "Helium #0 K, Z": "Helio #0 K, Z",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s13-fig-z-alt (148 characters)
    # numbers: #0=1, #1=1
    # Graph of compression factor against pressure: carbon dioxide and methane dip well below
    # #0, nitrogen barely, and helium rises above #1 from the start.
    "s13-fig-z-alt": (
        "Gráfica de Z en función de la presión: el dióxido de carbono y el metano quedan muy por debajo de "
        "#0, el nitrógeno apenas, y el helio supera #1 desde el inicio."),
    # s13-fig-z-long (619 characters)
    # numbers: #0=0, #1=600, #2=0.2, #3=1.6, #4=1, #5=25, #6=1, #7=320, #8=0.316, #9=125,
    # #10=0.990, #11=600, #12=300, #13=0.821, #14=175, #15=1, #16=370, #17=1.33, #18=0.997,
    # #19=1.48, #20=1.27
    # The horizontal axis shows pressure from #0 to #1 bar, the vertical axis the compression
    # factor from #2 to #3. A dotted horizontal line marks Z = #4, the ideal gas. Each curve
    # joins values at intervals of #5 bar, marked by symbols, and all four start at #6. The
    # solid curve for carbon dioxide at #7 K falls steeply to #8 at #9 bar and then climbs to
    # #10 at #11 bar. The dashed curve for methane at #12 K falls to #13 at #14 bar, crosses #15
    # near #16 bar and reaches #17. The dash-dot curve for nitrogen dips only to #18 and rises
    # to #19. The dotted curve for helium rises along a nearly straight line to #20.
    "s13-fig-z-long": (
        "El eje horizontal representa la presión, de #0 a #1 bar, y el eje vertical, el factor de "
        "compresibilidad, de #2 a #3. Una línea punteada horizontal marca Z = #4, el gas ideal. "
        "Cada curva une valores a intervalos de #5 bar, marcados con símbolos, y las cuatro "
        "empiezan en #6. La curva continua del dióxido de carbono a #7 K cae de forma pronunciada "
        "hasta #8, a #9 bar, y luego sube hasta #10, a #11 bar. La curva discontinua del metano a #12 "
        "K cae hasta #13, a #14 bar, cruza el valor #15 cerca de #16 bar y llega a #17. La curva de "
        "trazo y punto del nitrógeno solo baja hasta #18 y sube hasta #19. La curva punteada del "
        "helio sube a lo largo de una línea casi recta hasta #20."),
    # s13-fig-b-alt (156 characters)
    # Graph of second virial coefficient against temperature: for nitrogen and argon B rises
    # from large negative values and crosses zero at the Boyle temperature.
    "s13-fig-b-alt": (
        "Gráfica del segundo coeficiente del virial del nitrógeno y del argón en función de T: "
        "sube desde valores muy negativos y se anula en la temperatura de Boyle."),
    # s13-fig-b-long (500 characters)
    # numbers: #0=100, #1=750, #2=−90, #3=40, #4=0, #5=−71.8, #6=150, #7=24.1, #8=700, #9=326,
    # #10=−86.3, #11=15.1, #12=409
    # The horizontal axis shows temperature from #0 to #1 K, the vertical axis the second virial
    # coefficient from #2 to #3 cubic centimeters per mole. A dotted horizontal line marks B =
    # #4. Both curves rise steeply at low temperature and flatten at high temperature. The solid
    # curve with circles for nitrogen runs from #5 at #6 K to #7 at #8 K and crosses zero at #9
    # K. The dashed curve with squares for argon lies below it at every temperature, runs from
    # #10 to #11 and crosses zero at #12 K.
    "s13-fig-b-long": (
        "El eje horizontal representa la temperatura, de #0 a #1 K, y el eje vertical, el segundo "
        "coeficiente del virial, de #2 a #3 centímetros cúbicos por mol. Una línea punteada "
        "horizontal marca B = #4. Ambas curvas suben de forma pronunciada a baja temperatura y se "
        "aplanan a alta temperatura. La curva continua con círculos del nitrógeno va desde #5, a #6 "
        "K, hasta #7, a #8 K, y pasa por cero a #9 K. La curva discontinua con cuadrados del argón "
        "queda por debajo de ella a todas las temperaturas, va desde #10 hasta #11 y pasa por cero "
        "a #12 K."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch01_03_potential": [
        ("{distance between centers}", "{distancia entre los centros}"),
        ("{potential energy of the pair}", "{energía potencial del par}"),
        ("{zero: far apart}", "{cero: muy separadas}"),
        ("{repulsion:\\\\electron clouds overlap}", "{repulsión: se solapan\\\\las nubes electrónicas}"),
        ("{attraction: dispersion and\\\\dipole forces}", "{atracción: fuerzas de\\\\dispersión y dipolares}"),
        ("{bottom of the well}", "{fondo del pozo}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

