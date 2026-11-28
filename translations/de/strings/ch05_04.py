"""German strings for Section 5.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch05/ch05_04.py. Replace every TODO with German; see strings/README.md.
Check: python -I translations/de/compute/run_de.py ch05_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch05_04_phi.pdf, ch05_04_phi.svg
    "ideal gas": "ideales Gas",
    # "hydrogen": "Wasserstoff",  (common.py)
    # "nitrogen": "Stickstoff",  (common.py)
    # "methane": "Methan",  (common.py)
    "dashed, open symbols:\nfrom $B$ alone": "gestrichelt, offene Symbole:\nallein aus $B$",
    # "Pressure, $p$/bar": "Druck, $p$/bar",  (common.py)
    "Fugacity coefficient, $\\varphi$": "Fugazitätskoeffizient, $\\varphi$",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch05_04_phi.csv
    # "Pressure/bar": "Druck/bar",  (common.py)
    "Hydrogen, phi": "Wasserstoff, phi",
    "Hydrogen, phi from B": "Wasserstoff, phi aus B",
    "Nitrogen, phi": "Stickstoff, phi",
    "Nitrogen, phi from B": "Stickstoff, phi aus B",
    "Methane, phi": "Methan, phi",
    "Methane, phi from B": "Methan, phi aus B",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s54-fig-alt (144 characters)
    # numbers: #0=300, #1=1, #2=1, #3=1
    # Graph of fugacity coefficient against pressure at #0 K: methane falls below #1, hydrogen
    # rises above #2, and nitrogen stays near #3 before rising.
    "s54-fig-alt": ("Fugazitätskoeffizient gegen den Druck bei #0 K: Methan fällt unter #1, "
        "Wasserstoff steigt über #2, Stickstoff bleibt nahe #3 und steigt dann."),
    # s54-fig-long (841 characters)
    # numbers: #0=0, #1=600, #2=0.6, #3=1.6, #4=1, #5=25, #6=1, #7=1.45, #8=600, #9=0.9928,
    # #10=75, #11=1, #12=156, #13=1.28, #14=0.711, #15=375, #16=0.765, #17=100
    # The horizontal axis shows pressure from #0 to #1 bar, the vertical axis the fugacity
    # coefficient from #2 to #3. A dotted horizontal line marks #4, the ideal gas. Each solid
    # curve joins values every #5 bar, marked by filled symbols, and starts at #6. Hydrogen
    # (circles) rises, bending slightly upward, to #7 at #8 bar. Nitrogen (squares) dips only to
    # #9 near #10 bar, crosses #11 near #12 bar and reaches #13. Methane (triangles) falls to
    # #14 near #15 bar and climbs back to #16. A thin dashed line with open symbols of the same
    # shape gives each gas's value from the second virial coefficient alone. It follows the
    # solid curve at low pressure, then departs; for methane it falls far below the data above
    # about #17 bar, for nitrogen it keeps falling slowly while the data turn upward, and for
    # hydrogen it runs slightly below the data.
    "s54-fig-long": ("Die waagerechte Achse zeigt den Druck von #0 bis #1 bar, die senkrechte den "
        "Fugazitätskoeffizienten von #2 bis #3. Eine gepunktete waagerechte Linie markiert #4, das ideale Gas. "
        "Jede durchgezogene Kurve verbindet Werte im Abstand von #5 bar, markiert durch gefüllte Symbole, und "
        "beginnt bei #6. Wasserstoff (Kreise) steigt, leicht nach oben gekrümmt, auf #7 bei #8 bar. Stickstoff "
        "(Quadrate) sinkt nur auf #9 bei etwa #10 bar, kreuzt #11 bei etwa #12 bar und erreicht #13. Methan "
        "(Dreiecke) fällt bei etwa #15 bar auf #14 und steigt wieder auf #16. Eine dünne gestrichelte Linie mit "
        "offenen Symbolen derselben Form gibt für jedes Gas den Wert allein aus dem zweiten Virialkoeffizienten "
        "an. Sie folgt der durchgezogenen Kurve bei niedrigem Druck und weicht dann ab; bei Methan fällt sie "
        "oberhalb von etwa #17 bar weit unter die Daten, bei Stickstoff fällt sie langsam weiter, während die "
        "Messwerte nach oben von ihr abweichen, und bei Wasserstoff verläuft sie etwas unterhalb der Daten."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

