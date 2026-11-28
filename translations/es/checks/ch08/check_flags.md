# Spanish chapter check, Chapter 8 (check_flags.md)

- **Checker:** Spanish chapter checker (role `translations/es/agents/checker_es.md` v1), a fresh agent, not the
  translator. Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date and time:** 2026-11-24T22:35 ET (`sh pilot/now_et.sh`).
- **Rules read in full:** CLAUDE.md; `spec/estilo_es.md` 0.4; `spec/termbase_es_book.md` 0.3 (sections A, B, C, F, G
  read; D–E scanned for Chapter 8 terms; every "[once: yes]" equivalent extracted by script); `spec/strings_glossary_es.md`
  0.3; `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3–P5. Rules set tonight by the orchestrator: *balanceada*,
  *densidad molar*, *concentración molar*, *tendencia a escapar*; *rapidez* never names a rate; Δ symbols masculine;
  gas names in words in alt texts.
- **Files read:** `book/src/ch08_*` (13 files, English 2.1, commit 0130b9a0) against `translations/es/src/ch08_*`
  (13 files); `translations/es/strings/ch08_0{1,2,3,4}.py` (every key against its Spanish); the generated texts
  `build/compute/out/ch08_0*_es.tex`; the translator's notes `checks/ch08/{notes,terms_new,titles,english_issues}.md`.
- **Build checked:** `translations/es/es_tr08.pdf` (2026-11-24 22:17 ET) and `build/html_es_tr08/` (22:22 ET), both
  newer than every source (latest `src/ch08_02.tex`, 22:13 ET), so no rebuild. PDF text by `pdftotext -layout`; HTML
  alt texts, `<details>` long descriptions and data-table headers read from the pages.

## Mechanical results

- **Gate `es_tr08`** (evidence in `build/gate/es_tr08/`): veraPDF PDF/UA-2 PASS; axe 0 violations; reflow FAIL 0,
  OVERHANG 0, OK-SCROLL 3 (tables in focusable scroll containers); `fallbacks.txt` empty; labels 71 compared, 0 differ.
- **`numbers_es.py`:** 13 Chapter 8 files, 0 with problems; `\val` counts equal the English (opener 5, 8.1 176/39/124,
  8.2 124/24/84, 8.3 206/28/143, 8.4 193/31/99). The 7 problem files the tool reports book-wide are other chapters.
- **`english_left.py es_tr08.pdf build/html_es_tr08 --allow checks/english_allow.txt`:** 0 hits, 0 allowed.
- **`collisions_es.py es_tr08.pdf`:** 3 candidates, all false hits: tick labels of Figure 8.5 ("600 K 700 K",
  "800 K 1000"), not text.
- **Structure:** same labels, equations, figures, tables, boxes, practice items and solutions as the English, in the
  English order (labels script 0 differ; all `\ref`/`\eqref`/`\val` keys present).
- **HTML:** interface words Spanish ("Descripción detallada y datos", "Contenido del libro"); every data-table header
  Spanish; alt texts as in the strings modules.
- **Equivalents named once (R11):** Chapter 8 names *constante de disociación ácida* (8.3), *tampón* and *solución
  reguladora* (8.3), *proceso de Haber* (8.4), *recirculación* (8.4), each at its `\term` and none earlier in
  `src/ch0[0-7]_*.tex` (grep): correct. *K*<sub>ps</sub> named once at 8.3 as §6a asks. Equivalents of earlier rows used
  as plain words: *cambio de fase* (named in 6.1), *disolución* (named in 7.1, here as "dissolution"), *émbolo*
  (piston row), *rapidez* (rate row, named in 10.1), *rendimiento* (efficiency row, named in 4.3, here "yield"):
  E10–E14. *razón* appears only as "reason" (*razón de ser*, *la razón por la que*), *ajustada* only as "fitted"
  (term-base note): not flagged.
- **Register:** *nosotros* in running text, *usted* in every exercise, Ahora usted and Método; no *tú*, *vos* or
  *vosotros*. No R38 class (a) or (b) word. *balanceada* used (8.3); *densidad molar*, *concentración molar*,
  *tendencia a escapar* do not occur.

## Flags

Line numbers are those of the Spanish file. Where a flag has several Now/Proposed pairs, each Now is unique in its file.

### A. Fidelity

**E1** · `translations/es/src/ch08_04.tex:224` · A · should-fix
- Now: `sube de forma continua desde cero`
- Proposed: `crece de forma monótona desde cero`
- Reason: English "rises steadily" (monotonically) is what makes Q − K change sign exactly once; "continua" states
  continuity, which does not.

**E2** · `translations/es/src/ch08_01_solutions.tex:87-88` · A · suggestion
- Now: `multiplica el cociente de reacción por el factor \val{s81-e5-a} cuando`
- Proposed: `cambia el cociente de reacción en el factor \val{s81-e5-a} cuando`
- Now (2): `la ecuación, y por el factor $a^{|\nu_\mathrm{C}|}$ en general`
- Proposed (2): `la ecuación, y en el factor $a^{|\nu_\mathrm{C}|}$ en general`
- Reason: English "changes the reaction quotient by the factor"; whether Q is multiplied or divided depends on the side
  graphite stands on, so "multiplica" asserts a direction the English leaves open.

**E3** · `translations/es/strings/ch08_02.py:59` (s82-fig-long) · A · should-fix
- Now: `calculada con la entalpía de reacción constante de #19 kelvin,`
- Proposed: `calculada con la entalpía de reacción a #19 kelvin, tomada como constante,`
- Reason: read aloud, "constante de 298.15 kelvin" names a "constant of 298 K"; the English means the reaction
  enthalpy at 298 K, held constant.

