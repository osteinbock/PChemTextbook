"""German strings for Section 10.4: figures, figure texts, CSV cells, TikZ labels.

Migrated from the pilot's translations/de/strings_de.py (2026-11-22, infrastructure agent B).
Check: python -I translations/de/compute/run_de.py ch10_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib); 'Inverse temperature, #0 K/$T$' and 'Temperature, $T$/K'
# come from common.py ----
FIG = {
    "least-squares line": "Ausgleichsgerade",
    "circles: canister A\nsquares: canister B": "Kreise: Behälter A\nQuadrate: Behälter B",
    "Rate constant,\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)]": "Geschwindigkeitskonstante,\nln[$k$/(cm$^3$ Molekül$^{-1}$ s$^{-1}$)]",
    "three-parameter\nexpression": "Drei-Parameter-\nAusdruck",
    # build check B5: the long word on the lower line
    "Arrhenius line,\nextended": "verlängerte\nArrhenius-Gerade",
    "range of\nthe line": "Bereich\nder Geraden",
    "measured, #0 K": "gemessen, #0 K",
}

# ---- CSV cells (numbers in the files keep the decimal point: stil_de.md D2) ----
CSV = {
    "Canister": "Behälter",
    "k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), measured": "k/(10⁻¹⁴ cm³ Molekül⁻¹ s⁻¹), gemessen",
    "Uncertainty of k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)": "Unsicherheit von k/(10⁻¹⁴ cm³ Molekül⁻¹ s⁻¹)",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured": "ln[k/(cm³ Molekül⁻¹ s⁻¹)], gemessen",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], least-squares line": "ln[k/(cm³ Molekül⁻¹ s⁻¹)], Ausgleichsgerade",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], three-parameter expression (#0–#1 K), extended": "ln[k/(cm³ Molekül⁻¹ s⁻¹)], Drei-Parameter-Ausdruck (#0–#1 K), verlängert",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line (#0–#1 K), extended": "ln[k/(cm³ Molekül⁻¹ s⁻¹)], Arrhenius-Gerade (#0–#1 K), verlängert",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, lower end of error bar": "ln[k/(cm³ Molekül⁻¹ s⁻¹)], gemessen, unteres Ende des Fehlerbalkens",
    "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, upper end of error bar": "ln[k/(cm³ Molekül⁻¹ s⁻¹)], gemessen, oberes Ende des Fehlerbalkens",
    "Local activation energy/(kJ mol⁻¹), three-parameter": "Lokale Aktivierungsenergie/(kJ mol⁻¹), Drei-Parameter-Ausdruck",
}

# ---- alt texts, long descriptions, word values (#n = the n-th number of the English) ----
VALUES = {
    "s104-b-nT": "sieben",
    "s104-e4-ratio": "vier",
    "s104-fig1-alt": (
        "Auftragung von ln k gegen 1/T für OH + CH4: vierzehn Messpunkte liegen nahe einer "
        "Geraden, deren Steigung die Aktivierungsenergie ergibt."),
    "s104-fig1-long": (
        "Die waagerechte Achse ist die inverse Temperatur, #0 Kelvin geteilt durch T, von #1 bis "
        "#2; eine Skala am oberen Rand gibt die Temperatur selbst an, von #3 bis #4 Kelvin. Die "
        "senkrechte Achse ist der natürliche Logarithmus der Geschwindigkeitskonstante k von OH + "
        "CH4 in Kubikzentimetern pro Molekül und Sekunde, von #5 bis #6. Vierzehn Messpunkte, "
        "sieben mit Methan aus Behälter A (große offene Kreise) und sieben aus Behälter B (kleine "
        "offene Quadrate), liegen bei sieben Solltemperaturen zwischen #7 und #8 Kelvin, jeder "
        "mit einem kurzen senkrechten Fehlerbalken. Sie folgen einer Ausgleichsgeraden, die von "
        "#9 am kältesten Punkt (rechts) auf #10 am wärmsten (links) ansteigt; ihre Steigung "
        "beträgt #11 pro Achseneinheit, also #12 Kelvin. Die Streuung der Punkte um die Gerade "
        "beträgt in k etwa #13 Prozent."),
    "s104-fig2-alt": (
        "Auftragung von ln k gegen 1/T für OH + CH4 von #0 bis #1 K: Die empfohlene Kurve biegt "
        "nach oben ab und liegt weit über der verlängerten Geraden."),
    "s104-fig2-long": (
        "Die waagerechte Achse ist die inverse Temperatur, #0 Kelvin geteilt durch T, von #1 bis "
        "#2; eine Skala am oberen Rand markiert #3, #4, #5 und #6 Kelvin. Die senkrechte Achse "
        "ist der natürliche Logarithmus der Geschwindigkeitskonstante k von OH + CH4 in "
        "Kubikzentimetern pro Molekül und Sekunde, von #7 bis #8. Ein schattiertes Band markiert "
        "#9 bis #10 Kelvin, den Bereich des empfohlenen Arrhenius-Ausdrucks. Dessen Gerade "
        "(gestrichelt) verläuft von #11 bei #12 Kelvin bis #13 bei #14 Kelvin. Der "
        "Drei-Parameter-Ausdruck (durchgezogene Kurve), angepasst an Messungen zwischen #15 und "
        "#16 Kelvin und darüber hinaus gezeichnet, folgt der Geraden innerhalb des Bandes und "
        "verläuft bei höheren Temperaturen darüber; er erreicht #17 bei #18 Kelvin. Ein einzelner "
        "Messpunkt bei #19 Kelvin (offenes Quadrat mit Fehlerbalken) liegt bei #20, auf der "
        "Kurve; sein k ist etwa #21-mal so groß wie nach der Geraden."),
    "s104-fig3-alt": (
        "Schematisches Energieprofil: Die Energie steigt von den Reaktanten über eine Barriere an "
        "und fällt zu Produkten ab, die höher liegen als die Reaktanten."),
    "s104-fig3-long": (
        "Die Energie ist ohne Skala nach oben gegen den Reaktionsverlauf aufgetragen. Eine "
        "waagerechte Linie links markiert die Reaktanten. Die Kurve steigt steil zu einem "
        "einzigen glatten Maximum an, beschriftet als Maximum der Barriere, und fällt zu einer "
        "waagerechten Linie rechts ab, den Produkten, die etwas oberhalb der halben Höhe liegen. "
        "Ein Doppelpfeil links reicht vom Niveau der Reaktanten bis zum Maximum, die "
        "Aktivierungsenergie der Hinreaktion. Ein zweiter Pfeil rechts reicht vom Niveau der "
        "Produkte bis zum Maximum, die Aktivierungsenergie der Rückreaktion. Ein dritter Pfeil "
        "ganz rechts reicht vom Niveau der Reaktanten, als gepunktete Linie verlängert, bis zum "
        "Niveau der Produkte und ist als Differenz der beiden Aktivierungsenergien beschriftet."),
}

# ---- TikZ: each English text occurs exactly once in book/figures/src/ch10_04_profile.tex ----
TIKZ = {
    "ch10_04_profile": [
        ("\\usepackage{tikz}", "\\usepackage{amstext}\n\\usepackage{tikz}"),
        ("{Energy}", "{Energie}"),
        ("{$E_\\mathrm{a,f}$}", "{$E_{\\mathrm{a,hin}}$}"),
        ("{$E_\\mathrm{a,r}$}", "{$E_{\\mathrm{a},\\text{rück}}$}"),
        ("{$E_\\mathrm{a,f}-E_\\mathrm{a,r}$}",
         "{$E_{\\mathrm{a,hin}}-E_{\\mathrm{a},\\text{rück}}$}"),
        ("{Progress of the reaction}", "{Reaktionsverlauf}"),
        # "Reaktanten" is longer than "reactants" and ran into the energy axis (build
        # check B4): the label starts at the axis; the E_a,f arrow and its label move right
        ("\\node[anchor=south] at (0.62,0.03) {reactants};",
         "\\node[anchor=south west,inner sep=1pt] at (0.1,0.03) {Reaktanten};"),
        ("\\draw[arr,garnet] (1.45,0.03) -- (1.45,2.97);",
         "\\draw[arr,garnet] (1.72,0.03) -- (1.72,2.97);"),
        ("\\node[garnet,anchor=east] at (1.38,1.5)",
         "\\node[garnet,anchor=east] at (1.65,1.5)"),
        ("{products}", "{Produkte}"),
        ("{top of the barrier}", "{Maximum der Barriere}"),
    ],
}
TIKZ_KEEP = []
