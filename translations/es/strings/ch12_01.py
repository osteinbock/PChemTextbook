"""Spanish strings for Section 12.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch12/ch12_01.py; filled by the translator of Chapter 12 (es_tr12, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch12_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch12_01_pressure.pdf, ch12_01_pressure.svg
    "Amount of substance\nper volume, $(n/V)$/(mol L$^{-1}$)":
        "Cantidad de sustancia\npor volumen, $(n/V)$/(mol L$^{-1}$)",
    #   as received: "Viscosity ratio, $\\eta/\\eta$(1 bar)"
    "Viscosity ratio, $\\eta/\\eta$(#0 bar)": "Cociente de viscosidades,\n$\\eta/\\eta$(#0 bar)",
    # ch12_01_temp.pdf, ch12_01_temp.svg
    "N$_2$, slope #0": "N$_2$, pendiente #0",
    "Ar, slope #0": "Ar, pendiente #0",
    "He, slope #0": "He, pendiente #0",
    "hard spheres,\nslope #0": "esferas rígidas,\npendiente #0",
    "Viscosity ratio, $\\eta/\\eta$(#0 K)": "Cociente de viscosidades, $\\eta/\\eta$(#0 K)",
}

CSV = {
    # ch12_01_pressure.csv
    "(n/V) of nitrogen/(mol L−1)": "(n/V) del nitrógeno/(mol L−1)",
    "(n/V) of argon/(mol L−1)": "(n/V) del argón/(mol L−1)",
    "(n/V) of helium/(mol L−1)": "(n/V) del helio/(mol L−1)",
    "η/η(#0 bar) of nitrogen": "η/η(#0 bar) del nitrógeno",
    "η/η(#0 bar) of argon": "η/η(#0 bar) del argón",
    "η/η(#0 bar) of helium": "η/η(#0 bar) del helio",
    # ch12_01_temp.csv
    "η of nitrogen/(µPa s)": "η del nitrógeno/(µPa s)",
    "η of argon/(µPa s)": "η del argón/(µPa s)",
    "η of helium/(µPa s)": "η del helio/(µPa s)",
    "η/η(#0 K) of nitrogen": "η/η(#0 K) del nitrógeno",
    "η/η(#0 K) of argon": "η/η(#0 K) del argón",
    "η/η(#0 K) of helium": "η/η(#0 K) del helio",
}

VALUES = {
    # s121-fig1-alt
    # numbers: #0=1, #1=50, #2=50, #3=5
    "s121-fig1-alt": (
        "Dos gráficas en función de la presión: de #0 a #1 bar, la densidad de tres gases se multiplica "
        "por unos #2 y su viscosidad varía como mucho un #3 por ciento."),
    # s121-fig1-long
    # numbers: #0=0, #1=50, #2=0, #3=0, #4=2.07, #5=2.03, #6=1.97, #7=50, #8=1, #9=1, #10=50,
    # #11=0.98, #12=1.07, #13=1.049, #14=1.047, #15=50, #16=1.009, #17=1
    "s121-fig1-long": (
        "Ambos paneles comparten un eje horizontal de presión, de #0 a #1 bar. El panel (a) "
        "muestra la cantidad de gas por unidad de volumen, n/V, en moles por litro. Para los tres "
        "gases sube casi por la misma recta, desde #2, a #3 bar, hasta #4 para el argón, #5 para "
        "el nitrógeno y #6 para el helio, a #7 bar. El panel (b) muestra la viscosidad dividida "
        "por su valor a #8 bar, de #9 bar a #10 bar, en un eje vertical de #11 a #12. El argón "
        "(línea discontinua, cuadrados) y el nitrógeno (línea continua, círculos) suben despacio "
        "y casi juntos hasta #13 y #14, a #15 bar; el helio (línea de trazo y punto, triángulos) "
        "se mantiene casi plano y llega a #16. Una línea punteada marca un cociente de #17."),
    # s121-fig2-alt
    # numbers: #0=200, #1=700
    "s121-fig2-alt": (
        "Gráfica en ejes logarítmicos: de #0 a #1 K, la viscosidad del nitrógeno, el argón y el "
        "helio crece más deprisa que la raíz cuadrada de la temperatura."),
    # s121-fig2-long
    # numbers: #0=200, #1=700, #2=300, #3=0.62, #4=2.15, #5=1, #6=300, #7=200, #8=700, #9=0.703,
    # #10=1.92, #11=0.80, #12=0.722, #13=1.84, #14=0.74, #15=0.760, #16=1.80, #17=0.69,
    # #18=0.50, #19=0.816, #20=1.53, #21=300, #22=300, #23=300, #24=17.9, #25=22.7, #26=19.9
    "s121-fig2-long": (
        "El eje horizontal representa la temperatura, con datos de #0 a #1 K, y el eje vertical, "
        "la viscosidad dividida por su valor a #2 K, de #3 a #4, ambos en escala logarítmica, de "
        "modo que una ley de potencias aparece como una recta cuya pendiente es el exponente; los "
        "rótulos están a la derecha del marco. Los tres gases pasan por #5, a #6 K. Entre #7 y "
        "#8 K, el cociente sube de #9 a #10 para el argón (línea discontinua, cuadrados, "
        "pendiente #11), de #12 a #13 para el nitrógeno (línea continua, círculos, pendiente #14) "
        "y de #15 a #16 para el helio (línea de trazo y punto, triángulos, pendiente #17). Una "
        "línea punteada de pendiente #18, la predicción de esferas rígidas, va de #19 a #20; a "
        "temperaturas superiores a #21 K queda por debajo de las tres curvas, y a temperaturas "
        "inferiores a #22 K, por encima de ellas. A #23 K, las viscosidades son #24, #25 y #26 "
        "micropascales segundo para el nitrógeno, el argón y el helio."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