### B. Spanish and terms

**E4** · `translations/es/strings/ch08_03.py:52, 66` (s83-f1-alt, s83-f1-long) · B · should-fix
- Now: `se cruzan en un medio a pH #0;`
- Proposed: `valen un medio a pH #0;`
- Now (2): `Las dos se cruzan en un medio a pH #5`
- Proposed (2): `Las dos se cruzan en el valor un medio a pH #5`
- Now (3): `con una línea punteada horizontal en un medio.`
- Proposed (3): `con una línea punteada horizontal en el valor un medio.`
- Reason: spoken by a screen reader, "se cruzan en un medio" is "cross in a medium"; the caption already writes "una
  fracción de un medio". New alt text 149 characters.

**E5** · `translations/es/strings/ch08_04.py:61` (s84-fig-long) · B · should-fix
- Now: `suben desde cerca de cero a #6 bar.`
- Proposed: `parten de casi cero, en #6 bar, y suben.`
- Reason: R43d: "desde cerca de cero a 1 bar" is heard as a range "from zero to 1 bar".

**E6** · `translations/es/strings/ch08_03.py:76-77` (s83-f2-long) · B · should-fix
- Now: `que va de #2 elevado a menos #3 a #4 elevado a menos #5`
- Proposed: `que va desde #2 elevado a menos #3 hasta #4 elevado a menos #5`
- Now (2): `en cero sal añadida`
- Proposed (2): `en el punto sin sal añadida`
- Reason: "elevado a menos 8 a 10 elevado a…" runs the exponent's *a* into the range's *a* (R43d); "en cero sal
  añadida" is not Spanish.

**E7** · `translations/es/strings/ch08_01.py:45` (s81-fig-alt) · B · should-fix
- Now: `Dos gráficas frente al grado de avance del N2O4 que forma NO2: la energía libre de Gibbs baja a un mínimo en #0 mol, donde su pendiente pasa por cero.`
- Proposed: `Dos gráficas frente al grado de avance de la disociación del tetraóxido de dinitrógeno: la energía libre de Gibbs es mínima en #0 mol, con pendiente nula.`
- Reason: tonight's rule, gas names in words in alt texts; 156 characters (runner limit 160).

