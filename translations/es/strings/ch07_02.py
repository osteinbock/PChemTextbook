"""Spanish strings for Section 7.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch07/ch07_02.py; Spanish filled by the Chapter 7 translator (es_tr07), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch07_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch07_02_mixing.pdf, ch07_02_mixing.svg
    "minimum, $-$ln #0": "mínimo, $-$ln #0",
    "sum,\n$\\Delta_\\mathrm{mix}G/nRT$": "suma,\n$\\Delta_\\mathrm{mix}G/nRT$",
    "Mole fraction of B, $x_\\mathrm{B}$": "Fracción molar de B, $x_\\mathrm{B}$",
    "$\\Delta_\\mathrm{mix}G/nRT$ and its two terms": "$\\Delta_\\mathrm{mix}G/nRT$ y sus dos términos",
    # ch07_02_raoult.pdf, ch07_02_raoult.svg
    "total, $p$": "total, $p$",
    "benzene, $p_\\mathrm{C_6H_6}$": "benceno, $p_\\mathrm{C_6H_6}$",
    "toluene,\n$p_\\mathrm{C_7H_8}$": "tolueno,\n$p_\\mathrm{C_7H_8}$",
    "circles: measured\ntotal pressure": "círculos: presión\ntotal medida",
    "Mole fraction of benzene in the liquid, $x_\\mathrm{C_6H_6}$":
        "Fracción molar de benceno en el líquido, $x_\\mathrm{C_6H_6}$",
    "Vapor pressure, $p$/bar": "Presión de vapor, $p$/bar",
    # ch07_02_deviation.pdf, ch07_02_deviation.svg
    "ethanol": "etanol",
    "water": "agua",
    "Henry": "Henry",
    "Raoult": "Raoult",
    "Mole fraction of ethanol in the liquid, $x_\\mathrm{ethanol}$":
        "Fracción molar de etanol en el líquido, $x_\\mathrm{etanol}$",
    "Partial pressure relative to the\npure liquid, $p_\\mathrm{J}/p_\\mathrm{J}^{*}$":
        "Presión parcial relativa al\nlíquido puro, $p_\\mathrm{J}/p_\\mathrm{J}^{*}$",
}

CSV = {
    # ch07_02_deviation.csv
    "Mole fraction of ethanol in the liquid": "Fracción molar de etanol en el líquido",
    "Boiling point/K": "Punto de ebullición/K",
    "Ethanol, p/p*": "Etanol, p/p*",
    "Water, p/p*": "Agua, p/p*",
    # ch07_02_mixing.csv
    "Mole fraction of B": "Fracción molar de B",
    "Gibbs energy of mixing / nRT": "Energía libre de mezcla / nRT",
    # ch07_02_raoult.csv
    "Mole fraction of benzene": "Fracción molar de benceno",
    "Benzene partial pressure (Raoult)/bar": "Presión parcial del benceno (Raoult)/bar",
    "Toluene partial pressure (Raoult)/bar": "Presión parcial del tolueno (Raoult)/bar",
    "Total pressure (Raoult)/bar": "Presión total (Raoult)/bar",
    "Total pressure measured/bar": "Presión total medida/bar",
}

VALUES = {
    "s72-fig1-alt": (
        "Energía libre de mezcla de dos gases ideales en función de la composición: negativa, mínima "
        "con cantidades iguales y más empinada en los extremos."),
    # numbers: #0=0, #1=1, #2=−0.78, #3=0.05, #4=−0.368, #5=0.632, #6=0.01, #7=−4.60, #8=2,
    # #9=−0.693
    "s72-fig1-long": (
        "El eje horizontal representa la fracción molar de B, de #0 a #1; el eje vertical, la energía "
        "libre de mezcla dividida por nRT, de #2 a #3. Una línea punteada marca el cero. Una curva "
        "discontinua, el término xA ln xA del componente A, empieza en cero para A puro, baja hasta su "
        "valor más bajo, #4, con una fracción molar de B de #5, y vuelve a cero para B puro. Una curva "
        "de trazo y punto, el término xB ln xB, es su imagen especular. La curva continua es su suma: "
        "vale cero solo para las sustancias puras, baja con mucha pendiente desde ambos extremos (su "
        "pendiente, con una fracción molar de B de #6, ya es #7) y alcanza su mínimo, −ln #8 = #9, con "
        "cantidades iguales, marcado con un punto."),
    "s72-fig2-alt": (
        "Presiones de vapor sobre soluciones de benceno y tolueno: las parciales y su suma son "
        "rectas, y los totales medidos quedan cerca de la suma."),
    # numbers: #0=0, #1=1, #2=0, #3=1.1, #4=0, #5=1.01, #6=0.389, #7=0, #8=0.389, #9=1.01, #10=3
    "s72-fig2-long": (
        "El eje horizontal representa la fracción molar de benceno en el líquido, de #0 a #1; el eje "
        "vertical, la presión de vapor, de #2 a #3 bar. Una recta discontinua, la presión parcial del "
        "benceno, sube de #4 a #5 bar, la presión de vapor del benceno puro. Una recta de trazo y "
        "punto, la presión parcial del tolueno, baja desde #6 bar, para el tolueno puro, hasta #7. La "
        "línea continua, su suma, va en línea recta de #8 a #9 bar. Once círculos vacíos, las "
        "presiones totales medidas, quedan sobre la línea continua en todo el intervalo, a menos de "
        "un #10 por ciento de ella."),
    "s72-fig3-alt": (
        "Presiones parciales del etanol y del agua relativas a los líquidos puros: ambas quedan por encima "
        "de las rectas de Raoult, salvo cerca de los líquidos puros."),
    # numbers: #0=0, #1=1, #2=0, #3=1.1, #4=0, #5=0.61, #6=0.488, #7=0.488, #8=0.75, #9=0.512,
    # #10=2.5, #11=5
    "s72-fig3-long": (
        "El eje horizontal representa la fracción molar de etanol en el líquido, de #0 a #1; el eje "
        "vertical, la presión parcial de cada componente dividida por la presión de vapor del líquido "
        "puro a la misma temperatura, de #2 a #3. Dos diagonales punteadas representan la ley de "
        "Raoult. Los puntos del etanol, círculos sobre una línea continua, suben con mucha pendiente "
        "desde #4, alcanzan #5 con una fracción molar de etanol de #6 (Raoult: #7) y se funden con la "
        "recta de Raoult cerca del etanol puro. Los puntos del agua, cuadrados sobre una línea "
        "discontinua, empiezan sobre la recta de Raoult cerca del agua pura, valen #8 a la misma "
        "composición (Raoult: #9) y bajan hasta cero en el etanol puro a lo largo de una recta de "
        "Henry discontinua y fina, de pendiente #10 respecto de la fracción molar de agua. Una segunda "
        "recta de Henry, de pendiente aproximada #11, va desde cero pasando solo por el punto más "
        "diluido del etanol."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
