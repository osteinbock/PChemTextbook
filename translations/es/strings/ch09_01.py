"""Spanish strings for Section 9.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch09/ch09_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch09_01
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
    "ch09_01_daniell": [
        ("{salt bridge}", "{puente salino}"),
        ("{high-resistance voltmeter}", "{voltímetro de alta resistencia}"),
        ("{electrons}", "{electrones}", 2),
        ("{anions}", "{aniones}"),
        ("{cations}", "{cationes}"),
        ("{zinc in $\\mathrm{ZnSO_4(aq)}$\\\\[1pt]\n    \\textbf{anode}, negative terminal\\\\[1pt] oxidation:\\\\[1pt]\n    $\\mathrm{Zn}\\rightarrow\\mathrm{Zn^{2+}}+2\\,\\mathrm{e^-}$}",
         "{zinc en $\\mathrm{ZnSO_4(aq)}$\\\\[1pt]\n    \\textbf{ánodo}, polo negativo\\\\[1pt] oxidación:\\\\[1pt]\n    $\\mathrm{Zn}\\rightarrow\\mathrm{Zn^{2+}}+2\\,\\mathrm{e^-}$}"),
        ("{copper in $\\mathrm{CuSO_4(aq)}$\\\\[1pt]\n    \\textbf{cathode}, positive terminal\\\\[1pt] reduction:\\\\[1pt]\n    $\\mathrm{Cu^{2+}}+2\\,\\mathrm{e^-}\\rightarrow\\mathrm{Cu}$}",
         "{cobre en $\\mathrm{CuSO_4(aq)}$\\\\[1pt]\n    \\textbf{cátodo}, polo positivo\\\\[1pt] reducción:\\\\[1pt]\n    $\\mathrm{Cu^{2+}}+2\\,\\mathrm{e^-}\\rightarrow\\mathrm{Cu}$}"),
        # no English words (stay unless you add them):
        #   "{Zn}", "{Cu}", "{V}"
    ],
}
TIKZ_KEEP = ["zinc"]   # English words that are also correct Spanish in a TikZ label

