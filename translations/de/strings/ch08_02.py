"""German strings for Section 8.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch08/ch08_02.py; filled by the Chapter 8 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch08_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch08_02_ammonia.pdf, ch08_02_ammonia.svg
    "converter,\n#0 K": "Reaktor,\n#0 K",
    "tabulated": "tabelliert",
    "constant $\\Delta_\\mathrm{r}H$°": "konstantes $\\Delta_\\mathrm{r}H$°",
}

CSV = {
    # ch08_02_ammonia.csv
    "Standard reaction Gibbs energy/(kJ mol-1), tabulated": "Freie Standardreaktionsenthalpie/(kJ mol-1), tabelliert",
    "ln K, tabulated": "ln K, tabelliert",
    "ln K, line with constant reaction enthalpy": "ln K, Gerade mit konstanter Reaktionsenthalpie",
}

VALUES = {
    "s82-fig-alt": "Diagramm von ln K der Ammoniaksynthese gegen 1/T: fast eine Gerade, die mit steigender "
                   "Temperatur fällt.",
    "s82-fig-long": (
        "Die waagerechte Achse ist die inverse Temperatur, #0 Kelvin geteilt durch T, von #1 bis #2; "
        "eine zweite Skala am oberen Rand gibt die Temperatur selbst an, #3, #4, #5, #6 und #7 Kelvin. "
        "Die senkrechte Achse ist der natürliche Logarithmus der Gleichgewichtskonstante K von "
        "N2 + #8 H2 → #9 NH3, von #10 bis #11. Neun tabellierte Punkte steigen von #12 bei #13 Kelvin "
        "(links) über #14 bei #15 Kelvin, wo eine gepunktete senkrechte Linie die Reaktortemperatur "
        "markiert, bis #16 bei #17 Kelvin (rechts); ln K geht nahe #18 Kelvin durch null. Eine "
        "gestrichelte Gerade, berechnet mit der konstanten Reaktionsenthalpie bei #19 Kelvin, geht durch "
        "den Punkt bei #20 Kelvin und verläuft bei hoher Temperatur oberhalb der Punkte; sie erreicht "
        "#21 bei #22 Kelvin."),
}

TIKZ = {
}
TIKZ_KEEP = []
