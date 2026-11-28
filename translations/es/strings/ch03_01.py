"""Spanish strings for Section 3.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch03/ch03_01.py; filled by the translator of Chapter 3 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch03_01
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
    # s31-fig-levels-alt (154 characters)
    # Enthalpy-level diagram of water at its triple point: the sublimation arrow from ice to
    # vapor equals the fusion and vaporization arrows stacked end to end.
    "s31-fig-levels-alt": (
        'Diagrama de entalpías del agua en su punto triple: la flecha de sublimación, del hielo al vapor, iguala a las de fusión y de vaporización encadenadas.'),
    # s31-fig-levels-long (569 characters)
    # numbers: #0=273.16, #1=6.01, #2=45.05, #3=51.06
    # Drawn to scale, at #0 K. Three horizontal lines mark the molar enthalpy of ice at the
    # bottom, of liquid water a little higher, and of water vapor far above both. On the left, a
    # short upward arrow from ice to liquid is labeled with the enthalpy of fusion, #1 kJ per
    # mole, and a long upward arrow from liquid to vapor, starting where the first ends, with
    # the enthalpy of vaporization, #2 kJ per mole. On the right, a single upward arrow runs
    # from ice directly to vapor and is labeled with the enthalpy of sublimation, #3 kJ per
    # mole, the sum of the other two.
    "s31-fig-levels-long": (
        'Dibujado a escala, a #0 K. Tres líneas horizontales marcan la entalpía molar del hielo, abajo, la del agua líquida, algo más arriba, y la del vapor de agua, muy por encima de ambas. A la izquierda, una flecha corta hacia arriba, del hielo al líquido, está rotulada con la entalpía de fusión, #1 kJ por mol, y una flecha larga hacia arriba, del líquido al vapor, que empieza donde termina la primera, con la entalpía de vaporización, #2 kJ por mol. A la derecha, una sola flecha hacia arriba va directamente del hielo al vapor y está rotulada con la entalpía de sublimación, #3 kJ por mol, la suma de las otras dos.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
# Spanish number forms of the script's value macros, for labels: \EStrnT (273.16), \EStrnFus (6.01), \EStrnVap (45.05), \EStrnSub (51.06)
TIKZ = {
    "ch03_01_levels": [
        ("{water vapor}", "{vapor de agua}"),
        ("{liquid water}", "{agua líquida}"),
        ("{ice}", "{hielo}"),
        # Spanish number forms, so the comma edition prints 6,01 (2.1.1: the comma build stopped here)
        ("=\\trnFus$", "=\\EStrnFus$"),
        ("$\\trnVap$", "$\\EStrnVap$"),
        ("$\\trnSub$", "$\\EStrnSub$"),
        # no English words (stay unless you add them):
        #   "{$\\Delta_\\mathrm{fus}H=\\trnFus$ kJ mol$^{-1}$}",
        #   "{$\\Delta_\\mathrm{vap}H=$\\\\$\\trnVap$ kJ mol$^{-1}$}",
        #   "{$\\Delta_\\mathrm{sub}H=$\\\\$\\trnSub$ kJ mol$^{-1}$}"
    ],
}
TIKZ_KEEP = ["vapor"]   # English words that are also correct Spanish in a TikZ label

# Other files the script writes (not translated): figures\src\ch03_01_values.tex
