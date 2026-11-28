"""German strings for Section 20.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch20/ch20_01.py; German filled by the Chapter 20 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch20_01
"""
from common import TODO  # noqa: F401

FIG = {
    # ch20_01_levels.pdf, ch20_01_levels.svg
    "lone pair, out of plane": "freies Paar, senkrecht",
    "lone pair, in plane": "freies Paar, in der Ebene",
    "O–H bonding": "O–H-bindend",
    "mostly O 2s, bonding": "meist O 2s, bindend",
}

CSV = {
    # ch20_01_levels.csv
    "Orbital": "Orbital",
    "Character": "Charakter",
    "Vertical ionization energy/eV (measured)": "Vertikale Ionisierungsenergie/eV (gemessen)",
    # ch20_01_levels.csv (body)
    "O 2p lone pair, out of plane": "freies Elektronenpaar O 2p, senkrecht zur Ebene",
    "lone pair and weak O–H bond, in plane": "freies Elektronenpaar und schwache O–H-Bindung, in der Ebene",
    "O–H bonding, in plane": "O–H-bindend, in der Ebene",
    "mostly O 2s, bonding": "überwiegend O 2s, bindend",
}

VALUES = {
    "s201-fig-levels-alt": "Energieniveauschema des Wassers: vier gemessene Valenzniveaus mit je zwei "
                           "Elektronen, oben die beiden Niveaus der freien Elektronenpaare.",
    "s201-fig-levels-long":
        "Eine senkrechte Achse der Ionisierungsenergie reicht von #0 eV oben bis #1 eV unten, sodass "
        "die am schwächsten gebundenen Elektronen am höchsten erscheinen. Vier kurze waagerechte "
        "Linien markieren die gemessenen vertikalen Ionisierungsenergien der Valenzorbitale des "
        "Wassers, jede mit zwei entgegengesetzt gerichteten Pfeilen für ihre zwei Elektronen; jede "
        "Linie trägt links ihren Wert und rechts ihren Orbitalnamen und eine kurze Beschreibung. Von "
        "oben: 1b1 bei #2 eV, das freie Elektronenpaar aus dem 2p-Orbital des Sauerstoffs senkrecht "
        "zur Molekülebene; 3a1 bei #3 eV, ein freies Elektronenpaar mit etwas O–H-Bindung, in der "
        "Ebene; 1b2 bei #4 eV, das wichtigste O–H-bindende Orbital, in der Ebene; und 2a1 bei #5 eV, "
        "überwiegend 2s des Sauerstoffs und bindend. Ein Doppelpfeil neben der Achse, auf der Höhe der "
        "beiden oberen Niveaus, markiert ihren Unterschied von #6 eV.",
    "s201-fig-walsh-alt": "Schematisches Walsh-Diagramm eines Moleküls AH2: Schließt sich der Winkel "
                          "von #0 auf #1 Grad, fällt 3a1 steil, 1b2 steigt, 1b1 ändert sich wenig.",
    "s201-fig-walsh-long":
        "Schema mit qualitativen Energien in willkürlichen Einheiten. Die waagerechte Achse ist der "
        "H–A–H-Winkel in Grad, von #0 links bis #1, dem linearen Molekül, rechts; die senkrechte "
        "Achse ist die Orbitalenergie, nach oben steigend, ohne Zahlen. Vier Kurven tragen am "
        "gewinkelten Ende die Orbitalnamen des Wassers. Am linearen Ende treffen sich die beiden "
        "oberen Kurven 1b1 und 3a1 auf dem gemeinsamen Energieniveau der beiden nichtbindenden "
        "p-Orbitale des Atoms A. "
        "Zu kleineren Winkeln hin fällt 3a1 (durchgezogen) steil, 1b1 (strichpunktiert) fällt nur "
        "wenig und bleibt am höchsten, 1b2 (gestrichelt), das p-Orbital von A entlang der Achse, an "
        "beide Wasserstoffatome gebunden, steigt, und 2a1 (gepunktet), das tiefste, fällt leicht. "
        "Gestrichelte senkrechte Linien markieren die gemessenen Winkel von Wasser, #2 Grad, und "
        "Schwefelwasserstoff, #3 Grad; bei beiden behalten die Kurven von oben die Reihenfolge 1b1, "
        "3a1, 1b2, 2a1.",
}

TIKZ = {
    "ch20_01_walsh": [
        ("{(linear)}", "{(linear)}"),
        ("{H–A–H angle, $\\theta$/°}", "{H–A–H-Winkel, $\\theta$/°}"),
        ("{Orbital energy}", "{Orbitalenergie}"),
        ("{two A p,\\\\nonbonding}", "{zwei A p,\\\\nichtbindend}"),
        ("{A p along\\\\the axis + H}", "{A p entlang\\\\der Achse + H}"),
    ],
}
TIKZ_KEEP = ["linear"]
