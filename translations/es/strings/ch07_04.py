"""Spanish strings for Section 7.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch07/ch07_04.py; Spanish filled by the Chapter 7 translator (es_tr07), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch07_04
"""
from common import TODO  # noqa: F401

FIG = {
    "liquid": "líquido",
    "vapor": "vapor",
    "liquid + vapor": "líquido + vapor",
    "liquid curve": ("curva del\nlíquido", {"dx": 0.04}),
    "vapor curve": "curva del vapor",
    "tie line": "línea de reparto",
    "Mole fraction of benzene, $x_\\mathrm{A}$ or $y_\\mathrm{A}$":
        "Fracción molar de benceno, $x_\\mathrm{A}$ o $y_\\mathrm{A}$",
    # ch07_04_ethanol_water
    "azeotrope": "azeótropo",
    "liquid +\nvapor": "líquido +\nvapor",
    "Mole fraction of ethanol, $x$ or $y$": "Fracción molar de etanol, $x$ o $y$",
    "azeotrope, $y = x$": "azeótropo, $y = x$",
    # ch07_04_eutectic
    "eutectic point": "punto eutéctico",
    "liquid +\nsolid benzene": "líquido +\nbenceno sólido",
    "liquid +\nsolid\ncyclo-\nhexane": "líquido\n+ ciclo-\nhexano\nsólido",
    "solid benzene + solid cyclohexane": "benceno sólido + ciclohexano sólido",
    "Mole fraction of benzene": "Fracción molar de benceno",
}

CSV = {
    # ch07_04_benzene_toluene.csv
    "Benzene in liquid, x_A": "Benceno en el líquido, x_A",
    "(a) Pressure at #0 K/bar": "(a) Presión a #0 K/bar",
    "(a) Benzene in vapor at that pressure, y_A": "(a) Benceno en el vapor a esa presión, y_A",
    "(b) Boiling temperature at #0 atm/K": "(b) Punto de ebullición a #0 atm/K",
    "(b) Benzene in vapor at that temperature, y_A": "(b) Benceno en el vapor a esa temperatura, y_A",
    "Row": "Fila",
    "curves": "curvas",
    "(b) distillation step #0": "(b) paso de destilación #0",
    # ch07_04_ethanol_water.csv
    "Ethanol in liquid, x": "Etanol en el líquido, x",
    "Boiling temperature/K": "Punto de ebullición/K",
    "Ethanol in vapor, y": "Etanol en el vapor, y",
    "Kind": "Tipo",
    "pure water": "agua pura",
    "measured": "medido",
    "pure ethanol": "etanol puro",
    "azeotrope, interpolated where y = x": "azeótropo, interpolado donde y = x",
    # ch07_04_eutectic.csv
    "Mole fraction of benzene": "Fracción molar de benceno",
    "Freezing temperature/K": "Temperatura de congelación/K",
    "Solid that freezes out": "Sólido que se separa",
    "cyclohexane": "ciclohexano",
    "benzene": "benceno",
    "both": "ambos",
    "measured eutectic point": "punto eutéctico medido",
}

