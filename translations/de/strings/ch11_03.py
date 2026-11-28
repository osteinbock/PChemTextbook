"""German strings for Section 11.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch11/ch11_03.py; filled by the Chapter 11 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch11_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch11_03_cycles.pdf, ch11_03_cycles.svg
    "Scaled concentration, [X]": "Skalierte Konzentration, [X]",
    "Scaled concentration, [Y]": "Skalierte Konzentration, [Y]",
    "steady state": "stationärer\nZustand",
    "start inside": "Start innen",
    "start outside": "Start außen",
    "limit cycle": "Grenzzyklus",
    # ch11_03_euler.pdf, ch11_03_euler.svg
    "Scaled concentration": "Skalierte Konzentration",
    "Scaled time, $t$": "Skalierte Zeit, $t$",
}

CSV = {
    # ch11_03_cycles.csv
    "Curve": "Kurve",
    # ch11_03_cycles.csv, ch11_03_euler.csv
    "Scaled time": "Skalierte Zeit",
    # ch11_03_cycles.csv (body)
    "(a) cycle through [X] = #0, [Y] = #1": "(a) Zyklus durch [X] = #0, [Y] = #1",
    "none": "keine",
    "(b) start inside": "(b) Start innen",
    "(b) start outside": "(b) Start außen",
    "(b) limit cycle": "(b) Grenzzyklus",
    # ch11_03_euler.csv
    "[X] Euler, [B] = #0": "[X] Euler, [B] = #0",
    "[Y] Euler, [B] = #0": "[Y] Euler, [B] = #0",
    "[X] accurate, [B] = #0": "[X] genau, [B] = #0",
    "[Y] accurate, [B] = #0": "[Y] genau, [B] = #0",
}

VALUES = {
    "s113-f1-alt": "Zwei Phasenebenen: Im Lotka-Volterra-Modell behält jeder Start seinen eigenen Zyklus; im "
                   "Brüsselator münden zwei Starts in einen Grenzzyklus.",
    "s113-f1-long": (
        "Beide Teilbilder zeigen das skalierte [Y] gegen das skalierte [X]. Teilbild (a), Lotka-Volterra, "
        "Achsen von #0 bis #1: Drei ineinander liegende geschlossene Schleifen umlaufen den stationären "
        "Zustand bei [X] = #2, [Y] = #3 gegen den Uhrzeigersinn, jede durch ihren eigenen Startpunkt auf "
        "der Linie [Y] = #4, bei [X] = #5 (durchgezogen), #6 (gestrichelt) und #7 (strichpunktiert); die "
        "äußere Schleife reicht bis [Y] = #8. Diese Schleifen sind Kurven konstanten Werts und tragen in "
        "der Datentabelle keine Zeit. Teilbild (b), Brüsselator mit [A] = #9 und [B] = #10, [X] von #11 "
        "bis #12, [Y] von #13 bis #14: Eine durchgezogene Trajektorie beginnt bei [X] = #15, [Y] = #16, "
        "nahe dem stationären Zustand bei [X] = #17, [Y] = #18, und läuft spiralförmig nach außen; eine "
        "gestrichelte beginnt bei [X] = #19, [Y] = #20 und bewegt sich nach innen. Innerhalb eines Umlaufs "
        "münden beide in den gepunkteten Grenzzyklus, der im Uhrzeigersinn durchlaufen wird: langsam an "
        "seiner linken Seite bei niedrigem [X] hinauf bis [Y] = #21, schnell eine lange Diagonale hinab "
        "bis [X] = #22 und entlang des unteren Rands zurück nach links, wo [Y] etwa #23 beträgt."),
    "s113-f2-alt": "Zwei skalierte Konzentrationen gegen die Zeit: Oberhalb der Schwelle wiederholen sie sich "
                   "mit fester Periode, unterhalb kommen sie zur Ruhe.",
    "s113-f2-long": (
        "Beide Teilbilder zeigen skalierte Konzentrationen gegen die skalierte Zeit von #0 bis #1, "
        "berechnet aus dem Brüsselator mit [A] = #2, ausgehend von [X] = #3, [Y] = #4, in Euler-Schritten "
        "von #5. Teilbild (a), [B] = #6: [X] (durchgezogen) bleibt die meiste Zeit unter #7 und steigt in "
        "scharfen Spitzen auf etwa #8, während [Y] (gestrichelt) langsam auf etwa #9 ansteigt und bei "
        "jeder Spitze steil abfällt. Das Muster wiederholt sich alle #10 Zeiteinheiten; die erste Spitze "
        "kommt bei t = #11. Kleine Punkte alle #12 Zeiteinheiten zeigen eine genaue Lösung; sie liegen auf "
        "den Euler-Kurven. Teilbild (b), [B] = #13: [X] und [Y] schwingen einige Male mit abnehmender "
        "Amplitude und kommen bei [X] = #14 und [Y] = #15 zur Ruhe."),
}

TIKZ = {
}
TIKZ_KEEP = []
