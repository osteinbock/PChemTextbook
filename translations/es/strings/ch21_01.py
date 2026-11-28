"""Spanish strings for Section 21.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch21/ch21_01.py. Spanish filled by the Chapter 21 translator (es_tr21, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch21_01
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
    # s211-h-c2v-w (4 characters)
    "s211-h-c2v-w": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s211-h2o-planes-w (3 characters)
    "s211-h2o-planes-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s211-nh3-planes-w (5 characters)
    "s211-nh3-planes-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-h-c3v-w (3 characters)
    "s211-h-c3v-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s211-ch4-c3axes-w (4 characters)
    "s211-ch4-c3axes-w": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s211-ch4-s4axes-w (5 characters)
    "s211-ch4-s4axes-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-ch4-planes-w (3 characters)
    "s211-ch4-planes-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s211-td-c3-w (5 characters)
    "s211-td-c3-w": "ocho",  # auto from "eight": checked: numerals 2 to 9 take no gender
    # s211-td-c2-w (5 characters)
    "s211-td-c2-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-td-s4-w (3 characters)
    "s211-td-s4-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s211-td-sd-w (3 characters)
    "s211-td-sd-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s211-bz-perpc2-w (3 characters)
    "s211-bz-perpc2-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s211-bz-vplanes-w (3 characters)
    "s211-bz-vplanes-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s211-c60-c5-w (3 characters)
    "s211-c60-c5-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s211-ih-td-ratio (4 characters)
    "s211-ih-td-ratio": "cinco",  # auto from "five": checked: numerals 2 to 9 take no gender
    # s211-bf3-c2-w (5 characters)
    "s211-bf3-c2-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-al-c2-w (5 characters)
    "s211-al-c2-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-al-perp-w (3 characters)
    "s211-al-perp-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s211-al-sd-w (3 characters)
    "s211-al-sd-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s211-h-d2d-w (5 characters)
    "s211-h-d2d-w": "ocho",  # auto from "eight": checked: numerals 2 to 9 take no gender
    # s211-h-c2h-w (4 characters)
    "s211-h-c2h-w": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s211-h-c2-w (3 characters)
    "s211-h-c2-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s211-cis-planes-w (3 characters)
    "s211-cis-planes-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s211-p1-sf6-c4-w (5 characters)
    "s211-p1-sf6-c4-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-p1-pcl5-c2-w (5 characters)
    "s211-p1-pcl5-c2-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-p1-xef4-c2-w (4 characters)
    "s211-p1-xef4-c2-w": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s211-p2-c2-w (5 characters)
    "s211-p2-c2-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-p2-sd-w (5 characters)
    "s211-p2-sd-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-p2-sv-w (5 characters)
    "s211-p2-sv-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s211-p6-h-para-w (5 characters)
    "s211-p6-h-para-w": "ocho",  # auto from "eight": checked: numerals 2 to 9 take no gender
    # s211-c2-h-w (3 characters)
    "s211-c2-h-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s211-c2-c2-w (5 characters)
    "s211-c2-c2-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
# Spanish number forms of the script's value macros, for labels: \ESwHy (1.098), \ESwHz (-0.851), \ESaHr (1.359)
TIKZ = {
    "ch21_01_chart": [
        ("{Is the molecule linear?}", "{¿Es lineal la molécula?}"),
        ("{Is there a center of inversion $i$?}", "{¿Hay un centro de inversión $i$?}", 2),
        ("{yes}", "{sí}", 14),
        ("{no}", "{no}", 14),
        ("{Are there two or more $C_n$ axes with $n\\geq3$?}", "{¿Hay dos o más ejes $C_n$ con $n\\geq3$?}"),
        ("{Is there a $C_5$ axis?}", "{¿Hay un eje $C_5$?}"),
        ("{Is there a $C_4$ axis?}", "{¿Hay un eje $C_4$?}"),
        ("{Is there any $C_n$ axis with $n\\geq2$?}", "{¿Hay algún eje $C_n$ con $n\\geq2$?}"),
        ("{Is there a mirror plane $\\sigma$?}", "{¿Hay un plano de simetría $\\sigma$?}"),
        ("{Take the principal axis $C_n$. Are there $n$ $C_2$ axes perpendicular to it?}",
         "{Se toma el eje principal $C_n$. ¿Hay $n$ ejes $C_2$ perpendiculares a él?}"),
        ("{Is there a $\\sigma_\\mathrm{h}$?}", "{¿Hay un $\\sigma_\\mathrm{h}$?}", 2),
        ("{Are there $n$ planes $\\sigma_\\mathrm{d}$?}", "{¿Hay $n$ planos $\\sigma_\\mathrm{d}$?}"),
        ("{Are there $n$ planes $\\sigma_\\mathrm{v}$?}", "{¿Hay $n$ planos $\\sigma_\\mathrm{v}$?}"),
        ("{Is there an $S_{2n}$ axis along $C_n$?}", "{¿Hay un eje $S_{2n}$ a lo largo de $C_n$?}"),
    ],
    "ch21_01_elements": [
        ("{$C_2$ axis ($z$)}", "{eje $C_2$ ($z$)}"),
        ("{$\\sigma_\\mathrm{v}'(yz)$,\\\\the molecular\\\\plane}", "{$\\sigma_\\mathrm{v}'(yz)$,\\\\el plano\\\\molecular}"),
        ("{$C_3$ axis ($z$) through N,\\\\toward the viewer}", "{eje $C_3$ ($z$) por N,\\\\hacia el observador}"),
        # no English words (stay unless you add them):
        #   "{O}", "{H}", "{(a)}", "{N}", "{(b)}"
    ],
}
TIKZ_KEEP = ["no", "principal"]   # the same words in Spanish ("no" in the flow chart; "eje principal")

# Other files the script writes (not translated): figures\src\ch21_01_values.tex
