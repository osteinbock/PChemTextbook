"""Spanish strings for Section 6.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch06/ch06_01.py; filled by the translator of Chapter 6 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch06_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch06_01_water.pdf, ch06_01_water.svg
    "ice": "hielo",
    "other\nices": "otros\nhielos",
    # ch06_01_water.pdf, ch06_01_water.svg, ch06_01_co2.pdf, ch06_01_co2.svg, ch06_01_carbon.pdf, ch06_01_carbon.svg
    "liquid": "líquido",
    # ch06_01_water.pdf, ch06_01_water.svg
    "vapor": "vapor",
    # ch06_01_water.pdf, ch06_01_water.svg, ch06_01_co2.pdf, ch06_01_co2.svg
    "super-\ncritical\nfluid": "fluido\nsuper-\ncrítico",
    # ch06_01_water.pdf, ch06_01_water.svg, ch06_01_co2.pdf, ch06_01_co2.svg, ch06_01_carbon.pdf, ch06_01_carbon.svg
    "triple point": "punto triple",
    # ch06_01_water.pdf, ch06_01_water.svg, ch06_01_co2.pdf, ch06_01_co2.svg
    "critical point": "punto crítico",
    # ch06_01_water.pdf, ch06_01_water.svg
    "Pressure, $p$/Pa": "Presión, $p$/Pa",
    # ch06_01_co2.pdf, ch06_01_co2.svg
    "solid": "sólido",
    "gas": "gas",
    "dry ice": "hielo seco",
    # ch06_01_carbon.pdf, ch06_01_carbon.svg
    "diamond": "diamante",
    "graphite": "grafito",
    "calculated": "calculada",
    "extrapolated": "extrapolada",
    "simpler estimate": "estimación más sencilla",
    "Pressure, $p$/GPa": "Presión, $p$/GPa",
    "triple\npoint": "punto\ntriple",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch06_01_carbon.csv
    "Feature": "Elemento",
    "Pressure/GPa": "Presión/GPa",
    "Status": "Tipo de valor",
    # ch06_01_carbon.csv (body)
    "graphite and diamond (lowest pressure of diamond stability)":
        "grafito y diamante (presión mínima de estabilidad del diamante)",
    "extrapolated": "extrapolado",
    "graphite and diamond": "grafito y diamante",
    "calculated from calorimetric and density data": "calculado a partir de datos calorimétricos y de densidad",
    "simpler estimate, constant volume change": "estimación más sencilla, variación de volumen constante",
    "calculated": "calculado",
    "graphite, diamond, and liquid (triple point)": "grafito, diamante y líquido (punto triple)",
    "approximate: temperature range of later experiments; pressure of the first estimate, ±#0 GPa":
        "aproximado: intervalo de temperatura de experimentos posteriores; presión de la primera estimación, ±#0 GPa",
    "graphite, liquid, and vapor (triple point)": "grafito, líquido y vapor (punto triple)",
    "approximate": "aproximado",
    # ch06_01_co2.csv, ch06_01_water.csv
    "Boundary": "Curva de coexistencia",
    # ch06_01_co2.csv (body)
    "solid and gas": "sólido y gas",
    "solid and gas (#0 atm)": "sólido y gas (#0 atm)",
    "triple point": "punto triple",
    "solid and liquid": "sólido y líquido",
    "liquid and gas": "líquido y gas",
    # ch06_01_co2.csv, ch06_01_water.csv (body)
    "critical point": "punto crítico",
    # ch06_01_water.csv
    "Pressure/Pa": "Presión/Pa",
    # ch06_01_water.csv (body)
    "ice Ih and vapor": "hielo Ih y vapor",
    "triple point (ice Ih, liquid, vapor)": "punto triple (hielo Ih, líquido, vapor)",
    "ice Ih and liquid": "hielo Ih y líquido",
    "triple point (ice Ih - ice III - liquid)": "punto triple (hielo Ih - hielo III - líquido)",
    "triple point (ice III - ice V - liquid)": "punto triple (hielo III - hielo V - líquido)",
    "triple point (ice V - ice VI - liquid)": "punto triple (hielo V - hielo VI - líquido)",
    "ice III and liquid": "hielo III y líquido",
    "ice V and liquid": "hielo V y líquido",
    "ice VI and liquid": "hielo VI y líquido",
    "liquid and vapor": "líquido y vapor",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    "s61-fw-alt": (
        'Diagrama de fases del agua, con eje de presión logarítmico: tres líneas se unen en el '
        'punto triple y la de presión de vapor acaba en el punto crítico.'),
    # numbers: #0=150, #1=750, #2=1, #3=1, #4=1, #5=213, #6=273.16, #7=611.657, #8=647.10,
    # #9=220.64, #10=209, #11=251.2, #12=1, #13=300, #14=209, #15=632, #16=1, #17=101,325,
    # #18=273.15, #19=373.12
    "s61-fw-long": (
        'El eje horizontal representa la temperatura, de #0 a #1 K; el eje vertical representa la '
        'presión en escala logarítmica, de #2 Pa a #3 GPa (mil millones de pascales). La curva de '
        'sublimación sube desde #4 Pa, a #5 K, hasta el punto triple (círculo relleno), a #6 K y '
        '#7 Pa. Desde allí, la curva de presión de vapor sube hasta el punto crítico (círculo '
        'relleno), a #8 K y #9 bar, donde termina. La línea de fusión del hielo Ih asciende casi '
        'verticalmente y se inclina ligeramente hacia temperaturas más bajas, hasta alcanzar '
        '#10 MPa, a #11 K; por encima, el líquido limita con hielos de alta presión, y la línea '
        'alcanza #12 GPa, a #13 K. Los círculos vacíos marcan #w0 puntos triples del líquido con '
        'dos hielos, entre #14 y #15 MPa. Una línea discontinua a #16 atm (#17 Pa) corta la línea '
        'de fusión a #18 K y la curva de presión de vapor a #19 K (cuadrados vacíos). Las áreas '
        'están rotuladas hielo, otros hielos, líquido, vapor y fluido supercrítico; las guías '
        'punteadas a la temperatura y la presión críticas no son curvas de coexistencia.'),
    # numbers: #0=1, #1=1
    "s61-fc-alt": (
        'Diagrama de fases del dióxido de carbono, presión en escala logarítmica: el punto triple '
        'supera #0 atm, así que a #1 atm el sólido pasa directamente a gas.'),
    # numbers: #0=170, #1=340, #2=0.1, #3=1,000, #4=0.10, #5=170, #6=216.59, #7=5.18, #8=304.13,
    # #9=73.77, #10=1,000, #11=236, #12=1, #13=1.01325, #14=194.7
    "s61-fc-long": (
        'El eje horizontal representa la temperatura, de #0 a #1 K; el eje vertical representa la '
        'presión en escala logarítmica, de #2 a #3 bar. La curva de sublimación sube desde #4 bar, '
        'a #5 K, hasta el punto triple, a #6 K y #7 bar. Desde allí, la curva de presión de vapor '
        'sube hasta el punto crítico, a #8 K y #9 bar, donde termina, y la línea de fusión sube con '
        'fuerte pendiente y se inclina hacia temperaturas más altas, hasta alcanzar #10 bar, a '
        '#11 K. Una línea discontinua a #12 atm (#13 bar) queda por debajo del punto triple y corta '
        'solo la curva de sublimación, a #14 K, en el punto rotulado hielo seco. Las áreas están '
        'rotuladas sólido, líquido, gas y fluido supercrítico; las guías punteadas a la temperatura '
        'y la presión críticas no son curvas de coexistencia.'),
    # numbers: #0=1.3
    "s61-fk-alt": (
        'Diagrama de fases del carbono (dos paneles): el diamante es estable solo por encima de una línea '
        'que parte de unos #0 GPa; a alta temperatura es aproximado.'),
    # numbers: #0=0, #1=500, #2=1.2, #3=2.2, #4=273, #5=470, #6=1.6, #7=2.0, #8=1.3, #9=0,
    # #10=298.15, #11=1.5, #12=0, #13=6,000, #14=0, #15=14, #16=4,400, #17=4,800, #18=11.5,
    # #19=13.5, #20=5,000, #21=10
    "s61-fk-long": (
        'El panel (a) representa la temperatura, de #0 a #1 K, y la presión, de #2 a #3 GPa. La '
        'línea grafito–diamante, continua entre #4 y #5 K, donde se calcula a partir de datos '
        'calorimétricos y de densidad, sube de #6 a #7 GPa; una extrapolación discontinua alcanza '
        '#8 GPa, a #9 K. El diamante está por encima de la línea, y el grafito, por debajo. Un '
        'rombo vacío a #10 K y unos #11 GPa, justo por debajo de la línea, marca una estimación más '
        'sencilla que toma la variación de volumen como constante. El panel (b) representa el '
        'diagrama completo, con la temperatura de #12 a #13 K y la presión de #14 a #15 GPa. Una '
        'guía recta discontinua prolonga la línea grafito–diamante hasta un rectángulo sombreado, '
        'el punto triple grafito–diamante–líquido aproximado, entre #16 y #17 K y entre #18 y '
        '#19 GPa. Un círculo relleno cerca de #20 K, sobre el eje de temperatura, marca el punto '
        'triple grafito–líquido–vapor, a unos #21 MPa. Las líneas de fusión no se dibujan; el '
        'líquido está rotulado a la derecha.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
