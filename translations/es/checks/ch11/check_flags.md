# Check flags, Chapter 11 (Spanish full run)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort, a fresh agent, not the translator. Flags only; nothing else was edited.
- **Date and time:** 2026-11-24T21:55 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 (in full); `spec/termbase_es_book.md` 0.3 (header, sections A, C, F, G in
  full; other sections searched row by row for the terms the chapter uses); `spec/strings_glossary_es.md` (searched);
  `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md`; CLAUDE.md hard rules 1-4.
- **Files read:** English `book/src/ch11_opener.tex`, `ch11_0{1,2,3}{,_practice,_solutions}.tex` (English 2.1,
  commit 0130b9a0) and the figure texts of `book/compute/ch11/ch11_0{1,2,3}.py`; Spanish
  `translations/es/src/ch11_*.tex` (10 files), `strings/ch11_0{1,2,3}.py`, the generated
  `build/compute/out/ch11_0{1,2,3}_es.tex`; the translator's `checks/ch11/notes.md`, `terms_new.md`, `titles.md`,
  `english_issues.md`.
- **Build checked:** `es_tr11.pdf` (21:34 ET) and `build/html_es_tr11/` (21:41 ET), both newer than every source and
  strings file (latest 21:29 ET), so no rebuild. PDF read with `pdftotext -layout`; HTML table headers, `<summary>`
  labels, alt texts and long descriptions read from the pages.

## Mechanical results

- `english_left.py es_tr11.pdf build/html_es_tr11 --allow checks/english_allow.txt`: **0 hits, 0 allowed.**
- `collisions_es.py es_tr11.pdf`: 1 candidate, a false hit (PDF line 1371: numerator and denominator of the displayed
  fraction of example 11.3, "15 L mol−1 s−1 / 3 × 10⁶ L² mol⁻² s⁻¹").
- `numbers_es.py` (gate `build/gate/es_tr11/numbers.txt`): 10 files, 0 problems (`\val` 190, 52, 151, 180, 54, 95, 125,
  46, 130, 4). `labels_es.py`: 66 labels, 0 differ. Fallbacks: none.
- Structure (own count, English against Spanish, every file): same number of `\label`, `\ref`, `\eqref`, `\term`,
  `\begin`, `\step`, practice and challenge items, solutions, `\figimage`, subsections and captions; same `\ref` and
  `\val` sequences in the same order. No difference.
- Equivalents named once: 13 in this chapter (teoría de las colisiones, factor de probabilidad, ecuación de
  Eyring-Polanyi, energía de Gibbs de activación, jaula del disolvente, fracción de cobertura, centro activo, número de
  renovación, eficiencia catalítica, gráfica de Lineweaver-Burk, realimentación positiva / negativa, ondas
  concéntricas), each once, at its `\term`, none named in Ch. 0-10 (grep of `ch0*_*.tex`, `ch10_*.tex`). Equivalents
  used as plain words: *rapidez* twice (E8, E9); *ecuación de velocidad*, named once in 10.1 for the rate law, used for
  the rate equations (E32). Not flags: *razón* in "por la misma razón" (reason), *ajustada* (fitted), *paso* (a
  calculation step or a passage), *rendimiento* (yield), *disolvente* inside the approved pair "jaula del disolvente".
- New term-base rows of tonight: *balanceada* (`ch11_03_practice.tex:11`, "está balanceada", correct); *densidad
  molar*, *concentración molar*, *tendencia a escapar* (not used in Ch. 11). Register: *nosotros* in text, *usted* in every
  exercise, Ahora usted; no *tú*, *vos*, *vosotros*. Percent with thin space, R26 quotation marks, sen, dir/inv, nocat,
  col: correct throughout.

## Flags

Line numbers are those of the Spanish file. "\n" in Now marks a line break of the source.

**E1.** Where: `src/ch11_01.tex:86`. Class: B. Severity: should-fix.
Now: `Escribimos $E_\mathrm{min}$ para la menor energía molar`
Proposed: `Llamamos $E_\mathrm{min}$ a la menor energía molar`
Reason: "Escribimos X para" calques "We write X for"; Spanish names a quantity with *llamar … a* or *designar con*.

