"""Spanish strings for Section 6.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch06/ch06_03.py; filled by the translator of Chapter 6 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch06_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch06_03_vapor.pdf, ch06_03_vapor.svg
    "normal boiling point": "punto de ebullición\nnormal",
    "measured": "medida",
    "computed line": "recta calculada",
    "Vapor pressure, ln($p$*/$p$°)": "Presión de vapor, ln($p$*/$p$°)",
    "Inverse temperature, #0 K/$T$": "Temperatura inversa, #0 K/$T$",
    "Departure from\nthe line/%": "Desviación respecto\nde la recta/%",
}

CSV = {
    "Measured vapor pressure/bar": "Presión de vapor medida/bar",
    "ln(p*/p0), measured": "ln(p*/p0), medido",
    "ln(p*/p0), computed line": "ln(p*/p0), recta calculada",
    "Departure of the measured pressure from the line/%": "Desviación de la presión medida respecto de la recta/%",
}

VALUES = {
    "s63-fig-alt": (
        'Logaritmo de la presión de vapor del agua en función de 1/T: los puntos medidos siguen una '
        'línea casi recta y caen por debajo en ambos extremos.'),
    # numbers: #0=1000, #1=1.4, #2=714, #3=3.8, #4=263, #5=1, #6=−6, #7=8, #8=−5.10, #9=273.16,
    # #10=5.37, #11=645, #12=373.12, #13=0.013, #14=−30, #15=10, #16=2, #17=20, #18=−15,
    # #19=645, #20=−16, #21=298, #22=−27
    "s63-fig-long": (
        'Dos paneles comparten el eje horizontal, #0 K/T, desde #1 (unos #2 K, a la izquierda) hasta '
        '#3 (unos #4 K, a la derecha). Panel (a): el eje vertical es el logaritmo natural de la '
        'presión de vapor dividida por #5 bar, de #6 a #7. Los puntos medidos van desde #8, en el '
        'punto triple, a #9 K, hasta #10, a #11 K, cerca del punto crítico. Una recta discontinua, '
        'calculada con la entalpía de vaporización en el punto de ebullición normal, pasa por el '
        'punto de #12 K, donde el logaritmo vale #13. Panel (b): el eje vertical es la desviación de '
        'la presión medida respecto de la recta, en porcentaje, negativa por debajo de ella, de #14 '
        'a #15. La curva se mantiene a menos de #16 por ciento de cero en un margen de #17 K en '
        'torno al punto de ebullición y baja hasta #18 por ciento, a #19 K; hasta #20 por ciento, a '
        '#21 K, y hasta #22 por ciento en el punto triple.'),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
