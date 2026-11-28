# Notes for OS, Chapter 10 (Spanish full run)

Translator of Chapter 10 (Claude Opus 5.5, `claude-opus-5-5`, high effort), job es_tr10, 2026-11-24. Source: English
2.1 (commit 0130b9a0). Each item: my choice, one line of reason. Open term-base rows were used as their Preferred form.

1. **Regional equivalents named once in this chapter** (R11, rows whose term-base section is 10.0x): rapidez de
   reacción, rapidez inicial, ecuación de velocidad, constante cinética, método de las rapideces iniciales,
   aislamiento de Ostwald, fotólisis flash, reacciones sucesivas, intermediario, etapa determinante de la velocidad
   and paso limitante, trimolecular, equilibrio previo, hipótesis del estado estacionario, centros de cadena,
   tercera partícula, ruptura de cadena; 10.4 keeps the pilot's diagrama de energía and factor de frecuencia.
   *Semivida* alone in 10.2: Section 0.2 already names *tiempo de vida media* (orchestrator, 2026-11-24).
2. **English terms named once** (R59b, `\en{}`): *stopped-flow*, *rate-determining step*, *falloff*. No others: the
   term base marks only these three for Chapter 10.
3. **Forward/reverse subscripts** (§6a): 10.3 is the first use in the book of $k_\mathrm{dir}$, $k_\mathrm{inv}$, so the
   explanation "(los subíndices abrevian directa e inversa)" is there; 10.4 keeps the pilot's wording.
4. **"Run" (a kinetic experiment)** = *experimento* (figure CSV "Experimento"); in the header of Table 10.1 the
   abbreviation *Exp.*, because "Experimento" made the table 33 pt too wide. The alternatives *ensayo*, *corrida*
   (Latin American lab slang) read less neutrally. Role file 2.1 lessons and the *balanceada* row were applied before
   the final build (10.1 "ecuación balanceada"; the four *ajustada* in 10.4 mean "fitted" and stay).
5. **"Amount concentration"** = *concentración molar* (10.1, once); the IUPAC calque *concentración de cantidad de
   sustancia* is long and rare in teaching. Proposed in terms_new.md.
6. **Energized molecule** (Lindemann, 10.5) = *molécula energizada*, not *activada*, to keep the English distinction
   from the activated complex of Chapter 11. **Falloff** = *región de transición* (term base, open native).
7. **10.4 redone from 2.1** on the pilot text: the 2.1 changes (key idea, `\nobreak`, the NO + O3 study sentence with
   three fewer `\val`, "other sets of measurements", $(T/\mathrm{K})^n$) plus the pilot patterns of the external
   reading (R43e–R43g): *la dependencia de la constante de velocidad respecto de la temperatura*, *se traslada íntegro
   al resultado*, *un ajuste solo a los siete puntos*, the slope no longer called "una energía" in apposition, *las
   colisiones de mayor energía*, *en cada una por separado con metano de cada uno de los dos recipientes*.
8. **One figure label in three lines** (10.5, falloff): "límite de / baja presión, $k_0$ / (pendiente 1)"; on two lines
   the first ran into the vertical axis. Alt texts shortened where Spanish ran over 150 characters (all at or below
   155, the runner's limit is 160).
9. **Decay** = *decaimiento* for concentrations and excited states, *desintegración* for nuclei (term base "decay
   constant"); the English `\index{lifetime, first-order decay}` in 10.2 became `\index{tiempo de vida, decaimiento de
   primer orden}`.
