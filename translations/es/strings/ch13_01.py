"""Spanish strings for Section 13.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch13/ch13_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch13_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch13_01_snaphist.pdf, ch13_01_snaphist.svg
    "buoy": "boya",
    #   as received: "wavelength $λ$ = 6.0 m"
    "wavelength $λ$ = #0 m": "longitud de onda $λ$ = #0 m",
    "travels": "avanza",
    "Position, $x$/m": "Posición, $x$/m",
    "Height, $y$/m": "Altura, $y$/m",
    #   as received: "snapshot at $t$ = 0"
    "snapshot at $t$ = #0": "instantánea en $t$ = #0",
    #   as received: "period $T$ = 2.0 s"
    "period $T$ = #0 s": "período $T$ = #0 s",
    # "Time, $t$/s": "Tiempo, $t$/s",  (common.py)
    #   as received: "history at the buoy, $x$ = 4.5 m"
    "history at the buoy, $x$ = #0 m": "registro en la boya, $x$ = #0 m",
    # ch13_01_standing.pdf, ch13_01_standing.svg
    "Position along the string, $x$/m": "Posición a lo largo de la cuerda, $x$/m",
    # ch13_01_twosource.pdf, ch13_01_twosource.svg
    "two\nsources": "dos\nfuentes",
    "Distance/cm": "Distancia/cm",
    "Height of the water, $y$/$A$ (trough to crest)": (
        "Altura del agua, $y$/$A$ (de valle a cresta)"),
    # ch13_01_spectrum.pdf, ch13_01_spectrum.svg
    "FM\nradio": "radio\nFM",
    "cesium\nclock": "reloj\nde cesio",
    "visible:\nsodium and\nHe–Ne lines": "visible:\nlíneas del sodio\ny del He–Ne",
    "X-rays": "rayos X",
    "ultraviolet": "ultravioleta",
    "infrared": "infrarrojo",
    "microwave": "microondas",
    "radio": "radio",
    "Wavelength, $λ$": "Longitud de onda, $λ$",
    "Frequency/Hz": "Frecuencia/Hz",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "(b)", "$n$ = 1\n$λ$ = 1.20 m", "$n$ = 2\n$λ$ = 0.600 m", "$n$ = 3\n$λ$ = 0.400 m",
#   "Δ$s$ = 0", "Δ$s$ = $λ$", "Δ$s$ = 2$λ$", "Cu K$\\alpha_1$", "1 pm", "1 nm", "1 µm", "1 mm",
#   "1 m"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch13_01_snaphist.csv
    "y/m at t = #0": "y/m en t = #0",
    "y/m at the buoy (x = #0 m)": "y/m en la boya (x = #0 m)",
    # ch13_01_spectrum.csv
    "Example": "Ejemplo",
    "Region": "Región",
    "Wavelength, λ/m": "Longitud de onda, λ/m",
    "Frequency, ν/Hz": "Frecuencia, ν/Hz",
    # ch13_01_spectrum.csv (body)
    "FM band, lower end": "banda FM, extremo inferior",
    "radio": "radio",
    "FM band, upper end": "banda FM, extremo superior",
    "cesium clock": "reloj de cesio",
    "microwave": "microondas",
    "visible, red end": "visible, extremo rojo",
    "visible": "visible",
    "He–Ne laser line (in air)": "línea del láser de He–Ne (en el aire)",
    "sodium D2 line (in air)": "línea D2 del sodio (en el aire)",
    "visible, violet end": "visible, extremo violeta",
    "X-ray": "rayos X",
    # ch13_01_twosource.csv
    "Path difference, Δs/cm": "Diferencia de camino, Δs/cm",
    "Δs in wavelengths": "Δs en longitudes de onda",
    "Interference": "Interferencia",
    "Direction far from the sources, degrees from the center line": (
        "Dirección a gran distancia de las fuentes, grados respecto de la línea central"),
    # ch13_01_twosource.csv (body)
    "constructive": "constructiva",
    "destructive": "destructiva",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s131-fig1-alt (117 characters)
    # numbers: #0=6.0, #1=2.0
    # Two graphs of one water wave: in space its crests repeat every #0 m, and at the buoy its
    # height repeats every #1 s.
    "s131-fig1-alt": (
        "Dos gráficas de una onda en el agua: en el espacio, sus crestas se repiten cada #0 m, "
        "y en la boya, su altura se repite cada #1 s."),
    # s131-fig1-long (837 characters)
    # numbers: #0=−0.4, #1=0.4, #2=0, #3=18, #4=0, #5=0.20, #6=1.5, #7=7.5, #8=13.5, #9=6.0,
    # #10=4.5, #11=0, #12=1.5, #13=0, #14=6, #15=1.0, #16=3.0, #17=5.0, #18=1.0, #19=3.0,
    # #20=2.0
    # Panel a plots the height of the water surface, from #0 to #1 meters, against position from
    # #2 to #3 meters at the instant t = #4. The solid curve is a sine of amplitude #5 meters
    # with crests at #6, #7, and #8 meters; a double arrow between the second and third crests
    # marks the wavelength, #9 meters, and an arrow shows that the wave travels toward larger x.
    # A dashed vertical line marks the buoy at #10 meters, where the surface is at a trough at t
    # = #11, and a dot marks the crest at #12 meters. Panel b plots the height at the buoy
    # against time from #13 to #14 seconds. The dashed curve starts at the trough, reaches a
    # crest at #15 second, marked by a dot because it is the crest of panel a arriving, and the
    # next crests at #16 and #17 seconds; a double arrow between the crests at #18 and #19
    # seconds marks the period, #20 seconds.
    "s131-fig1-long": (
        "El panel a representa la altura de la superficie del agua, de #0 a #1 metros, en "
        "función de la posición, de #2 a #3 metros, en el instante t = #4. La curva continua "
        "es un seno de amplitud #5 metros con crestas en #6, #7 y #8 metros; una flecha de "
        "doble punta entre la segunda y la tercera cresta marca la longitud de onda, #9 "
        "metros, y una flecha indica que la onda avanza hacia valores mayores de x. Una línea "
        "vertical discontinua marca la boya en #10 metros, donde la superficie está en un "
        "valle en t = #11, y un punto marca la cresta situada en #12 metros. El panel b "
        "representa la altura en la boya en función del tiempo, de #13 a #14 segundos. La "
        "curva discontinua parte del valle y llega a una cresta en t = #15 segundos, marcada "
        "con un punto porque es la cresta del panel a que llega; las crestas siguientes llegan "
        "en #16 y #17 segundos. Una flecha de doble punta entre las crestas de #18 y #19 "
        "segundos marca el período, #20 segundos."),
    # s131-fig2-alt (134 characters)
    # numbers: #0=0.600
    # Three standing waves on a string #0 m long, with one, two, and three half-wavelengths
    # between the fixed ends and dots at the nodes.
    "s131-fig2-alt": (
        "Tres ondas estacionarias en una cuerda de #0 m de largo, con una, dos y tres "
        "semilongitudes de onda entre los extremos fijos y puntos en los nodos."),
    # s131-fig2-long (667 characters)
    # numbers: #0=0, #1=0.600, #2=1, #3=1.20, #4=2, #5=0.600, #6=0.300, #7=3, #8=0.400, #9=0,
    # #10=0.200, #11=0.400, #12=0.600
    # The horizontal axis shows the position along a string held at both ends, from #0 to #1
    # meters. Three rows, one above the other, show the first three standing waves, each drawn
    # at its two extremes, one solid and one dashed, which are mirror images about the string's
    # rest line. The top row, n = #2, is a single arch with wavelength #3 meters and nodes only
    # at the two ends. The middle row, n = #4, has two arches of opposite sign, wavelength #5
    # meters, and a third node at the center, #6 meters. The bottom row, n = #7, has three
    # arches, wavelength #8 meters, and nodes at #9, #10, #11, and #12 meters. Dots mark the
    # nodes, where the string never moves.
    "s131-fig2-long": (
        "El eje horizontal representa la posición a lo largo de una cuerda sujeta por ambos "
        "extremos, de #0 a #1 metros. Tres filas, una encima de otra, muestran las tres "
        "primeras ondas estacionarias, cada una dibujada en sus dos posiciones extremas, una "
        "con línea continua y otra con línea discontinua, que son imágenes especulares "
        "respecto de la línea de reposo de la cuerda. La fila superior, n = #2, es un único "
        "arco con longitud de onda #3 metros y nodos solo en los dos extremos. La fila "
        "central, n = #4, tiene dos arcos de signo opuesto, longitud de onda #5 metros y un "
        "tercer nodo en el centro, en #6 metros. La fila inferior, n = #7, tiene tres arcos, "
        "longitud de onda #8 metros y nodos en #9, #10, #11 y #12 metros. Los puntos marcan "
        "los nodos, donde la cuerda nunca se mueve."),
    # s131-fig-if-alt (138 characters)
    # Map of the summed ripples from two sources in step: lines of strong waves fan out where
    # crests meet crests, with still water between them.
    "s131-fig-if-alt": (
        "Ondulaciones sumadas de dos fuentes en fase: líneas de ondas intensas en abanico, "
        "donde coinciden las crestas, con agua quieta entre ellas."),
    # s131-fig-if-long (770 characters)
    # numbers: #0=20, #1=−2, #2=0, #3=2, #4=6.0, #5=2.0, #6=0, #7=19, #8=2, #9=42
    # A square map, #0 centimeters on a side, shows the height of the water at one instant, in
    # units of the amplitude A of one wave, from #1 (trough, blue) through #2 (white) to #3
    # (crest, garnet). Two dots on the left, #4 centimeters apart, mark the sources, which send
    # out ripples of wavelength #5 centimeters in step. From the sources a fan of lines spreads
    # to the right, along which strong crests and troughs alternate. They are labeled by the
    # path difference: Δs = #6 on the center line, Δs = λ about #7 degrees above and below it,
    # and Δs = #8λ about #9 degrees above and below. Between these lines run white bands where
    # the water stays still, because there the path difference is an odd number of
    # half-wavelengths and a crest from one source meets a trough from the other.
    "s131-fig-if-long": (
        "Un mapa cuadrado, de #0 centímetros de lado, muestra la altura del agua en un "
        "instante, en unidades de la amplitud A de una onda, desde #1 (valle, azul), pasando "
        "por #2 (blanco), hasta #3 (cresta, granate). Dos puntos a la izquierda, separados #4 "
        "centímetros, marcan las fuentes, que emiten en fase ondulaciones de longitud de onda "
        "#5 centímetros. Desde las fuentes se abre hacia la derecha un abanico de líneas a lo "
        "largo de las cuales se alternan crestas y valles intensos. Están rotuladas con la "
        "diferencia de camino: Δs = #6 en la línea central, Δs = λ unos #7 grados por encima y "
        "por debajo de ella, y Δs = #8λ unos #9 grados por encima y por debajo. Entre estas "
        "líneas corren bandas blancas donde el agua permanece quieta, porque allí la "
        "diferencia de camino es un número impar de semilongitudes de onda y una cresta de una "
        "fuente se encuentra con un valle de la otra."),
    # s131-fig3-alt (141 characters)
    # Logarithmic wavelength scale: FM radio, the cesium clock's microwave, visible light, and a
    # copper X-ray line span a factor of more than 10¹⁰.
    "s131-fig3-alt": (
        "Escala logarítmica de longitud de onda: radio FM, microonda del reloj de cesio, luz "
        "visible y rayos X del cobre abarcan un factor de más de 10¹⁰."),
    # s131-fig3-long (954 characters)
    # numbers: #0=3, #1=3, #2=88, #3=108, #4=3.41, #5=2.78, #6=3.26, #7=9.19, #8=380, #9=700,
    # #10=589.0, #11=632.8, #12=0.154, #13=1.95
    # The bottom axis shows wavelength on a logarithmic scale from 10⁻¹² to 10¹ meters, and the
    # top axis the matching frequency, ν = c/λ, from about #0 × 10²⁰ hertz at the left to about
    # #1 × 10⁷ hertz at the right. Region names are written in order along the bottom, from
    # X-rays through ultraviolet, infrared, and microwave to radio, without boundaries. Four
    # examples are marked by stems that rise above their regions. At the right, a pair of stems
    # ending in one square marks the FM radio band, #2 to #3 megahertz, wavelengths #4 to #5
    # meters. A diamond marks the cesium clock's microwave, #6 centimeters and #7 gigahertz. A
    # narrow shaded band marks visible light, #8 to #9 nanometers, and one circle in it marks
    # both the sodium line at #10 nanometers in air and the helium–neon laser line at #11
    # nanometers in air, too close to separate on this scale. At the left a triangle marks the
    # copper Kα₁ X-ray line at #12 nanometers, #13 × 10¹⁸ hertz.
    "s131-fig3-long": (
        "El eje inferior representa la longitud de onda en escala logarítmica, de 10⁻¹² a 10¹ "
        "metros, y el eje superior la frecuencia correspondiente, ν = c/λ, desde unos #0 × "
        "10²⁰ hertz a la izquierda hasta unos #1 × 10⁷ hertz a la derecha. Los nombres de las "
        "regiones están escritos en orden a lo largo del borde inferior, de los rayos X, "
        "pasando por el ultravioleta, el infrarrojo y las microondas, hasta la radio, sin "
        "límites. Cuatro ejemplos están marcados con tallos que suben por encima de sus "
        "regiones. A la derecha, un par de tallos que terminan en un mismo cuadrado marca la "
        "banda de radio FM, de #2 a #3 megahertz, con longitudes de onda de #4 a #5 metros. Un "
        "rombo marca la microonda del reloj de cesio, de #6 centímetros y #7 gigahertz. Una "
        "banda sombreada estrecha marca la luz visible, de #8 a #9 nanómetros, y un círculo "
        "dentro de ella marca a la vez la línea del sodio, en #10 nanómetros en el aire, y la "
        "línea del láser de helio-neón, en #11 nanómetros en el aire, demasiado próximas para "
        "separarlas en esta escala. A la izquierda, un triángulo marca la línea de rayos X Kα₁ "
        "del cobre, en #12 nanómetros, #13 × 10¹⁸ hertz."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

