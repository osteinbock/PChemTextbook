"""Spanish strings for Section 3.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch03/ch03_02.py. Filled by the translator of Chapter 3 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch03_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch03_02_fuels.pdf, ch03_02_fuels.svg
    #   as received: "glucose, 53% O"
    "glucose, #0% O": "glucosa, #0 % O",
    #   as received: "methanol, 50% O"
    "methanol, #0% O": "metanol, #0 % O",
    #   as received: "ethanol, 35% O"
    "ethanol, #0% O": "etanol, #0 % O",
    #   as received: "tristearin (a fat), 11% O"
    "tristearin (a fat), #0% O": "triestearina (una grasa), #0 % O",
    #   as received: "octane, 0% O"
    "octane, #0% O": "octano, #0 % O",
    #   as received: "propane, 0% O"
    "propane, #0% O": "propano, #0 % O",
    #   as received: "methane, 0% O"
    "methane, #0% O": "metano, #0 % O",
    #   as received: "hydrogen, 0% O"
    "hydrogen, #0% O": "hidrógeno, #0 % O",
    "Energy released per gram, (−Δ$_\\mathrm{c}$$H$°/$M$)/(kJ g$^{-1}$)":
        "Energía liberada por gramo, (−Δ$_\\mathrm{c}$$H$°/$M$)/(kJ g$^{-1}$)",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch03_02_fuels.csv
    "Fuel or food": "Combustible o alimento",
    "Oxygen mass fraction/percent": "Fracción másica de oxígeno/por ciento",
    "Standard enthalpy of combustion/(kJ mol-1)": "Entalpía estándar de combustión/(kJ mol-1)",
    "Molar mass/(g mol-1)": "Masa molar/(g mol-1)",
    "Energy released per gram/(kJ g-1)": "Energía liberada por gramo/(kJ g-1)",
    # ch03_02_fuels.csv (body)
    "hydrogen": "hidrógeno",
    "methane": "metano",
    "propane": "propano",
    "octane": "octano",
    "tristearin (a fat)": "triestearina (una grasa)",
    "ethanol": "etanol",
    "methanol": "metanol",
    "glucose": "glucosa",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s32-fig-diag-alt (106 characters)
    # Enthalpy diagram: burning methane directly and going by way of the elements give the same
    # enthalpy change.
    "s32-fig-diag-alt": (
        'Diagrama de entalpías: quemar metano directamente o pasar por los elementos da la misma variación de entalpía.'),
    # s32-fig-diag-long (801 characters)
    # numbers: #0=74.9, #1=965.1, #2=74.9, #3=965.1, #4=890.2
    # Schematic with the levels drawn to scale on a vertical enthalpy axis. The top level, at
    # zero, holds the elements in their reference states, graphite, two moles of hydrogen and
    # two moles of oxygen. On the left, #0 kJ below it, lies the level of methane gas with two
    # moles of oxygen. On the right, #1 kJ below the elements, lies the level of carbon dioxide
    # gas with two moles of liquid water. A short dashed arrow rises from the methane level to
    # the elements, labeled plus #2 kJ per mole. A dashed arrow falls from the elements to the
    # products, labeled with the enthalpy of formation of carbon dioxide plus twice that of
    # liquid water, minus #3 kJ per mole. A solid arrow leads directly from the methane level
    # down to the products, labeled with the combustion enthalpy, minus #4 kJ per mole.
    "s32-fig-diag-long": (
        'Esquema con los niveles dibujados a escala sobre un eje vertical de entalpía. El nivel superior, en cero, corresponde a los elementos en sus estados de referencia: grafito, dos moles de hidrógeno y dos moles de oxígeno. A la izquierda, #0 kJ por debajo de él, está el nivel del metano gaseoso con dos moles de oxígeno. A la derecha, #1 kJ por debajo de los elementos, está el nivel del dióxido de carbono gaseoso con dos moles de agua líquida. Una flecha discontinua corta sube del nivel del metano a los elementos, rotulada con el valor más #2 kJ por mol. Una flecha discontinua baja de los elementos a los productos, rotulada con la entalpía de formación del dióxido de carbono más el doble de la del agua líquida, menos #3 kJ por mol. Una flecha continua baja directamente del nivel del metano a los productos, rotulada con la entalpía de combustión, menos #4 kJ por mol.'),
    # s32-fig-fuels-alt (129 characters)
    # Bar chart of energy released per gram on burning: hydrogen leads by far, and fuels that
    # already contain more oxygen release less.
    "s32-fig-fuels-alt": (
        'Diagrama de barras de la energía liberada por gramo al quemar: el hidrógeno va muy por delante, y los combustibles con más oxígeno liberan menos.'),
    # s32-fig-fuels-long (640 characters)
    # numbers: #0=0, #1=160, #2=0, #3=142, #4=0, #5=55.5, #6=0, #7=50.3, #8=0, #9=47.9, #10=11,
    # #11=40.2, #12=35, #13=29.7, #14=50, #15=22.6, #16=53, #17=15.6
    # Horizontal bars, one per substance, on an axis of energy released per gram from #0 to #1
    # kJ per gram, sorted from largest at the top to smallest at the bottom. Each label gives
    # the mass fraction of oxygen in the substance. Hydrogen, #2 percent oxygen, #3. Methane, #4
    # percent oxygen, #5. Propane, #6 percent oxygen, #7. Octane, #8 percent oxygen, #9.
    # Tristearin (a fat), #10 percent oxygen, #11. Ethanol, #12 percent oxygen, #13. Methanol,
    # #14 percent oxygen, #15. Glucose, #16 percent oxygen, #17. The four substances without
    # oxygen release the most per gram, and among the others the energy per gram falls as the
    # oxygen fraction rises.
    "s32-fig-fuels-long": (
        'Barras horizontales, una por sustancia, sobre un eje de energía liberada por gramo, de #0 a #1 kJ por gramo, ordenadas de la mayor, arriba, a la menor, abajo. Cada rótulo indica la fracción másica de oxígeno en la sustancia. Hidrógeno, #2 por ciento de oxígeno, #3. Metano, #4 por ciento de oxígeno, #5. Propano, #6 por ciento de oxígeno, #7. Octano, #8 por ciento de oxígeno, #9. Triestearina (una grasa), #10 por ciento de oxígeno, #11. Etanol, #12 por ciento de oxígeno, #13. Metanol, #14 por ciento de oxígeno, #15. Glucosa, #16 por ciento de oxígeno, #17. Las cuatro sustancias sin oxígeno son las que más liberan por gramo, y entre las demás la energía por gramo disminuye a medida que aumenta la fracción de oxígeno.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
# Spanish number forms of the script's value macros, for labels: \ESfrmYreac (-0.419), \ESfrmYprod (-5.400), \ESfrmHreac (74.9), \ESfrmHprod (965.1), \ESfrmHc (890.2)
TIKZ = {
    "ch03_02_route": [
        ("{C(graphite) + 2\\,H$_2$(g) + 2\\,O$_2$(g)}", "{C(grafito) + 2\\,H$_2$(g) + 2\\,O$_2$(g)}"),
        # Spanish number forms, so the comma edition prints 74,9 (2.1.1: the comma build stopped here)
        ("$+\\frmHreac$", "$+\\ESfrmHreac$"),
        ("$=-\\frmHprod$", "$=-\\ESfrmHprod$"),
        ("$=-\\frmHc$", "$=-\\ESfrmHc$"),
        # no English words (stay unless you add them):
        #   "{CH$_4$(g) + 2\\,O$_2$(g)}", "{CO$_2$(g) + 2\\,H$_2$O(l)}", "{$+\\frmHreac$ kJ
        #   mol$^{-1}$}",
        #   "{$\\Delta_\\mathrm{f}H\\std(\\mathrm{CO_2,g})$\\\\$+\\,2\\Delta_\\mathrm{f}H\\std(\\mathrm{H_2O,l})$\\\\\n
        #   $=-\\frmHprod$ kJ mol$^{-1}$}", "{$\\Delta_\\mathrm{c}H\\std$\\\\$=-\\frmHc$ kJ
        #   mol$^{-1}$}"
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

# Other files the script writes (not translated): figures\src\ch03_02_values.tex
