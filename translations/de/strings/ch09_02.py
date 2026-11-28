"""German strings for Section 9.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch09/ch09_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch09_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch09_02_harned.pdf, ch09_02_harned.svg
    #   as received: "tangent at 298.15 K,\nslope −0.646 mV K$^{-1}$"
    "tangent at #0 K,\nslope #1 mV K$^{-1}$": "Tangente bei #0 K,\nSteigung #1 mV K$^{-1}$",
    # "measured": "gemessen",  (common.py)
    "fit": "Anpassung",
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    "Standard potential, $E$°/V": "Standardzellspannung, $E$°/V",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch09_02_harned.csv
    "Temperature/°C": "Temperatur/°C",
    # "Temperature/K": "Temperatur/K",  (common.py)
    "Standard potential, measured/V": "Standardzellspannung, gemessen/V",
    "Standard potential, fit/V": "Standardzellspannung, Anpassung/V",
    "Tangent at #0 K/V": "Tangente bei #0 K/V",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s92-fig-alt (130 characters)
    # Graph of the standard potential of the hydrogen–silver chloride cell against temperature:
    # it falls steadily as the cell is warmed.
    "s92-fig-alt": ("Diagramm der Standardzellspannung der Wasserstoff-Silberchlorid-Zelle gegen die "
        "Temperatur: Sie nimmt beim Erwärmen durchweg ab."),
    # s92-fig-long (718 characters)
    # numbers: #0=265, #1=375, #2=0.155, #3=0.245, #4=17, #5=0.2366, #6=273, #7=0.1651, #8=368,
    # #9=273, #10=363, #11=−0.49, #12=−0.96, #13=368, #14=298.15, #15=0.22234, #16=−0.646,
    # #17=285, #18=315
    # The horizontal axis shows the temperature from #0 to #1 kelvin, the vertical axis the
    # standard potential from #2 to #3 V. #4 measured points (open circles) run from #5 V at #6
    # kelvin down to #7 V at #8 kelvin. A solid fit curve, drawn from #9 to #10 kelvin, passes
    # through all the points it spans and bends downward, its slope steepening from #11 to #12
    # mV per kelvin; the last point, at #13 kelvin, lies beyond its end. The point at #14
    # kelvin, #15 V, is filled, and a dashed straight line touches the curve there with a slope
    # of #16 mV per kelvin. The tangent and the curve stay within about a millivolt of each
    # other between #17 and #18 kelvin and separate at the ends of the range.
    "s92-fig-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 Kelvin, die senkrechte Achse die "
        "Standardzellspannung von #2 bis #3 V. Die #4 gemessenen Punkte (offene Kreise) fallen von #5 V "
        "bei #6 Kelvin auf #7 V bei #8 Kelvin. Eine durchgezogene Anpassungskurve, gezeichnet von #9 bis "
        "#10 Kelvin, geht durch alle Punkte, die sie überspannt, und biegt sich nach unten; ihre Steigung "
        "wird dabei steiler, von #11 auf #12 mV pro Kelvin; der letzte Punkt, bei #13 Kelvin, liegt "
        "jenseits ihres Endes. Der Punkt bei #14 Kelvin mit #15 V ist gefüllt, und eine gestrichelte "
        "Gerade berührt die Kurve dort mit einer Steigung von #16 mV pro Kelvin. Tangente und Kurve "
        "liegen zwischen #17 und #18 Kelvin höchstens etwa ein Millivolt auseinander und trennen sich an "
        "den Enden des Bereichs."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

