"""Spanish strings for Section 20.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch20/ch20_02.py. Spanish filled by the Chapter 20 translator (es_tr20, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch20_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch20_02_det.pdf, ch20_02_det.svg
    "Reduced energy, $x$ = ($E$ − α)/β": "Energía reducida, $x$ = ($E$ − α)/β",
    "Determinant/β⁴": "Determinante/β⁴",
    "antibonding": "antienlazante",
    "bonding": "enlazante",
    # ch20_02_rings.pdf, ch20_02_rings.svg
    #   as received: "benzene\n6 π electrons"
    "benzene\n#0 π electrons": "benceno\n#0 electrones π",
    #   as received: "cyclobutadiene\n4 π electrons"
    "cyclobutadiene\n#0 π electrons": "ciclobutadieno\n#0 electrones π",
    "Energy, ($E$ − α)/|β|": "Energía, ($E$ − α)/|β|",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "α"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch20_02_det.csv
    "Determinant/β⁴ = x⁴ − 3x² + #0": "Determinante/β⁴ = x⁴ − 3x² + #0",
    # ch20_02_rings.csv
    "Molecule": "Molécula",
    "Number of orbitals": "Número de orbitales",
    "Electrons": "Electrones",
    # ch20_02_rings.csv (body)
    "benzene": "benceno",
    "cyclobutadiene": "ciclobutadieno",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s202-fig1-alt (135 characters)
    # Graph of butadiene's secular determinant against the reduced energy x: the curve crosses
    # zero four times, at the four orbital energies.
    "s202-fig1-alt": (
        "Gráfica del determinante secular del butadieno en función de la energía reducida x: "
        "pasa por cero cuatro veces, en las cuatro energías orbitales."),
    # s202-fig1-long (583 characters)
    # numbers: #0=−2.2, #1=2.2, #2=1, #3=−2.4, #4=4, #5=0, #6=1, #7=0, #8=−1.25, #9=1.22,
    # #10=−1.618, #11=−0.618, #12=0.618, #13=1.618, #14=1.618, #15=0.618
    # The horizontal axis shows the reduced energy x = (E − α)/β from #0 to #1; positive x is
    # bonding, because β is negative. The vertical axis shows the determinant divided by β⁴,
    # which equals x⁴ − 3x² + #2, from #3 to #4. A thin dotted line marks zero. The curve is
    # symmetric about x = #5: it equals #6 at x = #7, dips to #8 near x = ±#9, and rises steeply
    # beyond. Open circles mark its four zeros, at x = #10, #11, #12, and #13, the energies α ±
    # #14β and α ± #15β of butadiene's four π orbitals, each labeled below the axis. At each
    # zero the determinant changes sign.
    "s202-fig1-long": (
        "El eje horizontal representa la energía reducida x = (E − α)/β, de #0 a #1; un x "
        "positivo es enlazante, porque β es negativa. El eje vertical representa el "
        "determinante dividido por β⁴, que es igual a x⁴ − 3x² + #2, de #3 a #4. Una línea "
        "punteada fina marca el cero. La curva es simétrica respecto de x = #5: vale #6 cuando "
        "x = #7, baja hasta #8 cerca de x = ±#9 y sube bruscamente más allá. Los círculos "
        "vacíos marcan sus cuatro ceros, en x = #10, #11, #12 y #13, las energías α ± #14β y "
        "α ± #15β de los cuatro orbitales π del butadieno, cada una rotulada debajo del eje. "
        "En cada cero, el determinante cambia de signo."),
    # s202-fig2-alt (148 characters)
    # Hückel level diagrams: benzene's six π electrons fill three bonding orbitals, while
    # cyclobutadiene's last two go into a pair of nonbonding orbitals.
    "s202-fig2-alt": (
        "Niveles de Hückel: los seis electrones π del benceno llenan tres orbitales "
        "enlazantes; los dos últimos del ciclobutadieno van a un par no enlazante."),
    # s202-fig2-long (676 characters)
    # numbers: #0=−2.6, #1=2.6, #2=−2, #3=−1, #4=1, #5=2, #6=−2, #7=−1, #8=−2, #9=0, #10=2,
    # #11=−2, #12=0
    # The vertical axis shows orbital energy relative to α in units of |β|, from #0 to #1, with
    # bonding levels below the dotted line at α. Benzene, on the left, has one level at #2, a
    # degenerate pair at #3, a degenerate pair at +#4, and one level at +#5; its six electrons,
    # drawn as paired up and down arrows, fill the level at #6 and the pair at #7.
    # Cyclobutadiene, on the right, has one level at #8, a degenerate pair at #9, and one level
    # at +#10; two paired electrons fill the level at #11, and the other two go into the two
    # nonbonding orbitals at #12. They are drawn one in each orbital with parallel spins, as
    # Hund's rule would place them; the model itself does not fix their spins.
    "s202-fig2-long": (
        "El eje vertical representa la energía orbital respecto de α en unidades de |β|, de "
        "#0 a #1, con los niveles enlazantes por debajo de la línea punteada en α. El benceno, "
        "a la izquierda, tiene un nivel en #2, un par degenerado en #3, un par degenerado en "
        "+#4 y un nivel en +#5; sus seis electrones, dibujados como flechas apareadas hacia "
        "arriba y hacia abajo, llenan el nivel en #6 y el par en #7. El ciclobutadieno, a la "
        "derecha, tiene un nivel en #8, un par degenerado en #9 y un nivel en +#10; dos "
        "electrones apareados llenan el nivel en #11, y los otros dos van a los dos orbitales "
        "no enlazantes en #12. Se dibujan uno en cada orbital con espines paralelos, como los "
        "colocaría la regla de Hund; el propio modelo no fija sus espines."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

