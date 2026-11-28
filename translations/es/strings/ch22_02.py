"""Spanish strings for Section 22.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch22/ch22_02.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch22_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch22_02_co.pdf, ch22_02_co.svg
    #   as received: "Population relative to J = 0"
    "Population relative to J = #0": "Población respecto\nde J = #0",
    #   as received: "from J = 7"
    "from J = #0": "desde J = #0",
    "Relative line strength": "Intensidad relativa\nde la línea",
    "Frequency/GHz": "Frecuencia/GHz",
    "Wavenumber/cm$^{-1}$": "Número de onda/cm$^{-1}$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "J = 1 ← 0", "(a)", "298 K", "J = 13 ← 12", "(b)", "300 K"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch22_02_co.csv
    "Line (upper J ← lower J)": "Línea (J superior ← J inferior)",
    "Frequency, ν/GHz": "Frecuencia, ν/GHz",
    "Wavenumber, ν̃/cm⁻¹": "Número de onda, ν̃/cm⁻¹",
    "Population of the lower level at #0 K, N/N₀": "Población del nivel inferior a #0 K, N/N₀",
    "Relative line strength at #0 K": "Intensidad relativa de la línea a #0 K",
    "Frequency measured or catalog-calculated": "Frecuencia medida o calculada en el catálogo",
    # ch22_02_co.csv (body)
    "measured": "medida",
    "calculated": "calculada",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s222-ip-month (7 characters)
    "s222-ip-month": "octubre",  # auto from "October": check the grammar in context
    # s222-fig-alt (140 characters)
    # numbers: #0=7, #1=13, #2=12
    # Two stick spectra of carbon monoxide: evenly spaced lines whose populations peak near J =
    # #0 and whose catalog strengths peak at J = #1 ← #2.
    "s222-fig-alt":
        "Dos espectros de barras del monóxido de carbono: líneas equiespaciadas, con poblaciones "
        "máximas cerca de J = #0 e intensidad máxima en J = #1 ← #2.",
    # s222-fig-long (647 characters)
    # numbers: #0=0, #1=3600, #2=30, #3=1, #4=1, #5=0, #6=115.27, #7=115.3, #8=298, #9=0,
    # #10=8.9, #11=7, #12=2800, #13=300, #14=13, #15=12, #16=1500
    # Two stacked panels share a frequency axis from #0 to #1 GHz, with the wavenumber in
    # reciprocal centimeters on top. Each shows #2 vertical sticks for the lines J ← J − #3 of
    # carbon monoxide, from J = #4 ← #5 at #6 GHz upward, spaced by about #7 GHz. Panel a, at #8
    # K: stick heights are the populations of the lower levels relative to J = #9, computed from
    # the measured constants; they rise to a maximum of #10 for the line from J = #11 and fall
    # to near zero above about #12 GHz. Panel b, at #13 K: the catalog's relative line
    # strengths, computed from measured constants; they peak at the line J = #14 ← #15 near #16
    # GHz and fall off more slowly.
    "s222-fig-long":
        "Dos paneles superpuestos comparten un eje de frecuencia de #0 a #1 GHz, con el número de onda "
        "en centímetros recíprocos en la parte superior. Cada uno muestra #2 barras verticales para "
        "las líneas J ← J − #3 del monóxido de carbono, desde J = #4 ← #5, a #6 GHz, hacia arriba, "
        "separadas por unos #7 GHz. Panel a, a #8 K: las alturas de las barras son las poblaciones de "
        "los niveles inferiores respecto de J = #9, calculadas a partir de las constantes medidas; "
        "suben hasta un máximo de #10 para la línea que parte de J = #11 y caen casi a cero por encima "
        "de unos #12 GHz. Panel b, a #13 K: las intensidades relativas de las líneas según el "
        "catálogo, calculadas a partir de constantes medidas; alcanzan su máximo en la línea "
        "J = #14 ← #15, cerca de #16 GHz, y caen más lentamente.",
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

