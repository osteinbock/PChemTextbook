"""German strings for Section 1.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch01/ch01_02.py; filled by the Chapter 1 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch01_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch01_02_mb_speeds.pdf, ch01_02_mb_speeds.svg
    "area #0": ("Fläche #0", {"dx": -12, "dy": -0.02}),   # B17 (book build): off the dashed curve
    "Speed, $v$/(m s$^{-1}$)": "Geschwindigkeit, $v$/(m s$^{-1}$)",
    "Distribution, $f$/(10$^{-3}$ s m$^{-1}$)": "Verteilung, $f$/(10$^{-3}$ s m$^{-1}$)",
}

CSV = {
    # ch01_02_mb_speeds.csv
    "Speed/(m s−1)": "Geschwindigkeit/(m s−1)",
    "f at #0 K/(10−3 s m−1)": "f bei #0 K/(10−3 s m−1)",
}

VALUES = {
    "s12-fig-alt": "Geschwindigkeitsverteilungen von Stickstoff: Erwärmen von #0 auf #1 K "
                   "erhöht den Anteil der Moleküle über #2 m/s von #3 auf #4.",
    "s12-fig-long": "Die waagerechte Achse zeigt die Geschwindigkeit von #0 bis #1 Metern pro Sekunde, die "
                    "senkrechte Achse die Verteilung f von #2 bis #3 Tausendstelsekunden pro Meter. Die "
                    "durchgezogene Kurve für #4 K steigt von null zu einem Maximum von #5 Tausendsteln bei "
                    "#6 Metern pro Sekunde an und fällt bis #8 Meter pro Sekunde unter #7 Prozent ihres "
                    "Maximums. Die gestrichelte Kurve für #9 K ist niedriger und breiter, mit einem Maximum "
                    "von #10 Tausendsteln bei #11 Metern pro Sekunde; bei #12 Metern pro Sekunde beträgt sie "
                    "noch #13 Tausendstel. Eine gepunktete senkrechte Linie markiert #14 Meter pro Sekunde. "
                    "Rechts davon beträgt die schattierte Fläche unter der Kurve für #15 K #16 und die "
                    "schraffierte Fläche unter der Kurve für #17 K #18; jede ist der Anteil der Moleküle, "
                    "die bei dieser Temperatur schneller als #19 Meter pro Sekunde sind.",
}

TIKZ = {
    "ch01_02_cylinder": [
        ("{length $v_\\mathrm{rel}\\,\\Delta t$}", "{Länge $v_\\mathrm{rel}\\,\\Delta t$}"),
        ("{center outside:\\\\no collision}", "{Mittelpunkt außen:\\\\kein Stoß}"),
        ("{cross-section\\\\$\\sigma=\\pi d^{\\,2}$}", "{Querschnitt\\\\$\\sigma=\\pi d^{\\,2}$}"),
        ("{center inside:\\\\collision}", "{Mittelpunkt innen:\\\\Stoß}"),
    ],
}
TIKZ_KEEP = []
