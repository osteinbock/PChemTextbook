"""German strings for Section 25.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch25/ch25_04.py. German filled by the Chapter 25 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch25_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch25_04_n2.pdf, ch25_04_n2.svg
    "ideal gas,\nhypothetical": "ideales Gas,\nhypothetisch",
    #   as received: "boils at\n77.35 K"
    "boils at\n#0 K": "siedet bei\n#0 K",
    "translation": "Translation",
    "rotation": "Rotation",
    "vibration": ("Schwingung", {"x": 2250, "y": 2.64, "fontsize": 6}),
    "tables": "Tabellen",
    # "Temperature, $T$/K (logarithmic scale)": "Temperatur, $T$/K (logarithmische Skala)",  (common.py)
    "Molar heat capacity, $C_{V,\\mathrm{m}}/R$": "Molare Wärmekapazität, $C_{V,\\mathrm{m}}/R$",
    # ch25_04_hydrogen.pdf, ch25_04_hydrogen.svg
    "equilibrium mixture": "Gleichgewichtsmischung",
    "para-hydrogen": "Parawasserstoff",
    #   as received: "normal hydrogen\n(frozen 3 : 1 mixture)"
    "normal hydrogen\n(frozen #0 : #1 mixture)": ("Normalwasserstoff\n(eingefrorene\n#0 : #1-Mischung)", {"dy": -0.1}),
    "points: tabulated (computed)": "Punkte: tabelliert (berechnet)",
    # "Temperature, $T$/K": "Temperatur, $T$/K",  (common.py)
    "Rotational heat capacity, $C_{V,\\mathrm{m}}$(rot)/$R$": "Rotationswärmekapazität, $C_{V,\\mathrm{m}}$(rot)/$R$",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch25_04_hydrogen.csv, ch25_04_n2.csv
    # "Temperature/K": "Temperatur/K",  (common.py)
    # ch25_04_hydrogen.csv
    "Equilibrium mixture CV,m(rot)/R (computed)": "Gleichgewichtsmischung CV,m(rot)/R (berechnet)",
    "Para-hydrogen CV,m(rot)/R (computed)": "Parawasserstoff CV,m(rot)/R (berechnet)",
    "Ortho-hydrogen CV,m(rot)/R (computed)": "Orthowasserstoff CV,m(rot)/R (berechnet)",
    "Normal hydrogen, frozen #0:#1, CV,m(rot)/R (computed)": "Normalwasserstoff, eingefroren #0:#1, CV,m(rot)/R (berechnet)",
    "Normal hydrogen (Cp,m − #0/#1 R)/R (tabulated, computed)": "Normalwasserstoff (Cp,m − #0/#1 R)/R (tabelliert, berechnet)",
    "Para-hydrogen (Cp,m − #0/#1 R)/R (tabulated, computed)": "Parawasserstoff (Cp,m − #0/#1 R)/R (tabelliert, berechnet)",
    # ch25_04_n2.csv
    "Translation CV,m/R (computed)": "Translation CV,m/R (berechnet)",
    "Rotation CV,m/R (computed)": "Rotation CV,m/R (berechnet)",
    "Vibration CV,m/R (computed)": "Schwingung CV,m/R (berechnet)",
    "Total CV,m/R (computed)": "Summe CV,m/R (berechnet)",
    "Tabulated (Cp,m − R)/R (NIST-JANAF)": "Tabelliert (Cp,m − R)/R (NIST-JANAF)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s254-fig1-alt (138 characters)
    # numbers: #0=3, #1=2, #2=3, #3=0.41, #4=1000
    # Graph of nitrogen's heat capacity against temperature: translation gives #0/#1 R, rotation
    # adds R near #2 K, vibration only #3 R at #4 K.
    "s254-fig1-alt": ("Wärmekapazität von Stickstoff gegen die Temperatur: Translation ergibt #0/#1 R, "
        "Rotation fügt R nahe #2 K hinzu, Schwingung nur #3 R bei #4 K."),
    # s254-fig1-long (811 characters)
    # numbers: #0=0.3, #1=6000, #2=0, #3=4.1, #4=3, #5=2, #6=5, #7=2, #8=7, #9=2, #10=1.5,
    # #11=1.1, #12=2.3, #13=1, #14=6, #15=0.41, #16=1000, #17=0.97, #18=6000, #19=77.35,
    # #20=100, #21=6000, #22=1000, #23=3.60, #24=6000, #25=3.47
    # The horizontal axis gives the temperature on a logarithmic scale from #0 to #1 kelvin; the
    # vertical axis gives the molar heat capacity at constant volume divided by R, from #2 to
    # #3, with dotted lines at #4/#5, #6/#7, and #8/#9. Three stacked bands, computed for a
    # rigid rotor and a harmonic oscillator, add up to the total, a solid line. Translation, the
    # lowest band, is #10 at every temperature. Rotation, hatched, overshoots to #11 near #12
    # kelvin and settles at #13 above about #14 kelvin. Vibration, the top band, reaches #15 at
    # #16 kelvin and #17 at #18 kelvin. A dashed line marks the boiling point, #19 kelvin; left
    # of it the gas is hypothetical. Open circles, tabulated values from #20 to #21 kelvin, lie
    # on the total up to #22 kelvin and rise above it to #23 at #24 kelvin, where the total is
    # #25.
    "s254-fig1-long": (
        "Die waagerechte Achse zeigt die Temperatur auf einer logarithmischen Skala von #0 bis #1 "
        "Kelvin, die senkrechte Achse die molare Wärmekapazität bei konstantem Volumen geteilt durch "
        "R, von #2 bis #3, mit gepunkteten Linien bei #4/#5, #6/#7 und #8/#9. Drei gestapelte "
        "Bänder, berechnet für einen starren Rotor und einen harmonischen Oszillator, addieren sich "
        "zur Summe, einer durchgezogenen Linie. Die Translation, das unterste Band, beträgt bei jeder "
        "Temperatur #10. Die Rotation, schraffiert, schießt nahe #12 Kelvin bis auf #11 hinaus und "
        "pendelt sich oberhalb von etwa #14 Kelvin bei #13 ein. Die Schwingung, das oberste Band, "
        "erreicht #15 bei #16 Kelvin und #17 bei #18 Kelvin. Eine gestrichelte Linie markiert den "
        "Siedepunkt, #19 Kelvin; links davon ist das Gas hypothetisch. Offene Kreise, tabellierte "
        "Werte von #20 bis #21 Kelvin, liegen bis #22 Kelvin auf der Summe und steigen darüber, bis "
        "auf #23 bei #24 Kelvin, wo die Summe #25 beträgt."),
    # s254-fig2-alt (141 characters)
    # numbers: #0=49
    # Graph of the rotational heat capacity of hydrogen against temperature: the equilibrium
    # mixture peaks near #0 K, normal hydrogen rises slowly.
    "s254-fig2-alt": ("Rotationswärmekapazität von Wasserstoff gegen die Temperatur: Maximum der "
        "Gleichgewichtsmischung nahe #0 K, langsamer Anstieg bei Normalwasserstoff."),
    # s254-fig2-long (810 characters)
    # numbers: #0=20, #1=350, #2=0, #3=2.3, #4=1, #5=2.07, #6=49, #7=0.69, #8=150, #9=1,
    # #10=0.02, #11=50, #12=1.47, #13=170, #14=1.09, #15=300, #16=3, #17=1, #18=0.02, #19=60,
    # #20=0.96, #21=300
    # The horizontal axis gives the temperature from #0 to #1 kelvin; the vertical axis gives
    # the rotational part of the molar heat capacity divided by R, from #2 to #3, with a dotted
    # line at #4, the classical value. Three curves are computed for a rigid rotor. The solid
    # curve, the equilibrium mixture, rises to a sharp peak of #5 near #6 kelvin and falls to #7
    # at #8 kelvin before approaching #9. The dashed curve, para-hydrogen, is only #10 at #11
    # kelvin, peaks at #12 near #13 kelvin, and falls to #14 at #15 kelvin. The dash-dot curve,
    # normal hydrogen as a frozen #16 to #17 mixture of ortho and para, is only #18 at #19
    # kelvin and rises slowly to #20 at #21 kelvin. Open circles and open squares, tabulated
    # values for normal and para-hydrogen computed from the levels, lie on the dash-dot and
    # dashed curves.
    "s254-fig2-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 Kelvin, die senkrechte Achse den "
        "Rotationsanteil der molaren Wärmekapazität geteilt durch R, von #2 bis #3, mit einer "
        "gepunkteten Linie bei #4, dem klassischen Wert. Drei Kurven sind für einen starren Rotor "
        "berechnet. Die durchgezogene Kurve, die Gleichgewichtsmischung, steigt zu einem scharfen "
        "Maximum von #5 nahe #6 Kelvin an und fällt bei #8 Kelvin auf #7, bevor sie sich dem Wert #9 "
        "nähert. Die gestrichelte Kurve, Parawasserstoff, beträgt bei #11 Kelvin nur #10, hat ein "
        "Maximum von #12 nahe #13 Kelvin und fällt bei #15 Kelvin auf #14. Die strichpunktierte "
        "Kurve, Normalwasserstoff als eingefrorene Mischung aus Ortho und Para im Verhältnis #16 zu "
        "#17, beträgt bei #19 Kelvin nur #18 und steigt langsam auf #20 bei #21 Kelvin. Offene Kreise "
        "und offene Quadrate, aus den Niveaus berechnete tabellierte Werte für Normal- und "
        "Parawasserstoff, liegen auf der strichpunktierten und der gestrichelten Kurve."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label

