"""Spanish strings for Section 1.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch01/ch01_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch01_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch01_01_charles.pdf, ch01_01_charles.svg
    "Celsius temperature, $\\theta$/°C": "Temperatura Celsius, $\\theta$/°C",
    # "Molar volume, $V_\\mathrm{m}$/(L mol$^{-1}$)": "Volumen molar, $V_\\mathrm{m}$/(L mol$^{-1}$)",  (common.py)
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "2 bar", "4 bar", "6 bar", "−273.15 °C\n(0 K)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch01_01_charles.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Celsius temperature/°C": "Temperatura Celsius/°C",
    "Molar volume at #0 bar/(L mol−1)": "Volumen molar a #0 bar/(L mol−1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s11-fig-alt (146 characters)
    # numbers: #0=2, #1=4, #2=6, #3=−273.15
    # Graph of the molar volume of nitrogen against Celsius temperature at #0, #1, and #2 bar:
    # three straight lines that reach zero volume near #3 °C.
    "s11-fig-alt": (
        "Gráfica del volumen molar del nitrógeno en función de la temperatura Celsius a #0, #1 y "
        "#2 bar: tres rectas que llegan a volumen cero cerca de #3 °C."),
    # s11-fig-long (654 characters)
    # numbers: #0=−300, #1=560, #2=0, #3=32, #4=−273.15, #5=0, #6=10, #7=−123, #8=427, #9=2,
    # #10=4, #11=6, #12=427, #13=29.1, #14=14.6, #15=9.72, #16=−272, #17=−270, #18=−269
    # The horizontal axis shows Celsius temperature from #0 to #1 °C, the vertical axis molar
    # volume from #2 to #3 L per mole. A dotted vertical line marks #4 °C, which is #5 K. Points
    # give the molar volume of nitrogen at #6 temperatures from #7 to #8 °C, at #9 bar (circles,
    # solid line), #10 bar (squares, dashed line), and #11 bar (triangles, dash-dot line). At
    # #12 °C the molar volumes are #13, #14, and #15 L per mole. The points at each pressure lie
    # on a straight line, and the higher the pressure, the less steep the line. Extended to zero
    # volume, the three lines meet the temperature axis at #16, #17, and #18 °C, all close to
    # the dotted line.
    "s11-fig-long": (
        "El eje horizontal representa la temperatura Celsius, de #0 a #1 °C, y el eje vertical, el "
        "volumen molar, de #2 a #3 litros por mol. Una línea vertical punteada marca #4 °C, que "
        "equivalen a #5 K. Los puntos dan el volumen molar del nitrógeno a #6 temperaturas entre #7 "
        "y #8 °C, a #9 bar (círculos, línea continua), #10 bar (cuadrados, línea discontinua) y #11 "
        "bar (triángulos, línea de trazo y punto). A #12 °C, los volúmenes molares son #13, #14 y "
        "#15 litros por mol. Los puntos de cada presión quedan sobre una recta, y cuanto mayor es la "
        "presión, menos pronunciada es la recta. Prolongadas hasta volumen cero, las tres rectas "
        "cortan el eje de temperatura en #16, #17 y #18 °C, todas cerca de la línea punteada."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

