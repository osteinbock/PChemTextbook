"""German strings for Section 9.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch09/ch09_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch09_01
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
    "ch09_01_daniell": [
        ("{salt bridge}", "{Salzbrücke}"),
        ("{high-resistance voltmeter}", "{hochohmiges Voltmeter}"),
        ("{electrons}", "{Elektronen}", 2),
        ("{anions}", "{Anionen}"),
        ("{cations}", "{Kationen}"),
        ("{zinc in $\\mathrm{ZnSO_4(aq)}$\\\\[1pt]\n    \\textbf{anode}, negative terminal\\\\[1pt] oxidation:\\\\[1pt]\n    $\\mathrm{Zn}\\rightarrow\\mathrm{Zn^{2+}}+2\\,\\mathrm{e^-}$}",
         "{Zink in $\\mathrm{ZnSO_4(aq)}$\\\\[1pt]\n    \\textbf{Anode}, Minuspol\\\\[1pt] Oxidation:\\\\[1pt]\n    $\\mathrm{Zn}\\rightarrow\\mathrm{Zn^{2+}}+2\\,\\mathrm{e^-}$}"),
        ("{copper in $\\mathrm{CuSO_4(aq)}$\\\\[1pt]\n    \\textbf{cathode}, positive terminal\\\\[1pt] reduction:\\\\[1pt]\n    $\\mathrm{Cu^{2+}}+2\\,\\mathrm{e^-}\\rightarrow\\mathrm{Cu}$}",
         "{Kupfer in $\\mathrm{CuSO_4(aq)}$\\\\[1pt]\n    \\textbf{Kathode}, Pluspol\\\\[1pt] Reduktion:\\\\[1pt]\n    $\\mathrm{Cu^{2+}}+2\\,\\mathrm{e^-}\\rightarrow\\mathrm{Cu}$}"),
        # no English words (stay unless you add them):
        #   "{Zn}", "{Cu}", "{V}"
    ],
}
TIKZ_KEEP = ["in"]   # English words that are also correct German in a TikZ label

