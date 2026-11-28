"""Spanish strings for Section 1.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch01/ch01_02.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch01_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch01_02_mb_speeds.pdf, ch01_02_mb_speeds.svg
    #   as received: "area 0.34"
    "area #0": "área #0",
    "Speed, $v$/(m s$^{-1}$)": "Velocidad, $v$/(m s$^{-1}$)",
    "Distribution, $f$/(10$^{-3}$ s m$^{-1}$)": "Distribución, $f$/(10$^{-3}$ s m$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "298 K", "1000 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch01_02_mb_speeds.csv
    "Speed/(m s−1)": "Velocidad/(m s−1)",
    "f at #0 K/(10−3 s m−1)": "f a #0 K/(10−3 s m−1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s12-fig-alt (140 characters)
    # numbers: #0=298, #1=1000, #2=1000, #3=0.010, #4=0.34
    # Graph of nitrogen speed distributions: heating from #0 to #1 K raises the fraction faster
    # than #2 meters per second from #3 to #4.
    "s12-fig-alt": (
        "Gráfica de las distribuciones de velocidades del nitrógeno: al pasar de #0 a #1 K, la fracción "
        "a más de #2 metros por segundo sube de #3 a #4."),
    # s12-fig-long (738 characters)
    # numbers: #0=0, #1=2000, #2=0, #3=2.2, #4=298, #5=1.97, #6=421, #7=2, #8=1100, #9=1000,
    # #10=1.08, #11=770, #12=2000, #13=0.023, #14=1000, #15=1000, #16=0.34, #17=298, #18=0.010,
    # #19=1000
    # The horizontal axis shows speed from #0 to #1 meters per second and the vertical axis the
    # distribution f from #2 to #3 thousandths of a second per meter. The solid curve for #4 K
    # rises from zero to a peak of #5 thousandths at #6 meters per second and falls below #7
    # percent of its peak by #8 meters per second. The dashed curve for #9 K is lower and
    # broader, with a peak of #10 thousandths at #11 meters per second; at #12 meters per second
    # it is still #13 thousandths. A dotted vertical line marks #14 meters per second. To its
    # right, the shaded area under the #15 K curve is #16 and the hatched area under the #17 K
    # curve is #18; each is the fraction of molecules faster than #19 meters per second at that
    # temperature.
    "s12-fig-long": (
        "El eje horizontal representa la velocidad, de #0 a #1 metros por segundo, y el eje "
        "vertical, la distribución f, de #2 a #3 milésimas de segundo por metro. La curva continua "
        "de #4 K sube desde cero hasta un máximo de #5 milésimas, a #6 metros por segundo, y cae por "
        "debajo del #7 por ciento de su máximo al llegar a #8 metros por segundo. La curva "
        "discontinua de #9 K es más baja y más ancha, con un máximo de #10 milésimas, a #11 metros "
        "por segundo; a #12 metros por segundo todavía vale #13 milésimas. Una línea vertical "
        "punteada marca #14 metros por segundo. A su derecha, el área sombreada bajo la curva de "
        "#15 K vale #16, y el área rayada bajo la curva de #17 K vale #18; cada una es la fracción "
        "de moléculas más rápidas que #19 metros por segundo a esa temperatura."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
    "ch01_02_cylinder": [
        ("{length $v_\\mathrm{rel}\\,\\Delta t$}", "{longitud $v_\\mathrm{rel}\\,\\Delta t$}"),
        ("{center outside:\\\\no collision}", "{centro fuera:\\\\sin colisión}"),
        ("{cross-section\\\\$\\sigma=\\pi d^{\\,2}$}", "{sección eficaz\\\\$\\sigma=\\pi d^{\\,2}$}"),
        ("{center inside:\\\\collision}", "{centro dentro:\\\\colisión}"),
    ],
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

