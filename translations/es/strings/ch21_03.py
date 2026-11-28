"""Spanish strings for Section 21.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch21/ch21_03.py. Spanish filled by the Chapter 21 translator (es_tr21, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch21_03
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
    # s213-w-N-w (5 characters)
    "s213-w-N-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-w-nvib-w (5 characters)
    "s213-w-nvib-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-w-nfreq-w (5 characters)
    "s213-w-nfreq-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-so2-N-w (5 characters)
    "s213-so2-N-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-so2-nvib-w (5 characters)
    "s213-so2-nvib-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-so2-nfreq-w (5 characters)
    "s213-so2-nfreq-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-so2x-N-w (5 characters)
    "s213-so2x-N-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-so2x-nvib-w (5 characters)
    "s213-so2x-nvib-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-so2x-nfreq-w (5 characters)
    "s213-so2x-nfreq-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-f-N-w (4 characters)
    "s213-f-N-w": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s213-f-nvib-w (3 characters)
    "s213-f-nvib-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s213-f-nfreq-w (3 characters)
    "s213-f-nfreq-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s213-nh3-N-w (4 characters)
    "s213-nh3-N-w": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s213-nh3-nvib-w (3 characters)
    "s213-nh3-nvib-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s213-nh3-nfreq-w (4 characters)
    "s213-nh3-nfreq-w": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s213-ch4-N-w (4 characters)
    "s213-ch4-N-w": "cinco",  # auto from "five": checked: numerals 2 to 9 take no gender
    # s213-ch4-nvib-w (4 characters)
    "s213-ch4-nvib-w": "nueve",  # auto from "nine": checked: numerals 2 to 9 take no gender
    # s213-ch4-nfreq-w (4 characters)
    "s213-ch4-nfreq-w": "cuatro",  # auto from "four": checked: numerals 2 to 9 take no gender
    # s213-chcl3-N-w (4 characters)
    "s213-chcl3-N-w": "cinco",  # auto from "five": checked: numerals 2 to 9 take no gender
    # s213-chcl3-nvib-w (4 characters)
    "s213-chcl3-nvib-w": "nueve",  # auto from "nine": checked: numerals 2 to 9 take no gender
    # s213-chcl3-nfreq-w (3 characters)
    "s213-chcl3-nfreq-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s213-ch2cl2-N-w (4 characters)
    "s213-ch2cl2-N-w": "cinco",  # auto from "five": checked: numerals 2 to 9 take no gender
    # s213-ch2cl2-nvib-w (4 characters)
    "s213-ch2cl2-nvib-w": "nueve",  # auto from "nine": checked: numerals 2 to 9 take no gender
    # s213-ch2cl2-nfreq-w (4 characters)
    "s213-ch2cl2-nfreq-w": "nueve",  # auto from "nine": checked: numerals 2 to 9 take no gender
    # s213-n-a1-w (5 characters)
    "s213-n-a1-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-n-b2-w (3 characters)
    "s213-n-b2-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s213-n-b1-w (3 characters)
    "s213-n-b1-w": "uno",  # "uno de especie b1" (un orbital, masculine)
    # s213-n-val-w (3 characters)
    "s213-n-val-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s213-ch4-nir-w (3 characters)
    "s213-ch4-nir-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s213-ch4-ninact-w (5 characters)
    "s213-ch4-ninact-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-f-nband-w (3 characters)
    "s213-f-nband-w": "seis",  # auto from "six": checked: numerals 2 to 9 take no gender
    # s213-f-oop-trrot-w (5 characters)
    "s213-f-oop-trrot-w": "Tres",  # auto from "Three": checked: numerals 2 to 9 take no gender
    # s213-f-oop-vib-w (3 characters)
    "s213-f-oop-vib-w": "una",  # "una vibración" (feminine)
    # s213-w-3N-w (4 characters)
    "s213-w-3N-w": "nueve",  # auto from "nine": checked: numerals 2 to 9 take no gender
    # s213-w-na1vib-w (3 characters)
    "s213-w-na1vib-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s213-ch4-nt2-w (3 characters)
    "s213-ch4-nt2-w": "dos",  # auto from "two": checked: numerals 2 to 9 take no gender
    # s213-ch4-nspec-w (5 characters)
    "s213-ch4-nspec-w": "tres",  # auto from "three": checked: numerals 2 to 9 take no gender
    # s213-ch2cl2-na2-w (3 characters)
    "s213-ch2cl2-na2-w": "uno",  # not used in the text
    # s213-exc2-dir (4 characters)
    # none
    "s213-exc2-dir": "ninguna",  # (dirección); not used in the text
    # s213-exc4-dir (4 characters)
    # none
    "s213-exc4-dir": "ninguna",  # (dirección); not used in the text
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch21_03_salc": [
        ("{Species}", "{Especie}"),
        ("{Hydrogen 1s\\\\combination}", "{Combinación de\\\\los 1s de H}"),
        ("{Oxygen orbitals of\\\\the same species}", "{Orbitales del O de\\\\la misma especie}"),
        ("{none of\\\\this species}", "{ninguna de\\\\esta especie}"),
        ("{2p$_x$, no partner:\\\\stays on O as\\\\the lone pair $1\\mathrm{b}_1$}",
         "{2p$_x$, sin compañero:\\\\queda en el O como\\\\el par solitario $1\\mathrm{b}_1$}"),
        ("{Molecule in the $yz$ plane; $x$ toward the reader.\\\\Filled lobes $+$, open lobes $-$.}",
         "{Molécula en el plano $yz$; $x$ hacia el lector.\\\\Lóbulos rellenos $+$, lóbulos vacíos $-$.}"),
        # no English words (stay unless you add them):
        #   "{O}", "{\\small$\\mathrm{a}_1$}", "{2s}", "{2p$_z$}", "{\\small$\\mathrm{b}_2$}",
        #   "{2p$_y$}", "{\\small$\\mathrm{b}_1$}"
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

