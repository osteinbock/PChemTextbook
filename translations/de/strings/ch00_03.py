"""German strings for Section 0.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch00/ch00_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch00_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch00_03_pressure.pdf, ch00_03_pressure.svg
    #   as received: "1.1 km: 1 percent low"
    "#0 km: #1 percent low": "#0 km: #1 Prozent zu niedrig",
    "standard\natmosphere": "Standard-\natmosphäre",
    "exponential": "exponentiell",
    "straight line": "Gerade",
    "Altitude, $h$/km": "Höhe, $h$/km",
    # "Pressure, $p$/bar": "Druck, $p$/bar",  (common.py)
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch00_03_pressure.csv
    "Altitude/km": "Höhe/km",
    "Pressure, exponential/bar": "Druck, exponentiell/bar",
    "Pressure, straight line/bar": "Druck, Gerade/bar",
    "Pressure, standard atmosphere/bar": "Druck, Standardatmosphäre/bar",
    "Marker": "Markierung",
    # ch00_03_pressure.csv (body)
    "open circle, straight line #0 percent low": "offener Kreis, Gerade #0 Prozent zu niedrig",
    "square, U.S. Standard Atmosphere": "Quadrat, US-Standardatmosphäre",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s03-fr-date (16 characters)
    # numbers: #0=7, #1=1773
    "s03-fr-date": "#0. November #1",  # auto from "November 7, 1773": check the grammar in context
    # s03-po-date (16 characters)
    # numbers: #0=10, #1=1891
    "s03-po-date": "#0. Januar #1",  # auto from "January 10, 1891": check the grammar in context
    # s03-po-nature (14 characters)
    # numbers: #0=12, #1=1891
    "s03-po-nature": "#0. März #1",  # auto from "March 12, 1891": check the grammar in context
    # s03-fe-miles (3 characters)
    "s03-fe-miles": "zehn",  # auto from "ten": check the grammar in context
    # s03-fig-alt (140 characters)
    # numbers: #0=1, #1=1.1
    # Graph of air pressure against altitude: near the ground the exponential and its straight
    # line agree; the line falls #0 percent low at #1 km.
    "s03-fig-alt": "Diagramm des Luftdrucks gegen die Höhe: Nahe am Boden stimmen Exponentialfunktion und Gerade überein; bei #1 km liegt die Gerade #0 Prozent zu niedrig.",
    # s03-fig-long (614 characters)
    # numbers: #0=0, #1=3, #2=0.6, #3=1.05, #4=1.013, #5=288.15, #6=0.710, #7=3, #8=0.653,
    # #9=1.1, #10=0.876, #11=1, #12=1600, #13=0.835, #14=0.838
    # Two curves on an altitude axis from #0 to #1 km and a pressure axis from #2 to #3 bar.
    # Both start at #4 bar at the ground. The exponential pressure of an isothermal atmosphere
    # at #5 K, a solid line, bends gently upward as it falls and reaches #6 bar at #7 km. Its
    # straight-line approximation, a dashed line, falls at a constant slope and reaches #8 bar
    # there. An open circle on the dashed line at #9 km, #10 bar, marks where the straight line
    # lies #11 percent below the exponential. A filled square at #12 m marks the U.S. Standard
    # Atmosphere, #13 bar, slightly below the exponential at #14 bar.
    "s03-fig-long": ("Zwei Kurven auf einer Höhenachse von #0 bis #1 km und einer Druckachse von #2 bis #3 bar. Beide "
        "beginnen am Boden bei #4 bar. Der exponentielle Druck einer isothermen Atmosphäre bei #5 K, eine durchgezogene "
        "Linie, krümmt sich beim Fallen leicht nach oben und erreicht bei #7 km den Wert #6 bar. Ihre lineare Näherung, "
        "eine gestrichelte Linie, fällt mit konstanter Steigung und erreicht dort #8 bar. Ein offener Kreis auf der "
        "gestrichelten Linie bei #9 km und #10 bar markiert, wo die Gerade #11 Prozent unter der Exponentialfunktion "
        "liegt. Ein gefülltes Quadrat bei #12 m markiert die US-Standardatmosphäre, #13 bar, etwas unter der "
        "Exponentialfunktion mit #14 bar."),
    # s03-sq-ratio (4 characters)
    "s03-sq-ratio": "vier",  # auto from "four": check the grammar in context
    # s03-c2-k1 (3 characters)
    "s03-c2-k1": "eins",  # auto from "one": check the grammar in context
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

