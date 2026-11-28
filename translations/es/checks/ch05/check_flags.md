# Chapter 5 check (Spanish): fidelity, language, fluency, completeness

- **Checker:** Spanish chapter checker for Chapter 5, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/checker_es.md` version 1. Not the translator.
- **Date:** 2026-11-24, 21:15–21:45 ET (`pilot/now_et.sh`).
- **Rules read in full:** `spec/estilo_es.md` 0.4; `spec/termbase_es_book.md` 0.3 (header, section A, B Chapters 4–5
  in full, other rows searched for Chapter 5 terms, including tonight's rows "balanced" and "amount density");
  `strings/README.md`; `checks/review_pilot_gpt.md`; the Chapter 3 check as the format model; CLAUDE.md hard rules 1–4.
- **Files read, sentence by sentence against English 2.1 (commit `0130b9a0`):** `src/ch05_opener.tex`,
  `ch05_0{1,2,3,4}.tex`, `_practice.tex`, `_solutions.tex` (13 files) against `book/src/ch05_*`;
  `strings/ch05_0{1,2,3,4}.py`; `build/compute/out/ch05_0{1,2,3,4}_es.tex` against the English
  `build/compute/out/ch05_0{1,2,3,4}.tex`; the translator's `checks/ch05/notes.md`, `english_issues.md`,
  `terms_new.md`, `titles.md`.
- **Build checked:** `es_tr05.pdf` (21:25 ET, newer than every source and strings file; read with
  `pdftotext -layout`) and `build/html_es_tr05/` (alt attributes, `<details>` long descriptions, data-table
  headers, captions, aria labels, page titles); the four previews `build/look/es_ch05_*.png` viewed (no label
  collision). No build was needed; no slot taken.

## Mechanical results

- **`numbers_es.py ch05`:** 13 files, 0 with problems; every `\val` key as often as in the English.
- **`english_left.py es_tr05.pdf build/html_es_tr05 --allow checks/english_allow.txt`:** 0 hits, 0 allowed. No
  English in titles, opener, captions, alt texts, long descriptions, CSV heads or HTML interface words.
- **`collisions_es.py es_tr05.pdf`:** 2 candidates, both false hits ("852 K" figure label beside text; the
  displayed fraction 7.17 J bar⁻¹ mol⁻¹ / 29.17 J K⁻¹ mol⁻¹ in Example 5.2).
- **Structure count** (script, comments stripped): `\label`, `\ref`, `\eqref`, `\val`, `\term`, environments,
  `\step`, practice/challenge/solution items, `\figimage`, `\keyidea`, `\index`, `\num`, `\SI`, `\en` identical in all
  13 files. One intended order difference: `\val` in `ch05_03.tex` (the quick example puts the temperature first).
- **"(también X)" against Chapters 0–4:** Chapter 5 names two equivalents, *energía de Helmholtz* (5.1, line 66) and
  *energía de Gibbs* (5.1, line 139), each at its `\term`. Neither appears in `src/ch0[0-4]_*.tex`, and neither
  appears again in Chapter 5. No second naming. *Celda de combustible* is first used here; its equivalent *pila de
  combustible* is not named (the term-base row places it at 9.3; see "for OS" 3).
- **Tonight's rows:** "balanced" does not occur in the English Chapter 5; no *ajustada* in the sense of balanced
  (the four *ajustada(s)* mean "fitted"). "Amount density" (P5.20) is *densidad molar*. Both fine.
- **Register, mechanics:** *nosotros* in running text, *usted* in every exercise, Ahora usted, Resultado; no *tú*,
  *vos*, *vosotros* (one *usted* imperative in a Math note, E13). Cross-references lowercase, "ec." only in
  parentheses; percent with thin space; quotation marks “…”; no serial comma; no R38 class (a) or (b) word.
  Feature names from the macros except one typed in the text (E15).
- **Generated text:** the four alt texts and long descriptions say what the English says, with two misplaced
  referents (E3, E4) and one unclear phrase (E46); CSV heads Spanish (E57 a suggestion).

## Flags

Line numbers are those of the Spanish file. Multi-line Now strings are in code blocks with their line break.

### A. Fidelity

### E1
- **Where:** `src/ch05_01.tex:549-550`
- **Class:** A fidelity (R43f) — **Severity:** should-fix
- **Now:**
```
oxígeno da un mol de dióxido de carbono, la reacción pierde menos entropía que la celda de
hidrógeno, $\SI{\val{s51-mo-S}}{\joule\per\kelvin\per\mole}$, y libera mucho más calor. El calor
```
- **Proposed:**
```
oxígeno da un mol de dióxido de carbono, la reacción, con
$\Delta_\mathrm{c}S^\circ=\SI{\val{s51-mo-S}}{\joule\per\kelvin\per\mole}$, pierde menos entropía que la celda de
hidrógeno y libera mucho más calor. El calor
```
- **Reason:** the value placed after "la celda de hidrógeno" reads as the hydrogen cell's entropy; it is the
  methanol reaction's (`s51-mo-S`). Same ambiguity in the English (see "source wording?" 1).

### E2
- **Where:** `src/ch05_01_practice.tex:68-69`
- **Class:** A fidelity — **Severity:** error
- **Now:**
```
e indique qué óxido puede
reducir el carbono a esa temperatura
```
- **Proposed:**
```
e indique qué óxido puede
reducirse con carbono a esa temperatura
```
- **Reason:** the first reading is "which oxide can reduce carbon", the reverse of "which oxide carbon can reduce".

### E3
- **Where:** `strings/ch05_02.py` (`s52-f-long`)
- **Class:** A fidelity (R43f) — **Severity:** should-fix
- **Now:** `pasan por cero a #12 K, donde los marca un triángulo relleno`
- **Proposed:** `pasan por cero a #12 K, punto que marca un triángulo relleno`
- **Reason:** *los marca* makes the triangle mark the circles; the English marks the zero crossing.

