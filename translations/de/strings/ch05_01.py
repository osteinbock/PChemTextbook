"""German strings for Section 5.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch05/ch05_01.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch05_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch05_01_lime.pdf, ch05_01_lime.svg
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    "Energy/(kJ mol$^{-1}$)": "Energie/(kJ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "Δ$_\\mathrm{r}$$H$°", "$T$Δ$_\\mathrm{r}$$S$°", "Δ$_\\mathrm{r}$$G$°", "1117 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch05_01_lime.csv
    # "Temperature/K": "Temperatur/K",  (common.py)
    "Standard reaction enthalpy/(kJ mol-1)": "Standardreaktionsenthalpie/(kJ mol-1)",
    "T times standard reaction entropy/(kJ mol-1)": "T mal Standardreaktionsentropie/(kJ mol-1)",
    "Standard reaction Gibbs energy/(kJ mol-1)": "Freie Standardreaktionsenthalpie/(kJ mol-1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s51-fig-alt (145 characters)
    # numbers: #0=1117
    # Graph against temperature for calcium carbonate decomposition: the reaction Gibbs energy,
    # enthalpy minus T times entropy, crosses zero at #0 K.
    "s51-fig-alt": ("Zersetzung von Calciumcarbonat über der Temperatur: Die freie Reaktionsenthalpie, "
        "Enthalpie minus T mal Entropie, wird bei #0 K null."),
    # s51-fig-long (675 characters)
    # numbers: #0=300, #1=1500, #2=80, #3=260, #4=179.0, #5=48.1, #6=300, #7=240.3, #8=1500,
    # #9=130.9, #10=300, #11=1117, #12=61.3, #13=1500
    # Three straight lines on a temperature axis from #0 to #1 K and an energy axis from minus
    # #2 to #3 kJ per mole. The standard reaction enthalpy, a solid line, stays flat at #4 kJ
    # per mole. The product of temperature and standard reaction entropy, a dashed line, rises
    # from #5 kJ per mole at #6 K to #7 kJ per mole at #8 K. The standard reaction Gibbs energy,
    # a dash-dot line, is their difference; it falls from #9 kJ per mole at #10 K, crosses zero
    # at #11 K, where a dotted vertical line marks the crossing, and reaches minus #12 kJ per
    # mole at #13 K. Below the crossing the enthalpy line lies above the entropy line; above it
    # the entropy line lies higher.
    "s51-fig-long": ("Drei Geraden über einer Temperaturachse von #0 bis #1 K und einer Energieachse von minus #2 bis #3 kJ "
        "pro Mol. Die Standardreaktionsenthalpie, eine durchgezogene Linie, verläuft waagerecht bei #4 kJ pro Mol. "
        "Das Produkt aus Temperatur und Standardreaktionsentropie, eine gestrichelte Linie, steigt von #5 kJ pro "
        "Mol bei #6 K auf #7 kJ pro Mol bei #8 K. Die freie Standardreaktionsenthalpie, eine strichpunktierte "
        "Linie, ist ihre Differenz; sie fällt von #9 kJ pro Mol bei #10 K, wird bei #11 K null, wo eine gepunktete "
        "senkrechte Linie den Schnittpunkt markiert, und erreicht minus #12 kJ pro Mol bei #13 K. Unterhalb des "
        "Schnittpunkts liegt die Enthalpielinie über der Entropielinie, oberhalb liegt die Entropielinie höher."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

