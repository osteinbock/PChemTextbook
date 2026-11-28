"""German strings for Section 3.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch03/ch03_02.py; filled by the Chapter 3 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch03_02
"""
from common import TODO  # noqa: F401

FIG = {
    "glucose, #0% O": "Glucose, #0 % O",
    "methanol, #0% O": "Methanol, #0 % O",
    "ethanol, #0% O": "Ethanol, #0 % O",
    "tristearin (a fat), #0% O": "Tristearin (ein Fett), #0 % O",
    "octane, #0% O": "Octan, #0 % O",
    "propane, #0% O": "Propan, #0 % O",
    "methane, #0% O": "Methan, #0 % O",
    "hydrogen, #0% O": "Wasserstoff, #0 % O",
    "Energy released per gram, (−Δ$_\\mathrm{c}$$H$°/$M$)/(kJ g$^{-1}$)":
        "Energie pro Gramm, (−Δ$_\\mathrm{c}$$H$°/$M$)/(kJ g$^{-1}$)",
}

CSV = {
    "Fuel or food": "Brennstoff oder Nahrungsmittel",
    "Oxygen mass fraction/percent": "Massenanteil Sauerstoff/Prozent",
    "Standard enthalpy of combustion/(kJ mol-1)": "Standardverbrennungsenthalpie/(kJ mol-1)",
    "Molar mass/(g mol-1)": "Molare Masse/(g mol-1)",
    "Energy released per gram/(kJ g-1)": "Freigesetzte Energie pro Gramm/(kJ g-1)",
    "propane": "Propan",
    "octane": "Octan",
    "tristearin (a fat)": "Tristearin (ein Fett)",
    "glucose": "Glucose",
}

VALUES = {
    "s32-fig-diag-alt": (
        "Enthalpiediagramm: Die direkte Verbrennung von Methan und der Weg über die Elemente "
        "ergeben dieselbe Enthalpieänderung."),
    "s32-fig-diag-long": (
        "Schema, die Niveaus maßstabsgetreu auf einer senkrechten Enthalpieachse. Das oberste Niveau, "
        "bei null, enthält die Elemente in ihren Referenzzuständen: Graphit, zwei Mol Wasserstoff und "
        "zwei Mol Sauerstoff. Links, #0 kJ darunter, liegt das Niveau von gasförmigem Methan mit zwei "
        "Mol Sauerstoff. Rechts, #1 kJ unter den Elementen, liegt das Niveau von gasförmigem "
        "Kohlenstoffdioxid mit zwei Mol flüssigem Wasser. Ein kurzer gestrichelter Pfeil führt vom "
        "Methanniveau hinauf zu den Elementen, beschriftet mit plus #2 kJ pro Mol. Ein gestrichelter "
        "Pfeil führt von den Elementen hinab zu den Produkten, beschriftet mit der Bildungsenthalpie "
        "von Kohlenstoffdioxid plus dem Doppelten der von flüssigem Wasser, minus #3 kJ pro Mol. Ein "
        "durchgezogener Pfeil führt vom Methanniveau direkt hinab zu den Produkten, beschriftet mit "
        "der Verbrennungsenthalpie, minus #4 kJ pro Mol."),
    "s32-fig-fuels-alt": (
        "Balkendiagramm der beim Verbrennen pro Gramm freigesetzten Energie: Wasserstoff liegt weit "
        "vorn, sauerstoffreichere Brennstoffe setzen weniger frei."),
    "s32-fig-fuels-long": (
        "Waagerechte Balken, einer pro Stoff, auf einer Achse der pro Gramm freigesetzten Energie von "
        "#0 bis #1 kJ pro Gramm, vom größten Wert oben zum kleinsten unten sortiert. Jede "
        "Beschriftung gibt den Massenanteil des Sauerstoffs im Stoff an. Wasserstoff, #2 Prozent "
        "Sauerstoff, #3. Methan, #4 Prozent Sauerstoff, #5. Propan, #6 Prozent Sauerstoff, #7. Octan, "
        "#8 Prozent Sauerstoff, #9. Tristearin (ein Fett), #10 Prozent Sauerstoff, #11. Ethanol, #12 "
        "Prozent Sauerstoff, #13. Methanol, #14 Prozent Sauerstoff, #15. Glucose, #16 Prozent "
        "Sauerstoff, #17. Die vier Stoffe ohne Sauerstoff setzen pro Gramm am meisten frei, und unter "
        "den übrigen sinkt die Energie pro Gramm, je größer der Sauerstoffanteil ist."),
}

TIKZ = {
    "ch03_02_route": [
        ("{C(graphite) + 2\\,H$_2$(g) + 2\\,O$_2$(g)}", "{C(Graphit) + 2\\,H$_2$(g) + 2\\,O$_2$(g)}"),
        ("{$+\\frmHreac$ kJ mol$^{-1}$}", "{$+\\DEfrmHreac$ kJ mol$^{-1}$}"),
        ("{$\\Delta_\\mathrm{f}H\\std(\\mathrm{CO_2,g})$\\\\$+\\,2\\Delta_\\mathrm{f}H\\std(\\mathrm{H_2O,l})$\\\\\n     $=-\\frmHprod$ kJ mol$^{-1}$}",
         "{$\\Delta_\\mathrm{f}H\\std(\\mathrm{CO_2,g})$\\\\$+\\,2\\Delta_\\mathrm{f}H\\std(\\mathrm{H_2O,l})$\\\\\n     $=-\\DEfrmHprod$ kJ mol$^{-1}$}"),
        ("{$\\Delta_\\mathrm{c}H\\std$\\\\$=-\\frmHc$ kJ mol$^{-1}$}", "{$\\Delta_\\mathrm{c}H\\std$\\\\$=-\\DEfrmHc$ kJ mol$^{-1}$}"),
    ],
}
TIKZ_KEEP = []

# Other files the script writes (not translated): figures\src\ch03_02_values.tex
