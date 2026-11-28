"""German strings for Section 10.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch10/ch10_03.py; German by the Chapter 10 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch10_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch10_03_relax.pdf, ch10_03_relax.svg
    "from pure α": "aus reinem α",
    "from pure β": "aus reinem β",
    "equilibrium": "Gleichgewicht",
    "Fraction in the β form": "Anteil in der β-Form",
    # ch10_03_chain.pdf, ch10_03_chain.svg
    "Fraction of initial $^{99}$Mo": "Anteil des anfänglichen $^{99}$Mo",
    "Euler, Δ$t$ = #0 h (circles)": "Euler, Δ$t$ = #0 h (Kreise)",
    "Euler, Δ$t$ = #0 h (squares)": "Euler, Δ$t$ = #0 h (Quadrate)",
    "exact": "exakt",
}

CSV = {
    "99Mo (exact)": "99Mo (exakt)",
    "99mTc (exact)": "99mTc (exakt)",
    "99Tc (exact)": "99Tc (exakt)",
    "99mTc, Euler step #0 h": "99mTc, Euler-Schritt #0 h",
    "Fraction beta, from pure alpha": "Anteil in der β-Form, aus reiner α-Lactose",
    "Fraction beta, from pure beta": "Anteil in der β-Form, aus reiner β-Lactose",
}

VALUES = {
    "s103-fig1-alt": (
        "Anteil der Lactose in der β-Form gegen die Zeit: Kurven aus reinem α und aus reinem β "
        "nähern sich demselben Gleichgewichtsanteil."),
    "s103-fig1-long": (
        "Die waagerechte Achse zeigt die Zeit von #0 bis #1 Stunden, die senkrechte Achse den "
        "Anteil der gelösten Lactose in der β-Form von #2 bis #3, bei #4 °C. Eine dünne gepunktete "
        "waagerechte Linie markiert den Gleichgewichtsanteil, #5, und eine dünne gepunktete "
        "senkrechte Linie die Relaxationszeit, #6 Stunden. Die durchgezogene Kurve, ausgehend von "
        "reiner α-Lactose, steigt von #7 an, erreicht bei der Relaxationszeit den Wert #8 und nach "
        "#10 Stunden den Wert #9. Die gestrichelte Kurve, ausgehend von reiner β-Lactose, fällt "
        "von #11, erreicht bei der Relaxationszeit den Wert #12 und nach #14 Stunden den Wert #13. "
        "Beide Kurven schließen die verbleibende Lücke zum Gleichgewicht in gleichen Zeiten um "
        "denselben Faktor."),
    "s103-fig2-alt": (
        "Technetium-99m steigt an, hat nach etwa einem Tag ein Maximum und folgt dem Mutternuklid; "
        "Euler-Werte liegen umso näher an der Kurve, je kleiner der Schritt."),
    "s103-fig2-long": (
        "Teilbild (a) zeigt Anteile des anfänglichen Molybdän-99 gegen die Zeit von #0 bis #1 "
        "Stunden auf einer logarithmischen senkrechten Achse von #2 bis #3. Die durchgezogene Linie "
        "für Molybdän-99 fällt von #4 auf #5. Die gestrichelte Linie für Technetium-99m steigt von "
        "null an, erreicht bei #7 Stunden ihr Maximum #6 (gepunktete senkrechte Linie) und fällt "
        "dann parallel zur Molybdänlinie, bis #9 Stunden auf #8. Die strichpunktierte Linie für "
        "Technetium-99 steigt auf #10. Teilbild (b) zeigt Technetium-99m allein von #11 bis #12 "
        "Stunden auf einer linearen Achse von #13 bis #14: die exakte Kurve als durchgezogene "
        "Linie, Euler-Werte mit einem Schritt von #15 Stunden als offene Kreise und mit einem "
        "Schritt von #16 Stunden als gefüllte Quadrate. Solange sich Technetium-99m anreichert, "
        "liegen die Punkte über der Kurve; bei #17 Stunden beträgt der exakte Wert #18, die "
        "Euler-Werte betragen #19 und #20. Nach dem Maximum nähern sie sich an, und ab #21 Stunden "
        "liegen die Punkte mit #22-Stunden-Schritt knapp unter der Kurve."),
}

TIKZ = {
}
TIKZ_KEEP = []
