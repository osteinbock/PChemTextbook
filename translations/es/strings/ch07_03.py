"""Spanish strings for Section 7.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch07/ch07_03.py; Spanish filled by the Chapter 7 translator (es_tr07), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch07_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch07_03_freezing.pdf, ch07_03_freezing.svg
    "sucrose": "sacarosa",
    "glucose": "glucosa",
    "Molality of solute, $b_\\mathrm{B}$/(mol kg$^{-1}$)": "Molalidad del soluto, $b_\\mathrm{B}$/(mol kg$^{-1}$)",
    "Freezing-point depression, $\\Delta T$/K": "Descenso crioscópico, $\\Delta T$/K",
}

CSV = {
    # ch07_03_freezing.csv
    "Molality/(mol kg-1)": "Molalidad/(mol kg-1)",
    "Glucose, depression/K": "Glucosa, descenso/K",
    "Sucrose, depression/K": "Sacarosa, descenso/K",
    "NaCl, depression/K": "NaCl, descenso/K",
}

VALUES = {
    "s73-fig-alt": (
        "Descenso crioscópico en función de la molalidad: glucosa y sacarosa siguen una recta a "
        "molalidad baja; el cloruro de sodio, una casi el doble de empinada."),
    # numbers: #0=0, #1=2, #2=0, #3=8, #4=1.86, #5=0.564, #6=0.578, #7=0.3, #8=2, #9=3.99,
    # #10=4.57, #11=3.72, #12=25, #13=1.02, #14=0.3, #15=7.13, #16=2, #17=7.44
    "s73-fig-long": (
        "El eje horizontal representa la molalidad del soluto, de #0 a #1 moles por kilogramo de "
        "agua; el eje vertical, el descenso crioscópico, de #2 a #3 K. Dos rectas punteadas que "
        "parten del origen son los resultados para soluciones diluidas con una partícula por unidad "
        "fórmula, de pendiente #4 kelvin kilogramos por mol, y con dos partículas, con el doble de "
        "pendiente. La curva de trazo y punto de la glucosa y la curva discontinua de la sacarosa "
        "quedan sobre la recta inferior a molalidad baja: con #7 moles por kilogramo valen #5 y #6 K. "
        "Ambas se curvan por encima de ella al aumentar la molalidad, la sacarosa con más fuerza: con "
        "#8 moles por kilogramo alcanzan #9 y #10 K, frente a #11 K sobre la recta. La curva continua "
        "del cloruro de sodio, estimada a partir de mediciones en sus soluciones a #12 °C, va un poco "
        "por debajo de la recta superior en todas las molalidades: con #14 moles por kilogramo vale "
        "#13 K, y con #16 moles por kilogramo, #15 K, frente a #17 K sobre la recta."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
