"""German strings for Section 17.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch17/ch17_01.py; filled by the Chapter 17 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch17_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch17_01_veff.pdf, ch17_01_veff.svg
    #   as received: "$l$ = 0 (Coulomb term)"
    "$l$ = #0 (Coulomb term)": "$l$ = #0 (Coulomb-Term)",
    #   as received: "centrifugal term, $l$ = 1"
    "centrifugal term, $l$ = #0": "Zentrifugalterm, $l$ = #0",
    # "Distance from the nucleus, $r$/$a_0$": "Abstand vom Kern, $r$/$a_0$",  (common.py)
    "Effective potential, $V_\\mathrm{eff}$/eV": "Effektives Potential, $V_\\mathrm{eff}$/eV",
    # ch17_01_levels.pdf, ch17_01_levels.svg
    "Lyman series\n(ultraviolet)": "Lyman-Serie\n(ultraviolett)",
    "Balmer series\n(visible and\nnear ultraviolet)": "Balmer-Serie\n(sichtbar und\nnahes Ultraviolett)",
    # "Energy, $E$/eV": "Energie, $E$/eV",  (common.py)
    "visible": "sichtbar",
    "Lyman": "Lyman",
    "Balmer": "Balmer",
    "Wavelength in vacuum, $\\lambda$/nm": "Vakuumwellenlänge, $\\lambda$/nm",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$l$ = 1", "$l$ = 2", "$n$ = 1", "$n$ = 2", "$n$ = 3", "$n$ = 4", "$n$ = 5, 6, …", "$n$ =
#   ∞", "121.6 nm", "102.6 nm", "97.3 nm", "656.5 nm", "486.3 nm", "434.2 nm", "410.3 nm",
#   "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch17_01_levels.csv
    "Line": "Linie",
    "Upper level n2": "Oberes Niveau n2",
    "Lower level n1": "Unteres Niveau n1",
    "Upper energy/eV": "Energie oben/eV",
    "Lower energy/eV": "Energie unten/eV",
    "Vacuum wavelength/nm": "Vakuumwellenlänge/nm",
    # ch17_01_levels.csv (body)
    "Lyman alpha": "Lyman-Alpha",
    "Lyman beta": "Lyman-Beta",
    "Lyman gamma": "Lyman-Gamma",
    "Balmer alpha": "Balmer-Alpha",
    "Balmer beta": "Balmer-Beta",
    "Balmer gamma": "Balmer-Gamma",
    "Balmer delta": "Balmer-Delta",
    "Lyman limit": "Grenze der Lyman-Serie",
    "Balmer limit": "Grenze der Balmer-Serie",
    # ch17_01_veff.csv
    "Distance, r/a0": "Abstand, r/a0",
    "Effective potential, l = #0 (Coulomb term)/eV": "Effektives Potential, l = #0 (Coulomb-Term)/eV",
    "Effective potential, l = 1/eV": "Effektives Potential, l = 1/eV",
    "Effective potential, l = 2/eV": "Effektives Potential, l = 2/eV",
    "Centrifugal term, l = 1/eV": "Zentrifugalterm, l = 1/eV",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s171-f1-alt (146 characters)
    "s171-f1-alt": "Effektives Potential des Wasserstoffs gegen den Abstand: Für l = #0 und #1 "
                   "macht der Zentrifugalterm die Mulde flacher und rückt sie nach außen.",
    # s171-f1-long (794 characters)
    "s171-f1-long": "Die waagerechte Achse ist der Abstand r vom Kern in Bohrschen Radien, #0 bis "
                    "#1, die senkrechte Achse das effektive Potential in Elektronenvolt, #2 bis "
                    "#3; eine gepunktete Linie markiert null. Die durchgezogene Kurve für l = #4, "
                    "der Coulomb-Term allein, tritt bei etwa #5 Bohrschen Radien von unten in das "
                    "Diagramm ein (bei einem Bohrschen Radius beträgt sie #6 Elektronenvolt, "
                    "unterhalb des dargestellten Bereichs) und steigt weit draußen gegen null an. "
                    "Die gepunktete Kurve ist der Zentrifugalterm für l = #7, positiv und steil "
                    "bei kleinem r. Ihre Summe, die gestrichelte Kurve für l = #8, schneidet die "
                    "Null bei einem Bohrschen Radius und hat ihr Minimum, #9 Elektronenvolt, bei "
                    "zwei Bohrschen Radien. Die strichpunktierte Kurve für l = #10 schneidet die "
                    "Null bei drei Bohrschen Radien und hat ein flacheres Minimum, #11 "
                    "Elektronenvolt, bei sechs Bohrschen Radien. Weit vom Kern entfernt nähern sich "
                    "alle drei Kurven der Null von unten.",
    # s171-f2-alt (149 characters)
    "s171-f2-alt": "Energieniveaus des Wasserstoffs: Sie rücken nach null zusammen; Linien, die "
                   "auf n = #0 enden, sind ultraviolett, die ersten auf n = #1 sichtbar.",
    # s171-f2-long (807 characters)
    "s171-f2-long": "Teilbild (a) ist eine senkrechte Energieachse in Elektronenvolt von etwa #0 "
                    "bis #1, mit den berechneten Niveaus als waagerechten Linien: n = #2 bei #3, "
                    "n = #4 bei #5 und n = #6 bei #7 Elektronenvolt, dann n = #8, #9 und #10, die "
                    "zur gepunkteten Linie bei null zusammenrücken, der Ionisierungsgrenze. Drei "
                    "lange Pfeile führen hinab nach n = #11 (die Lyman-Serie, beschriftet mit #12, "
                    "#13 und #14 Nanometern), vier kurze hinab nach n = #15 (die Balmer-Serie, "
                    "beschriftet mit #16, #17, #18 und #19 Nanometern). Teilbild (b) ist eine "
                    "Wellenlängenachse von #20 bis #21 Nanometern, mit schattiertem sichtbarem "
                    "Bereich, #22 bis #23 Nanometer. Die Lyman-Linien drängen sich zwischen #24 "
                    "und #25 Nanometern, im Ultravioletten. Die Balmer-Linien reichen von #26 "
                    "Nanometern bis zu ihrer Grenze bei #27 Nanometern; die ersten sieben liegen "
                    "im Sichtbaren, die übrigen im nahen Ultraviolett.",
    # s171-f2-nvis-w (5 characters): "die ersten sieben von ihnen", "die ersten sieben der ..."
    "s171-f2-nvis-w": "sieben",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
