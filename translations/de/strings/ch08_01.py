"""German strings for Section 8.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch08/ch08_01.py; filled by the Chapter 8 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch08_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch08_01_gxi.pdf, ch08_01_gxi.svg
    "unmixed gases": "ungemischte Gase",
    "mixture": "Gemisch",
    "minimum": "Minimum",
    "Gibbs energy,\n[$G$($\\xi$) − $G$(#0)]/kJ": "Freie Enthalpie,\n[$G$($\\xi$) − $G$(#0)]/kJ",
    "Extent of reaction, $\\xi$/mol": "Reaktionslaufzahl, $\\xi$/mol",
    "Reaction Gibbs energy,\nΔ$_\\mathrm{r}$$G$/(kJ mol$^{-1}$)":
        "Freie Reaktionsenthalpie,\nΔ$_\\mathrm{r}$$G$/(kJ mol$^{-1}$)",
}

CSV = {
    # ch08_01_gxi.csv
    "Extent of reaction/mol": "Reaktionslaufzahl/mol",
    "Gibbs energy of the mixture minus pure N2O4/kJ": "Freie Enthalpie des Gemischs minus reines N2O4/kJ",
    "Gibbs energy of the unmixed gases minus pure N2O4/kJ":
        "Freie Enthalpie der ungemischten Gase minus reines N2O4/kJ",
    "Reaction Gibbs energy/(kJ mol-1)": "Freie Reaktionsenthalpie/(kJ mol-1)",
}

VALUES = {
    "s81-fig-alt": "Zwei Diagramme gegen die Reaktionslaufzahl für N2O4 zu NO2: Die freie Enthalpie hat bei #0 mol "
                   "ein Minimum, wo ihre Steigung null wird.",
    "s81-fig-long": (
        "Zwei Teilbilder teilen sich eine waagerechte Achse, die Reaktionslaufzahl von #0 bis #1 mol, "
        "für #2 mol Distickstofftetroxid, das bei #3 Kelvin und #4 bar in Stickstoffdioxid dissoziiert. "
        "Teilbild (a) zeigt die freie Enthalpie bezogen auf reines Distickstofftetroxid, in kJ. Eine "
        "gestrichelte Gerade für die ungemischten Gase steigt von #5 auf #6 kJ. Die durchgezogene Kurve "
        "für das Gemisch beginnt bei #7, fällt steil ab, erreicht bei #9 mol ein Minimum von #8 kJ, das "
        "ein Punkt und eine gepunktete senkrechte Linie markieren, und trifft bei #10 mol wieder auf die "
        "Gerade. Teilbild (b) zeigt die Steigung, die freie Reaktionsenthalpie, in kJ pro Mol, von #11 "
        "bis #12. Eine gestrichelte waagerechte Linie markiert den Standardwert von #13. Die "
        "durchgezogene Kurve steigt von #14 bei #15 mol an, geht bei #16 mol durch null und erreicht #17 "
        "bei #18 mol; gegen #19 mol fällt sie unbegrenzt ab, gegen #20 mol steigt sie unbegrenzt an."),
}

TIKZ = {
}
TIKZ_KEEP = []
