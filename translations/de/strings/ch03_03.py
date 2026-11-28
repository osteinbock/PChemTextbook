"""German strings for Section 3.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch03/ch03_03.py; filled by the Chapter 3 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch03_03
"""
from common import TODO  # noqa: F401

FIG = {
    "$\\Delta_\\mathrm{unf}C_p$": "$\\Delta_\\mathrm{entf}C_p$",
    "shaded area\n= $\\Delta_\\mathrm{unf}H$": "schattierte Fläche\n= $\\Delta_\\mathrm{entf}H$",
    "native": "nativ",
    "unfolded": "entfaltet",
    "Excess heat capacity/(kJ K$^{-1}$ mol$^{-1}$)": "Exzesswärmekapazität/\n(kJ K$^{-1}$ mol$^{-1}$)",
}

CSV = {
    "Excess heat capacity/(kJ K-1 mol-1)": "Exzesswärmekapazität/(kJ K-1 mol-1)",
    "Baseline/(kJ K-1 mol-1)": "Basislinie/(kJ K-1 mol-1)",
    "Fraction unfolded": "Anteil entfaltet",
}

VALUES = {
    "s33-lys-nlabs": "sechs",  # „Als sechs Labore Lysozym … maßen“
    "s33-fig-dsc-alt": (
        "Exzesswärmekapazität von Lysozym gegen die Temperatur: ein hoher Peak nahe #0 K, danach "
        "liegt die Basislinie höher als davor."),
    "s33-fig-dsc-long": (
        "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte die "
        "Exzesswärmekapazität des Proteins von #2 bis #3 kJ pro Kelvin und Mol. Unterhalb des "
        "Übergangs liegt die durchgezogene Kurve auf der nativen Basislinie bei null. Sie steigt zu "
        "einem Peak bei #4 K an, etwa #5 kJ pro Kelvin und Mol über der nativen Basislinie, und fällt "
        "auf die Basislinie des entfalteten Proteins zurück, #6 kJ pro Kelvin und Mol über der "
        "nativen; ein Doppelpfeil markiert diese Stufe. Eine gestrichelte Kurve steigt im Gleichschritt "
        "mit dem Anteil des entfalteten Proteins von der nativen zur entfalteten Basislinie an. Über "
        "der gestrichelten Kurve ist der Peak #7 kJ pro Kelvin und Mol hoch und auf halber Höhe etwa "
        "#8 K breit. Die schattierte Fläche zwischen der durchgezogenen und der gestrichelten Kurve "
        "beträgt #9 kJ pro Mol, die Entfaltungsenthalpie."),
}

TIKZ = {
    "ch03_03_bomb": [
        ("{stirrer}", "{Rührer}"),
        ("{thermometer}", "{Thermometer}"),
        ("{ignition leads}", "{Zündleitungen}"),
        ("{insulating jacket}", "{Isoliermantel}"),
        ("{water bath}", "{Wasserbad}"),
        ("{screw cap}", "{Schraubdeckel}"),
        ("{steel bomb}", "{Stahlbombe}"),
        ("{oxygen under pressure}", "{Sauerstoff unter Druck}"),
        ("{ignition wire}", "{Zünddraht}"),
        ("{sample in crucible}", "{Probe im Tiegel}"),
    ],
}
TIKZ_KEEP = []
