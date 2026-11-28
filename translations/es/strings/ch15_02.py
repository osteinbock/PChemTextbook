"""Spanish strings for Section 15.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch15/ch15_02.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch15_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch15_02_barrier.pdf, ch15_02_barrier.svg
    "barrier": "barrera",
    "incident and\nreflected": "incidente y\nreflejada",
    "transmitted": "transmitida",
    "Position, $x$/nm": "Posición, $x$/nm",
    #   as received: "Real part of the wavefunction,\nRe ψ (incident amplitude 1)"
    "Real part of the wavefunction,\nRe ψ (incident amplitude #0)":
        "Parte real de la función de onda,\nRe ψ (amplitud incidente #0)",
    # ch15_02_square.pdf, ch15_02_square.svg
    "node": "nodo",
    "Position, $x/L$": "Posición, $x/L$",
    "Position, $y/L$": "Posición, $y/L$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "λ", "$x/L$", "$y/L$", "$|ψ|^2L^2$", "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch15_02_barrier.csv
    "Re psi": "Re ψ",
    # ch15_02_square.csv
    "psi(#0,#1) L": "ψ(#0,#1) L",
    "|psi(#0,#1)|^2 L^2": "|ψ(#0,#1)|² L²",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s152-fig1-alt (150 characters)
    # Graph of a wave meeting a barrier: it oscillates on the left, decays inside the barrier,
    # and leaves on the right smaller but with the same wavelength.
    "s152-fig1-alt":
        "Onda que encuentra una barrera: oscila a la izquierda, decae dentro de la barrera y sale a la "
        "derecha más pequeña, con la misma longitud de onda.",
    # s152-fig1-long (685 characters)
    # numbers: #0=−2, #1=2.3, #2=1, #3=0, #4=0.3, #5=3, #6=2, #7=0.87, #8=1.6, #9=0.39, #10=0.15
    # The horizontal axis shows the position from #0 to #1 nanometers and the vertical axis the
    # real part of the wavefunction, for an incident wave of amplitude #2. A shaded band from #3
    # to #4 nanometers marks the barrier, #5 electronvolts high, met by an electron of #6
    # electronvolts. Left of the barrier, the curve is a regular wave of wavelength #7
    # nanometers and amplitude about #8, the sum of the incident and the reflected wave. Inside
    # the barrier it does not oscillate but bends smoothly toward zero. Right of the barrier, it
    # is again a regular wave with the same wavelength, marked by arrows on both sides, but with
    # an amplitude of only #9; the fraction that gets through is #10.
    "s152-fig1-long":
        "El eje horizontal muestra la posición, de #0 a #1 nanómetros, y el eje vertical, la parte real de la"
        " función de onda, para una onda incidente de amplitud #2. Una banda sombreada de #3 a #4 nanómetros "
        "marca la barrera, de #5 electronvoltios de altura, que encuentra un electrón de #6 electronvoltios. "
        "A la izquierda de la barrera, la curva es una onda regular de longitud de onda #7 nanómetros y "
        "amplitud de aproximadamente #8, la suma de la onda incidente y la reflejada. Dentro de la barrera no"
        " oscila, sino que se curva suavemente hacia cero. A la derecha de la barrera vuelve a ser una onda "
        "regular con la misma longitud de onda, marcada con flechas a ambos lados, pero con una amplitud de "
        "solo #9; la fracción que pasa es #10.",
    # s152-sq-alt (148 characters)
    # Surfaces and contour maps of two square-box states of equal energy: each has two lobes
    # split by a nodal line, and the two lines run at right angles.
    "s152-sq-alt":
        "Superficie y curvas de nivel de dos estados degenerados de una caja cuadrada: dos lóbulos y "
        "una línea nodal cada uno; las líneas son perpendiculares.",
    # s152-sq-long (711 characters)
    # numbers: #0=1, #1=2, #2=2, #3=1, #4=4, #5=0.5, #6=1.0, #7=1.5, #8=2, #9=−2, #10=1, #11=2,
    # #12=2, #13=1
    # Two columns for two states of a square box of side L: left the state (#0,#1), right the
    # state (#2,#3). Above, the probability density times L squared is a surface over the square
    # with two equal humps of height #4; it falls to zero on the walls and along a dotted line
    # through the middle. Below, the wavefunction times L is drawn as contour lines at #5, #6,
    # #7 (solid, positive) and at the same values below zero (dashed, negative), around a crest
    # of #8 and a trough of #9. For (#10,#11) the positive lobe lies in the lower half, the
    # negative lobe in the upper half, and the dotted nodal line runs across the square halfway
    # up. For (#12,#13) the lobes lie side by side, and the nodal line runs up the square
    # halfway across.
    "s152-sq-long":
        "Dos columnas para dos estados de una caja cuadrada de lado L: a la izquierda, el estado (#0,#1); a "
        "la derecha, el estado (#2,#3). Arriba, la densidad de probabilidad multiplicada por L al cuadrado es"
        " una superficie sobre el cuadrado con dos lóbulos iguales de altura #4; cae a cero en las paredes y "
        "a lo largo de una línea punteada que pasa por el centro. Abajo, la función de onda multiplicada por "
        "L se representa con curvas de nivel en #5, #6 y #7 (continuas, positivas) y en los mismos valores "
        "bajo cero (discontinuas, negativas), alrededor de una cresta de #8 y un valle de #9. Para (#10,#11),"
        " el lóbulo positivo está en la mitad inferior y el negativo en la superior, y la línea nodal "
        "punteada cruza el cuadrado a media altura. Para (#12,#13), los lóbulos están uno al lado del otro, y"
        " la línea nodal recorre el cuadrado de abajo arriba, a mitad de su anchura.",
    # s152-fig3-alt (145 characters)
    # Two microscope images of atoms fencing a silver surface: a circle with a dark center
    # inside one bright ring, and an ellipse with a bright center.
    "s152-fig3-alt":
        "Dos imágenes de microscopio de corrales de átomos sobre plata: un círculo de centro oscuro con"
        " un anillo brillante y una elipse de centro brillante.",
    # s152-fig3-long (838 characters)
    # numbers: #0=111, #1=12, #2=4.5, #3=6.8, #4=0.5, #5=2020, #6=4.7, #7=48, #8=1993
    # Two square false-color topographs side by side of a flat silver surface, Ag(#0); colors
    # run from dark blue for low apparent height through green to yellow and red for high. Left:
    # #1 bright bumps, the iron atoms, stand evenly spaced on a circle of radius #2 nanometers,
    # marked by a white arrow labeled r. Inside, a dark center is surrounded by one bright ring
    # about halfway to the atoms, and weaker ripples run outward beyond them. Right: a larger
    # ellipse of evenly spaced bright bumps, with a semi-major axis of #3 nanometers, marked by
    # a white arrow labeled a from the center to the rim, and an eccentricity of #4. Inside it a
    # bright central spot, drawn out along the long axis, is surrounded by dark and bright
    # elliptical bands. Both were reported in #5 and recorded at about #6 kelvin; neither is the
    # #7-atom IBM corral of #8.
    "s152-fig3-long":
        "Dos topografías cuadradas en falso color, una junto a otra, de una superficie plana de plata, "
        "Ag(#0); los colores van del azul oscuro, para una altura aparente baja, al amarillo y el rojo, para "
        "una altura alta, pasando por el verde. Izquierda: #1 protuberancias brillantes, los átomos de "
        "hierro, están igualmente espaciadas sobre un círculo de radio #2 nanómetros, marcado con una flecha "
        "blanca rotulada r. Dentro, un centro oscuro está rodeado por un único anillo brillante, situado "
        "aproximadamente a mitad de camino hacia los átomos, y unas ondulaciones más débiles se extienden "
        "hacia fuera más allá de ellos. Derecha: una elipse mayor de protuberancias brillantes igualmente "
        "espaciadas, con un semieje mayor de #3 nanómetros, marcado con una flecha blanca rotulada a, que va "
        "del centro al borde, y una excentricidad de #4. En su interior, una mancha central brillante, "
        "alargada a lo largo del eje mayor, está rodeada por bandas elípticas oscuras y brillantes. Ambas "
        "imágenes se publicaron en #5 y se registraron a unos #6 kelvin; ninguna es el corral de IBM de #7 "
        "átomos, de #8.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

