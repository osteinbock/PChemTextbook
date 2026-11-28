"""German strings for Section 4.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch04/ch04_02.py; filled by the Chapter 4 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch04_02
"""
from common import TODO  # noqa: F401

FIG = {
    # ch04_02_trouton.pdf, ch04_02_trouton.svg
    "water": ("Wasser", {"dx": 7}),   # B3 (book build): a gap after "Ethanol"
    "ammonia": "Ammoniak",
    "no hydrogen\nbonds": "ohne Wasserstoff-\nbrücken",
    "carboxylic\nacids": "Carbon-\nsäuren",
    "mean of the circles": "Mittelwert der Kreise",
    "Normal boiling point, $T_\\mathrm{trs}$/K": "Normalsiedepunkt, $T_\\mathrm{trs}$/K",
    "Entropy of vaporization,\n$\\Delta_\\mathrm{vap}S$/(J K$^{-1}$ mol$^{-1}$)":
        "Verdampfungsentropie,\n$\\Delta_\\mathrm{vap}S$/(J K$^{-1}$ mol$^{-1}$)",
    # ch04_02_water.pdf, ch04_02_water.svg
    "ice": "Eis",
    "liquid": "Flüssigkeit",
    "vapor": "Dampf",
    "melting": "Schmelzen",
    "boiling": "Sieden",
    "Entropy gained from ice at #0 K,\n$\\Delta S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)":
        "Entropiegewinn ab Eis bei #0 K,\n$\\Delta S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)",
}

CSV = {
    # ch04_02_trouton.csv
    "Liquid": "Flüssigkeit",
    "Group": "Gruppe",
    "Normal boiling point/K": "Normalsiedepunkt/K",
    "Enthalpy of vaporization/(kJ mol-1)": "Verdampfungsenthalpie/(kJ mol-1)",
    "Entropy of vaporization/(J K-1 mol-1)": "Verdampfungsentropie/(J K-1 mol-1)",
    # ch04_02_trouton.csv (body)
    "helium": "Helium",
    "low-boiling, light": "tief siedend, leicht",
    "low-boiling": "tief siedend",
    "ammonia": "Ammoniak",
    "hydrogen-bonded": "mit Wasserstoffbrücken",
    "diethyl ether": "Diethylether",
    "no hydrogen bonds": "ohne Wasserstoffbrücken",
    "hexane": "Hexan",
    "tetrachloromethane": "Tetrachlormethan",
    "water": "Wasser",
    "formic acid": "Ameisensäure",
    "carboxylic acid": "Carbonsäure",
    "toluene": "Toluol",
    "acetic acid": "Essigsäure",
    # ch04_02_water.csv
    "Phase": "Phase",
    "Molar entropy relative to ice at #0 K/(J K-1 mol-1)":
        "Molare Entropie bezogen auf Eis bei #0 K/(J K-1 mol-1)",
    # ch04_02_water.csv (body)
    "ice": "Eis",
    "liquid": "flüssig",
    "vapor": "Dampf",
}

VALUES = {
    "s42-tr-n": "sechs",
    "s42-fig-tr-alt": "Verdampfungsentropie gegen Siedepunkt: Die meisten Flüssigkeiten liegen bei einem Wert, "
                      "solche mit Wasserstoffbrücken darüber, leichte und saure darunter.",
    "s42-fig-tr-long": "Die waagerechte Achse zeigt den Normalsiedepunkt von #0 bis #1 K, die senkrechte "
                       "Achse die Verdampfungsentropie von #2 bis #3 J pro Kelvin und Mol. Sechs Flüssigkeiten "
                       "ohne Wasserstoffbrücken (Benzol, Cyclohexan, Hexan, Toluol, Tetrachlormethan, "
                       "Diethylether), als Kreise eingetragen, sieden zwischen #4 und #5 K und liegen zwischen "
                       "#6 und #7 J pro Kelvin und Mol; eine gepunktete waagerechte Linie markiert ihren "
                       "Mittelwert, #8. Die Flüssigkeiten mit Wasserstoffbrücken, als Quadrate eingetragen, "
                       "liegen darüber: Wasser #9; Ethanol #10; Methanol #11 und Ammoniak #12. Essig- und "
                       "Ameisensäure, Dreiecke, liegen weit darunter, nahe #13. Die Flüssigkeiten, die bei "
                       "tiefer Temperatur sieden, Rauten, liegen ebenfalls darunter: Stickstoff #14; Argon "
                       "#15; Methan #16; Wasserstoff #17 und Helium #18.",
    "s42-fig-w-alt": "Entropie von Wasser gegen die Temperatur: sanfte Anstiege in jeder Phase, eine kleine "
                     "Stufe beim Schmelzen und eine große beim Sieden.",
    "s42-fig-w-long": "Die waagerechte Achse zeigt die Temperatur von #0 bis #1 K, die senkrechte Achse die "
                      "molare Entropie von Wasser bezogen auf Eis bei #2 K, von #3 bis #4 J pro Kelvin und "
                      "Mol. Die Kurve für Eis steigt sanft bis #5 am Schmelzpunkt, #6 K, wo eine senkrechte "
                      "Stufe von #7 sie auf #8 bringt. Die Kurve der Flüssigkeit steigt, leicht gekrümmt, bis "
                      "#9 am Normalsiedepunkt, #10 K. Dort bringt eine senkrechte Stufe von #11 sie auf #12, "
                      "und die Kurve des Dampfs steigt sanft bis #13 bei #14 K.",
}

TIKZ = {
}
TIKZ_KEEP = []
