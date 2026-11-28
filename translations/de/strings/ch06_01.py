"""German strings for Section 6.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch06/ch06_01.py; German filled by the Chapter 6 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch06_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib) ----
FIG = {
    # ch06_01_water
    "ice": "Eis",
    "other\nices": ("andere\nEis-\nformen", {"fontsize": 7, "dy": -6e7}),   # B6 (book build): off the axis and the markers
    # ch06_01_water, ch06_01_co2, ch06_01_carbon (broken: one line touched the right edge in carbon b)
    "liquid": "Flüssig-\nkeit",
    # ch06_01_water
    "vapor": "Dampf",
    # ch06_01_water, ch06_01_co2
    "super-\ncritical\nfluid": ("über-\nkritisches\nFluid", {"fontsize": 7}),
    # ch06_01_water, ch06_01_co2, ch06_01_carbon
    "triple point": "Tripelpunkt",
    # ch06_01_water, ch06_01_co2
    "critical point": "kritischer Punkt",
    # ch06_01_water
    "Pressure, $p$/Pa": "Druck, $p$/Pa",
    # ch06_01_co2
    "solid": "Feststoff",
    "gas": "Gas",
    "dry ice": "Trockeneis",
    # ch06_01_carbon
    "diamond": "Diamant",
    "graphite": "Graphit",
    "extrapolated": "extrapoliert",
    "simpler estimate": "einfachere Abschätzung",
    "Pressure, $p$/GPa": "Druck, $p$/GPa",
    "triple\npoint": "Tripel-\npunkt",
}

# ---- CSV cells with English words ----
CSV = {
    # ch06_01_carbon.csv
    "Feature": "Merkmal",
    "Pressure/GPa": "Druck/GPa",
    "Status": "Status",
    "graphite and diamond (lowest pressure of diamond stability)":
        "Graphit und Diamant (niedrigster Druck, bei dem Diamant stabil ist)",
    "extrapolated": "extrapoliert",
    "graphite and diamond": "Graphit und Diamant",
    "calculated from calorimetric and density data": "berechnet aus kalorimetrischen Daten und Dichten",
    "simpler estimate, constant volume change": "einfachere Abschätzung, konstante Volumenänderung",
    "graphite, diamond, and liquid (triple point)": "Graphit, Diamant und Flüssigkeit (Tripelpunkt)",
    "approximate: temperature range of later experiments; pressure of the first estimate, ±#0 GPa":
        "ungefähr: Temperaturbereich späterer Experimente; Druck der ersten Abschätzung, ±#0 GPa",
    "graphite, liquid, and vapor (triple point)": "Graphit, Flüssigkeit und Dampf (Tripelpunkt)",
    "approximate": "ungefähr",
    # ch06_01_co2.csv, ch06_01_water.csv
    "Boundary": "Phasengrenzlinie",
    # ch06_01_co2.csv (body)
    "solid and gas": "Feststoff und Gas",
    "solid and gas (#0 atm)": "Feststoff und Gas (#0 atm)",
    "triple point": "Tripelpunkt",
    "solid and liquid": "Feststoff und Flüssigkeit",
    "liquid and gas": "Flüssigkeit und Gas",
    # ch06_01_co2.csv, ch06_01_water.csv (body)
    "critical point": "kritischer Punkt",
    # ch06_01_water.csv
    "Pressure/Pa": "Druck/Pa",
    "ice Ih and vapor": "Eis Ih und Dampf",
    "triple point (ice Ih, liquid, vapor)": "Tripelpunkt (Eis Ih, Flüssigkeit, Dampf)",
    "ice Ih and liquid": "Eis Ih und Flüssigkeit",
    "triple point (ice Ih - ice III - liquid)": "Tripelpunkt (Eis Ih - Eis III - Flüssigkeit)",
    "triple point (ice III - ice V - liquid)": "Tripelpunkt (Eis III - Eis V - Flüssigkeit)",
    "triple point (ice V - ice VI - liquid)": "Tripelpunkt (Eis V - Eis VI - Flüssigkeit)",
    "ice III and liquid": "Eis III und Flüssigkeit",
    "ice V and liquid": "Eis V und Flüssigkeit",
    "ice VI and liquid": "Eis VI und Flüssigkeit",
    "liquid and vapor": "Flüssigkeit und Dampf",
}

# ---- alt texts, long descriptions, word values ----
VALUES = {
    "s61-fw-alt": "Phasendiagramm des Wassers mit logarithmischer Druckachse: Drei Linien treffen "
                  "sich im Tripelpunkt, und die Dampfdruckkurve endet im kritischen Punkt.",
    "s61-fw-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte Achse den Druck "
        "auf einer logarithmischen Skala von #2 Pa bis #3 GPa (10⁹ Pa). Die Sublimationskurve steigt "
        "von #4 Pa bei #5 K bis zum Tripelpunkt (gefüllter Kreis) bei #6 K und #7 Pa. Von dort "
        "steigt die Dampfdruckkurve bis zum kritischen Punkt (gefüllter Kreis) bei #8 K und #9 bar, "
        "wo sie endet. Die Schmelzkurve von Eis Ih steigt fast senkrecht an, leicht zu tieferer "
        "Temperatur geneigt, und erreicht #10 MPa bei #11 K; darüber grenzt die Flüssigkeit an "
        "Hochdruckformen des Eises, und die Linie erreicht #12 GPa bei #13 K. Offene Kreise "
        "markieren drei Tripelpunkte der Flüssigkeit mit zwei Eisformen, von #14 bis #15 MPa. Eine "
        "gestrichelte Linie bei #16 atm (#17 Pa) trifft die Schmelzkurve bei #18 K und die "
        "Dampfdruckkurve bei #19 K (offene Quadrate). Die Bereiche sind beschriftet mit „Eis“, "
        "„andere Eisformen“, „Flüssigkeit“, „Dampf“ und „überkritisches Fluid“; gepunktete Hilfslinien bei "
        "kritischer Temperatur und kritischem Druck sind keine Phasengrenzlinien."),
    "s61-fc-alt": "Phasendiagramm des Kohlenstoffdioxids mit logarithmischer Druckachse: Der "
                  "Tripelpunkt liegt über #0 atm; bei #1 atm wird der Feststoff daher direkt zu Gas.",
    "s61-fc-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte Achse den Druck "
        "auf einer logarithmischen Skala von #2 bis #3 bar. Die Sublimationskurve steigt von #4 bar "
        "bei #5 K bis zum Tripelpunkt bei #6 K und #7 bar. Von dort steigt die Dampfdruckkurve bis "
        "zum kritischen Punkt bei #8 K und #9 bar, wo sie endet, und die Schmelzkurve steigt steil "
        "an, zu höherer Temperatur geneigt, und erreicht #10 bar bei #11 K. Eine gestrichelte Linie "
        "bei #12 atm (#13 bar) liegt unterhalb des Tripelpunkts und trifft nur die "
        "Sublimationskurve, bei #14 K, als Trockeneis markiert. Die Bereiche sind beschriftet mit "
        "„Feststoff“, „Flüssigkeit“, „Gas“ und „überkritisches Fluid“; gepunktete Hilfslinien bei "
        "kritischer Temperatur und kritischem Druck sind keine Phasengrenzlinien."),
    "s61-fk-alt": "Phasendiagramm des Kohlenstoffs in zwei Teilbildern: Diamant ist nur oberhalb "
                  "einer Linie ab etwa #0 GPa stabil; der Hochtemperaturteil ist unsicher.",
    "s61-fk-long": (
        "Teilbild (a) zeigt die Temperatur von #0 bis #1 K und den Druck von #2 bis #3 GPa. Die "
        "Graphit-Diamant-Linie, durchgezogen von #4 bis #5 K, wo sie aus kalorimetrischen Daten "
        "und Dichten berechnet ist, steigt von #6 auf #7 GPa; eine gestrichelte Extrapolation "
        "erreicht #8 GPa bei #9 K. Diamant liegt oberhalb der Linie, Graphit unterhalb. Eine offene "
        "Raute bei #10 K und etwa #11 GPa, knapp unterhalb der Linie, markiert eine einfachere "
        "Abschätzung, die die Volumenänderung als konstant annimmt. Teilbild (b) zeigt das ganze "
        "Diagramm, die Temperatur von #12 bis #13 K und den Druck von #14 bis #15 GPa. Eine "
        "gestrichelte gerade Hilfslinie setzt die Graphit-Diamant-Linie bis zu einem schattierten "
        "Rechteck fort, dem ungefähren Tripelpunkt von Graphit, Diamant und Flüssigkeit, von #16 "
        "bis #17 K und von #18 bis #19 GPa. Ein gefüllter Kreis nahe #20 K auf der "
        "Temperaturachse markiert den Tripelpunkt von Graphit, Flüssigkeit und Dampf bei etwa "
        "#21 MPa. Schmelzkurven sind nicht eingezeichnet; die Flüssigkeit ist rechts beschriftet."),
}

TIKZ = {
}
TIKZ_KEEP = []
