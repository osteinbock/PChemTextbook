"""Spanish strings for Section 19.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch19/ch19_01.py; filled by the translator of Chapter 19 (es_tr19, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch19_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch19_01_curve.pdf, ch19_01_curve.svg
    "two separated H atoms": "dos átomos de H separados",
    "parabola, $k_\\mathrm{f}$": "parábola, $k_\\mathrm{f}$",
    "zero-point\nlevel": "nivel del\npunto cero",
    # ch19_01_curve.pdf, ch19_01_curve.svg, ch19_01_vb.pdf, ch19_01_vb.svg
    "Internuclear distance, $R$/pm": "Distancia internuclear, $R$/pm",
    # ch19_01_curve.pdf, ch19_01_curve.svg
    "Potential energy, $V$/eV": "Energía potencial, $V$/eV",
    # ch19_01_vb.pdf, ch19_01_vb.svg
    "from measured constants": "de constantes medidas",
    "paired\nspins": ("espines\napareados", {"dx": -8, "dy": 0.35}),
    "parallel spins": "espines paralelos",
    "Energy, $E$/eV": "Energía, $E$/eV",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$D_\\mathrm{e}$", "$D_0$", "$R_\\mathrm{e}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch19_01_curve.csv, ch19_01_vb.csv
    "Internuclear distance R/pm": "Distancia internuclear R/pm",
    # ch19_01_curve.csv
    "Potential energy V/eV (Morse form)": "Energía potencial V/eV (tipo Morse)",
    "Harmonic parabola V/eV": "Parábola armónica V/eV",
    # ch19_01_vb.csv
    "From measured constants (Morse form) E/eV": "De constantes medidas (tipo Morse) E/eV",
    "Paired spins, symmetric sum of two products E/eV":
        "Espines apareados, suma simétrica de dos productos E/eV",
    "Parallel spins E/eV": "Espines paralelos E/eV",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    "s191-fig1-alt": (
        "Curva de energía potencial del hidrógeno: la energía de disociación, contada desde el "
        "nivel del punto cero, es menor que la profundidad del pozo."),
    "s191-fig1-long": (
        "El eje horizontal representa la distancia internuclear R, de #0 a #1 pm, y el eje "
        "vertical, la energía potencial V, de #2 a #3 eV. Una línea punteada en cero marca dos "
        "átomos de hidrógeno separados. La curva continua entra por el borde superior de la "
        "gráfica y baja de forma pronunciada, pasa por cero en #4 pm y alcanza su mínimo, #5 eV, "
        "en la longitud de enlace en el equilibrio, #6 pm, marcada por una línea vertical "
        "punteada; después sube hasta #7 eV, a #8 pm, y se acerca a cero, hasta alcanzar #9 eV, a "
        "#10 pm. Una parábola discontinua con la constante de fuerza #11 N/m sigue la curva cerca "
        "del mínimo y queda por encima de ella del lado de las distancias largas. Una línea "
        "horizontal corta, #12 eV por encima del mínimo, entre #13 y #14 pm, es el nivel del "
        "punto cero. Dos flechas de doble punta a la derecha comparan la profundidad del pozo, "
        "#15 eV desde el mínimo hasta cero, con la energía de disociación, #16 eV desde el nivel "
        "del punto cero hasta cero."),
    "s191-fig2-alt": (
        "Energía de dos átomos de hidrógeno según su distancia: con espines apareados, un pozo "
        "menos profundo que el medido; con espines paralelos, repulsión."),
    "s191-fig2-long": (
        "El eje horizontal representa la distancia internuclear R, de #0 a #1 pm, y el eje "
        "vertical, la energía, de #2 a #3 eV, respecto de dos átomos de hidrógeno separados, cuyo "
        "nivel está marcado por una línea punteada en cero. La curva continua es el pozo calculado a partir "
        "de constantes medidas, de tipo Morse, con su mínimo, #4 eV, a #5 pm. La curva "
        "discontinua, calculada con la suma de dos productos de orbitales 1s del hidrógeno con "
        "espines apareados, queda por encima de ella en todas partes y tiene un mínimo menos "
        "profundo, #6 eV, a #7 pm. La curva de trazo y punto, para espines paralelos, no tiene "
        "mínimo: entra en la gráfica por el borde superior cerca de #8 pm y baja monótonamente, "
        "pasando por #9 eV, a #10 pm, hacia cero a grandes distancias."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
