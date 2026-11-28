"""Spanish strings for Section 4.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch04/ch04_03.py. Filled by the translator of Chapter 4 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch04_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch04_03_cycle.pdf, ch04_03_cycle.svg
    "isotherm at $T_\\mathrm{hot}$,\n$q_\\mathrm{hot}$ absorbed":
        "isoterma a $T_\\mathrm{caliente}$,\nabsorbe $q_\\mathrm{caliente}$",
    "adiabat, gas cools": "adiabática,\nel gas se enfría",
    "adiabat,\ngas warms": ("adiabática,\nel gas\nse calienta", {"dx": 0.6, "dy": -0.75, "fontsize": 7}),
    "isotherm at $T_\\mathrm{cold}$, heat released": "isoterma a $T_\\mathrm{frío}$, cede calor",
    "net work, $-w$\n= enclosed area": "trabajo neto, $-w$\n= área encerrada",
    # "Volume, $V$/L": "Volumen, $V$/L",  (common.py)
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch04_03_cycle.csv
    "Step": "Paso",
    # "Volume/L": "Volumen/L",  (common.py)
    # "Pressure/bar": "Presión/bar",  (common.py)
    # "Temperature/K": "Temperatura/K",  (common.py)
    # ch04_03_cycle.csv (body)
    "#0 to #1, isotherm": "de #0 a #1, isoterma",
    "#0 to #1, adiabat": "de #0 a #1, adiabática",
    "back at #0": "de vuelta en #0",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s43-flow-alt (159 characters; English 160)
    # numbers: #0=40
    "s43-flow-alt": (
        'Flujos de energía: una central convierte el #0 por ciento de su calor en trabajo; '
        'una bomba de calor entrega como calor el trabajo recibido más calor exterior.'),
    # s43-flow-long (816 characters)
    # numbers: #0=100, #1=40, #2=60, #3=68, #4=32, #5=100
    "s43-flow-long": (
        'Dos paneles, cada uno con un reservorio caliente arriba, un reservorio frío abajo y el '
        'dispositivo entre ambos; las anchuras de las flechas son proporcionales a las energías. '
        'Panel (a), una central de carbón: una flecha rotulada q caliente, #0 por ciento, baja desde '
        'el reservorio caliente (carbón que arde) hasta la máquina; una flecha rotulada menos w, #1 '
        'por ciento, sale hacia la derecha como trabajo; una flecha rotulada menos q frío, #2 por '
        'ciento, baja hasta el reservorio frío (agua de refrigeración y aire). Panel (b), una bomba '
        'de calor: una flecha rotulada q frío, #3 por ciento, sube desde el reservorio frío (aire '
        'exterior) hasta la bomba; una flecha rotulada w, #4 por ciento, entra desde la derecha como '
        'trabajo eléctrico; una flecha rotulada menos q caliente, #5 por ciento, sube hasta el '
        'reservorio caliente (la casa). En ambos paneles, el trabajo es igual a la diferencia entre '
        'los dos calores.'),
    # s43-fig-cycle-alt (139 characters)
    "s43-fig-cycle-alt": (
        'Diagrama presión-volumen de un ciclo de Carnot: dos isotermas y dos adiabáticas encierran '
        'un área sombreada, el trabajo neto del gas en un ciclo.'),
    # s43-fig-cycle-long (626 characters)
    # numbers: #0=0, #1=50, #2=0, #3=11, #4=1.00, #5=1, #6=5.00, #7=9.98, #8=600, #9=2,
    # #10=15.0, #11=3.33, #12=3, #13=42.4, #14=0.588, #15=300, #16=4, #17=14.1, #18=1.76, #19=1,
    # #20=2.74
    "s43-fig-cycle-long": (
        'El eje horizontal representa el volumen, de #0 a #1 L, y el eje vertical, la presión, de #2 '
        'a #3 bar. El ciclo de #4 mol de un gas ideal monoatómico se recorre en el sentido de las '
        'agujas del reloj pasando por cuatro estados marcados. Desde el estado #5 (#6 L, #7 bar), la '
        'isoterma continua a #8 K baja hasta el estado #9 (#10 L, #11 bar) mientras el gas absorbe '
        'calor. Una adiabática de trazo y punto baja después con más pendiente hasta el estado #12 '
        '(#13 L, #14 bar) a medida que el gas se enfría. La isoterma discontinua a #15 K lleva de '
        'vuelta hasta el estado #16 (#17 L, #18 bar) mientras el gas cede calor, y una segunda '
        'adiabática sube con fuerte pendiente hasta el estado #19 a medida que el gas se calienta. '
        'La región sombreada encerrada por las cuatro curvas es el trabajo neto '
        'realizado por el gas, #20 kJ por ciclo.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
# Spanish number forms of the script's value macros, for labels: \ESfaw (0.4020), \ESfac (0.5980), \ESfbw (0.3226), \ESfbc (0.6774)
TIKZ = {
    "ch04_03_flows": [
        ("{hot reservoir\\\\burning coal}", "{reservorio caliente\\\\carbón que arde}"),
        ("{cold reservoir\\\\cooling water, air}", "{reservorio frío\\\\agua y aire}"),
        ("{engine}", "{\\scriptsize máquina}"),
        ("{$q_\\mathrm{hot}$, 100\\%}", "{$q_\\mathrm{caliente}$, 100\\,\\%}"),
        ("{$-q_\\mathrm{cold}$, \\facpct\\%}", "{$-q_\\mathrm{frío}$, \\facpct\\,\\%}"),
        ("{hot reservoir\\\\house}", "{reservorio caliente\\\\casa}"),
        ("{cold reservoir\\\\outdoor air}", "{reservorio frío\\\\aire exterior}"),
        ("{heat\\\\pump}", "{\\scriptsize bomba\\\\\\scriptsize de calor}"),
        ("{$-q_\\mathrm{hot}$, 100\\%}", "{$-q_\\mathrm{caliente}$, 100\\,\\%}"),
        ("{$q_\\mathrm{cold}$, \\fbcpct\\%}", "{$q_\\mathrm{frío}$, \\fbcpct\\,\\%}"),
        ("{$-w$, \\fawpct\\%}", "{$-w$, \\fawpct\\,\\%}"),
        ("{$w$, \\fbwpct\\%}", "{$w$, \\fbwpct\\,\\%}"),
        # no English words (stay unless you add them):
        #   "{(a)}"
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

# Other files the script writes (not translated): figures\src\ch04_03_values.tex
