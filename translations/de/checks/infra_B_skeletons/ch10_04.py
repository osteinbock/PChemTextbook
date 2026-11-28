"""German strings for Section 10.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch10/ch10_04.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch10_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_04_plot.pdf, ch10_04_plot.svg
    "least-squares line": TODO,
    "circles: canister A\nsquares: canister B": TODO,
    # ch10_04_plot.pdf, ch10_04_plot.svg, ch10_04_curved.pdf, ch10_04_curved.svg
    #   as received: "Inverse temperature, 1000 K/$T$"
    # "Inverse temperature, #0 K/$T$": "Inverse Temperatur, #0 K/$T$",  (common.py)
    "Rate constant,\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)]": TODO,
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    # ch10_04_curved.pdf, ch10_04_curved.svg
    #   as received: "measured, 1234 K"
    "measured, #0 K": TODO,
    "three-parameter\nexpression": TODO,
    "Arrhenius line,\nextended": TODO,
    "range of\nthe line": TODO,
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch10_04_curved.csv, ch10_04_plot.csv
    # "Temperature/K": "Temperatur/K",  (common.py)
    # ch10_04_curved.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], three-parameter expression (#0–#1 K), extended": TODO,
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line (#0–#1 K), extended": TODO,
    # ch10_04_curved.csv, ch10_04_plot.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured": TODO,
    # ch10_04_curved.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, lower end of error bar": TODO,
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, upper end of error bar": TODO,
    "Local activation energy/(kJ mol⁻¹), three-parameter": TODO,
    # ch10_04_plot.csv
    "Canister": TODO,
    "k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), measured": TODO,
    "Uncertainty of k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)": TODO,
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], least-squares line": TODO,
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s104-b-nT (5 characters)
    "s104-b-nT": "sieben",  # auto from "seven": check the grammar in context
    # s104-e4-ratio (4 characters)
    "s104-e4-ratio": "vier",  # auto from "four": check the grammar in context
    # s104-fig1-alt (135 characters)
    # Graph of ln k against 1/T for OH + CH4: fourteen measured points fall close to a straight
    # line whose slope gives the activation energy.
    "s104-fig1-alt": TODO,
    # s104-fig1-long (801 characters)
    # numbers: #0=1000, #1=2.90, #2=3.55, #3=290, #4=340, #5=−33.2, #6=−31.7, #7=284.4,
    # #8=340.7, #9=−32.95, #10=−31.95, #11=−1.721, #12=−1721, #13=2
    # The horizontal axis is the inverse temperature, #0 kelvin divided by T, from #1 to #2; a
    # scale along the top gives the temperature itself, from #3 to #4 kelvin. The vertical axis
    # is the natural logarithm of the rate constant k of OH + CH4 in cubic centimeters per
    # molecule per second, from #5 to #6. Fourteen measured points, seven with methane from
    # canister A (large open circles) and seven from canister B (small open squares), lie at
    # seven nominal temperatures between #7 and #8 kelvin, each with a short vertical error bar.
    # They fall along a straight least-squares line that rises from #9 at the coldest point
    # (right) to #10 at the warmest (left); its slope is #11 per unit of the axis, that is #12
    # kelvin. The points scatter about the line by about #13 percent in k.
    "s104-fig1-long": TODO,
    # s104-fig2-alt (130 characters)
    # numbers: #0=200, #1=1234
    # Graph of ln k against 1/T for OH + CH4 from #0 to #1 K: the evaluated curve bends upward,
    # far above the extended straight line.
    "s104-fig2-alt": TODO,
    # s104-fig2-long (828 characters)
    # numbers: #0=1000, #1=0.7, #2=5.15, #3=200, #4=300, #5=500, #6=1000, #7=−36.2, #8=−25.2,
    # #9=200, #10=300, #11=−35.5, #12=200, #13=−28.4, #14=1234, #15=195, #16=420, #17=−26.2,
    # #18=1234, #19=1234, #20=−26.2, #21=9.1
    # The horizontal axis is the inverse temperature, #0 kelvin divided by T, from #1 to #2; a
    # scale along the top marks #3, #4, #5, and #6 kelvin. The vertical axis is the natural
    # logarithm of the rate constant k of OH + CH4 in cubic centimeters per molecule per second,
    # from #7 to #8. A shaded band marks #9 to #10 kelvin, the range of the evaluated Arrhenius
    # expression. Its straight line (dashed) runs from #11 at #12 kelvin to #13 at #14 kelvin.
    # The three-parameter expression (solid curve), fitted to measurements between #15 and #16
    # kelvin and drawn beyond them, follows the line inside the band and bends above it at
    # higher temperatures, reaching #17 at #18 kelvin. A single measured point at #19 kelvin
    # (open square, with an error bar) lies at #20, on the curve and about #21 times above the
    # line.
    "s104-fig2-long": TODO,
    # s104-fig3-alt (134 characters)
    # Schematic energy profile: the energy rises from the reactants over a barrier and falls to
    # products that lie higher than the reactants.
    "s104-fig3-alt": TODO,
    # s104-fig3-long (675 characters)
    # Energy is plotted upward against the progress of the reaction, with no scale. A flat line
    # on the left marks the reactants. The curve rises steeply to a single smooth maximum,
    # labeled top of the barrier, and falls to a flat line on the right, the products, which lie
    # a little more than halfway up. A two-headed arrow on the left spans from the reactant
    # level to the top, the forward activation energy. A second arrow on the right spans from
    # the product level to the top, the reverse activation energy. A third arrow at the far
    # right spans from the reactant level, extended as a dotted line, to the product level and
    # is labeled as the difference of the two activation energies.
    "s104-fig3-long": TODO,
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch10_04_profile": [
        ("{Energy}", TODO),
        ("{Progress of the reaction}", TODO),
        ("{reactants}", TODO),
        ("{products}", TODO),
        ("{top of the barrier}", TODO),
        ("{$E_\\mathrm{a,f}$}", TODO),
        ("{$E_\\mathrm{a,r}$}", TODO),
        ("{$E_\\mathrm{a,f}-E_\\mathrm{a,r}$}", TODO),
    ],
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