### E4
- **Where:** `strings/ch05_02.py` (`s52-f-long`)
- **Class:** A fidelity (R43f) — **Severity:** should-fix
- **Now:** `donde la marca un `
- **Proposed:** `punto que marca un `
- **Reason:** *la marca* makes the square mark the curve; the English marks the crossing at 852 K.

### E5
- **Where:** `src/ch05_02.tex:440`
- **Class:** A fidelity (R43d) — **Severity:** should-fix
- **Now:** `se acerca hasta un \val{s52-ex-mu-pct}\,\% a temperatura`
- **Proposed:** `queda a menos de un \val{s52-ex-mu-pct}\,\% del valor medido a temperatura`
- **Reason:** "comes within 14 %" (a bound on the error); *se acerca hasta un 14 %* reads as "approaches up to
  14 %". The proposed form is the one the translator uses in 5.4 (line 268).

### E6
- **Where:** `src/ch05_04.tex:165-166`
- **Class:** A fidelity (pronoun rule) — **Severity:** should-fix
- **Now:**
```
donde $p'$ es la presión a lo largo del camino de 0 a la presión final $p$, a la que damos su propia
letra porque
```
- **Proposed:**
```
donde $p'$, la presión a lo largo del camino de 0 a la presión final $p$, lleva su propia
letra porque
```
- **Reason:** *a la que* attaches to the nearer noun, "la presión final $p$"; the own letter belongs to $p'$.

### E7
- **Where:** `src/ch05_04.tex:255-256` (caption of figure 5.4)
- **Class:** A fidelity (pronoun rule) — **Severity:** should-fix
- **Now:**
```
a partir de isotermas que
  dan ecuaciones de estado de referencia
```
- **Proposed:**
```
a partir de isotermas
  obtenidas de ecuaciones de estado de referencia
```
- **Reason:** reads first as "isotherms that give equations of state"; the English says isotherms given by them.

