"""German strings for Section 5.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch05/ch05_02.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch05_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch05_02_jt.pdf, ch05_02_jt.svg
    # "measured": "gemessen",  (common.py)
    "van der Waals": "Van der Waals",
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    "Joule–Thomson coefficient, $\\mu_\\mathrm{JT}$/(K bar$^{-1}$)": "Joule-Thomson-Koeffizient, $\\mu_\\mathrm{JT}$/(K bar$^{-1}$)",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "607 K", "852 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch05_02_jt.csv
    # "Temperature/K": "Temperatur/K",  (common.py)
    "Measured Joule–Thomson coefficient/(K bar−1)": "Gemessener Joule-Thomson-Koeffizient/(K bar−1)",
    "Van der Waals Joule–Thomson coefficient/(K bar−1)": "Joule-Thomson-Koeffizient nach Van der Waals/(K bar−1)",
    # ch05_02_jt.csv (body)
    "no data": "keine Daten",
    "#0 (measured inversion temperature, filled triangle)": "#0 (gemessene Inversionstemperatur, gefülltes Dreieck)",
    "#0 (van der Waals inversion temperature, filled square)": "#0 (Inversionstemperatur nach Van der Waals, gefülltes Quadrat)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s52-f-alt (151 characters)
    # numbers: #0=852, #1=607
    # Graph of the Joule–Thomson coefficient of nitrogen against temperature: the van der Waals
    # estimate changes sign at #0 K, the measured values at #1 K.
    "s52-f-alt": ("Joule-Thomson-Koeffizient von Stickstoff gegen die Temperatur: Die "
        "Van-der-Waals-Abschätzung wechselt bei #0 K das Vorzeichen, die Messwerte bei #1 K."),
    # s52-f-long (651 characters)
    # numbers: #0=125, #1=900, #2=1, #3=−0.1, #4=0.85, #5=25, #6=150, #7=700, #8=0.78, #9=150,
    # #10=0.21, #11=300, #12=607, #13=0.62, #14=240, #15=300, #16=0.24, #17=852
    # The horizontal axis shows temperature from #0 to #1 K and the vertical axis the
    # Joule–Thomson coefficient of nitrogen at #2 bar from #3 to #4 K per bar, with a dotted
    # line at zero. Open circles, the measured values every #5 K from #6 to #7 K, fall steeply
    # from #8 K per bar at #9 K to #10 K per bar at #11 K and then flatten, crossing zero at #12
    # K, marked with a filled triangle. The dashed van der Waals curve starts lower, at #13 K
    # per bar, crosses the measured points near #14 K, lies slightly above them at #15 K with
    # #16 K per bar, and falls more slowly at high temperature, crossing zero only at #17 K,
    # marked with a filled square.
    "s52-f-long": ("Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte den "
        "Joule-Thomson-Koeffizienten von Stickstoff bei #2 bar von #3 bis #4 K pro bar, mit einer gepunkteten "
        "Linie bei null. Offene Kreise, die Messwerte im Abstand von #5 K von #6 bis #7 K, fallen steil von #8 K "
        "pro bar bei #9 K auf #10 K pro bar bei #11 K, flachen dann ab und werden bei #12 K null, markiert mit "
        "einem gefüllten Dreieck. Die gestrichelte Van-der-Waals-Kurve beginnt tiefer, bei #13 K pro bar, kreuzt "
        "die Messpunkte bei etwa #14 K, liegt bei #15 K mit #16 K pro bar etwas darüber und fällt bei hoher "
        "Temperatur langsamer; sie wird erst bei #17 K null, markiert mit einem gefüllten Quadrat."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

