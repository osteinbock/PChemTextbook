"""Spanish strings for Section 0.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch00/ch00_01.py. Filled by the translator of Chapter 0, 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch00_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch00_01_energies.pdf, ch00_01_energies.svg
    #   as received: "$RT$ at 298.15 K"
    "$RT$ at #0 K": "$RT$ a #0 K",
    "Hydrogen bond, water dimer": "Enlace de hidrógeno, dímero de agua",
    #   as received: "Red light, 700 nm"
    "Red light, #0 nm": "Luz roja, #0 nm",
    #   as received: "Violet light, 380 nm"
    "Violet light, #0 nm": "Luz violeta, #0 nm",
    "H–H bond": "Enlace H–H",
    "O–H bond, water (mean)": "Enlace O–H, agua (valor medio)",
    "Combustion of methane": "Combustión del metano",
    "Energy per mole, $E$/(kJ mol$^{-1}$)": "Energía por mol, $E$/(kJ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "5.32 $RT$", "69.0 $RT$", "127 $RT$", "176 $RT$", "187 $RT$", "359 $RT$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch00_01_energies.csv
    "Process": "Proceso",
    "Energy per mole/(kJ mol-1)": "Energía por mol/(kJ mol-1)",
    "Multiple of RT at #0 K": "Múltiplo de RT a #0 K",
    # ch00_01_energies.csv (body)
    "hydrogen bond of the water dimer (D0)": "enlace de hidrógeno del dímero de agua (D0)",
    "a mole of photons of red light, #0 nm": "un mol de fotones de luz roja, #0 nm",
    "a mole of photons of violet light, #0 nm": "un mol de fotones de luz violeta, #0 nm",
    "H-H bond enthalpy of H2": "entalpía del enlace H-H del H2",
    "mean O-H bond enthalpy of H2O": "entalpía media del enlace O-H del H2O",
    "enthalpy of combustion of methane (magnitude)": "entalpía de combustión del metano (valor absoluto)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s01-pfx-step-word (5 characters)
    "s01-pfx-step-word": "tres",  # "en pasos de tres"; "tres posiciones"
    # s01-cc-exp-word (3 characters)
    "s01-cc-exp-word": "diez",  # auto from "ten": check the grammar in context
    # s01-cc-shift-word (3 characters)
    "s01-cc-shift-word": "dos",  # auto from "two": check the grammar in context
    # s01-qe-shift-word (5 characters)
    "s01-qe-shift-word": "tres",  # auto from "three": check the grammar in context
    # s01-fig-alt (142 characters)
    # Energies per mole on a logarithmic axis: RT at room temperature lies below a hydrogen
    # bond, visible photons, covalent bonds, and a combustion.
    "s01-fig-alt": (
        "Energías por mol, eje logarítmico: RT a temperatura ambiente es menor que un enlace de "
        "hidrógeno, fotones visibles, enlaces covalentes y una combustión."),
    # s01-fig-long (731 characters)
    # numbers: #0=1, #1=2000, #2=1, #3=10, #4=100, #5=1000, #6=298.15, #7=2.479, #8=13.2,
    # #9=5.32, #10=700, #11=171, #12=69.0, #13=380, #14=315, #15=127, #16=436.0, #17=176,
    # #18=463.5, #19=187, #20=890.7, #21=359
    # Six energies, one per row, are marked as dots on a horizontal logarithmic axis of energy
    # per mole from #0 to #1 kJ per mole, with labeled ticks at #2, #3, #4, and #5. A dotted
    # vertical line marks RT at #6 kelvin, #7 kJ per mole. Each dot is labeled with its energy
    # as a multiple of RT. From the bottom row to the top: the hydrogen bond of the water dimer,
    # #8 kJ per mole (#9 RT); a mole of photons of red light at #10 nm, #11 kJ per mole (#12
    # RT); a mole of photons of violet light at #13 nm, #14 kJ per mole (#15 RT); the H–H bond
    # enthalpy, #16 kJ per mole (#17 RT); the mean O–H bond enthalpy of water, #18 kJ per mole
    # (#19 RT); and the energy released by the combustion of methane, #20 kJ per mole (#21 RT).
    "s01-fig-long": (
        "Seis energías, una por fila, se marcan como puntos en un eje horizontal logarítmico de "
        "energía por mol que va de #0 a #1 kJ por mol, con marcas rotuladas en #2, #3, #4 y #5. Una "
        "línea vertical punteada marca RT a #6 kelvin, #7 kJ por mol. Cada punto está rotulado con su "
        "energía como múltiplo de RT. De la fila inferior a la superior: el enlace de hidrógeno del "
        "dímero de agua, #8 kJ por mol (#9 RT); un mol de fotones de luz roja de #10 nm, #11 kJ por "
        "mol (#12 RT); un mol de fotones de luz violeta de #13 nm, #14 kJ por mol (#15 RT); la "
        "entalpía del enlace H–H, #16 kJ por mol (#17 RT); la entalpía media del enlace O–H del agua, "
        "#18 kJ por mol (#19 RT), y la energía liberada en la combustión del metano, #20 kJ por mol "
        "(#21 RT)."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

