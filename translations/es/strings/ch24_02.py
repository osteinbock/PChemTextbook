"""Spanish strings for Section 24.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch24/ch24_02.py; Spanish filled by the Chapter 24 translator (es_tr24), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch24_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch24_02_ethanol.pdf, ch24_02_ethanol.svg
    "Chemical shift, δ/ppm": "Desplazamiento químico, δ/ppm",
    "CH$_2$, 2H, quartet": "CH$_2$, 2H, cuadruplete",
    "CH$_3$, 3H,\ntriplet": "CH$_3$, 3H,\ntriplete",
    "OH, 1H,\nsingle line": "OH, 1H,\nlínea única",
    # ch24_02_coal.pdf, ch24_02_coal.svg
    #   as received: "$k$ = 2 s$^{-1}$, slow"
    "$k$ = #0 s$^{-1}$, slow": "$k$ = #0 s$^{-1}$, lento",
    #   as received: "$k$ ≈ 70 s$^{-1}$,\ncoalescence"
    "$k$ ≈ #0 s$^{-1}$,\ncoalescence": "$k$ ≈ #0 s$^{-1}$,\ncoalescencia",
    #   as received: "$k$ = 3000 s$^{-1}$, fast"
    "$k$ = #0 s$^{-1}$, fast": "$k$ = #0 s$^{-1}$, rápido",
    "Frequency from the midpoint/Hz": "Frecuencia respecto del punto medio/Hz",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "7 Hz", "CH$_2$", "CH$_3$", "$k$ = 20 s$^{-1}$", "$k$ = 300 s$^{-1}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch24_02_coal.csv
    "Frequency from the midpoint/Hz": "Frecuencia respecto del punto medio/Hz",
    "Height at k = #0 per second": "Altura con k = #0 por segundo",
    "Height at k about #0 per second": "Altura con k de unos #0 por segundo",
    # ch24_02_ethanol.csv
    "Group": "Grupo",
    "Line position δ/ppm": "Posición de la línea δ/ppm",
    "Relative area (protons)": "Área relativa (protones)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s242-f1-alt (146 characters)
    # numbers: #0=2, #1=3.7, #2=1, #3=2.6, #4=3, #5=1.3
    "s242-f1-alt": "Espectro de protón calculado del etanol: cuadruplete (área #0) cerca de #1 ppm, "
                   "línea única (área #2) cerca de #3 ppm y triplete (área #4) cerca de #5 ppm.",
    # s242-f1-long (721 characters)
    # numbers: #0=400, #1=0.8, #2=4.2, #3=1, #4=3.72, #5=1, #6=2.60, #7=1.25, #8=3.694,
    # #9=3.711, #10=3.729, #11=3.746, #12=1, #13=3, #14=3, #15=1, #16=7, #17=2, #18=1.233,
    # #19=1.250, #20=1.268, #21=1, #22=2, #23=1, #24=7, #25=3
    "s242-f1-long": "Espectro de RMN de protón de primer orden, calculado, del etanol en cloroformo "
                    "deuterado, en un espectrómetro de #0 MHz, con el desplazamiento químico en el eje "
                    "horizontal, creciente hacia la izquierda, de #1 a #2 ppm; no se dibuja eje "
                    "vertical. Cada línea tiene una anchura elegida de #3 Hz. En el eje completo, la "
                    "señal del CH2, a #4 ppm, la línea única del OH, de área #5, a #6 ppm, y la señal "
                    "del CH3, a #7 ppm, parecen picos estrechos. Dos paneles ampliados situados encima "
                    "muestran la estructura de los multipletes. El panel izquierdo muestra el "
                    "cuadruplete del CH2: cuatro líneas, a #8, #9, #10 y #11 ppm, con alturas en la "
                    "relación #12:#13:#14:#15, separadas por #16 Hz, con un área total de #17. El panel "
                    "derecho muestra el triplete del CH3: tres líneas, a #18, #19 y #20 ppm, en la "
                    "relación #21:#22:#23, separadas por #24 Hz, con un área total de #25.",
    # s242-f2-alt (155 characters)
    "s242-f2-alt": "Líneas calculadas de dos sitios en intercambio: dos líneas estrechas se "
                   "ensanchan, se funden en una banda plana en la coalescencia y se estrechan en una.",
    # s242-f2-long (720 characters)
    # numbers: #0=50, #1=50, #2=32, #3=1, #4=2, #5=16, #6=20, #7=70, #8=300, #9=3000
    "s242-f2-long": "Cinco espectros calculados, apilados de arriba abajo a medida que aumenta la "
                    "constante de velocidad de intercambio k, cada uno escalado a la misma altura. El "
                    "eje horizontal representa la frecuencia respecto del punto medio entre dos sitios separados por #2 Hz, "
                    "desde más #0 Hz, a la izquierda, hasta menos #1 Hz, a la derecha; sin intercambio, "
                    "cada línea tiene una anchura elegida de #3 Hz. Con k igual a #4 por segundo, "
                    "intercambio lento, hay dos líneas estrechas en más y menos #5 Hz. Con k igual a #6 "
                    "por segundo son más anchas y han empezado a acercarse. Con k de unos #7 por "
                    "segundo, la constante de velocidad de coalescencia (curva discontinua), se han "
                    "fundido en una banda ancha de cima plana. Con k igual a #8 por segundo hay una sola "
                    "línea ensanchada en el punto medio, y con k igual a #9 por segundo, intercambio "
                    "rápido, una sola línea estrecha.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
