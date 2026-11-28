"""German strings for Section 8.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch08/ch08_03.py; filled by the Chapter 8 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch08_03
"""
from common import TODO  # noqa: F401

FIG = {
    # ch08_03_fractions.pdf, ch08_03_fractions.svg
    "acetic acid": "Essigsäure",
    "acetate": "Acetat",
    "buffer range": "Pufferbereich",
    "Fraction of the acid in each form": "Anteil der Säure in jeder Form",
    # ch08_03_agcl.pdf, ch08_03_agcl.svg
    "with KNO$_3$ (inert ions)": "mit KNO$_3$ (inerte Ionen)",
    "with NaCl (common ion)": "mit NaCl (gleichioniger Zusatz)",
    "pure water": "reines Wasser",
    "Molality of added salt, $b$/(mmol kg$^{-1}$)": "Molalität des zugesetzten Salzes, $b$/(mmol kg$^{-1}$)",
    "Free Ag$^{+}$ molality, $b_{\\mathrm{Ag}^{+}}$/(mol kg$^{-1}$)":
        "Molalität des freien Ag$^{+}$,\n$b_{\\mathrm{Ag}^{+}}$/(mol kg$^{-1}$)",
}

CSV = {
    # ch08_03_agcl.csv
    "Molality of added salt/(mmol kg-1)": "Molalität des zugesetzten Salzes/(mmol kg-1)",
    "Free Ag+ with KNO3/(mol kg-1)": "freies Ag+ mit KNO3/(mol kg-1)",
    "Free Ag+ with NaCl/(mol kg-1)": "freies Ag+ mit NaCl/(mol kg-1)",
    # ch08_03_fractions.csv
    "Fraction as acetic acid": "Anteil als Essigsäure",
    "Fraction as acetate": "Anteil als Acetat",
}

VALUES = {
    "s83-f1-alt": "Diagramm gegen den pH-Wert: Die Anteile von Essigsäure und Acetat sind bei pH #0 gleich, "
                  "und jede pH-Einheit ändert ihr Verhältnis zehnfach.",
    "s83-f1-long": (
        "Zwei Kurven auf einer pH-Achse von #0 bis #1 und einer Achse des Anteils von #2 bis #3. Der "
        "Anteil als Essigsäure, eine durchgezogene Linie, beginnt bei niedrigem pH-Wert nahe #4 und fällt "
        "in einer S-förmigen Kurve; der Anteil als Acetat, eine gestrichelte Linie, steigt spiegelbildlich "
        "an. Die beiden kreuzen sich bei einem Anteil von jeweils einem Halb bei pH #5, dem pKa-Wert, den "
        "eine gepunktete senkrechte Linie markiert; eine gepunktete waagerechte Linie liegt bei einem Halb. Ein schattiertes Band von "
        "pH #6 bis #7 markiert den Pufferbereich; an seinen Rändern macht die Minderheitsform #8 Prozent "
        "aus. Bei pH #9 liegen nur #10 Prozent als Acetat vor, und bei pH #11 bleiben nur #12 Prozent "
        "Essigsäure."),
    "s83-f2-alt": "Diagramm der Molalität des freien Silberions über AgCl, logarithmische Achse: Kaliumnitrat "
                  "erhöht sie leicht, Natriumchlorid senkt sie etwa #0-fach.",
    "s83-f2-long": (
        "Zwei Kurven gegen die Molalität des zugesetzten Salzes, von #0 bis #1 Millimol pro Kilogramm, "
        "mit der Molalität des freien Silberions über festem Silberchlorid, ohne Chlorokomplexe, auf "
        "einer logarithmischen Achse von #2 hoch minus #3 bis #4 hoch minus #5 Mol pro Kilogramm. Beide "
        "beginnen beim Wert in reinem Wasser, #6 mal #7 hoch minus #8 Mol pro Kilogramm, den ein offener "
        "Kreis ohne zugesetztes Salz markiert. Mit Kaliumnitrat, einer durchgezogenen Linie, steigt die "
        "Molalität langsam und erreicht bei #12 Millimol pro Kilogramm den Wert #9 mal #10 hoch minus #11 "
        "Mol pro Kilogramm. Mit Natriumchlorid, einer gestrichelten Linie, fällt sie zunächst steil, auf "
        "#13 mal #14 hoch minus #15 bei #16 Millimol pro Kilogramm, und dann langsamer, auf #17 mal #18 "
        "hoch minus #19 bei #20 Millimol pro Kilogramm."),
}

TIKZ = {
}
TIKZ_KEEP = []
