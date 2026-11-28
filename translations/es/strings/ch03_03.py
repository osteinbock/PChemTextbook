"""Spanish strings for Section 3.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch03/ch03_03.py. Filled by the translator of Chapter 3 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch03_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch03_03_dsc.pdf, ch03_03_dsc.svg
    "shaded area\n= $\\Delta_\\mathrm{unf}H$": "área sombreada\n= $\\Delta_\\mathrm{unf}H$",
    "native": "nativa",
    "unfolded": "desplegada",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    "Excess heat capacity/(kJ K$^{-1}$ mol$^{-1}$)":
        "Capacidad calorífica de exceso/\n(kJ K$^{-1}$ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$\\Delta_\\mathrm{unf}C_p$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch03_03_dsc.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Excess heat capacity/(kJ K-1 mol-1)": "Capacidad calorífica de exceso/(kJ K-1 mol-1)",
    "Baseline/(kJ K-1 mol-1)": "Línea base/(kJ K-1 mol-1)",
    "Fraction unfolded": "Fracción de proteína desplegada",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s33-lys-nlabs (3 characters)
    "s33-lys-nlabs": "seis",  # auto from "six": check the grammar in context
    # s33-fig-dsc-alt (133 characters)
    # numbers: #0=335
    # Graph of excess heat capacity of lysozyme against temperature: a tall peak near #0 K, with
    # the baseline after it higher than before.
    "s33-fig-dsc-alt": (
        'Capacidad calorífica de exceso de la lisozima en función de la temperatura: un pico alto cerca de #0 K y una línea base más alta tras él.'),
    # s33-fig-dsc-long (752 characters)
    # numbers: #0=315, #1=355, #2=−5, #3=70, #4=336, #5=62, #6=9.2, #7=57, #8=7.1, #9=460
    # The horizontal axis shows temperature from #0 to #1 K, the vertical axis the excess heat
    # capacity of the protein from #2 to #3 kJ per kelvin per mole. Below the transition the
    # solid curve lies on the native baseline at zero. It rises into a peak at #4 K, about #5 kJ
    # per kelvin per mole above the native baseline, and falls back to the unfolded baseline, #6
    # kJ per kelvin per mole above the native one; a double arrow marks this step. A dashed
    # curve rises from the native to the unfolded baseline in step with the fraction of unfolded
    # protein. Above the dashed curve the peak is #7 kJ per kelvin per mole high and about #8 K
    # wide at half height. The shaded area between the solid and the dashed curve is #9 kJ per
    # mole, the enthalpy of unfolding.
    "s33-fig-dsc-long": (
        'El eje horizontal representa la temperatura, de #0 a #1 K, y el eje vertical, la capacidad calorífica de exceso de la proteína, de #2 a #3 kJ por kelvin y por mol. Por debajo de la transición, la curva continua está sobre la línea base nativa, en cero. Sube hasta un pico a #4 K, unos #5 kJ por kelvin y por mol por encima de la línea base nativa, y vuelve a bajar hasta la línea base desplegada, #6 kJ por kelvin y por mol por encima de la nativa; una flecha doble marca este escalón. Una curva discontinua sube de la línea base nativa a la desplegada siguiendo la fracción de proteína desplegada. Por encima de la curva discontinua, el pico tiene una altura de #7 kJ por kelvin y por mol y una anchura de unos #8 K a media altura. El área sombreada entre la curva continua y la discontinua es de #9 kJ por mol, la entalpía de desplegamiento.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch03_03_bomb": [
        ("{stirrer}", "{agitador}"),
        ("{thermometer}", "{termómetro}"),
        ("{ignition leads}", "{cables de ignición}"),
        ("{insulating jacket}", "{camisa aislante}"),
        ("{water bath}", "{baño de agua}"),
        ("{screw cap}", "{tapa roscada}"),
        ("{steel bomb}", "{bomba de acero}"),
        ("{oxygen under pressure}", "{oxígeno a presión}"),
        ("{ignition wire}", "{hilo de ignición}"),
        ("{sample in crucible}", "{muestra en el crisol}"),
        # no English words (stay unless you add them):
        #   "{M}"
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

