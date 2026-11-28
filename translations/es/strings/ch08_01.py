"""Spanish strings for Section 8.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch08/ch08_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch08_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch08_01_gxi.pdf, ch08_01_gxi.svg
    "unmixed gases": ("gases sin mezclar", {"dx": 0.06, "dy": 0.3}),
    "mixture": "mezcla",
    "minimum": "mínimo",
    #   as received: "Gibbs energy,\n[$G$($\\xi$) − $G$(0)]/kJ"
    "Gibbs energy,\n[$G$($\\xi$) − $G$(#0)]/kJ": "Energía libre de Gibbs,\n[$G$($\\xi$) − $G$(#0)]/kJ",
    "Extent of reaction, $\\xi$/mol": "Grado de avance, $\\xi$/mol",
    "Reaction Gibbs energy,\nΔ$_\\mathrm{r}$$G$/(kJ mol$^{-1}$)": "Energía libre de reacción,\nΔ$_\\mathrm{r}$$G$/(kJ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "Δ$_\\mathrm{r}$$G$°", "Δ$_\\mathrm{r}$$G$", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch08_01_gxi.csv
    "Extent of reaction/mol": "Grado de avance/mol",
    "Gibbs energy of the mixture minus pure N2O4/kJ": "Energía libre de Gibbs de la mezcla menos la del N2O4 puro/kJ",
    "Gibbs energy of the unmixed gases minus pure N2O4/kJ": "Energía libre de Gibbs de los gases sin mezclar menos la del N2O4 puro/kJ",
    "Reaction Gibbs energy/(kJ mol-1)": "Energía libre de reacción/(kJ mol-1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s81-fig-alt (137 characters)
    # numbers: #0=0.19
    # Two graphs against extent of reaction for N2O4 forming NO2: the Gibbs energy dips to a
    # minimum at #0 mol, where its slope crosses zero.
    "s81-fig-alt": (
        'Dos gráficas frente al grado de avance de la disociación del tetraóxido de dinitrógeno: la energía libre de Gibbs es mínima en #0 mol, con pendiente nula.'),
    # s81-fig-long (836 characters)
    # numbers: #0=0, #1=1, #2=1, #3=298.15, #4=1, #5=0, #6=4.73, #7=0, #8=−0.95, #9=0.19, #10=1,
    # #11=−12, #12=12, #13=4.73, #14=−6.7, #15=0.05, #16=0.19, #17=11.8, #18=0.90, #19=0, #20=1
    # Two panels share a horizontal axis, the extent of reaction from #0 to #1 mol, for #2 mol
    # of dinitrogen tetroxide that dissociates into nitrogen dioxide at #3 kelvin and #4 bar.
    # Panel (a) shows the Gibbs energy relative to pure dinitrogen tetroxide, in kJ. A dashed
    # straight line for the unmixed gases rises from #5 to #6 kJ. The solid curve for the
    # mixture starts at #7, falls steeply, reaches a minimum of #8 kJ at #9 mol, marked by a dot
    # and a dotted vertical line, and rises to meet the straight line at #10 mol. Panel (b)
    # shows the slope, the reaction Gibbs energy, in kJ per mole, from #11 to #12. A dashed
    # horizontal line marks the standard value, #13. The solid curve rises from #14 at #15 mol,
    # crosses zero at #16 mol, and reaches #17 at #18 mol; it falls without bound toward #19 mol
    # and rises without bound toward #20 mol.
    "s81-fig-long": (
        'Dos paneles comparten un eje horizontal, el grado de avance, de #0 a #1 mol, para #2 mol de tetraóxido de dinitrógeno que se disocia en dióxido de nitrógeno a #3 kelvin y #4 bar. '
        'El panel (a) muestra la energía libre de Gibbs relativa al tetraóxido de dinitrógeno puro, en kJ. Una recta discontinua para los gases sin mezclar sube de #5 a #6 kJ. '
        'La curva continua de la mezcla parte de #7, baja de forma pronunciada, alcanza un mínimo de #8 kJ, en #9 mol, marcado con un punto y una línea punteada vertical, y sube hasta encontrarse con la recta en #10 mol. '
        'El panel (b) muestra la pendiente, la energía libre de reacción, en kJ por mol, entre #11 y #12. Una línea discontinua horizontal marca el valor estándar, #13. '
        'La curva continua sube desde #14, en #15 mol, pasa por cero en #16 mol y llega a #17, en #18 mol; baja sin límite hacia #19 mol y sube sin límite hacia #20 mol.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

