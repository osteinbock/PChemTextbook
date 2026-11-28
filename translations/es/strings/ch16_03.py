"""Spanish strings for Section 16.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch16/ch16_03.py; Spanish by the Chapter 16 translator (es_tr16), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch16_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "z", "$l$ = 0, $m_l$ = 0", "$l$ = 1, $m_l$ = 0", "$l$ = 1, $m_l$ = ±1", "$l$ = 2, $m_l$ =
#   0", "$l$ = 2, $m_l$ = ±1", "$l$ = 2, $m_l$ = ±2"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch16_03_harmonics.csv
    "|Y|² for l = #0, m sub l = #1": "|Y|² para l = #0, m sub l = #1",
    "|Y|² for l = #0, m sub l = ±#1": "|Y|² para l = #0, m sub l = ±#1",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s163-ip-month (4 characters)
    "s163-ip-month": "julio",  # "En julio de 1970" (16.3, En la práctica)
    # s163-fig2-alt (134 characters)
    # numbers: #0=0, #1=1, #2=2
    # Six polar plots of squared spherical harmonics: a sphere for l = #0, two lobes or a ring
    # for l = #1, and more lobes and nodes for l = #2.
    "s163-fig2-alt":
        "Seis gráficas polares de armónicos esféricos al cuadrado: una esfera para l = #0, dos "
        "lóbulos o un anillo para l = #1, y más lóbulos y nodos para l = #2.",
    # s163-fig2-long (717 characters)
    # numbers: #0=0, #1=1, #2=0, #3=1, #4=2, #5=0, #6=54.7, #7=125.3, #8=1, #9=45, #10=2
    # Six panels show the squared modulus of a spherical harmonic as a closed curve in a plane
    # containing the vertical z axis, the distance from the center proportional to the density
    # in that direction; each panel is scaled to its own maximum, and dashed lines mark
    # directions of zero density. Top row, l = #0: a circle; l = #1, m sub l = #2: two lobes
    # along z and a horizontal nodal line; m sub l = ±#3: two lobes on either side of z, the cut
    # through a doughnut. Bottom row, l = #4, m sub l = #5: two large lobes along z and a
    # smaller collar, with nodal directions at #6 and #7 degrees from +z; m sub l = ±#8: four
    # lobes at #9 degrees, with zero density along z and in the horizontal plane; m sub l =
    # ±#10: a flatter doughnut.
    "s163-fig2-long":
        "Seis paneles muestran el cuadrado del módulo de un armónico esférico como una curva cerrada "
        "en un plano que contiene el eje z vertical; la distancia al centro es proporcional a la "
        "densidad en esa dirección. Cada panel está escalado a su propio máximo, y las líneas "
        "discontinuas marcan las direcciones de densidad nula. Fila superior: para l = #0, un "
        "círculo; para l = #1 y m sub l = #2, dos lóbulos a lo largo de z y una línea nodal "
        "horizontal; para m sub l = ±#3, dos lóbulos a ambos lados de z, el corte de una rosquilla. "
        "Fila inferior: para l = #4 y m sub l = #5, dos lóbulos grandes a lo largo de z y un collar "
        "menor, con direcciones nodales a #6 y a #7 grados de +z; para m sub l = ±#8, cuatro "
        "lóbulos a #9 grados, con densidad nula a lo largo de z y en el plano horizontal; para m "
        "sub l = ±#10, una rosquilla más aplanada.",
    # s163-fig1-alt (148 characters)
    # Diagram of spherical polar coordinates: a point at distance r from the origin, its polar
    # angle θ from the z axis, and its azimuth φ in the xy plane.
    "s163-fig1-alt":
        "Esquema de las coordenadas esféricas: un punto a la distancia r del origen, su ángulo "
        "polar θ desde el eje z y su azimut φ en el plano xy.",
    # s163-fig1-long (501 characters)
    # Three perpendicular axes x, y, and z meet at the origin, z pointing up. A line of length r
    # runs from the origin to a point above the xy plane, marked by a dot. The polar angle θ is
    # marked as an arc between the positive z axis and this line. A dashed line drops from the
    # point straight down to the xy plane, and a second dashed line joins the origin to its
    # foot, the projection of the point onto the plane. The azimuth φ is marked as an arc in the
    # xy plane, from the positive x axis to this projection.
    "s163-fig1-long":
        "Tres ejes perpendiculares, el eje x, el eje y y el eje z, se cortan en el origen, con z hacia arriba. Una línea "
        "de longitud r va desde el origen hasta un punto situado por encima del plano xy, marcado "
        "con un círculo relleno. El ángulo polar θ está marcado como un arco entre el semieje z "
        "positivo y esta línea. Una línea discontinua baja verticalmente desde el punto hasta el "
        "plano xy, y una segunda línea discontinua une el origen con su pie, la proyección del "
        "punto sobre el plano. El azimut φ está marcado como un arco en el plano xy, desde el "
        "semieje x positivo hasta esta proyección.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    # labels are symbols only (x, y, z, θ, φ, r): the source is used unchanged, as a Spanish figure
    "ch16_03_coords": [],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