**E8** · `translations/es/strings/ch08_02.py:57` (s82-fig-long) · B · should-fix
- Now: `de la constante de equilibrio K de N2 + #8 H2 para dar #9 NH3, de #10 a #11.`
- Proposed: `de la constante de equilibrio K de la síntesis del amoníaco, en la que #8 moles de hidrógeno por mol de nitrógeno dan #9 moles de amoníaco, de #10 a #11.`
- Reason: gas names in words in texts read aloud ("N2 + 3 H2" is spoken letter by letter).

**E9** · `translations/es/strings/ch08_03.py:72` (s83-f2-alt) · B · should-fix
- Now: `Gráfica de la molalidad de Ag+ libre sobre AgCl`
- Proposed: `Gráfica de la molalidad del ion plata libre sobre AgCl`
- Reason: the English alt says "silver-ion"; "Ag+" is spoken "A g más". 156 characters.

**E10** · `translations/es/src/ch08_01.tex:391` · B · should-fix
- Now: `no con qué rapidez llega allí`
- Proposed: `no a qué velocidad llega allí`
- Reason: tonight's rule: *rapidez* never names a rate (named once as the Mexican equivalent in 10.1).

**E11** · `translations/es/src/ch08_02.tex:209` · B · should-fix
- Now: `determina con qué rapidez se acerca el gas`
- Proposed: `determina a qué velocidad se acerca el gas`
- Reason: as E10.

**E12** · `translations/es/src/ch08_01.tex:475` · B · should-fix
- Now: `Un cambio de fase es el equilibrio heterogéneo`
- Proposed: `Una transición de fase es el equilibrio heterogéneo`
- Reason: *cambio de fase* is the equivalent named once in 6.1 ("transición de fase (también cambio de fase)"); used
  again as a plain word.

**E13** · `translations/es/src/ch08_03.tex:291` · B · should-fix
- Now: `en la disolución de la sal son`
- Proposed: `al disolverse la sal son`
- Reason: *disolución* is the equivalent of *solución* named once in 7.1; here it means "dissolution", and a reader in
  Spain reads "in the salt's solution".

**E14** · `translations/es/src/ch08_02.tex:116` · B · should-fix
- Now: `el gas está más oscuro después de empujar el émbolo que`
- Proposed: `el gas está más oscuro después de comprimirlo que`
- Reason: *émbolo* is the approved equivalent of *pistón* (named once); the translator used it for the syringe plunger
  (notes.md item 8). The proposal keeps the English "after the push" without the word.

**E15** · `translations/es/src/ch08_04.tex:368, 390, 406, 463` · B · suggestion (for OS)
- Now: `el rendimiento de hidrógeno`, `parte del rendimiento que cuesta`, `Se acumulan en el circuito y reducen el`, `un rendimiento preciso`
- Proposed: no change; a scope note in the efficiency row ("*rendimiento* = yield of a reaction is fine")
- Reason: *rendimiento* is the equivalent of *eficiencia* named once in 4.3, but here it is the chemical yield, for which
  it is the only usual Spanish word, like the *celda* scope note.

