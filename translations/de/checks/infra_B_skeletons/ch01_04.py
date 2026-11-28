"""German strings for Section 1.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch01/ch01_04.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch01_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch01_04_isotherms.pdf, ch01_04_isotherms.svg
    "critical point": TODO,
    "minimum": TODO,
    "maximum": TODO,
    # "Molar volume, $V_\\mathrm{m}$/(L mol$^{-1}$)": "Molares Volumen, $V_\\mathrm{m}$/(L mol$^{-1}$)",  (common.py)
    # "Pressure, $p$/bar": "Druck, $p$/bar",  (common.py)
    # ch01_04_corresponding.pdf, ch01_04_corresponding.svg
    "ideal gas": TODO,
    "Reduced pressure, $p_\\mathrm{r}$": TODO,
    # "Compression factor, $Z$": "Kompressionsfaktor, $Z$",  (common.py)
    # "nitrogen": "Stickstoff",  (common.py)
    # "argon": "Argon",  (common.py)
    # "methane": "Methan",  (common.py)
    # "carbon dioxide": "Kohlenstoffdioxid",  (common.py)
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "330 K", "$T_\\mathrm{c}$ = 304.13 K", "270 K", "$T_\\mathrm{r}$ = 2.0", "$T_\\mathrm{r}$ =
#   1.2"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch01_04_corresponding.csv
    "Reduced pressure": TODO,
    "Z, nitrogen, Tr = #0": TODO,
    "Z, argon, Tr = #0": TODO,
    "Z, methane, Tr = #0": TODO,
    "Z, carbon dioxide, Tr = #0": TODO,
    # ch01_04_isotherms.csv
    "Molar volume/(L mol-1)": TODO,
    "Pressure at #0 K/bar": TODO,
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s14-f1-alt (125 characters)
    # numbers: #0=270
    # Graph of three van der Waals isotherms of carbon dioxide: smooth at and above the critical
    # temperature, with a loop at #0 K.
    "s14-f1-alt": TODO,
    # s14-f1-long (718 characters)
    # numbers: #0=0.05, #1=0.50, #2=0, #3=130, #4=330, #5=304.13, #6=0.129, #7=73.8, #8=270,
    # #9=24.6, #10=0.0907, #11=51.4, #12=0.203
    # The horizontal axis shows molar volume from #0 to #1 L per mole and the vertical axis
    # pressure from #2 to #3 bar. All three curves are computed from the van der Waals equation
    # with the constants of carbon dioxide. The dotted #4 K isotherm falls steadily as the
    # volume grows. The solid isotherm at the critical temperature, #5 K, also falls everywhere
    # but flattens to zero slope at the critical point, #6 L per mole and #7 bar, marked with a
    # dot. The dashed #8 K isotherm falls steeply at small volume to a minimum of #9 bar at #10
    # L per mole, rises to a maximum of #11 bar at #12 L per mole, and then falls again. At
    # large volume the three curves approach one another and the ideal-gas behavior.
    "s14-f1-long": TODO,
    # s14-f2-alt (139 characters)
    # numbers: #0=1.2, #1=2.0
    # Graph of compression factor against reduced pressure: four gases fall nearly on one curve
    # at reduced temperature #0 and on another at #1.
    "s14-f2-alt": TODO,
    # s14-f2-long (847 characters)
    # numbers: #0=0, #1=6.3, #2=0.4, #3=1.12, #4=1, #5=0.5, #6=6.0, #7=1.2, #8=0.90, #9=2.5,
    # #10=0.79, #11=0.81, #12=0.524, #13=0.535, #14=0.558, #15=2.0, #16=0.95, #17=1.04, #18=8
    # The horizontal axis shows reduced pressure from #0 to #1 and the vertical axis the
    # compression factor Z from #2 to #3; a dotted line marks Z = #4, the ideal gas. Values for
    # nitrogen (circles), argon (squares), methane (triangles), and carbon dioxide (diamonds),
    # all drawn as open markers of different sizes, calculated from reference equations of state
    # fitted to measured data, are plotted at reduced pressures #5 to #6. At reduced temperature
    # #7 (the lower band), Z falls from #8 to a minimum near reduced pressure #9 and then rises
    # again, to #10 to #11 at the highest pressure. The minimum is #12 to #13 for nitrogen,
    # argon, and methane and #14 for carbon dioxide. At reduced temperature #15 (the upper
    # band), Z stays between #16 and #17. At the same reduced temperature and pressure the four
    # gases differ by at most #18 percent.
    "s14-f2-long": TODO,
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