VALUES = {
    "s74-dist-n-word": "cuatro",  # "cuatro pasos": no gender
    # numbers: #0=1
    "s74-f1-alt": (
        "Dos diagramas de fases del benceno y el tolueno: la curva del vapor queda del lado rico en "
        "benceno de la del líquido, a una temperatura y a #0 atm."),
    # numbers: #0=0, #1=1, #2=360, #3=0.4, #4=1.3, #5=0.490, #6=1.24, #7=0.866, #8=0.500,
    # #9=0.717, #10=1, #11=350, #12=390, #13=383.75, #14=353.22, #15=0.400, #16=0.96
    "s74-f1-long": (
        "Ambos paneles tienen en horizontal la fracción molar de benceno, de #0 a #1. En el panel (a), "
        "a #2 K y entre #3 y #4 bar, la curva continua del líquido es una recta que va desde #5 bar, "
        "para el tolueno puro, hasta #6 bar, para el benceno puro, y la curva discontinua del vapor se "
        "hunde por debajo de ella. Hay líquido por encima de la curva del líquido, vapor por debajo de "
        "la curva del vapor y ambos entre ellas. Una línea de reparto, a #7 bar, une un líquido con "
        "#8 de benceno a un vapor con #9. En el panel (b), a #10 atm y entre #11 y #12 K, la curva del "
        "líquido baja desde #13 K, para el tolueno, hasta #14 K, para el benceno, y se arquea hacia "
        "abajo; la curva del vapor se arquea hacia arriba, con el vapor por encima. Una escalera de "
        "#w0 peldaños, cada uno horizontal hasta la curva del vapor y luego hacia abajo hasta la "
        "curva del líquido, sube desde #15 hasta #16 de benceno."),
    # numbers: #0=1, #1=0.9
    "s74-f2-alt": (
        "Diagrama de ebullición medido del etanol y el agua a #0 atm: las curvas del líquido y del "
        "vapor se juntan en un mínimo cerca de #1 de etanol, el azeótropo."),
    # numbers: #0=0, #1=1, #2=349.5, #3=378, #4=373.12, #5=0.018, #6=0.18, #7=0.80, #8=1.00,
    # #9=351.20, #10=351.50, #11=0.895, #12=351.26, #13=351.45
    "s74-f2-long": (
        "El panel (a) tiene en horizontal la fracción molar de etanol, de #0 a #1, y en vertical la "
        "temperatura, de #2 a #3 K. Los círculos rellenos sobre una línea continua dan el punto de "
        "ebullición del líquido, y los cuadrados vacíos sobre una línea discontinua, la composición "
        "del vapor a la misma temperatura. Ambas curvas empiezan en #4 K, para el agua pura. La curva "
        "del líquido baja al principio con mucha pendiente, mientras que la del vapor baja suavemente, "
        "así que un líquido con #5 de etanol da un vapor con #6. Hacia contenidos altos de etanol, las "
        "curvas convergen y se aplanan. El panel (b) amplía la zona de #7 a #8 de etanol y de #9 a "
        "#10 K. Por debajo de la fracción molar de etanol del azeótropo, los cuadrados del vapor quedan "
        "a la derecha de los círculos del líquido; por encima de ella, a la izquierda. Las curvas se juntan en el azeótropo, con #11 de "
        "etanol, a #12 K, la temperatura más baja del diagrama, y suben hasta #13 K, para el etanol "
        "puro."),
    "s74-f3-alt": (
        "Diagrama de congelación medido del benceno y el ciclohexano: cada punto de congelación baja "
        "al añadir el otro líquido, hasta el punto eutéctico."),
    # numbers: #0=0, #1=1, #2=223, #3=284, #4=0.271, #5=232.11
    "s74-f3-long": (
        "El eje horizontal representa la fracción molar de benceno, de #0 a #1; el eje vertical, la "
        "temperatura, de #2 a #3 K. Unos cuadrados vacíos unidos por una línea discontinua, medidos, "
        "bajan desde el punto de congelación del ciclohexano puro, en el borde izquierdo, cerca de la "
        "parte superior del eje, a medida que se añade benceno; allí se separa ciclohexano sólido. "
        "Unos círculos rellenos unidos por una línea continua, medidos, bajan desde el punto de "
        "congelación del benceno puro, en el borde derecho, a medida que se añade ciclohexano; allí se "
        "separa benceno sólido. Las dos líneas se juntan en el punto eutéctico, un rombo con #4 de "
        "benceno, a #5 K, que queda sobre una línea horizontal a esa temperatura. Por encima de las "
        "dos líneas, la mezcla es líquida; entre cada línea y la línea horizontal, el líquido coexiste "
        "con un sólido; por debajo de la línea horizontal coexisten los dos sólidos."),
    "s74-p1-n-word": "ocho",  # "ocho platos": no gender
    "s74-p1-Nhand-word": "ocho",  # "ocho platos teóricos": no gender
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