**E2.** Where: `src/ch11_01.tex:181`. Class: C. Severity: should-fix.
Now: `centros inclinada respecto de su dirección de aproximación, y el seno de ese ángulo es`
Proposed: `centros formando un ángulo con su dirección de aproximación, y el seno de ese ángulo es`
Reason: "ese ángulo" has no antecedent; "inclinada" implies an angle but never names it.

**E3.** Where: `src/ch11_01.tex:231`. Class: A. Severity: should-fix.
Now: `pero lleva el de $\mathrm{F}+\mathrm{CH_4}$ de alrededor de un medio a`
Proposed: `pero lleva el factor estérico de $\mathrm{F}+\mathrm{CH_4}$ de alrededor de un medio a`
Reason: R43f; "el de" points to the nearest noun, "orden de magnitud", so it says the order of magnitude moves to
0.29. (The English "that of" is equally loose; see "source wording?" 2.)

**E4.** Where: `src/ch11_01.tex:357` (caption of table 11.1). Class: C. Severity: should-fix.
Now: `grupo atacante debe llegar a un enlace a lo largo de su eje.`
Proposed: `grupo atacante debe llegar alineado con el eje de un enlace.`
Reason: pronoun rule; "su eje" can be the attacking group's axis or the bond's.

**E5.** Where: `src/ch11_01.tex:443`. Class: C. Severity: should-fix.
Now: `Como ningún valle la rodea a lo largo del camino,`
Proposed: `Como a lo largo del camino no lo rodea ningún valle,`
Reason: "la" agrees with "su energía" or "configuración" of the sentences before, not with "el complejo activado".

**E6.** Where: `src/ch11_01.tex:475-476`. Class: C. Severity: should-fix.
Now: `y un puerto estrecho deja cerca de su cima\nmenos maneras de disponerse a las moléculas que uno ancho.`
Proposed: `y cerca de la cima de un puerto estrecho\nlas moléculas tienen menos maneras de disponerse que cerca de la de uno ancho.`
Reason: "dejar maneras de disponerse a las moléculas" is an English construction (leaves fewer ways for); the
indirect object reads as a direction ("toward the molecules").

**E7.** Where: `src/ch11_01.tex:585`. Class: B. Severity: should-fix.
Now: `Una reunión así en`
Proposed: `Un contacto así en`
Reason: *reunión* is a meeting of people; for two molecules held together a Spanish chemist says *contacto* (the
defined word *encuentro* follows in the same sentence).

**E8.** Where: `src/ch11_01.tex:592`. Class: B. Severity: should-fix.
Now: `limitada por la rapidez con que los dos reactivos se`
Proposed: `limitada por lo deprisa que los dos reactivos se`
Reason: *rapidez* is the term-base equivalent of *velocidad* "[once: yes]" (Mexico); used here as a plain word in a
sentence about a rate. (Earlier chapters do the same, ch02_04:61, ch03_01:253 and others; see for OS 5.)

**E9.** Where: `src/ch11_02.tex:125-126`. Class: B. Severity: should-fix.
Now: `la rapidez con que se\nalcanza el equilibrio la fija la suma`
Proposed: `lo pronto que se\nalcanza el equilibrio lo fija la suma`
Reason: as E8; the English says "how soon".

**E10.** Where: `src/ch11_01_practice.tex:31`. Class: B. Severity: should-fix.
Now: `¿Entre qué factor divide esa fracción el aire más frío?`
Proposed: `¿En qué factor reduce esa fracción el aire más frío?`
Reason: R43d form "¿en qué factor …?"; the English verb is "reduce".

**E11.** Where: `src/ch11_01_practice.tex:75`. Class: A. Severity: should-fix.
Now: `de la dependencia de la temperatura medida.`
Proposed: `de la dependencia medida respecto de la temperatura.`
Reason: R43g; "la temperatura medida" makes the temperature the measured thing, not its dependence.

