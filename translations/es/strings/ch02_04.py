"""Spanish strings for Section 2.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch02/ch02_04.py; filled by the translator of Chapter 2 (es_tr02, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch02_04
"""
from common import TODO  # noqa: F401

FIG = {
    # ch02_04_adiabat.pdf, ch02_04_adiabat.svg
    "adiabat": "adiabática",
    "isotherm, #0 K": "isoterma, #0 K",
}

CSV = {
    # ch02_04_adiabat.csv
    "Isotherm (#0 K), pressure/bar": "Isoterma (#0 K), presión/bar",
    "Adiabat, pressure/bar": "Adiabática, presión/bar",
    "Adiabat, temperature/K": "Adiabática, temperatura/K",
}

VALUES = {
    # s24-fg-kword: "hasta cuatro veces el volumen inicial" (no gender change)
    "s24-fg-kword": "cuatro",
    "s24-fig-alt": (
        "Presión en función del volumen: la adiabática que pasa por un punto común es más "
        "inclinada que la isoterma y, en la expansión, acaba más abajo."),
    "s24-fig-long": (
        "El eje horizontal representa el volumen, de #0 a #1 L, y el eje vertical, la presión, de "
        "#2 a #3 bar. Ambas curvas corresponden a #4 mol de aire y pasan por el estado marcado i, "
        "con #5 L y #6 bar. La isoterma discontinua, a #7 K, va desde #8 bar, a #9 L, hasta #10 "
        "bar, a #11 L. La adiabática continua es más inclinada que la isoterma en el punto donde "
        "se cruzan, el estado i. Empieza más arriba, en #12 bar, a #13 L, cruza la isoterma en el "
        "estado i y baja hasta #14 bar, a #15 L, donde el gas se ha enfriado hasta #16 K. Unos "
        "puntos marcan el estado i y los dos estados finales, en el volumen mayor."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
