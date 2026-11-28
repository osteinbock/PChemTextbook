"""Spanish strings for Section 2.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch02/ch02_03.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch02_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch02_03_cp_gases.pdf, ch02_03_cp_gases.svg
    "carbon dioxide": "dióxido de carbono",
    "nitrogen": "nitrógeno",
    "argon": "argón",
    # ch02_03_cp_gases.pdf, ch02_03_cp_gases.svg, ch02_03_u_h.pdf, ch02_03_u_h.svg
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    # ch02_03_cp_gases.pdf, ch02_03_cp_gases.svg
    "Molar heat capacity,\n$C_{p,\\mathrm{m}}$/(J K$^{-1}$ mol$^{-1}$)":
        "Capacidad calorífica molar,\n$C_{p,\\mathrm{m}}$/(J K$^{-1}$ mol$^{-1}$)",
    # ch02_03_u_h.pdf, ch02_03_u_h.svg
    "$H_\\mathrm{m}$, slope $\\frac{5}{2}R$": "$H_\\mathrm{m}$,\npendiente $\\frac{5}{2}R$",
    "$U_\\mathrm{m}$, slope $\\frac{3}{2}R$": "$U_\\mathrm{m}$, pendiente $\\frac{3}{2}R$",
    "Molar energy/(kJ mol$^{-1}$)": "Energía molar/(kJ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$\\frac{5}{2}R$", "$\\frac{7}{2}R$", "200 K", "4.16 kJ mol$^{-1}$", "2.49 kJ mol$^{-1}$"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch02_03_cp_gases.csv, ch02_03_u_h.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    # ch02_03_cp_gases.csv
    "Argon, Cp,m/(J K-1 mol-1)": "Argón, Cp,m/(J K-1 mol-1)",
    "Nitrogen, Cp,m/(J K-1 mol-1)": "Nitrógeno, Cp,m/(J K-1 mol-1)",
    "Carbon dioxide, Cp,m/(J K-1 mol-1)": "Dióxido de carbono, Cp,m/(J K-1 mol-1)",
    # ch02_03_u_h.csv
    "Internal energy above T = #0/(kJ mol-1)": "Energía interna medida desde T = #0/(kJ mol-1)",
    "Enthalpy above T = #0/(kJ mol-1)": "Entalpía medida desde T = #0/(kJ mol-1)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s23-p1-mid-dir (5 characters)
    # above
    "s23-p1-mid-dir": "por encima de",
    # s23-fig-cp-alt (132 characters)
    # numbers: #0=46
    # Graph of molar heat capacity against temperature: argon stays flat, nitrogen rises
    # slightly, and carbon dioxide rises by #0 percent.
    "s23-fig-cp-alt": (
        "Capacidad calorífica molar en función de T: constante en el argón, sube algo en el "
        "nitrógeno y un #0 por ciento en el dióxido de carbono."),
    # s23-fig-cp-long (539 characters)
    # numbers: #0=300, #1=1000, #2=15, #3=60, #4=20.79, #5=29.10, #6=29.12, #7=32.69, #8=1000,
    # #9=37.22, #10=54.30, #11=1000
    # The horizontal axis shows temperature from #0 to #1 K, the vertical axis the molar heat
    # capacity at constant pressure from #2 to #3 J per kelvin per mole. Two dotted horizontal
    # lines mark five halves of R, #4, and seven halves of R, #5. The dash-dot curve for argon
    # lies on the lower line at every temperature. The dashed curve for nitrogen starts on the
    # upper line, at #6, and rises slowly to #7 at #8 K. The solid curve for carbon dioxide
    # starts higher, at #9, and rises steeply, then more gently, to #10 at #11 K.
    "s23-fig-cp-long": (
        "El eje horizontal representa la temperatura, de #0 a #1 K, y el eje vertical, la "
        "capacidad calorífica molar a presión constante, de #2 a #3 J por kelvin y por mol. Dos "
        "líneas horizontales punteadas marcan cinco medios de R, #4, y siete medios de R, #5. La "
        "curva de trazo y punto del argón está sobre la línea inferior a cualquier temperatura. "
        "La curva discontinua del nitrógeno empieza sobre la línea superior, en #6, y sube "
        "despacio hasta #7, a #8 K. La curva continua del dióxido de carbono empieza más arriba, "
        "en #9, y sube primero de forma pronunciada y después más suavemente, hasta #10, a #11 K."),
    # s23-fig-uh-alt (136 characters)
    # Graph of molar internal energy and enthalpy of a monatomic ideal gas against temperature:
    # two straight lines, the enthalpy line steeper.
    "s23-fig-uh-alt": (
        "Energía interna y entalpía molares de un gas ideal monoatómico en función de la "
        "temperatura: dos rectas; la de la entalpía, más inclinada."),
    # s23-fig-uh-long (511 characters)
    # numbers: #0=0, #1=1000, #2=0, #3=22, #4=12.47, #5=1000, #6=20.79, #7=500, #8=700, #9=2.49,
    # #10=4.16, #11=200
    # The horizontal axis shows temperature from #0 to #1 K, the vertical axis molar energy from
    # #2 to #3 kJ per mole, measured from the internal energy at zero temperature. Both lines
    # start at the origin. The dashed line for the internal energy rises with slope three halves
    # of R and reaches #4 kJ per mole at #5 K. The solid line for the enthalpy rises with slope
    # five halves of R and reaches #6 kJ per mole. Slope triangles between #7 and #8 K show
    # rises of #9 and #10 kJ per mole over the same #11 K.
    "s23-fig-uh-long": (
        "El eje horizontal representa la temperatura, de #0 a #1 K, y el eje vertical, la "
        "energía molar, de #2 a #3 kJ por mol, medida desde la energía interna a temperatura "
        "cero. Ambas rectas parten del origen. La recta discontinua de la energía interna sube "
        "con pendiente tres medios de R y llega a #4 kJ por mol a #5 K. La recta continua de la "
        "entalpía sube con pendiente cinco medios de R y llega a #6 kJ por mol. Unos triángulos "
        "de pendiente entre #7 y #8 K muestran aumentos de #9 y #10 kJ por mol en los mismos "
        "#11 K."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

