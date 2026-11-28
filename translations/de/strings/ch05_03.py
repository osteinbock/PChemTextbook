"""German strings for Section 5.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch05/ch05_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch05_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch05_03_pressure.pdf, ch05_03_pressure.svg
    "ideal gas": "ideales Gas",
    "liquid water": "flüssiges Wasser",
    # "Pressure, $p$/bar": "Druck, $p$/bar",  (common.py)
    "Rise in molar Gibbs energy,\n($G_\\mathrm{m}-G_\\mathrm{m}$°)/(kJ mol$^{-1}$)": "Anstieg der molaren freien Enthalpie,\n($G_\\mathrm{m}-G_\\mathrm{m}$°)/(kJ mol$^{-1}$)",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch05_03_pressure.csv
    # "Pressure/bar": "Druck/bar",  (common.py)
    "Ideal gas, (Gm − Gm°)/(kJ mol−1)": "Ideales Gas, (Gm − Gm°)/(kJ mol−1)",
    "Liquid water, (Gm − Gm°)/(kJ mol−1)": "Flüssiges Wasser, (Gm − Gm°)/(kJ mol−1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s53-S-ratio (3 characters)
    "s53-S-ratio": "sechs",  # auto from "six": check the grammar in context
    # s53-e3-ratio (5 characters)
    "s53-e3-ratio": "sieben",  # auto from "seven": check the grammar in context
    # s53-fig-alt (144 characters)
    # numbers: #0=298.15
    # Graph of molar Gibbs energy against pressure at #0 K: the ideal-gas curve climbs by
    # kilojoules per mole, while liquid water stays near zero.
    "s53-fig-alt": ("Molare freie Enthalpie gegen den Druck bei #0 K: Die Kurve des idealen Gases "
        "steigt um mehrere Kilojoule pro Mol, flüssiges Wasser bleibt nahe null."),
    # s53-fig-long (496 characters)
    # numbers: #0=0, #1=300, #2=1, #3=−1, #4=16, #5=298.15, #6=5.71, #7=10, #8=14.1, #9=300,
    # #10=0.54, #11=300
    # The horizontal axis shows pressure from #0 to #1 bar, the vertical axis the rise of the
    # molar Gibbs energy above its value at #2 bar, from #3 to #4 kJ per mole, both at #5 K. The
    # solid curve for an ideal gas rises steeply at low pressure and then ever more slowly,
    # following the logarithm of the pressure: it reaches #6 kJ per mole at #7 bar and #8 kJ per
    # mole at #9 bar. The dashed line for liquid water is straight and stays close to the axis,
    # reaching only #10 kJ per mole at #11 bar.
    "s53-fig-long": ("Die waagerechte Achse zeigt den Druck von #0 bis #1 bar, die senkrechte den Anstieg der molaren "
        "freien Enthalpie über ihren Wert bei #2 bar, von #3 bis #4 kJ pro Mol, beides bei #5 K. Die "
        "durchgezogene Kurve für ein ideales Gas steigt bei niedrigem Druck steil und dann immer langsamer an, "
        "dem Logarithmus des Drucks folgend: Sie erreicht #6 kJ pro Mol bei #7 bar und #8 kJ pro Mol bei #9 bar. "
        "Die gestrichelte Linie für flüssiges Wasser ist gerade und bleibt nahe an der Achse; sie erreicht bei "
        "#11 bar nur #10 kJ pro Mol."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