**E16–E34. Δ symbols masculine** (tonight's rule) · B · should-fix each

| id | Where | Now | Proposed |
| --- | --- | --- | --- |
| E16 | `src/ch08_01.tex:64` | `es, por lo tanto, la misma $\Delta_\mathrm{r}G^\circ$ que la ecuación` | `es, por lo tanto, el mismo $\Delta_\mathrm{r}G^\circ$ que la ecuación` |
| E17 | `src/ch08_01_practice.tex:4` | `Por positiva que sea su` | `Por positivo que sea su` |
| E18 | `src/ch08_01_solutions.tex:43` | `que es la $\Delta_\mathrm{f}G^\circ$ del amoníaco` | `que es el $\Delta_\mathrm{f}G^\circ$ del amoníaco` |
| E19 | `src/ch08_02.tex:52` | `y vuelve negativa $\Delta_\mathrm{r}G$` | `y vuelve negativo $\Delta_\mathrm{r}G$` |
| E20 | `src/ch08_02.tex:111` | `$\Delta_\mathrm{r}G$ es negativa y se forma amoníaco` | `$\Delta_\mathrm{r}G$ es negativo y se forma amoníaco` |
| E21 | `src/ch08_02.tex:367-368` | `{sec-ch05-gtp}, la` (end of 367) and `$\Delta_\mathrm{r}G^\circ$ tabulada es` (368) | `{sec-ch05-gtp}, el` and `$\Delta_\mathrm{r}G^\circ$ tabulado es` |
| E22 | `src/ch08_02_practice.tex:29` | `Calcule la $\Delta_\mathrm{r}H^\circ$ media en` | `Calcule el $\Delta_\mathrm{r}H^\circ$ medio en` |
| E23 | `src/ch08_02_practice.tex:36` | `tomada como constante, use la` | `tomado como constante, use la` |
| E24 | `src/ch08_02_practice.tex:55` | `y una $\Delta_\mathrm{r}H^\circ$ constante` | `y un $\Delta_\mathrm{r}H^\circ$ constante` |
| E25 | `src/ch08_03.tex:64` | `y con ella el p$K_\mathrm{a}$` | `y con él el p$K_\mathrm{a}$` |
| E26 | `src/ch08_03.tex:76` | `de modo que la $\Delta_\mathrm{r}G^\circ$ que se obtiene es la medible` | `de modo que el $\Delta_\mathrm{r}G^\circ$ que se obtiene es el medible` |
| E27 | `src/ch08_03.tex:100` | `aporta casi toda la` | `aporta casi todo el` |
| E28 | `src/ch08_03.tex:101-102` | `la $\Delta_\mathrm{r}H^\circ$ medida es incluso` and `ligeramente negativa,` | `el $\Delta_\mathrm{r}H^\circ$ medido es incluso` and `ligeramente negativo,` |
| E29 | `src/ch08_03.tex:103` | `es toda su` | `es todo su` |
| E30 | `src/ch08_03.tex:499` | `que junto con la` | `que junto con el` |
| E31 | `src/ch08_03_practice.tex:32` | `con $\Delta_\mathrm{r}H^\circ$ tomada como constante` | `con $\Delta_\mathrm{r}H^\circ$ tomado como constante` |
| E32 | `src/ch08_03_practice.tex:48` | `variación de la $\Delta_\mathrm{r}G'$ de la hidrólisis` | `variación del $\Delta_\mathrm{r}G'$ de la hidrólisis` |
| E33 | `src/ch08_03_practice.tex:52` | `con la $\Delta_\mathrm{r}G'$ obtenida` | `con el $\Delta_\mathrm{r}G'$ obtenido` |
| E34 | `src/ch08_03_solutions.tex:20` | `mayor p$K_\mathrm{a}$ y la` | `mayor p$K_\mathrm{a}$ y el` |

(Paths relative to `translations/es/`.) Reason for all: the article, pronoun or adjective agrees with *energía* or
*entalpía* instead of the masculine Δ symbol.

**E35** · `translations/es/src/ch08_03_solutions.tex:6` · B · error
- Now: `los iones del propio agua`
- Proposed: `los iones de la propia agua`
- Reason: *agua* is feminine (el agua, la propia agua).

**E36** · `translations/es/src/ch08_01_solutions.tex:42` · B · should-fix
- Now: `(c) Dividirla por la mitad reduce`
- Proposed: `(c) Tomar la mitad de la ecuación reduce`
- Reason: in a calculation "dividir por la mitad" reads as dividing by 1/2 (doubling); the English is "halving".

**E37** · `translations/es/src/ch08_04.tex:221` · B · should-fix
- Now: `dividiendo por la mitad un intervalo`
- Proposed: `reduciendo a la mitad un intervalo`
- Reason: as E36.

**E38** · `translations/es/src/ch08_04.tex:240` · B · should-fix
- Now: `divide el intervalo por la mitad`
- Proposed: `reduce el intervalo a la mitad`
- Reason: as E36; the same sentence goes on with "lo dividen por $2^n$", which stays.

**E39** · `translations/es/src/ch08_01.tex:414` · B · should-fix
- Now: `pero crece a las \val{s81-hb-plo}--\SI{\val{s81-hb-phi}}{\bar} de un`
- Proposed: `pero crece a presiones de entre \val{s81-hb-plo} y \SI{\val{s81-hb-phi}}{\bar}, como las de un`
- Reason: *bar* is masculine ("a las … bar" agrees with nothing), and R20 wants "entre … y …" for a range in prose.

**E40** · `translations/es/src/ch08_04.tex:387-388` · B · should-fix
- Now: `funciona a \val{s84-tlo}--\SI{\val{s84-thi}}{\degreeCelsius}`
- Proposed: `funciona entre \val{s84-tlo} y \SI{\val{s84-thi}}{\degreeCelsius}`
- Now (2): `y a \val{s84-plo}--\SI{\val{s84-phi}}{\bar}, sobre`
- Proposed (2): `y entre \val{s84-plo} y \SI{\val{s84-phi}}{\bar}, sobre`
- Reason: R20, ranges in prose in words; the kelvin range in parentheses keeps its en dash.

**E41** · `translations/es/src/ch08_02.tex:344-345` · B · should-fix
- Now: `pequeña capacidad calorífica de reacción lleva $\Delta_\mathrm{r}H^\circ$ solo de`
- Proposed: `pequeña capacidad calorífica de reacción lleva $\Delta_\mathrm{r}H^\circ$ solo desde`
- Now (2): `\SI{\val{s82-w-T250}}{\kelvin}, a`
- Proposed (2): `\SI{\val{s82-w-T250}}{\kelvin}, hasta`
- Reason: "de 55 kJ/mol, a 250 K, a 57 kJ/mol, a 400 K" stacks four *a*/*de* and reads as a list of ranges;
  "desde …, a 250 K, hasta …, a 400 K" (the R43d pattern).

**E42** · `translations/es/src/ch08_02.tex:394` · B · should-fix
- Now: `Kirchhoff lleva de`
- Proposed: `Kirchhoff lleva desde`
- Now (2): `a temperatura ambiente, a`
- Proposed (2): `a temperatura ambiente, hasta`
- Reason: as E41.

**E43** · `translations/es/src/ch08_04.tex:269-270` · B · should-fix
- Now: `la fracción de amoníaco baja de`
- Proposed: `la fracción de amoníaco baja desde`
- Now (2): `\SI{\val{s84-fT1}}{\kelvin}, a \val{s84-f-y800-200}`
- Proposed (2): `\SI{\val{s84-fT1}}{\kelvin}, hasta \val{s84-f-y800-200}`
- Reason: as E41.

**E44** · `translations/es/src/ch08_04.tex:377-378` · B · should-fix
- Now: `$K_1$ sube de`
- Proposed: `$K_1$ sube desde`
- Now (2): `\SI{\val{s84-r-Tlo}}{\kelvin}, a`
- Proposed (2): `\SI{\val{s84-r-Tlo}}{\kelvin}, hasta`
- Reason: as E41.

**E45** · `translations/es/src/ch08_03.tex:353` · B · should-fix
- Now: `menor que en agua pura: la de agua pura dividida por aproximadamente \val{s83-we-fall}`
- Proposed: `menor que en agua pura en un factor de aproximadamente \val{s83-we-fall}`
- Reason: R43d form for "lower … by a factor of"; the colon clause repeats "agua pura" and reads as a correction.

**E46** · `translations/es/src/ch08_03_solutions.tex:77-78` · B · should-fix
- Now: `: la de agua pura dividida`
- Proposed: `, menor que en agua pura en un factor de`
- Now (2): `por aproximadamente \val{s83-ws-fall}.`
- Proposed (2): `aproximadamente \val{s83-ws-fall}.`
- Reason: as E45 (English "lower than in pure water by a factor of about").

**E47** · `translations/es/src/ch08_03.tex:356` · B · should-fix
- Now: `también enlaza la plata en los complejos`
- Proposed: `también se une a la plata en los complejos`
- Reason: R43e: *enlazar la plata* calques "binds silver"; Spanish chemists say *se une a*.

**E48** · `translations/es/src/ch08_04_solutions.tex:106-107` · B · should-fix
- Now: `la ecuación de tercer grado es negativa en`
- Proposed: `el polinomio de tercer grado es negativo en`
- Now (2): `(agua pura) y positiva en`
- Proposed (2): `(agua pura) y positivo en`
- Reason: an equation has no sign; the English "cubic" here is the polynomial (R43g).

**E49** · `translations/es/src/ch08_02.tex:248` · B · should-fix
- Now: `($\ln 2$ dividido por un \val{s82-t-n298}`
- Proposed: `($\ln 2$ dividido por \val{s82-t-n298}`
- Reason: "dividido por un 2.9 %" puts the percent article inside a division.

**E50** · D/B · suggestion · typed feature names (§9: "from `strings_es.py`, never typed")
- `src/ch08_01.tex:382` Now `“Ahora usted”` → Proposed `“\opchemesYourTurn”`
- `src/ch08_02.tex:401` Now `del ejemplo breve` → Proposed `del “\opchemesQuickExample”`
- `src/ch08_02_practice.tex:47` Now `recuadro “Idea errónea frecuente”` → Proposed `recuadro “\opchemesCommonMisconception”`
- `src/ch08_03_practice.tex:53` Now `recuadro “Idea errónea frecuente”` → Proposed `recuadro “\opchemesCommonMisconception”`
- `src/ch08_03_practice.tex:65` Now `recuadro “En la práctica”` → Proposed `recuadro “\opchemesInPractice”`
- Reason: the typed names match `strings_es.py` today but go stale if a name changes; 5.3 already uses the macro.
  (Apply E54 first in `ch08_03_practice.tex`.)

### C. Fluency

**E51** · `translations/es/src/ch08_01.tex:9` · C · should-fix
- Now: `Un tubo de vidrio cerrado con tetraóxido de dinitrógeno`
- Proposed: `Un tubo de vidrio cerrado que contiene tetraóxido de dinitrógeno`
- Reason: "cerrado con N2O4" reads first as "sealed with dinitrogen tetroxide".

**E52** · `translations/es/src/ch08_01.tex:74, 92` · C · should-fix (R43f)
- Now: `En consecuencia, la mezcla lleva la curva por debajo de la recta`
- Proposed: `En consecuencia, el término de mezcla lleva la curva por debajo de la recta`
- Now (2): `La mezcla lleva la energía libre de Gibbs de un gas reaccionante`
- Proposed (2): `El término de mezcla lleva la energía libre de Gibbs de un gas reaccionante`
- Reason: English "Mixing pulls"; *la mezcla* also means "the mixture" in the same paragraph ("toda mezcla intermedia")
  and in the caption ("para la mezcla"), so the sentence reads "the mixture pulls the curve down".

**E53** · `translations/es/src/ch08_03.tex:305` · C · should-fix (pronoun rule)
- Now: `Las sales disueltas distintas del AgCl cambian su solubilidad`
- Proposed: `Otras sales disueltas cambian la solubilidad del AgCl`
- Reason: *su* can point to the added salts or to AgCl; the English means AgCl's solubility.

**E54** · `translations/es/src/ch08_03_practice.tex:63-66` · C · should-fix
- Now: `Suponga que un ácido fuerte aporta`
- Proposed: `Suponga que un ácido fuerte aporta al plasma del recuadro “En la práctica” de la sección~\ref{sec-ch08-solution}`
- Now (2): `y forman dióxido de carbono disuelto, al plasma del recuadro “En la práctica” de la`
- Proposed (2): `y forman dióxido de carbono disuelto.`
- Now (3): `sección~\ref{sec-ch08-solution}. No tenga`
- Proposed (3): `No tenga`
- Reason: the object of *aporta* comes three lines after the verb, behind a relative clause (English order); the
  sentence reads "… forman dióxido de carbono disuelto, al plasma …".

**E55** · `translations/es/src/ch08_02.tex:272` · C · should-fix
- Now: `$T$, el calentamiento desplaza a lo largo de esa recta hacia valores menores de $\ln K$. Leído en`
- Proposed: `$T$, al calentar nos desplazamos a lo largo de esa recta hacia valores menores de $\ln K$. En`
- Reason: *desplaza* lacks its object, and *Leído* (masculine singular) agrees with nothing in "las constantes … dan".

**E56** · `translations/es/src/ch08_02_solutions.tex:125` · C · should-fix (pronoun rule)
- Now: `de $Q$, que reduce a la mitad en el instante de la expansión`
- Proposed: `de $Q$, al que reduce a la mitad en el instante de la expansión`
- Reason: "Q, que reduce a la mitad" reads as "Q, which halves (something)"; the expansion halves Q.

**E57** · `translations/es/src/ch08_04.tex:459-460` · C · should-fix (pronoun rule)
- Now: `es el tipo de molécula que peor describe la`
- Proposed: `es el tipo de molécula que la`
- Now (2): `ecuación de van der Waals (sección~\ref{sec-ch01-vdw})`
- Proposed (2): `ecuación de van der Waals describe peor (sección~\ref{sec-ch01-vdw})`
- Reason: with the subject after the verb, "que peor describe la ecuación" also reads "the molecule that describes the
  equation worst".

**E58** · `translations/es/src/ch08_03.tex:109` · C · should-fix
- Now: `\SI{\val{s83-nh-dH}}{\kilo\joule\per\mole}$ de su`
- Proposed: `\SI{\val{s83-nh-dH}}{\kilo\joule\per\mole}$ de un total de`
- Reason: "tiene ΔrH° = 52 kJ/mol de su ΔrG° = 53 kJ/mol" is not Spanish; the proposal states the English meaning
  (R43c; the English wording is on the source list below).

**E59** · `translations/es/src/ch08_04.tex:401` · C · should-fix
- Now: `se devuelven al reactor, un \term{reciclado} (también recirculación) que acaba por`
- Proposed: `se devuelven al reactor. Este \term{reciclado} (también recirculación) acaba por`
- Reason: an apposition to a whole clause ("…, un reciclado que…") is an English trailing apposition.

**E60** · `translations/es/src/ch08_04_solutions.tex:111` · C · should-fix
- Now: `tanto como ion hidróxido hay,`
- Proposed: `tanto como el ion hidróxido presente,`
- Reason: verb-final word order copied from "as much as there is hydroxide ion".

**E61** · `translations/es/src/ch08_03.tex:5` · C · should-fix
- Now: `del ATP se deducen todos de $\Delta_\mathrm{r}G^\circ=-RT\ln K$`
- Proposed: `del ATP se deducen todos de la relación $\Delta_\mathrm{r}G^\circ=-RT\ln K$`
- Reason: "escrita con actividades" otherwise agrees with the Δ symbol (feminine, against tonight's rule).

**E62** · `translations/es/src/ch08_02.tex:204-205` · C · suggestion
- Now: `podría introducirse y retirarse por turnos`
- Proposed: `podría introducirse alternativamente en`
- Now (2): `de un recipiente cerrado con gas de síntesis de amoníaco, y la presión`
- Proposed (2): `un recipiente cerrado que contiene gas de síntesis de amoníaco y retirarse de él, y la presión`
- Reason: *por turnos* is said of people taking turns; "cerrado con gas" as E51.

**E63** · `translations/es/src/ch08_02.tex:136` · C · suggestion
- Now: `composición, que responde la`
- Proposed: `composición, a la que responde la`
- Reason: *responder a una cuestión*; the bare relative also lets *que* read as the subject.

**E64** · `translations/es/src/ch08_02_solutions.tex:108` · C · suggestion
- Now: `pequeño unos \SI{\val{s82-p2-dT}}{\kelvin} antes.`
- Proposed: `pequeño a una temperatura unos \SI{\val{s82-p2-dT}}{\kelvin} más baja.`
- Reason: "earlier" on a temperature axis; *antes* reads as time.

**E65** · `translations/es/src/ch08_04.tex:243` · C · suggestion
- Now: `finura de la que justifican`
- Proposed: `precisión de la que justifican`
- Reason: *finura* is literal for "more finely".

**E66** · `translations/es/src/ch08_04_practice.tex:43` · C · suggestion
- Now: `sobre un catalizador sobre el que`
- Proposed: `sobre un catalizador en el que`
- Reason: *sobre … sobre* repetition (P5).

**E67** · `translations/es/src/ch08_03.tex:309` · C · suggestion
- Now: `En la imagen de la sección`
- Proposed: `En el modelo de la sección`
- Reason: "picture" of the Debye–Hückel model; *imagen* is literal.

### E. Doubtful wording (free sources)

- *constante de basicidad* (K<sub>b</sub>): used by Universitat de València acid–base notes and Andalusian and PAU
  problem sets (search 2026-11-24); fine. Term-base row proposed by the translator (terms_new.md).
- *intervalo de amortiguación* (buffer range): UNAM Facultad de Química course materials (amyd.quimica.unam.mx) use
  amortiguamiento ranges "pKa ± 1"; the exact phrase appears in UNAM resource titles in the search; fine.
- *reactor de síntesis (de amoníaco)* for "converter": no Spanish teaching source found in one search (only patents in
  English); absence is weak evidence. The translator's choice (notes.md 1) reads naturally; for the native reviewer.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 2 | 1 | 3 |
| B language or term | 1 | 44 | 2 | 47 |
| C fluency | 0 | 11 | 6 | 17 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **1** | **57** | **9** | **67** |

(E50, typed feature names, is counted under B suggestion; E16–E34 count as 19 flags.) Paragraphs and items with at
least one should-fix: about 48 of 231 units (prose paragraphs, practice items, solutions) plus 6 of 8 figure texts,
about 22 %; without the 19 Δ-gender flags, about 14 %.

## Verdict

The chapter reads as fluent, correct university Spanish, and its meaning is the English one: no number, sign,
condition, held-fixed quantity or distinction (reaction Gibbs energy against its standard value, K against Q, K_x
against K, rate against equilibrium) was changed; mechanics are clean (0 English, 0 number problems, structure equal).
What a Spanish-speaking professor would mark are the feminine Δ agreements (19), the rule words *rapidez*, *cambio de
fase*, *disolución* and *émbolo*, a few calques and far referents, and figure texts that read badly aloud.

## For OS (at most 5)

1. *rendimiento* for chemical yield (E15): add a scope note to the efficiency row, as for *celda*; no text change.
2. *émbolo* for a syringe plunger (E14): if OS prefers a scope note instead ("émbolo de una jeringa"), E14 falls away.
3. Gas names in words in long descriptions (E8): the rule is stated for alt texts; I applied it to the long description
   too, because both are spoken. Confirm the scope.
4. "converter" = *reactor de síntesis* (notes.md 1) and "ICE table" = *tabla ICE*: plausible, no source found; native
   reviewer.

## Source wording? (English 2.1, for the 2.2 candidate list; R43c)

1. `book/src/ch08_03.tex:106-108`: "has ΔrH° = 52 kJ/mol of its ΔrG° = 53 kJ/mol" reads loosely (also the translator's
   english_issues.md 1); e.g. "whose ΔrH° of 52 kJ/mol makes up nearly all of its ΔrG° of 53 kJ/mol".
2. `book/src/ch08_02_solutions.tex:20`: "Compressing the gas above it makes Q>K": "above it" can mean the gas above the
   solids or a pressure above the equilibrium value; the Spanish chose the gas above the solids.
3. `book/src/ch08_01_solutions.tex:80-81`: "changes the reaction quotient by the factor a" leaves open whether Q is
   multiplied or divided (E2).
