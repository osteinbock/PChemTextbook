"""German strings for Section 23.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch23/ch23_02.py; filled by the Chapter 23 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch23_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch23_02_sv.pdf, ch23_02_sv.svg
    "NATA in water": "NATA in Wasser",
    "spectrin, native": "Spektrin, nativ",
    "Acrylamide concentration, [Q]/(mol L$^{-1}$)": "Acrylamidkonzentration, [Q]/(mol L$^{-1}$)",
    #   as received: "Yield ratio, Φ$_{\\mathrm{F,0}}$/Φ$_{\\mathrm{F}}$"
    "Yield ratio, Φ$_{\\mathrm{F,#0}}$/Φ$_{\\mathrm{F}}$":
        "Verhältnis der Ausbeuten, Φ$_{\\mathrm{F,#0}}$/Φ$_{\\mathrm{F}}$",
    # ch23_02_fret.pdf, ch23_02_fret.svg
    "Donor–acceptor distance, $r$/nm": "Abstand Donor–Akzeptor, $r$/nm",
    "Transfer efficiency, Φ$_{\\mathrm{T}}$": "Transfereffizienz, Φ$_{\\mathrm{T}}$",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$r = R_0$", "½ $R_0$", "2 $R_0$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch23_02_fret.csv
    "Transfer efficiency (R0 = #0 nm)": "Transfereffizienz (R0 = #0 nm)",
    # ch23_02_sv.csv
    "Yield ratio, NATA in water": "Verhältnis der Ausbeuten, NATA in Wasser",
    "Yield ratio, native spectrin": "Verhältnis der Ausbeuten, natives Spektrin",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s232-fig1-alt (144 characters)
    "s232-fig1-alt": (
        "Jablonski-Diagramm: Absorption erreicht höhere Niveaus von S₁ oder S₂, das Molekül "
        "relaxiert ins tiefste Niveau von S₁ oder T₁ und emittiert von dort."),
    # s232-fig1-long (1403 characters)
    "s232-fig1-long": (
        "Die Energie steigt nach oben; die Energien sind schematisch. Links stehen drei "
        "Singulettzustände, jeder eine dicke Linie mit dünneren Schwingungsniveaus darüber: der "
        "Grundzustand S₀ ganz unten, S₁ weiter oben und S₂ ganz oben. Ein Schwingungsniveau von S₁, "
        "rechts von S₂ gezeichnet, hat dieselbe Energie wie S₂. Rechts davon liegt, tiefer als S₁, "
        "der tiefste Triplettzustand T₁; sein oberstes Schwingungsniveau hat dieselbe Energie wie "
        "S₁. Der Grundzustand reicht unter ihm hindurch. Gerade Pfeile markieren Strahlungsübergänge, "
        "gewellte Pfeile strahlungslose Schritte. Zwei gerade, mit Absorption beschriftete Pfeile "
        "führen vom tiefsten Niveau von S₀ hinauf zu einem höheren Schwingungsniveau von S₂ und von "
        "S₁. Ein waagerechter gewellter Pfeil mit der Beschriftung IC (innere Umwandlung) führt von "
        "S₂ hinüber zum Niveau von S₁ mit derselben Energie, und ein gewellter Pfeil mit der "
        "Beschriftung VR (Schwingungsrelaxation) führt innerhalb von S₁ hinab zu dessen tiefstem "
        "Niveau. Vom tiefsten Niveau von S₁ aus endet ein gerader, mit Fluoreszenz beschrifteter "
        "Pfeil nach unten auf einem höheren Schwingungsniveau von S₀, ein gewellter Pfeil mit der "
        "Beschriftung IC führt hinab nach S₀, und ein waagerechter gewellter Pfeil mit der "
        "Beschriftung ISC (Intersystem Crossing) führt nach rechts zum obersten Niveau von T₁. Ein "
        "gewellter Pfeil mit der Beschriftung VR führt innerhalb von T₁ hinab zu dessen tiefstem "
        "Niveau. Von dort führen ein gerader, mit Phosphoreszenz beschrifteter Pfeil nach unten und "
        "ein gewellter Pfeil mit der Beschriftung ISC nach S₀. Der Fluoreszenzpfeil ist kürzer als "
        "der Absorptionspfeil nach S₁, und der Phosphoreszenzpfeil ist noch kürzer."),
    # s232-fig2-alt (149 characters)
    # numbers: #0=1
    "s232-fig2-alt": (
        "Diagramm des Fluoreszenzverhältnisses gegen die Acrylamidkonzentration: zwei Geraden ab "
        "#0, steil für NATA in Wasser, flach für natives Spektrin."),
    # s232-fig2-long (762 characters)
    # numbers: #0=0, #1=0.20, #2=0.8, #3=5, #4=1, #5=1, #6=17.5, #7=4.50, #8=0.20, #9=4.4,
    # #10=1.9, #11=1
    "s232-fig2-long": (
        "Die waagerechte Achse zeigt die Acrylamidkonzentration von #0 bis #1 mol pro Liter, die "
        "senkrechte Achse das Verhältnis der Fluoreszenzquantenausbeuten ohne und mit Quencher, von "
        "#2 bis #3. Beide Geraden sind aus den gespeicherten Stern-Volmer-Konstanten berechnet; "
        "Messpunkte sind nicht eingezeichnet. Eine dünne gepunktete waagerechte Linie markiert ein "
        "Verhältnis von #4. Die durchgezogene Gerade für die Tryptophan-Modellverbindung NATA in "
        "Wasser beginnt bei #5 und steigt mit der Steigung #6 Liter pro Mol bis auf #7 bei #8 mol "
        "pro Liter. Die gestrichelte Gerade für die Tryptophane von nativem Spektrin steigt mit der "
        "Steigung #9 Liter pro Mol bis auf #10. Bei beiden ist der Überschuss des Verhältnisses über "
        "#11 proportional zur Quencherkonzentration; die Steigung ist das Produkt aus der "
        "Geschwindigkeitskonstante der Löschung und der Lebensdauer ohne Quencher."),
    # s232-fig3-alt (149 characters)
    # numbers: #0=1, #1=0
    "s232-fig3-alt": (
        "Transfereffizienz gegen den Abstand Donor–Akzeptor: ein S-förmiger Abfall von fast #0 auf "
        "fast #1 zwischen halbem und doppeltem Förster-Radius."),
    # s232-fig3-long (567 characters)
    # numbers: #0=0, #1=16, #2=0, #3=1, #4=6.26, #5=550, #6=1, #7=0.5, #8=0, #9=3.13, #10=12.5,
    # #11=0.985, #12=0.015
    "s232-fig3-long": (
        "Die waagerechte Achse zeigt den Abstand zwischen Donor und Akzeptor von #0 bis #1 nm, die "
        "senkrechte Achse die Transfereffizienz von #2 bis #3. Die Kurve ist aus der Formel für die "
        "Effizienz berechnet, mit dem Förster-Radius #4 nm des Farbstoffpaars Atto #5 und Atto 647N. "
        "Bei kleinen Abständen bleibt sie nahe #6, beim Förster-Radius, den dünne gepunktete Linien "
        "markieren, geht sie durch #7, und bei großen Abständen nähert sie sich #8. Ein schattierter "
        "Streifen von #9 nm bis #10 nm, vom halben bis zum doppelten Förster-Radius, enthält fast den "
        "ganzen Abfall: Die Effizienz beträgt am linken Rand #11 und am rechten Rand #12."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
    "ch23_02_jablonski": [
        ("{singlets}", "{Singuletts}"),
        ("{triplet}", "{Triplett}"),
        ("{Energy (schematic)}", "{Energie (schematisch)}"),
        ("{Fluorescence}", "{Fluoreszenz}"),
        ("{Phosphorescence}", "{Phosphoreszenz}"),
        # no English words (stay unless you add them):
        #   "{S$_0$}", "{S$_1$}", "{S$_2$}", "{T$_1$}", "{IC}", "{VR}", "{ISC}"
    ],
}
TIKZ_KEEP = ["Absorption"]   # English words that are also correct German in a TikZ label