**E12.** Where: `src/ch11_01_solutions.tex:150-151`. Class: C. Severity: should-fix.
Now: `veces la fracción a lo largo`
Proposed: `veces la fracción calculada con la energía a lo largo`
Reason: "la fracción a lo largo de la línea de centros" places a fraction along a line; the English "line-of-centers
fraction" is the fraction counted with the energy along that line.

**E13.** Where: `strings/ch11_01.py:70` (s111-fig2-alt). Class: B. Severity: should-fix.
Now: `Curvas de nivel de una transferencia de átomo modelo: un camino discontinuo cruza un `
Proposed: `Mapa de curvas de nivel de un modelo de transferencia de átomo: un camino discontinuo cruza un `
Reason: "átomo modelo" reads as "a model atom"; the model is the transfer. 150 characters with the change.

**E14.** Where: `strings/ch11_01.py:82` (s111-fig2-long). Class: B. Severity: should-fix.
Now: `En la curva, un punto marca`
Proposed: `En el recodo, un punto marca`
Reason: "At the bend": in a description of a contour map, "la curva" is read as a contour line or any curve.

**E15.** Where: `src/ch11_02.tex:14`. Class: C. Severity: should-fix.
Now: `la levadura, la escinde todavía más deprisa`
Proposed: `la levadura, escinde la sacarosa todavía más deprisa`
Reason: pronoun rule; the nearest feminine nouns are "la mitad" and "una solución".

**E16.** Where: `src/ch11_02.tex:175-176`. Class: B. Severity: suggestion.
Now: `unas \val{s112-bratio} veces\nmenor,`
Proposed: `menor en un factor de unos\n\val{s112-bratio},`
Reason: R43d and the term-base row "times smaller"; *n veces menor* is common but debated, *en un factor de* is the
book's form elsewhere in the chapter.

**E17.** Where: `src/ch11_02.tex:216`. Class: A. Severity: error.
Now: `La reacción sería entonces de una lentitud despreciable`
Proposed: `La reacción tendría entonces una velocidad despreciable`
Reason: "negligibly slow" rendered literally: a negligible slowness means the reaction is not slow, the opposite.

**E18.** Where: `src/ch11_02.tex:225`. Class: A. Severity: should-fix.
Now: `superficie une los fragmentos a medida que el enlace se rompe`
Proposed: `superficie se une a los fragmentos a medida que el enlace se rompe`
Reason: "une los fragmentos" reads as "joins the fragments to each other", the reverse of a bond breaking; the English
says the surface binds them.

**E19.** Where: `src/ch11_02.tex:420`. Class: A. Severity: should-fix.
Now: `Antes, cada diferencia se divide`
Proposed: `Cada diferencia se divide primero`
Reason: "Antes," at a sentence start reads "Formerly", and the next paragraph begins "Antes de que las computadoras";
the English says each difference is first divided.

**E20.** Where: `src/ch11_02.tex:483`. Class: C. Severity: should-fix.
Now: `Una recta a los mismos`
Proposed: `Una recta ajustada a los mismos`
Reason: the participle is missing ("a straight line through"); R43e *un ajuste a*.

**E21.** Where: `src/ch11_02.tex:500`. Class: C. Severity: should-fix.
Now: `da una velocidad que \ref{chl-ch11-cat-inhib}, al final del capítulo, deduce,`
Proposed: `da una velocidad que se deduce en \ref{chl-ch11-cat-inhib}, al final del capítulo,`
Reason: English order (a label as subject, the verb pushed to the end after an insertion).

**E22.** Where: `src/ch11_02_practice.tex:33`. Class: C. Severity: should-fix.
Now: `El disacárido trehalosa es escindido por la enzima trehalasa.`
Proposed: `La enzima trehalasa escinde el disacárido trehalosa.`
Reason: R35, passive with *ser*.

