"""German strings for Section 9.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch09/ch09_03.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch09_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch09_03_nerve.pdf, ch09_03_nerve.svg
    #   as received: "$E_\\mathrm{Na^+}$, computed, +67 mV"
    "$E_\\mathrm{Na^+}$, computed, +#0 mV": "$E_\\mathrm{Na^+}$, berechnet, +#0 mV",
    #   as received: "Action-potential peak, typical, +40 mV"
    "Action-potential peak, typical, +#0 mV": "Maximum des Aktionspotentials, typisch, +#0 mV",
    #   as received: "Resting potential, typical, −70 mV"
    "Resting potential, typical, #0 mV": "Ruhepotential, typisch, #0 mV",
    #   as received: "$E_\\mathrm{K^+}$, computed, −98 mV"
    "$E_\\mathrm{K^+}$, computed, #0 mV": "$E_\\mathrm{K^+}$, berechnet, #0 mV",
    "Membrane potential, $E_\\mathrm{mem}$/mV": "Membranpotential, $E_\\mathrm{mem}$/mV",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch09_03_nerve.csv
    "Level": "Größe",
    "How obtained": "Herkunft",
    "Membrane potential/mV": "Membranpotential/mV",
    # ch09_03_nerve.csv (body)
    "Sodium ion equilibrium potential": "Gleichgewichtspotential des Natriumions",
    "computed, Nernst equation, #0 K": "berechnet, Nernst-Gleichung, #0 K",
    "Action-potential peak": "Maximum des Aktionspotentials",
    "typical value": "typischer Wert",
    "Resting potential": "Ruhepotential",
    "Potassium ion equilibrium potential": "Gleichgewichtspotential des Kaliumions",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s93-fig-alt (150 characters)
    # Diagram of a nerve cell's potentials on one axis: the resting potential lies near the
    # potassium ion level, the impulse peak near the sodium ion level.
    "s93-fig-alt": ("Potentiale einer Nervenzelle auf einer Achse: Ruhepotential nahe dem Gleichgewichtspotential des Kaliumions, "
        "Impulsmaximum nahe dem des Natriumions."),
    # s93-fig-long (568 characters)
    # numbers: #0=120, #1=90, #2=310, #3=67, #4=98, #5=70, #6=28, #7=40, #8=27
    # Four short horizontal bars on a vertical axis of membrane potential, inside relative to
    # outside, from minus #0 millivolts to plus #1 millivolts, with a dotted line at zero. Solid
    # bars are equilibrium potentials computed from the Nernst equation at #2 kelvin: the sodium
    # ion at plus #3 millivolts and the potassium ion at minus #4 millivolts. Dashed bars are
    # typical values: the resting potential at minus #5 millivolts, #6 millivolts above the
    # potassium ion level, and the peak of the action potential at plus #7 millivolts, #8
    # millivolts below the sodium ion level.
    "s93-fig-long": (
        "Vier kurze waagerechte Balken auf einer senkrechten Achse des Membranpotentials, innen relativ "
        "zu außen, von minus #0 Millivolt bis plus #1 Millivolt, mit einer gepunkteten Linie bei null. "
        "Durchgezogene Balken sind Gleichgewichtspotentiale, berechnet aus der Nernst-Gleichung bei #2 "
        "Kelvin: das des Natriumions bei plus #3 Millivolt und das des Kaliumions bei minus #4 Millivolt. "
        "Gestrichelte Balken sind typische Werte: das Ruhepotential bei minus #5 Millivolt, also #6 "
        "Millivolt über dem Wert des Kaliumions, und das Maximum des Aktionspotentials bei plus #7 "
        "Millivolt, also #8 Millivolt unter dem Wert des Natriumions."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

