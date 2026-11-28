# Chapter 4 check (Spanish): fidelity, language, fluency, completeness

- **Checker:** Spanish chapter checker for Chapter 4, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/checker_es.md` version 1. Not the translator.
- **Date:** 2026-11-24, 21:00–21:40 ET (`pilot/now_et.sh`: 21:35).
- **Rules read in full:** `spec/estilo_es.md` 0.4; `spec/termbase_es_book.md` 0.3 (sections A, B Chapters 0–6, F, G
  and Z in full; other chapters searched for Chapter 4 terms), including tonight's rows *balanceada* and *densidad
  molar*; `spec/strings_glossary_es.md` 0.3; `strings/README.md`; `checks/pilot_check.md`;
  `checks/review_pilot_gpt.md`; `translations/de/checks/os_comments_2026-11-23.md`; CLAUDE.md hard rules 1–4.
- **Files read, sentence by sentence against English 2.1 (commit `0130b9a0`):** `src/ch04_opener.tex`,
  `ch04_01*.tex` to `ch04_04*.tex` (13 files) against `book/src/ch04_*`; `strings/ch04_01.py` to `ch04_04.py`
  (English templates in their comments and in `build/compute/out/ch04_0{1,2,3,4}.tex`);
  `build/compute/out/ch04_0{1,2,3,4}_es.tex`; the translator's `checks/ch04/notes.md`, `english_issues.md`,
  `terms_new.md`, `titles.md`.
- **Build checked:** `es_tr04.pdf` (21:17 ET, newer than every source and strings file; last source edit 21:13) read
  with `pdftotext -layout`, and `build/html_es_tr04/` (21:22; `alt` attributes, `<details>` long descriptions,
  data-table headers, captions, aria labels, page titles); the seven figure previews `build/look/es_ch04_*.png`
  viewed (no label collision). No new build was needed (no slot taken).
- **Equivalents named once:** every "(también X)" of Chapter 4 checked against `src/ch0[0-3]_*.tex` and against the
  rest of Chapter 4 (script over all "[once: yes]" equivalents of the term base).

## Mechanical results

- **Gate (es_tr04, 21:23):** PDF/UA-2 pass; axe 0 violations; reflow FAIL 0 (5 OK-SCROLL tables); numbers 13 files,
  0 problems; labels 85 compared, 0 differ; English fallbacks 0; English left 0.
- **`english_left.py es_tr04.pdf build/html_es_tr04 --allow checks/english_allow.txt`** (rerun): 0 hits, 0 allowed.
  The English text of Carnot's title page (figure 4.6 long description) is inside `\en{}`; the alt text paraphrases it
  in Spanish.
- **`collisions_es.py es_tr04.pdf`:** 2 candidates, both one false hit (the displayed fraction of Example 4.1,
  "1.00 × 10³ J × 60.0 K" over "353.2 K × 293.2 K").
- **`numbers_es.py`** (gate, 21:23): 13 Spanish files, 0 with problems; every `\val` key as often as in the English.
- **Structure count** (script, comments stripped): `\label`, `\ref`, `\eqref`, `\val`, `\term`, environments, `\step`,
  practice, challenge and solution items, `\figimage`, `\keyidea`, `\index`, `\num`, `\SI`, `\Delta`, `\frac`
  identical in all 13 files. Two differences, both intended: `\val` order in `ch04_01_practice.tex` (the towel item
  starts with the room temperature), two `\en{}` in `ch04_03.tex` (Thurston's English page, R59d).
- **Register and mechanics:** *nosotros* in running text, *usted* in every exercise, Método, Ahora usted; no *tú*,
  *vos*, *vosotros*. Feature names from `strings_es.py` (Idea clave 4, Matemáticas 7, Deducción 4, Ejemplo 4, Ejemplo
  breve 3, Idea errónea frecuente 4, En la práctica 1). Cross-references lowercase, "ec." only in parentheses. Percent
  with a thin space. Raya attached to the inserted words. No R38 class (a) or (b) word (*actualmente, eventualmente,
  asumir, rango, evidencia, tasa, remover, reportar, devolver* for "returns"). *balanceada* used (4.4), no *ajustada*;
  *densidad molar* does not occur. §6a: *ent*, *caliente*/*frío*, *T*<sub>baja</sub> with its definition in the same
  sentence, *celda*, *agua*; the new *W*<sub>igual</sub> (see "for OS").
- **Equivalents named once:** the eight of Chapter 4 (*cambio espontáneo*, *segundo principio*, *foco térmico*,
  *rendimiento*, *máquina frigorífica*, *coeficiente de rendimiento*, *tercer principio*, *ley cúbica de Debye*) occur
  in no earlier chapter and once each here, at the `\term`. But two equivalents named in other chapters are used as
  plain words (E4 *temperatura absoluta*, E5 *cambio de fase*), *rapidez* once for a rate (E6), and *rendimiento*
  twice more in another sense (E3).
- **Generated text:** the seven figure texts (alt texts, long descriptions, CSV heads, TikZ and matplotlib labels) are
  Spanish and say what the English says; values in long descriptions are read correctly (R43d: "hasta 160.2, a 400 K").
  One alt text is too long (E23).

## Flags

Line numbers are those of the Spanish file. Multi-line Now strings are in code blocks with their line breaks; a flag
with several places lists them as (a), (b), ….

### E1
- **Where:** `src/ch04_03.tex:176`
- **Class:** A fidelity — **Severity:** should-fix
- **Now:**
```
y la compresión adiabática del final recupera
exactamente la misma cantidad
```
- **Proposed:**
```
y la compresión adiabática del final consume
exactamente la misma cantidad
```
- **Reason:** English "takes exactly the same amount back": the compression needs that work again; *recupera* reads as the engine getting work back, the opposite direction.

### E2
- **Where:** `src/ch04_03_practice.tex:21`
- **Class:** A fidelity — **Severity:** should-fix
- **Now:**
```
y el trabajo mínimo que necesita cada día para entregar
```
- **Proposed:**
```
y el trabajo mínimo que necesita en cada uno de esos dos días para entregar
```
- **Reason:** English "on each day" means each of the two outdoor temperatures (the solution's mild and cold day); *cada día* reads as "every day", a daily amount.

### E3
- **Where:** `src/ch04_03.tex:78`; `src/ch04_03.tex:416`
- **Class:** B language or term — **Severity:** should-fix
- **Now (a, `src/ch04_03.tex:78`):**
```
con el
  rendimiento medio medido
