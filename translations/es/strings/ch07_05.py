"""Spanish strings for Section 7.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch07/ch07_05.py; Spanish filled by the Chapter 7 translator (es_tr07), 2026-11-24.
Check: python -I translations/es/compute/run_es.py ch07_05
"""
from common import TODO  # noqa: F401

FIG = {
    # ch07_05_ethw.pdf, ch07_05_ethw.svg
    "ideal solution (Raoult's law)": "solución ideal (ley de Raoult)",
    "ethanol": "etanol",
    "water": "agua",
    "Mole fraction of ethanol in the liquid, $x_\\mathrm{ethanol}$":
        "Fracción molar de etanol en el líquido, $x_\\mathrm{etanol}$",
    "Activity coefficient": "Coeficiente de actividad",
    # ch07_05_dh.pdf, ch07_05_dh.svg
    "limiting law, $|z_+z_-|=#0$": "ley límite, $|z_+z_-|=#0$",
    "Square root of ionic strength, $(I/b°)^{1/#0}$": "Raíz cuadrada de la fuerza iónica, $(I/b°)^{1/#0}$",
    "Log of mean activity coefficient, $\\log_{10}\\,\\gamma_\\pm$":
        "Logaritmo del coeficiente de\nactividad medio, $\\log_{10}\\,\\gamma_\\pm$",
}

CSV = {
    # ch07_05_dh.csv
    "Salt": "Sal",
    "Molality/(mol kg⁻¹)": "Molalidad/(mol kg⁻¹)",
    "Square root of I/b°": "Raíz cuadrada de I/b°",
    "Mean activity coefficient, measured": "Coeficiente de actividad medio, medido",
    "log10 of mean activity coefficient, measured": "log10 del coeficiente de actividad medio, medido",
    "log10 of mean activity coefficient, limiting law": "log10 del coeficiente de actividad medio, ley límite",
    # ch07_05_ethw.csv
    "Mole fraction of ethanol, liquid": "Fracción molar de etanol, líquido",
    "Boiling point/K": "Punto de ebullición/K",
    "Mole fraction of ethanol, vapor": "Fracción molar de etanol, vapor",
    "Ethanol, activity coefficient": "Etanol, coeficiente de actividad",
    "Water, activity coefficient": "Agua, coeficiente de actividad",
}

VALUES = {
    # numbers: #0=1, #1=1
    "s75-ew-alt": (
        "Coeficientes de actividad en función de la fracción molar de etanol: ambos quedan por "
        "encima de #0, y cada uno baja a #1 cuando su componente se vuelve puro."),
    # numbers: #0=0, #1=1, #2=0.6, #3=5.6, #4=1, #5=5, #6=0.018, #7=1.26, #8=0.488, #9=1, #10=1,
    # #11=1.46, #12=0.488, #13=2.55, #14=0.972, #15=1
    "s75-ew-long": (
        "El eje horizontal representa la fracción molar de etanol en el líquido, de #0 a #1; el eje "
        "vertical, el coeficiente de actividad, de #2 a #3. Una línea punteada horizontal en #4 marca "
        "la solución ideal. El coeficiente del etanol (círculos, línea continua) vale aproximadamente "
        "#5 en la mezcla más diluida, con x = #6; baja con mucha pendiente hasta #7, con x = #8, y "
        "llega a #9 cuando el líquido se acerca al etanol puro. El coeficiente del agua (cuadrados, "
        "línea discontinua) vale #10 en el extremo rico en agua y sube despacio hasta #11, con "
        "x = #12, y hasta #13, con x = #14. Ambas curvas quedan en todo el intervalo en #15 o por "
        "encima."),
    "s75-fig-alt": (
        "Logaritmo del coeficiente de actividad medio en función de la raíz de la fuerza iónica: NaCl y CaCl2 "
        "siguen su ley límite cerca de cero y luego la superan."),
    # numbers: #0=0, #1=0.6, #2=−0.42, #3=0.02, #4=1, #5=1, #6=−0.510, #7=0.3, #8=−0.149,
    # #9=−0.279, #10=0.05, #11=0.15, #12=−0.239, #13=−0.395, #14=0.41, #15=0.1, #16=0.3,
    # #17=−0.286
    "s75-fig-long": (
        "El eje horizontal representa la raíz cuadrada de I/b°, de #0 a #1; el eje vertical, el "
        "logaritmo decimal del coeficiente de actividad medio, de #2 a #3. Una línea punteada marca "
        "el cero. Dos rectas parten del origen: la ley límite para una sal #4:#5 (continua), de "
        "pendiente #6, y la del cloruro de calcio (discontinua), con el doble de pendiente. Los valores medidos "
        "del cloruro de sodio (círculos) quedan sobre la recta continua a las fuerzas iónicas más pequeñas y se "
        "curvan por encima de ella al crecer la fuerza iónica; con #7 mol/kg llegan a #8, frente a #9 "
        "sobre la recta. Los valores medidos del cloruro de calcio (cuadrados) empiezan sobre la recta "
        "discontinua, bajan más deprisa que los del cloruro de sodio y se curvan por encima de su recta; con #10 "
        "mol/kg de cloruro de calcio (fuerza iónica de #11 mol/kg) llegan a #12, frente a #13 sobre la recta, que "
        "sale por la parte inferior de la gráfica cerca de una raíz cuadrada de #14. Los últimos "
        "cuadrados, con #15 mol/kg (fuerza iónica de #16 mol/kg), llegan a #17."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
