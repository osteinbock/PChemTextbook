"""Spanish strings for Section 19.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch19/ch19_02.py; filled by the translator of Chapter 19 (es_tr19, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch19_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch19_02_curves.pdf, ch19_02_curves.svg
    "large set of functions": "conjunto grande de funciones",
    "bonding": "enlazante",
    "antibonding": "antienlazante",
    "Internuclear distance, $R$/pm": "Distancia internuclear, $R$/pm",
    "Energy relative to H + H$^+$, $(V-E_\\mathrm{1s})$/eV":
        "Energía respecto de H + H$^+$, $(V-E_\\mathrm{1s})$/eV",
    # ch19_02_orbitals.pdf, ch19_02_orbitals.svg
    "Density, ψ$^2$/$a_0^{-3}$": "Densidad, ψ$^2$/$a_0^{-3}$",
    "Difference/$a_0^{-3}$": "Diferencia/$a_0^{-3}$",
    "bonding\norbital": "orbital\nenlazante",
    "average of the two\natomic densities": "promedio de las dos\ndensidades atómicas",
    "bonding density\nminus the average": ("densidad\nenlazante menos\nel promedio", {"dy": 0.008}),
    "antibonding\norbital": "orbital\nantienlazante",
    "node": "nodo",
    "Position along the internuclear axis, $x$/pm": "Posición a lo largo del eje internuclear, $x$/pm",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "A", "B", "(a)", "(b)", "(c)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch19_02_curves.csv
    "Internuclear distance/pm": "Distancia internuclear/pm",
    "Bonding curve/eV": "Curva enlazante/eV",
    "Antibonding curve/eV": "Curva antienlazante/eV",
    "Minimum from a large set of functions/eV": "Mínimo con un conjunto grande de funciones/eV",
    # ch19_02_orbitals.csv
    "Position/pm": "Posición/pm",
    "Bonding density/a₀⁻³": "Densidad enlazante/a₀⁻³",
    "Antibonding density/a₀⁻³": "Densidad antienlazante/a₀⁻³",
    "Average atomic density/a₀⁻³": "Densidad atómica promedio/a₀⁻³",
    "Bonding minus average/a₀⁻³": "Enlazante menos promedio/a₀⁻³",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    "s192-f1-alt": (
        "Energía en función de la distancia internuclear: la curva enlazante tiene un pozo poco "
        "profundo cerca de #0 pm; la antienlazante queda sobre cero."),
    "s192-f1-long": (
        "El eje horizontal representa la distancia internuclear, de #0 a #1 pm, y el eje "
        "vertical, la energía respecto de un átomo de hidrógeno y un protón separado, de #2 a #3 "
        "eV. Ambas curvas se calculan con el modelo de dos orbitales. La curva enlazante, "
        "continua, empieza en #4 eV, a #5 pm, pasa por debajo de cero a unos #6 pm, alcanza un mínimo, #7 eV, "
        "a #8 pm y sube lentamente hacia cero, hasta llegar a #9 eV, a #10 pm. La curva "
        "antienlazante, discontinua, entra en la gráfica con #11 eV cerca de #12 pm y baja "
        "monótonamente hacia cero sin ningún mínimo; a #14 pm sigue estando #13 eV por encima de "
        "cero. Un punto, a #15 pm y #16 eV, marca el mínimo de un cálculo con un conjunto grande "
        "de funciones, más profundo y a menor distancia que el mínimo de la curva enlazante."),
    "s192-f2-alt": (
        "Tres gráficas de densidad electrónica sobre el eje de enlace: el orbital "
        "enlazante gana densidad entre los núcleos; el antienlazante tiene un nodo."),
    "s192-f2-long": (
        "Los tres paneles comparten el eje horizontal, la posición a lo largo del eje "
        "internuclear, de #0 a #1 pm, con los núcleos A y B en #2 y #3 pm, para una distancia "
        "internuclear de #4 pm. Las densidades están en unidades del inverso del cubo del radio "
        "de Bohr. Los paneles (a) y (c) van de #5 a #6 y muestran, con una línea de trazo y "
        "punto, el promedio de las densidades de los dos orbitales 1s del hidrógeno, que tiene "
        "un máximo, #7, en cada núcleo y baja hasta #8 en el punto medio. En el panel (a), la "
        "densidad enlazante, continua, vale #9 en los núcleos y #10 en el punto medio, cerca del "
        "promedio. El panel (b), de #11 a #12, muestra la densidad enlazante menos el promedio: "
        "unos #13 en cada núcleo y #14 en el punto medio, con valores positivos a menos de unos #15 pm "
        "del punto medio. En el panel (c), la densidad antienlazante, discontinua, es mayor que el "
        "promedio en los núcleos, donde vale #16, y cae a cero en el punto medio, el nodo. Lejos "
        "de los núcleos, todas las curvas bajan hacia cero."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
