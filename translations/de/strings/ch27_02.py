"""German strings for Section 27.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch27/ch27_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch27_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch27_02_zpe.pdf, ch27_02_zpe.svg
    "complex, H and D": "Komplex, H und D",
    "reactants": "Reaktanten",
    "products": "Produkte",
    "Reaction coordinate": "Reaktionskoordinate",
    "Molar energy/(kJ mol⁻¹)": "Molare Energie/(kJ mol⁻¹)",
    # ch27_02_temperature.pdf, ch27_02_temperature.svg
    "zero-point limit,\ncomputed": "Nullpunktsgrenze,\nberechnet",
    "ethane, measured\n(evaluated)": "Ethan, gemessen\n(empfohlen)",
    #   as received: "Inverse temperature, 1000 K/T"
    "Inverse temperature, #0 K/T": "Inverse Temperatur, #0 K/T",
    "Isotope effect, H/D ratio": "Isotopeneffekt, Verhältnis H/D",
    "Temperature, T/K": "Temperatur, T/K",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "Δ‡E₀(D)", "Δ‡E₀(H)", "C–H, v = 0", "C–D, v = 0"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch27_02_temperature.csv
    "Zero-point limit (computed)": "Nullpunktsgrenze (berechnet)",
    "Ethane, measured (evaluated fit)": "Ethan, gemessen (empfohlene Anpassung)",
    "Ethane, measured point": "Ethan, Messpunkt",
    "Uncertainty of the measured point": "Unsicherheit des Messpunkts",
    # ch27_02_zpe.csv
    "Level": "Niveau",
    "Wavenumber of the stretch/cm−1": "Wellenzahl der Valenzschwingung/cm−1",
    "Zero-point energy/(kJ mol−1)": "Nullpunktsenergie/(kJ mol−1)",
    # ch27_02_zpe.csv (body)
    "C–H stretch, v = #0": "C–H-Valenzschwingung, v = #0",
    "C–D stretch, v = #0": "C–D-Valenzschwingung, v = #0",
    "Difference": "Differenz",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s272-fig1-alt (131 characters)
    # Energy profile with the C–D zero-point level lower in the reactant well than the C–H level
    # and one shared complex level at the top.
    "s272-fig1-alt": "Energieprofil: Das C–D-Nullpunktsniveau liegt in der Mulde der Reaktanten tiefer als "
                     "das C–H-Niveau; oben ein gemeinsames Niveau des Komplexes.",
    # s272-fig1-long (748 characters)
    # numbers: #0=17.4, #1=12.8, #2=4.64
    # A smooth schematic curve of energy along the reaction coordinate starts in a reactant well
    # on the left, rises to a single top, and falls to a lower product level on the right; the
    # curve itself carries no numbers. In the well, two horizontal lines mark the lowest
    # vibrational levels of the stretch: the solid C–H level at #0 kilojoules per mole above the
    # bottom and the dashed C–D level lower, at #1 kilojoules per mole. At the top one short
    # line marks the level of the activated complex, the same for both isotopes because the
    # stretch has become the motion over the pass. Vertical double arrows from each well level
    # to the top mark the two barriers measured from the lowest levels; the arrow for deuterium
    # is longer by #2 kilojoules per mole.
    "s272-fig1-long": (
        "Eine glatte schematische Kurve der Energie entlang der Reaktionskoordinate beginnt links in "
        "einer Mulde der Reaktanten, steigt zu einem einzigen Maximum an und fällt rechts auf ein "
        "tieferes Niveau der Produkte ab; die Kurve selbst trägt keine Zahlen. In der Mulde markieren "
        "zwei waagerechte Linien die tiefsten Schwingungsniveaus der Valenzschwingung: Die "
        "durchgezogene C–H-Linie liegt #0 Kilojoule pro Mol über dem Boden, die gestrichelte "
        "C–D-Linie tiefer, bei #1 Kilojoule pro Mol. Oben markiert eine kurze Linie das Niveau des "
        "aktivierten Komplexes, das für beide Isotope gleich ist, weil die Valenzschwingung zur "
        "Bewegung über den Pass geworden ist. Senkrechte Doppelpfeile von jedem Niveau in der Mulde "
        "bis nach oben markieren die beiden Barrieren, gemessen von den tiefsten Niveaus aus; der "
        "Pfeil für Deuterium ist um #2 Kilojoule pro Mol länger."),
    # s272-fig2-alt (149 characters)
    # Graph of the H/D isotope effect against inverse temperature: the measured ethane line
    # falls on heating like the zero-point limit, and stays below it.
    "s272-fig2-alt": "H/D-Isotopeneffekt gegen die inverse Temperatur: Die gemessene "
                     "Ethan-Gerade fällt beim Erwärmen wie die Nullpunktsgrenze und bleibt darunter.",
    # s272-fig2-long (635 characters)
    # numbers: #0=1000, #1=1.2, #2=4.25, #3=800, #4=250, #5=1, #6=15, #7=2.01, #8=800, #9=10.2,
    # #10=240, #11=293, #12=705, #13=1.93, #14=705, #15=4.79, #16=293, #17=4.61, #18=0.56,
    # #19=293
    # The horizontal axis shows the inverse temperature, #0 kelvin divided by T, from #1 to #2,
    # with a top axis marking #3 to #4 kelvin; the vertical axis shows the ratio of the rate
    # constants for hydrogen and deuterium on a logarithmic scale from #5 to #6. The solid
    # computed zero-point limit is a straight line that rises from #7 at #8 kelvin to #9 at #10
    # kelvin. The dashed measured line for ethane, drawn over the measured range from #11 to #12
    # kelvin, is also straight and lies below it, from #13 at #14 kelvin to #15 at #16 kelvin. A
    # square with an error bar marks the measured value #17 plus or minus #18 at #19 kelvin.
    "s272-fig2-long": (
        "Die waagerechte Achse zeigt die inverse Temperatur, #0 Kelvin geteilt durch T, von #1 bis "
        "#2, mit einer oberen Achse, die #3 bis #4 Kelvin markiert; die senkrechte Achse zeigt das "
        "Verhältnis der Geschwindigkeitskonstanten für Wasserstoff und Deuterium auf logarithmischer "
        "Skala von #5 bis #6. Die durchgezogene berechnete Nullpunktsgrenze ist eine Gerade, die von "
        "#7 bei #8 Kelvin auf #9 bei #10 Kelvin steigt. Die gestrichelte gemessene Gerade für Ethan, "
        "über den Messbereich von #11 bis #12 Kelvin gezeichnet, ist ebenfalls gerade und liegt "
        "darunter, von #13 bei #14 Kelvin bis #15 bei #16 Kelvin. Ein Quadrat mit Fehlerbalken "
        "markiert den gemessenen Wert #17 plus oder minus #18 bei #19 Kelvin."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

