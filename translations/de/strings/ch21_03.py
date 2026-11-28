"""German strings for Section 21.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch21/ch21_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch21_03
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
    # s213-w-N-w (5 characters)
    "s213-w-N-w": "drei",  # auto from "three": check the grammar in context
    # s213-w-nvib-w (5 characters)
    "s213-w-nvib-w": "drei",  # auto from "three": check the grammar in context
    # s213-w-nfreq-w (5 characters)
    "s213-w-nfreq-w": "drei",  # auto from "three": check the grammar in context
    # s213-so2-N-w (5 characters)
    "s213-so2-N-w": "drei",  # auto from "three": check the grammar in context
    # s213-so2-nvib-w (5 characters)
    "s213-so2-nvib-w": "drei",  # auto from "three": check the grammar in context
    # s213-so2-nfreq-w (5 characters)
    "s213-so2-nfreq-w": "drei",  # auto from "three": check the grammar in context
    # s213-so2x-N-w (5 characters)
    "s213-so2x-N-w": "drei",  # auto from "three": check the grammar in context
    # s213-so2x-nvib-w (5 characters)
    "s213-so2x-nvib-w": "drei",  # auto from "three": check the grammar in context
    # s213-so2x-nfreq-w (5 characters)
    "s213-so2x-nfreq-w": "drei",  # auto from "three": check the grammar in context
    # s213-f-N-w (4 characters)
    "s213-f-N-w": "vier",  # auto from "four": check the grammar in context
    # s213-f-nvib-w (3 characters)
    "s213-f-nvib-w": "sechs",  # auto from "six": check the grammar in context
    # s213-f-nfreq-w (3 characters)
    "s213-f-nfreq-w": "sechs",  # auto from "six": check the grammar in context
    # s213-nh3-N-w (4 characters)
    "s213-nh3-N-w": "vier",  # auto from "four": check the grammar in context
    # s213-nh3-nvib-w (3 characters)
    "s213-nh3-nvib-w": "sechs",  # auto from "six": check the grammar in context
    # s213-nh3-nfreq-w (4 characters)
    "s213-nh3-nfreq-w": "vier",  # auto from "four": check the grammar in context
    # s213-ch4-N-w (4 characters)
    "s213-ch4-N-w": "fünf",  # auto from "five": check the grammar in context
    # s213-ch4-nvib-w (4 characters)
    "s213-ch4-nvib-w": "neun",  # auto from "nine": check the grammar in context
    # s213-ch4-nfreq-w (4 characters)
    "s213-ch4-nfreq-w": "vier",  # auto from "four": check the grammar in context
    # s213-chcl3-N-w (4 characters)
    "s213-chcl3-N-w": "fünf",  # auto from "five": check the grammar in context
    # s213-chcl3-nvib-w (4 characters)
    "s213-chcl3-nvib-w": "neun",  # auto from "nine": check the grammar in context
    # s213-chcl3-nfreq-w (3 characters)
    "s213-chcl3-nfreq-w": "sechs",  # auto from "six": check the grammar in context
    # s213-ch2cl2-N-w (4 characters)
    "s213-ch2cl2-N-w": "fünf",  # auto from "five": check the grammar in context
    # s213-ch2cl2-nvib-w (4 characters)
    "s213-ch2cl2-nvib-w": "neun",  # auto from "nine": check the grammar in context
    # s213-ch2cl2-nfreq-w (4 characters)
    "s213-ch2cl2-nfreq-w": "neun",  # auto from "nine": check the grammar in context
    # s213-n-a1-w (5 characters)
    "s213-n-a1-w": "drei",  # auto from "three": check the grammar in context
    # s213-n-b2-w (3 characters)
    "s213-n-b2-w": "zwei",  # auto from "two": check the grammar in context
    # s213-n-b1-w (3 characters)
    "s213-n-b1-w": "eines",  # "und eines vom Symmetrietyp b1" (das Orbital)
    # s213-n-val-w (3 characters)
    "s213-n-val-w": "sechs",  # auto from "six": check the grammar in context
    # s213-ch4-nir-w (3 characters)
    "s213-ch4-nir-w": "zwei",  # auto from "two": check the grammar in context
    # s213-ch4-ninact-w (5 characters)
    "s213-ch4-ninact-w": "drei",  # auto from "three": check the grammar in context
    # s213-f-nband-w (3 characters)
    "s213-f-nband-w": "sechs",  # auto from "six": check the grammar in context
    # s213-f-oop-trrot-w (5 characters)
    "s213-f-oop-trrot-w": "Drei",  # auto from "Three": check the grammar in context
    # s213-f-oop-vib-w (3 characters)
    "s213-f-oop-vib-w": "eine",  # "womit eine Schwingung ... bleibt"
    # s213-w-3N-w (4 characters)
    "s213-w-3N-w": "neun",  # auto from "nine": check the grammar in context
    # s213-w-na1vib-w (3 characters)
    "s213-w-na1vib-w": "zwei",  # auto from "two": check the grammar in context
    # s213-ch4-nt2-w (3 characters)
    "s213-ch4-nt2-w": "zwei",  # auto from "two": check the grammar in context
    # s213-ch4-nspec-w (5 characters)
    "s213-ch4-nspec-w": "drei",  # auto from "three": check the grammar in context
    # s213-ch2cl2-na2-w (3 characters)
    "s213-ch2cl2-na2-w": "eins",  # auto from "one": check the grammar in context
    # s213-exc2-dir (4 characters)
    # none
    "s213-exc2-dir": "keine",
    # s213-exc4-dir (4 characters)
    # none
    "s213-exc4-dir": "keine",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch21_03_salc": [
        ("{Species}", "{Typ}"),   # "Symmetrietyp" touches the next heading
        ("{Hydrogen 1s\\\\combination}", "{Kombination der\\\\H-1s-Orbitale}"),
        ("{Oxygen orbitals of\\\\the same species}", "{Sauerstofforbitale des\\\\gleichen Symmetrietyps}"),
        ("{none of\\\\this species}", "{keine dieses\\\\Symmetrietyps}"),
        ("{2p$_x$, no partner:\\\\stays on O as\\\\the lone pair $1\\mathrm{b}_1$}",
         "{2p$_x$, kein Partner:\\\\bleibt am O als freies\\\\Elektronenpaar $1\\mathrm{b}_1$}"),
        ("{Molecule in the $yz$ plane; $x$ toward the reader.\\\\Filled lobes $+$, open lobes $-$.}",
         "{Molekül in der $yz$-Ebene; $x$ zum Leser hin.\\\\Gefüllte Keulen $+$, offene Keulen $-$.}"),
        # no English words (stay unless you add them):
        #   "{O}", "{\\small$\\mathrm{a}_1$}", "{2s}", "{2p$_z$}", "{\\small$\\mathrm{b}_2$}",
        #   "{2p$_y$}", "{\\small$\\mathrm{b}_1$}"
    ],
}
TIKZ_KEEP = ["in"]   # German "in der yz-Ebene"

