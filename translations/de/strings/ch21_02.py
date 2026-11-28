"""German strings for Section 21.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch21/ch21_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch21_02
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
    # s212-c2v-h-word (4 characters)
    "s212-c2v-h-word": "vier",  # auto from "four": check the grammar in context
    # s212-c3v-h-word (3 characters)
    "s212-c3v-h-word": "sechs",  # auto from "six": check the grammar in context
    # s212-c3v-n-sv-word (5 characters)
    "s212-c3v-n-sv-word": "drei",  # auto from "three": check the grammar in context
    # s212-c2v-nclass-word (4 characters)
    "s212-c2v-nclass-word": "vier",  # auto from "four": check the grammar in context
    # s212-fig-alt (129 characters)
    # numbers: #0=1, #1=−1
    # Water's three oxygen 2p orbitals and a grid of +#0 and #1: each operation of the molecule
    # keeps each orbital or reverses its sign.
    "s212-fig-alt": "Die drei 2p-Orbitale des Sauerstoffs im Wasser und ein Raster aus +#0 und #1: Jede Operation behält jedes Orbital bei oder kehrt sein Vorzeichen um.",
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
        "Schema. Die Papierebene ist die Molekülebene, yz, mit dem Sauerstoffatom über den beiden "
        "Wasserstoffatomen und z nach oben entlang der gepunkteten zweizähligen Achse; x zeigt aus der "
        "Papierebene heraus und ist schräg nach links unten gezeichnet. Die Zeilen zeigen px, py und pz, "
        "jedes mit einer schattierten positiven Keule, markiert mit +, und einer unschattierten negativen "
        "Keule, markiert mit −; die positiven Keulen zeigen zum Betrachter, nach rechts und nach oben. "
        "Die Spalten geben E, C2, σv(xz) und σv′(yz) an. E bewegt nichts. C2, die halbe Drehung um z, "
        "bringt die rechte Keule von py nach links und die vordere Keule von px nach hinten, sodass beide "
        "ihr Vorzeichen umkehren, während pz auf der Achse sein Vorzeichen behält. Die Ebene σv(xz), "
        "senkrecht zur Papierebene, vertauscht nur die beiden Keulen von py. Die Molekülebene σv′(yz) "
        "vertauscht nur die vordere und die hintere Keule von px. Jede Zelle enthält demnach +#0 oder #1."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
# German number forms of the script's value macros, for labels: \DEwHx (0.490), \DEwHy (-0.380)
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
