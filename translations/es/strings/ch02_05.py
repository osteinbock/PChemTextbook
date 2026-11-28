"""Spanish strings for Section 2.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch02/ch02_05.py; filled by the translator of Chapter 2 (es_tr02, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch02_05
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
    # s25-co2-n2-times: "cinco veces lo que se enfría el nitrógeno" (no gender change)
    "s25-co2-n2-times": "cinco",
}

TIKZ = {
    "ch02_05_throttle": [
        ("{high pressure}", "{presión alta}"),
        ("{(a) before}", "{(a) antes}"),
        ("{insulation}", "{aislamiento}"),
        ("inner sep=1.5pt] {piston}", "inner sep=1.5pt] {pistón}", 2),
        ("{porous plug}", "{tapón poroso}"),
        ("{low pressure}", "{presión baja}"),
        ("{(b) after}", "{(b) después}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
