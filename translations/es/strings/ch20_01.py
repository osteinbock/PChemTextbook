"""Spanish strings for Section 20.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch20/ch20_01.py; Spanish filled by the Chapter 20 translator (es_tr20, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch20_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch20_01_levels.pdf, ch20_01_levels.svg
    "lone pair, out of plane": "par solitario fuera del plano",
    "lone pair, in plane": "par solitario en el plano",
    "O–H bonding": "enlazante O–H",
    "mostly O 2s, bonding": "sobre todo O 2s, enlazante",
    "Ionization energy, $I$/eV": "Energía de ionización, $I$/eV",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "12.6 eV", "1b$_1$", "14.8 eV", "3a$_1$", "18.6 eV", "1b$_2$", "32.6 eV", "2a$_1$", "2.2 eV"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch20_01_levels.csv
    "Orbital": "Orbital",
    "Character": "Carácter",
    "Vertical ionization energy/eV (measured)": "Energía de ionización vertical/eV (medida)",
    # ch20_01_levels.csv (body)
    "O 2p lone pair, out of plane": "par solitario O 2p, fuera del plano",
    "lone pair and weak O–H bond, in plane": "par solitario y enlace O–H débil, en el plano",
    "O–H bonding, in plane": "enlazante O–H, en el plano",
    "mostly O 2s, bonding": "sobre todo O 2s, enlazante",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s201-fig-levels-alt (130 characters)
    # Energy-level diagram of water: four measured valence levels, each holding two electrons,
    # with the two lone-pair levels at the top.
    "s201-fig-levels-alt": (
        "Diagrama de niveles de energía del agua: cuatro niveles de valencia medidos, cada uno "
        "con dos electrones, y arriba los dos de pares solitarios."),
    # s201-fig-levels-long (773 characters)
    # numbers: #0=10, #1=35, #2=12.6, #3=14.8, #4=18.6, #5=32.6, #6=2.2
    "s201-fig-levels-long": (
        "Un eje vertical de energía de ionización va desde #0 eV, arriba, hasta #1 eV, abajo, "
        "de modo que los electrones menos ligados aparecen más arriba. Cuatro líneas "
        "horizontales cortas marcan las energías de ionización verticales medidas de los "
        "orbitales de valencia del agua, cada una con dos flechas de sentido opuesto para sus "
        "dos electrones; cada línea lleva su valor a la izquierda y, a la derecha, el nombre de "
        "su orbital y una descripción breve. De arriba abajo: 1b1, a #2 eV, el par solitario 2p "
        "del oxígeno perpendicular al plano molecular; 3a1, a #3 eV, un par solitario con algo "
        "de enlace O–H, en el plano; 1b2, a #4 eV, el principal orbital enlazante O–H, en el "
        "plano; y 2a1, a #5 eV, sobre todo 2s del oxígeno y enlazante. Una flecha doble junto "
        "al eje, al lado de los dos niveles superiores, marca su diferencia de #6 eV."),
    # s201-fig-walsh-alt (142 characters)
    # numbers: #0=180, #1=90
    "s201-fig-walsh-alt": (
        "Diagrama de Walsh esquemático de una molécula AH2: al cerrarse el ángulo de #0 a #1 "
        "grados, 3a1 baja de forma pronunciada, 1b2 sube y 1b1 cambia poco."),
    # s201-fig-walsh-long (813 characters)
    # numbers: #0=90, #1=180, #2=104.5, #3=92.1
    "s201-fig-walsh-long": (
        "Esquema con energías cualitativas en unidades arbitrarias. El eje horizontal representa "
        "el ángulo H–A–H en grados, desde #0, a la izquierda, hasta #1, la molécula lineal, a la "
        "derecha; el eje vertical representa la energía orbital, que aumenta hacia arriba, sin "
        "números. Cuatro curvas llevan los nombres de los orbitales del agua en el extremo de "
        "la molécula doblada. En el extremo lineal, las dos superiores, 1b1 y 3a1, coinciden en "
        "una misma energía: son los dos orbitales p no enlazantes del átomo A. Hacia ángulos "
        "menores, 3a1 (continua) baja de forma pronunciada; 1b1 (de trazo y punto) baja solo un poco y "
        "sigue siendo la más alta; 1b2 (discontinua), el orbital p de A a lo largo del eje, "
        "enlazado a ambos átomos de hidrógeno, sube; y 2a1 (punteada), la más baja, baja "
        "ligeramente. Unas líneas verticales discontinuas marcan los ángulos medidos del agua, "
        "#2 grados, y del sulfuro de hidrógeno, #3 grados; en ambos, las curvas mantienen de "
        "arriba abajo el orden 1b1, 3a1, 1b2, 2a1."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
# Spanish number forms of the script's value macros, for labels: \ESwalshBoneL (-0.230), \ESwalshBoneR (0.000), \ESwalshAthreeL (-1.150), \ESwalshAthreeR (0.000), \ESwalshBtwoL (-1.840), \ESwalshBtwoR (-2.530), \ESwalshAtwoL (-4.370), \ESwalshAtwoR (-3.910), \ESwalshXw (0.804), \ESwalshXs (0.117), \ESwalshXmax (5.000), \ESwalshYtop (0.632), \ESwalshYbot (-5.180), \ESwalshTa (0.000), \ESwalshTb (1.667), \ESwalshTc (3.333), \ESwalshTd (5.000)
TIKZ = {
    "ch20_01_walsh": [
        ("{(linear)}", "{(lineal)}"),
        ("{H–A–H angle, $\\theta$/°}", "{Ángulo H–A–H, $\\theta$/°}"),
        ("{Orbital energy}", "{Energía orbital}"),
        ("{two A p,\\\\nonbonding}", "{dos p de A,\\\\no enlazantes}"),
        ("{A p along\\\\the axis + H}", "{p de A a lo\\\\largo del eje + H}"),
        ("{A s + H}", "{s de A + H}"),
        # no English words (stay unless you add them):
        #   "{\\walshTa/90,\\walshTb/120,\\walshTc/150,\\walshTd/180}", "{\\t}", "{H$_2$S}",
        #   "{H$_2$O}", "{A s + H}"
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

# Other files the script writes (not translated): figures\src\ch20_01_values.tex
