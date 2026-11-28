# Chapter 1 check flags (Spanish chapter checker, checker_es.md version 1)

- **Checker:** fresh agent, not the translator; Claude Opus 5.5 (`claude-opus-5-5`), high effort; job es_chk01.
- **Date and time:** 2026-11-24, 20:46 ET (`sh pilot/now_et.sh`).
- **Source:** English 2.1, `book/src/ch01_*` (commit 0130b9a0).
- **Files read in full:** `translations/es/src/ch01_opener.tex`, `ch01_01`–`ch01_04` with their `_practice` and
  `_solutions` files (13 files); `translations/es/strings/ch01_01.py`–`ch01_04.py`; the generated texts
  `build/compute/out/ch01_0*_es.tex`; the PDF `es_tr01.pdf` (`pdftotext -layout`, opener, summary, practice,
  solutions, index); the HTML `build/html_es_tr01/` (alt texts, `<details>` long descriptions, data-table
  headers, page titles, ARIA labels); the translator's `checks/ch01/notes.md`, `english_issues.md`,
  `terms_new.md`, `titles.md`. Rules: `spec/estilo_es.md` 0.4, `spec/termbase_es_book.md` 0.3 (sections A, B
  Chapter 0–1, F, G read in full; other chapters' rows looked up as needed), `spec/strings_glossary_es.md` 0.3,
  `strings/README.md`, `checks/pilot_check.md`, `checks/review_pilot_gpt.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, CLAUDE.md.
- **Build checked:** the translator's `es_tr01.pdf` (20:31) and `build/html_es_tr01/` (20:34), both newer than every
  Chapter 1 source and strings file; no new build was needed, so no slot was taken. Its gate
  (`build/tr01_gate.txt`) passed: PDF/UA-2, axe 0 of 48 runs, reflow FAIL 0, numbers 0, labels 88/0, fallbacks 0,
  English left 0.

## Mechanical results

- `numbers_es.py ch01_`: 13 Spanish files, 0 with problems. The `\val` keys of every file appear in the English
  order (script diff of the `\val` sequence: identical in all 13 files).
- Structure, by script, every file against its English: equal counts of `\label`, `\ref`, `\term`, `\index`,
  `equation`, `figure`, `table`, `\tablenote`, `\step`, `mathnote`, `quick`, `misconception`, `example`,
  `derivation`, `eqchain`, `align`, `\[`, `\keyidea`, practice, challenge and solution items; `\label` and `\ref`
  sequences identical. No difference.
- `english_left.py es_tr01.pdf build/html_es_tr01 --allow checks/english_allow.txt`: 0 hits, 0 allowed.
- `collisions_es.py es_tr01.pdf`: 7 candidates on 4 lines (PDF lines 102, 116, 857, 1486); all are numerator and
  denominator of displayed fractions (false hits). No R41 problem in prose.
- Register: *nosotros* in running text, *usted* in every exercise, Ahora usted and item; no *tú*, *vos*, *vosotros*.
  Feature names, `\step` words, "ec." only in parentheses, percent with thin space, quotation marks “…” with the
  period outside: all correct. Equivalents named once (R11): nine, each at its `\term` (or at the law's first use),
  none repeated, none already named in Chapter 0. No R38 class (a) or (b) word found.

## Flags

### E1
- **Where:** `src/ch01_04.tex:316-318`
- **Class:** A fidelity. **Severity:** error
- **Now:** `tabla, menos para el helio y el hidrógeno y más para las dos moléculas polares, el amoníaco y el`
- **Proposed:** `tabla; el exceso es mínimo para el helio y el hidrógeno y máximo para las dos moléculas polares, el amoníaco y el`
- **Reason:** "todos los gases …, menos para el helio y el hidrógeno" reads as "all gases except helium and hydrogen"; the English says least for helium and hydrogen (they are overestimated too).

### E2
- **Where:** `src/ch01_02.tex:69` (Derivation 1.1)
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `En un gas real, $v_x$ varía de una molécula a otra`
- **Proposed:** `En realidad, $v_x$ varía de una molécula a otra`
- **Reason:** English "an actual gas" (against the hypothetical equal-v_x case); *gas real* is the chapter's term for a non-ideal gas (Section 1.3), and the derivation is for the ideal kinetic-model gas.

### E3
- **Where:** `src/ch01_04.tex:158` (Math note)
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `signo, la curva pasa de curvarse hacia abajo a curvarse hacia arriba, y ese punto es un punto de`
- **Proposed:** `signo, la curva cambia de concavidad, y ese punto es un punto de`
- **Reason:** "switches between bending down and bending up" is either direction; "pasa de … a …" states one direction only (*cambiar de concavidad* is the usual phrase; also removes *curva … curvarse … curvarse*).

### E4
- **Where:** `src/ch01_04.tex:99-100`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `carbono disminuye de forma continua al crecer el volumen, de modo muy parecido a la hipérbola de un`
- **Proposed:** `carbono disminuye sin cesar al crecer el volumen, y la curva se parece mucho a la hipérbola de un`
- **Reason:** "falls steadily" means monotonically (no loop); *de forma continua* says only "without a jump", which the looped isotherm also is. "de modo muy parecido a la hipérbola" compares a manner with a curve (pilot S14-2 pattern). The next line ("gas ideal, pero con más pendiente …") reads on unchanged.

### E5
- **Where:** `strings/ch01_04.py:73-78` (s14-f1-long)
- **Class:** A fidelity (first pair), B R43d (others). **Severity:** should-fix
  - **Now:** `"de forma continua al crecer el volumen. La isoterma continua` **Proposed:** `"sin cesar al crecer el volumen. La isoterma continua`
  - **Now:** `hasta un mínimo de #9 bar a #10 litros por "` **Proposed:** `hasta un mínimo de #9 bar, en #10 litros por "`
  - **Now:** `"mol, sube hasta un máximo de #11 bar a #12 litros por mol y luego vuelve a bajar. A "` **Proposed:** `"mol, sube hasta un máximo de #11 bar, en #12 litros por mol, y luego vuelve a bajar. A "`
- **Reason:** as E4 ("steadily", and *continua* twice for two meanings in one sentence); read aloud, "un mínimo de 24.6 bar a 0.0907 litros por mol" sounds like a range from one value to the other (R43d alt-text rows).

### E6
- **Where:** `src/ch01_04.tex:442`
- **Class:** A fidelity (R43a.1, R43d "only if"). **Severity:** should-fix
- **Now:** `solo tienen el mismo factor de compresibilidad si también comparten $Z_\mathrm{c}$, como ocurre con`
- **Proposed:** `tienen el mismo factor de compresibilidad solo si también comparten $Z_\mathrm{c}$, como ocurre con`
- **Reason:** the English states a necessary condition ("only if"); *solo* before the verb lets the sentence read "they merely have the same Z if …".

### E7
- **Where:** `src/ch01_02.tex:236`; `src/ch01_02_solutions.tex:15-16`
- **Class:** B R43d (scope of *solo*). **Severity:** should-fix
  - ch01_02.tex — **Now:** `temperatura solo aparecen en la ecuación~\ref{eq-ch01-spd-mb} a través del cociente $M/T$` **Proposed:** `temperatura aparecen en la ecuación~\ref{eq-ch01-spd-mb} solo a través del cociente $M/T$`
  - ch01_02_solutions.tex — **Now:** `Según la ecuación~\ref{eq-ch01-spd-vmean}, la velocidad media solo` **Proposed:** `Según la ecuación~\ref{eq-ch01-spd-vmean}, la velocidad media`
  - ch01_02_solutions.tex — **Now:** `depende de $T$ y de $M$ a través de $T/M$, así que` **Proposed:** `depende de $T$ y de $M$ solo a través de $T/M$, así que`
- **Reason:** the English restricts the way they enter ("only through the ratio"); *solo* before the verb reads first as "depends only on T and M".

### E8
- **Where:** `src/ch01_02.tex:215-216, 231`; `src/ch01_02_solutions.tex:23, 40`
- **Class:** B language. **Severity:** should-fix
  - ch01_02.tex — **Now:** `típicamente. La constante del` **Proposed:** `típicamente. El factor constante`
  - ch01_02.tex — **Now:** `principio hace que el área total sea igual a 1.` **Proposed:** `que va delante hace que el área total sea igual a 1.`
  - ch01_02.tex — **Now:** `a través del exponente y de la constante del principio.` **Proposed:** `a través del exponente y del factor constante que va delante.`
  - ch01_02_solutions.tex — **Now:** `La constante del principio es` **Proposed:** `El factor constante que va delante es`
  - ch01_02_solutions.tex — **Now:** `y la constante del principio se simplifica` **Proposed:** `y el factor constante que va delante se simplifica`
- **Reason:** "the constant in front"; *la constante del principio* reads first as "the constant of the principle".

### E9
- **Where:** `src/ch01_02.tex:232-234`
- **Class:** B R43d. **Severity:** should-fix
  - **Now:** `lo que desplaza el máximo del nitrógeno de` **Proposed:** `lo que desplaza el máximo del nitrógeno desde`
  - **Now:** `\SI{\val{s12-vmp-cold}}{\metre\per\second} a \SI{\val{s12-T}}{\kelvin} a` **Proposed:** `\SI{\val{s12-vmp-cold}}{\metre\per\second}, a \SI{\val{s12-T}}{\kelvin}, hasta`
  - **Now:** `\SI{\val{s12-vmp-hot}}{\metre\per\second} a \SI{\val{s12-Thot}}{\kelvin}. El máximo` **Proposed:** `\SI{\val{s12-vmp-hot}}{\metre\per\second}, a \SI{\val{s12-Thot}}{\kelvin}. El máximo`
- **Reason:** "de 422 m/s a 298 K a 593 m/s a 1000 K": four *a* in a row; the reader cannot tell which number goes with which (R43d: *desde …, a …, hasta …, a …*).

### E10
- **Where:** `src/ch01_03.tex:278-280`
- **Class:** B R43d. **Severity:** should-fix
  - **Now:** `Para el nitrógeno sube de` **Proposed:** `Para el nitrógeno sube desde`
  - **Now:** `$-\val{s13-n2-B150}\ \mathrm{cm^3\,mol^{-1}}$ a \SI{\val{s13-bT-Tmin}}{\kelvin} a` **Proposed:** `$-\val{s13-n2-B150}\ \mathrm{cm^3\,mol^{-1}}$, a \SI{\val{s13-bT-Tmin}}{\kelvin}, hasta`
  - **Now:** `$+\val{s13-n2-B700}\ \mathrm{cm^3\,mol^{-1}}$ a \SI{\val{s13-bT-Tmax}}{\kelvin}.` **Proposed:** `$+\val{s13-n2-B700}\ \mathrm{cm^3\,mol^{-1}}$, a \SI{\val{s13-bT-Tmax}}{\kelvin}.`
- **Reason:** as E9 ("de −… cm³ mol⁻¹ a 150 K a +… a 700 K").

### E11
- **Where:** `src/ch01_04.tex:102-104`
- **Class:** B R43d. **Severity:** should-fix
  - **Now:** `mínimo de \SI{\val{s14-loop-pmin}}{\bar} a` **Proposed:** `mínimo de \SI{\val{s14-loop-pmin}}{\bar}, en`
  - **Now:** `máximo de \SI{\val{s14-loop-pmax}}{\bar}` **Proposed:** `máximo de \SI{\val{s14-loop-pmax}}{\bar},`
  - **Now:** `a \SI{\val{s14-loop-Vmax}}{\litre\per\mole} y solo entonces` **Proposed:** `en \SI{\val{s14-loop-Vmax}}{\litre\per\mole}, y solo entonces`
- **Reason:** "un mínimo de 24.6 bar a 0.0907 L/mol" reads as a range between two different quantities (R43d).

### E12
- **Where:** `strings/ch01_02.py:126-130` (s12-fig-long)
- **Class:** B R43d; A for the third pair. **Severity:** should-fix
  - **Now:** `hasta un máximo de #5 milésimas a #6 metros por segundo y cae por "` **Proposed:** `hasta un máximo de #5 milésimas, a #6 metros por segundo, y cae por "`
  - **Now:** `con un máximo de #10 milésimas a #11 metros "` **Proposed:** `con un máximo de #10 milésimas, a #11 metros "`
  - **Now:** `debajo del #7 por ciento de su máximo hacia los #8 metros por segundo.` **Proposed:** `debajo del #7 por ciento de su máximo al llegar a #8 metros por segundo.`
- **Reason:** read aloud "un máximo de 1.97 milésimas a 421 metros por segundo" sounds like a range; English "by 1100 m/s" (already at that speed), not "around".

### E13
- **Where:** `strings/ch01_03.py:76-77` (s13-fig-z-long)
- **Class:** B R43d. **Severity:** should-fix
  - **Now:** `"hasta #8 a #9 bar y luego sube hasta #10 a #11 bar. La curva` **Proposed:** `"hasta #8, a #9 bar, y luego sube hasta #10, a #11 bar. La curva`
  - **Now:** `K cae hasta #13 a #14 bar, cruza` **Proposed:** `K cae hasta #13, a #14 bar, cruza`
- **Reason:** R43d row "reaches y at x": *hasta alcanzar #17, a #18 kelvin*; "hasta 0.316 a 125 bar" sounds like a range.

### E14
- **Where:** `strings/ch01_03.py:58-59` (s13-fig-z-alt)
- **Class:** B language. **Severity:** should-fix
  - **Now:** `el metano bajan mucho de "` **Proposed:** `el metano quedan muy por debajo de "`
  - **Now:** `y el helio supera #1 desde el principio.` **Proposed:** `y el helio supera #1 desde el inicio.`
- **Reason:** "bajan mucho de 1" is not Spanish for "dip well below 1" (reads "fall a lot from 1"); the proposal is 158 characters.

### E15
- **Where:** `src/ch01_03.tex:118`; `src/ch01_04.tex:35`
- **Class:** B term. **Severity:** should-fix
  - ch01_03.tex — **Now:** `$Z$ difiere de 1 en una cantidad que crece con la densidad.` **Proposed:** `$Z$ difiere de 1 en un valor que crece con la densidad.`
  - ch01_04.tex — **Now:** `una cantidad proporcional a $(n/V)^2$` **Proposed:** `un valor proporcional a $(n/V)^2$`
- **Reason:** English "by an amount"; in this chapter *cantidad* is the term for amount of substance *n*, which appears in the same sentences (*densidad de cantidad de sustancia*, *n/V*).

### E16
- **Where:** `src/ch01_02.tex:163`
- **Class:** B language. **Severity:** should-fix
- **Now:** `retrasó el desarrollo de la materia en diez o` **Proposed:** `retrasó el desarrollo del tema en diez o`
- **Reason:** "the subject"; in a physical chemistry text *el desarrollo de la materia* reads as "the development of matter".

### E17
- **Where:** `src/ch01_02.tex:63-64` (Derivation 1.1)
- **Class:** C fluency. **Severity:** should-fix
  - **Now:** `pared alcanza la porción si parte de una distancia de ella no mayor que $v_x\Delta t$, es decir, del` **Proposed:** `pared alcanza la porción si al comienzo está a una distancia de ella no mayor que $v_x\Delta t$, es decir, dentro`
  - **Now:** `interior de una capa de volumen $Av_x\Delta t$.` **Proposed:** `de una capa de volumen $Av_x\Delta t$.`
- **Reason:** *partir de una distancia* is not a Spanish construction ("starts within a distance").

### E18
- **Where:** `src/ch01_02.tex:501`
- **Class:** B R43e. **Severity:** should-fix
- **Now:** `Tanto la frecuencia de colisión como el camino libre medio siguen a la densidad numérica,`
- **Proposed:** `Tanto la frecuencia de colisión como el camino libre medio dependen de la densidad numérica,`
- **Reason:** "follow the number density" rendered word for word; *seguir a* a quantity is not said (and λ varies inversely with it).

### E19
- **Where:** `src/ch01_02.tex:141`; `src/ch01_03.tex:232`
- **Class:** B R43e. **Severity:** should-fix
  - ch01_02.tex — **Now:** `$RT/M$ resulta entonces en $\mathrm{m^2\,s^{-2}}$` **Proposed:** `$RT/M$ se expresa entonces en $\mathrm{m^2\,s^{-2}}$`
  - ch01_03.tex — **Now:** `mismo modo $C'$ resulta en $\mathrm{Pa^{-2}}$.` **Proposed:** `mismo modo $C'$ se expresa en $\mathrm{Pa^{-2}}$.`
- **Reason:** "comes out in (units)"; *resultar en* means "lead to".

### E20
- **Where:** `src/ch01_04.tex:200` (caption, Figure 1.9)
- **Class:** B language. **Severity:** should-fix
- **Now:** `llegó a ese frío. Heike Kamerlingh Onnes (izquierda)`
- **Proposed:** `alcanzó una temperatura tan baja. Heike Kamerlingh Onnes (izquierda)`
- **Reason:** "reach that cold" calqued; *llegar a ese frío* is colloquial.

### E21
- **Where:** `src/ch01_04.tex:466`
- **Class:** B R43e. **Severity:** should-fix
- **Now:** `esféricas siguen los estados correspondientes dentro de un \val{s14-cs-spread-simple}\,\%.`
- **Proposed:** `esféricas cumplen el principio de los estados correspondientes con desviaciones de no más de un \val{s14-cs-spread-simple}\,\%.`
- **Reason:** "follow corresponding states to within 2 %": one cannot *seguir* states; the principle is *cumplido*.

### E22
- **Where:** `src/ch01_04_solutions.tex:14`
- **Class:** B language. **Severity:** should-fix
- **Now:** `eso deja el dióxido de carbono`
- **Proposed:** `cumplen esta condición el dióxido de carbono`
- **Reason:** "that leaves carbon dioxide …" calqued; *eso deja el dióxido* is not idiomatic.

### E23
- **Where:** `src/ch01_01_solutions.tex:76-77`
- **Class:** B language. **Severity:** should-fix
  - **Now:** `(c) Tres moles de gases reactivos,` **Proposed:** `(c) Tres moles de reactivos gaseosos,`
  - **Now:** `gases producto, uno de dióxido` **Proposed:** `productos gaseosos, uno de dióxido`
- **Reason:** *gases reactivos* means "reactive gases"; *gases producto* is not Spanish.

### E24
- **Where:** `src/ch01_04.tex:225`
- **Class:** B R43g. **Severity:** should-fix
- **Now:** `y en cada miembro las potencias se`
- **Proposed:** `y en cada miembro los exponentes se`
- **Reason:** what subtracts is the exponents; *las potencias se restan* says V_m⁴ − V_m³. (English "the powers subtract" is loose too; see "source wording?".)

### E25
- **Where:** `src/ch01_03.tex:139-140` (Math note)
- **Class:** B R43d. **Severity:** should-fix
  - **Now:** `y cada término adicional reduce el error en otro` **Proposed:** `y cada término adicional reduce el error, multiplicándolo de nuevo por`
  - **Now:** `factor de $x$.` **Proposed:** `$x$.`
- **Reason:** for x < 1, "reduce en un factor de x" reads as dividing by x (which would enlarge it); R43d row "falls by the factor f (f < 1)".

### E26
- **Where:** `src/ch01_02_solutions.tex:95-96`
- **Class:** B R43d. **Severity:** should-fix
  - **Now:** `\SI{\val{s12-p2-he-vrms}}{\metre\per\second}, un factor de` **Proposed:** `\SI{\val{s12-p2-he-vrms}}{\metre\per\second}, es decir, en un factor de`
  - **Now:** `=\val{s12-p2-ratio}$ mayor.}` **Proposed:** `=\val{s12-p2-ratio}$.}`
- **Reason:** "un factor de 3.16 mayor" is a calque; *en un factor de n* after "más deprisa" (R43d).

### E27
- **Where:** `src/ch01_03_practice.tex:17-18`
- **Class:** B language (mood). **Severity:** should-fix
- **Now:** `cuya suma queda dentro de un`
- **Proposed:** `cuya suma no se aparte más de un`
- **Reason:** the antecedent is hypothetical ("the smallest number of terms whose sum …"), so the relative clause needs the subjunctive; *quedar dentro de un 1 % de* is also a calque of "within". Result: "…cuya suma no se aparte más de un 1 % de 1/(1−x)".

### E28
- **Where:** `src/ch01_03_practice.tex:26-28` (P1.17 b)
- **Class:** C fluency (stacked *que … que*). **Severity:** should-fix
  - **Now:** `(b) Compare el resultado con el factor de compresibilidad que se obtiene de la` **Proposed:** `(b) En estas condiciones, la ecuación de estado de referencia da una`
  - **Now:** `densidad de cantidad de sustancia que da la ecuación de estado de referencia en estas condiciones,` **Proposed:** `densidad de cantidad de sustancia de`
  - **Now:** `$\val{s13-e4-rho}\ \mathrm{mol\,L^{-1}}$. (c)` **Proposed:** `$\val{s13-e4-rho}\ \mathrm{mol\,L^{-1}}$. Compare el resultado con el factor de compresibilidad que se obtiene de ella. (c)`
- **Reason:** "el factor que se obtiene de la densidad que da la ecuación …, 0.x mol/L" stacks two relative clauses and pushes the value to the end; two sentences keep every element.

### E29
- **Where:** `src/ch01_03.tex:94-96`
- **Class:** C fluency. **Severity:** should-fix
  - **Now:** `más lentas, porque la` **Proposed:** `más lentas, sino a que`
  - **Now:** `temperatura fija sus velocidades cerca de la pared igual que en cualquier otro punto, sino a que` **Proposed:** `hay menos choques contra la pared: la temperatura fija sus velocidades cerca de la pared igual que en cualquier otro punto.`
  - **Now:** `hay menos choques contra la pared. A una presión dada,` **Proposed:** `A una presión dada,`
- **Reason:** a *porque* clause wedged between *no se debe a …* and *sino a …* breaks the contrast; the English order (rather than … but rather) is kept by joining *no … sino* first.

### E30
- **Where:** `src/ch01_01.tex:185-187`
- **Class:** C fluency. **Severity:** should-fix
  - **Now:** `se coloca invertido en una cubeta de mercurio, y el mercurio` **Proposed:** `se coloca invertido en una cubeta de mercurio. El mercurio`
  - **Now:** `desciende hasta que el peso de su columna equilibra la presión del aire sobre la cubeta, y deja` **Proposed:** `desciende, dejando encima un espacio casi vacío, hasta que el peso de su columna equilibra la presión del aire sobre la cubeta.`
  - **Now:** `encima un espacio casi vacío. Con` **Proposed:** `Con`
- **Reason:** one sentence with two ", y" clauses; "y deja encima" can attach to *el peso* inside the *hasta que* clause.

### E31
- **Where:** `src/ch01_02.tex:409-410`
- **Class:** C fluency. **Severity:** should-fix
  - **Now:** `se obtienen de la viscosidad medida de cada gas, que depende de cuánto recorren sus moléculas entre` **Proposed:** `se obtienen convirtiendo en un diámetro, con el modelo de esferas rígidas, la viscosidad medida de cada gas, que depende de cuánto recorren sus moléculas entre`
  - **Now:** `colisiones, convertida en un diámetro con el modelo de esferas rígidas. Por eso` **Proposed:** `colisiones. Por eso`
- **Reason:** the participle *convertida* trails a relative clause and is far from *viscosidad*.

### E32
- **Where:** `src/ch01_03.tex:281`; `src/ch01_03_solutions.tex:6-7`
- **Class:** C fluency (referent). **Severity:** should-fix
  - ch01_03.tex — **Now:** `pasan mucho tiempo en el pozo de la otra, de modo` **Proposed:** `pasan mucho tiempo en su pozo atractivo mutuo, de modo`
  - ch01_03_solutions.tex — **Now:** `y los pares que permanecen en` **Proposed:** `y los pares de moléculas que permanecen en`
  - ch01_03_solutions.tex — **Now:** `el pozo atractivo de la otra molécula pasan` **Proposed:** `su pozo atractivo mutuo pasan`
- **Reason:** "each other's well": *las moléculas … en el pozo de la otra* and *los pares … de la otra molécula* mix plural and singular so that *la otra* has no clear antecedent (R43f).

### E33
- **Where:** `src/ch01_02.tex:12-13`
- **Class:** C fluency (referents). **Severity:** should-fix
  - **Now:** `y tomaba su temperatura como una medida de su energía` **Proposed:** `y tomaba la temperatura del gas como una medida de la energía`
  - **Now:** `de movimiento. Un evaluador` **Proposed:** `de movimiento de las moléculas. Un evaluador`
- **Reason:** two *su* in one clause point to two different nouns (the gas, the molecules), which the English separates by "its" and "their".

### E34
- **Where:** `src/ch01_01.tex:248-249`; `src/ch01_04.tex:124-125`
- **Class:** C fluency. **Severity:** suggestion
  - ch01_01.tex — **Now:** `temperatura se cuenta desde el cero absoluto, las rectas de la figura~\ref{fig-ch01-ide-charles} se` **Proposed:** `temperatura se cuenta desde el cero absoluto se convierten las rectas de la figura~\ref{fig-ch01-ide-charles}`
  - ch01_01.tex — **Now:** `convierten en proporcionalidades, $V\propto T$,` **Proposed:** `en proporcionalidades, $V\propto T$,`
  - ch01_04.tex — **Now:** `Solo cuando todo el gas se ha condensado, la` **Proposed:** `Solo cuando todo el gas se ha condensado vuelve a subir la`
  - ch01_04.tex — **Now:** `presión vuelve a subir, de forma abrupta, porque se comprime el líquido.` **Proposed:** `presión, de forma abrupta, porque se comprime el líquido.`
- **Reason:** a fronted *Solo cuando …* clause takes verb–subject inversion and no comma in Spanish.

### E35
- **Where:** `src/ch01_01.tex:160-162` (alt text and long description, Figure 1.1)
- **Class:** C fluency / A. **Severity:** suggestion
  - **Now:** `Grabado de dos tiros de caballos que` **Proposed:** `Grabado de dos grupos de caballos que`
  - **Now:** `fila a lo largo de un camino rural` **Proposed:** `fila que atraviesa un camino rural`
- **Reason:** *tiros … que tiran* (same stem, read aloud); English "a line across a country road", not "along".

### E36
- **Where:** `strings/ch01_02.py:109-110` (s12-fig-alt)
- **Class:** A fidelity. **Severity:** suggestion
  - **Now:** `"Gráfica de las velocidades del nitrógeno: al calentar de #0 a #1 K, la fracción de "` **Proposed:** `"Gráfica de las distribuciones de velocidades del nitrógeno: al pasar de #0 a #1 K, la fracción "`
  - **Now:** `"moléculas a más de #2 metros por segundo` **Proposed:** `"a más de #2 metros por segundo`
- **Reason:** English "speed distributions"; the graph shows distributions, not speeds (152 characters).

### E37
- **Where:** `src/ch01_03.tex:256, 307-308`; `src/ch01_04.tex:456`
- **Class:** B R43d (calque of "within x %"). **Severity:** suggestion
  - ch01_03.tex — **Now:** `modo que la serie truncada queda dentro de un \val{s13-ex-err-pct}\,\% de la cantidad medida.` **Proposed:** `modo que la serie truncada se aparta de la cantidad medida en no más de un \val{s13-ex-err-pct}\,\%.`
  - ch01_03.tex — **Now:** `temperatura de Boyle, se mantiene dentro de un` **Proposed:** `temperatura de Boyle, no se aparta de $Z=1$ más de un`
  - ch01_03.tex — **Now:** `\val{s13-n2-dev100-pct}\,\% de $Z=1$ hasta` **Proposed:** `\val{s13-n2-dev100-pct}\,\% hasta`
  - ch01_04.tex — **Now:** `los tres gases coinciden dentro de un` **Proposed:** `los tres gases difieren en no más de un`
- **Reason:** *quedar dentro de un 2 % de* is understandable but literal; Spanish says how far a value departs.

### E38
- **Where:** `src/ch01_02_solutions.tex:37-38`
- **Class:** C fluency. **Severity:** suggestion
  - **Now:** `porque la curva se` **Proposed:** `porque la curva es`
  - **Now:** `curva hacia abajo a ambos lados del punto medio.}` **Proposed:** `cóncava hacia abajo a ambos lados del punto medio.}`
- **Reason:** *la curva se curva*; "bends downward" is *es cóncava hacia abajo*.

### E39
- **Where:** `src/ch01_02.tex:418-419` (caption, Table 1.2)
- **Class:** C fluency. **Severity:** suggestion
  - **Now:** `las moléculas de un gas recorren entre` **Proposed:** `las moléculas de un gas recorren de`
  - **Now:** `unos \val{s12-tab-lod-min} y \val{s12-tab-lod-max} veces su propio diámetro` **Proposed:** `unas \val{s12-tab-lod-min} a \val{s12-tab-lod-max} veces su propio diámetro`
- **Reason:** *recorren entre … y … veces … entre colisiones* (two *entre*).

### E40
- **Where:** `src/ch01_02.tex:46`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `\val{s12-n2-volfrac-pct}\,\% del espacio que ocupa su gas.`
- **Proposed:** `\val{s12-n2-volfrac-pct}\,\% del volumen de su gas.`
- **Reason:** *ocupan solo el … del espacio que ocupa* (same verb twice).

### E41
- **Where:** `src/ch01_02.tex:152`
- **Class:** C fluency (ambiguity). **Severity:** suggestion
- **Now:** `dadas, la velocidad con la que un gas se escapa por un orificio diminuto es proporcional a la`
- **Proposed:** `dadas, la cantidad de gas que se escapa por unidad de tiempo por un orificio diminuto es proporcional a la`
- **Reason:** *velocidad* names the leak rate and, at the end of the clause, the molecular speed; a student can conflate them. (Term base "rate" = *velocidad* is kept elsewhere.)

### E42
- **Where:** `src/ch01_03.tex:8`
- **Class:** B language. **Severity:** suggestion
- **Now:** `del volumen que le predice la ley de los gases ideales`
- **Proposed:** `del volumen que predice para él la ley de los gases ideales`
- **Reason:** the dative *le predice* is unusual with *predecir*.

### E43
- **Where:** `src/ch01_03.tex:254`
- **Class:** B language. **Severity:** suggestion
- **Now:** `porque las atracciones permiten que las moléculas se agrupen más.`
- **Proposed:** `porque las atracciones permiten que las moléculas se acerquen más unas a otras.`
- **Reason:** "pack more closely"; *agruparse* suggests clustering into groups.

### E44
- **Where:** `src/ch01_03.tex:314`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `\textit{Una lectura habitual de un factor de compresibilidad igual a 1 es que el gas se comporta`
- **Proposed:** `\textit{Es habitual interpretar un factor de compresibilidad igual a 1 como señal de que el gas se comporta`
- **Reason:** "A common reading of … is that …" built as in English.

### E45
- **Where:** `src/ch01_03.tex:213`
- **Class:** B language. **Severity:** suggestion
- **Now:** `A primer orden en $p$, $Z=1+B'p$,`
- **Proposed:** `Hasta primer orden en $p$, $Z=1+B'p$,`
- **Reason:** "to first order"; *hasta primer orden* (or *en primera aproximación*, term base F) is the Spanish form.

### E46
- **Where:** `src/ch01_04.tex:408`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `El dióxido de carbono del ejemplo~\ref{ex-ch01-vdw-vessel}, por ejemplo, tiene`
- **Proposed:** `Así, el dióxido de carbono del ejemplo~\ref{ex-ch01-vdw-vessel} tiene`
- **Reason:** *del ejemplo …, por ejemplo*.

### E47
- **Where:** `src/ch01_04.tex:150`
- **Class:** B language. **Severity:** suggestion
- **Now:** `$\partial$ curva y el subíndice $T$`
- **Proposed:** `$\partial$ redondeada y el subíndice $T$`
- **Reason:** "curly ∂"; *curva* reads first as the noun "curve" in a paragraph about isotherms.

### E48
- **Where:** `src/ch01_04.tex:4` (key idea; also in the chapter summary)
- **Class:** B language. **Severity:** suggestion
- **Now:** `Corregir la ley de los gases ideales por el tamaño de las moléculas y por sus atracciones`
- **Proposed:** `Corregir la ley de los gases ideales para tener en cuenta el tamaño de las moléculas y sus atracciones`
- **Reason:** "correct for" calqued as *corregir por*.

### E49
- **Where:** `src/ch01_04.tex:32`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `La atracción hacia atrás y, con ella,`
- **Proposed:** `La atracción hacia el interior y, con ella,`
- **Reason:** "backward pull" literal; 1.3 already says *atracción neta hacia el interior del gas*.

### E50
- **Where:** `src/ch01_01_practice.tex:11`
- **Class:** B language. **Severity:** suggestion
- **Now:** `y demuestre que las unidades se reducen a`
- **Proposed:** `y compruebe que las unidades se reducen a`
- **Reason:** a units check is *comprobar*; *demostrar* is for a proof (as in item b).

### E51
- **Where:** `src/ch01_02.tex:13-14`
- **Class:** B language. **Severity:** suggestion
- **Now:** `impropio incluso`
- **Proposed:** `que ni siquiera merece`
- **Reason:** *impropio incluso de leerse* is not idiomatic; result: "un disparate, que ni siquiera merece leerse ante la Sociedad".

## Counts

| Class | error | should-fix | suggestion | Total |
| --- | --- | --- | --- | --- |
| A fidelity | 1 (E1) | 5 (E2–E6) | 1 (E36) | 7 |
| B language or term | 0 | 20 (E7–E16, E18–E27) | 8 | 28 |
| C fluency | 0 | 7 (E17, E28–E33) | 9 | 16 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **1** | **32** | **18** (E34–E51) | **51** |

Of these, 5 flags are in figure strings (E5, E12, E13, E14, E36), none in the opener.

Paragraphs with at least one should-fix: about 30 of about 200 paragraphs and items (143 text blocks, 30 practice
items, 30 solutions, the opener), some 15 %. By file, the practice and solutions are the cleanest; 1.2 and 1.4
hold most flags.

## Verdict

The chapter reads as competent, natural university Spanish: register, term base, feature names, numbers and
structure are right, and almost every sentence would pass a Spanish-speaking professor unremarked. The meaning is
the English one with one exception that must be fixed (E1, "menos para el helio" reads as "except helium"); the
other fidelity flags are a misused defined term (*gas real*, E2), one-directional or weakened wording (E3, E4) and
*solo* placed where it changes the scope of "only if / only through" (E6, E7). The rest is a recurring set of
quantitative calques (four *a* in a row, "un mínimo de X a Y", "en un factor de x" with x < 1) and a few
word-for-word verbs.

## For OS (at most 5)

1. **Amount density** (term-base gap; translator's notes item 1 and `terms_new.md`): the text uses
   *densidad de cantidad de sustancia* about 15 times. A web search found no Spanish teaching source using that
   phrase; OpenStax *Física universitaria* (es) writes *densidad molar* for n/V of a gas (search summary, not
   opened). Absence is weak evidence, but the long form reads officially in exercises ("la densidad de cantidad de
   sustancia que da la ecuación …"). Recommend asking the native reviewer about *densidad molar* (with the
   glossary's §1 row changed at the same time); a book-wide replacement.
2. **Kinetic model** = *teoría cinética de los gases* (term-base row 1.02, approved): the translator notes the
   English stresses a model with four assumptions; I agree the text reads well as it is ("la teoría cinética, que
   hace cuatro suposiciones" is the one slightly odd spot). Not questioned, only passed on.
3. **"dentro de un x %"** (E37): I could not confirm whether Spanish physical chemistry texts accept it; filed as
   suggestion only.

## Source wording? (English 2.1, for the 2.2 candidate list)

1. `book/src/ch01_04.tex:218-219`: "on each side the powers subtract" means the exponents subtract; "the
   exponents subtract" would be exact (E24).
2. `book/src/ch01_03.tex:134-135`: "each further term shrinks the error by another factor of x" — "by a factor of
   x" with x < 1 is ambiguous (multiply or divide); "multiplies the error by another factor of x" (E25).
3. `book/src/ch01_01.tex:159-160` (long description of Figure 1.1): "stand in a line across a country road" leaves
   the line's direction unclear (along or across the road).
