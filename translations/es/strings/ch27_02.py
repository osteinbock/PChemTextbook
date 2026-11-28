"""Spanish strings for Section 27.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch27/ch27_02.py; filled by the translator of Chapter 27 (es_tr27, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch27_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch27_02_zpe.pdf, ch27_02_zpe.svg
    "complex, H and D": "complejo, H y D",
    "reactants": "reactivos",
    "products": "productos",
    "Reaction coordinate": "Coordenada de reacción",
    "Molar energy/(kJ mol⁻¹)": "Energía molar/(kJ mol⁻¹)",
    # ch27_02_temperature.pdf, ch27_02_temperature.svg
    "zero-point limit,\ncomputed": "límite del punto cero,\ncalculado",
    "ethane, measured\n(evaluated)": "etano, medido\n(recomendado)",
    #   as received: "Inverse temperature, 1000 K/T"
    "Inverse temperature, #0 K/T": "Temperatura inversa, #0 K/T",
    "Isotope effect, H/D ratio": "Efecto isotópico, cociente H/D",
    "Temperature, T/K": "Temperatura, T/K",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "Δ‡E₀(D)", "Δ‡E₀(H)", "C–H, v = 0", "C–D, v = 0"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch27_02_temperature.csv
    "Zero-point limit (computed)": "Límite del punto cero (calculado)",
    "Ethane, measured (evaluated fit)": "Etano, medido (ajuste recomendado)",
    "Ethane, measured point": "Etano, punto medido",
    "Uncertainty of the measured point": "Incertidumbre del punto medido",
    # ch27_02_zpe.csv
    "Level": "Nivel",
    "Wavenumber of the stretch/cm−1": "Número de onda del estiramiento/cm−1",
    "Zero-point energy/(kJ mol−1)": "Energía del punto cero/(kJ mol−1)",
    # ch27_02_zpe.csv (body)
    "C–H stretch, v = #0": "Estiramiento C–H, v = #0",
    "C–D stretch, v = #0": "Estiramiento C–D, v = #0",
    "Difference": "Diferencia",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s272-fig1-alt (131 characters)
    # Energy profile with the C–D zero-point level lower in the reactant well than the C–H level
    # and one shared complex level at the top.
    "s272-fig1-alt": (
        "Perfil de energía: en el pozo de los reactivos, el nivel del punto cero C–D queda por "
        "debajo del C–H; en la cima, un nivel del complejo común a ambos."),
    # s272-fig1-long (748 characters)
    # numbers: #0=17.4, #1=12.8, #2=4.64
    "s272-fig1-long": (
        "Una curva esquemática y suave de la energía a lo largo de la coordenada de reacción "
        "empieza en un pozo de los reactivos a la izquierda, sube hasta una única cima y baja "
        "hasta un nivel de los productos más bajo, a la derecha; la propia curva no lleva "
        "números. En el pozo, dos líneas horizontales marcan los niveles vibracionales más bajos "
        "del estiramiento: el nivel C–H, en línea continua, a #0 kilojoules por mol sobre el "
        "fondo, y el nivel C–D, en línea discontinua, más abajo, a #1 kilojoules por mol. En la "
        "cima, una línea corta marca el nivel del complejo activado, el mismo para los dos "
        "isótopos, porque el estiramiento se ha convertido en el movimiento sobre el punto de "
        "silla. Unas dobles flechas verticales, desde cada nivel del pozo hasta la cima, marcan "
        "las dos barreras medidas desde los niveles más bajos; la flecha del deuterio es más "
        "larga, en #2 kilojoules por mol."),
    # s272-fig2-alt (149 characters)
    # Graph of the H/D isotope effect against inverse temperature: the measured ethane line
    # falls on heating like the zero-point limit, and stays below it.
    "s272-fig2-alt": (
        "Efecto isotópico H/D frente a la temperatura inversa: la recta medida del etano baja al "
        "calentar, como el límite del punto cero, y queda por debajo."),
    # s272-fig2-long (635 characters)
    # numbers: #0=1000, #1=1.2, #2=4.25, #3=800, #4=250, #5=1, #6=15, #7=2.01, #8=800, #9=10.2,
    # #10=240, #11=293, #12=705, #13=1.93, #14=705, #15=4.79, #16=293, #17=4.61, #18=0.56,
    # #19=293
    "s272-fig2-long": (
        "El eje horizontal representa la temperatura inversa, #0 kelvin dividido entre T, de #1 "
        "a #2, con un eje superior que marca de #3 a #4 kelvin; el eje vertical representa, en "
        "escala logarítmica, el cociente de las constantes de velocidad con hidrógeno y con "
        "deuterio, de #5 a #6. El límite del punto cero calculado, en línea continua, es una "
        "recta que sube desde #7, a #8 kelvin, hasta #9, a #10 kelvin. La línea discontinua "
        "medida del etano, dibujada en el intervalo medido, entre #11 y #12 kelvin, también es "
        "recta y queda por debajo, desde #13, a #14 kelvin, hasta #15, a #16 kelvin. Un cuadrado "
        "con una barra de error marca el valor medido, #17 más o menos #18, a #19 kelvin."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
