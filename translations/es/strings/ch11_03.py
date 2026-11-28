"""Spanish strings for Section 11.3: figures, figure texts, CSV cells, TikZ labels.

Skeleton written by translations/es/tools/figure_skeleton.py on 2026-11-24 from
book/compute/ch11/ch11_03.py; filled by the translator of Chapter 11 (es_tr11, 2026-11-24).
Check: python -I translations/es/compute/run_es.py ch11_03
"""
from common import TODO  # noqa: F401

# ---- figure texts (matplotlib): English exactly as the script passes it; #n = its n-th
# number. A value may be a pair (Spanish, {"dx": .., "dy": .., "fontsize": .., "ha": ..})
# to move or resize the text (dx, dy in the text's own coordinates). ----
FIG = {
    # ch11_03_cycles.pdf, ch11_03_cycles.svg
    "Scaled concentration, [X]": "Concentración escalada, [X]",
    "Scaled concentration, [Y]": "Concentración escalada, [Y]",
    "steady state": "estado\nestacionario",
    "start inside": "inicio interior",
    "start outside": "inicio exterior",
    "limit cycle": "ciclo límite",
    # ch11_03_euler.pdf, ch11_03_euler.svg
    "Scaled concentration": "Concentración escalada",
    "Scaled time, $t$": "Tiempo escalado, $t$",
}
# Figure texts without English words: kept, numbers in Spanish form (build form); add one to
# FIG to change it:
#   "(a)", "(b)", "[Y]", "[X]"

# ---- CSV cells with English words (headings and text cells; numbers stay in the file
# as they are, estilo_es.md R15). Unicode, no mathtext. ----
CSV = {
    # ch11_03_cycles.csv
    "Curve": "Curva",
    # ch11_03_cycles.csv, ch11_03_euler.csv
    "Scaled time": "Tiempo escalado",
    # ch11_03_cycles.csv (body)
    "(a) cycle through [X] = #0, [Y] = #1": "(a) ciclo que pasa por [X] = #0, [Y] = #1",
    "none": "ninguno",
    "(b) start inside": "(b) inicio interior",
    "(b) start outside": "(b) inicio exterior",
    "(b) limit cycle": "(b) ciclo límite",
    # ch11_03_euler.csv
    "[X] Euler, [B] = #0": "[X] Euler, [B] = #0",
    "[Y] Euler, [B] = #0": "[Y] Euler, [B] = #0",
    "[X] accurate, [B] = #0": "[X], solución precisa, [B] = #0",
    "[Y] accurate, [B] = #0": "[Y], solución precisa, [B] = #0",
}

# ---- alt texts (at most about 150 characters), long descriptions (full Spanish sentences)
# and word values: key -> Spanish template; #n = the n-th number of the English text, each
# used exactly once; no other number. ----
VALUES = {
    # s113-f1-alt (151 characters)
    "s113-f1-alt": (
        "Planos de fases: en Lotka–Volterra cada inicio conserva su ciclo cerrado; en el "
        "Brusselator, dos inicios distintos acaban en un mismo ciclo límite."),
    # s113-f1-long (857 characters)
    # numbers: #0=0, #1=4, #2=1, #3=1, #4=1, #5=1.5, #6=2.2, #7=3.2, #8=3.2, #9=1, #10=3, #11=0,
    # #12=4.2, #13=0, #14=5.4, #15=1.0, #16=2.6, #17=1, #18=3, #19=2.5, #20=0.2, #21=4.7,
    # #22=3.8, #23=1.0
    "s113-f1-long": (
        "Los dos paneles representan [Y] escalada en función de [X] escalada. Panel (a), "
        "Lotka–Volterra, ejes de #0 a #1: tres lazos cerrados anidados rodean en sentido "
        "antihorario el estado estacionario, en [X] = #2, [Y] = #3, y cada uno pasa por su propio "
        "inicio sobre la recta [Y] = #4, en [X] = #5 (línea continua), #6 (discontinua) y #7 (de "
        "trazo y punto); el lazo exterior llega hasta [Y] = #8. Estos lazos son curvas de valor "
        "constante y la tabla de datos no da tiempos para ellos. Panel (b), Brusselator con [A] = #9 "
        "y [B] = #10, [X] de #11 a #12, [Y] de #13 a #14: una trayectoria continua parte de "
        "[X] = #15, [Y] = #16, cerca del estado estacionario, en [X] = #17, [Y] = #18, y se aleja "
        "en espiral; una discontinua parte de [X] = #19, [Y] = #20 y se desplaza hacia dentro. En "
        "una sola vuelta, las dos se incorporan al ciclo límite punteado, que se recorre en "
        "sentido horario: sube despacio por su lado izquierdo, con [X] baja, hasta [Y] = #21, "
        "baja deprisa por una larga diagonal hasta [X] = #22 y vuelve a la izquierda por la parte "
        "inferior, donde [Y] vale aproximadamente #23."),
    # s113-f2-alt (142 characters)
    "s113-f2-alt": (
        "Gráfica de dos concentraciones escaladas en función del tiempo: por encima del umbral se "
        "repiten con un período fijo; por debajo, se estabilizan."),
    # s113-f2-long (635 characters)
    # numbers: #0=0, #1=22, #2=1, #3=1, #4=1, #5=0.01, #6=3, #7=1, #8=3.8, #9=4.7, #10=7.170,
    # #11=6.8, #12=0.5, #13=1.5, #14=1, #15=1.5
    "s113-f2-long": (
        "Los dos paneles representan concentraciones escaladas en función del tiempo escalado, de "
        "#0 a #1, calculadas con el Brusselator con [A] = #2, a partir de [X] = #3, [Y] = #4, "
        "mediante pasos de Euler de #5. Panel (a), [B] = #6: [X] (línea continua) se mantiene por "
        "debajo de #7 la mayor parte del tiempo y sube en picos agudos hasta unos #8, mientras que "
        "[Y] (línea discontinua) sube despacio hasta unos #9 y cae bruscamente en cada pico. El "
        "patrón se repite cada #10 unidades de tiempo; el primer pico llega en t = #11. Unos "
        "puntos pequeños, cada #12 unidades de tiempo, muestran una solución precisa; quedan sobre "
        "las curvas de Euler. Panel (b), [B] = #13: [X] e [Y] oscilan unas pocas veces con "
        "amplitud decreciente y se estabilizan en [X] = #14 e [Y] = #15."),
}

# ---- TikZ sources (book/figures/src/<name>.tex): (English, Spanish) replacements; each
# English text must occur exactly once in the source, or give the count as a third item.
# Widen the English to move a node (as in the German translations/de/strings/ch10_04.py). Look at the Spanish PDF. ----
TIKZ = {
}
TIKZ_KEEP = []   # English words that are also correct Spanish in a TikZ label
