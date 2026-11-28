"""Spanish strings for Section 20.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch20/ch20_04.py. Spanish filled by the Chapter 20 translator (es_tr20, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch20_04
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch20_04_cost.pdf, ch20_04_cost.svg
    #   as received: "HF, slope 3.4"
    "HF, slope #0": "HF, pendiente #0",
    #   as received: "B3LYP, slope 3.2"
    "B3LYP, slope #0": "B3LYP, pendiente #0",
    #   as received: "MP2, slope 3.5"
    "MP2, slope #0": "MP2, pendiente #0",
    #   as received: "CCSD(T), slope 4.6"
    "CCSD(T), slope #0": "CCSD(T), pendiente #0",
    "Number of basis functions, $N$": "Número de funciones de base, $N$",
    "Wall-clock time, $t$/s": "Tiempo real, $t$/s",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch20_04_cost.csv
    "Basis set": "Conjunto de base",
    "Basis functions N": "Funciones de base N",
    "t/s MP2 (frozen core)": "t/s MP2 (capa interna congelada)",
    # ch20_04_cost.csv (body)
    "cc-pVDZ": "cc-pVDZ",
    "aug-cc-pVDZ": "aug-cc-pVDZ",
    "cc-pVTZ": "cc-pVTZ",
    "aug-cc-pVTZ": "aug-cc-pVTZ",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s204-nel (3 characters)
    "s204-nel": "diez",  # auto from "ten": check the grammar in context
    # s204-ncoord (6 characters)
    "s204-ncoord": "treinta",  # auto from "thirty": check the grammar in context
    # s204-fig-alt (148 characters)
    # Log–log graph of time against basis size for methanol: HF, B3LYP, MP2, and CCSD(T) rise as
    # lines, CCSD(T) highest and steepest at the largest bases.
    "s204-fig-alt": (
        "Gráfica log-log del tiempo frente al tamaño de la base para el metanol: HF, B3LYP, MP2 y "
        "CCSD(T) suben; CCSD(T), más alto y empinado en las bases mayores."),
    # s204-fig-long (844 characters)
    # numbers: #0=38, #1=184, #2=10, #3=10,000, #4=12, #5=1335, #6=27, #7=1402, #8=14, #9=1717,
    # #10=36, #11=16,073, #12=82, #13=116, #14=116, #15=184, #16=3.4, #17=3.2, #18=3.5, #19=4.6
    # Both axes are logarithmic. The horizontal axis is the number of basis functions, from #0
    # to #1, for six basis sets of methanol; the vertical axis is the measured wall-clock time
    # of one single-point energy in seconds, from #2 to #3 and beyond. Hartree–Fock (solid line,
    # circles) rises from #4 s to #5 s, B3LYP (dashed, squares) from #6 s to #7 s, and MP2
    # (dash-dot, triangles) from #8 s to #9 s; these three lines lie close together. CCSD(T)
    # (dotted, diamonds) rises from #10 s to #11 s, about ten times higher than the others at
    # the largest basis. The Hartree–Fock, B3LYP, and MP2 lines are bent: they rise gently
    # across the four smallest bases and most steeply between #12 and #13 functions. Between the
    # two largest bases, #14 and #15 functions, the slopes are #16 for Hartree–Fock, #17 for
    # B3LYP, #18 for MP2, and #19 for CCSD(T).
    "s204-fig-long": (
        "Ambos ejes son logarítmicos. El eje horizontal representa el número de funciones de "
        "base, de #0 a #1, para seis conjuntos de base del metanol; el eje vertical representa "
        "el tiempo real medido de un cálculo de la energía en un solo punto, en segundos, de #2 "
        "a #3 y más allá. Hartree-Fock (línea continua, círculos) sube de #4 s a #5 s; B3LYP "
        "(discontinua, cuadrados), de #6 s a #7 s, y MP2 (de trazo y punto, triángulos), de #8 s "
        "a #9 s; estas tres líneas están muy juntas. CCSD(T) (punteada, rombos) sube de #10 s a "
        "#11 s, con la base mayor unas diez veces el tiempo de los demás métodos. Las líneas de "
        "Hartree-Fock, B3LYP y MP2 son curvas: suben suavemente a lo largo de las cuatro bases "
        "más pequeñas y con más pendiente entre #12 y #13 funciones. Entre las dos bases "
        "mayores, de #14 y #15 funciones, las pendientes son #16 para Hartree-Fock, #17 para "
        "B3LYP, #18 para MP2 y #19 para CCSD(T)."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

