"""Spanish strings for Section 2.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch02/ch02_01.py; filled by the translator of Chapter 2 (es_tr02, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch02_01
"""
from common import TODO  # noqa: F401

FIG = {
}

CSV = {
}

VALUES = {
    "s21-fig-signs-alt": (
        "Esquema de un sistema dentro de su frontera: el calor y el trabajo que entran cuentan "
        "como positivos; los que salen, como negativos."),
    "s21-fig-signs-long": (
        "Esquema. Un rectángulo sombreado en el centro es el sistema, rotulado con su energía "
        "interna U y con la primera ley, ΔU = q + w; su contorno grueso es la frontera, y el "
        "espacio que lo rodea es el entorno. A la izquierda, dos flechas onduladas representan el "
        "calor. La superior apunta hacia el sistema y está rotulada entra calor, q > #0; la "
        "inferior apunta hacia fuera y está rotulada sale calor, q < #1. A la derecha, dos flechas "
        "rectas representan el trabajo. La superior apunta hacia el sistema y está rotulada "
        "trabajo realizado sobre el sistema, w > #2; la inferior apunta hacia fuera y está "
        "rotulada trabajo realizado por el sistema, w < #3."),
    "s21-fig-paths-alt": (
        "Dos maneras de dar al agua los mismos #0 kJ, agitándola en un recipiente aislado y "
        "calentándola en una placa; ambas acaban en el mismo estado."),
    "s21-fig-paths-long": (
        "Esquema, no está a escala, en dos paneles. En el panel (a), el agua llena un recipiente "
        "rodeado de aislamiento. Un motor situado encima del recipiente hace girar un eje con una "
        "paleta en el agua, y una flecha recta a lo largo del eje marca el trabajo realizado sobre "
        "el agua. El rótulo inferior dice w = +#0 kJ, q = #1. En el panel (b), la misma cantidad "
        "de agua está en un vaso de precipitados de pared delgada sobre una placa calefactora, y "
        "unas flechas onduladas suben de la placa al agua para marcar el calor. El rótulo inferior "
        "dice q = +#2 kJ, w = #3. Una línea bajo los dos paneles indica que ambas muestras llegan "
        "al mismo estado final, con ΔU = +#4 kJ."),
}

# Spanish number forms of the script's value macros, for labels: \ESpathE (5.00)
TIKZ = {
    "ch02_01_paths": [
        ("\\node at (0.95,1.7) {water}", "\\node at (0.95,1.7) {agua}"),
        ("\\node at (5.7,1.95) {water}", "\\node at (5.7,1.95) {agua}"),
        ("{stirred, insulated flask\\\\[1pt]\n    $w=+\\pathE$\\,kJ, \\ $q=0$}",
         "{agitada, aislada\\\\[1pt]\n    $w=+\\ESpathE$\\,kJ, \\ $q=0$}"),
        ("\\node[white] at (5.7,0.425) {hot plate}",
         "\\node[white,font=\\scriptsize] at (5.7,0.425) {placa calefactora}"),
        ("{heated on a hot plate\\\\[1pt]\n    $q=+\\pathE$\\,kJ, \\ $w=0$}",
         "{calentada en la placa\\\\[1pt]\n    $q=+\\ESpathE$\\,kJ, \\ $w=0$}"),
        ("{same final state in both: \\ $\\Delta U=+\\pathE$\\,kJ}",
         "{el mismo estado final en ambos casos: \\ $\\Delta U=+\\ESpathE$\\,kJ}"),
    ],
    "ch02_01_signs": [
        ("{surroundings}", "{entorno}"),
        ("{system}", "{sistema}"),
        ("{internal energy $U$}", "{energía interna $U$}"),
        ("{heat in, $q>0$}", "{entra calor, $q>0$}"),
        ("{heat out, $q<0$}", "{sale calor, $q<0$}"),
        ("{work done on\\\\the system, $w>0$}", "{trabajo realizado\\\\sobre el\\\\sistema, $w>0$}"),
        ("{work done by\\\\the system, $w<0$}", "{trabajo realizado\\\\por el\\\\sistema, $w<0$}"),
        ("{boundary}", "{frontera}"),
    ],
}
TIKZ_KEEP = ["motor", "final"]   # English words that are also correct Spanish in a TikZ label
