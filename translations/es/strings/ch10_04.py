"""Spanish strings for Section 10.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-23 from
book/compute/ch10/ch10_04.py; filled by the translator of 10.4 (pilot, 2026-11-23).
Check: python -I translations/es/compute/run_es.py ch10_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch10_04_plot.pdf, ch10_04_plot.svg
    "least-squares line": "recta de mínimos cuadrados",
    "circles: canister A\nsquares: canister B": "círculos: recipiente A\ncuadrados: recipiente B",
    # ch10_04_plot.pdf, ch10_04_plot.svg, ch10_04_curved.pdf, ch10_04_curved.svg
    #   as received: "Inverse temperature, 1000 K/$T$"
    "Inverse temperature, #0 K/$T$": "Temperatura inversa, #0 K/$T$",
    "Rate constant,\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)]":
        "Constante de velocidad,\nln[$k$/(cm$^3$ molécula$^{-1}$ s$^{-1}$)]",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    # ch10_04_curved.pdf, ch10_04_curved.svg
    #   as received: "measured, 1234 K"
    "measured, #0 K": "medido, #0 K",
    "three-parameter\nexpression": "expresión de\ntres parámetros",
    # three lines: on two, "Arrhenius," reached the dashed line
    "Arrhenius line,\nextended": "recta de\nArrhenius,\nprolongada",
    "range of\nthe line": "intervalo\nde la recta",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch10_04_curved.csv, ch10_04_plot.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    # ch10_04_curved.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], three-parameter expression (#0–#1 K), extended":
        "ln[k/(cm³ molécula⁻¹ s⁻¹)], expresión de tres parámetros (#0–#1 K), prolongada",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line (#0–#1 K), extended":
        "ln[k/(cm³ molécula⁻¹ s⁻¹)], recta de Arrhenius (#0–#1 K), prolongada",
    # ch10_04_curved.csv, ch10_04_plot.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured": "ln[k/(cm³ molécula⁻¹ s⁻¹)], medido",
    # ch10_04_curved.csv
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, lower end of error bar":
        "ln[k/(cm³ molécula⁻¹ s⁻¹)], medido, extremo inferior de la barra de error",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, upper end of error bar":
        "ln[k/(cm³ molécula⁻¹ s⁻¹)], medido, extremo superior de la barra de error",
    "Local activation energy/(kJ mol⁻¹), three-parameter":
        "Energía de activación local/(kJ mol⁻¹), expresión de tres parámetros",
    # ch10_04_plot.csv
    "Canister": "Recipiente",
    "k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), measured": "k/(10⁻¹⁴ cm³ molécula⁻¹ s⁻¹), medida",
    "Uncertainty of k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)": "Incertidumbre de k/(10⁻¹⁴ cm³ molécula⁻¹ s⁻¹)",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], least-squares line":
        "ln[k/(cm³ molécula⁻¹ s⁻¹)], recta de mínimos cuadrados",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s104-b-nT: "siete temperaturas nominales" (feminine plural; no gender change)
    "s104-b-nT": "siete",
    # s104-e4-ratio: "unas cuatro veces"
    "s104-e4-ratio": "cuatro",
    "s104-fig1-alt": (
        "Gráfica de ln k en función de 1/T para hidroxilo + metano: catorce puntos medidos quedan cerca de "
        "una recta cuya pendiente da la energía de activación."),
    "s104-fig1-long": (
        "El eje horizontal representa la temperatura inversa, #0 kelvin dividido por T, de #1 a "
        "#2; una escala en el borde superior indica la propia temperatura, de #3 a #4 kelvin. El "
        "eje vertical representa el logaritmo natural de la constante de velocidad k de la reacción del radical hidroxilo con el metano "
        "en centímetros cúbicos por molécula y por segundo, de #5 a #6. Catorce puntos medidos, "
        "siete con metano del recipiente A (círculos vacíos grandes) y siete con metano del "
        "recipiente B (cuadrados vacíos pequeños), están a siete temperaturas nominales entre #7 "
        "y #8 kelvin, cada uno con una barra de error vertical corta. Los puntos siguen una recta "
        "de mínimos cuadrados que sube desde #9 en el punto de temperatura más baja (a la derecha) "
        "hasta #10 en el de temperatura más alta (a la izquierda); su pendiente es #11 por unidad del eje, es decir, #12 "
        "kelvin. La dispersión de los puntos alrededor de la recta es de aproximadamente #13 por "
        "ciento en k."),
    "s104-fig2-alt": (
        "ln k en función de 1/T para hidroxilo + metano, de #0 a #1 K: la curva recomendada se "
        "curva hacia arriba, muy por encima de la recta prolongada."),
    "s104-fig2-long": (
        "El eje horizontal representa la temperatura inversa, #0 kelvin dividido por T, de #1 a "
        "#2; una escala en el borde superior marca #3, #4, #5 y #6 kelvin. El eje vertical "
        "representa el logaritmo natural de la constante de velocidad k de la reacción del radical hidroxilo con el metano en "
        "centímetros cúbicos por molécula y por segundo, de #7 a #8. Una banda sombreada marca el "
        "intervalo de #9 a #10 kelvin, el de la expresión de Arrhenius recomendada. Su recta "
        "(discontinua) va desde #11, a #12 kelvin, hasta #13, a #14 kelvin. La expresión de tres parámetros "
        "(curva continua), ajustada a mediciones entre #15 y #16 kelvin y dibujada más allá de "
        "ellas, sigue la recta dentro de la banda y se curva por encima de ella a temperaturas más "
        "altas, hasta alcanzar #17, a #18 kelvin. Un único punto medido a #19 kelvin (cuadrado "
        "vacío, con una barra de error) está en #20, sobre la curva; su k es unas #21 veces la "
        "que da la recta."),
    "s104-fig3-alt": (
        "Perfil de energía esquemático: la energía sube desde los reactivos hasta una barrera y "
        "baja hasta productos situados más arriba que los reactivos."),
    "s104-fig3-long": (
        "La energía se representa hacia arriba en función del progreso de la reacción, sin "
        "escala. Una línea horizontal a la izquierda marca los reactivos. La curva sube de forma "
        "pronunciada hasta un único máximo suave, rotulado cima de la barrera, y baja hasta una "
        "línea horizontal a la derecha, los productos, que quedan algo por encima de la mitad de "
        "la altura. Una flecha de doble punta a la izquierda va del nivel de los reactivos a la "
        "cima: la energía de activación de la reacción directa. Una segunda flecha, a la derecha, "
        "va del nivel de los productos a la cima: la energía de activación de la reacción "
        "inversa. Una tercera flecha, en el extremo derecho, va del nivel de los reactivos, "
        "prolongado con una línea punteada, al nivel de los productos, y está rotulada con la "
        "diferencia de las dos energías de activación."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch10_04_profile": [
        ("{Energy}", "{Energía}"),
        ("{Progress of the reaction}", "{Progreso de la reacción}"),
        ("{reactants}", "{reactivos}"),
        ("{products}", "{productos}"),
        ("{top of the barrier}", "{cima de la barrera}"),
        ("{$E_\\mathrm{a,f}$}", "{$E_{\\mathrm{a,dir}}$}"),
        ("{$E_\\mathrm{a,r}$}", "{$E_{\\mathrm{a,inv}}$}"),
        ("{$E_\\mathrm{a,f}-E_\\mathrm{a,r}$}", "{$E_{\\mathrm{a,dir}}-E_{\\mathrm{a,inv}}$}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
