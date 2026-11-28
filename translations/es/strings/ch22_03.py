"""Spanish strings for Section 22.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch22/ch22_03.py; Spanish by the Chapter 22 translator (es_tr22), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch22_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_03_morse.pdf, ch22_03_morse.svg
    "Morse limit": "límite de Morse",
    "Bond length, $r$/pm": "Longitud de enlace, $r$/pm",
    "Energy above the minimum, $E$/eV": "Energía sobre el mínimo, $E$/eV",
    "harmonic": "armónico",
    # ch22_03_birge.pdf, ch22_03_birge.svg
    "area under the line\n≈ $D_0/hc$": "área bajo la recta\n≈ $D_0/hc$",
    "spacings, from a fit\nto the measured levels": "separaciones, de un ajuste\na los niveles medidos",
    "straight line,\nextended": "recta,\nprolongada",
    #   as received: "zero at 66.0"
    "zero at #0": "cero en #0",
    "Level spacing, ΔG̃($v$ + ½)/cm$^{-1}$": "Separación entre niveles,\nΔG̃($v$ + ½)/cm$^{-1}$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$v$ = 0", "$D_\\mathrm{e}$", "$D_0$", "$v$ + ½"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch22_03_birge.csv
    "Spacing from the fit to measured levels, ΔG̃/cm⁻¹":
        "Separación según el ajuste a los niveles medidos, ΔG̃/cm⁻¹",
    "Fitted straight line/cm⁻¹": "Recta ajustada/cm⁻¹",
    # ch22_03_morse.csv
    "Level v": "Nivel v",
    "Morse level E/eV": "Nivel de Morse E/eV",
    "Inner turning point r/pm": "Punto de retorno interior r/pm",
    "Outer turning point r/pm": "Punto de retorno exterior r/pm",
    "Harmonic level E/eV": "Nivel armónico E/eV",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # table column "Infrared" (does the vibration absorb infrared light?)
    "s223-tab-hf-ir": "sí",
    "s223-tab-hcl-ir": "sí",
    "s223-tab-hbr-ir": "sí",
    "s223-tab-co-ir": "sí",
    "s223-tab-n2-ir": "no",
    "s223-tab-o2-ir": "no",
    "s223-tab-cl2-ir": "no",
    # s223-fig1-alt (152 characters)
    # Graph of the Morse well of HCl with its vibrational levels, which crowd together toward
    # the dissociation limit, beside an evenly spaced harmonic ladder.
    "s223-fig1-alt":
        "Gráfica del pozo de Morse del cloruro de hidrógeno: sus niveles se apiñan hacia el límite "
        "de disociación; al lado, una escalera armónica uniforme.",
    # s223-fig1-long (751 characters)
    # numbers: #0=60, #1=400, #2=0, #3=6, #4=127.46, #5=5.250, #6=0, #7=27, #8=0.358, #9=0.017,
    # #10=0, #11=5.066, #12=16, #13=0.371
    "s223-fig1-long":
        "El panel principal representa la longitud de enlace r, de #0 a #1 pm, en horizontal, y la "
        "energía sobre el fondo del pozo, de #2 a #3 eV, en vertical. La curva continua de Morse "
        "tiene su mínimo en #4 pm, sube de forma pronunciada a longitudes de enlace cortas y se "
        "aplana hacia una línea punteada situada en #5 eV, el límite de disociación de este pozo de "
        "Morse. Unas líneas horizontales entre los puntos de retorno, o hasta el borde de la "
        "gráfica, marcan los niveles de v = #6 a v = #7, cuyas separaciones se reducen desde #8 eV, "
        "en el fondo, hasta #9 eV, cerca de la parte superior. Unas flechas marcan la profundidad "
        "del pozo, De, desde el mínimo hasta el límite, y la energía de disociación, D0, desde "
        "v = #10 hasta el límite: #11 eV. Un panel estrecho muestra la escalera armónica "
        "con el mismo número de onda armónico: #12 líneas discontinuas, separadas por #13 eV, que "
        "continúan más allá del límite.",
    # s223-fig2-alt (149 characters)
    # Graph of chlorine's level spacing against v + ½: the spacings fall nearly in a straight
    # line whose extended area is close to the dissociation energy.
    "s223-fig2-alt":
        "Separación entre niveles del cloro en función de v + ½: casi una recta, cuya "
        "prolongación encierra un área cercana a la energía de disociación.",
    # s223-fig2-long (675 characters)
    # numbers: #0=0, #1=84, #2=0, #3=650, #4=0.5, #5=39.5, #6=554.35, #7=182.78, #8=589.79,
    # #9=8.932, #10=66.0, #11=19,470, #12=20,000
    "s223-fig2-long":
        "El eje horizontal representa v + ½, de #0 a #1, y el eje vertical, la separación entre "
        "niveles vibracionales vecinos del cloro, en centímetros recíprocos, de #2 a #3. Cuarenta "
        "puntos, para v + ½ desde #4 hasta #5, bajan desde #6 hasta #7 centímetros recíprocos a lo "
        "largo de una curva que se dobla ligeramente hacia abajo. Una recta discontinua ajustada a "
        "los cuarenta puntos empieza en #8 centímetros recíprocos sobre el eje vertical, baja #9 por "
        "unidad de v y, prolongada más allá del último punto, llega a cero en v + ½ = #10. El "
        "triángulo sombreado bajo la recta tiene un área de #11 centímetros recíprocos, la "
        "estimación de la energía de disociación D0 dividida por hc, frente a #12 según la "
        "termoquímica.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
