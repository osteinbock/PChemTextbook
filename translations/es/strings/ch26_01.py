"""Spanish strings for Section 26.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch26/ch26_01.py. Spanish filled by the Chapter 26 translator (es_tr26), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch26_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch26_01_spread.pdf, ch26_01_spread.svg
    "Energy over its mean, $E/U$": "Energía relativa a su media, $E/U$",
    #   as received: "Probability density,\nscaled to peak height 1"
    "Probability density,\nscaled to peak height #0": "Densidad de probabilidad,\nescalada a una altura máxima de #0",
    # ch26_01_virial.pdf, ch26_01_virial.svg
    "Lennard-Jones,\nfitted (curve)": "Lennard-Jones,\najustado (curva)",
    "from isotherm data (squares)": "de datos de isotermas (cuadrados)",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Second virial coefficient,\n$B$/(cm$^{3}$ mol$^{-1}$)": "Segundo coeficiente del virial,\n$B$/(cm$^{3}$ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$N$ = 10", "$N$ = 100", "$N$ = 1000", "$N$ = 10,000", "$T_\\mathrm{B}$ = 409 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch26_01_spread.csv
    "N = #0, density (peak = #1)": "N = #0, densidad (máximo = #1)",
    # ch26_01_virial.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "From isotherm data (Section #0), B/(cm3 mol-1)": "De datos de isotermas (sección #0), B/(cm3 mol-1)",
    "Lennard-Jones, fitted, B/(cm3 mol-1)": "Lennard-Jones, ajustado, B/(cm3 mol-1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s261-ex-digits (8 characters)
    "s261-ex-digits": "trece",  # auto from "thirteen": checked in context (cifras significativas)
    # s261-fig1-alt (146 characters)
    # numbers: #0=10, #1=10,000
    # Graph of the probability distribution of a gas sample's energy: the peak near the mean
    # narrows from a broad hump for #0 atoms to a spike for #1.
    "s261-fig1-alt": (
        "Distribución de probabilidad de la energía de un gas: el máximo, cerca de la media, pasa de ser "
        "ancho para #0 átomos a ser un pico agudo para #1."),
    # s261-fig1-long (560 characters)
    # numbers: #0=0, #1=2, #2=1, #3=1, #4=10, #5=0.26, #6=100, #7=0.082, #8=1000, #9=0.026,
    # #10=10,000, #11=0.0082, #12=0.975, #13=1.025
    "s261-fig1-long": (
        "El eje horizontal representa la energía de la muestra dividida por su media, de #0 a #1; el "
        "eje vertical, la densidad de probabilidad, con cada curva escalada de modo que su máximo valga "
        "#2. Las cuatro curvas tienen su máximo justo por debajo de #3. La curva continua, para #4 "
        "átomos, es una joroba ancha y ligeramente asimétrica, con una raíz de la dispersión "
        "cuadrática media relativa de #5. La curva discontinua, para #6 átomos, es más estrecha (#7); la de trazo y "
        "punto, para #8 átomos, más estrecha aún (#9), y la curva punteada, para #10 átomos, es un pico "
        "delgado (#11) que supera el uno por ciento de su máximo solo entre #12 y #13."),
    # s261-fig2-alt (154 characters)
    # numbers: #0=410
    "s261-fig2-alt": (
        "Segundo coeficiente del virial del argón en función de la temperatura: la curva de "
        "Lennard-Jones ajustada sigue los datos y se anula a #0 K."),
    # s261-fig2-long (615 characters)
    # numbers: #0=100, #1=750, #2=−120, #3=30, #4=10, #5=1.3, #6=−86.3, #7=150, #8=15.1, #9=700,
    # #10=342, #11=120, #12=−111, #13=130, #14=0.75, #15=410, #16=409
    "s261-fig2-long": (
        "El eje horizontal representa la temperatura, de #0 a #1 K; el eje vertical, el segundo "
        "coeficiente del virial, de #2 a #3 centímetros cúbicos por mol, con una línea punteada en "
        "cero. Los cuadrados vacíos marcan los #4 valores de la sección #5, desde #6, a #7 K, hasta "
        "#8, a #9 K. Una curva continua, calculada con un potencial de Lennard-Jones con un tamaño de "
        "#10 picómetros y una profundidad del pozo de #11 K multiplicada por la constante de "
        "Boltzmann, ambos ajustados a estos valores, sube abruptamente desde #12, a #13 K, pasa a "
        "menos de #14 de cada cuadrado, se anula a #15 K y se aplana a alta temperatura. Una flecha "
        "marca la temperatura de Boyle de los datos, #16 K."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
