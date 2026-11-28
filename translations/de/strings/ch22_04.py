"""German strings for Section 22.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch22/ch22_04.py; filled by the Chapter 22 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch22_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (German, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_04_hcl.pdf, ch22_04_hcl.svg, ch22_04_raman.pdf, ch22_04_raman.svg
    "Relative height": "Relative Höhe",
    # ch22_04_hcl.pdf, ch22_04_hcl.svg
    # "Wavenumber, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$": "Wellenzahl, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",  (common.py)
    "P branch": "P-Zweig",
    "R branch": "R-Zweig",
    "band origin": "Bandenursprung",
    "gap": ("Lücke", {"dy": 0.17}),   # B14 (book build): above the P(1) bar, still over the arrow
    # ch22_04_raman.pdf, ch22_04_raman.svg
    "laser line\n(cut off)": "Laserlinie\n(abgeschnitten)",
    "Raman shift, $\\Delta\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$":
        "Raman-Verschiebung, $\\Delta\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$",
    "anti-Stokes": "Anti-Stokes",
    "Stokes": "Stokes",
}
# Figure texts without English words: kept, numbers in German form (2,5); add one to
# FIG to change it:
#   "(a)", "(b)", "P(2)", "P(1)", "R(0)", "R(1)", "H$^{35}$Cl", "H$^{37}$Cl", "6B̃", "4B̃"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, stil_de.md D2). Unicode, no mathtext. ----
CSV = {
    # ch22_04_hcl.csv
    # "Molecule": "Molekül",  (common.py)
    "Line": "Linie",
    # ch22_04_hcl.csv, ch22_04_raman.csv
    "Relative height": "Relative Höhe",
    # ch22_04_hcl.csv (body)
    "HCl with chlorine-37": "HCl mit Chlor-37",
    "HCl with chlorine-35": "HCl mit Chlor-35",
    # ch22_04_raman.csv
    "Side": "Seite",
    "Lower level J": "Unteres Niveau J",
    # ch22_04_raman.csv (body)
    "anti-Stokes": "Anti-Stokes",
    "Stokes": "Stokes",
}

# ---- alt texts (at most about 150 characters), long descriptions (full German sentences)
# and word values: key -> German template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # „mit drei Spinzuständen“, „Jeder Kern hat drei Zustände“
    "s224-ns-per-w": "drei",
    # „Von den neun Spinzuständen“
    "s224-ns-all-w": "neun",
    # „behalten sechs ... ihr Vorzeichen“
    "s224-ns-sym-w": "sechs",
    # „und drei wechseln es“
    "s224-ns-anti-w": "drei",
    # twice: „tragen das doppelte Gewicht“, „das doppelte Kernspingewicht“
    "s224-ns-ratio-w": "doppelte",
    # „über zehn Abstände von 4B hinweg“
    "s224-n2-jread-w": "zehn",
    # „Aus jedem der drei Paare“
    "s224-ns-pairs-w": "drei",
    # „Jedes Proton hat zwei Spinzustände“
    "s224-c3-h-per-w": "zwei",
    # „H2 hat also vier“
    "s224-c3-h-all-w": "vier",
    # „von denen drei ... behalten“, „mit den drei symmetrischen“
    "s224-c3-h-sym-w": "drei",
    # „und einer es wechselt“
    "s224-c3-h-anti-w": "einer",
    # s224-fig1-alt (144 characters)
    "s224-fig1-alt": (
        "Strichspektrum der Infrarotbande von HCl: zwei Linienkämme mit einer leeren Lücke am "
        "Bandenursprung, jede Linie verdoppelt durch die zwei Chlorisotope."),
    # s224-fig1-long (718 characters)
    # numbers: #0=2600, #1=3120, #2=2885.98, #3=3, #4=41.15, #5=1, #6=0, #7=2836, #8=2934, #9=2,
    # #10=1, #11=0, #12=1, #13=2
    "s224-fig1-long": (
        "Zwei Felder mit senkrechten Strichen gegen die Wellenzahl in reziproken Zentimetern, nach "
        "rechts zunehmend. Feld a reicht von #0 bis #1 und zeigt die ganze Bande: den P-Zweig unter "
        "dem Bandenursprung bei #2 und den R-Zweig darüber, jeder ein Kamm, dessen Striche bis zu "
        "einem Maximum bei J = #3 ansteigen und dann abfallen; am Ursprung liegt keine Linie, und "
        "eine Lücke von #4 trennt P(#5) von R(#6). Die R-Linien rücken nach außen hin zusammen, "
        "die P-Linien auseinander. Feld b vergrößert den Bereich von #7 bis #8 um P(#9), P(#10), "
        "R(#11) und R(#12). Jeder durchgezogene Strich von HCl mit Chlor-35 hat einen gestrichelten "
        "Partner von Chlor-37, mit einem offenen Kreis markiert, etwa #13 reziproke Zentimeter "
        "links davon und etwa ein Drittel so hoch. Aus den gemessenen Konstanten berechnet."),
    # s224-fig2-alt (136 characters)
    "s224-fig2-alt": (
        "Strichspektrum der Rotations-Raman-Linien von Stickstoff auf beiden Seiten der Laserlinie, "
        "äquidistant und abwechselnd stark und schwach."),
    # s224-fig2-long (733 characters)
    # numbers: #0=−125, #1=125, #2=11.94, #3=7.96, #4=6
    "s224-fig2-long": (
        "Senkrechte Striche gegen die Raman-Verschiebung, von #0 bis +#1 reziproke Zentimeter. Ein "
        "hoher, abgeschnittener Strich bei null markiert die Laserlinie. Auf jeder Seite beginnt "
        "ein Linienkamm #2 von der Laserlinie entfernt und setzt sich in gleichen Schritten von #3 "
        "fort: die Anti-Stokes-Linien links, bei negativer Verschiebung, und die Stokes-Linien "
        "rechts, bei positiver Verschiebung. Ihre Höhen steigen bis zu einem Maximum nahe J = #4 und "
        "fallen dann ab, und sie wechseln ab; nahe dem Maximum ist jede Linie aus einem geraden J "
        "etwa doppelt so hoch wie ihre Nachbarn aus ungeradem J. Jede Anti-Stokes-Linie ist "
        "niedriger als ihre Stokes-Partnerin, umso mehr, je weiter sie von der Laserlinie entfernt "
        "ist, bis auf etwa die Hälfte an den Rändern. Aus der gemessenen Rotationskonstante und dem "
        "Kernspin von Stickstoff-14 berechnet."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, German) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in strings/ch10_04.py). Look at the German PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct German in a TikZ label
