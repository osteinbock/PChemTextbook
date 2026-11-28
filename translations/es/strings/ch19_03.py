"""Spanish strings for Section 19.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch19/ch19_03.py; filled by the translator of Chapter 19 (es_tr19, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch19_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch19_03_pes.pdf, ch19_03_pes.svg
    "Ionization energy, $I$/eV": "Energía de ionización, $I$/eV",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "3σ$_\\mathrm{g}$", "1π$_\\mathrm{u}$", "2σ$_\\mathrm{u}$", "1π$_\\mathrm{g}$", "N$_2$",
#   "O$_2$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch19_03_pes.csv
    "Molecule": "Molécula",
    "Orbital that lost the electron": "Orbital que perdió el electrón",
    "Energy to reach the ion state/eV": "Energía para alcanzar el estado del ion/eV",
    # ch19_03_pes.csv (body)
    "#0πu (lower of two states)": "#0πu (el más bajo de dos estados)",
    "#0πu (upper of two states)": "#0πu (el más alto de dos estados)",
    "#0σg (lower of two states)": "#0σg (el más bajo de dos estados)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s193-bo-ne2 (4 characters)
    "s193-bo-ne2": "cero",  # auto from "zero": check the grammar in context
    # s193-unp-o2m-w (3 characters)
    "s193-unp-o2m-w": "un",  # "un electrón queda desapareado"
    # s193-unp-c2-w (4 characters)
    "s193-unp-c2-w": "cero",  # auto from "zero": check the grammar in context
    # s193-unp-c2-unmixed-w (3 characters)
    "s193-unp-c2-unmixed-w": "dos",  # auto from "two": check the grammar in context
    # s193-fig-pes-alt (156 characters)
    # Level diagram of ionization energies: the easiest electron to remove from N₂ comes from a
    # σ orbital, and O₂ loses an antibonding π electron far more easily.
    "s193-fig-pes-alt": (
        "Energías de ionización: el electrón más fácil de extraer del nitrógeno es σ; el oxígeno "
        "cede con mucha más facilidad un electrón π antienlazante."),
    # s193-fig-pes-long (542 characters)
    # numbers: #0=11.5, #1=19.8, #2=15.581, #3=3, #4=16.70, #5=1, #6=18.75, #7=2, #8=12.070,
    # #9=1, #10=16.10, #11=17.05, #12=1, #13=18.17, #14=3, #15=3, #16=1, #17=3.511
    # Horizontal levels on a vertical axis of ionization energy from #0 eV at the top to #1 eV
    # at the bottom, so that the most tightly held electrons appear lowest. Left, N₂: three
    # levels, at #2 eV (electron removed from #3σg), #4 eV (from #5πu), and #6 eV (from #7σu).
    # Right, O₂: four levels, at #8 eV (from #9πg), two at #10 and #11 eV (both from #12πu), and
    # #13 eV (from #14σg). In N₂ a #15σg electron is easier to remove than a #16πu electron; in
    # O₂ it is harder. The first ionization energy of O₂ is #17 eV lower than that of N₂.
    "s193-fig-pes-long": (
        "Niveles horizontales sobre un eje vertical de energía de ionización que va de #0 eV, "
        "arriba, a #1 eV, abajo, de modo que los electrones más retenidos aparecen más abajo. A la "
        "izquierda, el nitrógeno molecular: tres niveles, a #2 eV (electrón extraído de #3σg), a "
        "#4 eV (de #5πu) y a #6 eV (de #7σu). A la derecha, el oxígeno molecular: cuatro niveles, "
        "a #8 eV (de #9πg), dos a #10 y #11 eV (ambos de #12πu) y uno a #13 eV (de #14σg). En el "
        "nitrógeno, un electrón #15σg es más fácil de extraer que uno #16πu; en el oxígeno, es más "
        "difícil. La primera energía de ionización del oxígeno es #17 eV menor que la del "
        "nitrógeno."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch19_03_mo": [
        ("{Energy (schematic)}", "{Energía (esquema)}"),
        # no English words (stay unless you add them):
        #   "{N}", "{N$_2$}", "{O}", "{O$_2$}"
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

