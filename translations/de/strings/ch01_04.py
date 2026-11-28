"""German strings for Section 1.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch01/ch01_04.py; filled by the Chapter 1 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch01_04 --trust-english-out
"""
from common import TODO  # noqa: F401

FIG = {
    # ch01_04_isotherms.pdf, ch01_04_isotherms.svg
    "critical point": ("kritischer Punkt", {"fontsize": 7, "dx": -0.01, "dy": -0.8}),   # B16
    "minimum": "Minimum",
    "maximum": "Maximum",
    # ch01_04_corresponding.pdf, ch01_04_corresponding.svg
    "ideal gas": "ideales Gas",
    # B18 (book build): the legend entry ended on the markers at p_r = 5
    "carbon dioxide": ("Kohlenstoff-\ndioxid", {"only": "ch01_04_corresponding"}),
    "Reduced pressure, $p_\\mathrm{r}$": "Reduzierter Druck, $p_\\mathrm{r}$",
    # term base: compression factor = Realgasfaktor (common.py has "Kompressionsfaktor")
    "Compression factor, $Z$": "Realgasfaktor, $Z$",
}

CSV = {
    # ch01_04_corresponding.csv
    "Reduced pressure": "Reduzierter Druck",
    "Z, nitrogen, Tr = #0": "Z, Stickstoff, Tr = #0",
    "Z, argon, Tr = #0": "Z, Argon, Tr = #0",
    "Z, methane, Tr = #0": "Z, Methan, Tr = #0",
    "Z, carbon dioxide, Tr = #0": "Z, Kohlenstoffdioxid, Tr = #0",
    # ch01_04_isotherms.csv
    "Molar volume/(L mol-1)": "Molares Volumen/(L mol-1)",
    "Pressure at #0 K/bar": "Druck bei #0 K/bar",
}

VALUES = {
    "s14-f1-alt": "Drei Van-der-Waals-Isothermen von Kohlenstoffdioxid: glatt bei und oberhalb der kritischen "
                  "Temperatur, mit einer Schleife bei #0 K.",
    "s14-f1-long": "Die waagerechte Achse zeigt das molare Volumen von #0 bis #1 L pro Mol, die senkrechte "
                   "Achse den Druck von #2 bis #3 bar. Alle drei Kurven sind aus der Van-der-Waals-Gleichung "
                   "mit den Konstanten von Kohlenstoffdioxid berechnet. Die gepunktete Isotherme für #4 K "
                   "fällt mit wachsendem Volumen monoton ab. Die durchgezogene Isotherme bei der kritischen "
                   "Temperatur, #5 K, fällt ebenfalls überall, wird aber am kritischen Punkt waagerecht, bei "
                   "#6 L pro Mol und #7 bar, durch einen Punkt markiert. Die gestrichelte Isotherme für #8 K "
                   "fällt bei kleinem Volumen steil auf ein Minimum von #9 bar bei #10 L pro Mol, steigt auf "
                   "ein Maximum von #11 bar bei #12 L pro Mol und fällt dann wieder. Bei großem Volumen nähern "
                   "sich die drei Kurven einander und dem Verhalten des idealen Gases.",
    "s14-f2-alt": "Realgasfaktor gegen reduzierten Druck: Vier Gase liegen bei der reduzierten Temperatur #0 "
                  "fast auf einer Kurve und bei #1 auf einer anderen.",
    "s14-f2-long": "Die waagerechte Achse zeigt den reduzierten Druck von #0 bis #1, die senkrechte Achse den "
                   "Realgasfaktor Z von #2 bis #3; eine gepunktete Linie markiert Z = #4, das ideale Gas. Werte "
                   "für Stickstoff (Kreise), Argon (Quadrate), Methan (Dreiecke) und Kohlenstoffdioxid "
                   "(Rauten), alle als offene Symbole verschiedener Größe gezeichnet und aus "
                   "Referenz-Zustandsgleichungen berechnet, die an Messdaten angepasst sind, sind bei "
                   "reduzierten Drücken von #5 bis #6 aufgetragen. Bei der reduzierten Temperatur #7 (das "
                   "untere Band) fällt Z von #8 auf ein Minimum nahe dem reduzierten Druck #9 und steigt dann "
                   "wieder, beim höchsten Druck auf #10 bis #11. Das Minimum beträgt #12 bis #13 für "
                   "Stickstoff, Argon und Methan und #14 für Kohlenstoffdioxid. Bei der reduzierten Temperatur "
                   "#15 (das obere Band) bleibt Z zwischen #16 und #17. Bei gleicher reduzierter Temperatur "
                   "und gleichem reduziertem Druck unterscheiden sich die vier Gase um höchstens #18 Prozent.",
}

TIKZ = {
}
TIKZ_KEEP = []
