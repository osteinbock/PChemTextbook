"""German strings for Section 18.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch18/ch18_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch18_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch18_02_zeff.pdf, ch18_02_zeff.svg
    "measured energy": "gemessene Energie",
    #   as received: "variational minimum\nat 27/16"
    "variational minimum\nat #0/#1": "Variationsminimum\nbei #0/#1",
    #   as received: "first order\n($Z_\\mathrm{eff}=2$)"  (2.1.1)
    "first order\n($Z_\\mathrm{eff}=#0$)": "erste Ordnung\n($Z_\\mathrm{eff}=#0$)",
    "Effective-charge parameter, $Z_\\mathrm{eff}$": "Parameter der effektiven Ladung, $Z_\\mathrm{eff}$",
    "Energy, $E/E_\\mathrm{h}$": "Energie, $E/E_\\mathrm{h}$",
    # ch18_02_penetration.pdf, ch18_02_penetration.svg
    #   as received: "1s² core (× 0.1)"
    "1s² core (× #0)": "1s²-Rumpf (× #0)",
    "2s inner maximum": "inneres Maximum von 2s",
    # "Distance from the nucleus, $r/a_0$": "Abstand vom Kern, $r/a_0$",  (common.py)
    "Radial distribution, $a_0P(r)$": "Radiale Verteilung, $a_0P(r)$",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "2s", "2p"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch18_02_penetration.csv
    "a0 P(r), 1s² core (two electrons, unscaled)": "a0 P(r), 1s²-Rumpf (zwei Elektronen, nicht skaliert)",
    # ch18_02_zeff.csv
    "Effective-charge parameter Zeff": "Parameter der effektiven Ladung Zeff",
    "Variational energy/Eh": "Variationsenergie/Eh",
    "Measured energy/Eh": "Gemessene Energie/Eh",
    # ch18_02_zeff.csv (body)
    "#0 (variational minimum, filled circle)": "#0 (Variationsminimum, gefüllter Kreis)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s182-f1-alt (137 characters)
    # numbers: #0=1.69
    # Graph of the variational energy of helium against the orbital charge: a curve with its
    # minimum near #0, above the measured energy line.
    "s182-f1-alt": "Variationsenergie von Helium gegen den Parameter der effektiven Ladung: eine Kurve mit ihrem Minimum nahe #0, über der Linie der gemessenen Energie.",
    # s182-f1-long (552 characters)
    # numbers: #0=1.2, #1=2.2, #2=−2.95, #3=−2.55, #4=−2.6100, #5=1.2, #6=−2.8477, #7=27, #8=16,
    # #9=1.6875, #10=−2.5850, #11=2.2, #12=2, #13=−2.7500, #14=−2.9034
    # The horizontal axis shows the orbital charge from #0 to #1 and the vertical axis the
    # energy from #2 to #3 hartree. The solid curve is the variational energy computed from the
    # three averages of the text. It falls from #4 hartree at #5 to a minimum of #6 hartree at
    # #7/#8 = #9, marked with a filled circle, and rises again to #10 hartree at #11. An open
    # circle at orbital charge #12 marks the first-order energy, #13 hartree. A dotted
    # horizontal line marks the measured energy, #14 hartree; the whole curve lies above it.
    "s182-f1-long": "Die waagerechte Achse zeigt den Parameter der effektiven Ladung von #0 bis #1, die senkrechte Achse die Energie von #2 bis #3 Hartree. Die durchgezogene Kurve ist die Variationsenergie, berechnet aus den drei Mittelwerten des Textes. Sie fällt von #4 Hartree bei #5 auf ein Minimum von #6 Hartree bei #7/#8 = #9, markiert durch einen gefüllten Kreis, und steigt wieder auf #10 Hartree bei #11. Ein offener Kreis bei einem Parameter der effektiven Ladung von #12 markiert die Energie erster Ordnung, #13 Hartree. Eine gepunktete waagerechte Linie markiert die gemessene Energie, #14 Hartree; die ganze Kurve liegt darüber.",
    # s182-f2-alt (118 characters)
    # Graph of radial distributions in a model of lithium: only the 2s curve has a small maximum
    # inside the shaded 1s² core.
    "s182-f2-alt": "Radiale Verteilungen in einem Lithiummodell: Nur die 2s-Kurve hat ein kleines Maximum innerhalb des schattierten 1s²-Rumpfs.",
    # s182-f2-long (820 characters)
    # numbers: #0=0, #1=14, #2=0, #3=0.31, #4=2.6875, #5=0.37, #6=90, #7=1.0, #8=1, #9=0.76,
    # #10=2, #11=5.2, #12=4.0, #13=3.4, #14=0.35
    # The horizontal axis shows the distance from the nucleus from #0 to #1 Bohr radii, the
    # vertical axis the radial distribution times the Bohr radius from #2 to #3. All curves are
    # computed from hydrogen-like functions. The dotted curve with the shaded area beneath it is
    # the 1s² core for a charge of #4, drawn at one tenth of its height; it peaks at #5 Bohr
    # radii and holds #6 percent of its two electrons within #7 Bohr radii. The solid 2s curve
    # and the dashed 2p curve are both for a charge of #8. The 2s curve has a small inner
    # maximum at #9 Bohr radii, inside the core, a node at #10 Bohr radii and its main maximum
    # at #11 Bohr radii. The 2p curve rises smoothly from zero to a single maximum at #12 Bohr
    # radii. Within the core radius the 2s electron has a probability of #13 percent, the 2p
    # electron #14 percent.
    "s182-f2-long": "Die waagerechte Achse zeigt den Abstand vom Kern von #0 bis #1 Bohrschen Radien, die senkrechte Achse die radiale Verteilung multipliziert mit dem Bohrschen Radius von #2 bis #3. Alle Kurven sind aus wasserstoffähnlichen Funktionen berechnet. Die gepunktete Kurve mit der schattierten Fläche darunter ist der 1s²-Rumpf für eine Ladung von #4, auf ein Zehntel seiner Höhe verkleinert; sie hat ihr Maximum bei #5 Bohrschen Radien und enthält #6 Prozent ihrer beiden Elektronen innerhalb von #7 Bohrschen Radien. Die durchgezogene 2s-Kurve und die gestrichelte 2p-Kurve gelten beide für eine Ladung von #8. Die 2s-Kurve hat ein kleines inneres Maximum bei #9 Bohrschen Radien, innerhalb des Rumpfs, einen Knoten bei #10 Bohrschen Radien und ihr Hauptmaximum bei #11 Bohrschen Radien. Die 2p-Kurve steigt gleichmäßig von null zu einem einzigen Maximum bei #12 Bohrschen Radien. Innerhalb des Rumpfradius hat das 2s-Elektron eine Aufenthaltswahrscheinlichkeit von #13 Prozent, das 2p-Elektron von #14 Prozent.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

