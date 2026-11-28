"""Spanish strings for Section 26.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch26/ch26_03.py. Spanish filled by the Chapter 26 translator (es_tr26), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch26_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch26_03_iodine.pdf, ch26_03_iodine.svg
    "line: computed from\npartition functions": "línea: calculada con\nfunciones de partición",
    "circles: tabulated\n(JANAF)": "círculos: tabulados\n(JANAF)",
    #   as received: "Inverse temperature, 1000 K/$T$"
    "Inverse temperature, #0 K/$T$": "Temperatura inversa, #0 K/$T$",
    # "Equilibrium constant, ln $K$": "Constante de equilibrio, ln $K$",  (common.py)
    # ch26_03_iodine.pdf, ch26_03_iodine.svg, ch26_03_exchange.pdf, ch26_03_exchange.svg
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    # ch26_03_exchange.pdf, ch26_03_exchange.svg
    "ln $K$ (sum)": "ln $K$ (suma)",
    "measured": "medido",
    "translation + rotation": "traslación + rotación",
    "vibration": "vibración",
    "zero-point term": "término del punto cero",
    "Contribution to ln $K$": "Contribución a ln $K$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "ln 4"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch26_03_exchange.csv, ch26_03_iodine.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    # ch26_03_exchange.csv
    "ln #0 (symmetry numbers)": "ln #0 (números de simetría)",
    "translation and rotation mass terms": "términos de masa de traslación y rotación",
    "vibration term": "término vibracional",
    "zero-point term": "término del punto cero",
    "ln K (sum)": "ln K (suma)",
    "measured ln K (open square, mean of three)": "ln K medido (cuadrado vacío, media de tres)",
    "measured ln K, lowest of three": "ln K medido, el menor de tres",
    "measured ln K, highest of three": "ln K medido, el mayor de tres",
    # ch26_03_iodine.csv
    "ln K, computed from partition functions": "ln K, calculado a partir de funciones de partición",
    "ln K, tabulated (JANAF)": "ln K, tabulado (JANAF)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s263-f1-alt (148 characters)
    # numbers: #0=30
    "s263-f1-alt": (
        "ln K de la disociación del yodo en función de 1/T: la línea calculada con funciones de "
        "partición sigue los valores tabulados en #0 unidades de ln K."),
    # s263-f1-long (692 characters)
    # numbers: #0=1000, #1=0.35, #2=2.05, #3=500, #4=700, #5=1000, #6=1500, #7=2500, #8=2,
    # #9=−26, #10=8, #11=5.6, #12=2500, #13=−24.1, #14=500, #15=1400, #16=1500, #17=200, #18=2,
    # #19=500, #20=15, #21=2500, #22=0
    "s263-f1-long": (
        "El eje horizontal representa la temperatura inversa, #0 kelvin dividido por T, de #1 a #2; "
        "una segunda escala en el borde superior indica la temperatura: #3, #4, #5, #6 y #7 kelvin. El "
        "eje vertical representa el logaritmo natural de la constante de equilibrio K de la disociación "
        "de una molécula de yodo gaseoso en #8 átomos de yodo, de #9 a #10. Una línea continua calculada "
        "con funciones de partición baja desde #11, a #12 kelvin (a la izquierda), hasta #13, a #14 "
        "kelvin (a la derecha), y pasa por cero entre #15 y #16 kelvin; es casi una recta. Los círculos "
        "vacíos, valores tabulados cada #17 kelvin, quedan sobre la línea dentro del ancho de los "
        "marcadores; la línea queda un #18 por ciento por encima, a #19 kelvin, y un #20 por ciento por "
        "encima, a #21 kelvin. Una línea punteada horizontal marca ln K = #22."),
    # s263-f2-alt (128 characters)
    # numbers: #0=2, #1=4
    "s263-f2-alt": (
        "Contribuciones a ln K para hidrógeno y deuterio que dan #0 HD, según la temperatura: el "
        "término del punto cero se desvanece y ln K sube hacia ln #1."),
    # s263-f2-long (796 characters)
    # numbers: #0=150, #1=3000, #2=−0.6, #3=1.65, #4=4, #5=1.386, #6=0.105, #7=150, #8=0.060,
    # #9=298, #10=500, #11=−0.03, #12=3000, #13=−0.53, #14=150, #15=−0.26, #16=298, #17=−0.03,
    # #18=3000, #19=0.97, #20=150, #21=1.18, #22=298, #23=1.387, #24=3000, #25=4, #26=298.6
    "s263-f2-long": (
        "El eje horizontal representa la temperatura en escala logarítmica, de #0 a #1 kelvin; el eje "
        "vertical, una contribución a ln K, de #2 a #3. Una línea punteada horizontal marca ln #4 = #5, "
        "el valor fijado por los números de simetría, y una línea continua fina marca el cero. La línea "
        "discontinua de traslación y rotación baja desde #6, a #7 kelvin, hasta #8, a #9 kelvin, y se "
        "mantiene en ese valor. La línea de trazo y punto de la vibración coincide con el cero hasta "
        "unos #10 kelvin y baja hasta #11, a #12 kelvin. La línea punteada del punto cero sube desde "
        "#13, a #14 kelvin, pasando por #15, a #16 kelvin, hasta #17, a #18 kelvin. La línea continua, "
        "ln K, la suma de las cuatro, sube desde #19, a #20 kelvin, pasando por #21, a #22 kelvin, "
        "hasta #23, a #24 kelvin, justo por encima de ln #25. Un cuadrado vacío a #26 kelvin, la media "
        "de tres mediciones, queda sobre esa línea."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
