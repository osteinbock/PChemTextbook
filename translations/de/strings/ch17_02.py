"""German strings for Section 17.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch17/ch17_02.py; filled by the Chapter 17 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch17_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch17_02_rdf1s.pdf, ch17_02_rdf1s.svg
    "Density, $|\\psi|^2\\pi a_0^3$": "Dichte, $|\\psi|^2\\pi a_0^3$",
    "largest at the nucleus": "am Kern am größten",
    "peak at $r=a_0$": "Maximum bei $r=a_0$",
    # ch17_02_orb3d.pdf, ch17_02_orb3d.svg (2.1.1: panel title of the new 3p z panel)
    "3p$_z$, cut open": "3p$_z$, geöffnet",
    # ch17_02_rdf1s.pdf, ch17_02_rdf1s.svg, ch17_02_rdf.pdf, ch17_02_rdf.svg
    "Radial distribution, $P a_0$": "Radiale Verteilung, $P a_0$",
    # "Distance from the nucleus, $r/a_0$": "Abstand vom Kern, $r/a_0$",  (common.py)
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "(a)", "$4\\pi r^2|\\psi(0)|^2$", "(b)", "1s", "$n$ = 1", "2s", "2p", "$n$ = 2", "3s", "3p",
#   "3d", "$n$ = 3", "(c)", "$x/a_0$", "$z/a_0$", "2p$_x$", "2p$_z$", "$y/a_0$", "3d$_{xy}$",
#   "3d$_{z^2}$", "$x$", "$y$", "$z$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch17_02_orb3d.csv
    "Orbital": "Orbital",
    "Polar angle θ (degrees)": "Polarwinkel θ (Grad)",
    "Azimuth φ (degrees)": "Azimut φ (Grad)",
    "Sign of ψ": "Vorzeichen von ψ",
    "Inner radius, r/a0": "Innerer Radius, r/a0",
    "Outer radius, r/a0": "Äußerer Radius, r/a0",
    # ch17_02_orb3d.csv (body)
    "#0 (node)": "#0 (Knoten)",
    "none": "keine",
    "3p z, inner lobe": "3p z, innere Keule",
    "3p z, outer lobe": "3p z, äußere Keule",
    # ch17_02_rdf1s.csv
    "density |ψ|² × π a0³": "Dichte |ψ|² × π a0³",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s172-f1-alt (146 characters)
    "s172-f1-alt": "Zwei Graphen für 1s des Wasserstoffs: Die Dichte ist am Kern am größten, die "
                   "radiale Verteilung dort null, mit Maximum bei einem Bohrschen Radius.",
    # s172-f1-long (744 characters)
    "s172-f1-long": "Beide Teilbilder haben dieselbe waagerechte Achse, den Abstand vom Kern von #0 "
                    "bis #1 Bohrschen Radien. Teilbild a zeigt die Wahrscheinlichkeitsdichte in "
                    "Einheiten von eins geteilt durch das Produkt aus pi und dem Bohrschen Radius hoch drei: Sie beträgt am "
                    "Kern #2 und fällt stetig ab, auf #3 bei einem Bohrschen Radius und #4 bei "
                    "fünf. Teilbild b zeigt die radiale Verteilungsfunktion in Einheiten von eins "
                    "durch den Bohrschen Radius: Sie ist am Kern null, steigt zu einem einzigen "
                    "Maximum von #5 bei einem Bohrschen Radius an, das ein Punkt markiert, und fällt "
                    "bis fünf Bohrsche Radien auf #6. Eine gepunktete Kurve, vier pi r Quadrat mal "
                    "die Dichte am Kern, steigt von null aus mit dem Quadrat des Abstands an und ist "
                    "bis etwa #7 Bohrsche Radien gezeichnet; die radiale Verteilung folgt ihr bei "
                    "kleinen Abständen und bleibt unter ihr, wenn die Dichte abfällt.",
    # s172-f2-alt (140 characters)
    "s172-f2-alt": "Drei Graphen der radialen Verteilung für n = #0, #1 und #2: Jeder Schritt in n "
                   "verschiebt sie nach außen und fügt bei gleichem l einen Knoten hinzu.",
    # s172-f2-long (695 characters)
    "s172-f2-long": "Drei übereinanderliegende Teilbilder haben dieselbe waagerechte Achse, den "
                    "Abstand vom Kern von #0 bis #1 Bohrschen Radien; die senkrechte Achse ist die "
                    "radiale Verteilung in Einheiten reziproker Bohrscher Radien. Durchgezogene "
                    "Kurven sind s-Orbitale, gestrichelte p-Orbitale und die strichpunktierte Kurve "
                    "das d-Orbital. Teilbild a, n = #2: Die 1s-Kurve hat ein Maximum, #3 bei #4 "
                    "Bohrschen Radius. Teilbild b, n = #5: 2s hat ein kleines inneres Maximum und "
                    "ein Hauptmaximum von #6 bei #7, mit einem Knoten bei #8; 2p hat ein Maximum "
                    "von #9 bei #10. Teilbild c, n = #11: 3s hat drei Maxima, das größte nahe #12, "
                    "mit Knoten bei #13 und #14; 3p hat zwei Maxima mit einem Knoten bei #15; 3d "
                    "hat ein Maximum von #16 bei #17. Punkte markieren diese einzelnen Maxima von "
                    "1s, 2p und 3d, den Kurven mit dem größten l ihrer Schale.",
    # s172-f3-alt (148 characters)
    "s172-f3-alt": "Vier Schnitte durch Isoflächen: 2p x und 2p z sind Keulenpaare mit "
                   "Vorzeichenwechsel, 3d xy hat vier Keulen, 3d z Quadrat zwei Keulen und einen Ring.",
    # s172-f3-long (777 characters)
    "s172-f3-long": "Vier quadratische Schnitte durch den Kern, Achsen in Bohrschen Radien, zeigen "
                    "die Fläche, die #0 Prozent der Wahrscheinlichkeit einschließt. Positive Keulen "
                    "sind gefüllt, negative schraffiert mit gestricheltem Umriss, und gepunktete "
                    "Linien markieren Knoten. Oben links, 2p x: zwei Keulen entlang der x-Achse, "
                    "positiv bei positivem x, bis #1 Bohrsche Radien vom Kern reichend, getrennt "
                    "durch die Ebene x = #2. Oben rechts, 2p z: dieselben Keulen entlang z, "
                    "getrennt durch z = #3. Unten links, 3d xy: vier Keulen zwischen den Achsen, "
                    "positiv, wo x und y dasselbe Vorzeichen haben, bis #4 Bohrsche Radien vom Kern "
                    "reichend, mit den Knotenebenen x = #5 und y = #6. Unten rechts, 3d z Quadrat: "
                    "zwei große positive Keulen entlang z und zwei kleine negative Keulen entlang x, "
                    "Schnitte durch einen negativen Ring; gepunktete Linien unter #7 Grad zur "
                    "z-Achse markieren den Knotendoppelkegel.",
    # s172-f4-alt (2.1.1: six panels)
    "s172-f4-alt": "Isoflächen in drei Dimensionen von 1s, 2p z, 3p z (aufgeschnitten), 3d z Quadrat, "
                   "3d xy und 4f xyz; Lücken zwischen den Keulen markieren Knoten.",
    # s172-f4-long (2.1.1: six panels)
    "s172-f4-long": "Sechs Teilbilder zeigen die Flächen konstanten Betrags von psi, die #0 Prozent "
                    "der Wahrscheinlichkeit einschließen. Helle, mit Plus markierte Keulen sind "
                    "positiv, dunkle, mit Minus markierte negativ. Alle Abstände sind in Bohrschen "
                    "Radien angegeben. 1s: eine Kugel mit dem Radius #1. 2p z: eine positive Keule "
                    "über und eine negative Keule unter der xy-Knotenebene, jede bis #2 reichend. "
                    "3p z, das vordere Viertel weggeschnitten: in jeder Hälfte eine kleine innere "
                    "Keule, die bis #3 reicht, in einer schalenförmigen äußeren Keule mit "
                    "entgegengesetztem Vorzeichen, die bis #4 reicht und jenseits der Knotenkugel "
                    "mit dem Radius #5 liegt. 3d z Quadrat: positive Keulen entlang z, bis #6 "
                    "reichend, ein negativer Ring, bis #7 reichend, und zwischen ihnen die "
                    "Knotenkegel unter #8 Grad zu z. 3d xy, von oben gesehen: vier Keulen zwischen "
                    "den Achsen, mit abwechselndem Vorzeichen, bis #9 reichend. 4f xyz: acht Keulen "
                    "in Richtung der Würfelecken, bis #10 reichend; ihr Vorzeichen wechselt an den "
                    "Knotenebenen xy, yz und xz.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
