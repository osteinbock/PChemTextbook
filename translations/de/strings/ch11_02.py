"""German strings for Section 11.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch11/ch11_02.py; filled by the Chapter 11 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch11_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch11_02_profile.pdf, ch11_02_profile.svg
    "lowered by #0 kJ mol$^{-1}$": "um #0 kJ mol$^{-1}$ gesenkt",
    "uncatalyzed": "unkatalysiert",
    "acid,\npH #0": "Säure,\npH #0",
    "reactants": "Reaktanten",
    "products": ("Produkte", {"dx": -0.04}),
    "Reaction coordinate": "Reaktionskoordinate",
    "Gibbs energy above\nreactants/(kJ mol$^{-1}$)": "Freie Enthalpie über den\nReaktanten/(kJ mol$^{-1}$)",
    # ch11_02_langmuir.pdf, ch11_02_langmuir.svg
    "half covered\nat #0 bar": "halb bedeckt\nbei #0 bar",
    "initial slope $b$": ("Anfangs-\nsteigung $b$", {"dy": -0.03}),
    "full coverage": "volle Bedeckung",
    "Fractional coverage, $\\theta$": "Bedeckungsgrad, $\\theta$",
    # ch11_02_fit.pdf, ch11_02_fit.svg
    "nonlinear fit": "nichtlineare Anpassung",
    "from straight line": "aus der Geraden",
    "Sucrose concentration, [S]/(mmol L$^{-1}$)": "Saccharosekonzentration, [S]/(mmol L$^{-1}$)",
    "Initial rate, $v$/(µmol L$^{-1}$ s$^{-1}$)": "Anfangsgeschwindigkeit,\n$v$/(µmol L$^{-1}$ s$^{-1}$)",
    "straight-line fit": ("Ausgleichsgerade", {"dx": 0.015, "dy": -0.12}),   # B11: below both lines
}

CSV = {
    # ch11_02_fit.csv
    "v/(µmol L⁻¹ s⁻¹), simulated": "v/(µmol L⁻¹ s⁻¹), simuliert",
    "Standard deviation of v/(µmol L⁻¹ s⁻¹)": "Standardabweichung von v/(µmol L⁻¹ s⁻¹)",
    "v/(µmol L⁻¹ s⁻¹), weighted nonlinear fit": "v/(µmol L⁻¹ s⁻¹), gewichtete nichtlineare Anpassung",
    "v/(µmol L⁻¹ s⁻¹), unweighted straight-line fit": "v/(µmol L⁻¹ s⁻¹), ungewichtete Ausgleichsgerade",
    "Lower end of the error bar of 1/v, #0/(v + σ)/(L s µmol⁻¹)":
        "Unteres Ende des Fehlerbalkens von 1/v, #0/(v + σ)/(L s µmol⁻¹)",
    "Upper end of the error bar of 1/v, #0/(v − σ)/(L s µmol⁻¹)":
        "Oberes Ende des Fehlerbalkens von 1/v, #0/(v − σ)/(L s µmol⁻¹)",
    # ch11_02_langmuir.csv
    "Pressure, p/bar": "Druck, p/bar",
    "Coverage θ, carbon dioxide": "Bedeckungsgrad θ, Kohlenstoffdioxid",
    "Coverage θ, nitrogen": "Bedeckungsgrad θ, Stickstoff",
    # ch11_02_profile.csv
    "Path": "Weg",
    "Top of the pass above the reactants/(kJ mol⁻¹)": "Passhöhe über den Reaktanten/(kJ mol⁻¹)",
    # ch11_02_profile.csv (body)
    "uncatalyzed": "unkatalysiert",
    "acid-catalyzed, pH #0": "säurekatalysiert, pH #0",
}

VALUES = {
    "s112-fig1-alt": "Profil der freien Enthalpie der Saccharosehydrolyse: Mit Säure liegt der Pass #0 Kilojoule "
                     "pro Mol tiefer, zwischen denselben Endpunkten.",
    "s112-fig1-long": (
        "Die waagerechte Achse ist die Reaktionskoordinate, ohne Skala, von den Reaktanten, Saccharose "
        "und Wasser, links zu den Produkten, Glucose und Fructose, rechts. Die senkrechte Achse ist die "
        "freie Enthalpie über den Reaktanten, von #0 bis etwa #1 Kilojoule pro Mol. Zwei Kurven beginnen "
        "auf derselben Höhe der Reaktanten, steigen zu je einem Pass an und fallen auf dieselbe Höhe der "
        "Produkte, die ohne Maßstab unterhalb der Reaktanten gezeichnet ist. Die durchgezogene Kurve, der "
        "unkatalysierte Weg, erreicht ihr Maximum bei #2 Kilojoule pro Mol. Die gestrichelte Kurve, der "
        "durch Säure bei pH #3 katalysierte Weg, erreicht ihr Maximum bei etwa #4. Ein Doppelpfeil zwischen "
        "den beiden Maxima markiert die Differenz, #5 Kilojoule pro Mol, berechnet aus dem Verhältnis der "
        "beiden Geschwindigkeitskonstanten bei #6 Kelvin."),
    "s112-fig2-alt": "Bedeckungsgrad gegen Druck auf Zeolith H-Y: Kohlenstoffdioxid füllt die Oberfläche fast bis zur Sättigung, Stickstoff bleibt nahe null.",
    "s112-fig2-long": (
        "Die waagerechte Achse zeigt den Druck von #0 bis #1 bar, die senkrechte den Anteil der besetzten "
        "Adsorptionsplätze, von #2 bis knapp über #3. Beide Kurven sind aus der Langmuir-Isotherme "
        "berechnet, mit Parametern, die an Messungen bei #4 Kelvin angepasst sind. Die durchgezogene Kurve "
        "für Kohlenstoffdioxid steigt zuerst steil an und biegt dann ab: Sie erreicht #5, markiert durch "
        "einen gefüllten Kreis, bei #6 bar und #7 bei #8 bar und nähert sich der gepunkteten waagerechten "
        "Linie der vollen Bedeckung. Eine dünne gepunktete Gerade vom Ursprung zeigt ihre "
        "Anfangssteigung. Die gestrichelte Kurve für Stickstoff verläuft nahe der Achse nahezu geradlinig "
        "und erreicht bei #10 bar nur #9."),
    "s112-sim-nw": "sieben",
    "s112-fig3-alt": "Zwei Auftragungen derselben simulierten Enzymdaten: Kurve und doppelt-reziproke Gerade; die Anpassungen ergeben verschiedene Michaelis-Konstanten.",
    "s112-fig3-long": (
        "Teilbild (a) zeigt die Anfangsgeschwindigkeit, #0 bis #1 Mikromol pro Liter und Sekunde, gegen "
        "die Saccharosekonzentration, #2 bis #3 Millimol pro Liter. Die sieben simulierten Punkte mit "
        "Fehlerbalken steigen steil an und flachen dann ab. Die durchgezogene Kurve, die gewichtete "
        "nichtlineare Anpassung, flacht bei #4 Mikromol pro Liter und Sekunde ab, mit einer "
        "Michaelis-Konstante von #5 Millimol pro Liter; die gestrichelte Kurve aus der ungewichteten "
        "Ausgleichsgeraden flacht bei #6 ab, mit einer Michaelis-Konstante von #7. Die Simulation "
        "verwendete #8 und #9. Teilbild (b) zeigt die reziproke Geschwindigkeit, #10 bis #11 Liter mal "
        "Sekunde pro Mikromol, gegen die reziproke Konzentration, #12 bis #13 Liter pro Millimol. Der "
        "Punkt bei der niedrigsten Konzentration liegt am weitesten rechts und am höchsten, mit dem "
        "längsten Fehlerbalken. Die beiden angepassten Geraden kreuzen sich nahe den Punkten in "
        "Ursprungsnähe und laufen zum Punkt bei der niedrigsten Konzentration hin auseinander."),
}

TIKZ = {
}
TIKZ_KEEP = []