**E23.** Where: `src/ch11_02_practice.tex:53`. Class: C. Severity: should-fix.
Now: `larga, y cuántas veces la del punto a \SI{\val{s112-p5-S5}}{\micro\mole\per\litre} sería?}`
Proposed: `larga, y cuál sería el cociente entre su longitud y la de la barra del punto a \SI{\val{s112-p5-S5}}{\micro\mole\per\litre}?}`
Reason: the clause lacks the compared quantity and ends in the verb; R43d "el cociente entre A y B".

**E24.** Where: `src/ch11_02_solutions.tex:27`. Class: A. Severity: should-fix.
Now: `sigue dividiéndose entre aproximadamente`
Proposed: `también se divide entre aproximadamente`
Reason: "sigue dividiéndose" reads as "keeps being divided" (a continuing process); the English says the relaxation
time still becomes that many times shorter.

**E25.** Where: `strings/ch11_02.py:89-90` (s112-fig2-alt). Class: B. Severity: should-fix.
Now: `el CO2 se acerca a la ` and `saturación; el N2 sigue una recta cerca de cero.`
Proposed: line 89 `"Recubrimiento frente a presión en la zeolita H–Y: el dióxido de carbono se acerca a la "` and line 90
`"saturación; el nitrógeno sigue una recta cerca de cero."),` (the whole template; 142 characters)
Reason: plain-text "CO2", "N2" are read aloud letter by letter; the English alt text names the gases.

**E26.** Where: `strings/ch11_02.py:99, 102` (s112-fig2-long). Class: B. Severity: should-fix.
Now: `a #6 bar y llega a #7 a #8 bar, ` and `que solo llega a #9 a #10 bar.`
Proposed: `a #6 bar y llega a #7, a #8 bar, ` and `que solo llega a #9, a #10 bar.`
Reason: R43d row for read-aloud values: "llega a 0.82 a 10 bar" is heard as a range.

**E27.** Where: `strings/ch11_02.py:114-115` (s112-fig3-long). Class: D. Severity: suggestion.
Now: `siete puntos simulados`
Proposed: no string change now; let the runner supply the computed word (as it does for s112-sim-nw).
Reason: R61 and pilot S25-4: the English computes the word ("WORDS[S_DATA.size]"), the Spanish template types it.

**E28.** Where: `src/ch11_03.tex:44, 46, 48, 402`. Class: B. Severity: should-fix.
Now / Proposed: (a) `Un lote cerrado puede hacer lo mismo` → `Un sistema cerrado puede hacer lo mismo`;
(b) `Entonces el lote oscila` → `Entonces la mezcla oscila`; (c) `es un lote de este tipo.` → `es un sistema cerrado de
este tipo.`; (d) `un lote cerrado de` → `un sistema cerrado de`.
Reason: R40; "lote" calques "batch" (a lot of goods). Spanish BZ papers write *sistema cerrado*, *reactor discontinuo*,
*reactor sin flujo* (Rev. Colomb. Quím., UNAL; PUCP; UV practice notes; search 2026-11-24).

**E29.** Where: `src/ch11_03.tex:95`. Class: A. Severity: should-fix.
Now: `cada portador se regenera uno por uno`
Proposed: `cada portador que se consume da exactamente un portador nuevo`
Reason: *uno por uno* means "one at a time"; the English "one for one" means one carrier back for each one used.

**E30.** Where: `src/ch11_03.tex:106`. Class: A. Severity: should-fix.
Now: `el sistema sobrepasa su punto de equilibrio en las dos direcciones`
Proposed: `el sistema oscila a uno y otro lado de ese nivel`
Reason: R43a.5; the English says "balance point" because the level is a steady state far from equilibrium, the
section's own distinction; *punto de equilibrio* names chemical equilibrium.

**E31.** Where: `src/ch11_03.tex:182`. Class: C. Severity: should-fix.
Now: `X abunda, y la segunda`
Proposed: `X abunda, así que la segunda`
Reason: two ", y" in a row and the causal link of the English ("so") lost.

