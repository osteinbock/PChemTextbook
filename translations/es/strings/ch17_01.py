"""Spanish strings for Section 17.1: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch17/ch17_01.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch17_01
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch17_01_veff.pdf, ch17_01_veff.svg
    #   as received: "$l$ = 0 (Coulomb term)"
    "$l$ = #0 (Coulomb term)": "$l$ = #0 (término de Coulomb)",
    #   as received: "centrifugal term, $l$ = 1"
    "centrifugal term, $l$ = #0": "término centrífugo, $l$ = #0",
    "Distance from the nucleus, $r$/$a_0$": "Distancia al núcleo, $r$/$a_0$",
    "Effective potential, $V_\\mathrm{eff}$/eV": "Potencial efectivo, $V_\\mathrm{eff}$/eV",
    # ch17_01_levels.pdf, ch17_01_levels.svg
    "Lyman series\n(ultraviolet)": "Serie de Lyman\n(ultravioleta)",
    "Balmer series\n(visible and\nnear ultraviolet)": "Serie de Balmer\n(visible y\nultravioleta\ncercano)",
    "Energy, $E$/eV": "Energía, $E$/eV",
    "visible": "visible",
    "Lyman": "Lyman",
    "Balmer": "Balmer",
    "Wavelength in vacuum, $\\lambda$/nm": "Longitud de onda en el vacío, $\\lambda$/nm",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "$l$ = 1", "$l$ = 2", "$n$ = 1", "$n$ = 2", "$n$ = 3", "$n$ = 4", "$n$ = 5, 6, …", "$n$ =
#   ∞", "121.6 nm", "102.6 nm", "97.3 nm", "656.5 nm", "486.3 nm", "434.2 nm", "410.3 nm",
#   "(a)", "(b)"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch17_01_levels.csv
    "Line": "Línea",
    "Upper level n2": "Nivel superior n2",
    "Lower level n1": "Nivel inferior n1",
    "Upper energy/eV": "Energía del nivel superior/eV",
    "Lower energy/eV": "Energía del nivel inferior/eV",
    "Vacuum wavelength/nm": "Longitud de onda en el vacío/nm",
    # ch17_01_levels.csv (body)
    "Lyman alpha": "Lyman alfa",
    "Lyman beta": "Lyman beta",
    "Lyman gamma": "Lyman gamma",
    "Balmer alpha": "Balmer alfa",
    "Balmer beta": "Balmer beta",
    "Balmer gamma": "Balmer gamma",
    "Balmer delta": "Balmer delta",
    "Lyman limit": "Límite de Lyman",
    "Balmer limit": "Límite de Balmer",
    # ch17_01_veff.csv
    "Distance, r/a0": "Distancia, r/a0",
    "Effective potential, l = #0 (Coulomb term)/eV": "Potencial efectivo, l = #0 (término de Coulomb)/eV",
    "Effective potential, l = 1/eV": "Potencial efectivo, l = 1/eV",
    "Effective potential, l = 2/eV": "Potencial efectivo, l = 2/eV",
    "Centrifugal term, l = 1/eV": "Término centrífugo, l = 1/eV",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s171-f1-alt (146 characters)
    # numbers: #0=1, #1=2
    # Graph of the effective potential of hydrogen against distance: for l = #0 and #1 the
    # centrifugal term makes the well shallower and moves it outward.
    "s171-f1-alt": "Gráfica del potencial efectivo del hidrógeno en función de la distancia: para l = #0 y #1, el término centrífugo hace menos profundo el pozo y lo aleja.",
    # s171-f1-long (794 characters)
    # numbers: #0=0, #1=15, #2=−10, #3=6, #4=0, #5=2.7, #6=−27.2, #7=1, #8=1, #9=−6.80, #10=2,
    # #11=−2.27
    # The horizontal axis is the distance r from the nucleus in Bohr radii, #0 to #1, and the
    # vertical axis the effective potential in electronvolts, #2 to #3; a dotted line marks
    # zero. The solid curve for l = #4, the Coulomb term alone, enters the plot from below at
    # about #5 Bohr radii (at one Bohr radius it is #6 electronvolts, below the plotted range)
    # and rises toward zero far away. The dotted curve is the centrifugal term for l = #7,
    # positive and steep at small r. Their sum, the dashed curve for l = #8, crosses zero at one
    # Bohr radius and has its minimum, #9 electronvolts, at two Bohr radii. The dash-dot curve
    # for l = #10 crosses zero at three Bohr radii and has a shallower minimum, #11
    # electronvolts, at six Bohr radii. Far from the nucleus all three curves approach zero from
    # below.
    "s171-f1-long": "El eje horizontal representa la distancia r al núcleo en radios de Bohr, de #0 a #1, y el eje vertical, el potencial efectivo en electronvoltios, de #2 a #3; una línea punteada marca el cero. La curva continua para l = #4, que es solo el término de Coulomb, entra en la gráfica por abajo a unos #5 radios de Bohr (a un radio de Bohr, vale #6 electronvoltios, por debajo del intervalo representado) y sube hacia cero lejos del núcleo. La curva punteada es el término centrífugo para l = #7, positivo y muy empinado para valores pequeños de r. La suma de las dos, la curva discontinua para l = #8, pasa por cero a un radio de Bohr y tiene su mínimo, de #9 electronvoltios, a dos radios de Bohr. La curva de trazo y punto para l = #10 pasa por cero a tres radios de Bohr y tiene un mínimo menos profundo, de #11 electronvoltios, a seis radios de Bohr. Lejos del núcleo, las tres curvas se acercan a cero desde abajo.",
    # s171-f2-alt (149 characters)
    # numbers: #0=1, #1=2
    # Energy-level diagram of hydrogen: the levels crowd toward zero, so lines ending on n = #0
    # are ultraviolet and the first lines ending on n = #1 visible.
    "s171-f2-alt": "Niveles de energía del hidrógeno, apiñados hacia cero: las líneas que acaban en n = #0 son ultravioletas, y las primeras que acaban en n = #1, visibles.",
    # s171-f2-long (807 characters)
    # numbers: #0=−14.6, #1=0, #2=1, #3=−13.6, #4=2, #5=−3.40, #6=3, #7=−1.51, #8=4, #9=5,
    # #10=6, #11=1, #12=121.6, #13=102.6, #14=97.3, #15=2, #16=656.5, #17=486.3, #18=434.2,
    # #19=410.3, #20=50, #21=720, #22=380, #23=700, #24=91.2, #25=121.6, #26=656.5, #27=364.7
    # Panel (a) is a vertical energy axis in electronvolts from about #0 to #1, with the
    # computed levels as horizontal lines: n = #2 at #3, n = #4 at #5 and n = #6 at #7
    # electronvolts, then n = #8, #9 and #10 crowding toward the dotted line at zero, the
    # ionization limit. Three long arrows run down to n = #11 (the Lyman series, labeled #12,
    # #13, #14 nanometers) and four short ones down to n = #15 (the Balmer series, labeled #16,
    # #17, #18, #19 nanometers). Panel (b) is a wavelength axis from #20 to #21 nanometers with
    # the visible range, #22 to #23 nanometers, shaded. Lyman lines cluster between #24 and #25
    # nanometers, in the ultraviolet. Balmer lines spread from #26 nanometers toward their limit
    # at #27 nanometers; the first seven lie in the visible and the rest in the near
    # ultraviolet.
    "s171-f2-long": "El panel (a) es un eje vertical de energía en electronvoltios, desde unos #0 hasta #1, con los niveles calculados como líneas horizontales: n = #2, en #3; n = #4, en #5, y n = #6, en #7 electronvoltios; después, n = #8, #9 y #10, que se apiñan hacia la línea punteada en cero, el límite de ionización. Tres flechas largas bajan hasta n = #11 (la serie de Lyman, rotuladas con #12, #13 y #14 nanómetros) y cuatro cortas bajan hasta n = #15 (la serie de Balmer, rotuladas con #16, #17, #18 y #19 nanómetros). El panel (b) es un eje de longitudes de onda de #20 a #21 nanómetros, con el intervalo visible, de #22 a #23 nanómetros, sombreado. Las líneas de Lyman se agrupan entre #24 y #25 nanómetros, en el ultravioleta. Las líneas de Balmer se extienden desde #26 nanómetros hacia su límite, en #27 nanómetros; las #w3 primeras quedan en el visible y el resto, en el ultravioleta cercano.",
    # s171-f2-nvis-w (5 characters)
    "s171-f2-nvis-w": "siete",  # auto from "seven": check the grammar in context
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

