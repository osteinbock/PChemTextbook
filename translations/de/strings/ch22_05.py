"""German strings for Section 22.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch22/ch22_05.py; filled by the Chapter 22 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch22_05
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_05_earth.pdf, ch22_05_earth.svg
    #   as received: "CO$_2$ bend, 667 cm$^{-1}$"
    "CO$_2$ bend, #0 cm$^{-1}$":
        # B15 (book build): two lines, clear of the 2349 line
        ("CO$_2$-Deformations-\nschwingung, #0 cm$^{-1}$",
         {"fontsize": 6.5, "linespacing": 1.0, "dy": -0.006}),
    #   as received: "CO$_2$ antisymmetric\nstretch, 2349 cm$^{-1}$"
    "CO$_2$ antisymmetric\nstretch, #0 cm$^{-1}$":
        ("CO$_2$, antisymmetrische\nValenzschwingung,\n#0 cm$^{-1}$", {"fontsize": 7}),
    #   as received: "surface, 288 K"
    "surface, #0 K": "Oberfläche, #0 K",
    #   as received: "air,\n217 K"
    "air,\n#0 K": "Luft,\n#0 K",
    # "Wavenumber, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$": "Wellenzahl, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",  (common.py)
    "Emitted power per area and\nwavenumber/(W m$^{-2}$ cm)":
        "Abgestrahlte Leistung pro Fläche\nund Wellenzahl/(W m$^{-2}$ cm)",
    # ch22_05_modes.pdf, ch22_05_modes.svg
    "$\\tilde{\\mathcal{\\nu}}_{1}$ symmetric stretch\n#0 cm$^{-1}$, infrared and Raman":
        ("$\\tilde{\\mathcal{\\nu}}_{1}$ symmetrische\nValenzschwingung\n#0 cm$^{-1}$, IR und Raman",
         {"fontsize": 6}),
    "$\\tilde{\\mathcal{\\nu}}_{2}$ bend\n#0 cm$^{-1}$, infrared and Raman":
        ("$\\tilde{\\mathcal{\\nu}}_{2}$ Deformationsschwingung\n#0 cm$^{-1}$, IR und Raman",
         {"fontsize": 6}),
    "$\\tilde{\\mathcal{\\nu}}_{3}$ antisymmetric stretch\n#0 cm$^{-1}$, infrared and Raman":
        ("$\\tilde{\\mathcal{\\nu}}_{3}$ antisymmetrische\nValenzschwingung\n#0 cm$^{-1}$, IR und Raman",
         {"fontsize": 6}),
    "$\\tilde{\\mathcal{\\nu}}_{1}$ symmetric stretch\n#0 cm$^{-1}$, Raman only":
        ("$\\tilde{\\mathcal{\\nu}}_{1}$ symmetrische\nValenzschwingung\n#0 cm$^{-1}$, nur Raman",
         {"fontsize": 6}),
    "$\\tilde{\\mathcal{\\nu}}_{2}$ bend (one of a pair)\n#0 cm$^{-1}$, infrared only":
        ("$\\tilde{\\mathcal{\\nu}}_{2}$ Deformationsschwingung\n(eine von zwei)\n#0 cm$^{-1}$, nur IR",
         {"fontsize": 6}),
    "$\\tilde{\\mathcal{\\nu}}_{3}$ antisymmetric stretch\n#0 cm$^{-1}$, infrared only":
        ("$\\tilde{\\mathcal{\\nu}}_{3}$ antisymmetrische\nValenzschwingung\n#0 cm$^{-1}$, nur IR",
         {"fontsize": 6}),
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "H$_2$O", "O", "H", "CO$_2$", "C"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch22_05_earth.csv
    "Wavenumber/cm-1": "Wellenzahl/cm-1",
    "Blackbody at #0 K/(W m-2 cm)": "Schwarzer Körper bei #0 K/(W m-2 cm)",
    # ch22_05_modes.csv
    # "Molecule": "Molekül",  (common.py)
    "Mode": "Normalschwingung",
    "Measured wavenumber/cm-1": "Gemessene Wellenzahl/cm-1",
    "Atom": "Atom",
    "Horizontal displacement (normalized)": "Waagerechte Auslenkung (normiert)",
    "Vertical displacement (normalized)": "Senkrechte Auslenkung (normiert)",
    # ch22_05_modes.csv (body)
    "symmetric stretch": "symmetrische Valenzschwingung",
    "bend": "Deformationsschwingung",
    "antisymmetric stretch": "antisymmetrische Valenzschwingung",
    "bend (one of a pair)": "Deformationsschwingung (eine von zwei)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s225-fig2-alt (134 characters)
    # numbers: #0=667, #1=217, #2=0.33, #3=288
    "s225-fig2-alt": (
        "Schwarzkörperemission gegen die Wellenzahl: Bei der CO₂-Deformationsschwingung, "
        "#0 cm⁻¹, strahlt Luft bei #1 K das #2-Fache der Oberfläche bei #3 K ab."),
    # s225-fig2-long (754 characters)
    # numbers: #0=0, #1=3000, #2=0, #3=0.5, #4=288, #5=0.43, #6=565, #7=2000, #8=217, #9=11,
    # #10=426, #11=667, #12=0.41, #13=0.13, #14=0.33, #15=2349
    "s225-fig2-long": (
        "Die waagerechte Achse zeigt die Wellenzahl von #0 bis #1 reziproken Zentimetern, die "
        "senkrechte Achse die abgestrahlte Leistung pro Quadratmeter und pro reziprokem Zentimeter, "
        "von #2 bis #3 Watt. Die durchgezogene Kurve für einen schwarzen Körper bei #4 K, der "
        "mittleren Temperatur der Erdoberfläche, steigt von null auf ein Maximum von #5 bei #6 "
        "reziproken Zentimetern und fällt oberhalb von #7 fast auf null. Die gestrichelte Kurve für "
        "einen schwarzen Körper bei #8 K, der Temperatur der Luft in #9 km Höhe, liegt überall "
        "darunter und hat ihr Maximum bei #10 reziproken Zentimetern. Eine gepunktete senkrechte "
        "Linie markiert die Deformationsschwingung des Kohlenstoffdioxids bei #11 reziproken "
        "Zentimetern, wo die beiden Kurven die Werte #12 und #13 erreichen, ein Verhältnis von #14. "
        "Eine zweite Linie markiert die antisymmetrische Valenzschwingung bei #15, wo beide Kurven "
        "nahe bei null liegen."),
    # s225-fig1-alt (111 characters)
    "s225-fig1-alt": (
        "Zeichnungen der drei Schwingungen von Wasser und der drei von Kohlenstoffdioxid, mit "
        "Pfeilen für die Bewegung jedes Atoms."),
    # s225-fig1-long (959 characters)
    # numbers: #0=5, #1=3657, #2=0.07, #3=1595, #4=0.10, #5=3756, #6=0.1, #7=1333, #8=667,
    # #9=0.38, #10=2349, #11=0.38
    "s225-fig1-long": (
        "Wasser, gewinkelt, links; Kohlenstoffdioxid, linear, rechts; Zeilen: symmetrische "
        "Valenzschwingung, Deformationsschwingung, antisymmetrische Valenzschwingung. Die drei des "
        "Wassers sind IR- und Raman-aktiv; seine Sauerstoffpfeile sind um den Faktor #0 vergrößert. "
        "Symmetrische Valenzschwingung, #1 reziproke Zentimeter: Beide Wasserstoffatome bewegen "
        "sich entlang ihrer Bindungen nach außen, der Sauerstoff etwa #2-mal so weit nach unten. "
        "Deformationsschwingung, #3: Beide Wasserstoffatome schwingen nach oben und innen und "
        "schließen den Winkel, der Sauerstoff bewegt sich #4-mal so weit nach unten. "
        "Antisymmetrische Valenzschwingung, #5: Ein Wasserstoffatom bewegt sich entlang seiner "
        "Bindung nach außen, das andere nach innen, der Sauerstoff seitwärts, etwa #6-mal so weit. "
        "Kohlenstoffdioxid (Pfeile der Valenzschwingungen über den Atomen). Symmetrische "
        "Valenzschwingung, #7, nur Raman: Beide Sauerstoffatome bewegen sich gleich weit nach "
        "außen, der Kohlenstoff ruht. Deformationsschwingung, #8, nur IR: Der Kohlenstoff bewegt "
        "sich nach oben, beide Sauerstoffatome nach unten, jedes #9-mal so weit; eine zweite "
        "Deformationsschwingung verläuft senkrecht zur Papierebene. Antisymmetrische "
        "Valenzschwingung, #10, nur IR: Der Kohlenstoff bewegt sich auf ein Sauerstoffatom zu, "
        "beide Sauerstoffatome in die Gegenrichtung, #11-mal so weit."),
    # s225-p4-b-list (70 characters)
    # numbers: #0=3681, #1=3000, #2=2960, #3=2844, #4=1477, #5=1455, #6=1345, #7=1165, #8=1060,
    # #9=1033
    "s225-p4-b-list": "#0, #1, #2, #3, #4 (zwei Schwingungen), #5, #6, #7, #8, #9",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
