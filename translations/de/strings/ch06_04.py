"""German strings for Section 6.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch06/ch06_04.py; German filled by the Chapter 6 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch06_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib) ----
FIG = {
    # ch06_04_nucleation
    "surface term": ("Oberflächenterm", {"dx": 0.09}),   # B8 (book build): off the y-axis
    "bulk term,\n$p/p$* = #0": "Volumenterm,\n$p/p$* = #0",
    "sum, $p/p$* = #0": "Summe, $p/p$* = #0",
    "critical radius": "kritischer\nKeimradius",
    "Radius of the drop, $r$/nm": "Radius des Tropfens, $r$/nm",
    "Gibbs energy of the drop, $\\Delta G/(k_\\mathrm{B}T)$":
        "Freie Enthalpie des Tropfens, $\\Delta G/(k_\\mathrm{B}T)$",
}

# ---- CSV cells with English words ----
CSV = {
    "Radius/nm": "Radius/nm",
    "Surface term/(kB T)": "Oberflächenterm/(kB T)",
    "Bulk term/(kB T), p/p* = #0": "Volumenterm/(kB T), p/p* = #0",
    "Sum/(kB T), p/p* = #0": "Summe/(kB T), p/p* = #0",
}

# ---- alt texts, long descriptions, word values ----
VALUES = {
    "s64-fig-alt": "Freie Enthalpie eines Wassertropfens gegen seinen Radius: Die "
                   "Summe aus steigendem Oberflächenterm und fallendem Volumenterm hat ein Maximum.",
    "s64-fig-long": (
        "Die waagerechte Achse zeigt den Radius des Tropfens von #0 bis #1 nm, die senkrechte die "
        "freie Enthalpie seiner Bildung aus dem Dampf, in Einheiten der thermischen Energie bei "
        "#2 K, von #3 bis #4. Der gestrichelte Oberflächenterm steigt mit dem Quadrat des Radius "
        "und verlässt das Diagramm oben bei etwa #5 nm. Der strichpunktierte Volumenterm für eine "
        "Übersättigung von #6 fällt mit der dritten Potenz des Radius und verlässt das Diagramm "
        "unten bei etwa #7 nm. Ihre Summe, die durchgezogene Kurve, steigt bis zu einem Maximum in Höhe des "
        "#8-Fachen der thermischen Energie bei einem Radius von #9 nm, geht bei #10 nm durch null "
        "und fällt dann steil ab. Die gepunktete Summe für eine Übersättigung von #11 hat ein "
        "niedrigeres Maximum, das #12-Fache der thermischen Energie, bei #13 nm. Punkte markieren "
        "die beiden Maxima."),
}

# ---- TikZ sources ----
TIKZ = {
    "ch06_04_capillary": [
        ("{glass tube}", "{Glasröhre}", 2),
        # widened: "{water}" and "{mercury}" are also color names in \definecolor
        ("at (0.06,0.2) {water}", "at (0.06,0.2) {Wasser}"),
        ("at (0.06,0.2) {mercury}", "at (0.06,0.2) {Quecksilber}"),
    ],
}
TIKZ_KEEP = []
