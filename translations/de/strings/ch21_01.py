"""German strings for Section 21.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch21/ch21_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch21_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s211-h-c2v-w (4 characters)
    "s211-h-c2v-w": "vier",  # auto from "four": check the grammar in context
    # s211-h2o-planes-w (3 characters)
    "s211-h2o-planes-w": "zwei",  # auto from "two": check the grammar in context
    # s211-nh3-planes-w (5 characters)
    "s211-nh3-planes-w": "drei",  # auto from "three": check the grammar in context
    # s211-h-c3v-w (3 characters)
    "s211-h-c3v-w": "sechs",  # auto from "six": check the grammar in context
    # s211-ch4-c3axes-w (4 characters)
    "s211-ch4-c3axes-w": "vier",  # auto from "four": check the grammar in context
    # s211-ch4-s4axes-w (5 characters)
    "s211-ch4-s4axes-w": "drei",  # auto from "three": check the grammar in context
    # s211-ch4-planes-w (3 characters)
    "s211-ch4-planes-w": "sechs",  # auto from "six": check the grammar in context
    # s211-td-c3-w (5 characters)
    "s211-td-c3-w": "acht",  # auto from "eight": check the grammar in context
    # s211-td-c2-w (5 characters)
    "s211-td-c2-w": "drei",  # auto from "three": check the grammar in context
    # s211-td-s4-w (3 characters)
    "s211-td-s4-w": "sechs",  # auto from "six": check the grammar in context
    # s211-td-sd-w (3 characters)
    "s211-td-sd-w": "sechs",  # auto from "six": check the grammar in context
    # s211-bz-perpc2-w (3 characters)
    "s211-bz-perpc2-w": "sechs",  # auto from "six": check the grammar in context
    # s211-bz-vplanes-w (3 characters)
    "s211-bz-vplanes-w": "sechs",  # auto from "six": check the grammar in context
    # s211-c60-c5-w (3 characters)
    "s211-c60-c5-w": "sechs",  # auto from "six": check the grammar in context
    # s211-ih-td-ratio (4 characters)
    "s211-ih-td-ratio": "fünf",  # auto from "five": check the grammar in context
    # s211-bf3-c2-w (5 characters)
    "s211-bf3-c2-w": "drei",  # auto from "three": check the grammar in context
    # s211-al-c2-w (5 characters)
    "s211-al-c2-w": "drei",  # auto from "three": check the grammar in context
    # s211-al-perp-w (3 characters)
    "s211-al-perp-w": "zwei",  # auto from "two": check the grammar in context
    # s211-al-sd-w (3 characters)
    "s211-al-sd-w": "zwei",  # auto from "two": check the grammar in context
    # s211-h-d2d-w (5 characters)
    "s211-h-d2d-w": "acht",  # auto from "eight": check the grammar in context
    # s211-h-c2h-w (4 characters)
    "s211-h-c2h-w": "vier",  # auto from "four": check the grammar in context
    # s211-h-c2-w (3 characters)
    "s211-h-c2-w": "zwei",  # auto from "two": check the grammar in context
    # s211-cis-planes-w (3 characters)
    "s211-cis-planes-w": "zwei",  # auto from "two": check the grammar in context
    # s211-p1-sf6-c4-w (5 characters)
    "s211-p1-sf6-c4-w": "drei",  # auto from "three": check the grammar in context
    # s211-p1-pcl5-c2-w (5 characters)
    "s211-p1-pcl5-c2-w": "drei",  # auto from "three": check the grammar in context
    # s211-p1-xef4-c2-w (4 characters)
    "s211-p1-xef4-c2-w": "vier",  # auto from "four": check the grammar in context
    # s211-p2-c2-w (5 characters)
    "s211-p2-c2-w": "drei",  # auto from "three": check the grammar in context
    # s211-p2-sd-w (5 characters)
    "s211-p2-sd-w": "drei",  # auto from "three": check the grammar in context
    # s211-p2-sv-w (5 characters)
    "s211-p2-sv-w": "drei",  # auto from "three": check the grammar in context
    # s211-p6-h-para-w (5 characters)
    "s211-p6-h-para-w": "acht",  # auto from "eight": check the grammar in context
    # s211-c2-h-w (3 characters)
    "s211-c2-h-w": "sechs",  # auto from "six": check the grammar in context
    # s211-c2-c2-w (5 characters)
    "s211-c2-c2-w": "drei",  # auto from "three": check the grammar in context
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
# German number forms of the script's value macros, for labels: \DEwHy (1.098), \DEwHz (-0.851), \DEaHr (1.359)
TIKZ = {
    "ch21_01_chart": [
        ("{Is the molecule linear?}", "{Ist das Molekül linear?}"),
        ("{Is there a center of inversion $i$?}", "{Gibt es ein Inversionszentrum $i$?}", 2),
        ("{yes}", "{ja}", 14),
        ("{no}", "{nein}", 14),
        ("{Are there two or more $C_n$ axes with $n\\geq3$?}",
         "{Gibt es zwei oder mehr $C_n$-Achsen mit $n\\geq3$?}"),
        ("{Is there a $C_5$ axis?}", "{Gibt es eine $C_5$-Achse?}"),
        ("{Is there a $C_4$ axis?}", "{Gibt es eine $C_4$-Achse?}"),
        ("{Is there any $C_n$ axis with $n\\geq2$?}", "{Gibt es überhaupt eine $C_n$-Achse mit $n\\geq2$?}"),
        ("{Is there a mirror plane $\\sigma$?}", "{Gibt es eine Spiegelebene $\\sigma$?}"),
        ("{Take the principal axis $C_n$. Are there $n$ $C_2$ axes perpendicular to it?}",
         "{Zur Hauptachse $C_n$: Gibt es $n$ $C_2$-Achsen senkrecht dazu?}"),
        ("{Is there a $\\sigma_\\mathrm{h}$?}", "{Gibt es eine Ebene $\\sigma_\\mathrm{h}$?}", 2),
        ("{Are there $n$ planes $\\sigma_\\mathrm{d}$?}", "{Gibt es $n$ Ebenen $\\sigma_\\mathrm{d}$?}"),
        ("{Are there $n$ planes $\\sigma_\\mathrm{v}$?}", "{Gibt es $n$ Ebenen $\\sigma_\\mathrm{v}$?}"),
        ("{Is there an $S_{2n}$ axis along $C_n$?}", "{Gibt es eine $S_{2n}$-Achse entlang $C_n$?}"),
    ],
    "ch21_01_elements": [
        ("{$C_2$ axis ($z$)}", "{$C_2$-Achse ($z$)}"),
        ("{$\\sigma_\\mathrm{v}'(yz)$,\\\\the molecular\\\\plane}",
         "{$\\sigma_\\mathrm{v}'(yz)$,\\\\die\\\\Molekülebene}"),
        ("{$C_3$ axis ($z$) through N,\\\\toward the viewer}",
         "{$C_3$-Achse ($z$) durch N,\\\\zum Betrachter hin}"),
        # no English words (stay unless you add them):
        #   "{O}", "{H}", "{(a)}", "{N}", "{(b)}"
    ],
}
TIKZ_KEEP = ["linear"]   # English words that are also correct German in a TikZ label

# Other files the script writes (not translated): figures\src\ch21_01_values.tex
