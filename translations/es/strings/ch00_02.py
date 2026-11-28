"""Spanish strings for Section 0.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch00/ch00_02.py. Filled by the translator of Chapter 0, 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch00_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch00_02_decay.pdf, ch00_02_decay.svg
    #   as received: "dashed tangent at 4.0 h:\nslope −0.087 per hour"
    "dashed tangent at #0 h:\nslope #1 per hour": "tangente discontinua a #0 h:\npendiente #1 por hora",
    # "Time, $t$/h": "Tiempo, $t$/h",  (common.py)
    "Concentration\nrelative to the peak": "Concentración\nrelativa al máximo",
    #   as received: "each step: one half-life,\n2.0 h, and a factor of 1/2"
    "each step: one half-life,\n#0 h, and a factor of #1/#2": "cada escalón: una semivida,\n#0 h, y un factor #1/#2",
    # ch00_02_area.pdf, ch00_02_area.svg
    "one strip:\nheight $p$, width d$V$": "una franja:\naltura $p$, anchura d$V$",
    #   as received: "area\n1.15 kJ"
    "area\n#0 kJ": "área\n#0 kJ",
    # "Volume, $V$/L": "Volumen, $V$/L",  (common.py)
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "(b)", "$p$ = $nRT$/$V$, 400 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch00_02_area.csv
    # "Volume/L": "Volumen/L",  (common.py)
    # "Pressure/bar": "Presión/bar",  (common.py)
    # ch00_02_decay.csv
    # "Time/h": "Tiempo/h",  (common.py)
    "Concentration relative to the peak": "Concentración relativa al máximo",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s02-ex-n6: "seis semividas" (feminine plural; no gender change)
    "s02-ex-n6": "seis",
    # s02-ex-n7: "siete semividas"
    "s02-ex-n7": "siete",
    # s02-bl-fallx: "cinco veces la anchura del margen"
    "s02-bl-fallx": "cinco",
    # s02-f1-alt (133 characters)
    # Two graphs of a computed drug concentration against time: a falling curve on a linear axis
    # and a straight line on a logarithmic axis.
    "s02-f1-alt": (
        "Dos gráficas de la concentración calculada de un fármaco en función del tiempo: una curva "
        "que baja en eje lineal y una recta en eje logarítmico."),
    # s02-f1-long (663 characters)
    # numbers: #0=2.0, #1=12, #2=0, #3=1, #4=1, #5=0.5, #6=2.0, #7=0.25, #8=4.0, #9=0.016,
    # #10=12, #11=4.0, #12=−0.087, #13=0.01, #14=1, #15=2.0
    "s02-f1-long": (
        "Ambos paneles muestran la concentración sérica de ibuprofeno dividida por su valor máximo, "
        "calculada para una semivida de #0 h, a lo largo de #1 h. En el panel (a), en un eje lineal "
        "de #2 a #3, la curva baja de forma pronunciada al principio y después cada vez más "
        "despacio, desde #4 en el instante cero hasta #5, a #6 h; #7, a #8 h, y #9, a #10 h. Una "
        "recta tangente discontinua toca la curva a #11 h; su pendiente es #12 por hora. En el "
        "panel (b), los mismos valores se representan en un eje logarítmico decimal de #13 a #14, "
        "donde quedan sobre una recta. Los puntos marcan cada #15 h, y los escalones punteados "
        "entre ellos muestran que cada semivida ocupa la misma distancia horizontal y produce la "
        "misma caída vertical, un factor de un medio."),
    # s02-f2-alt (122 characters)
    # numbers: #0=0.500, #1=400, #2=8, #3=16
    "s02-f2-alt": (
        "Gráfica de la presión en función del volumen para #0 mol de gas ideal a #1 K, con el área "
        "bajo la curva entre #2 y #3 L sombreada."),
    # s02-f2-long (484 characters)
    # numbers: #0=0.500, #1=400, #2=0, #3=24, #4=0, #5=6.0, #6=5.54, #7=3, #8=2.08, #9=8.00,
    # #10=1.04, #11=16.0, #12=0.69, #13=24, #14=8.00, #15=16.0, #16=1.15, #17=9
    "s02-f2-long": (
        "Una sola curva descendente, la presión de #0 mol de gas ideal a #1 K, calculada con "
        "p = nRT/V, en un eje de volumen de #2 a #3 L y un eje de presión de #4 a #5 bar. La "
        "presión baja desde #6 bar, a #7 L, hasta #8 bar, a #9 L; #10 bar, a #11 L, y #12 bar, a "
        "#13 L. La región bajo la curva entre #14 y #15 L está sombreada y rotulada con su área, "
        "#16 kJ. Una franja estrecha dentro de ella, cerca de #17 L, está sombreada en un tono más "
        "oscuro, contorneada y rotulada como una franja de altura p y anchura dV."),
    # s02-c1-nw: "que son tres semividas"
    "s02-c1-nw": "tres",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
