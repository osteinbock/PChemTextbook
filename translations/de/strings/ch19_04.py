"""German strings for Section 19.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch19/ch19_04.py; German by the Chapter 19 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch19_04
"""
from common import TODO  # noqa: F401

FIG = {
    # ch19_04_levels
    "σ*, antibonding": "σ*, antibindend",
    "#0π, F lone pairs": "#0π, freie Elektronen-\npaare des F",
    "σ, bonding": "σ, bindend",
    "#0% on F": "#0 % am F",
    # ch19_04_ionic
    "#0%, negative end on C": "#0 %, negatives Ende am C",
    "#0%": "#0 %",
    "Dipole moment, $\\mu$/D": "Dipolmoment, $\\mu$/D",
    "measured $\\mu$": "gemessenes $\\mu$",
    "ionic limit $eR$": "ionischer Grenzfall $eR$",
}

CSV = {
    "Bond length R/pm": "Bindungslänge R/pm",
    "Measured dipole moment/D": "Gemessenes Dipolmoment/D",
    "Ionic limit eR/D": "Ionischer Grenzfall eR/D",
    "Percent ionic character": "Prozentualer Ionencharakter",
    "Level": "Niveau",
    "Energy E/eV": "Energie E/eV",
    "sigma*, antibonding": "sigma*, antibindend",
    "H 1s (minus chi_M of H)": "H 1s (minus chi_M von H)",
    "F 2p and 1pi lone pairs (minus chi_M of F)":
        "F 2p und freie Elektronenpaare 1pi (minus chi_M von F)",
    "sigma, bonding": "sigma, bindend",
}

VALUES = {
    "s194-lev-alt": (
        "Niveaudiagramm für HF: Das bindende Niveau liegt unter dem Niveau des Fluors, das "
        "antibindende über dem des Wasserstoffs."),
    "s194-lev-long": (
        "Energieniveaudiagramm mit der Energie in Elektronenvolt auf der senkrechten Achse, von #0 "
        "bis #1. Links das 1s-Niveau des Wasserstoffs bei #2 eV, rechts das 2p-Niveau des Fluors "
        "bei #3 eV. In der Mitte das bindende σ-Niveau bei #4 eV, unter beiden Atomniveaus, mit "
        "zwei Elektronen, zu #5 Prozent am Fluor; das antibindende σ*-Niveau bei #6 eV, über "
        "beiden; und ein gestricheltes #7π-Niveau auf der Höhe des Fluorniveaus für die beiden "
        "freien Elektronenpaare des Fluors, die am Wasserstoff keinen Partner finden. Gepunktete "
        "Linien verbinden jedes Molekülniveau mit den Atomniveaus, aus denen es stammt."),
    "s194-fig-alt": (
        "Balkendiagramm gemessener Dipolmomente gegen den ionischen Grenzfall eR für acht "
        "zweiatomige Moleküle, von #0 Prozent bei CO bis #1 Prozent bei LiF."),
    "s194-fig-long": (
        "Waagerechte Balken für acht zweiatomige Moleküle, von oben nach unten geordnet nach dem "
        "gemessenen Dipolmoment in Prozent des ionischen Grenzfalls. Die waagerechte Achse ist "
        "das Dipolmoment in Debye, von #0 bis #1. Für jedes Molekül zeigt ein breiter, gestrichelt "
        "umrandeter Balken den ionischen Grenzfall eR, den Dipol der Ladungen plus e und minus e "
        "bei der gemessenen Bindungslänge, und ein schmaler durchgezogener Balken darin das "
        "gemessene Dipolmoment, mit dem Prozentwert rechts daneben. Die drei Alkalihalogenide "
        "liegen nahe vier Fünfteln des Grenzfalls, LiF am höchsten mit #2 Prozent. Die "
        "Halogenwasserstoffe fallen von #3 Prozent bei HF auf #4 Prozent bei HI. CO liegt am "
        "tiefsten, bei #5 Prozent, mit seinem negativen Ende am Kohlenstoff. Die Datentabelle "
        "enthält alle Werte."),
}

TIKZ = {
}
TIKZ_KEEP = []
