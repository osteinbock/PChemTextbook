"""German strings for Section 13.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch13/ch13_04.py; German filled by the Chapter 13 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch13_04
"""
from common import TODO  # noqa: F401

FIG = {
    # ch13_04_buildup.pdf, ch13_04_buildup.svg
    "(a) #0 electrons": "(a) #0 Elektronen",
    "(b) #0 electrons": "(b) #0 Elektronen",
    "(c) #0 electrons": "(c) #0 Elektronen",
    "(d) #0 electrons": "(d) #0 Elektronen",
    # ch13_04_buildup.pdf, ch13_04_buildup.svg, ch13_04_slits.pdf, ch13_04_slits.svg
    "Angle from the straight-through direction, $\\theta$/µrad": "Winkel gegen die Geradeausrichtung, $\\theta$/µrad",
    # ch13_04_slits.pdf, ch13_04_slits.svg
    "Electrons per #0 µrad": "Elektronen pro #0 µrad",
    "both slits open": "beide Spalten offen",
    "one slit closed": "ein Spalt verschlossen",
}

CSV = {
    # ch13_04_buildup.csv, ch13_04_slits.csv
    "θ/µrad (bin center, #0 µrad bins)": "θ/µrad (Klassenmitte, Klassenbreite #0 µrad)",
    # ch13_04_buildup.csv
    "electrons arrived, first #0": "eingetroffene Elektronen, die ersten #0",
    # ch13_04_slits.csv
    "electrons, both slits open (computed run)": "Elektronen, beide Spalten offen (berechneter Durchlauf)",
    "expected electrons, one slit closed, same running time":
        "erwartete Elektronen, ein Spalt verschlossen, gleiche Laufzeit",
}