**E32.** Where: `src/ch11_03.tex:86-87, 132-133, 231-232, 242, 247, 281`; `src/ch11_03_practice.tex:53, 56`. Class: B.
Severity: should-fix (for OS 1).
Now: e.g. `la ecuación de` (line 86, continued "velocidad" on line 87).
Proposed: after a term-base decision, e.g. *ecuación diferencial de velocidad* for the rate equation d[X]/dt = ….
Reason: *ecuación de velocidad* is the equivalent named once for the rate law (10.1, "[once: yes]"); here it names the
English "rate equation", a different object, so the equivalent is used again and with another sense.

**E33.** Where: `strings/ch11_03.py:66` (s113-f1-long). Class: B. Severity: should-fix.
Now: `y no llevan tiempo en la tabla de datos`
Proposed: `y la tabla de datos no da tiempos para ellos`
Reason: "no llevan tiempo" means "take no time"; the English means the data table has no time column for them.

**E34.** Where: `src/ch11_03.tex:105`. Class: C. Severity: suggestion.
Now: `deja que el autocatalizador se pase de su nivel`
Proposed: `deja que el autocatalizador sobrepase ese nivel`
Reason: *pasarse* is colloquial for "overshoot"; with E30 both sentences then refer to the same level.

**E35.** Where: `src/ch11_01.tex:411-413`. Class: C. Severity: suggestion.
Now: `muestra este mapa` and `dibujado como` (line 412, continued "un mapa de curvas de nivel" on 413)
Proposed: `muestra un mapa así` and `en forma de` with line 413 `curvas de nivel. Cada curva …`
Reason: "mapa … dibujado como un mapa" repeats the word (OS P5).

**E36.** Where: `src/ch11_01.tex:422` (caption of figure 11.2). Class: C. Severity: suggestion.
Now: `Calculado a partir de una función modelo`
Proposed: `Mapa calculado a partir de una función modelo`
Reason: the participle agrees with no noun of the caption.

**E37.** Where: `src/ch11_01.tex:466-467`. Class: B. Severity: suggestion.
Now: `una depresión entre dos jorobas` and `en lo alto de una joroba`
Proposed: `una depresión entre dos barreras` and `en lo alto de una barrera`
Reason: *joroba* is a camel's hump; energy profiles in Spanish notes have *barreras* or *máximos*.

**E38.** Where: `src/ch11_02.tex:546`. Class: C. Severity: suggestion.
Now: `por molécula de enzima de la enzima de`
Proposed: `por molécula de la enzima de`
Reason: "enzima de la enzima" repetition.

**E39.** Where: `src/ch11_03_practice.tex:19`. Class: B. Severity: suggestion.
Now: `¿Entre qué factor debe dividirse el bromuro`
Proposed: `¿En qué factor debe disminuir el bromuro`
Reason: R43d form; English "by what factor must … fall".

**E40.** Where: `src/ch11_01.tex:171`. Class: B. Severity: suggestion.
Now: `salvo una constante.`
Proposed: `salvo un factor constante.`
Reason: *salvo una constante* is read by mathematicians as an additive constant; here it is a factor.

**E41.** Where: `strings/ch11_03.py:44-45` (CSV headers). Class: B. Severity: suggestion.
Now: `"[X] precisa, [B] = #0"` and `"[Y] precisa, [B] = #0"` (the Spanish values)
Proposed: `"[X], solución precisa, [B] = #0"` and `"[Y], solución precisa, [B] = #0"`
Reason: "[X] precisa" makes the concentration precise; the English "accurate" refers to the solution.

**E42.** Where: `src/ch11_02.tex:482`. Class: B. Severity: suggestion.
Now: `verdadero $K_\mathrm{M}$ en más de un`
Proposed: `valor verdadero de $K_\mathrm{M}$ en más de un`
Reason: R61 agreement; the chapter elsewhere treats $K_\mathrm{M}$ as feminine ("la $K_\mathrm{M}$", 11.2 and solutions).

