"""Spanish strings for Section 21.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch21/ch21_02.py. Spanish filled by the Chapter 21 translator (es_tr21, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch21_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s212-c2v-h-word (4 characters)
    "s212-c2v-h-word": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s212-c3v-h-word (3 characters)
    "s212-c3v-h-word": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s212-c3v-n-sv-word (5 characters)
    "s212-c3v-n-sv-word": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s212-c2v-nclass-word (4 characters)
    "s212-c2v-nclass-word": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s212-fig-alt (129 characters)
    # numbers: #0=1, #1=−1
    # Water's three oxygen 2p orbitals and a grid of +#0 and #1: each operation of the molecule
    # keeps each orbital or reverses its sign.
    "s212-fig-alt": (
        "Los tres orbitales 2p del oxígeno del agua y una cuadrícula de +#0 y #1: cada "
        "operación de la molécula conserva cada orbital o invierte su signo."),
    # s212-fig-long (770 characters)
    # numbers: #0=1, #1=−1
    # Schematic. The page is the molecular plane, yz, with oxygen above the two hydrogen atoms
    # and z up along the dotted twofold axis; x points out of the page, drawn slanting down to
    # the left. Rows show px, py, and pz, each with a shaded positive lobe marked + and an
    # unshaded negative lobe marked −; the positive lobes point toward the viewer, to the right,
    # and up. Columns give E, C2, σv(xz), and σv′(yz). E moves nothing. C2, the half turn about
    # z, carries the right lobe of py to the left and the front lobe of px to the back, so both
    # reverse sign, while pz, on the axis, keeps its sign. The plane σv(xz), perpendicular to
    # the page, swaps the two lobes of py only. The molecular plane σv′(yz) swaps the front and
    # back lobes of px only. Every cell is accordingly +#0 or #1.
    "s212-fig-long": (
        "Esquema. La página es el plano molecular, yz, con el oxígeno por encima de los dos "
        "átomos de hidrógeno y z hacia arriba a lo largo del eje de orden dos punteado; x sale "
        "de la página y se dibuja inclinado hacia abajo y hacia la izquierda. Las filas "
        "muestran px, py y pz, cada uno con un lóbulo positivo sombreado, marcado con +, y un "
        "lóbulo negativo sin sombrear, marcado con −; los lóbulos positivos apuntan hacia el "
        "observador, hacia la derecha y hacia arriba. Las columnas corresponden a E, C2, "
        "σv(xz) y σv′(yz). E no mueve nada. C2, la media vuelta alrededor de z, lleva el "
        "lóbulo derecho de py a la izquierda y el lóbulo delantero de px hacia atrás, de modo "
        "que ambos invierten su signo, mientras que pz, sobre el eje, conserva su signo. El "
        "plano σv(xz), perpendicular a la página, intercambia solo los dos lóbulos de py. El "
        "plano molecular σv′(yz) intercambia solo los lóbulos delantero y trasero de px. Por "
        "lo tanto, cada casilla vale +#0 o #1."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
# Spanish number forms of the script's value macros, for labels: \ESwHx (0.490), \ESwHy (-0.380)
TIKZ = {
    "ch21_02_porbitals": [
        ("{2.9/E,4.3/Ctwo,5.7/Sxz,7.1/Syz}", "{2.9/E,4.3/Ctwo,5.7/Sxz,7.1/Syz}"),  # code keys, not labels
        # no English words (stay unless you add them):
        #   "{\\op}",
        #   "{-1.0/Px/$\\mathrm{p}_x$,-2.55/Py/$\\mathrm{p}_y$,-4.1/Pz/$\\mathrm{p}_z$}",
        #   "{\\name}"
    ],
}
TIKZ_KEEP = ["Ctwo", "Sxz", "Syz"]   # node keys of the foreach list (code), not labels

# Other files the script writes (not translated): figures\src\ch21_02_values.tex
