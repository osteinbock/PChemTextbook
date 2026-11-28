# Check flags, Chapter 0 (Spanish, from English 2.1)

- **Checker:** Spanish chapter checker, role `agents/checker_es.md` v1; model Claude Opus 5.5 (`claude-opus-5-5`), high
  effort. Fresh agent, not the translator.
- **Date and time:** 2026-11-24T20:51 ET (`pilot/now_et.sh`).
- **Rules read in full:** `spec/estilo_es.md` 0.4; `spec/termbase_es_book.md` 0.3 (sections A, B Chapter 0–4, F, G,
  Z in full; the later chapter tables searched for every term Chapter 0 uses); `spec/strings_glossary_es.md` 0.3;
  `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`; `../de/checks/os_comments_2026-11-23.md`;
  CLAUDE.md rules 1–4.
- **Spanish files read:** `src/ch00_opener.tex`, `ch00_0{1,2,3}.tex`, `ch00_0{1,2,3}_practice.tex`,
  `ch00_0{1,2,3}_solutions.tex`, `macros/ch00.tex`, `strings/ch00_0{1,2,3}.py`, the generated
  `build/compute/out/ch00_0{1,2,3}_es.tex` and `_esvals.tex`, the translator's `checks/ch00/{notes,terms_new,titles,
  english_issues}.md`.
- **English compared:** `book/src/ch00_*` at `0130b9a0` (English 2.1), the English figure texts in
  `build/compute/out/ch00_0{1,2,3}.tex`.
- **Build checked:** `es_tr00.pdf` (20:38) read with `pdftotext -layout`; `build/html_es_tr00/` (Ch0*.html: alt texts,
  `<details>` long descriptions, data-table headers and captions); PNG previews `build/look/es_ch00_*.png`. No new
  build was made (no slot taken).
- The acre macro `\eschceroacre` (opener, key `s03-fr-A`) is accepted by the orchestrator and not flagged.

## Mechanical results

- `english_left.py es_tr00.pdf build/html_es_tr00 --allow checks/english_allow.txt`: **0 hits, 0 allowed.**
- `collisions_es.py es_tr00.pdf`: 5 candidates, all false hits (the two columns of table 0.2, and the fractions
  (4.184 kJ)/(1 kcal) twice and (51 J)/(2.6 × 10³ J mol⁻¹) set as stacked fractions).
- `numbers_es` (gate `numbers.txt`): 10 files, 0 with problems; `\val` counts equal the English (opener 2, 0.1 252,
  0.1 practice 30, solutions 131; 0.2 156/30/129; 0.3 103/22/101).
- `labels_es` (gate): 48 labels, 0 differ. Gate fallbacks: none; English left in the gate: 0.
- Structure: same equations, figures (4), tables (2), boxes, practice items (25) and solutions in the English order.
- Percent signs inside math (`ch00_02.tex` 153–154, `ch00_03_solutions.tex` 65: `\%` without `\,`) print with a space in
  the PDF ("1.56 %"), so no flag.
- Figures: Spanish labels fit; no collisions in the four previews.
- Build interface (not a chapter file): the HTML data caption says "descargar como CSV"; glossary §6 has the
  provisional "descargar en CSV". For the infrastructure agent, if it matters.

## Flags

### Opener

**E1.** Where: `src/ch00_opener.tex:8`. Class A. Severity should-fix.
Now: `dan una película de unos \SI{\val{s03-fr-dnm}}{\nano\metre} de espesor, una estimación de la`
Proposed: `dan para la película un espesor de unos \SI{\val{s03-fr-dnm}}{\nano\metre}, que es una estimación de la`
Reason: the apposition makes the film itself "an estimate of the length of a molecule"; the thickness is the estimate (R43f).

**E2.** Where: `src/ch00_opener.tex:11`. Class B. Severity suggestion (for OS).
Now: `en dos semestres de cálculo`
Proposed: keep, or `en el cálculo de los primeros cursos universitarios`
Reason: OS's German comment P2 (US curriculum assumption) led German to drop the semester count; "dos semestres de cálculo" fits much of Latin America but not Spain's course structure. OS decides whether P2 applies to Spanish.

### Section 0.1

**E3.** Where: `src/ch00_01.tex:185–186`. Class A. Severity should-fix.
Now: `(que a menudo se llama número de moles)`
Proposed: `(magnitud que a menudo se llama número de moles)`
Reason: "que" can attach to "la unidad", so the Spanish can say that the mole is called the number of moles; the English means the amount of substance.

**E4.** Where: `src/ch00_01.tex:169–170` (two replacements). Class B. Severity should-fix.
Now: `la fuerza que acelera un` and `kilogramo en un metro por segundo al cuadrado`
Proposed: `la fuerza que comunica a un` and `kilogramo una aceleración de un metro por segundo al cuadrado`
Reason: "acelerar un kilogramo en 1 m s⁻²" calques "accelerates by"; Spanish definitions of the newton give a mass an acceleration.

**E5.** Where: `src/ch00_01.tex:276`. Class A. Severity should-fix.
Now: `representa la temperatura que resulta de dividir \SI{\val{s01-k}}{\kelvin} por ella`
Proposed: `representa la temperatura que se obtiene al dividir \SI{\val{s01-k}}{\kelvin} por esa entrada`
Reason: "ella" points first to "la temperatura", which inverts the relation (1000 K divided by the temperature is the entry, not the temperature); pronoun rule.

**E6.** Where: `src/ch00_01.tex:230`. Class B. Severity suggestion (for OS).
Now: `diferencia de potencial de un volt,`
Proposed: `diferencia de potencial de un voltio,`
Reason: the sentence names the unit "electronvoltio" (term base G, R18) and then "volt"; one sentence with two conventions, as pilot flag S14-4. No term-base row for volt or ampere (translator's terms_new); a term-base decision, not a translator slip.

**E7.** Where: `src/ch00_01.tex:337`. Class C. Severity suggestion.
Now: `conocida de la química`
Proposed: `que ya se conoce de la química`
Reason: "conocida de" reads as a calque of "familiar from".

**E8.** Where: `src/ch00_01.tex:339`. Class B. Severity suggestion.
Now: `el producto $T\Delta_\mathrm{r}S$ resulta en`
Proposed: `el producto $T\Delta_\mathrm{r}S$ queda expresado en`
Reason: "resultar en" with a unit echoes "result in"; term base "comes out" → resulta, se obtiene.

**E9.** Where: `src/ch00_01.tex:373`. Class C. Severity suggestion.
Now: `veces $k_\mathrm{B}T$ en un solo evento`
Proposed: `veces $k_\mathrm{B}T$ de una sola vez`
Reason: "en un solo evento" calques "in one event", and repeats "un solo" of "Un solo fotón" in the same sentence.

**E10.** Where: `src/ch00_01.tex:381–382`. Class C. Severity suggestion.
Now: `temperatura indicada, que en esta sección es`
Proposed: `temperatura dada, que en esta sección es`
Reason: "indicada … salvo que se indique otra" repeats the verb.

**E11.** Where: `src/ch00_01.tex:71–72` (caption, table 0.1). Class C. Severity suggestion.
Now: `que este libro usa más`
Proposed: `que más usa este libro`
Reason: English word order; Spanish puts "más" before the verb here.

**E12.** Where: `strings/ch00_01.py:22` (figure 0.1 label). Class B. Severity should-fix.
Now: `"Enlace O–H, agua (media)"`
Proposed: `"Enlace O–H, agua (valor medio)"`
Reason: feminine "(media)" agrees with nothing on the label (enlace, agua) and can read as "medium water"; the caption itself says "(valor medio)". The label fits (shorter than the hydrogen-bond label).

### Section 0.2

**E13.** Where: `src/ch00_02.tex:11`. Class B. Severity should-fix.
Now: `un trabajo que solo depende del`
Proposed: `un trabajo que depende solo del`
Reason: R43d: "solo" before the verb when it restricts a later phrase.

**E14.** Where: `src/ch00_02.tex:12–13` (two replacements). Class C. Severity should-fix.
Now: `Cada una de estas afirmaciones es un fragmento de` and `matemáticas con un significado físico.`
Proposed: `Cada una de estas afirmaciones es un enunciado matemático` and `con un significado físico.`
Reason: "un fragmento de matemáticas" is a literal "a piece of mathematics"; no Spanish author writes it.

**E15.** Where: `src/ch00_02.tex:90`. Class A. Severity should-fix.
Now: `El logaritmo crece de forma continua con $x$`
Proposed: `El logaritmo crece siempre al aumentar $x$`
Reason: "rises steadily" means it always rises (monotonic), which is why it is positive above 1 and negative below; "de forma continua" says the function is continuous, a different property.

**E16.** Where: `src/ch00_02.tex:168`. Class B. Severity suggestion.
Now: `Los dos logaritmos solo difieren en un factor constante.`
Proposed: `Los dos logaritmos difieren solo en un factor constante.`
Reason: R43d scope of "solo".

**E17.** Where: `src/ch00_02.tex:170`. Class C. Severity suggestion.
Now: `da como su logaritmo natural $n\ln10$`
Proposed: `da $n\ln10$ como su logaritmo natural`
Reason: the formula stands at the end after the phrase it names (OS P4 pattern); value right after the verb reads better.

**E18.** Where: `src/ch00_02.tex:257`. Class C. Severity should-fix.
Now: `Ella misma es una curva, la derivada de la primera, y`
Proposed: `Esta pendiente es también una curva, la derivada de la primera, y`
Reason: subject "ella misma" for an inanimate referent calques "It is itself"; same pattern as E35.

**E19.** Where: `src/ch00_02.tex:340–343`. Class C. Severity should-fix.
Now (lines 340–343, as in the file):
```
La velocidad cuadrática media de sus
moléculas, $v_\mathrm{rms}=(3RT/M)^{1/2}$ según la da la química general (rms, del inglés
\en{root mean square}, raíz de la media de los cuadrados), donde $M$ es la masa molar, aumenta con
la temperatura.
```
Proposed:
```
La velocidad cuadrática media de sus
moléculas aumenta con la temperatura. La química general la da como $v_\mathrm{rms}=(3RT/M)^{1/2}$
(rms, del inglés \en{root mean square}, raíz de la media de los cuadrados), donde $M$ es la masa
molar.
```
Reason: subject and verb are 35 words apart, with a formula, a gloss and a relative clause between them; two sentences read as Spanish.

**E20.** Where: `src/ch00_02.tex:411`. Class C. Severity suggestion.
Now: `Antes de evaluarla, la gráfica ya acota el resultado.`
Proposed: `Antes de que la evaluemos, la gráfica ya acota el resultado.`
Reason: the infinitive makes "la gráfica" the one that evaluates (the English has "we").

**E21.** Where: `src/ch00_02.tex:427`. Class B. Severity should-fix.
Now: `Solo está determinada salvo una constante sumada`
Proposed: `Queda determinada salvo una constante aditiva`
Reason: "solo … salvo" doubles the restriction and stumbles; the mathematical phrase is "salvo una constante aditiva".

**E22.** Where: `src/ch00_02.tex:527–528` (two replacements). Class C. Severity should-fix.
Now: `Su pendiente se lee en presiones medidas con una cuerda` and `corta, igual que nos acercamos`
Proposed: `Su pendiente se obtiene trazando una cuerda` and `corta entre presiones medidas, igual que nos acercamos`
Reason: "presiones medidas con una cuerda corta" reads as pressures measured with a chord.

**E23.** Where: `src/ch00_02.tex:49` (also 46 "tiempo recíproco", 151 "un tiempo recíproco", 254 "horas recíprocas"). Class B. Severity suggestion (for OS).
Now: `con $k$ en días recíprocos`
Proposed: `con $k$ en $\mathrm{d^{-1}}$` (and "inverso de un tiempo" for "reciprocal time")
Reason: term base G "centímetros recíprocos" is open (native); a web search found no Spanish source writing "días recíprocos" or "horas recíprocas" (weak evidence: absence); Spanish notes say "inversos de tiempo" or give the symbol.

**E24.** Where: `src/ch00_02_practice.tex:56`. Class C. Severity should-fix.
Now: `corresponde a tiempos posteriores en más de \SI{\val{s02-c1-t}}{\hour} al máximo?`
Proposed: `queda a más de \SI{\val{s02-c1-t}}{\hour} después del máximo?`
Reason: "posteriores en más de X al máximo" is hard to parse.

**E25.** Where: `src/ch00_02_practice.tex:67`. Class A. Severity should-fix.
Now: `mínimo, y evalúela.`
Proposed: `mínimo, y calcule el valor de esa segunda derivada.`
Reason: "la" points first to "la energía potencial", the nearer feminine noun; the English asks for the second derivative (pronoun rule).

**E26.** Where: `src/ch00_02_solutions.tex:53`. Class B. Severity should-fix.
Now: `la mitad de deprisa que en el cilindro`
Proposed: `la mitad que en el cilindro`
Reason: "la mitad de deprisa" is not idiomatic; the rate is already named by "a razón de".

### Section 0.3

**E27.** Where: `src/ch00_03.tex:26–27` (two replacements). Class B. Severity should-fix.
Now: `Cuando el intermedio se consume con` and `mucha más facilidad de la que se forma,`
Proposed: `Cuando el intermedio se consume` and `mucho más fácilmente de lo que se forma,`
Reason: "con más facilidad de la que se forma" lacks the noun of the comparison in the second clause; the adverbial comparative is grammatical.

**E28.** Where: `src/ch00_03.tex:43`. Class C. Severity suggestion.
Now: `\textit{Una lectura frecuente de una aproximación es que se trata de un error, algo que un cálculo`
Proposed: `\textit{Es frecuente entender una aproximación como un error, algo que un cálculo`
Reason: "Una lectura frecuente de una aproximación es que" is a literal noun phrase.

**E29.** Where: `src/ch00_03.tex:45`. Class C. Severity suggestion.
Now: `espera ser corregido, sino`
Proposed: `haya que corregir, sino`
Reason: "un error que espera ser corregido" calques "waiting to be fixed".

**E30.** Where: `src/ch00_03.tex:104`. Class C. Severity suggestion.
Now: `la calma de las olas.`
Proposed: `cómo calmar las olas.`
Reason: "la calma de las olas" names the calmness (a state), not the calming (the action) that the English names.

**E31.** Where: `src/ch00_03.tex:116–117` (two replacements). Class C. Severity should-fix.
Now: `La película que justo` and `detenía su movimiento tenía`
Proposed: `La película que apenas bastaba para` and `detener su movimiento tenía`
Reason: "que justo detenía" calques "that just stopped"; the English means the film barely enough to stop the motion.

**E32.** Where: `src/ch00_03.tex:131`. Class A. Severity suggestion.
Now: `hizo traducir su carta y la publicó en`
Proposed: `hizo traducir su carta y publicarla en`
Reason: the English "had her letter translated and printed" puts both under "had"; "la publicó" makes Rayleigh the publisher.

**E33.** Where: `src/ch00_03.tex:138`. Class A. Severity should-fix.
Now: `acotamos el trabajo de un gas que se expande entre dos rectángulos antes de evaluar la integral, y`
Proposed: `acotamos entre dos rectángulos el trabajo de un gas que se expande, antes de evaluar la integral, y`
Reason: "un gas que se expande entre dos rectángulos" makes the rectangles the place of the expansion; the bounds belong to the work (R43f).

**E34.** Where: `src/ch00_03.tex:152–153` (two replacements). Class C. Severity should-fix.
Now: `(\SI{\val{s03-fe-dist}}{\kilo\metre}) de la explosión` and `y, a partir de lo lejos que la onda expansiva desplazó`
Proposed: `(\SI{\val{s03-fe-dist}}{\kilo\metre}) de la explosión.` and `A partir de lo lejos que la onda expansiva desplazó`
Reason: one sentence of about 55 words; OS asked for the same split in the German Fermi sentence (P3).

**E35.** Where: `src/ch00_03.tex:178`. Class B. Severity should-fix.
Now: `así que la pulverización fina se seca mucho antes que la gota única.`
Proposed: `así que las gotitas se secan mucho antes que la gota única.`
Reason: "pulverización" is the act of spraying (R40: name the object); the droplets are what dry.

**E36.** Where: `src/ch00_03.tex:234–235` (two replacements). Class C. Severity should-fix.
Now: `actúa una fuerza que la hace` and `volver, proporcional a $\sin\theta$.`
Proposed: `actúa una fuerza recuperadora` and `proporcional a $\sin\theta$.`
Reason: the trailing ", proporcional a sen θ" sits after a clause with its own clitic (OS P4 pattern); "fuerza recuperadora" is the term the paragraph uses three lines later.

**E37.** Where: `src/ch00_03.tex:315–316` (two replacements). Class C. Severity should-fix.
Now: `La exponencial es ella` and `misma una aproximación, porque`
Proposed: `La propia exponencial es` and `una aproximación, porque`
Reason: "es ella misma" calques "is itself"; same pattern as E18.

**E38.** Where: `src/ch00_03.tex:319`. Class C. Severity suggestion.
Now: `la misma recta es mucho menos indulgente`
Proposed: `la misma recta es mucho menos tolerante`
Reason: "indulgente" for a straight line is a literal "forgiving".

**E39.** Where: `src/ch00_03.tex:321`. Class C. Severity should-fix.
Now: `altitud que da es correcta dentro de un \val{s03-onepct}\,\%`
Proposed: `altitud que da tiene un error menor que el \val{s03-onepct}\,\%`
Reason: "correcta dentro de un 1 %" calques "good to 1%".

**E40.** Where: `src/ch00_03_practice.tex:19–20` (two replacements). Class A. Severity should-fix.
Now: `comprobar su aritmética` and `que publicó; su resultado es fiable hasta unas dos.`
Proposed: `comprobar la aritmética de Rayleigh` and `que publicó; ese resultado solo tiene unas dos cifras fiables.`
Reason: in an exercise in *usted*, "su aritmética" and "su resultado" read first as the student's; the English means Rayleigh's. "fiable hasta unas dos" also leaves "cifras" to guess.

**E41.** Where: `strings/ch00_03.py:55` (s03-fig-alt). Class B. Severity suggestion.
Now: `"Gráfica de la presión del aire según la altitud: `
Proposed: `"Gráfica de la presión del aire en función de la altitud: `
Reason: glossary §5 pattern "Gráfica de X en función de Y"; the alt text stays under 150 characters (147).

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 7 | 1 | 8 |
| B language or term | 0 | 7 | 6 | 13 |
| C fluency | 0 | 10 | 10 | 20 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **0** | **24** | **17** | **41** |

Paragraphs (prose paragraphs, captions, practice items, solutions, figure texts): about 24 of about 135 have at least
one should-fix (about 18 %).

Not flagged (checked and correct): every `\val`, equation, label, cross-reference ("la sección 0.2", "ec." only in
parentheses), figure and box; *usted* in every practice item, Ahora usted and challenge, *nosotros* in the text, no
*tú/vos/vosotros*; R38 (a)/(b) words absent (*asumir, rango, evidencia, tasa, remover, actualmente, eventualmente*);
term-base forms (semivida with *tiempo de vida media* named once at its first use, logaritmo natural with *neperiano*
once, joule/julio and watt/vatio once at their first use, entorno, constante de desintegración, cifras significativas,
ordenada en el origen, gráfica semilogarítmica, intermedio, cociente); R43d phrasings ("en un factor de", "¿en qué
factor…?", "vale X veces la inferior", "un 20 % mayor", "la décima parte"); R17 percent spacing; R26 quotation marks;
R27 serial comma; R28 rayas; R45 rms explained once; R46 *sen* in print; R59b/R59d `\en{}` on *root mean square*,
*Nature*, *U.S. Standard Atmosphere*; dates (R23); R59e (miles with km; acre with m² in the opener, the example and
P0.15); the long descriptions say what the English ones say, number for number, with the R43d commas between value
and position; CSV headings and HTML table headers in Spanish.

## Verdict

To a Spanish-speaking physical chemistry professor the chapter reads as correct, mostly fluent university Spanish in the
right register; the term base and the quantitative phrasings of R43d are followed with care. The meaning is the
English one: no number, sign, condition or held-fixed quantity changed. The should-fix flags are a misidentified
referent or attachment in six places (E1, E3, E5, E25, E33, E40), one weakened mathematical word (E15), and English
sentence shapes ("ella misma" for "itself", trailing appositions, a 55-word Fermi sentence, a few calqued
collocations).

## For OS (at most 5)

1. E6: *volt* and *ampere* (SI names, by analogy with OS 9) next to *electronvoltio*; no term-base row. Either
   *voltio/amperio* or *volt/ampere* with *electronvolt* (the S14-4 question again).
2. E23: "días recíprocos", "horas recíprocas", "tiempo recíproco" follow the open term-base row "centímetros recíprocos";
   no Spanish source found for the time units. The native reviewer could decide "inverso de" or the symbol.
3. E2: whether OS's German point P2 ("two semesters of calculus") applies to the Spanish edition.
4. Doubtful wording, weak evidence: "semivida sérica" (search found no Spanish use; Spanish drug data sheets write
   "semivida de eliminación" or "semivida plasmática"; the English says "serum half-life", so the wording is kept);
   for the pendulum OpenStax es (Física universitaria 1, §15.4) writes "fuerza restauradora"; "fuerza recuperadora" is
   the usual Spanish (Spain) form (memory): both are understood, no flag.

## Source wording? (R43c, for the English 2.2 candidate list)

1. `book/src/ch00_02.tex:99`: "The fourth is the second with $x$ replaced by 1": the second rule needs $x\to1$ **and**
   $y\to x$ (the translator's `english_issues.md` item 1; confirmed).
2. `book/src/ch00_opener.tex:3–4`: "a film about 2.5 nm thick, an estimate of the length of a molecule": the apposition
   names the film as the estimate; "a film thickness of about 2.5 nm, an estimate …" would be exact (E1).
3. `book/src/ch00_03.tex:126–127`: "we bounded the work of an expanding gas between two rectangles": the phrase can
   attach to "expanding"; "we bounded between two rectangles the work of …" or "placed the work … between" (E33).
