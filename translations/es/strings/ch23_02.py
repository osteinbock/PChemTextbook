"""Spanish strings for Section 23.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch23/ch23_02.py; filled by the translator of Chapter 23 (es_tr23, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch23_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch23_02_sv.pdf, ch23_02_sv.svg
    "NATA in water": "NATA en agua",
    "spectrin, native": "espectrina nativa",
    "Acrylamide concentration, [Q]/(mol L$^{-1}$)": "Concentración de acrilamida, [Q]/(mol L$^{-1}$)",
    #   as received: "Yield ratio, Φ$_{\\mathrm{F,0}}$/Φ$_{\\mathrm{F}}$"
    "Yield ratio, Φ$_{\\mathrm{F,#0}}$/Φ$_{\\mathrm{F}}$":
        "Cociente de rendimientos, Φ$_{\\mathrm{F,#0}}$/Φ$_{\\mathrm{F}}$",
    # ch23_02_fret.pdf, ch23_02_fret.svg
    "Donor–acceptor distance, $r$/nm": "Distancia donador-aceptor, $r$/nm",
    "Transfer efficiency, Φ$_{\\mathrm{T}}$": "Eficiencia de transferencia, Φ$_{\\mathrm{T}}$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$r = R_0$", "½ $R_0$", "2 $R_0$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch23_02_fret.csv
    "Transfer efficiency (R0 = #0 nm)": "Eficiencia de transferencia (R0 = #0 nm)",
    # ch23_02_sv.csv
    "Yield ratio, NATA in water": "Cociente de rendimientos, NATA en agua",
    "Yield ratio, native spectrin": "Cociente de rendimientos, espectrina nativa",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s232-fig1-alt (144 characters)
    # Jablonski diagram: absorption reaches upper levels of S₁ or S₂, the molecule relaxes to
    # the lowest level of S₁ or T₁, and emission starts there.
    "s232-fig1-alt": "Diagrama de Jablonski: la absorción llega a niveles superiores de S₁ o S₂, la "
                     "molécula se relaja al nivel más bajo de S₁ o T₁ y emite desde ahí.",
    # s232-fig1-long (1403 characters)
    # Energy rises upward; the energies are schematic. On the left are three singlet states,
    # each a thick line with thinner vibrational levels above it: the ground state S₀ at the
    # bottom, S₁ higher up, and S₂ at the top. One vibrational level of S₁, drawn to the right
    # of S₂, has the same energy as S₂. To the right, lower than S₁, is the lowest triplet state
    # T₁; its top vibrational level has the same energy as S₁. The ground state runs underneath
    # it. Straight arrows mark radiative steps and wavy arrows nonradiative steps. Two straight
    # upward arrows, labeled absorption, run from the lowest level of S₀ to an upper vibrational
    # level of S₂ and of S₁. A horizontal wavy arrow labeled IC (internal conversion) leads from
    # S₂ across to the level of S₁ with the same energy, and a wavy arrow labeled VR
    # (vibrational relaxation) leads down within S₁ to its lowest level. From the lowest level
    # of S₁, a straight downward arrow labeled fluorescence ends on an upper vibrational level
    # of S₀, a wavy arrow labeled IC leads down to S₀, and a horizontal wavy arrow labeled ISC
    # (intersystem crossing) leads right to the top level of T₁. A wavy arrow labeled VR leads
    # down within T₁ to its lowest level. From there a straight downward arrow labeled
    # phosphorescence and a wavy arrow labeled ISC lead to S₀. The fluorescence arrow is shorter
    # than the absorption arrow to S₁, and the phosphorescence arrow is shorter still.
    "s232-fig1-long": "La energía aumenta hacia arriba; las energías son esquemáticas. A la izquierda hay "
                      "tres estados singlete, cada uno una línea gruesa con niveles vibracionales más "
                      "finos por encima: el estado fundamental S₀ abajo, S₁ más arriba y S₂ en lo más "
                      "alto. Un nivel vibracional de S₁, dibujado a la derecha de S₂, tiene la misma "
                      "energía que S₂. A la derecha, más abajo que S₁, está el estado triplete más bajo, "
                      "T₁; su nivel vibracional más alto tiene la misma energía que S₁. El estado "
                      "fundamental se extiende también por debajo de T₁. Las flechas rectas marcan etapas "
                      "radiativas, y las onduladas, etapas no radiativas. Dos flechas rectas hacia arriba, "
                      "rotuladas absorción, van del nivel más bajo de S₀ a un nivel vibracional superior "
                      "de S₂ y de S₁. Una flecha ondulada horizontal rotulada IC (conversión interna) lleva "
                      "de S₂ al nivel de S₁ con la misma energía, y una flecha ondulada rotulada VR "
                      "(relajación vibracional) baja dentro de S₁ hasta su nivel más bajo. Desde el nivel "
                      "más bajo de S₁, una flecha recta hacia abajo rotulada fluorescencia termina en un "
                      "nivel vibracional superior de S₀, una flecha ondulada rotulada IC baja hasta S₀, y "
                      "una flecha ondulada horizontal rotulada ISC (cruce intersistemas) lleva hacia la "
                      "derecha hasta el nivel más alto de T₁. Una flecha ondulada rotulada VR baja dentro "
                      "de T₁ hasta su nivel más bajo. Desde allí, una flecha recta hacia abajo rotulada "
                      "fosforescencia y una flecha ondulada rotulada ISC llevan a S₀. La flecha de la "
                      "fluorescencia es más corta que la flecha de absorción hacia S₁, y la de la "
                      "fosforescencia es más corta todavía.",
    # s232-fig2-alt (149 characters)
    # numbers: #0=1
    # Graph of the fluorescence ratio against acrylamide concentration: two straight lines from
    # #0, steep for NATA in water and shallow for native spectrin.
    "s232-fig2-alt": "Cociente de fluorescencia en función de la concentración de acrilamida: dos rectas desde "
                     "#0, una empinada (NATA en agua) y otra suave (espectrina nativa).",
    # s232-fig2-long (762 characters)
    # numbers: #0=0, #1=0.20, #2=0.8, #3=5, #4=1, #5=1, #6=17.5, #7=4.50, #8=0.20, #9=4.4,
    # #10=1.9, #11=1
    # The horizontal axis shows the acrylamide concentration from #0 to #1 mol per liter, the
    # vertical axis the ratio of the fluorescence quantum yield without and with quencher, from
    # #2 to #3. Both lines are computed from the stored Stern–Volmer constants; no measured
    # points are drawn. A thin dotted horizontal line marks a ratio of #4. The solid line, for
    # the tryptophan model compound NATA in water, starts at #5 and rises with slope #6 liters
    # per mole to #7 at #8 mol per liter. The dashed line, for the tryptophans of native
    # spectrin, rises with slope #9 liters per mole to #10. In both, the excess of the ratio
    # over #11 is proportional to the quencher concentration; the slope is the product of the
    # quenching rate constant and the lifetime without quencher.
    "s232-fig2-long": "El eje horizontal representa la concentración de acrilamida, de #0 a #1 moles por "
                      "litro, y el eje vertical, el cociente entre el rendimiento cuántico de fluorescencia "
                      "sin desactivador y con él, de #2 a #3. Las dos rectas se calculan a partir de las "
                      "constantes de Stern-Volmer almacenadas; no se dibujan puntos medidos. Una línea "
                      "punteada horizontal fina marca un cociente de #4. La recta continua, para el "
                      "compuesto modelo del triptófano NATA en agua, parte de #5 y sube con una pendiente "
                      "de #6 litros por mol hasta #7, a #8 moles por litro. La recta discontinua, para los "
                      "triptófanos de la espectrina nativa, sube con una pendiente de #9 litros por mol "
                      "hasta #10. En ambas, el exceso del cociente sobre #11 es proporcional a la "
                      "concentración de desactivador; la pendiente es el producto de la constante de "
                      "velocidad de desactivación por el tiempo de vida sin desactivador.",
    # s232-fig3-alt (149 characters)
    # numbers: #0=1, #1=0
    # Graph of transfer efficiency against donor–acceptor distance: an S-shaped fall from nearly
    # #0 to nearly #1 between half and twice the Förster distance.
    "s232-fig3-alt": "Eficiencia de transferencia en función de la distancia: cae en forma "
                     "de S de casi #0 a casi #1 entre la mitad y el doble de la distancia de Förster.",
    # s232-fig3-long (567 characters)
    # numbers: #0=0, #1=16, #2=0, #3=1, #4=6.26, #5=550, #6=1, #7=0.5, #8=0, #9=3.13, #10=12.5,
    # #11=0.985, #12=0.015
    # The horizontal axis shows the donor–acceptor distance from #0 to #1 nm, the vertical axis
    # the transfer efficiency from #2 to #3. The curve is computed from the efficiency formula
    # with the Förster distance #4 nm of the dye pair Atto #5 and Atto 647N. It stays near #6 at
    # short distances, falls through #7 at the Förster distance, marked by thin dotted lines,
    # and approaches #8 at long distances. A shaded band from #9 nm to #10 nm, half to twice the
    # Förster distance, holds nearly the whole fall: the efficiency is #11 at its left edge and
    # #12 at its right edge.
    "s232-fig3-long": "El eje horizontal representa la distancia donador-aceptor, de #0 a #1 nm, y el eje "
                      "vertical, la eficiencia de transferencia, de #2 a #3. La curva se calcula con la "
                      "fórmula de la eficiencia, con la distancia de Förster de #4 nm del par de colorantes "
                      "Atto #5 y Atto 647N. A distancias cortas se mantiene cerca de #6, pasa por #7 en la "
                      "distancia de Förster, marcada con líneas punteadas finas, y tiende a #8 a "
                      "distancias largas. Una banda sombreada de #9 nm a #10 nm, de la mitad al doble de "
                      "la distancia de Förster, contiene casi toda la caída: la eficiencia vale #11 en su "
                      "borde izquierdo y #12 en su borde derecho.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch23_02_jablonski": [
        ("{singlets}", "{singletes}"),
        ("{triplet}", "{triplete}"),
        ("{Energy (schematic)}", "{Energía (esquema)}"),
        ("{Absorption}", "{Absorción}"),
        ("{Fluorescence}", "{Fluorescencia}"),
        ("{Phosphorescence}", "{Fosforescencia}"),
        # no English words (stay unless you add them):
        #   "{S$_0$}", "{S$_1$}", "{S$_2$}", "{T$_1$}", "{IC}", "{VR}", "{ISC}"
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
