"""German strings for Section 13.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch13/ch13_01.py; German filled by the Chapter 13 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch13_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch13_01_snaphist.pdf, ch13_01_snaphist.svg
    "buoy": "Boje",
    "wavelength $λ$ = #0 m": "Wellenlänge $λ$ = #0 m",
    "travels": "läuft",
    "Position, $x$/m": "Ort, $x$/m",
    "Height, $y$/m": "Höhe, $y$/m",
    "snapshot at $t$ = #0": "Momentaufnahme bei $t$ = #0",
    "period $T$ = #0 s": "Periodendauer $T$ = #0 s",
    "history at the buoy, $x$ = #0 m": "zeitlicher Verlauf an der Boje, $x$ = #0 m",
    # ch13_01_standing.pdf, ch13_01_standing.svg
    "Position along the string, $x$/m": "Ort entlang der Saite, $x$/m",
    # ch13_01_twosource.pdf, ch13_01_twosource.svg
    "two\nsources": "zwei\nQuellen",
    "Distance/cm": "Abstand/cm",
    "Height of the water, $y$/$A$ (trough to crest)": "Höhe des Wassers, $y$/$A$ (Wellental bis Wellenberg)",
    # ch13_01_spectrum.pdf, ch13_01_spectrum.svg
    "FM\nradio": "UKW-\nRundfunk",
    "cesium\nclock": "Caesium-\nUhr",
    "visible:\nsodium and\nHe–Ne lines": "sichtbar:\nNatrium- und\nHe-Ne-Linie",
    "X-rays": "Röntgen-\nstrahlung",
    "ultraviolet": "Ultraviolett",
    "infrared": "Infrarot",
    "microwave": "Mikro-\nwellen",
    "radio": "Radio-\nwellen",
    "Wavelength, $λ$": "Wellenlänge, $λ$",
    "Frequency/Hz": "Frequenz/Hz",
}

CSV = {
    # ch13_01_snaphist.csv
    "y/m at t = #0": "y/m bei t = #0",
    "y/m at the buoy (x = #0 m)": "y/m an der Boje (x = #0 m)",
    # ch13_01_spectrum.csv
    "Example": "Beispiel",
    "Region": "Bereich",
    "Wavelength, λ/m": "Wellenlänge, λ/m",
    "Frequency, ν/Hz": "Frequenz, ν/Hz",
    # ch13_01_spectrum.csv (body)
    "FM band, lower end": "UKW-Band, unteres Ende",
    "radio": "Radiowellen",
    "FM band, upper end": "UKW-Band, oberes Ende",
    "cesium clock": "Caesium-Uhr",
    "microwave": "Mikrowellen",
    "visible, red end": "sichtbar, rotes Ende",
    "visible": "sichtbar",
    "He–Ne laser line (in air)": "He-Ne-Laserlinie (in Luft)",
    "sodium D2 line (in air)": "Natrium-D2-Linie (in Luft)",
    "visible, violet end": "sichtbar, violettes Ende",
    "X-ray": "Röntgenstrahlung",
    # ch13_01_twosource.csv
    "Path difference, Δs/cm": "Gangunterschied, Δs/cm",
    "Δs in wavelengths": "Δs in Wellenlängen",
    "Interference": "Interferenz",
    "Direction far from the sources, degrees from the center line":
        "Richtung weit von den Quellen, Grad gegen die Mittellinie",
    # ch13_01_twosource.csv (body)
    "constructive": "konstruktiv",
    "destructive": "destruktiv",
}

VALUES = {
    "s131-fig1-alt": (
        "Zwei Diagramme einer Wasserwelle: Im Raum wiederholen sich ihre Wellenberge alle #0 m, "
        "an der Boje wiederholt sich ihre Höhe alle #1 s."),
    "s131-fig1-long": (
        "Teilbild a zeigt die Höhe der Wasseroberfläche, von #0 bis #1 Meter, gegen den Ort von "
        "#2 bis #3 Meter zum Zeitpunkt t = #4. Die durchgezogene Kurve ist ein Sinus der "
        "Amplitude #5 Meter mit Wellenbergen bei #6, #7 und #8 Meter; ein Doppelpfeil zwischen dem "
        "zweiten und dem dritten Wellenberg markiert die Wellenlänge, #9 Meter, und ein Pfeil "
        "zeigt, dass die Welle zu größerem x läuft. Eine gestrichelte senkrechte Linie markiert die "
        "Boje bei #10 Meter, wo die Oberfläche bei t = #11 in einem Wellental liegt, und ein Punkt "
        "markiert den Wellenberg bei #12 Meter. Teilbild b zeigt die Höhe an der Boje gegen die "
        "Zeit von #13 bis #14 Sekunden. Die gestrichelte Kurve beginnt im Wellental und erreicht "
        "bei #15 Sekunden einen Wellenberg, mit einem Punkt markiert, weil hier der Wellenberg "
        "aus Teilbild a ankommt, und die nächsten Wellenberge bei #16 und #17 Sekunden; ein "
        "Doppelpfeil zwischen den Wellenbergen bei #18 und #19 Sekunden markiert die "
        "Periodendauer, #20 Sekunden."),
    "s131-fig2-alt": (
        "Drei stehende Wellen auf einer #0 m langen Saite, mit einer, zwei und drei halben "
        "Wellenlängen zwischen den festen Enden; Punkte an den Knoten."),
    "s131-fig2-long": (
        "Die waagerechte Achse zeigt den Ort entlang einer an beiden Enden eingespannten Saite, "
        "von #0 bis #1 Meter. Drei übereinanderliegende Zeilen zeigen die ersten drei stehenden "
        "Wellen, jede in ihren beiden äußersten Lagen gezeichnet, eine durchgezogen und eine "
        "gestrichelt, die zueinander spiegelbildlich zur Ruhelage der Saite liegen. Die obere "
        "Zeile, n = #2, ist ein einzelner Bogen mit der Wellenlänge #3 Meter und Knoten nur an "
        "den beiden Enden. Die mittlere Zeile, n = #4, hat zwei Bögen entgegengesetzten "
        "Vorzeichens, die Wellenlänge #5 Meter und einen dritten Knoten in der Mitte, bei #6 "
        "Meter. Die untere Zeile, n = #7, hat drei Bögen, die Wellenlänge #8 Meter und Knoten bei "
        "#9, #10, #11 und #12 Meter. Punkte markieren die Knoten, an denen sich die Saite nie "
        "bewegt."),
    "s131-fig-if-alt": (
        "Karte der summierten Wellen zweier Quellen im Gleichtakt: Linien starker Wellen fächern "
        "sich auf, wo Berg auf Berg trifft, dazwischen ruhiges Wasser."),
    "s131-fig-if-long": (
        "Eine quadratische Karte von #0 Zentimetern Seitenlänge zeigt die Höhe des Wassers in "
        "einem Augenblick, in Einheiten der Amplitude A einer Welle, von #1 (Wellental, blau) über "
        "#2 (weiß) bis #3 (Wellenberg, granatrot). Zwei Punkte links, #4 Zentimeter "
        "voneinander entfernt, markieren die Quellen, die im Gleichtakt Wellen der Wellenlänge "
        "#5 Zentimeter aussenden. Von den Quellen breitet sich nach rechts ein Fächer von Linien "
        "aus, entlang derer starke Wellenberge und Wellentäler abwechseln. Sie sind mit dem "
        "Gangunterschied beschriftet: Δs = #6 auf der Mittellinie, Δs = λ etwa #7 Grad darüber "
        "und darunter und Δs = #8λ etwa #9 Grad darüber und darunter. Zwischen diesen Linien "
        "verlaufen weiße Streifen, in denen das Wasser ruhig bleibt, weil der Gangunterschied "
        "dort eine ungerade Zahl halber Wellenlängen beträgt und ein Wellenberg der einen Quelle "
        "auf ein Wellental der anderen trifft."),
    "s131-fig3-alt": (
        "Logarithmische Wellenlängenskala: UKW-Rundfunk, Mikrowelle der Caesium-Uhr, "
        "sichtbares Licht und Kupfer-Röntgenlinie überspannen mehr als 10¹⁰."),
    "s131-fig3-long": (
        "Die untere Achse zeigt die Wellenlänge auf logarithmischer Skala von 10⁻¹² bis 10¹ "
        "Meter, die obere Achse die zugehörige Frequenz, ν = c/λ, von etwa #0 × 10²⁰ Hertz links "
        "bis etwa #1 × 10⁷ Hertz rechts. Die Namen der Bereiche stehen der Reihe nach unten, von "
        "Röntgenstrahlung über Ultraviolett, Infrarot und Mikrowellen bis zu Radiowellen, ohne "
        "Grenzen. Vier Beispiele sind durch Stiele markiert, die über ihre Bereiche aufragen. "
        "Rechts markiert ein Paar von Stielen mit einem gemeinsamen Quadrat das UKW-Rundfunkband, "
        "#2 bis #3 Megahertz, Wellenlängen #4 bis #5 Meter. Eine Raute markiert die Mikrowelle der "
        "Caesium-Uhr, #6 Zentimeter und #7 Gigahertz. Ein schmales schattiertes Band markiert das "
        "sichtbare Licht, #8 bis #9 Nanometer, und ein Kreis darin markiert sowohl die "
        "Natriumlinie bei #10 Nanometer in Luft als auch die Helium-Neon-Laserlinie bei #11 "
        "Nanometer in Luft, die auf dieser Skala zu nahe beieinanderliegen, um sie zu trennen. "
        "Links markiert ein Dreieck die Kα₁-Röntgenlinie des Kupfers bei #12 Nanometer, "
        "#13 × 10¹⁸ Hertz."),
}

TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
