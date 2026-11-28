"""Spanish strings for Section 4.2: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch04/ch04_02.py. Filled by the translator of Chapter 4 (2026-11-24).
Check: python -I translations/es/compute/run_es.py ch04_02
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch04_02_trouton.pdf, ch04_02_trouton.svg
    "water": "agua",
    "ethanol": "etanol",
    "methanol": "metanol",
    "ammonia": "amoníaco",
    "no hydrogen\nbonds": "sin enlaces\nde hidrógeno",
    "carboxylic\nacids": "ácidos\ncarboxílicos",
    "mean of the circles": "media de los círculos",
    "Normal boiling point, $T_\\mathrm{trs}$/K": "Punto de ebullición normal, $T_\\mathrm{trs}$/K",
    "Entropy of vaporization,\n$\\Delta_\\mathrm{vap}S$/(J K$^{-1}$ mol$^{-1}$)":
        "Entropía de vaporización,\n$\\Delta_\\mathrm{vap}S$/(J K$^{-1}$ mol$^{-1}$)",
    # ch04_02_water.pdf, ch04_02_water.svg
    "ice": "hielo",
    "liquid": "líquido",
    "vapor": "vapor",
    "melting": "fusión",
    "boiling": "ebullición",
    # "Temperature, $T$/K": "Temperatura, $T$/K",  (common.py)
    #   as received: "Entropy gained from ice at 250 K,\n$\\Delta S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)"
    "Entropy gained from ice at #0 K,\n$\\Delta S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)":
        "Entropía ganada desde el hielo a #0 K,\n$\\Delta S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "N$_2$", "Ar", "CH$_4$", "H$_2$", "He"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch04_02_trouton.csv
    "Liquid": "Líquido",
    "Group": "Grupo",
    "Normal boiling point/K": "Punto de ebullición normal/K",
    "Enthalpy of vaporization/(kJ mol-1)": "Entalpía de vaporización/(kJ mol-1)",
    "Entropy of vaporization/(J K-1 mol-1)": "Entropía de vaporización/(J K-1 mol-1)",
    # ch04_02_trouton.csv (body)
    "helium": "helio",
    "low-boiling, light": "bajo punto de ebullición, ligero",
    "hydrogen": "hidrógeno",
    "nitrogen": "nitrógeno",
    "low-boiling": "bajo punto de ebullición",
    "argon": "argón",
    "methane": "metano",
    "ammonia": "amoníaco",
    "hydrogen-bonded": "con enlaces de hidrógeno",
    "diethyl ether": "éter dietílico",
    "no hydrogen bonds": "sin enlaces de hidrógeno",
    "methanol": "metanol",
    "hexane": "hexano",
    "tetrachloromethane": "tetraclorometano",
    "ethanol": "etanol",
    "benzene": "benceno",
    "cyclohexane": "ciclohexano",
    "water": "agua",
    "formic acid": "ácido fórmico",
    "carboxylic acid": "ácido carboxílico",
    "toluene": "tolueno",
    "acetic acid": "ácido acético",
    # ch04_02_water.csv
    # "Temperature/K": "Temperatura/K",  (common.py)
    "Phase": "Fase",
    "Molar entropy relative to ice at #0 K/(J K-1 mol-1)":
        "Entropía molar relativa al hielo a #0 K/(J K-1 mol-1)",
    # ch04_02_water.csv (body)
    "ice": "hielo",
    "liquid": "líquido",
    "vapor": "vapor",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s42-tr-n (3 characters)
    "s42-tr-n": "seis",  # "los seis líquidos" (4.2 text): masculine plural, no gender issue
    # s42-fig-tr-alt (150 characters)
    # Graph of entropy of vaporization against boiling point: most liquids cluster at one value,
    # hydrogen-bonded ones lie above, acids and light ones below.
    "s42-fig-tr-alt": (
        'Entropía de vaporización en función del punto de ebullición: la mayoría en un valor; con '
        'enlaces de hidrógeno, encima; ácidos y ligeros, debajo.'),
    # s42-fig-tr-long (740 characters)
    # numbers: #0=0, #1=420, #2=0, #3=120, #4=308, #5=384, #6=84.4, #7=87.1, #8=85.7, #9=108.9,
    # #10=109.7, #11=104.5, #12=97.26, #13=60.6, #14=72.13, #15=73.73, #16=73.39, #17=44.41,
    # #18=19.5
    "s42-fig-tr-long": (
        'El eje horizontal representa el punto de ebullición normal, de #0 a #1 K, y el eje '
        'vertical, la entropía de vaporización, de #2 a #3 J por kelvin y por mol. Seis líquidos '
        'sin enlaces de hidrógeno (benceno, ciclohexano, hexano, tolueno, tetraclorometano y éter '
        'dietílico), representados con círculos, hierven entre #4 y #5 K y quedan entre #6 y #7 J '
        'por kelvin y por mol; una línea punteada horizontal marca su media, #8. Los líquidos con '
        'enlaces de hidrógeno, representados con cuadrados, quedan por encima de ella: agua, #9; '
        'etanol, #10; metanol, #11, y amoníaco, #12. El ácido acético y el ácido fórmico, '
        'triángulos, quedan muy por debajo, cerca de #13. Los líquidos que hierven a baja '
        'temperatura, rombos, también quedan por debajo: nitrógeno, #14; argón, #15; metano, #16; '
        'hidrógeno, #17, y helio, #18.'),
    # s42-fig-w-alt (134 characters)
    # Graph of the entropy of water against temperature: gentle rises within each phase, a small
    # step at melting and a large one at boiling.
    "s42-fig-w-alt": (
        'Entropía del agua en función de la temperatura: subidas suaves dentro de cada fase, un '
        'escalón pequeño en la fusión y uno grande en la ebullición.'),
    # s42-fig-w-long (473 characters)
    # numbers: #0=250, #1=400, #2=250, #3=0, #4=180, #5=3.3, #6=273.15, #7=21.99, #8=25.3,
    # #9=48.9, #10=373.12, #11=108.9, #12=157.8, #13=160.2, #14=400
    "s42-fig-w-long": (
        'El eje horizontal representa la temperatura, de #0 a #1 K, y el eje vertical, la entropía '
        'molar del agua relativa al hielo a #2 K, de #3 a #4 J por kelvin y por mol. La curva del '
        'hielo sube suavemente hasta #5 en el punto de fusión, #6 K, donde un escalón vertical de '
        '#7 la lleva a #8. La curva del líquido sube, ligeramente curvada, hasta #9 en el punto de '
        'ebullición normal, #10 K. Allí un escalón vertical de #11 la lleva a #12, y la curva del '
        'vapor sube suavemente hasta #13, a #14 K.'),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
