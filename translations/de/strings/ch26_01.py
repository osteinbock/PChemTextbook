"""German strings for Section 26.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch26/ch26_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch26_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch26_01_spread.pdf, ch26_01_spread.svg
    'Energy over its mean, $E/U$': 'Energie, bezogen auf ihren Mittelwert, $E/U$',
    #   as received: "Probability density,\nscaled to peak height 1"
    'Probability density,\nscaled to peak height #0': 'Wahrscheinlichkeitsdichte,\nauf Maximalhöhe #0 skaliert',
    # ch26_01_virial.pdf, ch26_01_virial.svg
    'Lennard-Jones,\nfitted (curve)': 'Lennard-Jones,\nangepasst (Kurve)',
    'from isotherm data (squares)': 'aus Isothermendaten (Quadrate)',
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    # "Second virial coefficient,\n$B$/(cm$^{3}$ mol$^{-1}$)": "Zweiter Virialkoeffizient,\n$B$/(cm$^{3}$ mol$^{-1}$)",  (common.py)
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$N$ = 10", "$N$ = 100", "$N$ = 1000", "$N$ = 10,000", "$T_\\mathrm{B}$ = 409 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch26_01_spread.csv
    'N = #0, density (peak = #1)': 'N = #0, Dichte (Maximum = #1)',
    # ch26_01_virial.csv
    # "Temperature/K": "Temperatur/K",  (common.py)
    'From isotherm data (Section #0), B/(cm3 mol-1)': 'Aus Isothermendaten (Abschnitt #0), B/(cm³ mol⁻¹)',
    'Lennard-Jones, fitted, B/(cm3 mol-1)': 'Lennard-Jones, angepasst, B/(cm³ mol⁻¹)',
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s261-ex-digits (8 characters)
    "s261-ex-digits": "dreizehn",  # auto from "thirteen": check the grammar in context
    # s261-fig1-alt (146 characters)
    # numbers: #0=10, #1=10,000
    # Graph of the probability distribution of a gas sample's energy: the peak at the mean
    # narrows from a broad hump for #0 atoms to a spike for #1.
    's261-fig1-alt': 'Diagramm der Energieverteilung einer Gasprobe: Das Maximum nahe dem Mittelwert verengt sich vom breiten Buckel bei #0 Atomen zur Spitze bei #1.',
    # s261-fig1-long (560 characters)
    # numbers: #0=0, #1=2, #2=1, #3=1, #4=10, #5=0.26, #6=100, #7=0.082, #8=1000, #9=0.026,
    # #10=10,000, #11=0.0082, #12=0.975, #13=1.025
    # The horizontal axis shows the energy of the sample divided by its mean, from #0 to #1; the
    # vertical axis the probability density, each curve scaled so that its peak is #2. All four
    # curves peak just below #3. The solid curve for #4 atoms is a broad, slightly lopsided hump
    # with a relative root-mean-square spread of #5. The dashed curve for #6 atoms is narrower
    # (#7), the dash-dot curve for #8 atoms narrower still (#9), and the dotted curve for #10
    # atoms is a thin spike (#11) that stays above one percent of its peak only between #12 and
    # #13.
    's261-fig1-long': 'Die waagerechte Achse zeigt die Energie der Probe, geteilt durch ihren Mittelwert, von #0 bis #1; die senkrechte Achse die Wahrscheinlichkeitsdichte, jede Kurve so skaliert, dass ihr Maximum den Wert #2 hat. Alle vier Kurven haben ihr Maximum knapp unter #3. Die durchgezogene Kurve für #4 Atome ist ein breiter, leicht schiefer Buckel mit einer relativen quadratisch gemittelten Schwankung von #5. Die gestrichelte Kurve für #6 Atome ist schmaler (#7), die strichpunktierte Kurve für #8 Atome noch schmaler (#9), und die gepunktete Kurve für #10 Atome ist eine dünne Spitze (#11), die nur zwischen #12 und #13 über einem Prozent ihres Maximums liegt.',
    # s261-fig2-alt (154 characters)
    # numbers: #0=410
    # Graph of argon's second virial coefficient against temperature: a fitted Lennard-Jones
    # curve passes through the isotherm values and crosses zero at #0 K.
    's261-fig2-alt': 'Zweiter Virialkoeffizient von Argon gegen die Temperatur: Eine angepasste Lennard-Jones-Kurve geht durch die Isothermenwerte und bei #0 K durch null.',
    # s261-fig2-long (615 characters)
    # numbers: #0=100, #1=750, #2=−120, #3=30, #4=10, #5=1.3, #6=−86.3, #7=150, #8=15.1, #9=700,
    # #10=342, #11=120, #12=−111, #13=130, #14=0.75, #15=410, #16=409
    # The horizontal axis shows temperature from #0 to #1 K, the vertical axis the second virial
    # coefficient from #2 to #3 cubic centimeters per mole, with a dotted line at zero. Open
    # squares mark the #4 values of Section #5, from #6 at #7 K to #8 at #9 K. A solid curve,
    # computed from a Lennard-Jones potential with a size of #10 picometers and a well depth of
    # #11 K times the Boltzmann constant, both fitted to these values, rises steeply from #12 at
    # #13 K, passes within #14 of every square, crosses zero at #15 K and flattens at high
    # temperature. An arrow marks the Boyle temperature of the data, #16 K.
    's261-fig2-long': 'Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte Achse den zweiten Virialkoeffizienten von #2 bis #3 Kubikzentimetern pro Mol, mit einer gepunkteten Linie bei null. Offene Quadrate markieren die #4 Werte aus Abschnitt #5, von #6 bei #7 K bis #8 bei #9 K. Eine durchgezogene Kurve, berechnet aus einem Lennard-Jones-Potential mit einem Größenparameter von #10 Pikometern und einer Potentialtiefe von #11 K mal der Boltzmann-Konstante, beide an diese Werte angepasst, steigt steil von #12 bei #13 K an, weicht von keinem Quadrat um mehr als #14 ab, geht bei #15 K durch null und flacht bei hoher Temperatur ab. Ein Pfeil markiert die Boyle-Temperatur der Daten, #16 K.',
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