```
- **Proposed (a, `src/ch04_03.tex:78`):**
```
con el
  desempeño medio medido
```
- **Now (b, `src/ch04_03.tex:416`):**
```
fija el límite
de su rendimiento.
```
- **Proposed (b, `src/ch04_03.tex:416`):**
```
fija el límite
de su desempeño.
```
- **Reason:** *rendimiento* is named once in this section as the equivalent of efficiency (l. 60) and in *coeficiente de rendimiento* (l. 410); using it again for "performance" (caption l. 79, l. 417) reads as efficiency and repeats a named-once equivalent (R11). *desempeño* matches the term base's *coeficiente de desempeño*.

### E4
- **Where:** `src/ch04_02.tex:156`
- **Class:** B language or term — **Severity:** should-fix
- **Now:**
```
de la temperatura absoluta añade la misma entropía
```
- **Proposed:**
```
de la temperatura termodinámica añade la misma entropía
```
- **Reason:** *temperatura absoluta* is the approved equivalent of *temperatura termodinámica*, named once in 1.1; R11: never again.

### E5
- **Where:** `src/ch04_04.tex:525`
- **Class:** B language or term — **Severity:** should-fix
- **Now:**
```
un cambio de fase añade su entropía de
transición
```
- **Proposed:**
```
una transición de fase añade su entropía de
transición
```
- **Reason:** *cambio de fase* is the approved equivalent of *transición de fase* (term base 6.01, named once there); the preferred form is used everywhere else in this chapter (4.2 title).

### E6
- **Where:** `src/ch04_03.tex:314`
- **Class:** B language or term — **Severity:** should-fix
- **Now:**
```
para que el calor pueda entrar con una
rapidez útil.
```
- **Proposed:**
```
para que el calor pueda entrar a una
velocidad útil.
```
- **Reason:** "at a useful rate" is the rate of a physical process: term base A "rate" = *velocidad*; *rapidez* is the Mexican equivalent named once (the other *rapidez* in the chapter mean "speed" and stay).

### E7
- **Where:** `src/ch04_01.tex:275`
- **Class:** B language or term — **Severity:** should-fix
- **Now:**
```
como de un tanque
grande.
```
- **Proposed:**
```
como de un recipiente
grande.
```
- **Reason:** Term base A "vessel": avoid *tanque* for the book's vessels; *recipiente* (R40).

### E8
- **Where:** `src/ch04_03.tex:419`; `src/ch04_03.tex:421`
- **Class:** B language or term — **Severity:** should-fix
- **Now (a, `src/ch04_03.tex:419`):**
```
en serpentines fuera del mueble el refrigerante
```
- **Proposed (a, `src/ch04_03.tex:419`):**
```
en serpentines fuera del aparato el refrigerante
```
- **Now (b, `src/ch04_03.tex:421`):**
```
los serpentines tibios de detrás o de debajo del mueble son donde
```
- **Proposed (b, `src/ch04_03.tex:421`):**
```
los serpentines tibios de la parte trasera o inferior del aparato son donde
```
- **Reason:** R40: *mueble* is a piece of furniture; the refrigerator's cabinet is the appliance itself.

### E9
- **Where:** `src/ch04_03.tex:509`; `src/ch04_03.tex:510`; `src/ch04_03_practice.tex:41`
- **Class:** B language or term — **Severity:** should-fix
- **Now (a, `src/ch04_03.tex:509`):**
```
podría mover un refrigerador
```
- **Proposed (a, `src/ch04_03.tex:509`):**
```
podría accionar un refrigerador
```
- **Now (b, `src/ch04_03.tex:510`):**
```
podría mover un ciclo de Carnot inverso
```
- **Proposed (b, `src/ch04_03.tex:510`):**
```
podría accionar un ciclo de Carnot inverso
```
- **Now (c, `src/ch04_03_practice.tex:41`):**
```
cuya electricidad mueve una bomba de calor
```
- **Proposed (c, `src/ch04_03_practice.tex:41`):**
```
cuya electricidad acciona una bomba de calor
```
- **Reason:** R43e: "drive" a machine is *accionar*; *mover un refrigerador* reads as carrying the refrigerator, and nobody *mueve* a cycle. (*la turbina mueve el generador* and *mover su hélice* are fine.)

### E10
- **Where:** `src/ch04_01.tex:133`; `src/ch04_01_solutions.tex:125`
- **Class:** B language or term — **Severity:** should-fix
- **Now (a, `src/ch04_01.tex:133`):**
```
Con tan pocas moléculas, una
instantánea desequilibrada no es nada rara.
```
- **Proposed (a, `src/ch04_01.tex:133`):**
```
Con tan pocas moléculas, una
instantánea con un reparto muy desigual no es nada rara.
```
- **Now (b, `src/ch04_01_solutions.tex:125`):**
```
una disposición
desequilibrada aparece
```
- **Proposed (b, `src/ch04_01_solutions.tex:125`):**
```
una disposición
muy desigual aparece
```
- **Reason:** English "lopsided"; in a chapter about equilibrium, *desequilibrada* reads as "out of equilibrium" (R43g).

### E11
- **Where:** `src/ch04_01.tex:127`
- **Class:** B language or term — **Severity:** should-fix
- **Now:**
```
dondequiera que se
han puesto a prueba
```
- **Proposed:**
```
dondequiera que se
hayan puesto a prueba
```
- **Reason:** *dondequiera que* takes the subjunctive.

### E12
- **Where:** `src/ch04_01.tex:466`
- **Class:** B language or term — **Severity:** should-fix
- **Now:**
```
Calcule las variaciones de entropía del café, de la
habitación y total mientras
```
- **Proposed:**
```
Calcule la variación de entropía del café, la de la
habitación y la total mientras
```
- **Reason:** "de la habitación y total" coordinates a noun phrase with a bare adjective; P4.3 already writes "la del entorno y la total".

### E13
- **Where:** `strings/ch04_04.py:51`
- **Class:** B language or term — **Severity:** should-fix
- **Now:**
```
el área bajo la capacidad calorífica entre la temperatura, más '
        'un escalón en la fusión, suma su entropía absoluta.
