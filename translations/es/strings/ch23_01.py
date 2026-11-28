"""Spanish strings for Section 23.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch23/ch23_01.py; filled by the translator of Chapter 23 (es_tr23, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch23_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch23_01_carotene.pdf, ch23_01_carotene.svg
    "Wavelength, $\\lambda$/nm": "Longitud de onda, $\\lambda$/nm",
    "Molar absorption coefficient,\n$\\varepsilon$/(10$^4$ L mol$^{-1}$ cm$^{-1}$)":
        "Coeficiente de absorción molar,\n$\\varepsilon$/(10$^4$ L mol$^{-1}$ cm$^{-1}$)",
    "visible →": "visible →",
    "ultraviolet": "ultravioleta",
    # ch23_01_fc.pdf, ch23_01_fc.svg
    "vertical\ntransition": "transición\nvertical",
    "X state": "estado X",
    "B state": "estado B",
    "Internuclear distance, $R$/pm": "Distancia internuclear, $R$/pm",
    "Energy, $E$/eV": "Energía, $E$/eV",
    "Upper vibrational level, $v$′": "Nivel vibracional superior, $v$′",
    "Franck–Condon factor": "Factor de Franck-Condon",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$\\lambda_\\mathrm{max}$ = 451.0 nm", "476 nm", "$v$′ = 0", "$v$′ = 32", "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch23_01_carotene.csv
    "ε/(L mol⁻¹ cm⁻¹), measured": "ε/(L mol⁻¹ cm⁻¹), medido",
    # ch23_01_fc.csv
    "Panel": "Panel",
    "Franck–Condon factor from v″ = #0": "Factor de Franck-Condon desde v″ = #0",
    "line wavenumber/cm⁻¹": "número de onda de la línea/cm⁻¹",
    "X state E/eV": "estado X, E/eV",
    "B state E/eV": "estado B, E/eV",
    "X state v″ = #0 wavefunction, scaled and drawn on its level/eV":
        "función de onda del estado X con v″ = #0, escalada y dibujada sobre su nivel/eV",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s231-fig2-alt (124 characters)
    # numbers: #0=408, #1=491
    # Graph of beta-carotene's absorption against wavelength: one broad band from about #0 to #1
    # nm with two humps, in the blue.
    "s231-fig2-alt": "Gráfica de la absorción del beta-caroteno en función de la longitud de onda: una sola "
                     "banda ancha, de unos #0 a #1 nm, con dos picos, en el azul.",
    # s231-fig2-long (593 characters)
    # numbers: #0=350, #1=560, #2=400, #3=16.5, #4=1.6, #5=350, #6=430, #7=13.95, #8=451.0,
    # #9=11, #10=476, #11=520, #12=408, #13=491, #14=520
    # The horizontal axis is the wavelength from #0 to #1 nm; the region from #2 nm on is shaded
    # and labeled visible. The vertical axis is the molar absorption coefficient up to #3 in
    # units of 10⁴ L mol⁻¹ cm⁻¹. The measured curve rises from about #4 at #5 nm through a
    # shoulder near #6 nm to its maximum, #7, at #8 nm, dips slightly, rises to a second peak of
    # about #9 at #10 nm, and then falls steeply to near zero by #11 nm. It stays above half its
    # maximum from #12 to #13 nm. Beyond #14 nm the curve is baseline noise around zero, so the
    # green, yellow, orange, and red light passes.
    "s231-fig2-long": "El eje horizontal representa la longitud de onda, de #0 a #1 nm; la región a partir "
                      "de #2 nm está sombreada y rotulada como visible. El eje vertical representa el "
                      "coeficiente de absorción molar, hasta #3, en unidades de 10⁴ L mol⁻¹ cm⁻¹. La curva "
                      "medida sube desde unos #4, a #5 nm, pasa por un hombro cerca de #6 nm y llega a su "
                      "máximo, #7, a #8 nm; baja ligeramente, sube hasta un segundo pico de unos #9, a "
                      "#10 nm, y después cae bruscamente hasta casi cero hacia #11 nm. Se mantiene por "
                      "encima de la mitad de su máximo entre #12 y #13 nm. Más allá de #14 nm, la curva es "
                      "ruido de la línea base en torno a cero, de modo que pasa la luz verde, amarilla, "
                      "anaranjada y roja.",
    # s231-fig1-alt (132 characters)
    # numbers: #0=32
    # Two iodine potential curves with a vertical arrow from the lower well, and a stick plot of
    # Franck–Condon factors peaking at v′ = #0.
    "s231-fig1-alt": "Dos curvas de potencial del yodo con una flecha vertical desde el pozo inferior, y "
                     "barras de factores de Franck-Condon con máximo en v′ = #0.",
    # s231-fig1-long (753 characters)
    # numbers: #0=0, #1=2.85, #2=235, #3=480, #4=266.63, #5=13, #6=1.96, #7=302.47, #8=2.40,
    # #9=0, #10=32, #11=0, #12=70, #13=0.001, #14=11, #15=0.032, #16=32
    # Panel (a) plots energy in eV, from #0 to #1, against the internuclear distance from #2 to
    # #3 pm. The solid X-state curve has its minimum at #4 pm; its lowest vibrational level is
    # drawn #5 meV above the minimum with the bell-shaped ground-state wavefunction on it. The
    # dashed B-state curve has its minimum #6 eV up, at #7 pm, to the right of the X minimum. A
    # vertical arrow rises from the X-state level to the B curve at #8 eV, on its steep inner
    # wall. Short lines mark the B levels v′ = #9 and v′ = #10. Panel (b) plots the computed
    # Franck–Condon factors against v′ from #11 to #12: they stay below #13 up to v′ = #14, rise
    # to a maximum of #15 at v′ = #16, and fall off slowly beyond it. The data table lists the
    # two panels in separate rows.
    "s231-fig1-long": "El panel (a) representa la energía en eV, de #0 a #1, en función de la distancia "
                      "internuclear, de #2 a #3 pm. La curva continua del estado X tiene su mínimo en "
                      "#4 pm; su nivel vibracional más bajo está dibujado #5 meV por encima del mínimo, con "
                      "la función de onda acampanada del estado fundamental sobre él. La curva discontinua "
                      "del estado B tiene su mínimo #6 eV por encima, en #7 pm, a la derecha del mínimo de "
                      "X. Una flecha vertical sube desde el nivel del estado X hasta la curva B, a #8 eV, en "
                      "su empinada pared interna. Unas líneas cortas marcan los niveles v′ = #9 y v′ = #10 "
                      "del estado B. El panel (b) representa los factores de Franck-Condon calculados en "
                      "función de v′, de #11 a #12: se mantienen por debajo de #13 hasta v′ = #14, suben "
                      "hasta un máximo de #15 en v′ = #16 y disminuyen lentamente a partir de ahí. La tabla "
                      "de datos presenta los dos paneles en filas separadas.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
