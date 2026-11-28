# Chapter 10, Spanish check (checker_es.md v1)

- Checker: Spanish chapter checker, fresh agent, Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- Date and time: 2026-11-24, 22:35 ET (`sh pilot/now_et.sh`).
- Rules read in full: `spec/estilo_es.md` 0.4, `spec/termbase_es_book.md` 0.3 (header, sections A, C, the
  "[once: yes]" rows of every section by script, F rows as needed), `strings/README.md`,
  `checks/pilot_check.md`, `checks/review_pilot_gpt.md`, `translations/de/checks/os_comments_2026-11-23.md`
  P3-P5, `agents/translator_es.md` 2.1 (tonight's rules), CLAUDE.md hard rules 1-4.
- Files read: `book/src/ch10_*` (English 2.1, unchanged since 0130b9a0) against `translations/es/src/ch10_*`
  (16 files), `translations/es/strings/ch10_0[1-5].py`, the generated texts
  `build/compute/out/ch10_0[1-5]_es.tex`, `es_tr10.pdf` (pdftotext), `build/html_es_tr10/` (headers,
  summaries, aria labels, chapter summary page, opener page), and `checks/ch10/notes.md`, `terms_new.md`,
  `titles.md`, `english_issues.md`.
- Build checked: `es_tr10.pdf` (22:14) and `build/html_es_tr10` (22:19). Not rebuilt: no source is newer
  except `strings/ch10_04.py` (mtime 22:26), whose content is unchanged since commit 669a53ad (git clean).

## Mechanical results

- Structure (script over all 16 files): `\label`, `\ref`, `\eqref`, `\val` keys, `\begin`, `\term`,
  `\step`, `\figimage`, items, solutions, subsections, captions, `\SI`, `\index`: identical counts and keys;
  labels in English order. 0 differences.
- `numbers_es.py`: ch10 16 files ok, 0 problems. `labels_es`: 103 labels, 0 differ (gate es_tr10).
- `english_left.py es_tr10.pdf build/html_es_tr10 --allow checks/english_allow.txt`: 0 hits, 0 allowed.
- `collisions_es.py es_tr10.pdf`: 4 candidates, all false hits (display fraction, a figure label beside a
  tick, two inline equations).
- HTML: table headers, CSV headers, `<summary>` ("Descripción detallada y datos"), aria labels and page
  titles all Spanish; the chapter summary page repeats the five key ideas (so E71 also changes it).
- "(también X)" scan: the 19 equivalents named in Chapter 10 are all at a `\term`, none is named in
  `ch0*_*.tex`, none named twice. Plain-word uses of "[once: yes]" equivalents (termbase scan): *rapidez*
  (5 noun uses naming a rate), *ecuación de velocidad* (12 uses for the rate equation), *temperatura
  absoluta* (1), *celda* (2, cuvette row). No *óxido nítrico*, *disolución*, *alrededores*, *energía de
  Gibbs*, *julio*, *tiempo de vida media*, *razón*, *ajustada* (balanced) or other earlier equivalent.
- Pilot findings (10.4): S10-1, -2, -3, -5, -6, -9 to -16 and the GPT items stay fixed in the 2.1 text.
  Recurring: S10-7 (double *cada*, E40), S10-8 (cold/warm points, E41-E43), S10-14 (*se dobla*, E37-E39,
  in 10.1 and 10.5), S10-4 (value and condition run together read aloud, E37-E38, in 10.5).

## Flags

Line numbers are those of the Spanish file. Now and Proposed are exact strings; a line break inside a
Now is shown as a line break in the code block.

**E1** · ch10_03.tex:200 · A · error
Now: `La supera dentro de la fiabilidad que la`
Proposed: `Los datos superan esta comprobación dentro de la fiabilidad que la`
Reason: the clitic has no subject-object fit and its nearest antecedent is "prueba independiente", so the sentence reads as passing the independent test the previous sentence denies.

**E2** · ch10_04.tex:346 · A · should-fix
Now: `Ambas coinciden cuando`
Proposed: `Ambos coinciden cuando`
Reason: feminine plural points to "las dos energías de activación"; the English means ΔrU° and ΔrH° (Δ symbols masculine, tonight's rule).

**E3** · ch10_02.tex:324 · A · should-fix
Now: `se consumen una a una`
Proposed: `se consumen en proporción uno a uno`
Reason: "una a una" means one after another; the English says one for one (1:1 stoichiometry), as 10.1 writes.

**E4** · ch10_02_practice.tex:58 · A · should-fix
Now: `A y B se consumen una a una`
Proposed: `A y B se consumen en proporción uno a uno`
Reason: as E3.

**E5** · ch10_02_solutions.tex:94 · A · should-fix
Now: `Como A y B se consumen una a una`
Proposed: `Como A y B se consumen en proporción uno a uno`
Reason: as E3.

**E6** · ch10_02.tex:267 · A · should-fix
Now: `es proporcional a la concentración de A dos veces, una por cada pareja`
Proposed: `es proporcional dos veces a la concentración de A, una vez por cada una de las dos moléculas que se encuentran`
Reason: "una por cada pareja" says once per pair; the English says once for each partner (each of the two molecules).

**E7** · ch10_01.tex:11 · B · should-fix
Now: `La rapidez con que aparece el color`
Proposed: `La velocidad con que aparece el color`
Reason: *rapidez* never names a rate (term base row "rate", [once: yes]; tonight's rule).

**E8** · ch10_01_practice.tex:45 · B · should-fix
Now: `¿Con qué rapidez aumenta`
Proposed: `¿A qué velocidad aumenta`
Reason: the item asks for a rate with its unit; same rule as E7.

**E9** · ch10_03.tex:170 · B · should-fix
Now: `miden con qué rapidez vuelve al equilibrio`
Proposed: `miden con qué velocidad vuelve al equilibrio`
Reason: the apposition that follows ("una velocidad que depende…") makes *rapidez* the name of the rate.

**E10** · ch10_03.tex:374 · B · should-fix
Now: `lenta fija la rapidez con que aparece el producto`
Proposed: `lenta fija la velocidad con que aparece el producto`
Reason: this is the definition of the rate-determining step; the rate must be *velocidad*.

**E11** · ch10_05.tex:447 · B · should-fix
Now: `La rapidez con que se`
Proposed: `La velocidad con que se`
Reason: as E7.

**E12** · ch10_03.tex:403 (subsection title, to OS's title list) · B · should-fix
Now: `\subsection{Integración paso a paso de las ecuaciones de velocidad}`
Proposed: `\subsection{Integración paso a paso de las ecuaciones diferenciales de velocidad}`
Reason: rate equation = *ecuación diferencial de velocidad*; *ecuación de velocidad* is the named-once equivalent of *ley de velocidad* (term base A, tonight's rule).

**E13** · ch10_03.tex:406 · B · should-fix
Now: `muchos sistemas de ecuaciones de velocidad acopladas`
Proposed: `muchos sistemas de ecuaciones diferenciales de velocidad acopladas`
Reason: as E12.

**E14** · ch10_03.tex:429 · B · should-fix
Now: `las ecuaciones de velocidad anteriores`
Proposed: `las ecuaciones diferenciales de velocidad anteriores`
Reason: as E12.

**E15** · ch10_03_practice.tex:17 · B · should-fix
Now: `escriba la ecuación de`
Proposed: `escriba la ecuación diferencial de`
Reason: as E12 (English "write the rate equation of B").

**E16** · ch10_03_practice.tex:21 · B · should-fix
Now: `partir de la ecuación de velocidad y de la condición inicial`
Proposed: `partir de la ecuación diferencial de velocidad y de la condición inicial`
Reason: as E12.

**E17** · ch10_03_practice.tex:75 · B · should-fix
Now: `que esto cumple la ecuación de velocidad de B`
Proposed: `que esto cumple la ecuación diferencial de velocidad de B`
Reason: as E12.

**E18** · ch10_03_solutions.tex:27 · B · should-fix
Now: `de modo que la ecuación de velocidad exige`
Proposed: `de modo que la ecuación diferencial de velocidad exige`
Reason: as E12.

**E19** · ch10_03_solutions.tex:69 · B · should-fix
Now: `Con $x$ la fracción de $\beta$ y $1-x$ la de $\alpha$, la ecuación`
Proposed: `Con $x$ la fracción de $\beta$ y $1-x$ la de $\alpha$, la ecuación diferencial`
Reason: as E12.

**E20** · ch10_03_solutions.tex:90 · B · should-fix
Now: `La ecuación de velocidad de A es`
Proposed: `La ecuación diferencial de velocidad de A es`
Reason: as E12.

**E21** · ch10_03_solutions.tex:122 · B · should-fix
Now: `la ecuación de velocidad. (c)`
Proposed: `la ecuación diferencial de velocidad. (c)`
Reason: as E12.

**E22** · ch10_05_practice.tex:101 · B · should-fix
Now: `cumple la ecuación de velocidad de $\mathrm{A}^*$`
Proposed: `cumple la ecuación diferencial de velocidad de $\mathrm{A}^*$`
Reason: as E12.

**E23** · ch10_05_solutions.tex:153 · B · should-fix
Now: `(a) La ecuación de velocidad es`
Proposed: `(a) La ecuación diferencial de velocidad es`
Reason: as E12.

**E24** · ch10_04.tex:13 · B · should-fix
Now: `aunque la temperatura absoluta solo aumentó un`
Proposed: `aunque la temperatura termodinámica aumentó solo un`
Reason: *temperatura absoluta* is the equivalent named once in 1.1 and is off limits as a plain word; *solo* goes next to the amount it restricts.

**E25** · ch10_01.tex:239 · B · should-fix (for OS)
Now: `hasta una celda de observación`
Proposed: `hasta una cubeta de observación`
Reason: term base "sample cell / cuvette": *cubeta*; *celda* is the [once: yes] Mexican equivalent and is reserved for electrochemical cells (OS 21). The translator chose *celda* on purpose (terms_new.md).

**E26** · ch10_01.tex:240 · B · should-fix (for OS)
Now: `en cuanto la celda está llena`
Proposed: `en cuanto la cubeta está llena`
Reason: as E25.

**E27** · ch10_03_practice.tex:7 · B · should-fix
Now: `calcule la $\Delta_\mathrm{r}G^\circ$`
Proposed: `calcule el $\Delta_\mathrm{r}G^\circ$`
Reason: Δ symbols are masculine (tonight's rule).

**E28** · ch10_04.tex:366 · B · should-fix
Now: `obtenida de las entalpías de formación`
Proposed: `obtenido de las entalpías de formación`
Reason: agrees with ΔrH°, masculine.

**E29** · ch10_04.tex:376 · B · should-fix
Now: `Frente a la propia`
Proposed: `Frente al propio`
Reason: as E27 (precedes ΔrH° on line 377).

**E30** · strings/ch10_01.py:63 (s101-fig1-alt) · B · should-fix
Now: `"Gráfica de la concentración de oxígeno en función del tiempo para #0 NO + O2:`
Proposed: `"Concentración de oxígeno en función del tiempo para #0 monóxido de nitrógeno + oxígeno:`
Reason: gas names in words in alt texts (tonight's rule); 147 characters.

**E31** · strings/ch10_04.py:67 (s104-fig1-alt) · B · should-fix
Now: `para OH + CH4: catorce`
Proposed: `para hidroxilo + metano: catorce`
Reason: as E30; 151 characters.

**E32** · strings/ch10_04.py:82 (s104-fig2-alt) · B · should-fix
Now: `"Gráfica de ln k en función de 1/T para OH + CH4 de #0 a #1 K`
Proposed: `"ln k en función de 1/T para hidroxilo + metano, de #0 a #1 K`
Reason: as E30; 147 characters with "Gráfica de" dropped.

**E33** · strings/ch10_04.py:72 (s104-fig1-long) · B · should-fix
Now: `constante de velocidad k de OH + CH4 "`
Proposed: `constante de velocidad k de la reacción del radical hidroxilo con el metano "`
Reason: as E30.

**E34** · strings/ch10_04.py:87 (s104-fig2-long) · B · should-fix
Now: `constante de velocidad k de OH + CH4 en "`
Proposed: `constante de velocidad k de la reacción del radical hidroxilo con el metano en "`
Reason: as E30.

**E35** · strings/ch10_05.py:65 (s105-fig-alt) · B · should-fix (for OS)
Now: `"Gráfica doble logarítmica de la constante de disociación del N2O5 en función de la presión de N2: se estabiliza si es alta y le es proporcional si es baja."`
Proposed: `"Ejes logarítmicos: la constante de velocidad de disociación del N2O5 se estabiliza a presión de nitrógeno alta y crece en proporción a ella a presión baja."`
Reason: *constante de disociación* names the equilibrium constant (as in 10.5 for Br₂; R43g); "si es alta … le es" switches subject from the constant to the pressure; N₂ in words. N₂O₅ stays a formula only because the name exceeds 155 characters (155 now).

**E36** · strings/ch10_05.py:71 (s105-fig-long) · B · should-fix
Now: `de la disociación del N2O5 en NO2 y NO3 a #2 kelvin`
Proposed: `de la disociación del pentaóxido de dinitrógeno en dióxido de nitrógeno y trióxido de nitrógeno a #2 kelvin`
Reason: as E30 (long description, no length limit).

**E37** · strings/ch10_05.py:71 (s105-fig-long) · B · should-fix
Now: `sube desde #7 × 10⁻⁴ por segundo a #8 bar, se dobla entre aproximadamente #9 y #10 bar, y llega a #11 × 10⁻² por segundo a #12 bar, marcado con una línea vertical discontinua, y a #13 × 10⁻² por segundo a #14 bar.`
Proposed: `sube desde #7 × 10⁻⁴ por segundo, a #8 bar, se curva entre aproximadamente #9 y #10 bar y llega a #11 × 10⁻² por segundo, a #12 bar (marcado con una línea vertical discontinua), y a #13 × 10⁻² por segundo, a #14 bar.`
Reason: pilot S10-4 recurs: read aloud, "desde 2.3 × 10⁻⁴ por segundo a 0.0001 bar" is a range "from … to …" (R43d); pilot S10-14 recurs: *doblarse* is a fold.

**E38** · strings/ch10_05.py:71 (s105-fig-long) · B · should-fix
Now: `se dobla en un intervalo más estrecho alrededor de #15 bar, donde los dos límites son iguales, y allí queda por encima de la curva recomendada, con #16 × 10⁻² por segundo a #17 bar.`
Proposed: `se curva en un intervalo más estrecho alrededor de #15 bar, donde los dos límites son iguales, y allí queda por encima de la curva recomendada, con #16 × 10⁻² por segundo, a #17 bar.`
Reason: as E37.

**E39** · ch10_01_solutions.tex:23 · B · should-fix
Now: `La curva se dobla`
Proposed: `La curva se arquea`
Reason: pilot S10-14 (*doblarse* = fold or kink); *se curva* would repeat *curva*.

**E40** · ch10_04.tex:82 · C · should-fix
Now: `metano de cada uno de los dos recipientes`
Proposed: `metano de uno y otro recipiente`
Reason: pilot S10-7 recurs: "en cada una por separado con metano de cada uno de los dos recipientes" keeps the double *cada*; the fix keeps "por separado".

**E41** · ch10_04.tex:179 · B · should-fix
Now: `los puntos más frío y más caliente de ese recipiente`
Proposed: `los puntos de temperatura más baja y más alta de ese recipiente`
Reason: pilot S10-8 recurs: a point is not cold, and singular adjectives sit on a plural noun.

**E42** · ch10_04.tex:199 · B · suggestion
Now: `A partir del punto más frío`
Proposed: `A partir del punto de temperatura más baja`
Reason: as E41.

**E43** · ch10_04_solutions.tex:133 · B · suggestion
Now: `del par más frío al más caliente`
Proposed: `del par de temperaturas más bajas al de las más altas`
Reason: as E41.

**E44** · ch10_01_practice.tex:88 · B · should-fix
Now: `debe mantenerse dentro de un \val{s101-c3-pct}\,\% de su valor inicial`
Proposed: `no debe apartarse más de un \val{s101-c3-pct}\,\% de su valor inicial`
Reason: translator lesson 2.1: "dentro de un 1 % de" is a carried-over idiom.

**E45** · ch10_01_solutions.tex:151 · B · should-fix
Now: `se mantiene dentro de un \val{s101-c3-pct}\,\% de su valor inicial`
Proposed: `no se aparta más de un \val{s101-c3-pct}\,\% de su valor inicial`
Reason: as E44.

**E46** · ch10_03_practice.tex:53 · B · should-fix
Now: `mantiene dentro de un \val{s103-p6-pct}\,\% de su valor final`
Proposed: `aparta menos de un \val{s103-p6-pct}\,\% de su valor final`
Reason: as E44 (gives "a partir del cual se aparta menos de un …").

**E47** · ch10_03_solutions.tex:87 · B · should-fix
Now: `El cociente queda dentro de`
Proposed: `El cociente se aparta menos de`
Reason: as E44.

**E48** · ch10_05.tex:442 · B · should-fix
Now: `se mantiene dentro de un \val{s105-tol}\,\% de $k_0$`
Proposed: `no se aparta más de un \val{s105-tol}\,\% de $k_0$`
Reason: as E44.

**E49** · ch10_05_practice.tex:102 · B · should-fix
Now: `en quedar dentro de un \val{s105-c3-pct}\,\% de su valor de`
Proposed: `en no apartarse más de un \val{s105-c3-pct}\,\% de su valor de`
Reason: as E44.

**E50** · ch10_05.tex:208 · B · should-fix
Now: `y no cambia ella misma.`
Proposed: `sin experimentar ningún cambio.`
Reason: translator lesson 2.1: "itself" is not *ella misma*.

**E51** · ch10_02.tex:309 · B · suggestion
Now: `encuentran cuatro veces más a menudo`
Proposed: `encuentran con el cuádruple de frecuencia`
Reason: R43d: *n veces más* reads as n or n + 1.

**E52** · ch10_01.tex:84-85 · B · should-fix
Now:
```
y no de la reacción de una vez por
todas.
```
Proposed: `y no una propiedad fija de la reacción.`
Reason: *de una vez por todas* means "finally, definitively"; the English says not a fixed property of the reaction.

**E53** · ch10_01.tex:89 · B · should-fix
Now: `la misma reacción tiene coeficientes estequiométricos de la mitad y una velocidad del doble`
Proposed: `la misma reacción tiene coeficientes estequiométricos que son la mitad de los anteriores y una velocidad que es el doble`
Reason: "coeficientes de la mitad", "velocidad del doble" are not Spanish quantitative phrasings (R43d).

**E54** · ch10_01.tex:220 · B · suggestion
Now: `son lineales en las`
Proposed: `dependen linealmente de las`
Reason: "linear in" calque.

**E55** · ch10_04.tex:132 · B · suggestion
Now: `sea exactamente lineal en $1/T$`
Proposed: `dependa de forma exactamente lineal de $1/T$`
Reason: as E54.

**E56** · ch10_01.tex:267 · B · should-fix
Now: `se leen en el primer pequeño porcentaje de un experimento`
Proposed: `se leen mientras solo ha reaccionado un pequeño porcentaje de los reactivos`
Reason: "the first few percent of a run" rendered word by word; "el primer pequeño porcentaje" is not Spanish.

**E57** · ch10_01.tex:323 · C · should-fix
Now: `y el experimento 5 cuadruplica su oxígeno`
Proposed: `y el experimento 5 cuadruplica el oxígeno del experimento 2`
Reason: R43f: *su* after "el experimento 5" reads as run 5's own oxygen; the English compares with run 2.

**E58** · ch10_01_practice.tex:60 · C · should-fix
Now: `mantenido a una temperatura alta fija, en la que los tres gases son incoloros.`
Proposed: `mantenido a una temperatura alta fija; en esta reacción, los tres gases son incoloros.`
Reason: "en la que" attaches to *temperatura*; the English means the reaction.

**E59** · ch10_02.tex:222 · B · suggestion
Now: `La fracción baja de una milésima`
Proposed: `La fracción queda por debajo de una milésima`
Reason: "bajar de" can also read as "falls from"; the English says falls below.

**E60** · ch10_02.tex:498 · B · should-fix
Now: `La mejor recta que pasa por los puntos de $\ln[\mathrm{O_3}]$ de ese minuto`
Proposed: `La recta que mejor se ajusta a los puntos de $\ln[\mathrm{O_3}]$ de ese minuto`
Reason: says the line passes through the points it then misses (pilot pattern "un ajuste por"; R43e).

**E61** · ch10_02.tex:357 · B · suggestion
Now: `la concentración de la pareja en exceso`
Proposed: `la concentración del reactivo en exceso`
Reason: *pareja* is a couple or pair, not a reaction partner.

**E62** · ch10_03.tex:105 · B · should-fix
Now: `porque ambas reacciones trabajan para cerrar la distancia`
Proposed: `porque ambas reacciones contribuyen a reducir la distancia`
Reason: calqued verb combination (R43e): reactions do not "work to close a distance".

**E63** · ch10_03.tex:14 · B · suggestion
Now: `porque las dos reacciones cierran`
Proposed: `porque las dos reacciones reducen`
Reason: as E62 ("cierran juntas la distancia").

**E64** · ch10_03.tex:338 · B · suggestion
Now: `Entre medias pasa por un máximo`
Proposed: `Entre ambos extremos pasa por un máximo`
Reason: *entre medias* is colloquial Peninsular (R9).

**E65** · ch10_05.tex:23 · B · suggestion
Now: `sin que se forme nada entre medias`
Proposed: `sin que se forme nada entretanto`
Reason: as E64.

**E66** · ch10_03.tex:355-356 · C · should-fix
Now (355): `El molibdeno-99 se desintegra con una semivida de \SI{\val{s103-mo-th}}{\hour} en tecnecio-99m, que`
Proposed: `El molibdeno-99 se desintegra en tecnecio-99m con una semivida de \SI{\val{s103-mo-th}}{\hour}, y este`
Now (356): `se desintegra con una semivida de \SI{\val{s103-tc-th}}{\hour} en tecnecio-99.`
Proposed: `se desintegra en tecnecio-99 con una semivida de \SI{\val{s103-tc-th}}{\hour}.`
Reason: OS P4: "una semivida de 66.0 h en tecnecio-99m" puts the product after the value.

**E67** · ch10_03.tex:393 · C · should-fix
Now: `aproximadamente una vez al día, y \SI{\val{s103-gen-t}}{\hour} después de un lavado ya se ha`
Proposed: `aproximadamente una vez al día. Al cabo de \SI{\val{s103-gen-t}}{\hour} de un lavado, el tecnecio ya se ha`
Reason: after "un generador se lava", the subject of "ya se ha recuperado" reads as the generator; the English means the technetium.

**E68** · ch10_03.tex:147 · C · suggestion
Now: `pasada para una reacción que transcurre en una sola etapa, ahora deducida.`
Proposed: `pasada para una reacción que transcurre en una sola etapa; aquí queda deducida.`
Reason: trailing English apposition (OS P3).

**E69** · ch10_03.tex:477 · C · suggestion
Now: `que unos pasos de unas pocas horas siguen bien`
Proposed: `que los pasos de unas pocas horas reproducen bien`
Reason: "sigue … siguen", "unos … unas" (OS P5).

**E70** · ch10_03.tex:294 · B · suggestion
Now: `se encuentra con una pareja.`
Proposed: `encuentra un ion con el que recombinarse.`
Reason: as E61 (gives "un ion rara vez encuentra un ion con el que recombinarse").

**E71** · ch10_04.tex:7 (key idea; also in the HTML chapter summary) · C · suggestion
Now: `representado en función de $1/T$, da una recta`
Proposed: `representado en función de $1/T$, es una recta`
Reason: "da una recta cuya pendiente … da" (OS P5); the English "is a straight line".

**E72** · ch10_04.tex:460 · C · suggestion
Now: `Arrhenius recomendada en la evaluación, con`
Proposed: `Arrhenius de la evaluación, con`
Reason: "recomendada … solo se recomienda" (OS P5).

**E73** · ch10_04.tex:253 · B · suggestion
Now: `se acelera \val{s104-m-n5} veces`
Proposed: `se acelera en un factor de \val{s104-m-n5}`
Reason: R43d; "se acelera n veces" can read as "speeds up n times over"; the opener writes "se acelere en un factor de".

**E74** · ch10_05.tex:80 · C · should-fix
Now: `Introducida en la ley de velocidad de la etapa lenta, $v=k_2[\mathrm{(NO)_2}][\mathrm{O_2}]$, da`
Proposed: `Al introducir esta concentración en la ley de velocidad de la etapa lenta, $v=k_2[\mathrm{(NO)_2}][\mathrm{O_2}]$, se obtiene`
Reason: R43f: feminine *Introducida* attaches to the nearest noun, "la constante de equilibrio K₁"; the English inserts the dimer concentration.

**E75** · ch10_05_solutions.tex:14 · B · should-fix
Now: `ninguna pareja.}`
Proposed: `ningún tercer cuerpo.}`
Reason: "no hace falta ninguna pareja" says no pair is needed; the partner meant is the third body the previous sentences discuss.

**E76** · ch10_05.tex:345 · B · suggestion
Now: `parece no necesitar pareja`
Proposed: `parece no necesitar ninguna otra molécula`
Reason: as E61.

**E77** · strings/ch10_04.py:94 (s104-fig2-long) · B · suggestion
Now: `su k es unas #21 veces el "`
Proposed: `su k es unas #21 veces la "`
Reason: the chapter treats *k* as feminine ("la $k$ recomendada"); "el que da la recta" lacks a masculine antecedent.

**E78** · ch10_01.tex:426 · B · suggestion
Now: `Aislando cada reactivo por turno`
Proposed: `Aislando sucesivamente cada reactivo`
Reason: "por turno" calques "in turn".

**E79** · ch10_01.tex:143 · C · suggestion
Now: `Una concentración en estas unidades se convierte en una en`
Proposed: `Una concentración en estas unidades se expresa en`
Reason: "se convierte en una en" stumbles.

**E80** · ch10_04_practice.tex:26-27 · B · suggestion
Now (26): `calcule el factor por el que su constante de velocidad a`
Proposed: `calcule el cociente entre su constante de velocidad a`
Now (27): `supera a la de`
Proposed: `y la de`
Reason: R43d 0.4 row "find by what factor A exceeds B (a ratio)": *el cociente entre A y B*; 10.4 smog item already writes "Calcule el cociente".

**E81** · ch10_02.tex:249 · C · suggestion
Now: `carbono-14 y muestra`
Proposed: `carbono-14 y presenta`
Reason: "Una muestra … y muestra" (OS P5).

**E82** · ch10_02.tex:358 · B · suggestion
Now: `Lo buena que es la aproximación`
Proposed: `La calidad de la aproximación`
Reason: colloquial for a textbook.

**E83** · ch10_02.tex:37 · B · suggestion
Now: `llevamos toda $[\mathrm{A}]$ al miembro izquierdo y toda $t$`
Proposed: `llevamos todos los términos en $[\mathrm{A}]$ al miembro izquierdo y todos los términos en $t$`
Reason: "toda [A]" renders "every [A]" literally.

**E84** · ch10_03.tex:503 · B · suggestion
Now: `los valores de Euler se pasan de largo`
Proposed: `los valores de Euler sobrepasan la curva exacta`
Reason: *pasarse de largo* is colloquial; "overshoot".

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 1 | 5 | 0 | 6 |
| B language or term | 0 | 47 | 19 | 66 |
| C fluency | 0 | 6 | 6 | 12 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **1** | **58** | **25** | **84** |

Of the should-fix flags, 34 are mechanical rule hits (12 *ecuación de velocidad*, 5 *rapidez*, 6 "dentro de
un X %", 3 Δ gender, 7 gas names in alt texts, 1 *temperatura absoluta*). Share of text units (203
paragraphs and 102 practice items or solutions) with at least one error or should-fix: about 47 of 305,
15 %.

## Verdict

The chapter reads as competent, mostly natural university Spanish; register, the term base's core forms,
the forward/reverse subscripts, the equivalents named once and every number, sign, equation and condition
match the English, and nothing is missing or left in English. The meaning is the English one apart from
a handful of referents (E1, E2, E57, E74) and one idiom that changes the stoichiometry (*una a una*, E3-E5).
What a Spanish-speaking professor would mark most is mechanical: tonight's rules (*rapidez*, *ecuación
diferencial de velocidad*, Δ masculine, gas names in alt texts) and the 2.1 lessons (*dentro de un X %*,
*ella misma*) were not applied to text written before they reached the translator.

## For OS

1. E25-E26: *celda de observación* (stopped-flow) against the term-base row cuvette = *cubeta*, *celda*
   reserved for electrochemical cells. The translator wants *celda*; I propose *cubeta*.
2. Tonight's rule "rapidez never names a rate" against the term base: 10.1 names *rapidez de reacción*,
   *rapidez inicial* and *método de las rapideces iniciales* once at their `\term` ([once: yes] rows). I
   left these; confirm that the named-once equivalents stay.
3. E35: N₂O₅ kept as a formula in the 10.5 alt text, because the full name does not fit 155 characters.
4. E12 changes a subsection title (10.3), which is on OS's title list.

## Source wording? (English 2.2 candidates)

1. `book/compute/ch10/ch10_04.py`, s104-fig2-long: "about 9.1 times above the line" on a logarithmic
   axis (translator's item 1, still open).
2. `book/src/ch10_04.tex:118`: "the slope is −Ea/R, an energy that belongs to the rate": the apposition
   calls a temperature an energy (translator's item 2; the Spanish already avoids it).
3. `book/src/ch10_04.tex:12`: "the absolute temperature" where the book's term is thermodynamic
   temperature (it forces E24 in Spanish); consider "the temperature in kelvins".