```
- **Proposed:**
```
el área bajo la capacidad calorífica dividida entre la temperatura, más '
        'un escalón en la fusión, da su entropía absoluta.
```
- **Reason:** Alt text read aloud: "la capacidad calorífica entre la temperatura" sounds like "between"; "suma su entropía" reads as "adds its entropy". New length 149 characters.

### E14
- **Where:** `src/ch04_01.tex:68`
- **Class:** C fluency — **Severity:** should-fix
- **Now:**
```
Una descripción más gruesa, que da solo cuántas
moléculas hay a la izquierda, que es todo lo que podría detectar un manómetro en cada mitad, es un
```
- **Proposed:**
```
Una descripción menos detallada, que da solo cuántas
moléculas hay a la izquierda (todo lo que podría detectar un manómetro en cada mitad), es un
```
- **Reason:** *más gruesa* calques "coarser"; two stacked *que* clauses (R36).

### E15
- **Where:** `src/ch04_04.tex:252`; `src/ch04_04_practice.tex:49`; `src/ch04_04_solutions.tex:90`; `src/ch04_04_solutions.tex:93`
- **Class:** C fluency — **Severity:** should-fix
- **Now (a, `src/ch04_04.tex:252`):**
```
La suma gruesa resulta menor
```
- **Proposed (a, `src/ch04_04.tex:252`):**
```
La suma con trapecios anchos resulta menor
```
- **Now (b, `src/ch04_04_practice.tex:49`):**
```
Una tabla gruesa de los datos
```
- **Proposed (b, `src/ch04_04_practice.tex:49`):**
```
Una tabla con menos puntos de los datos
```
- **Now (c, `src/ch04_04_solutions.tex:90`):**
```
La suma gruesa del cristal queda
```
- **Proposed (c, `src/ch04_04_solutions.tex:90`):**
```
La suma con trapecios anchos para el cristal queda
```
- **Now (d, `src/ch04_04_solutions.tex:93`):**
```
La suma gruesa del
líquido queda
```
- **Proposed (d, `src/ch04_04_solutions.tex:93`):**
```
La suma con trapecios anchos para el
líquido queda
```
- **Reason:** Same calque as E14 ("coarse sum", "coarse table"): *grueso* says thick, not widely spaced.

### E16
- **Where:** `src/ch04_04.tex:255`; `src/ch04_04_solutions.tex:93`
- **Class:** B language or term — **Severity:** should-fix
- **Now (a, `src/ch04_04.tex:255`):**
```
Donde la curva se
dobla bruscamente,
```
- **Proposed (a, `src/ch04_04.tex:255`):**
```
Donde la curva cambia
bruscamente de pendiente,
```
- **Now (b, `src/ch04_04_solutions.tex:93`):**
```
donde esta más se dobla,
```
- **Proposed (b, `src/ch04_04_solutions.tex:93`):**
```
donde esta tiene mayor curvatura,
```
- **Reason:** Pilot S10-14: *doblarse* suggests a fold or kink; the curve bends smoothly.

### E17
- **Where:** `src/ch04_03.tex:60`
- **Class:** C fluency — **Severity:** should-fix
- **Now:**
```
La \term{eficiencia} (también rendimiento) de una máquina térmica es su cociente,
```
- **Proposed:**
```
La \term{eficiencia} (también rendimiento) de una máquina térmica es el cociente entre ambos,
```
- **Reason:** Pronoun rule / R43f: *su* can point to the engine ("its ratio"); the English means the ratio of the work to the heat paid for.

### E18
- **Where:** `src/ch04_03.tex:312`; `src/ch04_03.tex:465`
- **Class:** C fluency — **Severity:** should-fix
- **Now (a, `src/ch04_03.tex:312`):**
```
pone también un número al costo de una diferencia de
temperatura.
```
- **Proposed (a, `src/ch04_03.tex:312`):**
```
permite también cuantificar el costo de una diferencia de
temperatura.
```
- **Now (b, `src/ch04_03.tex:465`):**
```
le pone un número.
```
- **Proposed (b, `src/ch04_03.tex:465`):**
```
lo cuantifica.
```
- **Reason:** Calque of "puts a number on"; colloquial in a textbook sentence.

### E19
- **Where:** `src/ch04_04.tex:68`; `src/ch04_04.tex:334`
- **Class:** C fluency — **Severity:** should-fix
- **Now (a, `src/ch04_04.tex:68`):**
```
y se
funde una vez en el camino hacia arriba,
```
- **Proposed (a, `src/ch04_04.tex:68`):**
```
y se
funde una sola vez al calentarse,
```
- **Now (b, `src/ch04_04.tex:334`):**
```
acumulan mucha entropía en el camino hacia arriba desde el cero absoluto,
```
- **Proposed (b, `src/ch04_04.tex:334`):**
```
acumulan mucha entropía al calentarse desde el cero absoluto,
```
- **Reason:** Literal "on the way up"; Spanish says what happens: *al calentarse*.

### E20
- **Where:** `src/ch04_04.tex:513`
- **Class:** C fluency — **Severity:** should-fix
- **Now:**
```
Cada especie gana entropía al calentarse en
$\int
```
- **Proposed:**
```
Al calentarse, cada especie gana la entropía
$\int
```
- **Reason:** P4: the integral follows *calentarse en*, so it reads as heating by the integral; it belongs to *entropía*.

### E21
- **Where:** `src/ch04_04.tex:532`
- **Class:** C fluency — **Severity:** should-fix
- **Now:**
```
del sistema que reacciona,
solo.
```
- **Proposed:**
```
del sistema que reacciona,
y solo de él.
```
- **Reason:** A trailing *solo* after a comma is English order ("alone"); its scope is unclear.

### E22
- **Where:** `src/ch04_02.tex:437`
- **Class:** C fluency — **Severity:** should-fix
- **Now:**
```
ocupa por mol solo \val{s42-tr-vratio} del volumen que ocupa
```
- **Proposed:**
```
ocupa por mol solo \val{s42-tr-vratio} veces el volumen que ocupa
```
- **Reason:** The value is 0.22: "solo 0.22 del volumen" is not Spanish (R43d: *n veces el valor de*).

### E23
- **Where:** `src/ch04_01.tex:81`
- **Class:** D completeness — **Severity:** should-fix
- **Now:**
```
{Esquema de las \val{s41-four-total} maneras de colocar cuatro
    moléculas en las dos mitades de una caja, apiladas según el número en la mitad izquierda; el
    reparto a partes iguales tiene la pila más alta.}
