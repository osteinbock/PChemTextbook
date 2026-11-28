"""Spanish strings for Section 14.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-23 from
book/compute/ch14/ch14_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch14_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch14_01_plane.pdf, ch14_01_plane.svg
    "real part": "parte real",
    "imaginary part": "parte imaginaria",
    "unit circle": "círculo unitario",
    #   as received: "radius 1"
    "radius #0": "radio #0",
    "sin $\\theta$": "sen $\\theta$",
    # ch14_01_stationary.pdf, ch14_01_stationary.svg
    "Real part of Ψ": "Parte real de Ψ",
    "same at\nevery time": "igual en\ntodo instante",
    "Density, |Ψ|²": "Densidad, |Ψ|²",
    "Position, $x$/nm": "Posición, $x$/nm",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$|z|$", "$\\theta$", "e$^{\\mathrm{i}\\theta}$", "cos $\\theta$", "$z$ = $a$ + i$b$", "$z$*
#   = $a$ − i$b$", "$a$", "$b$", "−$b$", "$\\omega t$ = 0", "$\\omega t$ = π/4", "$\\omega t$ =
#   π/2", "$\\omega t$ = 3π/4", "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch14_01_stationary.csv
    "real part of Ψ at ωt = #0": "parte real de Ψ en ωt = #0",
    "real part of Ψ at ωt = π/#0": "parte real de Ψ en ωt = π/#0",
    "real part of Ψ at ωt = #0π/#1": "parte real de Ψ en ωt = #0π/#1",
    "|Ψ|² at every time": "|Ψ|² en todo instante",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s141-fig1-alt (133 characters)
    # Diagram of the complex plane: a point z = a + ib, its mirror image z* below the real axis,
    # and the unit circle on which exp(iθ) lies.
    "s141-fig1-alt":
        "Diagrama del plano complejo: un punto z = a + ib, su imagen especular z* bajo el eje real "
        "y el círculo unitario, sobre el que está exp(iθ).",
    # s141-fig1-long (640 characters)
    # numbers: #0=1.6, #1=1.6, #2=1.2, #3=1.6, #4=2.0, #5=0.64, #6=1, #7=0.80, #8=0.60, #9=2.0
    # A horizontal arrow is the real axis and a vertical arrow the imaginary axis; they cross at
    # the origin. A filled point marks z = #0 + 1.2i, the real part a = #1 read on the
    # horizontal axis and the imaginary part b = #2 on the vertical one. An open point marks its
    # complex conjugate z* = #3 − 1.2i, reflected in the real axis. A solid line from the origin
    # to z has the length |z| = #4, the modulus, and makes the angle θ = #5 radians with the
    # real axis. A dashed circle of radius #6 is the unit circle. Where the line to z crosses it
    # lies exp(iθ), whose projections on the two axes are cos θ = #7 and sin θ = #8, so z = #9
    # exp(iθ).
    # The English writes z = 1.6 + 1.2i; "1.2i" is not a placeholder, so the Spanish writes ib
    # (b = #2 is given in the same sentence) instead of typing the number by hand, as German does.
    "s141-fig1-long":
        "Una flecha horizontal es el eje real y una flecha vertical el eje imaginario; se cortan en "
        "el origen. Un punto relleno marca el número z cuya parte real, a = #1, se lee en el eje "
        "horizontal y cuya parte imaginaria, b = #2, se lee en el vertical, es decir, z = #0 + ib. "
        "Un punto vacío marca su complejo conjugado z* = #3 − ib, reflejado respecto del eje real. "
        "Una línea continua desde el origen hasta z tiene la longitud |z| = #4, el módulo, y forma "
        "con el eje real el ángulo θ = #5 radianes. Un círculo discontinuo de radio #6 es el "
        "círculo unitario. Donde la línea hacia z lo corta se encuentra exp(iθ), cuyas proyecciones "
        "sobre los dos ejes son cos θ = #7 y sen θ = #8, de modo que z = #9 exp(iθ).",
    # s141-fig2-alt (124 characters)
    # Two graphs of a standing wave as a stationary state: its real part shrinks and reverses in
    # time, while |Ψ|² keeps one shape.
    "s141-fig2-alt":
        "Dos gráficas de una onda estacionaria como estado estacionario: su parte real se encoge y "
        "se invierte con el tiempo; |Ψ|² conserva su forma.",
    # s141-fig2-long (672 characters)
    # numbers: #0=0, #1=2.5, #2=1.00, #3=1.23, #4=0, #5=1, #6=4, #7=0.71, #8=2, #9=3, #10=4,
    # #11=0.71, #12=1, #13=4.14
    # Both panels share a horizontal axis of position spanning two wavelengths of the standing
    # wave sin kx, from #0 to about #1 nanometers, for a free electron of #2 electronvolt
    # (wavelength #3 nanometers). Panel (a) shows the real part of Ψ, sin kx cos ωt, at four
    # times. At ωt = #4 (solid) it is a sine wave of height #5; at ωt = π/#6 (dashed) the same
    # shape of height #7; at ωt = π/#8 (dash-dot) it is zero everywhere; at ωt = #9π/#10
    # (dotted) it is inverted, with height #11. The nodes stay at the same places. Panel (b)
    # shows the density |Ψ|² = sin² kx, a single curve with humps of height #12 between the
    # nodes, the same at every time. One full turn takes #13 femtoseconds.
    "s141-fig2-long":
        "Ambos paneles comparten un eje horizontal de posición que abarca dos longitudes de onda de "
        "la onda estacionaria sen kx, de #0 a unos #1 nanómetros, para un electrón libre de #2 "
        "electronvoltios (longitud de onda: #3 nanómetros). El panel (a) muestra la parte real de "
        "Ψ, sen kx cos ωt, en cuatro instantes. En ωt = #4 (línea continua) es una onda sinusoidal "
        "de altura #5; en ωt = π/#6 (línea discontinua) tiene la misma forma, con altura #7; en "
        "ωt = π/#8 (línea de trazo y punto) es cero en todas partes; en ωt = #9π/#10 (línea "
        "punteada) está invertida, con altura #11. Los nodos permanecen en los mismos lugares. El "
        "panel (b) muestra la densidad |Ψ|² = sen² kx, una única curva con lóbulos de altura #12 "
        "entre los nodos, igual en todo instante. Una vuelta completa dura #13 femtosegundos.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

