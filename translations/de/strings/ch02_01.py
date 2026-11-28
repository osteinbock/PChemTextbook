"""German strings for Section 2.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch02/ch02_01.py; filled by the Chapter 2 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch02_01
"""
from common import TODO  # noqa: F401

FIG = {
}

CSV = {
}

VALUES = {
    "s21-fig-signs-alt": (
        "Schema eines Systems innerhalb seiner Systemgrenze: Wärme und Arbeit, die hineingehen, zählen positiv, "
        "solche, die es verlassen, negativ."),
    "s21-fig-signs-long": (
        "Schema. Ein schattiertes Rechteck in der Mitte ist das System, beschriftet mit seiner "
        "inneren Energie U und dem ersten Hauptsatz, ΔU = q + w; sein dicker Umriss ist die "
        "Systemgrenze, der Raum darum die Umgebung. Links stehen zwei Wellenpfeile für Wärme. Der "
        "obere zeigt in das System und ist mit „Wärme hinein, q > #0“ beschriftet; der untere zeigt "
        "heraus und ist mit „Wärme heraus, q < #1“ beschriftet. Rechts stehen zwei gerade Pfeile für "
        "Arbeit. Der obere zeigt in das System und ist mit „am System verrichtete Arbeit, w > #2“ "
        "beschriftet; der untere zeigt heraus und ist mit „vom System verrichtete Arbeit, w < #3“ "
        "beschriftet."),
    "s21-fig-paths-alt": (
        "Zwei Wege, Wasser dieselben #0 kJ zuzuführen: Rühren im wärmeisolierten Gefäß und Erhitzen "
        "auf einer Heizplatte; beide enden im selben Zustand."),
    "s21-fig-paths-long": (
        "Schema, nicht maßstabsgetreu, in zwei Teilbildern. In Teilbild (a) füllt Wasser ein Gefäß, "
        "das von einer Isolierung umgeben ist. Ein Motor über dem Gefäß dreht eine Welle mit einem "
        "Rührflügel im Wasser, und ein gerader Pfeil entlang der Welle markiert die am Wasser "
        "verrichtete Arbeit. Die Beschriftung darunter lautet w = +#0 kJ, q = #1. In Teilbild (b) "
        "steht dieselbe Wassermenge in einem dünnwandigen Becherglas auf einer Heizplatte, und "
        "Wellenpfeile steigen von der Platte ins Wasser und markieren Wärme. Die Beschriftung "
        "darunter lautet q = +#2 kJ, w = #3. Eine Zeile unter beiden Teilbildern besagt, dass beide "
        "denselben Endzustand erreichen, mit ΔU = +#4 kJ."),
}

TIKZ = {
    "ch02_01_paths": [
        ("\\node at (0.95,1.7) {water}", "\\node[font=\\scriptsize] at (1.0,1.7) {Wasser}"),
        ("\\node at (5.7,1.95) {water}", "\\node at (5.7,1.95) {Wasser}"),
        ("{motor}", "{Motor}"),
        ("{stirred, insulated flask\\\\[1pt]\n    $w=+\\pathE$\\,kJ, \\ $q=0$}",
         "{gerührt, wärmeisoliert\\\\[1pt]\n    $w=+\\DEpathE$\\,kJ, \\ $q=0$}"),
        ("{hot plate}", "{Heizplatte}"),
        ("{heated on a hot plate\\\\[1pt]\n    $q=+\\pathE$\\,kJ, \\ $w=0$}",
         "{auf der Heizplatte erhitzt\\\\[1pt]\n    $q=+\\DEpathE$\\,kJ, \\ $w=0$}"),
        ("{same final state in both: \\ $\\Delta U=+\\pathE$\\,kJ}",
         "{beide mit demselben Endzustand: \\ $\\Delta U=+\\DEpathE$\\,kJ}"),
    ],
    "ch02_01_signs": [
        ("{surroundings}", "{Umgebung}"),
        ("{system}", "{System}"),
        ("{internal energy $U$}", "{innere Energie $U$}"),
        ("{heat in, $q>0$}", "{Wärme hinein, $q>0$}"),
        ("{heat out, $q<0$}", "{Wärme heraus, $q<0$}"),
        ("{work done on\\\\the system, $w>0$}", "{am System\\\\verrichtete\\\\Arbeit, $w>0$}"),
        ("{work done by\\\\the system, $w<0$}", "{vom System\\\\verrichtete\\\\Arbeit, $w<0$}"),
        ("{boundary}", "{Systemgrenze}"),
    ],
}
TIKZ_KEEP = []
