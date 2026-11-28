"""Spanish strings for Section 18.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch18/ch18_02.py. Filled by the translator of Chapter 18 (es_tr18), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch18_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch18_02_zeff.pdf, ch18_02_zeff.svg
    "measured energy": "energía medida",
    #   as received: "variational minimum\nat 27/16"
    "variational minimum\nat #0/#1": "mínimo variacional\nen #0/#1",
    #   as received: "first order\n($Z_\\mathrm{eff}=2$)"
    "first order\n($Z_\\mathrm{eff}=#0$)": "primer orden\n($Z_\\mathrm{eff}=#0$)",
    "Effective-charge parameter, $Z_\\mathrm{eff}$": "Parámetro de carga efectiva, $Z_\\mathrm{eff}$",
    "Energy, $E/E_\\mathrm{h}$": "Energía, $E/E_\\mathrm{h}$",
    # ch18_02_penetration.pdf, ch18_02_penetration.svg
    #   as received: "1s² core (× 0.1)"
    "1s² core (× #0)": "capa interna 1s² (× #0)",
    "2s inner maximum": "máximo interior del 2s",
    "Distance from the nucleus, $r/a_0$": "Distancia al núcleo, $r/a_0$",
    "Radial distribution, $a_0P(r)$": "Distribución radial, $a_0P(r)$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "2s", "2p"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch18_02_penetration.csv
    "a0 P(r), 1s² core (two electrons, unscaled)": "a0 P(r), capa interna 1s² (dos electrones, sin reescalar)",
    # ch18_02_zeff.csv
    "Effective-charge parameter Zeff": "Parámetro de carga efectiva Zeff",
    "Variational energy/Eh": "Energía variacional/Eh",
    "Measured energy/Eh": "Energía medida/Eh",
    # ch18_02_zeff.csv (body)
    "#0 (variational minimum, filled circle)": "#0 (mínimo variacional, círculo relleno)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s182-f1-alt (137 characters)
    # numbers: #0=1.69
    # Graph of the variational energy of helium against the effective-charge parameter: a curve with its
    # minimum near #0, above the measured energy line.
    "s182-f1-alt":
        "Energía variacional del helio en función del parámetro de carga efectiva: una curva con "
        "su mínimo cerca de #0, por encima de la energía medida.",
    # s182-f1-long (552 characters)
    # numbers: #0=1.2, #1=2.2, #2=−2.95, #3=−2.55, #4=−2.6100, #5=1.2, #6=−2.8477, #7=27, #8=16,
    # #9=1.6875, #10=−2.5850, #11=2.2, #12=2, #13=−2.7500, #14=−2.9034
    # The horizontal axis shows the effective-charge parameter from #0 to #1 and the vertical axis the
    # energy from #2 to #3 hartree. The solid curve is the variational energy computed from the
    # three averages of the text. It falls from #4 hartree at #5 to a minimum of #6 hartree at
    # #7/#8 = #9, marked with a filled circle, and rises again to #10 hartree at #11. An open
    # circle at an effective-charge parameter of #12 marks the first-order energy, #13 hartree. A dotted
    # horizontal line marks the measured energy, #14 hartree; the whole curve lies above it.
    "s182-f1-long":
        "El eje horizontal representa el parámetro de carga efectiva, de #0 a #1, y el eje vertical, la energía, de #2 a "
        "#3 hartrees. La curva continua es la energía variacional calculada a partir de los tres promedios del "
        "texto. Baja desde #4 hartrees, en #5, hasta un mínimo de #6 hartrees, en #7/#8 = #9, marcado con un "
        "círculo relleno, y vuelve a subir hasta #10 hartrees, en #11. Un círculo vacío en el valor "
        "#12 del parámetro de carga efectiva marca la energía de primer orden, #13 hartrees. Una línea horizontal punteada marca la energía "
        "medida, #14 hartrees; toda la curva queda por encima de ella.",
    # s182-f2-alt (118 characters)
    # Graph of radial distributions in a model of lithium: only the 2s curve has a small maximum
    # inside the shaded 1s² core.
    "s182-f2-alt":
        "Gráfica de distribuciones radiales en un modelo del litio: solo la curva 2s tiene un pequeño máximo "
        "dentro de la capa interna 1s² sombreada.",
    # s182-f2-long (820 characters)
    # numbers: #0=0, #1=14, #2=0, #3=0.31, #4=2.6875, #5=0.37, #6=90, #7=1.0, #8=1, #9=0.76,
    # #10=2, #11=5.2, #12=4.0, #13=3.4, #14=0.35
    # The horizontal axis shows the distance from the nucleus from #0 to #1 Bohr radii, the
    # vertical axis the radial distribution times the Bohr radius from #2 to #3. All curves are
    # computed from hydrogen-like functions. The dotted curve with the shaded area beneath it is
    # the 1s² core for a charge of #4, drawn at one tenth of its height; it peaks at #5 Bohr
    # radii and holds #6 percent of its two electrons within #7 Bohr radii. The solid 2s curve
    # and the dashed 2p curve are both for a charge of #8. The 2s curve has a small inner
    # maximum at #9 Bohr radii, inside the core, a node at #10 Bohr radii and its main maximum
    # at #11 Bohr radii. The 2p curve rises smoothly from zero to a single maximum at #12 Bohr
    # radii. Within the core radius the 2s electron has a probability of #13 percent, the 2p
    # electron #14 percent.
    "s182-f2-long":
        "El eje horizontal representa la distancia al núcleo, de #0 a #1 radios de Bohr, y el eje vertical, la "
        "distribución radial multiplicada por el radio de Bohr, de #2 a #3. Todas las curvas se calculan a "
        "partir de funciones hidrogenoides. La curva punteada con el área sombreada debajo es la capa interna "
        "1s² para una carga de #4, dibujada a un décimo de su altura; tiene su máximo en #5 radios de Bohr y "
        "contiene el #6 por ciento de sus dos electrones a menos de #7 radios de Bohr del núcleo. La curva 2s continua y "
        "la curva 2p discontinua corresponden ambas a una carga de #8. La curva 2s tiene un pequeño máximo "
        "interior en #9 radios de Bohr, dentro de la capa interna, un nodo en #10 radios de Bohr y su máximo "
        "principal en #11 radios de Bohr. La curva 2p sube suavemente desde cero hasta un único máximo en #12 "
        "radios de Bohr. Dentro del radio de la capa interna, el electrón 2s tiene una probabilidad del #13 "
        "por ciento, y el electrón 2p, del #14 por ciento.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
