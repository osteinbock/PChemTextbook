"""German strings for Section 23.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch23/ch23_01.py; filled by the Chapter 23 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch23_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch23_01_carotene.pdf, ch23_01_carotene.svg
    # "Wavelength, $\\lambda$/nm": "Wellenlänge, $\\lambda$/nm",  (common.py)
    "Molar absorption coefficient,\n$\\varepsilon$/(10$^4$ L mol$^{-1}$ cm$^{-1}$)":
        "Molarer Extinktionskoeffizient,\n$\\varepsilon$/(10$^4$ L mol$^{-1}$ cm$^{-1}$)",
    "visible →": "sichtbar →",
    "ultraviolet": "Ultraviolett",
    # ch23_01_fc.pdf, ch23_01_fc.svg
    "vertical\ntransition": "vertikaler\nÜbergang",
    "X state": "Zustand X",
    "B state": "Zustand B",
    # "Internuclear distance, $R$/pm": "Kernabstand, $R$/pm",  (common.py)
    # "Energy, $E$/eV": "Energie, $E$/eV",  (common.py)
    "Upper vibrational level, $v$′": "Oberes Schwingungsniveau, $v$′",
    "Franck–Condon factor": "Franck-Condon-Faktor",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$\\lambda_\\mathrm{max}$ = 451.0 nm", "476 nm", "$v$′ = 0", "$v$′ = 32", "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch23_01_carotene.csv
    "ε/(L mol⁻¹ cm⁻¹), measured": "ε/(L mol⁻¹ cm⁻¹), gemessen",
    # ch23_01_fc.csv
    "Panel": "Teilbild",
    "Franck–Condon factor from v″ = #0": "Franck-Condon-Faktor von v″ = #0 aus",
    "line wavenumber/cm⁻¹": "Wellenzahl der Linie/cm⁻¹",
    "X state E/eV": "Zustand X, E/eV",
    "B state E/eV": "Zustand B, E/eV",
    "X state v″ = #0 wavefunction, scaled and drawn on its level/eV":
        "Wellenfunktion von Zustand X, v″ = #0, skaliert und auf ihr Niveau gezeichnet/eV",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s231-fig2-alt (124 characters)
    # numbers: #0=408, #1=491
    "s231-fig2-alt": (
        "Diagramm der Absorption von β-Carotin gegen die Wellenlänge: eine breite Bande von etwa #0 "
        "bis #1 nm mit zwei Höckern, im Blauen."),
    # s231-fig2-long (593 characters)
    # numbers: #0=350, #1=560, #2=400, #3=16.5, #4=1.6, #5=350, #6=430, #7=13.95, #8=451.0,
    # #9=11, #10=476, #11=520, #12=408, #13=491, #14=520
    "s231-fig2-long": (
        "Die waagerechte Achse ist die Wellenlänge von #0 bis #1 nm; der Bereich ab #2 nm ist "
        "schattiert und mit „sichtbar“ beschriftet. Die senkrechte Achse ist der molare "
        "Extinktionskoeffizient bis #3 in Einheiten von 10⁴ L mol⁻¹ cm⁻¹. Die gemessene Kurve steigt "
        "von etwa #4 bei #5 nm über eine Schulter nahe #6 nm zu ihrem Maximum von #7 bei #8 nm, "
        "sinkt leicht ab, steigt zu einem zweiten Maximum von etwa #9 bei #10 nm und fällt dann "
        "steil, bis sie bei #11 nm nahe null liegt. Über der Hälfte ihres Maximums bleibt sie von "
        "#12 bis #13 nm. Oberhalb von #14 nm ist die Kurve nur noch Rauschen der Grundlinie um null; "
        "grünes, gelbes, orangefarbenes und rotes Licht geht also durch."),
    # s231-fig1-alt (132 characters)
    # numbers: #0=32
    "s231-fig1-alt": (
        "Zwei Potentialkurven von Iod mit senkrechtem Pfeil aus der unteren Mulde und ein "
        "Stabdiagramm der Franck-Condon-Faktoren mit Maximum bei v′ = #0."),
    # s231-fig1-long (753 characters)
    # numbers: #0=0, #1=2.85, #2=235, #3=480, #4=266.63, #5=13, #6=1.96, #7=302.47, #8=2.40,
    # #9=0, #10=32, #11=0, #12=70, #13=0.001, #14=11, #15=0.032, #16=32
    "s231-fig1-long": (
        "Teilbild (a) zeigt die Energie in eV, von #0 bis #1, gegen den Kernabstand von #2 bis "
        "#3 pm. Die durchgezogene Kurve des Zustands X hat ihr Minimum bei #4 pm; ihr tiefstes "
        "Schwingungsniveau ist #5 meV über dem Minimum gezeichnet, mit der glockenförmigen "
        "Wellenfunktion des Grundzustands darauf. Die gestrichelte Kurve des Zustands B hat ihr "
        "Minimum #6 eV höher, bei #7 pm, rechts vom Minimum von X. Ein senkrechter Pfeil steigt vom "
        "Niveau des Zustands X zur Kurve B auf und trifft sie bei #8 eV an ihrer steilen inneren "
        "Wand. Kurze Linien markieren die Niveaus v′ = #9 und v′ = #10 von B. Teilbild (b) zeigt "
        "die berechneten Franck-Condon-Faktoren gegen v′ von #11 bis #12: Bis v′ = #14 bleiben sie "
        "unter #13, dann steigen sie auf ein Maximum von #15 bei v′ = #16 und fallen danach "
        "langsam ab. Die Datentabelle führt die beiden Teilbilder in getrennten Zeilen auf."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
