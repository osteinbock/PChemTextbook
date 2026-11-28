"""German strings for Section 14.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch14/ch14_02.py; German by the Chapter 14 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch14_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch14_02_density
    "area\nbetween\n−$\\sigma$ and +$\\sigma$\n= #0": "Fläche\nzwischen\n−$\\sigma$ und +$\\sigma$\n= #0",
    # ch14_02_density, ch14_02_packet
    "Position, $x$/nm": "Ort, $x$/nm",
    # ch14_02_density
    "Probability density, $|\\psi|^2$/nm$^{-1}$": "Wahrscheinlichkeitsdichte,\n$|\\psi|^2$/nm$^{-1}$",
    # ch14_02_packet
    "real part of $\\psi$": "Realteil von $\\psi$",
    "Value relative to its peak at $x$ = #0": "Wert relativ zum Maximum bei $x$ = #0",
}

CSV = {
    # ch14_02_density.csv, ch14_02_packet.csv
    "Position, x/nm": "Ort, x/nm",
    # ch14_02_density.csv
    "Probability density/nm⁻¹": "Wahrscheinlichkeitsdichte/nm⁻¹",
    "Inside −σ to +σ": "Innerhalb von −σ bis +σ",
    "no": "nein",
    "yes": "ja",
    # ch14_02_packet.csv
    "Real part of ψ relative to its value at x = #0": "Realteil von ψ relativ zu seinem Wert bei x = #0",
    "Probability density relative to its peak": "Wahrscheinlichkeitsdichte relativ zu ihrem Maximum",
}

VALUES = {
    "s142-sol-nth": "fünfte",          # „Die fünfte Solvay-Konferenz“ (14.2, Rückblick)
    "s142-mc-in": "vier",              # „eine Dichte, vier Mal so groß wie …“ (§3a)
    "s142-mc-out": "null",
    "s142-mc-sum": "doppelt",          # „eine Dichte, doppelt so groß wie …“ (OS)
    "s142-fig1-alt":
        "Diagramm einer glockenförmigen Wahrscheinlichkeitsdichte um null; die schattierte Fläche "
        "zwischen −σ und +σ beträgt #0 der Gesamtfläche.",
    "s142-fig1-long":
        "Die waagerechte Achse zeigt den Ort x von #0 bis #1 Nanometer, die senkrechte Achse die "
        "Wahrscheinlichkeitsdichte in reziproken Nanometern, von #2 bis #3. Die durchgezogene "
        "Kurve ist eine Gauß-Glocke mit der Mitte bei null und der Breite σ = #4 Nanometer. Sie "
        "erreicht bei x = #6 ihr Maximum von #5 pro Nanometer, ist bei ±σ auf etwa #7 und bei "
        "±#9σ auf #8 abgefallen und ist bei ±#10 Nanometer nahe null, aber nicht null. Der "
        "Bereich zwischen den gepunkteten Linien bei −σ und +σ ist schattiert und mit seiner "
        "Fläche beschriftet, #11, der Wahrscheinlichkeit, das Teilchen dort anzutreffen. Die "
        "nicht schattierten Ausläufer auf beiden Seiten enthalten zusammen die restlichen #12.",
    "s142-fig2-alt":
        "Diagramm eines Wellenpakets: Der Realteil von ψ wechselt das Vorzeichen, die "
        "Wahrscheinlichkeitsdichte ist eine glatte, positive Glocke.",
    # #11 is the figure number (14.3), printed with its point (common.py fix).
    "s142-fig2-long":
        "Die waagerechte Achse zeigt den Ort x von #0 bis #1 Nanometer, die senkrechte Achse jede "
        "Funktion relativ zu ihrem Wert bei x = #2, von #3 bis #4; eine gepunktete Linie markiert "
        "die Null. Die dünne Kurve, der Realteil von ψ, schwingt mit einer Wellenlänge von #5 "
        "Nanometer innerhalb der Einhüllenden exp(−x²/#6σ²) mit σ = #7 Nanometer: Sie beginnt in "
        "der Mitte bei #8 und wechselt zwischen positiven und negativen Werten, mit #9 "
        "Wellenlängen zwischen −σ und +σ, und ihre Ausschläge klingen jenseits von etwa ±#10 "
        "Nanometer ab. Die dicke Kurve, die Wahrscheinlichkeitsdichte, ist eine glatte Glocke, "
        "die überall positiv ist und nie schwingt; sie ist schmaler als die Einhüllende der dünnen "
        "Kurve und ist dieselbe Dichte wie in Abbildung #11.",
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
