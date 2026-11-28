"""Spanish strings for Section 7.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch07/ch07_01.py; Spanish filled by the Chapter 7 translator (es_tr07), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch07_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch07_01_vpartial.pdf, ch07_01_vpartial.svg
    "pure ethanol": "etanol puro",
    "minimum": "mínimo",
    "Ethanol, $V_\\mathrm{B}$/(cm$^3$ mol$^{-1}$)": "Etanol, $V_\\mathrm{B}$/(cm$^3$ mol$^{-1}$)",
    "pure water": "agua pura",
    "maximum": "máximo",
    "Water, $V_\\mathrm{A}$/(cm$^3$ mol$^{-1}$)": "Agua, $V_\\mathrm{A}$/(cm$^3$ mol$^{-1}$)",
    "Mole fraction of ethanol, $x_\\mathrm{B}$": "Fracción molar de etanol, $x_\\mathrm{B}$",
}

CSV = {
    # ch07_01_vpartial.csv
    "Mole fraction of ethanol, xB": "Fracción molar de etanol, xB",
    "Ethanol, VB/(cm3 mol-1)": "Etanol, VB/(cm3 mol-1)",
    "Water, VA/(cm3 mol-1)": "Agua, VA/(cm3 mol-1)",
}

VALUES = {
    # Two-panel graph against the mole fraction of ethanol: where ethanol's partial molar volume
    # falls to a minimum, water's rises to a maximum.
    "s71-fig-alt": (
        "Dos gráficas en función de la fracción molar de etanol: donde el volumen molar "
        "parcial del etanol baja a un mínimo, el del agua sube a un máximo."),
    # numbers: #0=0, #1=1, #2=25, #3=55.1, #4=53.1, #5=0.06, #6=58.69, #7=1, #8=18.07, #9=18.11,
    # #10=13.8
    "s71-fig-long": (
        "Ambos paneles comparten el eje horizontal, la fracción molar de etanol, de #0 a #1, a #2 °C. "
        "Panel (a), línea continua: el volumen molar parcial del etanol empieza en #3 cm³ mol⁻¹ en "
        "solución muy diluida, baja hasta un mínimo de #4 cm³ mol⁻¹, a una fracción molar de #5, luego "
        "sube de forma continua y alcanza una línea punteada en #6 cm³ mol⁻¹, el volumen molar del "
        "etanol puro, a la fracción molar #7. Panel (b), línea discontinua: el volumen molar parcial "
        "del agua empieza en #8 cm³ mol⁻¹, el volumen molar del agua pura, marcado por una línea "
        "punteada; sube ligeramente hasta un máximo de #9 cm³ mol⁻¹ a la misma fracción molar en la "
        "que el del etanol tiene su mínimo, y luego baja, primero de forma pronunciada, después más "
        "suavemente, con un hombro en la mitad del intervalo, y de forma más pronunciada cerca del "
        "etanol puro, hasta llegar a #10 cm³ mol⁻¹ en etanol casi puro. Ambas líneas se calculan con "
        "una fórmula ajustada a densidades medidas."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
