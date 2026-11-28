"""Spanish strings for Section 24.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch24/ch24_03.py; Spanish filled by the Chapter 24 translator (es_tr24), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch24_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch24_03_fid.pdf, ch24_03_fid.svg
    #   as received: "envelope, decay time 25.0 ms"
    "envelope, decay time #0 ms": ("envolvente, tiempo de\ndecaimiento #0 ms", {"dx": 6.0, "dy": -0.15}),
    "Time after the pulse, $t$/ms": "Tiempo tras el pulso, $t$/ms",
    "Signal (arbitrary units)": "Señal (u. a.)",
    #   as received: "water\n4.7 ppm, 600 Hz"
    "water\n#0 ppm, #1 Hz": "agua\n#0 ppm, #1 Hz",
    #   as received: "fat (CH$_2$)\n1.3 ppm, 166 Hz"
    "fat (CH$_2$)\n#0 ppm, #1 Hz": "grasa (CH$_2$)\n#0 ppm, #1 Hz",
    "Frequency in the rotating frame/Hz": "Frecuencia en el sistema rotante/Hz",
    "Fourier transform (relative)": "Transformada de Fourier (relativa)",
    # ch24_03_epr.pdf, ch24_03_epr.svg
    "intensity": ("intensidad", {"dy": 0.45}),
    "Field from the center of the pattern, ($B$ − $B_\\mathrm{c}$)/$a$":
        "Campo desde el centro del patrón, ($B$ − $B_\\mathrm{c}$)/$a$",
    "First derivative of absorption": "Primera derivada de la absorción",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "(b)", "a"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch24_03_epr.csv
    "first derivative of absorption (relative)": "primera derivada de la absorción (relativa)",
    # ch24_03_fid.csv
    "panel": "panel",
    "t/ms or ν/Hz": "t/ms o ν/Hz",
    "signal or transform (relative)": "señal o transformada (relativa)",
    # ch24_03_fid.csv (body)
    "(b) transform": "(b) transformada",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s243-fig2-alt (116 characters)
    "s243-fig2-alt": "Gráfica de un decaimiento libre de inducción calculado del agua y la grasa y de su "
                     "transformada de Fourier, que muestra dos líneas separadas.",
    # s243-fig2-long (751 characters)
    # numbers: #0=3.00, #1=0, #2=0, #3=60, #4=600, #5=166, #6=25.0, #7=400, #8=0, #9=800,
    # #10=600, #11=4.7, #12=166, #13=1.3, #14=12.7
    "s243-fig2-long": "Dos paneles calculados, a #0 T, en un sistema que gira a la frecuencia de δ = #1. "
                      "El panel (a) representa la señal en función del tiempo tras el pulso, de #2 a "
                      "#3 ms. La curva continua oscila rápida e irregularmente, porque es la suma de dos "
                      "cosenos, a #4 Hz para el agua y a #5 Hz para la grasa, con el doble de agua que "
                      "de grasa; una envolvente discontinua muestra que la oscilación disminuye "
                      "exponencialmente, con un tiempo de decaimiento de #6 ms, y casi ha desaparecido "
                      "en el borde derecho. El panel (b) representa la transformada de Fourier del "
                      "registro completo de #7 ms en función de la frecuencia en el sistema rotante, de "
                      "#8 a #9 Hz. Es plana salvo por dos picos estrechos: la línea del agua, a #10 Hz "
                      "(#11 ppm), y la línea de la grasa, de la mitad de altura, a #12 Hz (#13 ppm). "
                      "Cada pico tiene una anchura de unos #14 Hz a media altura.",
    # s243-fig3-alt (125 characters)
    # numbers: #0=1, #1=3, #2=3, #3=1
    "s243-fig3-alt": "Gráfica de un espectro de RPE calculado del radical metilo: cuatro líneas en "
                     "derivada, separadas por intervalos iguales de valor a, con intensidades #0:#1:#2:#3.",
    # s243-fig3-long (726 characters)
    # numbers: #0=−2.5, #1=2.5, #2=−1.5, #3=−0.5, #4=0.5, #5=1.5, #6=1, #7=3, #8=3, #9=1
    "s243-fig3-long": "Espectro de RPE calculado, en primera derivada. El eje horizontal representa el "
                      "campo medido desde el centro del patrón en unidades de la constante de "
                      "acoplamiento hiperfino a, de #0 a #1; el eje vertical representa la derivada de "
                      "la absorción, en unidades relativas. Aparecen cuatro líneas, en #2, #3, #4 y #5, "
                      "cada una dibujada como una oscilación hacia arriba y hacia abajo que pasa por "
                      "cero en la posición de la línea. Las dos oscilaciones exteriores son pequeñas y "
                      "las dos interiores tienen el triple de amplitud, y unas marcas bajo el eje indican "
                      "las intensidades #6, #7, #8 y #9. Estas intensidades son las áreas bajo las "
                      "líneas de absorción; como todas las líneas tienen la misma anchura, las "
                      "oscilaciones de la derivada guardan la misma relación. Unas flechas sobre la "
                      "curva muestran que las líneas vecinas están separadas por la distancia a.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch24_03_frame": [
        ("{$\\symbfit{M}$ before\\\\the pulse}", "{$\\symbfit{M}$ antes\\\\del pulso}"),
        ("{$\\symbfit{M}$ after a\\\\90° pulse}", "{$\\symbfit{M}$ tras un\\\\pulso de 90°}"),
        ("{$\\symbfit{B}_0$\\\\static\\\\field}", "{$\\symbfit{B}_0$\\\\campo\\\\estático}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
