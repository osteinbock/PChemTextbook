"""Spanish strings for Section 13.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch13/ch13_04.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch13_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch13_04_buildup.pdf, ch13_04_buildup.svg
    #   as received: "(a) 10 electrons"
    "(a) #0 electrons": "(a) #0 electrones",
    #   as received: "(b) 100 electrons"
    "(b) #0 electrons": "(b) #0 electrones",
    #   as received: "(c) 1000 electrons"
    "(c) #0 electrons": "(c) #0 electrones",
    #   as received: "(d) 7000 electrons"
    "(d) #0 electrons": "(d) #0 electrones",
    # ch13_04_buildup.pdf, ch13_04_buildup.svg, ch13_04_slits.pdf, ch13_04_slits.svg
    "Angle from the straight-through direction, $\\theta$/µrad": (
        "Ángulo respecto de la dirección sin desviar, $\\theta$/µrad"),
    # ch13_04_slits.pdf, ch13_04_slits.svg
    #   as received: "Electrons per 20 µrad"
    "Electrons per #0 µrad": "Electrones por cada #0 µrad",
    "both slits open": "ambas rendijas\nabiertas",
    "one slit closed": "una rendija\ncerrada",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch13_04_buildup.csv, ch13_04_slits.csv
    "θ/µrad (bin center, #0 µrad bins)": "θ/µrad (centro del intervalo, intervalos de #0 µrad)",
    # ch13_04_buildup.csv
    "electrons arrived, first #0": "electrones llegados, primeros #0",
    # ch13_04_slits.csv
    "electrons, both slits open (computed run)": (
        "electrones, ambas rendijas abiertas (serie calculada)"),
    "expected electrons, one slit closed, same running time": (
        "electrones esperados, una rendija cerrada, mismo tiempo de medida"),
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s134-ds-rate-w (3 characters)
    # "un electrón por segundo" (masculine noun follows: apocope)
    "s134-ds-rate-w": "un",
    # s134-ds-hours-w (3 characters)
    "s134-ds-hours-w": "dos",  # auto from "two": check the grammar in context
    # s134-f0-alt (134 characters)
    # Sketch of a wave striking two rows of atoms d apart head-on; rays leave at the angle θ,
    # and the left ray travels Δs = d sin θ farther.
    "s134-f0-alt": (
        "Esquema de una onda que incide de frente en dos filas de átomos separadas d; los rayos "
        "salen con el ángulo θ, y el izquierdo recorre Δs = d sen θ más."),
    # s134-f0-long (798 characters)
    # Two dots on a horizontal crystal face, a distance d apart, stand for two neighboring rows
    # of atoms. From above, two parallel vertical arrows bring the incoming wave straight down
    # onto the dots, labeled as in step at both rows. From each dot a parallel arrow leaves to
    # the upper right, toward a distant detector, at the angle θ from the vertical; an arc at
    # the right dot marks θ. A dotted line runs from the right dot to the left arrow and meets
    # it at a right angle, closing a shaded right triangle whose hypotenuse is the spacing d and
    # whose angle at the right dot is again θ. The part of the left arrow inside the triangle,
    # drawn thick and labeled Δs = d sin θ, is the extra path of the left ray. Beyond the dotted
    # line, both arrows run the same length and end on one line at right angles to them.
    "s134-f0-long": (
        "Dos puntos sobre la cara horizontal de un cristal, separados una distancia d, "
        "representan dos filas vecinas de átomos. Desde arriba, dos flechas verticales "
        "paralelas llevan la onda incidente directamente hacia abajo, sobre los puntos, con el "
        "rótulo de que llega en fase a ambas filas. De cada punto sale una flecha paralela "
        "hacia arriba y a la derecha, hacia un detector lejano, formando el ángulo θ con la "
        "vertical; un arco en el punto derecho marca θ. Una línea punteada va del punto "
        "derecho a la flecha izquierda y la corta en ángulo recto, cerrando un triángulo "
        "rectángulo sombreado cuya hipotenusa es la separación d y cuyo ángulo en el punto "
        "derecho es de nuevo θ. La parte de la flecha izquierda dentro del triángulo, dibujada "
        "con trazo grueso y rotulada Δs = d sen θ, es el camino adicional del rayo izquierdo. "
        "Más allá de la línea punteada, ambas flechas tienen la misma longitud y terminan en "
        "una misma línea perpendicular a ellas."),
    # s134-fb-alt (115 characters)
    # Sketch of a wave reflected by two planes of atoms d apart at the angle θB; the lower ray
    # travels 2d sin θB farther.
    "s134-fb-alt": (
        "Esquema de una onda reflejada por dos planos de átomos separados d con el ángulo θB; "
        "el rayo inferior recorre 2d sen θB más."),
    # s134-fb-long (1239 characters)
    # numbers: #0=2
    # Three horizontal lines of evenly spaced dots stand for parallel planes of atoms, a
    # distance d apart, marked by a vertical double arrow at the right. From the upper left, two
    # parallel arrows labeled incident wave slant down to the right and strike one atom in the
    # top plane and the atom directly below it in the second plane. From these two atoms, two
    # parallel arrows labeled diffracted wave leave to the upper right. Arcs at the top atom
    # mark the angle θB between the incident arrow and the plane, and the same angle θB between
    # the plane and the diffracted arrow. A dashed arrow continues the lower incident arrow
    # beyond the second plane and is labeled direct beam; a double-headed arc between it and the
    # lower diffracted arrow is labeled #0θB. Dotted lines run from the top atom to the lower
    # incident and the lower diffracted arrow, meeting each at a right angle, and a third dotted
    # line joins the two atoms. They close two shaded right triangles whose hypotenuse is the
    # spacing d; inside the left triangle, the angle θB is marked again at the top atom. The
    # parts of the lower arrows inside the triangles, just before and after the second plane,
    # are drawn thick and each labeled d sin θB; together they are the extra path of the lower
    # ray.
    "s134-fb-long": (
        "Tres líneas horizontales de puntos igualmente espaciados representan planos paralelos "
        "de átomos, separados una distancia d, marcada con una flecha vertical de doble punta "
        "a la derecha. Desde arriba a la izquierda, dos flechas paralelas rotuladas onda "
        "incidente bajan inclinadas hacia la derecha e inciden en un átomo del plano superior "
        "y en el átomo situado justo debajo de él en el segundo plano. De estos dos átomos "
        "salen hacia arriba y a la derecha dos flechas paralelas rotuladas onda difractada. "
        "Unos arcos en el átomo superior marcan el ángulo θB entre la flecha incidente y el "
        "plano, y el mismo ángulo θB entre el plano y la flecha difractada. Una flecha "
        "discontinua prolonga la flecha incidente inferior más allá del segundo plano y está "
        "rotulada haz directo; un arco de doble punta entre ella y la flecha difractada "
        "inferior está rotulado #0θB. Unas líneas punteadas van del átomo superior a la flecha "
        "incidente inferior y a la flecha difractada inferior, cortando cada una en ángulo "
        "recto, y una tercera línea punteada une los dos átomos. Cierran dos triángulos "
        "rectángulos sombreados cuya hipotenusa es la separación d; dentro del triángulo "
        "izquierdo, el ángulo θB aparece marcado de nuevo en el átomo superior. Las partes de "
        "las flechas inferiores situadas dentro de los triángulos, justo antes y justo después "
        "del segundo plano, están dibujadas con trazo grueso y rotuladas cada una d sen θB; "
        "juntas forman el camino adicional del rayo inferior."),
    # s134-f1-alt (144 characters)
    # numbers: #0=10, #1=100, #2=1000, #3=7000
    # Four strips of dots for #0, #1, #2, and #3 electrons: scattered at first, the dots gather
    # into evenly spaced bright fringes as they add up.
    "s134-f1-alt": (
        "Cuatro paneles de puntos para #0, #1, #2 y #3 electrones: dispersos al principio, se "
        "agrupan en franjas brillantes equiespaciadas al sumarse."),
    # s134-f1-long (717 characters)
    # numbers: #0=−1200, #1=1200, #2=10, #3=100, #4=1000, #5=7000, #6=184, #7=810
    # Four horizontal strips, one above the other, share a horizontal axis: the angle from the
    # straight-through direction, from #0 to #1 microradians. Each dot is one computed arrival,
    # drawn at random from the ideal two-slit pattern; its vertical position in the strip is
    # random. Strip (a) holds #2 dots scattered with no visible order. Strip (b), with #3 dots,
    # shows more dots near the center but no clear fringes. Strip (c), with #4 dots, shows
    # vertical bands of dots separated by nearly empty gaps. Strip (d), with #5 dots, shows
    # sharp bright bands close to #6 microradians apart, brightest at the center and fading
    # toward about ±#7 microradians, with dark gaps between them where almost no electron
    # arrives.
    "s134-f1-long": (
        "Cuatro paneles horizontales, uno encima de otro, comparten un eje horizontal: el "
        "ángulo respecto de la dirección sin desviar, de #0 a #1 microrradianes. Cada punto es "
        "una llegada calculada, extraída al azar del patrón ideal de dos rendijas; su posición "
        "vertical en el panel es aleatoria. El panel (a) contiene #2 puntos dispersos sin "
        "ningún orden visible. El panel (b), con #3 puntos, muestra más puntos cerca del "
        "centro, pero ninguna franja clara. El panel (c), con #4 puntos, muestra bandas "
        "verticales de puntos separadas por huecos casi vacíos. El panel (d), con #5 puntos, "
        "muestra franjas brillantes nítidas separadas cerca de #6 microrradianes, más "
        "brillantes en el centro y cada vez más débiles hacia unos ±#7 microrradianes, con "
        "huecos oscuros entre ellas donde casi no llega ningún electrón."),
    # s134-f2-alt (139 characters)
    # Counts of electron arrivals against angle: with both slits open they rise and fall in
    # fringes; with one slit closed one broad hump remains.
    "s134-f2-alt": (
        "Llegadas de electrones en función del ángulo: con ambas rendijas abiertas suben y "
        "bajan en franjas; con una cerrada queda un solo máximo ancho."),
    # s134-f2-long (824 characters)
    # numbers: #0=−1200, #1=1200, #2=20, #3=7000, #4=184, #5=390, #6=5, #7=3500, #8=93, #9=810,
    # #10=5, #11=89
    # The horizontal axis shows the angle from the straight-through direction from #0 to #1
    # microradians, and the vertical axis the number of electrons in each bin #2 microradians
    # wide. The solid curve counts the #3 computed arrivals with both slits open; it rises and
    # falls in sharp fringes close to #4 microradians apart, peaks at #5 electrons near the
    # center and drops nearly to zero between fringes, to #6 in the emptiest bin between the
    # central and the first side fringe. The dashed curve gives the expected counts with one
    # slit closed for the same running time, about #7 electrons in all: a single smooth hump
    # with a maximum of #8 electrons per bin near the center, falling to near zero at about ±#9
    # microradians, with no fringes. At the dark fringe where the solid curve has #10 electrons,
    # the dashed curve has #11.
    "s134-f2-long": (
        "El eje horizontal representa el ángulo respecto de la dirección sin desviar, de #0 a "
        "#1 microrradianes, y el eje vertical, el número de electrones en cada intervalo de #2 "
        "microrradianes de anchura. La curva continua cuenta las #3 llegadas calculadas con "
        "ambas rendijas abiertas; sube y baja en franjas nítidas separadas cerca de #4 "
        "microrradianes, alcanza #5 electrones cerca del centro y cae casi a cero entre las "
        "franjas, hasta #6 en el intervalo más vacío entre la franja central y la primera "
        "franja lateral. La curva discontinua da los recuentos esperados con una rendija "
        "cerrada durante el mismo tiempo, unos #7 electrones en total: una sola campana suave "
        "con un máximo de #8 electrones por intervalo cerca del centro, que cae casi a cero "
        "hacia unos ±#9 microrradianes, sin franjas. En la franja oscura donde la curva "
        "continua tiene #10 electrones, la curva discontinua tiene #11."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch13_04_bragg": [
        ("{incident wave}", "{onda incidente}"),
        ("{diffracted wave}", "{onda difractada}"),
        ("{direct beam}", "{haz directo}"),
        # the sine is "sen" (estilo_es R46); the label occurs twice
        ("{$d\\sin\\theta_\\mathrm{B}$}", "{$d\\mathop{\\mathrm{sen}}\\theta_\\mathrm{B}$}", 2),
        # no English words (stay unless you add them):
        #   "{0,-\\d,-2*\\d}"
    ],
    "ch13_04_paths": [
        ("{crystal face}", "{cara del cristal}"),
        ("{incoming wave, in step\\\\at both rows}", "{onda incidente, en fase\\\\en ambas filas}"),
        ("{to a distant\\\\detector}", "{hacia un detector\\\\lejano}"),
        # the sine is "sen" (estilo_es R46)
        ("{$\\Delta s=d\\sin\\theta$}", "{$\\Delta s=d\\mathop{\\mathrm{sen}}\\theta$}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

