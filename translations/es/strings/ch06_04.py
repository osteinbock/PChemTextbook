"""Spanish strings for Section 6.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch06/ch06_04.py; filled by the translator of Chapter 6 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch06_04
"""
from common import TODO  # noqa: F401

FIG = {
    # ch06_04_nucleation.pdf, ch06_04_nucleation.svg
    "surface term": ("término de\nsuperficie", {"dx": -0.2}),
    "bulk term,\n$p/p$* = #0": ("término de\nvolumen,\n$p/p$* = #0", {"dy": 15}),
    "sum, $p/p$* = #0": "suma, $p/p$* = #0",
    "critical radius": "radio crítico",
    "Radius of the drop, $r$/nm": "Radio de la gota, $r$/nm",
    "Gibbs energy of the drop, $\\Delta G/(k_\\mathrm{B}T)$":
        "Energía libre de Gibbs de la gota, $\\Delta G/(k_\\mathrm{B}T)$",
}

CSV = {
    "Radius/nm": "Radio/nm",
    "Surface term/(kB T)": "Término de superficie/(kB T)",
    "Bulk term/(kB T), p/p* = #0": "Término de volumen/(kB T), p/p* = #0",
    "Sum/(kB T), p/p* = #0": "Suma/(kB T), p/p* = #0",
}

VALUES = {
    "s64-fig-alt": (
        'Energía libre de Gibbs de una gota de agua según su radio: un término de superficie creciente y otro de volumen decreciente suman una curva con un máximo.'),
    # numbers: #0=0, #1=3, #2=298, #3=−200, #4=300, #5=1.2, #6=2, #7=1.3, #8=170, #9=1.52,
    # #10=2.28, #11=4, #12=42.1, #13=0.758
    "s64-fig-long": (
        'El eje horizontal representa el radio de la gota, de #0 a #1 nm, y el eje vertical, la '
        'energía libre de Gibbs de su formación a partir del vapor, en unidades de la energía '
        'térmica a #2 K, de #3 a #4. El término de superficie, discontinuo, crece con el cuadrado '
        'del radio y sale por la parte superior de la gráfica cerca de #5 nm. El término de volumen, '
        'de trazo y punto, para una sobresaturación de #6, disminuye con el cubo del radio y sale '
        'por la parte inferior cerca de #7 nm. Su suma, la curva continua, sube hasta un máximo de '
        '#8 veces la energía térmica, con un radio de #9 nm, pasa por cero en #10 nm y luego baja '
        'bruscamente. La suma punteada para una sobresaturación de #11 tiene un máximo más bajo, '
        '#12 veces la energía térmica, con un radio de #13 nm. Unos puntos marcan los dos máximos.'),
}

TIKZ = {
    "ch06_04_capillary": [
        ("{glass tube}", "{tubo de vidrio}", 2),
        ("at (0.06,0.2) {water}", "at (0.06,0.2) {agua}"),
        ("at (0.06,0.2) {mercury}", "at (0.06,0.2) {mercurio}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
