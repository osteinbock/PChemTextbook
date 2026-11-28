"""Spanish strings for Section 27.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch27/ch27_01.py; filled by the translator of Chapter 27 (es_tr27, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch27_01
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
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch27_01_pass": [
        ("{Reaction coordinate}", "{Coordenada de reacción}"),
        ("{Potential energy}", "{Energía potencial}"),
        ("{lowest level\\\\of A + B}", "{nivel más bajo\\\\de A + B}"),
        ("{levels of the complex's\\\\vibrations across the pass}",
         "{niveles de las vibraciones\\\\transversales del complejo}"),
        ("{motion\\\\over the pass}", "{movimiento sobre\\\\el punto de silla}"),
        ("{products}", "{productos}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
