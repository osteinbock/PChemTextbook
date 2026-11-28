"""German strings for Section 1.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch01/ch01_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch01_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch01_03_z_p.pdf, ch01_03_z_p.svg
    "ideal gas": TODO,
    #   as received: "carbon dioxide, 320 K"
    "carbon dioxide, #0 K": TODO,
    # "methane": "Methan",  (common.py)
    # ch01_03_z_p.pdf, ch01_03_z_p.svg, ch01_03_b_t.pdf, ch01_03_b_t.svg
    # "nitrogen": "Stickstoff",  (common.py)
    # ch01_03_z_p.pdf, ch01_03_z_p.svg
    "helium": TODO,
    # "Pressure, $p$/bar": "Druck, $p$/bar",  (common.py)
    # "Compression factor, $Z$": "Kompressionsfaktor, $Z$",  (common.py)
    # ch01_03_b_t.pdf, ch01_03_b_t.svg
    # "argon": "Argon",  (common.py)
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    # "Second virial coefficient,\n$B$/(cm$^{3}$ mol$^{-1}$)": "Zweiter Virialkoeffizient,\n$B$/(cm$^{3}$ mol$^{-1}$)",  (common.py)
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$T_\\mathrm{B}$ = 326 K", "$T_\\mathrm{B}$ = 409 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch01_03_b_t.csv
    # "Temperature/K": "Temperatur/K",  (common.py)
    "Nitrogen, B/(cm3 mol-1)": TODO,
    "Argon, B/(cm3 mol-1)": TODO,
    # ch01_03_z_p.csv
    # "Pressure/bar": "Druck/bar",  (common.py)
    "Carbon dioxide #0 K, Z": TODO,
    "Methane #0 K, Z": TODO,
    "Nitrogen #0 K, Z": TODO,
    "Helium #0 K, Z": TODO,
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s13-fig-z-alt (148 characters)
    # numbers: #0=1, #1=1
    # Graph of compression factor against pressure: carbon dioxide and methane dip well below
    # #0, nitrogen barely, and helium rises above #1 from the start.
    "s13-fig-z-alt": TODO,
    # s13-fig-z-long (619 characters)
    # numbers: #0=0, #1=600, #2=0.2, #3=1.6, #4=1, #5=25, #6=1, #7=320, #8=0.316, #9=125,
    # #10=0.990, #11=600, #12=300, #13=0.821, #14=175, #15=1, #16=370, #17=1.33, #18=0.997,
    # #19=1.48, #20=1.27
    # The horizontal axis shows pressure from #0 to #1 bar, the vertical axis the compression
    # factor from #2 to #3. A dotted horizontal line marks Z = #4, the ideal gas. Each curve
    # joins values at intervals of #5 bar, marked by symbols, and all four start at #6. The
    # solid curve for carbon dioxide at #7 K falls steeply to #8 at #9 bar and then climbs to
    # #10 at #11 bar. The dashed curve for methane at #12 K falls to #13 at #14 bar, crosses #15
    # near #16 bar and reaches #17. The dash-dot curve for nitrogen dips only to #18 and rises
    # to #19. The dotted curve for helium rises along a nearly straight line to #20.
    "s13-fig-z-long": TODO,
    # s13-fig-b-alt (156 characters)
    # Graph of second virial coefficient against temperature: for nitrogen and argon B rises
    # from large negative values and crosses zero at the Boyle temperature.
    "s13-fig-b-alt": TODO,
    # s13-fig-b-long (500 characters)
    # numbers: #0=100, #1=750, #2=−90, #3=40, #4=0, #5=−71.8, #6=150, #7=24.1, #8=700, #9=326,
    # #10=−86.3, #11=15.1, #12=409
    # The horizontal axis shows temperature from #0 to #1 K, the vertical axis the second virial
    # coefficient from #2 to #3 cubic centimeters per mole. A dotted horizontal line marks B =
    # #4. Both curves rise steeply at low temperature and flatten at high temperature. The solid
    # curve with circles for nitrogen runs from #5 at #6 K to #7 at #8 K and crosses zero at #9
    # K. The dashed curve with squares for argon lies below it at every temperature, runs from
    # #10 to #11 and crosses zero at #12 K.
    "s13-fig-b-long": TODO,
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch01_03_potential": [
        ("{distance between centers}", TODO),
        ("{potential energy of the pair}", TODO),
        ("{zero: far apart}", TODO),
        ("{repulsion:\\\\electron clouds overlap}", TODO),
        ("{attraction: dispersion and\\\\dipole forces}", TODO),
        ("{bottom of the well}", TODO),
    ],
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