VALUES = {
    "s134-ds-rate-w": "ein",
    "s134-ds-hours-w": "zwei",
    "s134-f0-alt": (
        "Skizze einer Welle, die senkrecht auf zwei Atomreihen im Abstand d trifft; Strahlen treten "
        "unter θ aus, der linke legt Δs = d sin θ mehr zurück."),
    "s134-f0-long": (
        "Zwei Punkte auf einer waagerechten Kristalloberfläche im Abstand d stehen für zwei "
        "benachbarte Atomreihen. Von oben bringen zwei parallele senkrechte Pfeile die einfallende "
        "Welle genau senkrecht auf die Punkte; die Beschriftung sagt, dass sie beide Reihen im "
        "Gleichtakt erreicht. Von jedem Punkt geht ein paralleler Pfeil nach rechts oben ab, zu "
        "einem fernen Detektor, unter dem Winkel θ gegen die Senkrechte; ein Bogen am rechten "
        "Punkt markiert θ. Eine gepunktete Linie führt vom rechten Punkt zum linken Pfeil und "
        "trifft ihn im rechten Winkel; sie schließt ein schattiertes rechtwinkliges Dreieck, dessen "
        "Hypotenuse der Abstand d ist und dessen Winkel am rechten Punkt wieder θ ist. Der Teil des "
        "linken Pfeils innerhalb des Dreiecks, dick gezeichnet und mit Δs = d sin θ beschriftet, "
        "ist der zusätzliche Weg des linken Strahls. Jenseits der gepunkteten Linie sind beide "
        "Pfeile gleich lang und enden auf einer Linie, die senkrecht auf ihnen steht."),
    "s134-fb-alt": (
        "Skizze einer Welle, die an zwei Atomebenen im Abstand d unter θB reflektiert wird; der "
        "untere Strahl legt 2d sin θB mehr zurück."),
    "s134-fb-long": (
        "Drei waagerechte Reihen gleichmäßig verteilter Punkte stehen für parallele Atomebenen im "
        "Abstand d, den rechts ein senkrechter Doppelpfeil markiert. Von links oben verlaufen zwei "
        "parallele Pfeile, mit „einfallende Welle“ beschriftet, schräg nach rechts unten und treffen "
        "ein Atom der oberen Ebene und das Atom direkt darunter in der zweiten Ebene. Von diesen "
        "beiden Atomen gehen zwei parallele Pfeile, mit „gebeugte Welle“ beschriftet, nach rechts "
        "oben ab. Bögen am oberen Atom markieren den Winkel θB zwischen dem einfallenden Pfeil und "
        "der Ebene und denselben Winkel θB zwischen der Ebene und dem gebeugten Pfeil. Ein "
        "gestrichelter Pfeil setzt den unteren einfallenden Pfeil jenseits der zweiten Ebene fort "
        "und ist mit „direkter Strahl“ beschriftet; ein Bogen mit zwei Spitzen zwischen ihm und dem "
        "unteren gebeugten Pfeil ist mit #0θB beschriftet. Gepunktete Linien führen vom oberen "
        "Atom zum unteren einfallenden und zum unteren gebeugten Pfeil und treffen jeden im "
        "rechten Winkel, und eine dritte gepunktete Linie verbindet die beiden Atome. Sie schließen "
        "zwei schattierte rechtwinklige Dreiecke, deren Hypotenuse der Abstand d ist; im linken "
        "Dreieck ist der Winkel θB am oberen Atom noch einmal markiert. Die Teile der unteren "
        "Pfeile innerhalb der Dreiecke, kurz vor und kurz nach der zweiten Ebene, sind dick "
        "gezeichnet und jeweils mit d sin θB beschriftet; zusammen sind sie der zusätzliche Weg "
        "des unteren Strahls."),
    "s134-f1-alt": (
        "Vier Felder mit Punkten für #0, #1, #2 und #3 Elektronen: Erst verstreut, sammeln sich "
        "die Punkte zu äquidistanten hellen Streifen."),
    "s134-f1-long": (
        "Vier übereinanderliegende waagerechte Felder haben eine gemeinsame waagerechte Achse, "
        "den Winkel gegen die Geradeausrichtung, von #0 bis #1 Mikroradiant. Jeder Punkt ist ein "
        "berechnetes Eintreffen, zufällig aus dem idealen Doppelspaltmuster gezogen; seine "
        "senkrechte Lage im Feld ist zufällig. Feld (a) enthält #2 Punkte, ohne erkennbare "
        "Ordnung verstreut. Feld (b) mit #3 Punkten zeigt mehr Punkte nahe der Mitte, aber noch "
        "keine deutlichen Interferenzstreifen. Feld (c) mit #4 Punkten zeigt senkrechte Bänder "
        "von Punkten, getrennt durch fast leere Lücken. Feld (d) mit #5 Punkten zeigt scharfe "
        "helle Bänder im Abstand von nahezu #6 Mikroradiant, am hellsten in der Mitte und nach "
        "außen bis etwa ±#7 Mikroradiant schwächer werdend, mit dunklen Lücken dazwischen, in "
        "denen fast kein Elektron ankommt."),
    "s134-f2-alt": (
        "Zahl der Elektronen gegen den Winkel: Mit beiden Spalten offen steigt und fällt sie in "
        "Streifen; mit einem Spalt bleibt ein breiter Buckel."),
    "s134-f2-long": (
        "Die waagerechte Achse zeigt den Winkel gegen die Geradeausrichtung von #0 bis #1 "
        "Mikroradiant, die senkrechte Achse die Zahl der Elektronen in jeder Klasse von #2 "
        "Mikroradiant Breite. Die durchgezogene Kurve zählt die #3 berechneten Ereignisse mit "
        "beiden offenen Spalten; sie steigt und fällt in scharfen Streifen im Abstand von nahezu "
        "#4 Mikroradiant, erreicht nahe der Mitte ein Maximum von #5 Elektronen und fällt zwischen "
        "den Streifen fast auf null, auf #6 in der leersten Klasse zwischen dem mittleren und dem "
        "ersten seitlichen Streifen. Die gestrichelte Kurve gibt die erwarteten Zahlen mit einem "
        "verschlossenen Spalt für dieselbe Laufzeit an, insgesamt etwa #7 Elektronen: ein "
        "einziger glatter Buckel mit einem Maximum von #8 Elektronen pro Klasse nahe der Mitte, "
        "der bei etwa ±#9 Mikroradiant fast auf null fällt, ohne Streifen. An dem dunklen "
        "Streifen, an dem die durchgezogene Kurve #10 Elektronen hat, hat die gestrichelte "
        "Kurve #11."),
}

TIKZ = {
    "ch13_04_bragg": [
        ("{incident wave}", "{einfallende Welle}"),
        ("{diffracted wave}", "{gebeugte Welle}"),
        ("{direct beam}", "{direkter Strahl}"),
    ],
    "ch13_04_paths": [
        ("at (\\d+1.9,-0.16) {crystal face}", "at (\\d+2.35,-0.16) {Kristalloberfläche}"),
        ("{incoming wave, in step\\\\at both rows}", "{einfallende Welle, im Gleichtakt\\\\an beiden Reihen}"),
        ("{to a distant\\\\detector}", "{zu einem fernen\\\\Detektor}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
