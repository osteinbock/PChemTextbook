"""German strings for Section 2.5: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/de/tools/figure_skeleton.py on 2026-11-22 from
book/compute/ch02/ch02_05.py; filled by the Chapter 2 translator (2026-11-22).
Check: python -I translations/de/compute/run_de.py ch02_05
"""
from common import TODO  # noqa: F401

FIG = {
}

CSV = {
}

VALUES = {
    # German sentence (2.5): „… um … K ab, fünf Mal so stark wie Stickstoff.“
    "s25-co2-n2-times": "fünf",
}

TIKZ = {
    "ch02_05_throttle": [
        ("{high pressure}", "{hoher Druck}"),
        ("{(a) before}", "{(a) vorher}"),
        ("{insulation}", "{Isolierung}"),
        ("inner sep=1.5pt] {piston}", "inner sep=1.5pt] {Kolben}", 2),
        ("{porous plug}", "{poröser Pfropfen}"),
        ("{low pressure}", "{niedriger Druck}"),
        ("{(b) after}", "{(b) nachher}"),
    ],
}
TIKZ_KEEP = []
