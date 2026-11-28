"""Spanish strings for Section 16.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch16/ch16_01.py; Spanish by the Chapter 16 translator (es_tr16), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch16_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch16_01_waves.pdf, ch16_01_waves.svg
    "constant": "constante",
    #   as received: "1 wavelength"
    "#0 wavelength": "#0 longitud\nde onda",
    #   as received: "2 wavelengths"
    "#0 wavelengths": "#0 longitudes\nde onda",
    # ch16_01_levels.pdf, ch16_01_levels.svg
    "Energy, $E$/eV": "Energía, $E$/eV",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$m_l$ = 0", "$m_l$ = 1", "$m_l$ = 2", "$m_l$ = 3", "$m_l$ = ±1", "$m_l$ = ±2", "$m_l$ =
#   ±3", "HOMO", "LUMO", "5.86 eV\n212 nm"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch16_01_levels.csv
    "Quantum number m sub l": "Número cuántico m sub l",
    "Energy/eV": "Energía/eV",
    "Electrons in the ground state": "Electrones en el estado fundamental",
    # ch16_01_waves.csv
    "Angle around the ring/degree": "Ángulo alrededor del anillo/grado",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s161-fig1-alt (132 characters)
    # Four rings with a wavy line around each: the line closes on itself with zero, one, two,
    # and three whole wavelengths around the ring.
    "s161-fig1-alt":
        "Cuatro anillos, cada uno rodeado por una línea ondulada que se cierra sobre sí misma con "
        "cero, una, dos y tres longitudes de onda completas.",
    # s161-fig1-long (562 characters)
    # numbers: #0=0, #1=1, #2=2, #3=3
    # Four small panels, arranged two by two, each show a dotted circle, the ring, and a solid
    # wavy line drawn around it, whose distance from the ring is proportional to the cosine of
    # the quantum number times the angle, the real part of the ring state at one instant. For
    # quantum number #0, the line is a plain circle just outside the ring, labeled constant. For
    # #1, it bulges out on one side and in on the other, one wavelength around the ring. For #2,
    # it has two wavelengths, and for #3 three wavelengths. In every panel the line joins itself
    # smoothly after a full turn.
    "s161-fig1-long":
        "Cuatro paneles pequeños, dispuestos en dos filas de dos, muestran cada uno una "
        "circunferencia punteada, el anillo, y una línea ondulada continua dibujada a su alrededor, "
        "cuya distancia al anillo es proporcional al coseno del producto del número cuántico por el "
        "ángulo, la parte real del estado del anillo en un instante. Para el número cuántico #0, la "
        "línea es una circunferencia simple justo por fuera del anillo, rotulada constante. Para #1, "
        "sobresale por un lado y se hunde por el otro: una longitud de onda alrededor del anillo. "
        "Para #2, tiene dos longitudes de onda, y para #3, tres. En todos los paneles, la línea se "
        "cierra sin salto ni quiebre tras una vuelta completa.",
    # s161-fig2-alt (131 characters)
    # numbers: #0=212
    # Level diagram of benzene's ring model: six electrons fill the lowest three states; an
    # arrow marks the #0 nm step to the next pair.
    "s161-fig2-alt":
        "Niveles del modelo del anillo del benceno: seis electrones llenan los tres estados más "
        "bajos; una flecha marca el salto de #0 nm al par siguiente.",
    # s161-fig2-long (626 characters)
    # numbers: #0=0, #1=19, #2=0, #3=1, #4=1.95, #5=2, #6=7.81, #7=3, #8=17.6, #9=5.86, #10=212
    # The vertical axis shows the energy from #0 to about #1 electronvolts. A single level at
    # zero belongs to quantum number #2. Above it, pairs of levels drawn side by side belong to
    # the quantum numbers plus and minus #3 at #4 electronvolts, plus and minus #5 at #6, and
    # plus and minus #7 at #8, so the heights grow as the square of the quantum number. Two
    # dots, two electrons, sit on the level at zero and on each level of the first pair, six in
    # all; this pair is labeled HOMO and the next pair LUMO. An arrow from the first pair to the
    # second is labeled #9 electronvolts and #10 nanometers, the lowest absorption of the model.
    "s161-fig2-long":
        "El eje vertical representa la energía, de #0 a unos #1 electronvoltios. Un único nivel en "
        "cero corresponde al número cuántico #2. Por encima, pares de niveles dibujados uno al lado "
        "del otro corresponden a los números cuánticos más y menos #3, en #4 electronvoltios; más y "
        "menos #5, en #6, y más y menos #7, en #8, de modo que las alturas crecen con el cuadrado "
        "del número cuántico. Dos puntos, dos electrones, ocupan el nivel en cero y cada nivel del "
        "primer par, seis en total; este par está rotulado HOMO, y el siguiente, LUMO. Una flecha "
        "del primer par al segundo está rotulada con #9 electronvoltios y #10 nanómetros: la "
        "absorción de menor energía del modelo.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

