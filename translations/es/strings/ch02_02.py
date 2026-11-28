"""Spanish strings for Section 2.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch02/ch02_02.py; filled by the translator of Chapter 2 (es_tr02, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch02_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch02_02_work_area.pdf, ch02_02_work_area.svg
    "one step\n−$w$ = #0 kJ": "un paso\n−$w$ = #0 kJ",
    "reversible (isotherm)\n−$w$ = #0 kJ": "reversible (isoterma)\n−$w$ = #0 kJ",
    "work given up\n#0 kJ": ("trabajo perdido\n#0 kJ", {"dx": -0.4}),
    "Pressure/bar": "Presión/bar",
    "two steps\n−$w$ = #0 kJ": "dos pasos\n−$w$ = #0 kJ",
}

CSV = {
    # ch02_02_work_area.csv
    "Pressure on the isotherm/bar": "Presión sobre la isoterma/bar",
    "External pressure, one step/bar": "Presión externa, un paso/bar",
    "External pressure, two steps/bar": "Presión externa, dos pasos/bar",
}

VALUES = {
    "w22-fig-alt": (
        "Dos gráficas de presión y volumen: una expansión de un paso pierde #0 kJ del trabajo "
        "reversible; una de dos pasos, solo #1 kJ."),
    "w22-fig-long": (
        "En ambos paneles, el eje horizontal representa el volumen, de #0 a #1 L, y el eje "
        "vertical, la presión, de #2 a #3 bar. Una curva continua es la isoterma de #4 mol de gas "
        "ideal a #5 K, que baja desde el estado inicial i, con #6 L y #7 bar, hasta el estado "
        "final f, con #8 L y #9 bar; el área bajo ella, #10 kJ, es el trabajo reversible. En el "
        "panel (a), la presión externa, discontinua, baja de golpe hasta #11 bar. El área sin rayar "
        "bajo ella, #12 kJ, es el trabajo que realiza el gas, y la región rayada entre ella y la "
        "isoterma, #13 kJ, es el trabajo perdido. En el panel (b), la presión externa baja "
        "primero a #14 bar hasta que el gas llega a #15 L, y después hasta #16 bar; el gas "
        "realiza #17 kJ, y la región rayada se reduce a #18 kJ."),
}

TIKZ = {
    "ch02_02_piston": [
        ("{external pressure, $p_\\mathrm{ex}$}", "{presión externa, $p_\\mathrm{ex}$}"),
        ("{gas, pressure $p$}", "{gas, presión $p$}"),
        ("{volume swept out, d$V$}", "{volumen barrido, d$V$}"),
        ("node[anchor=north,inner sep=1.5pt] {piston}",
         "node[anchor=north,inner sep=1.5pt] {pistón}"),
    ],
}
TIKZ_KEEP = ["gas"]   # English words that are also correct Spanish in a TikZ label
