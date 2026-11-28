"""Spanish strings for Section 17.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch17/ch17_02.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch17_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch17_02_rdf1s.pdf, ch17_02_rdf1s.svg
    "Density, $|\\psi|^2\\pi a_0^3$": "Densidad, $|\\psi|^2\\pi a_0^3$",
    "largest at the nucleus": "máxima en el núcleo",
    "peak at $r=a_0$": "máximo en $r=a_0$",
    # ch17_02_rdf1s.pdf, ch17_02_rdf1s.svg, ch17_02_rdf.pdf, ch17_02_rdf.svg
    "Radial distribution, $P a_0$": "Distribución radial, $P a_0$",
    "Distance from the nucleus, $r/a_0$": "Distancia al núcleo, $r/a_0$",
    # ch17_02_orb3d.pdf, ch17_02_orb3d.svg (version 2.1.1: six panels)
    "3p$_z$, cut open": "3p$_z$, en corte",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "$4\\pi r^2|\\psi(0)|^2$", "(b)", "1s", "$n$ = 1", "2s", "2p", "$n$ = 2", "3s", "3p",
#   "3d", "$n$ = 3", "(c)", "$x/a_0$", "$z/a_0$", "2p$_x$", "2p$_z$", "$y/a_0$", "3d$_{xy}$",
#   "3d$_{z^2}$", "$x$", "$y$", "$z$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch17_02_orb3d.csv
    "Orbital": "Orbital",
    "Polar angle θ (degrees)": "Ángulo polar θ (grados)",
    "Azimuth φ (degrees)": "Azimut φ (grados)",
    "Sign of ψ": "Signo de ψ",
    "Inner radius, r/a0": "Radio interior, r/a0",
    "Outer radius, r/a0": "Radio exterior, r/a0",
    # ch17_02_orb3d.csv (body)
    "#0 (node)": "#0 (nodo)",
    "3p z, inner lobe": "3p z, lóbulo interno",
    "3p z, outer lobe": "3p z, lóbulo externo",
    "none": "ninguno",
    # ch17_02_rdf1s.csv
    "density |ψ|² × π a0³": "densidad |ψ|² × π a0³",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s172-f1-alt (146 characters)
    # Two graphs for hydrogen 1s: the probability density is largest at the nucleus; the radial
    # distribution is zero there and peaks at one Bohr radius.
    "s172-f1-alt": "Dos gráficas del 1s del hidrógeno: densidad de probabilidad máxima en el núcleo; distribución radial nula allí y máxima a un radio de Bohr.",
    # s172-f1-long (744 characters)
    # numbers: #0=0, #1=5, #2=1, #3=0.135, #4=0.000045, #5=0.541, #6=0.0045, #7=0.4
    # Both panels share a horizontal axis of distance from the nucleus, from #0 to #1 Bohr
    # radii. Panel a shows the probability density in units of one over pi times the Bohr radius
    # cubed: it is #2 at the nucleus and falls steadily, to #3 at one Bohr radius and #4 at
    # five. Panel b shows the radial distribution function in units of one over the Bohr radius:
    # it is zero at the nucleus, rises to a single peak of #5 at one Bohr radius, marked by a
    # dot, and falls to #6 at five Bohr radii. A dotted curve, four pi r squared times the
    # density at the nucleus, rises from zero as the square of the distance and is drawn up to
    # about #7 Bohr radii; the radial distribution follows it at small distances and falls below
    # it as the density drops.
    "s172-f1-long": "Ambos paneles comparten un eje horizontal de distancia al núcleo, de #0 a #1 radios de Bohr. El panel a muestra la densidad de probabilidad en unidades de uno dividido entre el producto de pi por el cubo del radio de Bohr: vale #2 en el núcleo y disminuye monótonamente, hasta #3, a un radio de Bohr, y #4, a cinco. El panel b muestra la función de distribución radial en unidades de uno dividido por el radio de Bohr: vale cero en el núcleo, sube hasta un único máximo de #5, a un radio de Bohr, marcado con un punto, y baja hasta #6, a cinco radios de Bohr. Una curva punteada, cuatro pi por r al cuadrado por la densidad en el núcleo, sube desde cero como el cuadrado de la distancia y está dibujada hasta unos #7 radios de Bohr; la distribución radial la sigue a distancias pequeñas y queda por debajo de ella a medida que la densidad disminuye.",
    # s172-f2-alt (140 characters)
    # numbers: #0=1, #1=2, #2=3
    # Three graphs of the radial distribution for n = #0, #1, and #2: each step in n moves the
    # distribution outward and, for the same l, adds a node.
    "s172-f2-alt": "Tres gráficas de la distribución radial para n = #0, #1 y #2: cada paso en n desplaza la distribución hacia fuera y, para un mismo l, añade un nodo.",
    # s172-f2-long (695 characters)
    # numbers: #0=0, #1=25, #2=1, #3=0.54, #4=1, #5=2, #6=0.19, #7=5.2, #8=2, #9=0.20, #10=4,
    # #11=3, #12=13, #13=1.9, #14=7.1, #15=6, #16=0.11, #17=9
    # Three stacked panels share a horizontal axis of distance from the nucleus, #0 to #1 Bohr
    # radii; the vertical axis is the radial distribution in units of inverse Bohr radii. Solid
    # curves are s orbitals, dashed curves p orbitals, and the dash-dot curve the d orbital.
    # Panel a, n = #2: the 1s curve has one peak, #3 at #4 Bohr radius. Panel b, n = #5: 2s has
    # a small inner peak and a main peak of #6 at #7, with a node at #8; 2p has one peak of #9
    # at #10. Panel c, n = #11: 3s has three peaks, the largest near #12, with nodes at #13 and
    # #14; 3p has two peaks with a node at #15; 3d has one peak of #16 at #17. Dots mark these
    # single peaks of 1s, 2p, and 3d, the curves with the largest l of their shell.
    "s172-f2-long": "Tres paneles superpuestos comparten un eje horizontal de distancia al núcleo, de #0 a #1 radios de Bohr; el eje vertical representa la distribución radial en unidades de radios de Bohr inversos. Las curvas continuas son orbitales s; las discontinuas, orbitales p, y la de trazo y punto, el orbital d. Panel a, n = #2: la curva 1s tiene un máximo, de #3, a #4 radio de Bohr. Panel b, n = #5: el 2s tiene un pequeño máximo interno y un máximo principal de #6, a #7, con un nodo en #8; el 2p tiene un máximo de #9, a #10. Panel c, n = #11: el 3s tiene tres máximos, el mayor cerca de #12, con nodos en #13 y #14; el 3p tiene dos máximos con un nodo en #15; el 3d tiene un máximo de #16, a #17. Unos puntos marcan estos máximos únicos del 1s, el 2p y el 3d, las curvas con el mayor l de su capa.",
    # s172-f3-alt (148 characters)
    # Four cuts through boundary surfaces: 2p x and 2p z are pairs of lobes of opposite sign, 3d
    # xy has four lobes, and 3d z squared two lobes and a ring.
    "s172-f3-alt": "Cortes de superficies límite: 2p x y 2p z, pares de lóbulos de signo opuesto; 3d xy, cuatro lóbulos; 3d z al cuadrado, dos lóbulos y un anillo.",
    # s172-f3-long (777 characters)
    # numbers: #0=90, #1=9.1, #2=0, #3=0, #4=18, #5=0, #6=0, #7=54.7
    # Four square cuts through the nucleus, axes in Bohr radii, show the surface enclosing #0
    # percent of the probability. Positive lobes are filled, negative lobes hatched with dashed
    # outlines, and dotted lines mark nodes. Upper left, 2p x: two lobes along the x axis,
    # positive at positive x, reaching #1 Bohr radii from the nucleus, split by the plane x =
    # #2. Upper right, 2p z: the same lobes along z, split by z = #3. Lower left, 3d xy: four
    # lobes between the axes, positive where x and y have the same sign, reaching #4 Bohr radii
    # from the nucleus, with nodal planes x = #5 and y = #6. Lower right, 3d z squared: two
    # large positive lobes along z and two small negative lobes along x, cut from a negative
    # ring; dotted lines at #7 degrees from the z axis mark the nodal double cone.
    "s172-f3-long": "Cuatro cortes cuadrados que pasan por el núcleo, con los ejes en radios de Bohr, muestran la superficie que encierra el #0 por ciento de la probabilidad. Los lóbulos positivos están rellenos; los negativos, rayados y con contorno discontinuo, y las líneas punteadas marcan los nodos. Arriba a la izquierda, 2p x: dos lóbulos a lo largo del eje x, positivo el de x positiva, que llegan a #1 radios de Bohr del núcleo, separados por el plano x = #2. Arriba a la derecha, 2p z: los mismos lóbulos a lo largo de z, separados por z = #3. Abajo a la izquierda, 3d xy: cuatro lóbulos entre los ejes, positivos donde la coordenada x tiene el mismo signo que la coordenada y, que llegan a #4 radios de Bohr del núcleo, con los planos nodales x = #5 e y = #6. Abajo a la derecha, 3d z al cuadrado: dos grandes lóbulos positivos a lo largo de z y dos pequeños lóbulos negativos a lo largo de x, que son el corte de un anillo negativo; unas líneas punteadas a #7 grados del eje z marcan el doble cono nodal.",
    # s172-f4-alt (2.1.1)
    # Three-dimensional boundary surfaces of 1s, 2p z, 3p z (cut open), 3d z squared, 3d xy, and
    # 4f xyz; gaps between lobes mark nodes.
    "s172-f4-alt": "Superficies límite en el espacio de 1s, 2p z, 3p z (en corte), 3d z al cuadrado, 3d xy y 4f xyz; los huecos entre lóbulos marcan nodos.",
    # s172-f4-long (2.1.1)
    # numbers: #0=90, #1=2.66, #2=9.1, #3=5.6, #4=21, #5=6, #6=19, #7=16, #8=54.7, #9=18, #10=30
    # Six panels show the surfaces of constant absolute psi enclosing #0 percent of the
    # probability; light lobes, marked plus, are positive, dark lobes, marked minus, negative.
    # Distances are in Bohr radii. 1s: a sphere of radius #1. 2p z: a positive lobe above and a
    # negative lobe below the nodal xy plane, reaching #2. 3p z, front quarter cut away: in each
    # half a small inner lobe, reaching #3, inside a bowl-shaped outer lobe of opposite sign,
    # reaching #4, beyond the nodal sphere of radius #5. 3d z squared: positive lobes along z,
    # reaching #6, a negative ring, reaching #7, and nodal cones at #8 degrees from z between
    # them. 3d xy, seen from above: four lobes between the axes, alternating in sign, reaching
    # #9. 4f xyz: eight lobes toward the cube corners, reaching #10, alternating in sign across
    # the nodal planes xy, yz, and xz.
    "s172-f4-long": "Seis paneles muestran las superficies en las que el valor absoluto de psi es constante y que encierran el #0 por ciento de la probabilidad. Los lóbulos claros, marcados con más, son positivos, y los oscuros, marcados con menos, negativos. Las distancias están en radios de Bohr. 1s: una esfera de radio #1. 2p z: un lóbulo positivo por encima y uno negativo por debajo del plano nodal xy, que llegan a #2. 3p z, sin la cuarta parte delantera: en cada mitad, un pequeño lóbulo interno, que llega a #3, dentro de un lóbulo externo en forma de cuenco y de signo opuesto, que llega a #4, fuera de la esfera nodal de radio #5. 3d z al cuadrado: lóbulos positivos a lo largo de z, que llegan a #6, un anillo negativo, que llega a #7, y entre ellos los conos nodales, a #8 grados de z. 3d xy, visto desde arriba: cuatro lóbulos entre los ejes, de signo alterno, que llegan a #9. 4f xyz: ocho lóbulos dirigidos hacia los vértices de un cubo, que llegan a #10; su signo cambia al cruzar cada uno de los planos nodales xy, yz y xz.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

