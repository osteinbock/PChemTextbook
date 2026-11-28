"""Spanish strings for Section 1.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch01/ch01_04.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch01_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch01_04_isotherms.pdf, ch01_04_isotherms.svg
    "critical point": "punto crítico",
    "minimum": "mínimo",
    "maximum": "máximo",
    # "Molar volume, $V_\\mathrm{m}$/(L mol$^{-1}$)": "Volumen molar, $V_\\mathrm{m}$/(L mol$^{-1}$)",  (common.py)
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
    # ch01_04_corresponding.pdf, ch01_04_corresponding.svg
    "ideal gas": "gas ideal",
    "Reduced pressure, $p_\\mathrm{r}$": "Presión reducida, $p_\\mathrm{r}$",
    # "Compression factor, $Z$": "Factor de compresibilidad, $Z$",  (common.py)
    "nitrogen": "nitrógeno",
    "argon": "argón",
    "methane": "metano",
    # the one-line legend entry ran onto the markers at p_r = 5.5 (as German B18)
    "carbon dioxide": ("dióxido de\ncarbono", {"only": "ch01_04_corresponding"}),
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "330 K", "$T_\\mathrm{c}$ = 304.13 K", "270 K", "$T_\\mathrm{r}$ = 2.0", "$T_\\mathrm{r}$ =
#   1.2"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch01_04_corresponding.csv
    "Reduced pressure": "Presión reducida",
    "Z, nitrogen, Tr = #0": "Z, nitrógeno, Tr = #0",
    "Z, argon, Tr = #0": "Z, argón, Tr = #0",
    "Z, methane, Tr = #0": "Z, metano, Tr = #0",
    "Z, carbon dioxide, Tr = #0": "Z, dióxido de carbono, Tr = #0",
    # ch01_04_isotherms.csv
    "Molar volume/(L mol-1)": "Volumen molar/(L mol-1)",
    "Pressure at #0 K/bar": "Presión a #0 K/bar",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s14-f1-alt (125 characters)
    # numbers: #0=270
    # Graph of three van der Waals isotherms of carbon dioxide: smooth at and above the critical
    # temperature, with a loop at #0 K.
    "s14-f1-alt": (
        "Gráfica de tres isotermas de van der Waals del dióxido de carbono: suaves a la temperatura "
        "crítica y por encima de ella, con un bucle a #0 K."),
    # s14-f1-long (718 characters)
    # numbers: #0=0.05, #1=0.50, #2=0, #3=130, #4=330, #5=304.13, #6=0.129, #7=73.8, #8=270,
    # #9=24.6, #10=0.0907, #11=51.4, #12=0.203
    # The horizontal axis shows molar volume from #0 to #1 L per mole and the vertical axis
    # pressure from #2 to #3 bar. All three curves are computed from the van der Waals equation
    # with the constants of carbon dioxide. The dotted #4 K isotherm falls steadily as the
    # volume grows. The solid isotherm at the critical temperature, #5 K, also falls everywhere
    # but flattens to zero slope at the critical point, #6 L per mole and #7 bar, marked with a
    # dot. The dashed #8 K isotherm falls steeply at small volume to a minimum of #9 bar at #10
    # L per mole, rises to a maximum of #11 bar at #12 L per mole, and then falls again. At
    # large volume the three curves approach one another and the ideal-gas behavior.
    "s14-f1-long": (
        "El eje horizontal representa el volumen molar, de #0 a #1 litros por mol, y el eje "
        "vertical, la presión, de #2 a #3 bar. Las tres curvas se calculan con la ecuación de van "
        "der Waals y las constantes del dióxido de carbono. La isoterma punteada de #4 K desciende "
        "sin cesar al crecer el volumen. La isoterma continua a la temperatura crítica, #5 "
        "K, también desciende en todas partes, pero se aplana hasta pendiente cero en el punto "
        "crítico, a #6 litros por mol y #7 bar, marcado con un punto. La isoterma discontinua de #8 "
        "K cae de forma pronunciada a volúmenes pequeños hasta un mínimo de #9 bar, en #10 litros por "
        "mol, sube hasta un máximo de #11 bar, en #12 litros por mol, y luego vuelve a bajar. A "
        "volúmenes grandes, las tres curvas se acercan entre sí y al comportamiento del gas ideal."),
    # s14-f2-alt (139 characters)
    # numbers: #0=1.2, #1=2.0
    # Graph of compression factor against reduced pressure: four gases fall nearly on one curve
    # at reduced temperature #0 and on another at #1.
    "s14-f2-alt": (
        "Gráfica de Z en función de la presión reducida: cuatro gases quedan casi sobre una curva a "
        "temperatura reducida #0 y sobre otra a #1."),
    # s14-f2-long (847 characters)
    # numbers: #0=0, #1=6.3, #2=0.4, #3=1.12, #4=1, #5=0.5, #6=6.0, #7=1.2, #8=0.90, #9=2.5,
    # #10=0.79, #11=0.81, #12=0.524, #13=0.535, #14=0.558, #15=2.0, #16=0.95, #17=1.04, #18=8
    # The horizontal axis shows reduced pressure from #0 to #1 and the vertical axis the
    # compression factor Z from #2 to #3; a dotted line marks Z = #4, the ideal gas. Values for
    # nitrogen (circles), argon (squares), methane (triangles), and carbon dioxide (diamonds),
    # all drawn as open markers of different sizes, calculated from reference equations of state
    # fitted to measured data, are plotted at reduced pressures #5 to #6. At reduced temperature
    # #7 (the lower band), Z falls from #8 to a minimum near reduced pressure #9 and then rises
    # again, to #10 to #11 at the highest pressure. The minimum is #12 to #13 for nitrogen,
    # argon, and methane and #14 for carbon dioxide. At reduced temperature #15 (the upper
    # band), Z stays between #16 and #17. At the same reduced temperature and pressure the four
    # gases differ by at most #18 percent.
    "s14-f2-long": (
        "El eje horizontal representa la presión reducida, de #0 a #1, y el eje vertical, el factor "
        "de compresibilidad Z, de #2 a #3; una línea punteada marca Z = #4, el gas ideal. Los "
        "valores del nitrógeno (círculos), el argón (cuadrados), el metano (triángulos) y el "
        "dióxido de carbono (rombos), dibujados todos como marcadores vacíos de distinto tamaño y "
        "calculados con ecuaciones de estado de referencia ajustadas a datos medidos, se "
        "representan a presiones reducidas de #5 a #6. A la temperatura reducida #7 (la banda "
        "inferior), Z baja desde #8 hasta un mínimo cerca de la presión reducida #9 y luego vuelve "
        "a subir, hasta valores de #10 a #11 a la presión más alta. El mínimo va de #12 a #13 para "
        "el nitrógeno, el argón y el metano, y vale #14 para el dióxido de carbono. A la "
        "temperatura reducida #15 (la banda superior), Z se mantiene entre #16 y #17. A la misma "
        "temperatura y la misma presión reducidas, los cuatro gases difieren como máximo en un #18 "
        "por ciento."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