### E8
- **Where:** `src/ch05_04.tex:131`
- **Class:** A fidelity — **Severity:** should-fix
- **Now:** `aumenta de forma continua con la presión`
- **Proposed:** `aumenta siempre con la presión`
- **Reason:** "rises steadily" here means monotonically (the slope is always positive); *de forma continua* says
  "continuously", which does not support "equal fugacities mean equal pressures".

### E9
- **Where:** `src/ch05_02.tex:337-338`
- **Class:** A fidelity (pronoun rule) — **Severity:** should-fix
- **Now:**
```
de la presión que mide el
efecto Joule-Thomson.
```
- **Proposed:**
```
de la presión que se mide en el
efecto Joule-Thomson.
```
- **Reason:** *que mide el efecto* also reads "which measures the effect"; the English: the effect measures it.

### B. Language and terms

### E10
- **Where:** `src/ch05_04_practice.tex:34`
- **Class:** B (R43d, scope of *solo*) — **Severity:** should-fix
- **Now:** `que deja $B'$ solo cubre $C'$?`
- **Proposed:** `que deja $B'$ por sí solo cubre $C'$?`
- **Reason:** *solo cubre* reads "only covers"; the English is "$B'$ alone".

### E11
- **Where:** `src/ch05_04_solutions.tex:65`
- **Class:** B (R43d, scope of *solo*) — **Severity:** should-fix
- **Now:** `(c) $B'$ solo deja una diferencia`
- **Proposed:** `(c) $B'$ por sí solo deja una diferencia`
- **Reason:** as E10 ("only leaves" against "alone leaves").

### E12
- **Where:** `src/ch05_04.tex:140`
- **Class:** B language — **Severity:** should-fix
- **Now:** `$p^\circ$ comportándose como un gas ideal,`
- **Proposed:** `$p^\circ$ que se comporta como un gas ideal,`
- **Reason:** gerund used as an adjective of a noun (*gerundio especificativo*), which Spanish norms reject
  (memory; any style guide).

### E13
- **Where:** `src/ch05_03.tex:261` (Math note)
- **Class:** B register (R34) — **Severity:** should-fix
- **Now:** `escríbalo como el producto de $G$ por $1/T$ y use la regla del`
- **Proposed:** `lo escribimos como el producto de $G$ por $1/T$ y usamos la regla del`
- **Reason:** a Math note is running text: *nosotros*, no *usted*.

### E14
- **Where:** six places (5.1, its solutions, 5.2 solutions)
- **Class:** B language (agreement, R61) — **Severity:** should-fix
- **Reason:** Δ symbols take both genders in this chapter (*un ΔrG° negativo* in 5.1 lines 527, 536, but *ΔrG° es
  negativa* in line 513 and the solutions; *el ΔS* but *compárela*). Chapters 3–4 and most of Chapter 5 use the
  feminine (the noun read is *la variación/entalpía/entropía/energía libre*); the six masculine forms follow.
  - (a) `src/ch05_01.tex:109` Now `tiene el mismo $\Delta A$, porque` → Proposed `tiene la misma $\Delta A$, porque`
  - (b) `src/ch05_01.tex:128` Now `el gas tiene el mismo $\Delta A$ pero` → Proposed `el gas tiene la misma $\Delta A$ pero`
  - (c) `src/ch05_01.tex:527` Now `leer un $\Delta_\mathrm{r}G^\circ$ negativo como` → Proposed
    `leer una $\Delta_\mathrm{r}G^\circ$ negativa como`
  - (d) `src/ch05_01.tex:536` Now `Un $\Delta_\mathrm{r}G^\circ$ negativo dice` → Proposed
    `Una $\Delta_\mathrm{r}G^\circ$ negativa dice`
  - (e) `src/ch05_01_solutions.tex:40` Now `son positivos, de modo que el` → Proposed `son positivas, de modo que el`
  - (f) `src/ch05_02_solutions.tex:57` Now `usando el $\Delta S$ de` → Proposed `usando la $\Delta S$ de`

