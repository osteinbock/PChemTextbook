"""German strings for Section 22.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch22/ch22_03.py; filled by the Chapter 22 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch22_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_03_morse.pdf, ch22_03_morse.svg
    "Morse limit": "Morse-Grenze",
    "Bond length, $r$/pm": "Bindungslänge, $r$/pm",
    "Energy above the minimum, $E$/eV": "Energie über dem Minimum, $E$/eV",
    "harmonic": ("harmonisch", {"fontsize": 6.5}),
    # ch22_03_birge.pdf, ch22_03_birge.svg
    "area under the line\n≈ $D_0/hc$": "Fläche unter\nder Geraden\n≈ $D_0/hc$",
    "spacings, from a fit\nto the measured levels": "Abstände aus einer Anpassung\nan die gemessenen Niveaus",
    "straight line,\nextended": "Gerade,\nverlängert",
    #   as received: "zero at 66.0"
    "zero at #0": "null bei #0",
    "Level spacing, ΔG̃($v$ + ½)/cm$^{-1}$": "Niveauabstand, ΔG̃($v$ + ½)/cm$^{-1}$",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "$v$ = 0", "$D_\\mathrm{e}$", "$D_0$", "$v$ + ½"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch22_03_birge.csv
    "Spacing from the fit to measured levels, ΔG̃/cm⁻¹":
        "Abstand aus der Anpassung an gemessene Niveaus, ΔG̃/cm⁻¹",
    "Fitted straight line/cm⁻¹": "Ausgleichsgerade/cm⁻¹",
    # ch22_03_morse.csv
    "Level v": "Niveau v",
    "Morse level E/eV": "Morse-Niveau E/eV",
    "Inner turning point r/pm": "Innerer Umkehrpunkt r/pm",
    "Outer turning point r/pm": "Äußerer Umkehrpunkt r/pm",
    "Harmonic level E/eV": "Harmonisches Niveau E/eV",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # Tabelle 22.3, Spalte „IR-aktiv“
    "s223-tab-hf-ir": "ja",
    "s223-tab-hcl-ir": "ja",
    "s223-tab-hbr-ir": "ja",
    "s223-tab-co-ir": "ja",
    "s223-tab-n2-ir": "nein",
    "s223-tab-o2-ir": "nein",
    "s223-tab-cl2-ir": "nein",
    # s223-fig1-alt (152 characters)
    "s223-fig1-alt": (
        "Diagramm der Morse-Mulde von HCl mit Schwingungsniveaus, die zur Dissoziationsgrenze hin "
        "zusammenrücken, neben einer äquidistanten harmonischen Leiter."),
    # s223-fig1-long (751 characters)
    # numbers: #0=60, #1=400, #2=0, #3=6, #4=127.46, #5=5.250, #6=0, #7=27, #8=0.358, #9=0.017,
    # #10=0, #11=5.066, #12=16, #13=0.371
    "s223-fig1-long": (
        "Das Hauptfeld zeigt waagerecht die Bindungslänge r von #0 bis #1 pm und senkrecht die "
        "Energie über dem Boden der Mulde von #2 bis #3 eV. Die durchgezogene Morse-Kurve hat ihr "
        "Minimum bei #4 pm, steigt bei kurzen Bindungslängen steil an und läuft zu einer gepunkteten "
        "Linie bei #5 eV hin flach aus, der Dissoziationsgrenze dieser Morse-Mulde. Waagerechte "
        "Linien zwischen den Umkehrpunkten oder bis zum Rand des Diagramms markieren die Niveaus "
        "v = #6 bis #7, deren Abstände von #8 eV am Boden auf #9 eV nahe dem oberen Ende schrumpfen. "
        "Pfeile markieren die Potentialtiefe De, vom Minimum bis zur Grenze, und die "
        "Dissoziationsenergie D0, von v = #10 bis zur Grenze, #11 eV. Ein schmales Feld zeigt die "
        "harmonische Leiter mit derselben harmonischen Wellenzahl, #12 gestrichelte Linien im "
        "Abstand von #13 eV, die über die Grenze hinaus weiterlaufen."),
    # s223-fig2-alt (149 characters)
    "s223-fig2-alt": (
        "Niveauabstände von Chlor gegen v + ½: Sie fallen nahezu auf einer Geraden, deren "
        "Fläche bis zur Achse fast die Dissoziationsenergie ergibt."),
    # s223-fig2-long (675 characters)
    # numbers: #0=0, #1=84, #2=0, #3=650, #4=0.5, #5=39.5, #6=554.35, #7=182.78, #8=589.79,
    # #9=8.932, #10=66.0, #11=19,470, #12=20,000
    "s223-fig2-long": (
        "Die waagerechte Achse zeigt v + ½ von #0 bis #1, die senkrechte Achse den Abstand zwischen "
        "benachbarten Schwingungsniveaus von Chlor in reziproken Zentimetern, von #2 bis #3. Vierzig "
        "Punkte, für v + ½ = #4 bis #5, fallen von #6 auf #7 reziproke Zentimeter, entlang einer "
        "leicht nach unten gekrümmten Kurve. Eine gestrichelte Ausgleichsgerade durch alle vierzig "
        "beginnt auf der senkrechten Achse bei #8 reziproken Zentimetern, fällt um #9 pro Einheit "
        "von v und erreicht, über den letzten Punkt hinaus verlängert, null bei v + ½ = #10. Das "
        "schattierte Dreieck unter der Geraden hat eine Fläche von #11 reziproken Zentimetern, die "
        "Abschätzung der Dissoziationsenergie D0 geteilt durch hc, gegenüber #12 aus der "
        "Thermochemie."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