```
- **Proposed:**
```
{Esquema de las \val{s41-four-total} maneras de repartir cuatro
    moléculas entre dos mitades de una caja, apiladas según cuántas hay a la izquierda; el
    reparto igual da la pila más alta.}
```
- **Reason:** R53: the alt text has 185 characters (English 154, limit about 150); the proposal has 166 and keeps every element.

### E24
- **Where:** `strings/ch04_01.py:40`
- **Class:** B language or term — **Severity:** suggestion
- **Now:**
```
pico ancho en un medio para #0 moléculas
```
- **Proposed:**
```
pico ancho centrado en un medio para #0 moléculas
```
- **Reason:** Read aloud, *en un medio* can be heard as "in a medium"; 153 characters.

### E25
- **Where:** `strings/ch04_04.py:20`
- **Class:** B language or term — **Severity:** suggestion
- **Now:**
```
"Capacidad calorífica entre $T$,\n$(C_{p,\\mathrm{m}}/T)$
```
- **Proposed:**
```
"Capacidad calorífica dividida\nentre $T$, $(C_{p,\\mathrm{m}}/T)$
```
- **Reason:** Axis title: *entre $T$* alone reads as "between T"; check the preview (the label gets a third line).

### E26
- **Where:** `src/ch04_02.tex:89`; `src/ch04_02.tex:282`; `src/ch04_02_practice.tex:36`; `src/ch04_04.tex:311`
- **Class:** C fluency — **Severity:** suggestion
- **Now (a, `src/ch04_02.tex:89`):**
```
contando las posiciones a disposición de cada molécula
```
- **Proposed (a, `src/ch04_02.tex:89`):**
```
contando las posiciones accesibles a cada molécula
```
- **Now (b, `src/ch04_02.tex:282`):**
```
tiene a su disposición muchísimas más posiciones
```
- **Proposed (b, `src/ch04_02.tex:282`):**
```
tiene accesibles muchísimas más posiciones
```
- **Now (c, `src/ch04_02_practice.tex:36`):**
```
las posiciones a disposición de las moléculas
```
- **Proposed (c, `src/ch04_02_practice.tex:36`):**
```
las posiciones accesibles a las moléculas
```
- **Now (d, `src/ch04_04.tex:311`):**
```
tiene a su
disposición más estados de movimiento
```
- **Proposed (d, `src/ch04_04.tex:311`):**
```
tiene
accesibles más estados de movimiento
```
- **Reason:** In this chapter *disposición* is the term for an arrangement; *a (su) disposición* ("available") beside it blurs the term (R43g).

### E27
- **Where:** `src/ch04_01.tex:325`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
Una baraja barajada
```
- **Proposed:**
```
Una baraja bien mezclada
```
- **Reason:** Same stem twice (OS's German P5).

### E28
- **Where:** `src/ch04_01.tex:103`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
las disposiciones son $2\times2
```
- **Proposed:**
```
el número de disposiciones es $2\times2
```
- **Reason:** "the arrangements number 2^N": the count is 2^N, not the arrangements.

### E29
- **Where:** `src/ch04_01.tex:350`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
porque el gran entorno queda
```
- **Proposed:**
```
porque el entorno, por ser tan grande, queda
```
- **Reason:** *el gran entorno* reads as "the great surroundings"; the English gives the reason (large).

### E30
- **Where:** `src/ch04_02.tex:99`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
están dentro de un aislamiento
```
- **Proposed:**
```
están rodeados de material aislante
```
- **Reason:** *dentro de un aislamiento* is a literal "inside insulation".

### E31
- **Where:** `src/ch04_02.tex:267`; `src/ch04_04.tex:358`
- **Class:** C fluency — **Severity:** suggestion
- **Now (a, `src/ch04_02.tex:267`):**
```
del mismo tamaño y de signo opuesto
```
- **Proposed (a, `src/ch04_02.tex:267`):**
```
del mismo valor absoluto y de signo opuesto
```
- **Now (b, `src/ch04_04.tex:358`):**
```
de
aproximadamente este tamaño.
```
- **Proposed (b, `src/ch04_04.tex:358`):**
```
de
aproximadamente este valor.
```
- **Reason:** *tamaño* for the size of a quantity's value is literal; *valor (absoluto)*.

### E32
- **Where:** `src/ch04_02_solutions.tex:134`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
El mismo calor pasa de uno a otra,
```
- **Proposed:**
```
El mismo calor pasa del cobre al agua,
```
- **Reason:** *de uno a otra* mixes genders and makes the reader resolve both referents.

### E33
- **Where:** `src/ch04_02_solutions.tex:74`
- **Class:** A fidelity — **Severity:** suggestion
- **Now:**
```
de desplazarse unas junto a otras y de girar.
```
- **Proposed:**
```
de deslizarse unas respecto de otras y de girar.
```
- **Reason:** "move past one another": *unas junto a otras* says alongside each other.

### E34
- **Where:** `src/ch04_04.tex:144`; `src/ch04_04.tex:501`; `src/ch04_04_practice.tex:34`
- **Class:** B language or term — **Severity:** suggestion
- **Now (a, `src/ch04_04.tex:144`):**
```
integral es la suma de estas áreas, la regla del trapecio, y
```
- **Proposed (a, `src/ch04_04.tex:144`):**
```
integral es la suma de estas áreas, la regla del trapecio (también regla de los trapecios), y
```
- **Now (b, `src/ch04_04.tex:501`):**
```
La regla práctica basada en
```
- **Proposed (b, `src/ch04_04.tex:501`):**
```
La regla práctica (también regla general) basada en
```
- **Now (c, `src/ch04_04_practice.tex:34`):**
```
para formar tetraóxido de dinitrógeno, incoloro,
```
- **Proposed (c, `src/ch04_04_practice.tex:34`):**
```
para formar tetraóxido de dinitrógeno (también tetróxido), incoloro,
```
- **Reason:** First uses in the whole book of three term-base F rows with an equivalent "[once: yes]" (trapezoid rule, rule of thumb, dinitrogen tetroxide); the translator named only rows of sections 4.x. None has a \term, so whether to name them here is a question for OS (see list).

### E35
- **Where:** `src/ch04_03_practice.tex:46`
- **Class:** D completeness — **Severity:** suggestion
- **Now:**
```
\val{s43-p1-gas-rate} Btu de calor de combustible
```
- **Proposed:**
```
\val{s43-p1-gas-rate} Btu (unidades térmicas británicas) de calor de combustible
```
- **Reason:** R59e: a customary unit most Spanish-speaking students do not know; words only, no number added.

### E36
- **Where:** `src/ch04_03.tex:410`
- **Class:** D completeness — **Severity:** suggestion
- **Now:**
```
(también coeficiente de rendimiento), COP,
```
- **Proposed:**
```
(también coeficiente de rendimiento), COP (del inglés \en{coefficient of performance}),
```
- **Reason:** R59c: the letters of COP match neither Spanish name, so the English expansion is where the letters need it.
## Counts

| Class | error | should-fix | suggestion | Total flags |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 2 | 1 | 3 |
| B language or term | 0 | 12 | 3 | 15 |
| C fluency | 0 | 8 | 7 | 15 |
| D completeness | 0 | 1 | 2 | 3 |
| **All** | **0** | **23** | **13** | **36** (53 places) |

Paragraphs with at least one should-fix: about 25 of about 256 (249 paragraphs, items and solutions in the 13 source
files, plus the 7 alt texts and long descriptions), about 10 %.

## Verdict

To a Spanish-speaking professor the chapter reads as fluent, correct university Spanish: the argument flows, the
register and the term base hold, and the quantitative phrasings follow R43d almost everywhere. The meaning is the
English one throughout: no number, sign, condition, held-fixed quantity or distinction (heat/enthalpy, system/
surroundings, reversible/irreversible) changed; the two fidelity flags are ambiguities of direction or scope, not
changed claims. What remains is a layer of literal choices (*gruesa*, *en el camino hacia arriba*, *pone un número*,
*mueble*, *mover* for "drive") and four places where an equivalent named elsewhere reappears as a plain word.

## For OS

1. **Term-base F rows first used in Chapter 4 without a `\term`** (E34): trapezoid rule (*regla de los trapecios*),
   rule of thumb (*regla general*), dinitrogen tetroxide (*tetróxido*). Name each equivalent at its first use in the
   book, or only where a `\term` defines it (then never, for these three)? The same gap is book-wide: *puente de
   hidrógeno*, *balón*, *émbolo*, *línea de puntos* and *círculos abiertos* are "[once: yes]" in the term base but no
   chapter source names them (grep of `src/`, 2026-11-24), although Chapters 0–3 already use *enlace de hidrógeno*,
   *matraz*, *pistón* and *punteada*.
2. **"rendimiento" named twice in one section** (4.3, lines 60 and 410), for efficiency and inside "coeficiente de
   rendimiento" (COP), both as the term base asks (rows 4.03; the COP row is open (native)). A reader who learns
   *rendimiento* = efficiency then meets it in a second quantity; dropping *coeficiente de rendimiento* as the named
   equivalent of COP would avoid it.
3. **New subscript *W*<sub>igual</sub>** (translator's note 2; *W*<sub>even</sub>, "even split"): not in §6a; it reads
   as Spanish, so it needs no explanation, but the table should list it.
4. **Btu and kilowatt-hora** (challenge R4.6, E35): R59e asks for the metric value of a customary unit, but
   the English computes only the ratio; the proposal adds words only.

## Source wording? (R43c, for the English 2.2 candidate list)

1. `book/src/ch04_01.tex:169` (the translator's item): "falls to half its peak value at a fraction 0.19 away from
   the even split" can be read as "at the fraction 0.19"; "when the fraction is 0.19 away from one half".
2. `book/src/ch04_03.tex:165-167`: "the adiabatic compression at the end takes exactly the same amount back" does
   not say who takes what back; "requires exactly the same amount of work" (E1).
3. `book/src/ch04_03_practice.tex:21`: "the least work it needs on each day" refers to days the question never
   introduces (the solution calls them the mild and the cold day); "at each of the two outdoor temperatures" (E2).