**E43.** Where: `src/ch11_01_solutions.tex:21`. Class: C. Severity: suggestion.
Now: `el pesado átomo de flúor aporta poco a`
Proposed: `el pesado átomo de flúor influye poco en`
Reason: "aporta poco a ella" (next line) is stiff; *influir en* is the usual verb.

**E44.** Where: `src/ch11_03.tex:452`; `src/ch11_03_solutions.tex:34`. Class: C. Severity: suggestion.
Now: `ha bajado por debajo de un valor crítico` and `debe bajar por debajo del nuevo valor crítico`
Proposed: `ha caído por debajo de un valor crítico` and `debe caer por debajo del nuevo valor crítico`
Reason: "bajar por debajo" is a pleonasm.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 1 | 7 | 0 | 8 |
| B language or term | 0 | 12 | 6 | 18 |
| C fluency | 0 | 11 | 6 | 17 |
| D completeness | 0 | 0 | 1 | 1 |
| **All** | **1** | **30** | **13** | **44** |

Paragraphs with at least one should-fix or error: about 29 of about 200 units (132 text paragraphs, 32 practice
items, 32 solutions, the opener and 6 alt texts and long descriptions), about 15 %.

## Verdict

The chapter reads as fluent, careful university Spanish; the opener, the tables, the CSV headers, the alt texts and
the long descriptions are complete and English-free, and every number, equation, sign and condition is the English
one except E17, where "negligibly slow" became its opposite. The remaining fidelity flags are single words that a
Spanish reader takes in another sense (*uno por uno*, *une los fragmentos*, *punto de equilibrio* for a steady
level, *Antes*), plus a dozen sentences built in English order or with a far pronoun.

## For OS

1. **Rate law and rate equation (E32).** The term base names *ecuación de velocidad* once as the equivalent of *ley de
   velocidad* (10.1), but the translators of Ch. 10 and 11 use it for the English "rate equation" (the differential
   equation), about 20 times in 10.3, 10.5 and 11.3. A term-base row for "rate equation" is needed, e.g. *ecuación
   diferencial de velocidad* (or drop the equivalent from 10.1).
2. **"Puerto" for the pass of a potential-energy surface** (about 50 times in 11.1-11.2; not a term-base row). Spanish
   teaching notes found (Univ. de Valencia, Tuñón: Cin_Mol05, ModelizacionMolecular; Alicante SEP pages) write *punto
   de silla*; no Spanish source with *puerto* for this was found (absence is weak evidence). The hiking-map picture of
   the English supports *puerto*, which is Spain's word for a mountain pass; Latin America often says *paso*. A native
   reviewer should decide.
3. **"Proficiencia catalítica"** (term base, open native): no Spanish source with the phrase was found in a web search
   (2026-11-24); the English is given once in `\en{}`, so the meaning is safe.
4. **$K_\mathrm{M,app}$** (translator's note 3): the subscript "app" is not in §6a; kept and explained once in R45 form.
   Add it to §6a and to "Subíndices del inglés", or choose *ap*.
5. **Plain *rapidez*** (E8, E9): earlier chapters use it as an everyday word too (ch02_04, ch03_01, ch04_01, ch06_02
   and others). Is the "[once: yes]" ban meant to cover *rapidez* = "how fast"? If yes, a book-wide scan is needed.

## Source wording? (R43c; English 2.2 candidates)

1. `book/compute/ch11/ch11_02.py:520` (s112-fig3-long): "The simulation used 10 and 25." names neither the quantities
   nor the units (k_cat[E]₀ in µmol L⁻¹ s⁻¹ and K_M in mmol L⁻¹); a screen-reader user cannot tell what the numbers are.
2. `book/src/ch11_01.tex:213-215`: "which leaves its order of magnitude unchanged but moves that of F + CH4 from about a
   half to 0.29": "that of" can be read as "the order of magnitude of F + CH4"; "the steric factor of F + CH4" is
   clearer.
3. As the translator noted (`english_issues.md` 1): "energetic collisions" in the 11.1 title, key idea and text means
   collisions above the threshold.
