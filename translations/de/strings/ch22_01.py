"""German strings for Section 22.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch22/ch22_01.py; filled by the Chapter 22 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch22_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_01_absorbance.pdf, ch22_01_absorbance.svg
    #   as received: "$A$ = 0.800 at 451.0 nm"
    "$A$ = #0 at #1 nm": "$A$ = #0 bei #1 nm",
    #   as received: "ε = 139,500 L mol$^{-1}$ cm$^{-1}$\n$L$ = 1.00 cm\n[β-carotene] = $A$/ε$L$"
    "ε = #0 L mol$^{-1}$ cm$^{-1}$\n$L$ = #1 cm\n[β-carotene] = $A$/ε$L$":
        "ε = #0 L mol$^{-1}$ cm$^{-1}$\n$L$ = #1 cm\n[β-Carotin] = $A$/ε$L$",
    "Wavelength, λ/nm": "Wellenlänge, λ/nm",
    "Absorbance, $A$": "Extinktion, $A$",
    "= #0 µmol L$^{-1}$": ("= #0 µmol L$^{-1}$", {"dy": -0.045}),   # moved below the note
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "= 5.73 µmol L$^{-1}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch22_01_absorbance.csv
    "A (measured spectrum scaled to the solution of Example #0)":
        "A (gemessenes Spektrum, skaliert auf die Lösung aus Beispiel #0)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s221-fig2-alt (147 characters)
    # numbers: #0=0.800, #1=451.0
    "s221-fig2-alt": (
        "Diagramm der Extinktion gegen die Wellenlänge: Die gemessene Bande von β-Carotin, "
        "skaliert auf A = #0 bei #1 nm, liefert seine Konzentration."),
    # s221-fig2-long (686 characters)
    # numbers: #0=350, #1=600, #2=0, #3=0.95, #4=0.09, #5=351, #6=0.800, #7=451.0, #8=0.64,
    # #9=476, #10=550, #11=408, #12=491, #13=139,500, #14=1.00, #15=5.73
    "s221-fig2-long": (
        "Die waagerechte Achse ist die Wellenlänge von #0 bis #1 nm, die senkrechte Achse die "
        "Extinktion von #2 bis #3. Die gemessene Bandenform, auf diese Lösung skaliert und darunter "
        "schattiert, steigt von etwa #4 bei #5 nm auf ihr Maximum von #6 bei #7 nm, markiert durch "
        "einen offenen Kreis und gepunktete Linien zu beiden Achsen. Ein zweites, niedrigeres "
        "Maximum von etwa #8 liegt nahe #9 nm, und bis #10 nm ist die Bande auf nahezu null "
        "gefallen; über der Hälfte ihrer Maximalhöhe liegt sie etwa von #11 bis #12 nm. Eine Notiz "
        "neben der Bande gibt den molaren Extinktionskoeffizienten im Maximum an, #13 Liter pro Mol "
        "und Zentimeter, die Schichtdicke, #14 cm, und die daraus folgende Konzentration, A "
        "geteilt durch das Produkt aus Epsilon und L, #15 Mikromol pro Liter."),
    # s221-fig1-alt (133 characters)
    "s221-fig1-alt": (
        "Niveauschemata von Absorption, stimulierter und spontaner Emission zwischen zwei Niveaus "
        "sowie von Rayleigh- und Raman-Streuung."),
    # s221-fig1-long (792 characters)
    "s221-fig1-long": (
        "Obere Reihe, drei Felder mit einem unteren und einem oberen Niveau. Absorption: Ein "
        "gewellter Photonenpfeil kommt herein, und ein durchgezogener Pfeil zeigt vom unteren zum "
        "oberen Niveau hinauf. Stimulierte Emission: Ein Photon kommt herein, ein Pfeil zeigt nach "
        "unten, und zwei Photonen gehen hinaus. Spontane Emission: Kein Photon kommt herein; ein "
        "Pfeil zeigt nach unten, und ein Photon geht hinaus. Untere Reihe, zwei Felder mit einem "
        "tiefsten Niveau, einem ersten angeregten Niveau knapp darüber und einer gestrichelten "
        "Linie weit darüber, die kein Niveau des Moleküls ist. Rayleigh-Streuung: Ein Pfeil führt "
        "hinauf zur gestrichelten Linie, und ein gleich langer kehrt zum tiefsten Niveau zurück; "
        "einfallendes und austretendes Photon sind beide h nü. Raman-Streuung: Der Pfeil zurück "
        "nach unten endet auf dem ersten angeregten Niveau und ist daher kürzer, und das "
        "austretende Photon ist h nü minus Delta E, der Abstand der beiden tiefsten Niveaus."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch22_01_processes": [
        ("{upper}", "{oberes}"),
        ("{lower}", "{unteres}"),
        ("{Absorption}", "{Absorption}"),
        ("{Stimulated\\\\emission}", "{Stimulierte\\\\Emission}"),
        ("{Spontaneous\\\\emission}", "{Spontane\\\\Emission}"),
        ("{first\\\\excited}", "{erstes\\\\angeregtes}"),
        ("{lowest}", "{tiefstes}"),
        ("{Rayleigh scattering}", "{Rayleigh-Streuung}"),
        ("{Raman scattering}", "{Raman-Streuung}"),
    ],
}
TIKZ_KEEP = ["Absorption", "Rayleigh", "Raman"]   # English words that are also correct German in a TikZ label
