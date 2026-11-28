"""Spanish strings for Section 12.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch12/ch12_02.py; filled by the translator of Chapter 12 (es_tr12, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch12_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch12_02_gauss.pdf, ch12_02_gauss.svg
    "Distance from the starting layer, $x$/µm": "Distancia a la capa inicial, $x$/µm",
    #   as received: "Concentration relative to\nthe peak at 0.01 s"
    "Concentration relative to\nthe peak at #0 s": "Concentración relativa\nal máximo a #0 s",
    # ch12_02_times.pdf, ch12_02_times.svg
    #   as received: "1 year"
    "#0 year": "#0 año",
    "glutamate, cleft": "glutamato, hendidura",
    "GFP, cytoplasm": "GFP, citoplasma",
    "oxygen,\nwater": ("oxígeno,\nagua", {"dx": -0.011}),
    "Distance, $x$": "Distancia, $x$",
    "Diffusion time, $t$/s": "Tiempo de difusión, $t$/s",
}

CSV = {
    # ch12_02_gauss.csv
    "relative concentration at #0 s": "concentración relativa a #0 s",
    "at #0 s": "a #0 s",
    # ch12_02_times.csv
    "Distance": "Distancia",
    "Time, glutamate in the synaptic cleft": "Tiempo, glutamato en la hendidura sináptica",
    "Time, oxygen in water": "Tiempo, oxígeno en agua",
    "Time, GFP in cytoplasm": "Tiempo, GFP en el citoplasma",
    # ch12_02_times.csv (body)
    "#0 days": "#0 días",
    "#0 years": "#0 años",
}

VALUES = {
    # s122-fig1-alt
    # numbers: #0=0.01, #1=1
    "s122-fig1-alt": (
        "Tres perfiles en campana del oxígeno en agua: de #0 a #1 s, la anchura se multiplica por unos tres "
        "si el tiempo se multiplica por diez, y el máximo baja."),
    # s122-fig1-long
    # numbers: #0=−200, #1=200, #2=0.01, #3=0, #4=1.05, #5=2.1, #6=0.01, #7=1, #8=6.5, #9=0.1,
    # #10=0.32, #11=20, #12=1, #13=0.10, #14=65, #15=200, #16=0.9
    "s122-fig1-long": (
        "El eje horizontal representa la distancia a la capa inicial, de #0 a #1 micrómetros, y el "
        "eje vertical, la concentración relativa al máximo a #2 s, de #3 a #4. Las tres curvas son "
        "campanas simétricas centradas en cero, calculadas para un coeficiente de difusión de "
        "#5 × 10⁻⁹ metros cuadrados por segundo. La curva continua, a #6 s, es un pico estrecho de "
        "altura #7, con puntos en ±#8 micrómetros, la raíz de su desplazamiento cuadrático medio. "
        "La curva discontinua, a #9 s, tiene altura #10 y puntos en ±#11 micrómetros. La curva de "
        "trazo y punto, a #12 s, tiene altura #13 y puntos en ±#14 micrómetros; en ±#15 "
        "micrómetros todavía vale aproximadamente el #16 por ciento de su propio máximo."),
    # s122-fig2-alt
    # numbers: #0=2
    "s122-fig2-alt": (
        "Tiempo de difusión según la distancia (ejes logarítmicos, pendiente #0): una sinapsis se "
        "cruza en menos de un microsegundo, un centímetro en horas."),
    # s122-fig2-long
    # numbers: #0=10, #1=1, #2=1, #3=1, #4=1, #5=1, #6=2, #7=3.3, #8=20, #9=0.61, #10=2.1,
    # #11=10, #12=24, #13=1, #14=6.6, #15=2.7, #16=10, #17=1.8, #18=1, #19=7.5
    "s122-fig2-long": (
        "El eje horizontal representa la distancia, de #0 nanómetros a #1 metro, y el eje "
        "vertical, el tiempo de difusión, de 10⁻⁸ a 10¹¹ segundos, ambos en escala logarítmica. "
        "Líneas punteadas horizontales marcan #2 microsegundo, #3 segundo, #4 hora y #5 año. Tres "
        "rectas de pendiente #6 dan t = x²/2D. La recta continua del glutamato en la hendidura "
        "sináptica (D = #7 × 10⁻¹⁰ metros cuadrados por segundo) lleva un círculo en la altura de "
        "la hendidura, #8 nanómetros, a #9 microsegundos. La recta discontinua del oxígeno en agua "
        "(D = #10 × 10⁻⁹) lleva cuadrados en #11 micrómetros, a #12 milisegundos, y en #13 "
        "centímetro, a #14 horas. La recta de trazo y punto de la GFP en el citoplasma "
        "(D = #15 × 10⁻¹¹) es la más alta y lleva un triángulo en #16 micrómetros, a #17 segundos. "
        "Para #18 metro, el oxígeno necesita #19 años."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
