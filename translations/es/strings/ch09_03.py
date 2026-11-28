"""Spanish strings for Section 9.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch09/ch09_03.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch09_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch09_03_nerve.pdf, ch09_03_nerve.svg
    #   as received: "$E_\\mathrm{Na^+}$, computed, +67 mV"
    "$E_\\mathrm{Na^+}$, computed, +#0 mV": "$E_\\mathrm{Na^+}$, calculado, +#0 mV",
    #   as received: "Action-potential peak, typical, +40 mV"
    "Action-potential peak, typical, +#0 mV": "Máximo del potencial de acción, típico, +#0 mV",
    #   as received: "Resting potential, typical, −70 mV"
    "Resting potential, typical, #0 mV": "Potencial de reposo, típico, #0 mV",
    #   as received: "$E_\\mathrm{K^+}$, computed, −98 mV"
    "$E_\\mathrm{K^+}$, computed, #0 mV": "$E_\\mathrm{K^+}$, calculado, #0 mV",
    "Membrane potential, $E_\\mathrm{mem}$/mV": "Potencial de membrana, $E_\\mathrm{mem}$/mV",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch09_03_nerve.csv
    "Level": "Nivel",
    "How obtained": "Cómo se obtuvo",
    "Membrane potential/mV": "Potencial de membrana/mV",
    # ch09_03_nerve.csv (body)
    "Sodium ion equilibrium potential": "Potencial de equilibrio del ion sodio",
    "computed, Nernst equation, #0 K": "calculado, ecuación de Nernst, #0 K",
    "Action-potential peak": "Máximo del potencial de acción",
    "typical value": "valor típico",
    "Resting potential": "Potencial de reposo",
    "Potassium ion equilibrium potential": "Potencial de equilibrio del ion potasio",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s93-fig-alt (150 characters)
    # Diagram of a nerve cell's potentials on one axis: the resting potential lies near the
    # potassium ion level, the impulse peak near the sodium ion level.
    "s93-fig-alt": (
        'Diagrama de potenciales de una neurona en un eje: el de reposo queda cerca de la barra del potasio, y el máximo del impulso, cerca de la del sodio.'),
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
        'Cuatro barras horizontales cortas sobre un eje vertical de potencial de membrana, el del interior respecto del exterior, desde menos #0 milivolts hasta más #1 milivolts, con una línea punteada en cero. '
        'Las barras continuas son potenciales de equilibrio calculados con la ecuación de Nernst a #2 kelvin: el del ion sodio, en más #3 milivolts, y el del ion potasio, en menos #4 milivolts. '
        'Las barras discontinuas son valores típicos: el potencial de reposo, en menos #5 milivolts, #6 milivolts por encima del potencial de equilibrio del ion potasio, y el máximo del potencial de acción, en más #7 milivolts, #8 milivolts por debajo del potencial de equilibrio del ion sodio.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

