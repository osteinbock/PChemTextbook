"""German strings for Section 0.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch00/ch00_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch00_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch00_02_decay.pdf, ch00_02_decay.svg
    #   as received: "dashed tangent at 4.0 h:\nslope −0.087 per hour"
    "dashed tangent at #0 h:\nslope #1 per hour": "gestrichelte Tangente bei #0 h:\nSteigung #1 pro Stunde",
    # "Time, $t$/h": "Zeit, $t$/h",  (common.py)
    "Concentration\nrelative to the peak": "Konzentration,\nbezogen auf das Maximum",
    #   as received: "each step: one half-life,\n2.0 h, and a factor of 1/2"
    "each step: one half-life,\n#0 h, and a factor of #1/#2": "jede Stufe: eine Halbwertszeit,\n#0 h, und ein Faktor #1/#2",
    # ch00_02_area.pdf, ch00_02_area.svg
    "one strip:\nheight $p$, width d$V$": "ein Streifen:\nHöhe $p$, Breite d$V$",
    #   as received: "area\n1.15 kJ"
    "area\n#0 kJ": "Fläche\n#0 kJ",
    # "Volume, $V$/L": "Volumen, $V$/L",  (common.py)
    # "Pressure, $p$/bar": "Druck, $p$/bar",  (common.py)
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "(a)", "(b)", "$p$ = $nRT$/$V$, 400 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch00_02_area.csv
    # "Volume/L": "Volumen/L",  (common.py)
    # "Pressure/bar": "Druck/bar",  (common.py)
    # ch00_02_decay.csv
    # "Time/h": "Zeit/h",  (common.py)
    "Concentration relative to the peak": "Konzentration, bezogen auf das Maximum",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s02-ex-n6 (3 characters)
    "s02-ex-n6": "sechs",  # auto from "six": check the grammar in context
    # s02-ex-n7 (5 characters)
    "s02-ex-n7": "sieben",  # auto from "seven": check the grammar in context
    # s02-bl-fallx (4 characters)
    "s02-bl-fallx": "fünf",  # auto from "five": check the grammar in context
    # s02-f1-alt (133 characters)
    # Two graphs of a computed drug concentration against time: a falling curve on a linear axis
    # and a straight line on a logarithmic axis.
    "s02-f1-alt": "Zwei Diagramme einer berechneten Wirkstoffkonzentration gegen die Zeit: eine fallende Kurve auf linearer, eine Gerade auf logarithmischer Achse.",
    # s02-f1-long (663 characters)
    # numbers: #0=2.0, #1=12, #2=0, #3=1, #4=1, #5=0.5, #6=2.0, #7=0.25, #8=4.0, #9=0.016,
    # #10=12, #11=4.0, #12=−0.087, #13=0.01, #14=1, #15=2.0
    # Both panels show the serum concentration of ibuprofen divided by its peak value, computed
    # for a half-life of #0 h, over #1 h. In panel (a), on a linear axis from #2 to #3, the
    # curve falls steeply at first and then ever more slowly, from #4 at time zero to #5 at #6
    # h, #7 at #8 h and #9 at #10 h. A dashed tangent line touches the curve at #11 h; its slope
    # is #12 per hour. In panel (b) the same values are plotted on a base-10 logarithmic axis
    # from #13 to #14, where they fall on a straight line. Dots mark every #15 h, and dotted
    # steps between them show that each half-life is the same horizontal distance and the same
    # vertical drop, a factor of one half.
    "s02-f1-long": ("Beide Teilbilder zeigen die Serumkonzentration von Ibuprofen, geteilt durch ihren Maximalwert, "
        "berechnet für eine Halbwertszeit von #0 h, über #1 h. In Teilbild (a), auf einer linearen Achse von #2 bis #3, "
        "fällt die Kurve zuerst steil und dann immer langsamer, von #4 zur Zeit null auf #5 bei #6 h, #7 bei #8 h und "
        "#9 bei #10 h. Eine gestrichelte Tangente berührt die Kurve bei #11 h; ihre Steigung beträgt #12 pro Stunde. In "
        "Teilbild (b) sind dieselben Werte auf einer dekadisch-logarithmischen Achse von #13 bis #14 aufgetragen, wo sie "
        "auf einer Geraden liegen. Punkte markieren jeweils #15 h, und gepunktete Stufen zwischen ihnen zeigen, dass jede "
        "Halbwertszeit dieselbe waagerechte Strecke umfasst und die Konzentration dabei jeweils um den Faktor ein halb abnimmt."),
    # s02-f2-alt (122 characters)
    # numbers: #0=0.500, #1=400, #2=8, #3=16
    # Graph of pressure against volume for #0 mol of ideal gas at #1 K, with the area under the
    # curve from #2 to #3 L shaded.
    "s02-f2-alt": "Diagramm des Drucks gegen das Volumen für #0 mol eines idealen Gases bei #1 K; die Fläche unter der Kurve von #2 bis #3 L ist schattiert.",
    # s02-f2-long (484 characters)
    # numbers: #0=0.500, #1=400, #2=0, #3=24, #4=0, #5=6.0, #6=5.54, #7=3, #8=2.08, #9=8.00,
    # #10=1.04, #11=16.0, #12=0.69, #13=24, #14=8.00, #15=16.0, #16=1.15, #17=9
    # A single falling curve, the pressure of #0 mol of ideal gas at #1 K, computed from p =
    # nRT/V, on a volume axis from #2 to #3 L and a pressure axis from #4 to #5 bar. The
    # pressure falls from #6 bar at #7 L to #8 bar at #9 L, #10 bar at #11 L and #12 bar at #13
    # L. The region under the curve between #14 and #15 L is shaded and labeled with its area,
    # #16 kJ. One narrow strip inside it, near #17 L, is shaded darker, outlined, and labeled as
    # a strip of height p and width dV.
    "s02-f2-long": ("Eine einzelne fallende Kurve, der Druck von #0 mol eines idealen Gases bei #1 K, berechnet mit p = "
        "nRT/V, auf einer Volumenachse von #2 bis #3 L und einer Druckachse von #4 bis #5 bar. Der Druck fällt von #6 bar "
        "bei #7 L auf #8 bar bei #9 L, #10 bar bei #11 L und #12 bar bei #13 L. Die Fläche unter der Kurve zwischen #14 "
        "und #15 L ist schattiert und mit ihrem Inhalt beschriftet, #16 kJ. Ein schmaler Streifen darin, nahe #17 L, ist "
        "dunkler schattiert, umrandet und als Streifen der Höhe p und der Breite dV beschriftet."),
    # s02-c1-nw (5 characters)
    "s02-c1-nw": "drei",  # auto from "three": check the grammar in context
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

