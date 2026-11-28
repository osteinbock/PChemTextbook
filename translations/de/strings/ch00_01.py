"""German strings for Section 0.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch00/ch00_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch00_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch00_01_energies.pdf, ch00_01_energies.svg
    #   as received: "$RT$ at 298.15 K"
    "$RT$ at #0 K": "$RT$ bei #0 K",
    "Hydrogen bond, water dimer": "Wasserstoffbrücke, Wasserdimer",
    #   as received: "Red light, 700 nm"
    "Red light, #0 nm": "Rotes Licht, #0 nm",
    #   as received: "Violet light, 380 nm"
    "Violet light, #0 nm": "Violettes Licht, #0 nm",
    "H–H bond": "H–H-Bindung",
    "O–H bond, water (mean)": "O–H-Bindung, Wasser (Mittelwert)",
    "Combustion of methane": "Verbrennung von Methan",
    "Energy per mole, $E$/(kJ mol$^{-1}$)": "Energie pro Mol, $E$/(kJ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "5.32 $RT$", "69.0 $RT$", "127 $RT$", "176 $RT$", "187 $RT$", "359 $RT$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch00_01_energies.csv
    "Process": "Vorgang",
    "Energy per mole/(kJ mol-1)": "Energie pro Mol/(kJ mol-1)",
    "Multiple of RT at #0 K": "Vielfaches von RT bei #0 K",
    # ch00_01_energies.csv (body)
    "hydrogen bond of the water dimer (D0)": "Wasserstoffbrücke des Wasserdimers (D0)",
    "a mole of photons of red light, #0 nm": "ein Mol Photonen roten Lichts, #0 nm",
    "a mole of photons of violet light, #0 nm": "ein Mol Photonen violetten Lichts, #0 nm",
    "H-H bond enthalpy of H2": "H-H-Bindungsenthalpie von H2",
    "mean O-H bond enthalpy of H2O": "mittlere O-H-Bindungsenthalpie von H2O",
    "enthalpy of combustion of methane (magnitude)": "Verbrennungsenthalpie von Methan (Betrag)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s01-pfx-step-word (5 characters)
    "s01-pfx-step-word": "drei",  # auto from "three": check the grammar in context
    # s01-cc-exp-word (3 characters)
    "s01-cc-exp-word": "zehn",  # auto from "ten": check the grammar in context
    # s01-cc-shift-word (3 characters)
    "s01-cc-shift-word": "zwei",  # auto from "two": check the grammar in context
    # s01-qe-shift-word (5 characters)
    "s01-qe-shift-word": "drei",  # auto from "three": check the grammar in context
    # s01-fig-alt (142 characters)
    # Energies per mole on a logarithmic axis: RT at room temperature lies below a hydrogen
    # bond, visible photons, covalent bonds, and a combustion.
    "s01-fig-alt": "Energien pro Mol, logarithmische Achse: RT bei Raumtemperatur liegt unter den Werten für Wasserstoffbrücke, sichtbares Licht, kovalente Bindung und Verbrennung.",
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
    "s01-fig-long": ("Sechs Energien, eine pro Zeile, sind als Punkte auf einer waagerechten logarithmischen Achse "
        "der Energie pro Mol von #0 bis #1 kJ pro Mol markiert, mit beschrifteten Teilstrichen bei #2, #3, #4 und #5. "
        "Eine gepunktete senkrechte Linie markiert RT bei #6 Kelvin, #7 kJ pro Mol. Jeder Punkt ist mit seiner Energie "
        "als Vielfaches von RT beschriftet. Von der untersten Zeile nach oben: die Wasserstoffbrücke des Wasserdimers, "
        "#8 kJ pro Mol (#9 RT); ein Mol Photonen roten Lichts bei #10 nm, #11 kJ pro Mol (#12 RT); ein Mol Photonen "
        "violetten Lichts bei #13 nm, #14 kJ pro Mol (#15 RT); die H–H-Bindungsenthalpie, #16 kJ pro Mol (#17 RT); die "
        "mittlere O–H-Bindungsenthalpie des Wassers, #18 kJ pro Mol (#19 RT); und die bei der Verbrennung von Methan "
        "freigesetzte Energie, #20 kJ pro Mol (#21 RT)."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

