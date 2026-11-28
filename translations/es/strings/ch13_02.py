"""Spanish strings for Section 13.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch13/ch13_02.py. Replace every TODO with Spanish; see strings/README.md.
Check: python -I translations/es/compute/run_es.py ch13_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch13_02_classical.pdf, ch13_02_classical.svg
    "classical\n(Rayleigh–Jeans)": "clásica\n(Rayleigh-Jeans)",
    "Planck": "Planck",
    # ch13_02_classical.pdf, ch13_02_classical.svg, ch13_02_stars.pdf, ch13_02_stars.svg
    "Wavelength, $\\lambda$/nm": "Longitud de onda, $\\lambda$/nm",
    # ch13_02_classical.pdf, ch13_02_classical.svg
    "Spectral energy density,\n$\\rho$/(mJ m$^{-3}$ nm$^{-1}$)": (
        "Densidad espectral de energía,\n$\\rho$/(mJ m$^{-3}$ nm$^{-1}$)"),
    # ch13_02_stars.pdf, ch13_02_stars.svg
    "visible": "visible",
    "Betelgeuse": "Betelgeuse",
    "Sun": "Sol",
    "Rigel": "Rigel",
    "Energy density relative\nto each star's peak": (
        "Densidad de energía relativa\nal máximo de cada estrella"),
    # ch13_02_cmb.pdf, ch13_02_cmb.svg
    #   as received: "Planck's law, 2.725 K (line)"
    "Planck's law, #0 K (line)": ("ley de Planck,\n#0 K (línea)", {"dy": 0.03}),
    "FIRAS data (circles)": "datos de FIRAS\n(círculos)",
    "Wavenumber, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$": (
        "Número de onda, $\\tilde{\\mathcal{\\nu}}$/cm$^{-1}$"),
    "Intensity per unit frequency,\nrelative to the curve's maximum": (
        "Intensidad por unidad de frecuencia,\nrelativa al máximo de la curva"),
    "Frequency, $\\mathcal{\\nu}$/GHz": "Frecuencia, $\\mathcal{\\nu}$/GHz",
}

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch13_02_classical.csv, ch13_02_stars.csv
    "Wavelength/nm": "Longitud de onda/nm",
    # ch13_02_classical.csv
    "Planck distribution/(mJ m-3 nm-1)": "Ley de Planck/(mJ m-3 nm-1)",
    "Rayleigh-Jeans law/(mJ m-3 nm-1)": "Ley de Rayleigh-Jeans/(mJ m-3 nm-1)",
    # ch13_02_cmb.csv
    "Wavenumber/cm-1": "Número de onda/cm-1",
    "Frequency/GHz": "Frecuencia/GHz",
    "FIRAS intensity (relative, measured)": "Intensidad de FIRAS (relativa, medida)",
    "Planck's law at #0 K (relative, computed)": "Ley de Planck a #0 K (relativa, calculada)",
    # ch13_02_stars.csv
    "Betelgeuse, #0 K (relative)": "Betelgeuse, #0 K (relativa)",
    "Sun, #0 K (relative)": "Sol, #0 K (relativa)",
    "Rigel, #0 K (relative)": "Rigel, #0 K (relativa)",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s132-fig1-alt (132 characters)
    # numbers: #0=5772, #1=500
    # Graph of energy density against wavelength at #0 K: Planck's curve peaks near #1 nm, while
    # the classical curve rises off the top.
    "s132-fig1-alt": (
        "Densidad de energía en función de la longitud de onda a #0 K: la curva "
        "de Planck tiene su máximo cerca de #1 nm; la clásica sale por arriba."),
    # s132-fig1-long (682 characters)
    # numbers: #0=0, #1=3000, #2=0, #3=1.6, #4=5772, #5=150, #6=1.10, #7=502.0, #8=1060, #9=500,
    # #10=29, #11=3000, #12=1.6
    # The horizontal axis shows the wavelength from #0 to #1 nanometers and the vertical axis
    # the spectral energy density from #2 to #3 millijoules per cubic meter per nanometer. Both
    # curves are computed for a temperature of #4 K. The solid Planck curve rises steeply from
    # almost zero at #5 nanometers to a peak of #6 at #7 nanometers and then falls slowly toward
    # the infrared. The dashed classical curve, the Rayleigh–Jeans law, lies above the Planck
    # curve everywhere; it grows without limit toward short wavelengths and leaves the top of
    # the plot near #8 nanometers. At #9 nanometers it is #10 times the Planck value, and at #11
    # nanometers the two differ by a factor of #12.
    "s132-fig1-long": (
        "El eje horizontal representa la longitud de onda, de #0 a #1 nanómetros, y el eje "
        "vertical la densidad espectral de energía, de #2 a #3 milijoules por metro cúbico y "
        "por nanómetro. Ambas curvas están calculadas para una temperatura de #4 K. La curva "
        "continua de Planck sube de forma pronunciada desde casi cero, en #5 nanómetros, hasta "
        "un máximo de #6, en #7 nanómetros, y luego baja lentamente hacia el infrarrojo. La "
        "curva clásica discontinua, la ley de Rayleigh-Jeans, queda por encima de la curva de "
        "Planck en todas partes; crece sin límite hacia las longitudes de onda cortas y sale "
        "por la parte superior de la gráfica cerca de #8 nanómetros. A #9 nanómetros vale #10 "
        "veces el valor de Planck, y a #11 nanómetros las dos difieren en un factor de #12."),
    # s132-fig2-alt (135 characters)
    # Graph of three Planck curves scaled to their peaks: Rigel peaks in the ultraviolet, the
    # Sun in the visible, Betelgeuse in the infrared.
    "s132-fig2-alt": (
        "Gráfica de tres curvas de Planck escaladas a sus máximos: Rigel tiene el suyo en el "
        "ultravioleta, el Sol en el visible y Betelgeuse en el infrarrojo."),
    # s132-fig2-long (718 characters)
    # numbers: #0=100, #1=2500, #2=380, #3=700, #4=0, #5=1, #6=12,000, #7=241, #8=5772,
    # #9=502.0, #10=3600, #11=805
    # The horizontal axis shows the wavelength from #0 to #1 nanometers, with the visible band
    # from #2 to #3 nanometers shaded; the vertical axis shows the energy density relative to
    # each curve's own peak, from #4 to #5. The three curves are Planck distributions per unit
    # wavelength computed at the stars' effective temperatures, each marked with a dot at its
    # peak. The dashed curve for Rigel at #6 K peaks at #7 nanometers in the ultraviolet and
    # falls steeply on its short side. The solid curve for the Sun at #8 K peaks at #9
    # nanometers, inside the visible band, which it spans broadly. The dash-dot curve for
    # Betelgeuse at #10 K peaks at #11 nanometers in the near infrared and is the broadest of
    # the three.
    "s132-fig2-long": (
        "El eje horizontal representa la longitud de onda, de #0 a #1 nanómetros, con la banda "
        "visible, de #2 a #3 nanómetros, sombreada; el eje vertical representa la densidad de "
        "energía relativa al máximo de cada curva, de #4 a #5. Las tres curvas son leyes de "
        "Planck por unidad de longitud de onda calculadas a las temperaturas efectivas de las "
        "estrellas, cada una marcada con un punto en su máximo. La curva discontinua de Rigel, "
        "a #6 K, tiene su máximo en #7 nanómetros, en el ultravioleta, y cae de forma "
        "pronunciada en su lado de longitudes de onda cortas. La curva continua del Sol, a #8 "
        "K, tiene su máximo en #9 nanómetros, dentro de la banda visible, que abarca "
        "ampliamente. La curva de trazo y punto de Betelgeuse, a #10 K, tiene su máximo en #11 "
        "nanómetros, en el infrarrojo cercano, y es la más ancha de las tres."),
    # s132-fig3-alt (141 characters)
    # numbers: #0=43, #1=2.725, #2=5.3
    # Graph of the cosmic microwave background spectrum: #0 measured points lie on Planck's
    # curve for #1 K, which peaks near #2 per centimeter.
    "s132-fig3-alt": (
        "Espectro del fondo cósmico de microondas: #0 puntos medidos están sobre "
        "la curva de Planck para #1 K, con máximo cerca de #2 por centímetro."),
    # s132-fig3-long (734 characters)
    # numbers: #0=0, #1=22.5, #2=0, #3=670, #4=0, #5=1.1, #6=2.725, #7=0.15, #8=1, #9=1,
    # #10=5.34, #11=160, #12=0.0082, #13=22.5, #14=43, #15=2.27, #16=21.33, #17=1, #18=21.33,
    # #19=1.1
    # The bottom axis shows the wavenumber from #0 to #1 per centimeter and the top axis the
    # same scale as frequency, from #2 to about #3 gigahertz. The vertical axis shows the
    # intensity per unit frequency relative to the maximum of the computed curve, from #4 to #5.
    # The solid line is Planck's law per unit frequency at #6 K; it rises from about #7 at #8
    # per centimeter to its maximum of #9 at #10 per centimeter (#11 gigahertz) and falls to
    # about #12 at #13 per centimeter. The #14 open circles are the FIRAS measurements from #15
    # to #16 per centimeter; every one lies on the line. Near the maximum they depart from it by
    # about #17 × 10⁻⁴ of the maximum at most, and the largest departure, at #18 per centimeter,
    # is #19 × 10⁻³.
    "s132-fig3-long": (
        "El eje inferior representa el número de onda, de #0 a #1 por centímetro, y el eje "
        "superior la misma escala como frecuencia, de #2 a unos #3 gigahertz. El eje vertical "
        "representa la intensidad por unidad de frecuencia relativa al máximo de la curva "
        "calculada, de #4 a #5. La línea continua es la ley de Planck por unidad de frecuencia "
        "a #6 K; sube desde unos #7, en #8 por centímetro, hasta su máximo de #9, en #10 por "
        "centímetro (#11 gigahertz), y baja hasta unos #12, en #13 por centímetro. Los #14 "
        "círculos vacíos son las mediciones de FIRAS, de #15 a #16 por centímetro; todos están "
        "sobre la línea. Cerca del máximo se apartan de ella como mucho en unos #17 × 10⁻⁴ del "
        "máximo, y la mayor desviación, en #18 por centímetro, es de #19 × 10⁻³."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label

