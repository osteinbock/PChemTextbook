"""German strings for Section 15.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch15/ch15_02.py; German by the Chapter 15 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch15_02
"""
from common import TODO  # noqa: F401

FIG = {
    "barrier": "Barriere",
    "incident and\nreflected": "einlaufend und\nreflektiert",
    "transmitted": "durchgelassen",
    "Position, $x$/nm": "Ort, $x$/nm",
    "Real part of the wavefunction,\nRe ψ (incident amplitude #0)":
        "Realteil der Wellenfunktion,\nRe ψ (einlaufende Amplitude #0)",
    "node": "Knoten",
    "Position, $x/L$": "Ort, $x/L$",
    "Position, $y/L$": "Ort, $y/L$",
}

CSV = {
    "Re psi": "Re psi",
    "psi(#0,#1) L": "psi(#0,#1) L",
    "|psi(#0,#1)|^2 L^2": "|psi(#0,#1)|^2 L^2",
}

VALUES = {
    "s152-fig1-alt": (
        "Diagramm einer Welle an einer Barriere: Sie schwingt links, klingt in der Barriere ab "
        "und läuft rechts kleiner, aber mit derselben Wellenlänge weiter."),
    "s152-fig1-long": (
        "Die waagerechte Achse zeigt den Ort von #0 bis #1 Nanometer, die senkrechte den Realteil "
        "der Wellenfunktion, für eine einlaufende Welle der Amplitude #2. Ein schattiertes Band "
        "von #3 bis #4 Nanometer markiert die Barriere, #5 Elektronenvolt hoch, auf die ein "
        "Elektron mit #6 Elektronenvolt trifft. Links der Barriere ist die Kurve eine regelmäßige "
        "Welle der Wellenlänge #7 Nanometer und einer Amplitude von etwa #8, die Summe aus "
        "einlaufender und reflektierter Welle. In der Barriere schwingt sie nicht, sondern krümmt "
        "sich glatt gegen null. Rechts der Barriere ist sie wieder eine regelmäßige Welle mit "
        "derselben Wellenlänge, auf beiden Seiten durch Pfeile markiert, aber mit einer Amplitude "
        "von nur #9; der durchgelassene Anteil beträgt #10."),
    "s152-sq-alt": (
        "Flächen und Höhenlinien zweier Zustände gleicher Energie im Quadratkasten: je zwei "
        "Bereiche, getrennt durch zueinander senkrechte Knotenlinien."),
    "s152-sq-long": (
        "Zwei Spalten für zwei Zustände eines quadratischen Kastens der Seitenlänge L: links der "
        "Zustand (#0,#1), rechts der Zustand (#2,#3). Oben ist die Wahrscheinlichkeitsdichte mal "
        "L zum Quadrat eine Fläche über dem Quadrat mit zwei gleichen Erhebungen der Höhe #4; sie "
        "fällt an den Wänden und entlang einer gepunkteten Linie durch die Mitte auf null. Unten "
        "ist die Wellenfunktion mal L als Höhenlinien bei #5; #6 und #7 (durchgezogen, positiv) "
        "und bei denselben Werten unter null (gestrichelt, negativ) gezeichnet, um ein Maximum "
        "von #8 und ein Minimum von #9. Bei (#10,#11) liegt der positive Bereich in der unteren "
        "Hälfte, der negative in der oberen, und die gepunktete Knotenlinie verläuft auf halber "
        "Höhe quer über das Quadrat. Bei (#12,#13) liegen die Bereiche nebeneinander, und die "
        "Knotenlinie verläuft auf halber Breite von unten nach oben."),
    "s152-fig3-alt": (
        "Zwei Mikroskopbilder von Atomen, die eine Silberoberfläche einzäunen: ein Kreis mit "
        "dunkler Mitte in hellem Ring, eine Ellipse mit heller Mitte."),
    "s152-fig3-long": (
        "Zwei quadratische Topographiebilder in Falschfarben nebeneinander, von einer ebenen "
        "Silberoberfläche, Ag(#0); die Farben reichen von Dunkelblau für geringe scheinbare Höhe "
        "über Grün bis Gelb und Rot für große. Links: #1 helle Erhebungen, die Eisenatome, stehen "
        "in gleichen Abständen auf einem Kreis mit dem Radius #2 Nanometer, markiert durch einen "
        "weißen Pfeil mit der Beschriftung r. Im Inneren ist eine dunkle Mitte von einem hellen "
        "Ring etwa auf halbem Weg zu den Atomen umgeben, und schwächere Wellen laufen jenseits "
        "der Atome nach außen. Rechts: eine größere Ellipse aus gleichmäßig verteilten hellen "
        "Erhebungen mit einer großen Halbachse von #3 Nanometer, markiert durch einen weißen Pfeil "
        "mit der Beschriftung a von der Mitte zum Rand, und einer Exzentrizität von #4. In ihr ist "
        "ein heller, entlang der langen Achse gestreckter Fleck in der Mitte von dunklen und "
        "hellen elliptischen Bändern umgeben. Beide Bilder wurden #5 veröffentlicht und bei etwa "
        "#6 Kelvin aufgenommen; keines ist der IBM-Corral von #8 aus #7 Atomen."),
}

TIKZ = {
}
TIKZ_KEEP = []
