"""German strings for Section 27.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch27/ch27_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch27_01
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
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch27_01_pass": [
        ("{Reaction coordinate}", "{Reaktionskoordinate}"),
        ("{Potential energy}", "{Potentielle Energie}"),
        ("{lowest level\\\\of A + B}", "{tiefstes Niveau\\\\von A + B}"),
        ("{levels of the complex's\\\\vibrations across the pass}", "{Schwingungsniveaus des\\\\Komplexes quer zum Pass}"),
        ("{motion\\\\over the pass}", "{Bewegung\\\\über den Pass}"),
        ("{products}", "{Produkte}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

