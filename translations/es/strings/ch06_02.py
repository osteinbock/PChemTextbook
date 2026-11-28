"""Spanish strings for Section 6.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch06/ch06_02.py; filled by the translator of Chapter 6 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch06_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch06_02_mu_t, ch06_02_three, ch06_02_lowp
    "liquid": "líquido",
    "ice": "hielo",
    "Chemical potential,\n$\\mu_\\mathrm{H_2O}$/(kJ mol$^{-1}$)":
        "Potencial químico,\n$\\mu_\\mathrm{H_2O}$/(kJ mol$^{-1}$)",
    "vapor": "vapor",
    # ch06_02_lowp
    "ice and liquid\nequal": "hielo y líquido\niguales",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    "Ice, chemical potential/(kJ mol−1)": "Hielo, potencial químico/(kJ mol−1)",
    "Liquid, chemical potential/(kJ mol−1)": "Líquido, potencial químico/(kJ mol−1)",
    "Vapor, chemical potential/(kJ mol−1)": "Vapor, potencial químico/(kJ mol−1)",
    # ch06_02_mu_t.csv (body)
    "not plotted": "no representado",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # numbers: #0=273.15, #1=373.12
    "s62-fig1-alt": (
        'Dos gráficas del potencial químico del agua en función de la temperatura: hielo y líquido se cruzan a #0 K; líquido y vapor, a #1 K.'),
    # numbers: #0=248.15, #1=298.15, #2=−2.0, #3=2.5, #4=273.15, #5=41.3, #6=63.3, #7=248.15,
    # #8=505, #9=298.15, #10=592, #11=348.12, #12=398.12, #13=−13, #14=−1, #15=87, #16=196,
    # #17=373.12
    "s62-fig1-long": (
        'El panel (a) representa temperaturas de #0 a #1 K y potenciales químicos de #2 a #3 kJ por '
        'mol, con el agua líquida en su punto de fusión normal como cero. Dos líneas casi rectas '
        'bajan de izquierda a derecha y se cruzan a #4 K. La línea discontinua del hielo baja #5 J '
        'por mol por cada kelvin, y la línea continua del líquido, #6; a #7 K, el hielo queda #8 J '
        'por mol por debajo del líquido, y a #9 K, el líquido queda #10 J por mol por debajo del '
        'hielo. El panel (b) representa de #11 a #12 K y de #13 a #14 kJ por mol. La línea continua '
        'del líquido baja unos #15 J por mol por cada kelvin, y la línea de trazo y punto del vapor, '
        'unos #16, y se cruzan a #17 K. Una banda clara sigue la línea más baja en cada panel.'),
    # numbers: #0=1
    "s62-fig0-alt": (
        'Potenciales químicos del agua a #0 atm en función de la temperatura: al calentar, el más bajo es primero el hielo, luego el líquido y luego el vapor.'),
    # numbers: #0=248.15, #1=398.12, #2=−14, #3=18, #4=16.1, #5=−12.5, #6=1.5, #7=−9.8, #8=1.0,
    # #9=−6.1, #10=273.15, #11=373.12, #12=273.15, #13=373.12
    "s62-fig0-long": (
        'El eje horizontal representa la temperatura, de #0 a #1 K, y el eje vertical, el potencial '
        'químico, de #2 a #3 kJ por mol, con el agua líquida en su punto de fusión normal como '
        'cero. Las tres líneas bajan de izquierda a derecha. La línea de trazo y punto del vapor es '
        'la que baja con más pendiente, desde #4 kJ por mol en el borde izquierdo hasta #5 en el '
        'derecho. La línea continua del líquido baja de #6 a #7, y la línea discontinua del hielo, '
        'la menos inclinada, de #8 a #9. El hielo y el líquido se cruzan a #10 K, y el líquido y '
        'el vapor, a #11 K; ambos cruces están marcados con puntos. Una banda clara sigue la línea '
        'más baja: el hielo por debajo de #12 K, el líquido entre los cruces y el vapor por encima '
        'de #13 K.'),
    # numbers: #0=100, #1=253
    "s62-fig2-alt": (
        'Potencial químico del agua en función de la temperatura a #0 Pa: la línea del vapor corta la del hielo a #1 K; el líquido nunca es el más bajo.'),
    # numbers: #0=243, #1=283, #2=−7, #3=4, #4=273.16, #5=6, #6=253, #7=273.16, #8=4.1, #9=251
    "s62-fig2-long": (
        'El eje horizontal representa la temperatura, de #0 a #1 K, y el eje vertical, el potencial '
        'químico, de #2 a #3 kJ por mol, con el agua líquida en su punto triple como cero. La línea '
        'discontinua del hielo y la línea continua del líquido bajan suavemente, muy próximas, y se '
        'cruzan a #4 K. La línea de trazo y punto del vapor tiene una pendiente unas #5 veces la de '
        'la línea del hielo. Corta la línea del hielo a #6 K, y a #7 K queda #8 kJ por mol por '
        'debajo del punto en que se encuentran el hielo y el líquido. La línea del líquido corta la '
        'del vapor a #9 K, donde el hielo queda todavía más abajo, de modo que el líquido nunca es '
        'el más bajo. Una banda clara sigue la línea más baja: el hielo por debajo del cruce y el '
        'vapor por encima de él.'),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
