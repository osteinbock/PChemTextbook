"""Spanish strings for Section 11.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch11/ch11_02.py; filled by the translator of Chapter 11 (es_tr11, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch11_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch11_02_profile.pdf, ch11_02_profile.svg
    #   as received: "lowered by 32 kJ mol$^{-1}$"
    "lowered by #0 kJ mol$^{-1}$": "rebajado en #0 kJ mol$^{-1}$",
    "uncatalyzed": "no catalizada",
    #   as received: "acid,\npH 1"
    "acid,\npH #0": "ácido,\npH #0",
    "reactants": "reactivos",
    "products": "productos",
    "Reaction coordinate": "Coordenada de reacción",
    "Gibbs energy above\nreactants/(kJ mol$^{-1}$)": "Energía libre de Gibbs sobre\nlos reactivos/(kJ mol$^{-1}$)",
    # ch11_02_langmuir.pdf, ch11_02_langmuir.svg
    #   as received: "half covered\nat 2.23 bar"
    "half covered\nat #0 bar": "mitad cubierta\na #0 bar",
    "initial slope $b$": ("pendiente\ninicial $b$", {"dy": -0.05}),
    "full coverage": "recubrimiento completo",
    # "Pressure, $p$/bar": "Presión, $p$/bar",  (common.py)
    "Fractional coverage, $\\theta$": "Grado de recubrimiento, $\\theta$",
    # ch11_02_fit.pdf, ch11_02_fit.svg
    "nonlinear fit": "ajuste no lineal",
    "from straight line": "a partir de la recta",
    "Sucrose concentration, [S]/(mmol L$^{-1}$)": "Concentración de sacarosa, [S]/(mmol L$^{-1}$)",
    "Initial rate, $v$/(µmol L$^{-1}$ s$^{-1}$)": "Velocidad inicial,\n$v$/(µmol L$^{-1}$ s$^{-1}$)",
    "straight-line fit": "ajuste lineal",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "CO$_2$", "N$_2$", "(a)", "(1/[S])/(L mmol$^{-1}$)", "(1/$v$)/(L s µmol$^{-1}$)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch11_02_fit.csv
    "v/(µmol L⁻¹ s⁻¹), simulated": "v/(µmol L⁻¹ s⁻¹), simulada",
    "Standard deviation of v/(µmol L⁻¹ s⁻¹)": "Desviación estándar de v/(µmol L⁻¹ s⁻¹)",
    "v/(µmol L⁻¹ s⁻¹), weighted nonlinear fit": "v/(µmol L⁻¹ s⁻¹), ajuste no lineal ponderado",
    "v/(µmol L⁻¹ s⁻¹), unweighted straight-line fit": "v/(µmol L⁻¹ s⁻¹), ajuste lineal sin ponderación",
    "Lower end of the error bar of 1/v, #0/(v + σ)/(L s µmol⁻¹)":
        "Extremo inferior de la barra de error de 1/v, #0/(v + σ)/(L s µmol⁻¹)",
    "Upper end of the error bar of 1/v, #0/(v − σ)/(L s µmol⁻¹)":
        "Extremo superior de la barra de error de 1/v, #0/(v − σ)/(L s µmol⁻¹)",
    # ch11_02_langmuir.csv
    "Pressure, p/bar": "Presión, p/bar",
    "Coverage θ, carbon dioxide": "Grado de recubrimiento θ, dióxido de carbono",
    "Coverage θ, nitrogen": "Grado de recubrimiento θ, nitrógeno",
    # ch11_02_profile.csv
    "Path": "Camino",
    "Top of the pass above the reactants/(kJ mol⁻¹)": "Altura del punto de silla sobre los reactivos/(kJ mol⁻¹)",
    # ch11_02_profile.csv (body)
    "uncatalyzed": "no catalizado",
    "acid-catalyzed, pH #0": "catalizado por ácido, pH #0",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s112-fig1-alt (124 characters)
    # numbers: #0=32
    "s112-fig1-alt": (
        "Perfil de energía libre de Gibbs de la hidrólisis de la sacarosa: el ácido baja el punto de "
        "silla #0 kilojoules por mol y no cambia los extremos."),
    # s112-fig1-long (714 characters)
    # numbers: #0=0, #1=150, #2=131.4, #3=1, #4=99, #5=32, #6=298
    "s112-fig1-long": (
        "El eje horizontal representa la coordenada de reacción, sin escala, desde los reactivos, "
        "sacarosa y agua, a la izquierda, hasta los productos, glucosa y fructosa, a la derecha. El "
        "eje vertical representa la energía libre de Gibbs sobre los reactivos, de #0 a unos #1 "
        "kilojoules por mol. Dos curvas parten del mismo nivel de los reactivos, suben cada una "
        "hasta un punto de silla y bajan hasta el mismo nivel de los productos, dibujado por debajo de los "
        "reactivos sin escala. La curva continua, el camino no catalizado, tiene su máximo en #2 "
        "kilojoules por mol. La curva discontinua, el camino catalizado por ácido a pH #3, tiene su "
        "máximo en unos #4. Una flecha doble entre las dos cimas marca la diferencia, #5 "
        "kilojoules por mol, calculada a partir del cociente de las dos constantes de velocidad a "
        "#6 kelvin."),
    # s112-fig2-alt (147 characters)
    "s112-fig2-alt": (
        "Recubrimiento frente a presión en la zeolita H–Y: el dióxido de carbono se acerca a la "
        "saturación; el nitrógeno sigue una recta cerca de cero."),
    # s112-fig2-long (632 characters)
    # numbers: #0=0, #1=10, #2=0, #3=1, #4=298, #5=0.5, #6=2.23, #7=0.82, #8=10, #9=0.018,
    # #10=10
    "s112-fig2-long": (
        "El eje horizontal representa la presión, de #0 a #1 bar, y el eje vertical, la fracción "
        "de sitios de adsorción ocupados, de #2 a algo más de #3. Las dos curvas se calcularon con "
        "la isoterma de Langmuir y parámetros ajustados a mediciones a #4 kelvin. La curva "
        "continua del dióxido de carbono sube al principio de forma pronunciada y después se "
        "curva: pasa por #5, marcado con un círculo relleno, a #6 bar y llega a #7, a #8 bar, "
        "acercándose a la línea punteada horizontal del recubrimiento completo. Una recta punteada "
        "fina que parte del origen muestra su pendiente inicial. La curva discontinua del "
        "nitrógeno es una línea casi recta cerca del eje, que solo llega a #9, a #10 bar."),
    # s112-sim-nw (5 characters): "a siete concentraciones de sacarosa" (no gender change)
    "s112-sim-nw": "siete",
    # s112-fig3-alt (150 characters)
    "s112-fig3-alt": (
        "Las mismas velocidades enzimáticas simuladas como curva y como recta de dobles "
        "recíprocos; los dos ajustes dan constantes de Michaelis distintas."),
    # s112-fig3-long (876 characters)
    # numbers: #0=0, #1=12, #2=0, #3=170, #4=9.7, #5=25, #6=8.8, #7=22, #8=10, #9=25, #10=0,
    # #11=1.3, #12=0, #13=0.42
    "s112-fig3-long": (
        "El panel (a) representa la velocidad inicial, de #0 a #1 micromoles por litro y por "
        "segundo, en función de la concentración de sacarosa, de #2 a #3 milimoles por litro. Los "
        "#w0 puntos simulados, con barras de error, suben de forma pronunciada y después se "
        "estabilizan. La curva continua, el ajuste no lineal ponderado, se estabiliza en #4 "
        "micromoles por litro y por segundo, con una constante de Michaelis de #5 milimoles por "
        "litro; la curva discontinua, obtenida con el ajuste lineal sin ponderación, se estabiliza "
        "en #6, con una constante de Michaelis de #7. La simulación usó #8 y #9. El panel (b) "
        "representa el inverso de la velocidad, de #10 a #11 litros segundo por micromol, en "
        "función del inverso de la concentración, de #12 a #13 litros por milimol. El punto de la "
        "concentración más baja es el que queda más a la derecha y más arriba, con la barra de "
        "error más larga. Las dos rectas ajustadas se cruzan cerca de los puntos próximos al "
        "origen y se separan hacia el punto de la concentración más baja."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
