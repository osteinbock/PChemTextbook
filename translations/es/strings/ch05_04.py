"""Spanish strings for Section 5.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch05/ch05_04.py. Filled by the translator of Chapter 5 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch05_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch05_04_phi.pdf, ch05_04_phi.svg
    "ideal gas": "gas ideal",
    "hydrogen": "hidrógeno",
    "nitrogen": "nitrógeno",
    "methane": "metano",
    "dashed, open symbols:\nfrom $B$ alone": "discontinuas, símbolos vacíos:\nsolo a partir de $B$",
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
    "Fugacity coefficient, $\\varphi$": "Coeficiente de fugacidad, $\\varphi$",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch05_04_phi.csv
    # "Pressure/bar": "Presión/bar",  (common.py)
    "Hydrogen, phi": "Hidrógeno, φ",
    "Hydrogen, phi from B": "Hidrógeno, φ a partir de B",
    "Nitrogen, phi": "Nitrógeno, φ",
    "Nitrogen, phi from B": "Nitrógeno, φ a partir de B",
    "Methane, phi": "Metano, φ",
    "Methane, phi from B": "Metano, φ a partir de B",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s54-fig-alt (144 characters)
    # numbers: #0=300, #1=1, #2=1, #3=1
    # Graph of fugacity coefficient against pressure at #0 K: methane falls below #1, hydrogen
    # rises above #2, and nitrogen stays near #3 before rising.
    "s54-fig-alt": (
        'Coeficiente de fugacidad en función de la presión a #0 K: el metano baja de #1, el '
        'hidrógeno supera #2 y el nitrógeno sigue cerca de #3 antes de subir.'),
    # s54-fig-long (841 characters)
    # numbers: #0=0, #1=600, #2=0.6, #3=1.6, #4=1, #5=25, #6=1, #7=1.45, #8=600, #9=0.9928,
    # #10=75, #11=1, #12=156, #13=1.28, #14=0.711, #15=375, #16=0.765, #17=100
    "s54-fig-long": (
        'El eje horizontal representa la presión, de #0 a #1 bar, y el eje vertical el coeficiente '
        'de fugacidad, de #2 a #3. Una línea punteada horizontal marca #4, el gas ideal. Cada curva '
        'continua une valores cada #5 bar, marcados con símbolos rellenos, y empieza en #6. El '
        'hidrógeno (círculos) sube, curvándose ligeramente hacia arriba, hasta #7, a #8 bar. El '
        'nitrógeno (cuadrados) baja solo hasta #9, cerca de #10 bar, cruza #11 cerca de #12 bar y '
        'llega a #13. El metano (triángulos) baja hasta #14, cerca de #15 bar, y vuelve a subir '
        'hasta #16. Una línea discontinua fina con símbolos vacíos de la misma forma da el valor de '
        'cada gas obtenido solo a partir del segundo coeficiente del virial. Sigue la curva continua '
        'a baja presión y después se separa de ella: para el metano queda muy por debajo de los '
        'datos por encima de unos #17 bar, para el nitrógeno sigue bajando despacio mientras los '
        'datos se curvan hacia arriba, y para el hidrógeno va ligeramente por debajo de los datos.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