### E15
- **Where:** `src/ch05_03.tex:262`
- **Class:** D mechanics (§9) — **Severity:** suggestion
- **Now:** `recuadro “Idea errónea frecuente” anterior`
- **Proposed:** `recuadro “\opchemesCommonMisconception” anterior`
- **Reason:** feature names come from `strings_es.py`, never typed (same pattern in `ch08_02_practice.tex:47`,
  `ch08_03_practice.tex:53, 65`). The printed text is already right.

### C. Fluency

### E16
- **Where:** `src/ch05_01.tex:10`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `Un mol de hidrógeno quemado en una llama hasta agua líquida libera`
- **Proposed:** `Un mol de hidrógeno que se quema en una llama y forma agua líquida libera`
- **Reason:** *quemar hasta X* calques "burn to X" (the Chapter 3 pattern *aquí hasta*, E12 there); four more below.

### E17
- **Where:** `src/ch05_01.tex:272`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `La reacción hasta dióxido de carbono y agua líquida,`
- **Proposed:** `La reacción que da dióxido de carbono y agua líquida,`
- **Reason:** as E16; a reaction "to" products needs a verb.

### E18
- **Where:** `src/ch05_01.tex:546`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `se quema hasta dióxido de carbono y agua líquida con`
- **Proposed:** `se quema para dar dióxido de carbono y agua líquida con`
- **Reason:** as E16.

### E19
- **Where:** `src/ch05_01_practice.tex:52`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `$\Delta_\mathrm{c}H^\circ$ y $\Delta_\mathrm{c}G^\circ$ del metano quemado hasta dióxido de carbono`
- **Proposed:** `$\Delta_\mathrm{c}H^\circ$ y $\Delta_\mathrm{c}G^\circ$ de la combustión del metano para dar dióxido de carbono`
- **Reason:** as E16.

### E20
- **Where:** `src/ch05_01_solutions.tex:146`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `(b) La combustión hasta agua líquida tiene`
- **Proposed:** `(b) La combustión con formación de agua líquida tiene`
- **Reason:** as E16.

### E21
- **Where:** `src/ch05_01.tex:89-90` (Math note)
- **Class:** C fluency (R43e) — **Severity:** should-fix
- **Now:**
```
La energía interna conviene con la entropía
y el volumen fijos
```
- **Proposed:**
```
La energía interna es la función adecuada con la entropía
y el volumen fijos
```
- **Reason:** *convenir con* means "to agree with"; "suits" is the natural function for those conditions (Spanish
  lecture notes write "función natural/adecuada para procesos a S y V constantes", e.g. UNAM and UC3M notes found by
  search; weak evidence).

### E22
- **Where:** `src/ch05_01.tex:91-92`
- **Class:** C fluency (R43e) — **Severity:** should-fix
- **Now:**
```
de Helmholtz conviene con la temperatura y el volumen fijos, la energía libre de Gibbs, que viene
a continuación, con la temperatura y la presión fijas, y la sección
```
- **Proposed:**
```
de Helmholtz es la adecuada con la temperatura y el volumen fijos; la energía libre de Gibbs, que viene
a continuación, con la temperatura y la presión fijas; y la sección
```
- **Reason:** as E21; the semicolons keep the three-part list apart from the final clause.

### E23
- **Where:** `src/ch05_01.tex:229`
- **Class:** C fluency (R9) — **Severity:** should-fix
- **Now:** `Entre medias, la temperatura`
- **Proposed:** `Durante el proceso, la temperatura`
- **Reason:** *entre medias* is colloquial Peninsular Spanish; strange to Latin American readers.

