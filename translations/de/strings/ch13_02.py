"""German strings for Section 13.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch13/ch13_02.py; German filled by the Chapter 13 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch13_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch13_02_classical.pdf, ch13_02_classical.svg
    "classical\n(Rayleigh–Jeans)": "klassisch\n(Rayleigh-Jeans)",
    "Planck": "Planck",
    "Spectral energy density,\n$\\rho$/(mJ m$^{-3}$ nm$^{-1}$)": "Spektrale Energiedichte,\n$\\rho$/(mJ m$^{-3}$ nm$^{-1}$)",
    # ch13_02_stars.pdf, ch13_02_stars.svg
    "visible": "sichtbar",
    "Betelgeuse": "Beteigeuze",
    "Sun": ("Sonne", {"dx": 70}),
    "Rigel": "Rigel",
    "Energy density relative\nto each star's peak": "Energiedichte relativ zum\nMaximum des Sterns",
    # ch13_02_cmb.pdf, ch13_02_cmb.svg
    "Planck's law, #0 K (line)": ("Plancksches Gesetz,\n#0 K (Linie)", {"dy": 0.05}),
    "FIRAS data (circles)": "FIRAS-Daten (Kreise)",
    "Intensity per unit frequency,\nrelative to the curve's maximum": "Intensität pro Frequenzeinheit,\nrelativ zum Maximum der Kurve",
    "Frequency, $\\mathcal{\\nu}$/GHz": "Frequenz, $\\mathcal{\\nu}$/GHz",
}

CSV = {
    # ch13_02_classical.csv, ch13_02_stars.csv
    "Wavelength/nm": "Wellenlänge/nm",
    # ch13_02_classical.csv
    "Planck distribution/(mJ m-3 nm-1)": "Planck-Verteilung/(mJ m-3 nm-1)",
    "Rayleigh-Jeans law/(mJ m-3 nm-1)": "Rayleigh-Jeans-Gesetz/(mJ m-3 nm-1)",
    # ch13_02_cmb.csv
    "Wavenumber/cm-1": "Wellenzahl/cm-1",
    "Frequency/GHz": "Frequenz/GHz",
    "FIRAS intensity (relative, measured)": "FIRAS-Intensität (relativ, gemessen)",
    "Planck's law at #0 K (relative, computed)": "Plancksches Gesetz bei #0 K (relativ, berechnet)",
    # ch13_02_stars.csv
    "Betelgeuse, #0 K (relative)": "Beteigeuze, #0 K (relativ)",
    "Sun, #0 K (relative)": "Sonne, #0 K (relativ)",
    "Rigel, #0 K (relative)": "Rigel, #0 K (relativ)",
}

VALUES = {
    "s132-fig1-alt": (
        "Energiedichte gegen Wellenlänge bei #0 K: Die Planck-Kurve hat ihr Maximum nahe #1 nm, "
        "die klassische Kurve steigt aus dem Diagramm heraus."),
    "s132-fig1-long": (
        "Die waagerechte Achse zeigt die Wellenlänge von #0 bis #1 Nanometer, die senkrechte Achse "
        "die spektrale Energiedichte von #2 bis #3 Millijoule pro Kubikmeter und Nanometer. Beide "
        "Kurven sind für eine Temperatur von #4 K berechnet. Die durchgezogene Planck-Kurve steigt "
        "von fast null bei #5 Nanometer steil zu einem Maximum von #6 bei #7 Nanometer an und "
        "fällt dann langsam zum Infraroten hin ab. Die gestrichelte klassische Kurve, das "
        "Rayleigh-Jeans-Gesetz, liegt überall über der Planck-Kurve; sie wächst zu kurzen "
        "Wellenlängen hin über alle Grenzen und verlässt das Diagramm oben bei etwa #8 Nanometer. "
        "Bei #9 Nanometer beträgt sie das #10-Fache des Planckschen Werts, und bei #11 Nanometer "
        "unterscheiden sich die beiden um den Faktor #12."),
    "s132-fig2-alt": (
        "Drei auf ihr Maximum skalierte Planck-Kurven: Rigel hat sein Maximum im Ultravioletten, "
        "die Sonne im Sichtbaren, Beteigeuze im Infraroten."),
    "s132-fig2-long": (
        "Die waagerechte Achse zeigt die Wellenlänge von #0 bis #1 Nanometer, mit dem sichtbaren "
        "Band von #2 bis #3 Nanometer schattiert; die senkrechte Achse zeigt die Energiedichte "
        "relativ zum eigenen Maximum jeder Kurve, von #4 bis #5. Die drei Kurven sind "
        "Planck-Verteilungen pro Wellenlängeneinheit, berechnet für die Effektivtemperaturen der "
        "Sterne, jede mit einem Punkt an ihrem Maximum. Die gestrichelte Kurve für Rigel bei #6 K "
        "hat ihr Maximum bei #7 Nanometer im Ultravioletten und fällt auf ihrer kurzwelligen "
        "Seite steil ab. Die durchgezogene Kurve für die Sonne bei #8 K hat ihr Maximum bei #9 "
        "Nanometer, innerhalb des sichtbaren Bands, das sie breit überspannt. Die "
        "strichpunktierte Kurve für Beteigeuze bei #10 K hat ihr Maximum bei #11 Nanometer im "
        "nahen Infrarot und ist die breiteste der drei."),
    "s132-fig3-alt": (
        "Spektrum der kosmischen Hintergrundstrahlung: #0 Messpunkte liegen auf der Planck-Kurve "
        "für #1 K, deren Maximum nahe #2 pro Zentimeter liegt."),
    "s132-fig3-long": (
        "Die untere Achse zeigt die Wellenzahl von #0 bis #1 pro Zentimeter, die obere Achse "
        "dieselbe Skala als Frequenz, von #2 bis etwa #3 Gigahertz. Die senkrechte Achse zeigt die "
        "Intensität pro Frequenzeinheit relativ zum Maximum der berechneten Kurve, von #4 bis #5. "
        "Die durchgezogene Linie ist das Plancksche Gesetz pro Frequenzeinheit bei #6 K; sie steigt "
        "von etwa #7 bei #8 pro Zentimeter zu ihrem Maximum von #9 bei #10 pro Zentimeter (#11 "
        "Gigahertz) an und fällt bis #13 pro Zentimeter auf etwa #12. Die #14 offenen Kreise sind "
        "die FIRAS-Messungen von #15 bis #16 pro Zentimeter; jeder liegt auf der Linie. In der "
        "Nähe des Maximums weichen sie höchstens um etwa #17 × 10⁻⁴ des Maximums von ihr ab, und "
        "die größte Abweichung, bei #18 pro Zentimeter, beträgt #19 × 10⁻³."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
