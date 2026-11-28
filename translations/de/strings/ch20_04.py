"""German strings for Section 20.4: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch20/ch20_04.py; German filled by the Chapter 20 translator, 2026-11-22.
Check: python -I translations/de/compute/run_de.py ch20_04
"""
from common import TODO  # noqa: F401

FIG = {
    # ch20_04_cost.pdf, ch20_04_cost.svg
    "HF, slope #0": "HF, Steigung #0",
    "B3LYP, slope #0": "B3LYP, Steigung #0",
    "MP2, slope #0": "MP2, Steigung #0",
    "CCSD(T), slope #0": "CCSD(T), Steigung #0",
    "Number of basis functions, $N$": "Zahl der Basisfunktionen, $N$",
    "Wall-clock time, $t$/s": "Laufzeit, $t$/s",
}

CSV = {
    # ch20_04_cost.csv
    "Basis set": "Basissatz",
    "Basis functions N": "Basisfunktionen N",
    "t/s MP2 (frozen core)": "t/s MP2 (Frozen Core)",
    # ch20_04_cost.csv (body): basis-set names stay as they are
    "cc-pVDZ": "cc-pVDZ",
    "aug-cc-pVDZ": "aug-cc-pVDZ",
    "cc-pVTZ": "cc-pVTZ",
    "aug-cc-pVTZ": "aug-cc-pVTZ",
}

VALUES = {
    "s204-nel": "zehn",
    "s204-ncoord": "dreißig",
    "s204-fig-alt": "Doppelt-logarithmisch, Rechenzeit gegen Basisgröße für Methanol: HF, B3LYP, MP2 "
                    "und CCSD(T) steigen, CCSD(T) zuletzt am höchsten und steilsten.",
    "s204-fig-long":
        "Beide Achsen sind logarithmisch. Die waagerechte Achse ist die Zahl der Basisfunktionen, "
        "von #0 bis #1, für sechs Basissätze von Methanol; die senkrechte Achse ist die gemessene "
        "Laufzeit einer Single-Point-Energie in Sekunden, von #2 bis #3 und darüber hinaus. "
        "Hartree-Fock (durchgezogene Linie, Kreise) steigt von #4 s auf #5 s, B3LYP (gestrichelt, "
        "Quadrate) von #6 s auf #7 s und MP2 (strichpunktiert, Dreiecke) von #8 s auf #9 s; diese "
        "drei Kurven liegen dicht beieinander. CCSD(T) (gepunktet, Rauten) steigt von #10 s auf "
        "#11 s und liegt bei der größten Basis etwa zehnmal so hoch wie die anderen. Die Kurven von "
        "Hartree-Fock, B3LYP und MP2 sind gekrümmt: Sie steigen über die vier kleinsten Basissätze "
        "sanft und am steilsten zwischen #12 und #13 Funktionen. Zwischen den beiden größten "
        "Basissätzen mit #14 und #15 Funktionen betragen die Steigungen #16 für Hartree-Fock, #17 "
        "für B3LYP, #18 für MP2 und #19 für CCSD(T).",
}

TIKZ = {
}
TIKZ_KEEP = []