### E24
- **Where:** `src/ch05_02.tex:129`
- **Class:** C fluency (OS's P5, repetition) — **Severity:** should-fix
- **Now:** `cambian cada una una variable natural`
- **Proposed:** `cambian, cada una, una sola variable natural`
- **Reason:** *cada una una* stumbles.

### E25
- **Where:** `src/ch05_02.tex:131`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `y las de $A$, $T$ y $V$.`
- **Proposed:** `y las de $A$ son $T$ y $V$.`
- **Reason:** the elided verb makes it read as a list "those of $A$, $T$ and $V$".

### E26
- **Where:** `src/ch05_02.tex:135`
- **Class:** C fluency (R43e) — **Severity:** should-fix
- **Now:** `pone a trabajar.`
- **Proposed:** `utiliza.`
- **Reason:** *poner a trabajar* calques "puts to work"; no Spanish author says it of slopes.

### E27
- **Where:** `src/ch05_02.tex:221`
- **Class:** C fluency (de-chain) — **Severity:** should-fix
- **Now:** `Dice cómo depende la energía interna de una sustancia de su volumen`
- **Proposed:** `Dice cómo depende del volumen la energía interna de una sustancia`
- **Reason:** *de una sustancia de su volumen* is a *de* chain that hides what depends on what.

### E28
- **Where:** `src/ch05_02_solutions.tex:36`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `y la ecuación~\ref{eq-ch05-max-mxa} hace de esto`
- **Proposed:** `y, por la ecuación~\ref{eq-ch05-max-mxa}, esto es igual a`
- **Reason:** *hace de esto* calques "makes this".

### E29
- **Where:** `src/ch05_02.tex:441`
- **Class:** C fluency (R43d, "n times too fast" family) — **Severity:** should-fix
- **Now:** `pero sitúa la temperatura de inversión un \val{s52-ex-Tinv-pct}\,\% demasiado alta.`
- **Proposed:** `pero sitúa la temperatura de inversión un \val{s52-ex-Tinv-pct}\,\% por encima de la medida.`
- **Reason:** *un 40 % demasiado alta* calques "40 % too high"; Spanish names the reference. Five more below.

### E30
- **Where:** `src/ch05_02.tex:456` (caption of figure 5.2)
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:** `inversión un \val{s52-ex-Tinv-pct}\,\% demasiado alta. Coeficiente`
- **Proposed:** `inversión un \val{s52-ex-Tinv-pct}\,\% por encima de la medida. Coeficiente`
- **Reason:** as E29.

### E31
- **Where:** `src/ch05_02_solutions.tex:120-121`
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:**
```
un \val{s52-p2-h2-pct}\,\% demasiado
alto.
```
- **Proposed:**
```
un \val{s52-p2-h2-pct}\,\% más
alto.
```
- **Reason:** as E29; the reference (the measured value) is already in the sentence.

### E32
- **Where:** `src/ch05_02_solutions.tex:122`
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:** `un \val{s52-p2-he-pct}\,\% demasiado bajo.`
- **Proposed:** `un \val{s52-p2-he-pct}\,\% más bajo.`
- **Reason:** as E29.

### E33
- **Where:** `src/ch05_04.tex:337`
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:** `\,\% demasiado baja.`
- **Proposed:** `\,\% menor que la verdadera.`
- **Reason:** as E29.

### E34
- **Where:** `src/ch05_04_solutions.tex:121`
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:** `aproximadamente un \val{s54-p3-high-pct}\,\% demasiado alto.`
- **Proposed:** `aproximadamente un \val{s54-p3-high-pct}\,\% por encima del valor de las tablas.`
- **Reason:** as E29; the reference is the value of part (b).

### E35
- **Where:** `src/ch05_03.tex:170`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `su energía libre de Gibbs disminuye al calentarlo con una pendiente mayor en esa misma cantidad que a`
- **Proposed:** `al calentarlo, su energía libre de Gibbs disminuye por cada kelvin esa misma cantidad más que a`
- **Reason:** "falls that much faster on warming" is buried in *una pendiente mayor en esa misma cantidad que*.

### E36
- **Where:** `src/ch05_03.tex:314-315`
- **Class:** C fluency (R43e) — **Severity:** should-fix
- **Now:**
```
el mismo calor vale
menos entropía
```
- **Proposed:**
```
el mismo calor aporta
menos entropía al entorno
```
- **Reason:** *el calor vale menos entropía* calques "is worth less entropy".

### E37
- **Where:** `src/ch05_03.tex:339-340`
- **Class:** C fluency — **Severity:** should-fix
- **Now:**
```
y se
integra como $\Delta_\mathrm{r}C_p^\circ\ln(T_2/T_1)$
```
- **Proposed:**
```
y,
integrada, da $\Delta_\mathrm{r}C_p^\circ\ln(T_2/T_1)$
```
- **Reason:** *se integra como* reads "is integrated in the way of"; the English gives the result ("integrates to").

### E38
- **Where:** `src/ch05_03.tex:421`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `hasta un centenar de kelvins de la`
- **Proposed:** `hasta unos cien kelvins por encima o por debajo de la`
- **Reason:** "within a hundred kelvin or so of room temperature"; *hasta un centenar de kelvins de* is elliptical.

### E39
- **Where:** `src/ch05_03_practice.tex:49-50`
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:**
```
puede estar en cualquier
punto dentro de
```
- **Proposed:**
```
puede diferir hasta en
```
- **Reason:** *dentro de X del valor* calques "within X of the value".

### E40
- **Where:** `src/ch05_04_practice.tex:26-27`
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:**
```
se mantiene su fugacidad dentro de un
\val{s54-e5-pct}\,\% de su presión?
```
- **Proposed:**
```
difiere su fugacidad de su presión como mucho en un
\val{s54-e5-pct}\,\%?
```
- **Reason:** as E39.

### E41
- **Where:** `src/ch05_04_solutions.tex:49`
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:** `La fugacidad está dentro de un \val{s54-e5-pct}\,\% de la presión`
- **Proposed:** `La fugacidad difiere de la presión como mucho en un \val{s54-e5-pct}\,\%`
- **Reason:** as E39.

### E42
- **Where:** `src/ch05_04.tex:10`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `tanto en hacia dónde va como en cuánto avanzan sus reacciones`
- **Proposed:** `tanto en el sentido en que se desplaza como en el punto hasta el que avanzan sus reacciones`
- **Reason:** *tanto en hacia dónde va* (a preposition before an interrogative clause) is not Spanish.

### E43
- **Where:** `src/ch05_04.tex:199`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `El miembro izquierdo suma la diferencia`
- **Proposed:** `La suma del miembro izquierdo es la diferencia`
- **Reason:** transitive *suma la diferencia* reads "adds the difference"; the English: sums to it.

### E44
- **Where:** `src/ch05_04.tex:270`
- **Class:** C fluency (P5 repetition) — **Severity:** should-fix
- **Now:** `se curve hacia arriba`
- **Proposed:** `vuelva a subir`
- **Reason:** *la curva … se curve*.

### E45
- **Where:** `src/ch05_04.tex:344`
- **Class:** C fluency (R43d *cuesta*) — **Severity:** should-fix
- **Now:** `estándar hipotético cuesta poco en la práctica.`
- **Proposed:** `estándar hipotético apenas introduce error en la práctica.`
- **Reason:** *cuesta poco* leaves open what is lost (Chapter 3, E16; the pilot's *cuesta el factor*).

### E46
- **Where:** `strings/ch05_03.py` (`s53-fig-alt`)
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `'kilojoules por mol; la del agua líquida, casi nada.'`
- **Proposed:** `'varios kilojoules por mol; la del agua líquida, casi nada.'`
- **Reason:** *sube kilojoules por mol* is heard as a unit statement; "climbs by kilojoules" means several of them
  (no number added; alt text then about 151 characters).

### E47
- **Where:** `src/ch05_02_solutions.tex:126-127`
- **Class:** C fluency — **Severity:** should-fix
- **Now:**
```
según ninguna de las dos
medidas
```
- **Proposed:**
```
según ninguno de los dos
criterios
```
- **Reason:** "by either measure" means criterion; *medidas* reads "measurements", but one of the two is the van der
  Waals estimate.

### E48
- **Where:** `src/ch05_03_practice.tex:21-22`
- **Class:** C fluency — **Severity:** should-fix
- **Now:**
```
se calienta desde
\SI{\val{s53-T0}}{\kelvin} en \SI{\val{s53-e3-dT}}{\kelvin}.
```
- **Proposed:**
```
se calienta
\SI{\val{s53-e3-dT}}{\kelvin} a partir de \SI{\val{s53-T0}}{\kelvin}.
```
- **Reason:** *desde 298.15 K en 10 K* stumbles; the order of the two `\val` changes, the keys do not.

### Suggestions (stiff, correct)

### E49
- **Where:** `src/ch05_02.tex:8` — **Class:** C — **Severity:** suggestion
- **Now:** `Ningún instrumento lee la entropía` — **Proposed:** `Ningún instrumento mide la entropía`
- **Reason:** instruments *miden*; *lee* is the English "reads".

### E50
- **Where:** `src/ch05_02.tex:105` — **Class:** C — **Severity:** suggestion
- **Now:** `mala variable para mantenerla constante en un laboratorio`
- **Proposed:** `variable difícil de mantener constante en un laboratorio`
- **Reason:** *una mala variable para mantenerla* is clumsy.

### E51
- **Where:** `src/ch05_03.tex:10` — **Class:** C — **Severity:** suggestion
- **Now:** `todo diamante es libre de convertirse en grafito`
- **Proposed:** `todo diamante puede convertirse por sí mismo en grafito`
- **Reason:** *es libre de* personifies the diamond; the book's phrase elsewhere is *por sí mismo*.

### E52
- **Where:** `src/ch05_03.tex:67-68` — **Class:** C — **Severity:** suggestion
- **Now:**
```
porque su volumen molar es ese múltiplo del volumen
molar del líquido.
```
- **Proposed:**
```
porque su volumen molar guarda esa misma proporción
con el del líquido.
```
- **Reason:** *ese múltiplo del volumen molar* is stiff (translator's english_issues 2 agrees on the sense).

### E53
- **Where:** `src/ch05_03.tex:117` — **Class:** C — **Severity:** suggestion
- **Now:** `la marca de estándar se refiere solo a la presión`
- **Proposed:** `el superíndice $^\circ$ de estándar se refiere solo a la presión`
- **Reason:** *la marca de estándar* calques "the standard mark".

### E54
- **Where:** `src/ch05_03_practice.tex:43` — **Class:** C — **Severity:** suggestion
- **Now:** `El texto obtiene que` — **Proposed:** `En el texto se obtiene que`
- **Reason:** a text does not obtain; impersonal *se* (R35).

### E55
- **Where:** `src/ch05_02_solutions.tex:25-26` — **Class:** C — **Severity:** suggestion
- **Now:**
```
es la pendiente con que aumenta la
presión de una muestra cuando se calienta en
```
- **Proposed:**
```
es el aumento de presión por kelvin de
una muestra que se calienta en
```
- **Reason:** *pendiente con que aumenta* is stiff, and *cuando se calienta* can attach to *la presión*.

### E56
- **Where:** `src/ch05_opener.tex:5` — **Class:** C — **Severity:** suggestion
- **Now:** `del calor que daría la` (followed on line 6 by `combustión de su combustible`)
- **Proposed:** replace `del calor que daría la` + `combustión de su combustible` by `del calor que liberaría al quemarse su combustible`
- **Reason:** *combustión de su combustible* repeats the stem.

### E57
- **Where:** `strings/ch05_04.py` (CSV) — **Class:** B — **Severity:** suggestion
- **Now:** `"Hidrógeno, phi"` (and `"Hidrógeno, phi a partir de B"`, `"Nitrógeno, phi"`, `"Nitrógeno, phi a partir de B"`,
  `"Metano, phi"`, `"Metano, phi a partir de B"`)
- **Proposed:** the same six values with `φ` for `phi` (CSV cells are Unicode)
- **Reason:** a Spanish screen reader reads "phi" as a Latin word; the letter is *fi*.

### E58
- **Where:** `src/ch05_01.tex:524` — **Class:** C — **Severity:** suggestion
- **Now:** `descomponga en el estante` — **Proposed:** `descomponga mientras está guardado`
- **Reason:** *en el estante* is a literal "on the shelf".

### E59
- **Where:** `src/ch05_01.tex:334` (note to table 5.1) — **Class:** C — **Severity:** suggestion
- **Now:** `\tablenote{Ozono a oxígeno es $2`
- **Proposed:** `\tablenote{La reacción de ozono a oxígeno es $2`
- **Reason:** a row label used as a sentence subject needs the noun.

### E60
- **Where:** `src/ch05_04.tex:269` (also solutions 5.4 lines 66–67, 97, 121–122) — **Class:** C — **Severity:** suggestion
- **Now:** `dominan los términos del virial` (followed by `superiores`) — **Proposed:** `dominan los términos del virial de orden superior`
- **Reason:** *términos superiores* is understood, *de orden superior* is the usual phrase.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 1 | 8 | 0 | 9 |
| B language, terms | 0 | 5 | 1 | 6 |
| C fluency | 0 | 33 | 11 | 44 |
| D completeness, mechanics | 0 | 0 | 1 | 1 |
| **Total** | **1** | **46** | **13** | **60** |

Paragraphs (prose blocks, items, solutions, opener fields, figure texts): about 235; about 45 carry an error or a
should-fix, **about 19 %**.

## Verdict

The chapter is complete, its numbers and structure are the English ones, and its terms follow the term base; a
Spanish-speaking professor would find it correct and mostly fluent, with a recurring layer of English constructions
(*quemar hasta*, *un 40 % demasiado alta*, *dentro de un 1 %*, *conviene con*, *pone a trabajar*). The meaning is the
English one except one reversed exercise question (E2) and a handful of relative clauses and pronouns that attach to
the wrong noun (E1, E3, E4, E6, E7, E9).

## For OS

1. **"molar Gibbs energy" has no term-base row.** The text writes *energía libre de Gibbs molar* (about 15 times),
   the term row *standard molar Gibbs energy* is *energía libre molar estándar* and the 5.3 axis label drops "de
   Gibbs" (*Aumento de energía libre molar*). Under OS 7 (compounds drop "de Gibbs") the row would be *energía libre
   molar*; a row is needed before Chapters 6–8 use it.
2. **Gender of Δ symbols** (E14): Chapters 3–5 use mostly the feminine (*la ΔH*, *ΔrG° negativa*). A one-line rule
   in estilo_es (R61) would stop the drift.
3. **Fuel cell:** *celda de combustible* first appears in Chapter 5 (opener, 5.1, 5.4); the term base names *pila de
   combustible* once at 9.3 (the definition). Readers in Spain meet *celda* four chapters before the equivalent; R18
   names *julio* at the first use instead. Keep 9.3 or move the naming to 5.1?
4. **Crossover temperature** (*temperatura de cruce*, translator's new row): a quick search of Spanish teaching
   pages found the concept (T = ΔH/ΔS where ΔG = 0) but not this name; evidence weak either way. Open (native).

## Source wording? (English 2.2 candidates)

1. `book/src/ch05_01.tex:515-516`: "the reaction loses less entropy than the hydrogen cell, −81 J K⁻¹ mol⁻¹, and it
   releases far more heat" — the value follows "the hydrogen cell" and reads as that cell's entropy; it is the
   methanol reaction's. Suggest "the reaction, with ΔcS° = …, loses less entropy than the hydrogen cell".
2. The translator's two items in `checks/ch05/english_issues.md` (5.1:112 "doubling of a mole"; 5.3:62 "that much
   larger") are confirmed; the Spanish states the meaning.
