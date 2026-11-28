# Chapter 20 check flags (Spanish edition)

- **Checker:** Spanish chapter checker (role `translations/es/agents/checker_es.md` v1), fresh agent, not the translator.
- **Model:** Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date and time:** 2026-11-24, 23:37 ET (`sh pilot/now_et.sh`: 2026-11-24T23:36:47).
- **Source:** English 2.1, `book/src/ch20_*` at commit 0130b9a0.
- **Files read in full:** `translations/es/src/ch20_opener.tex`, `ch20_01..04.tex`, `ch20_0N_practice.tex`, `ch20_0N_solutions.tex`
  (13 files); `translations/es/strings/ch20_01..04.py`; the English counterparts in `book/src/` and the figure texts in
  `book/compute/ch20/ch20_01..04.py`; generated text `translations/es/build/compute/out/ch20_0N_es.tex`; alt texts,
  long descriptions and data tables in `translations/es/build/html_es_tr20/Ch20.S1-S4.html`; `pdftotext -layout` of
  `es_tr20.pdf`; the translator's `checks/ch20/notes.md`, `titles.md`, `terms_new.md`, `english_issues.md`.
- **Rules read:** CLAUDE.md, `checker_es.md`, `translator_es.md` v2.1 (lessons), `estilo_es.md` 0.4, term base 0.3
  (sections A, B, C, D, F, G in full; section E by grep for "[once: yes]" rows), `strings_glossary_es.md`,
  `strings/README.md`, `checks/pilot_check.md`, `checks/review_pilot_gpt.md`, `translations/de/checks/os_comments_2026-11-23.md` P3-P5.
- **Build checked:** `translations/es/es_tr20.pdf` (2026-11-24 23:19) and `build/html_es_tr20/` (23:23); every Spanish
  source and strings file is older (latest 23:16), so no rebuild. Gate evidence in `build/gate/es_tr20/`.

## Mechanical results

- **Structure** (own script, comments stripped, every file against its English counterpart): `\label`, `\ref`,
  `\eqref`, `\val` (keys and order), `\begin{}`, `\item`, `\term`, practice and challenge items, `\solution`,
  `\figimage`, `\step`, `\index`: identical in all 13 files.
- **`numbers_es.py`** (gate `numbers.txt`): 13 files, 0 problems.
- **`english_left.py es_tr20.pdf build/html_es_tr20 --allow checks/english_allow.txt`:** 0 hits, 0 allowed. Gate
  `fallbacks.txt`: 0 fallbacks.
- **`collisions_es.py es_tr20.pdf`:** 5 candidates, all false hits ("H 1s" in the table and in a solution, a figure
  label "18.6 eV 20", the fraction "27.211 eV / 1 E_h" in Example 20.x). It does not catch one real R41 case found by
  reading: "ese enlace iguala a 1 M[0, N − 1]" (E3).
- **Named-once equivalents in Chapter 20:** *orbitales moleculares deslocalizados* (20.1, as the English parenthesis),
  *teoría de Hückel*, *autovector*, *energía de orbital*, *SCF* (with CAC), *funciones base*, *orbitales tipo Slater*,
  *base mínima*, *base de valencia desdoblada*, *método de cúmulos acoplados*, *funcional de intercambio-correlación*,
  *optimización geométrica*. Grep of `translations/es/src/ch0*_*.tex ch1*_*.tex`: none of them is named in an earlier
  chapter (the one hit, "energía de orbitales moleculares" in ch19_03, is another phrase). Each is named at its
  `\term`. Used again as a plain word: *base mínima* once (E5). Every other "[once: yes]" equivalent of the term base:
  no plain use in the chapter (*razón* 7 times, all "reason"; *valor absoluto* 7 times, all for real numbers, allowed).
- **Other greps:** *rapidez*, *tasa*, "ecuación de velocidad", "la Δ", "temperatura absoluta", "en equilibrio",
  *devuelve*, "por qué factor", "veces más", *asumir*, *rango*, *evidencia*, *remover*, *tú/vos/vosotros*: none.
  Chemical formulas in `-alt`/`-long`: none except the generic AH2 and "H–A–H" (no gas named by formula).
- **Generated text:** word values (*ocho*, *cuatro*, *diez*, *treinta*) agree in gender. The English long description
  `s203-fig1-long` computes "four" (`WORDS[NIT]`); the Spanish template types *cuatro* because the tool does not make it
  a placeholder (pilot S25-4 again; correct today, stale if the script changes; for OS item 3).

## Flags

### Section 20.1

**E1.** Where: `src/ch20_01.tex:35`. Class: B. Severity: should-fix.
Now: `que llegan al nivel vibracional más bajo de cada estado del ion.`
Proposed: `que corresponden al nivel vibracional más bajo de cada estado del ion.`
Reason: an energy does not "arrive at" a level (R43e calque of "reach").

**E2.** Where: `src/ch20_01.tex:148`. Class: C. Severity: should-fix.
Now: `Este paso los mezcla con pesos desiguales, un cambio de base`
Proposed: `Este paso los mezcla con pesos desiguales; es un cambio de base`
Reason: the trailing apposition stands after "pesos desiguales" and names the weights a change of basis (R43f).

**E3.** Where: `src/ch20_01.tex:307`. Class: B. Severity: should-fix.
Now: `Por encima de ellos están dos orbitales p`
Proposed: `Por encima de ellos hay dos orbitales p`
Reason: an indefinite subject is introduced with *haber*, not *estar*.

**E4.** Where: `src/ch20_01_solutions.tex:53-54` (two lines). Class: B. Severity: should-fix.
Now (line break included):
```
es la de mayor
pendiente.
```
Proposed: `es la de pendiente más pronunciada.`
Reason: the 3a1 curve falls; a steeper negative slope is *más pronunciada*, not *mayor* (translator lesson).

**E5.** Where: `src/ch20_01_solutions.tex:70-71`. Class: C. Severity: should-fix.
Now: `orbital, que no cambia ni su cuadrado ni la densidad.`
Proposed: `orbital, un cambio que no altera ni su cuadrado ni la densidad.`
Reason: *que* attaches to the nearer *orbital*, not to the change of sign (pronoun rule).

**E6.** Where: `src/ch20_01.tex:153`. Class: B. Severity: suggestion.
Now: `Estos son las orejas de conejo`
Proposed: `Son las orejas de conejo`
Reason: "Estos son las…" mixes the gender of the pairs with the predicate; the subject is clear without it.

**E7.** Where: `src/ch20_01.tex:139`. Class: B. Severity: suggestion.
Now: `describe. En la imagen orbital`
Proposed: `describa. En la imagen orbital`
Reason: after *sea cual sea* the relative clause takes the subjunctive.

**E8.** Where: `src/ch20_01.tex:326`. Class: B. Severity: suggestion.
Now: `de modo que desciende bruscamente y`
Proposed: `de modo que desciende de forma pronunciada y`
Reason: *bruscamente* suggests a sudden jump; the English "falls steeply" is a steep, smooth fall (same word in the walsh alt and long description and in two solutions; the editor may align them).

**E9.** Where: `src/ch20_01.tex:339`. Class: C. Severity: suggestion.
Now: `No puede dar el propio ángulo`
Proposed: `El diagrama no puede dar el propio ángulo`
Reason: after the colon clause about *una molécula*, the null subject reads first as the molecule.

**E10.** Where: `src/ch20_01.tex:96`. Class: C. Severity: suggestion.
Now: `niveles de pares solitarios diferentes en la parte superior`
Proposed: `niveles distintos de pares solitarios en la parte superior`
Reason: *diferentes* can attach to the pairs; the English says the two levels are unlike.

**E11.** Where: `src/ch20_01_practice.tex:13`. Class: B. Severity: suggestion.
Now: `y asigne cada uno a uno`
Proposed: `y haga corresponder cada ángulo con uno`
Reason: "cada uno a uno" is a stumble.

**E12.** Where: `src/ch20_01_practice.tex:25` and `src/ch20_01_solutions.tex:48`. Class: B. Severity: suggestion.
Now: `seguir cerca del del agua` / Proposed: `seguir cerca del valor del agua`
Now: `dejar el ángulo cerca del del agua` / Proposed: `dejar el ángulo cerca del valor del agua`
Reason: "del del" reads as a slip.

### Section 20.2

**E13.** Where: `src/ch20_02.tex:215`. Class: B. Severity: should-fix.
Now: `ese enlace iguala a 1 \texttt{M[0, N - 1]} y \texttt{M[N - 1, 0]}`
Proposed: `ese enlace da el valor 1 a \texttt{M[0, N - 1]} y a \texttt{M[N - 1, 0]}`
Reason: R41: "a 1 M[0, …" puts a number against code without a word; *igualar a 1 X* is also unclear.

**E14.** Where: `src/ch20_02.tex:414`. Class: C. Severity: should-fix.
Now: `longitud de onda, el orden`
Proposed: `longitud de onda, y este orden es el`
Reason: the apposition names the wavelength an order (R43f); result: "…de mayor longitud de onda, y este orden es el que explica los colores…".

**E15.** Where: `src/ch20_02_solutions.tex:71`. Class: B. Severity: should-fix.
Now: `C2--C3, gana enlace`
Proposed: `C2--C3, gana carácter enlazante`
Reason: "el enlace central gana enlace π" repeats the word and calques "gains π bonding".

**E16.** Where: `src/ch20_02_practice.tex:46`. Class: B. Severity: should-fix.
Now: `debería ganar enlace`
Proposed: `debería ganar carácter enlazante`
Reason: same as E15 ("¿qué enlace … debería ganar enlace π?").

**E17.** Where: `src/ch20_02.tex:292-293`. Class: C. Severity: suggestion.
Now: `un valor intermedio entre el` / Proposed: `un valor intermedio entre el del`
Now: `y el doble enlace del eteno,` / Proposed: `y el del doble enlace del eteno,`
Reason: the value lies between the lengths of the two bonds, not between the bonds (R43f).

**E18.** Where: `src/ch20_02.tex:167`. Class: B. Severity: suggestion.
Now: `La fila $j$ de las ecuaciones reducidas dice`
Proposed: `La fila $j$ de las ecuaciones reducidas es`
Reason: *dice* calques "reads".

**E19.** Where: `src/ch20_02.tex:4`. Class: C. Severity: suggestion.
Now: `sobre todos sus carbonos baja su`
Proposed: `sobre todos sus carbonos baja la`
Reason: *su energía* can be the molecule's; the English lowers the π electrons' energy (result "baja la energía").

### Section 20.3

**E20.** Where: `src/ch20_03.tex:38`. Class: C. Severity: should-fix.
Now: `los demás por la repulsión de su distribución promedio.`
Proposed: `los demás por la repulsión de la distribución promedio de esos electrones.`
Reason: *su* can be the one electron's own distribution; the English means the others' average distribution.

**E21.** Where: `src/ch20_03.tex:105`. Class: B. Severity: should-fix.
Now: `El valor de partida es el orbital`
Proposed: `El punto de partida es el orbital`
Reason: an orbital is not a *valor* (R43g); the Math note's "guess" is a value, the starting guess here is a function.

**E22.** Where: `strings/ch20_03.py:86-87` (`s203-fig1-long`). Class: B. Severity: should-fix.
Now: `la energía del valor de partida, el orbital de un electrón solo sin`
Proposed: `la energía del orbital de partida, el de un electrón solo sin`
Reason: read aloud, "la energía del valor de partida" names the energy of a value; same cause as E21.

**E23.** Where: `src/ch20_03.tex:316`. Class: B. Severity: should-fix.
Now: `un archivo de texto sencillo`
Proposed: `un archivo de texto sin formato`
Reason: "plain text file" is *texto sin formato* (or *texto plano*); 20.4 already writes *texto sin formato* (E).

**E24.** Where: `src/ch20_03_practice.tex:38`. Class: B. Severity: should-fix.
Now: `del recuadro En la práctica “Cómo leer la línea`
Proposed: `del recuadro “En la práctica” titulado “Cómo leer la línea`
Reason: box names in running text take quotation marks (orchestrator rule; ch10, ch16, ch17 do so).

**E25.** Where: `src/ch20_03_solutions.tex:20`. Class: C. Severity: should-fix.
Now: `su signo negativo hace que alternen y, como no es mucho menor que`
Proposed: `su signo negativo hace que alternen y, como su valor absoluto no es mucho menor que`
Reason: the null subject follows "su signo"; the English means the size is not much below 1.

**E26.** Where: `src/ch20_03.tex:123`. Class: A. Severity: suggestion.
Now: `disminuye del mismo modo y cae sobre`
Proposed: `disminuye en la misma proporción y cae sobre`
Reason: the English "shrinks by the same factor" states the factor; *del mismo modo* only says "likewise".

**E27.** Where: `src/ch20_03.tex:10`. Class: B. Severity: suggestion.
Now: `cada electrón es empujado por todos los demás.`
Proposed: `todos los demás empujan a cada electrón.`
Reason: passive with *ser* and an agent reads translated (R35).

**E28.** Where: `src/ch20_03.tex:441`. Class: B. Severity: suggestion.
Now: `pone un número a esta diferencia`
Proposed: `cuantifica esta diferencia`
Reason: calque of "puts a number on".

**E29.** Where: `src/ch20_03_practice.tex:47`. Class: B. Severity: suggestion.
Now: `, escribiendo $\zeta$ para`
Proposed: `, donde $\zeta$ es`
Reason: "escribiendo ζ para el exponente" calques "writing ζ for"; result "donde ζ es el exponente en unidades de…".

**E30.** Where: `src/ch20_03.tex:240`. Class: B. Severity: suggestion.
Now: `en una suma de dos y una sola.`
Proposed: `en una suma de dos gaussianas y una gaussiana sola.`
Reason: "y una sola" leaves the noun to guess; the solution to P20.x already writes the full form.

### Section 20.4

**E31.** Where: `src/ch20_04.tex:469`. Class: B. Severity: error.
Now: `en TextEdit, en un Mac, elija primero Convertir a texto normal`
Proposed: `en Editor de Texto (TextEdit), en un Mac, elija primero Convertir a texto sin formato`
Reason: Apple's Spanish TextEdit guide names the app *Editor de Texto* and the command Formato > *Convertir a texto sin formato*; a student will not find *Convertir a texto normal* (translator's note 8 said unverified). Source: support.apple.com/es-lamr/guide/textedit/txted1019/mac.

**E32.** Where: `src/ch20_04.tex:247` (table caption). Class: A. Severity: should-fix.
Now: `son demasiado altos en varios puntos porcentuales.`
Proposed: `son varios por ciento más altos de lo debido.`
Reason: "several percent too high" is a relative error; *puntos porcentuales* are differences between two percentages.

**E33.** Where: `src/ch20_04.tex:537`. Class: A. Severity: should-fix.
Now: `Ninguna frecuencia vibracional puede ser imaginaria`
Proposed: `Ninguna frecuencia vibracional debe ser imaginaria`
Reason: the English "may" states a requirement of the check; *puede* reads as an impossibility, which the next sentences contradict.

**E34.** Where: `src/ch20_04.tex:32`. Class: B. Severity: should-fix.
Now: `de un instante a otro`
Proposed: `en cada instante`
Reason: *de un instante (momento) a otro* means "any moment now"; the English "from moment to moment" means at every instant (the section says *en cada instante* elsewhere).

**E35.** Where: `src/ch20_04.tex:282`. Class: B. Severity: should-fix.
Now: `que se comparan aquí son fundamentales, los saltos`
Proposed: `que se comparan aquí son bandas fundamentales, es decir, los saltos`
Reason: "las bandas … son fundamentales" reads first as "are essential".

**E36.** Where: `src/ch20_04.tex:221`. Class: B. Severity: should-fix.
Now: `La base mínima de HF/`
Proposed: `El conjunto de base mínima de HF/`
Reason: *base mínima* is the equivalent named once at the 20.3 `\term`; never again as a plain word.

**E37.** Where: `src/ch20_04.tex:443`. Class: B. Severity: should-fix.
Now: `recuadro En la práctica al final de esta subsección.`
Proposed: `recuadro “En la práctica” del final de esta subsección.`
Reason: box name in running text without quotation marks (as E24).

**E38.** Where: `src/ch20_04.tex:39`. Class: B. Severity: should-fix.
Now: `La energía que se pierde con este descuido es`
Proposed: `La energía que se pierde con esta omisión es`
Reason: *descuido* is carelessness by a person; "neglect" here is the method's omission.

**E39.** Where: `src/ch20_04.tex:83`. Class: C. Severity: should-fix.
Now: `enlaces se estiran al cruzarlos.`
Proposed: `enlaces se estiran al atravesar la barrera.`
Reason: *los* agrees with *enlaces* or *puntos de silla*, not with *barreras*; it reads "bonds stretch on crossing them (the bonds)".

**E40.** Where: `src/ch20_04.tex:162`. Class: B. Severity: should-fix.
Now: `una energía del metanol en una base grande tardó`
Proposed: `el cálculo de una energía del metanol en una base grande tardó`
Reason: an energy does not take time; the calculation does (R43e).

**E41.** Where: `src/ch20_04.tex:519` (table header). Class: B. Severity: should-fix.
Now: `Magnitud & Este libro & CCCBDB`
Proposed: `Magnitud & Cálculo del libro & CCCBDB`
Reason: the column is the book's run, not the book (English "Book's run").

**E42.** Where: `src/ch20_04_solutions.tex:29`. Class: B. Severity: should-fix.
Now: `las longitudes de enlace correlacionadas`
Proposed: `las longitudes de enlace de los métodos correlacionados`
Reason: "longitudes correlacionadas" reads as statistically correlated lengths.

**E43.** Where: `src/ch20_04.tex:113` (table header). Class: B. Severity: suggestion.
Now: `Parte (TZ)`
Proposed: `Fracción (TZ)`
Reason: caption and text call the share *fracción*; one word for one column.

**E44.** Where: `src/ch20_04.tex:341`. Class: B. Severity: suggestion.
Now: `es decir, cada una a la energía en una única estructura fija`
Proposed: `es decir, cada una calculada en una única estructura fija`
Reason: "cada una a la energía en…" is an elliptical stumble.

**E45.** Where: `src/ch20_04.tex:95`. Class: B. Severity: suggestion.
Now: `electrones sueltos`
Proposed: `electrones individuales`
Reason: *sueltos* (loose) is colloquial for "single electrons".

**E46.** Where: `src/ch20_04.tex:561`. Class: B. Severity: suggestion.
Now: `Una primera instalación puede detenerse todavía con un mensaje`
Proposed: `Aun así, una primera instalación puede detenerse con un mensaje`
Reason: *todavía* after the verb reads as "yet/still in time"; the English "can still stop" means "even so".

**E47.** Where: `strings/ch20_04.py:52` (`s204-fig-alt`). Class: B. Severity: suggestion.
Now: `según el tamaño de la base, metanol:`
Proposed: `frente al tamaño de la base para el metanol:`
Reason: ", metanol:" is a fragment when read aloud (check the 150-character limit after the change).

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 2 | 1 | 3 |
| B language or term | 1 | 18 | 15 | 34 |
| C fluency | 0 | 6 | 4 | 10 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **1** | **26** | **20** | **47** |

(E12 and E17 each carry two replacements.) Share of paragraphs with at least one should-fix or error: about 26 of
about 190 paragraph units (text paragraphs, captions, practice items, solutions), 14 percent.

## Verdict

The chapter reads as careful, correct university Spanish with the English book's physics, numbers and structure
intact: no changed sign, condition or quantitative relation, no English left, every `\val`, label and term in place,
and the R43d phrasings (factors, *veces el valor de*, *más alto de lo debido*) followed. What a Spanish-speaking
professor would mark is a layer of local translation residue: a few wrong idioms (*de un instante a otro*, *puntos
porcentuales*, *descuido*), referents left to the nearer noun (E2, E5, E14, E20, E25, E39), and one wrong software
label that would stop a student (E31).

## For OS

1. E31 (verified on Apple's Spanish TextEdit guide). The Notepad label "Tipo" / "Todos los archivos" was not
   verified on a Spanish Windows; a native user should check it once.
2. "Command" is *orden* throughout 20.3-20.4 (*la orden conda*, *ventana de órdenes*). Latin American course notes and
   software documentation mostly say *comando*; *orden* is Spain's usage. A term-base row is missing; not flagged.
3. Tool: the English long description `s203-fig1-long` computes "four" from `WORDS[NIT]`; the Spanish template types
   *cuatro* (pilot S25-4 repeated). Not wrong today; the figure tool should expose word values as placeholders.
4. *conjuntos de correlación consistente* (terms_new): Spanish theses use *bases de correlación consistente*; one web
   search found only English results (weak evidence); left for the native reviewer.
5. *valor/energía convergido(a)* is common in Spanish computational chemistry but not in the term base.

## Source wording? (English 2.2 candidate list)

- `book/src/ch20_04.tex:147-148`: "the square brackets mark a functional, a number computed from a whole function":
  the apposition calls the functional a number (it is the rule that turns a function into a number). The Spanish keeps
  the English.
- The translator's three items in `checks/ch20/english_issues.md` (20.3:113-114 "shrinks by a factor of about 0.07";
  20.1 solutions:44-45 "emptied orbital"; 20.1:168-169 the referent of "which") stand; the checker agrees with all three.

## Doubtful wording searched (E)

- *Convertir a texto normal*: Apple's Spanish guide writes *Convertir a texto sin formato* (support.apple.com/es-lamr/guide/textedit/txted1019/mac) → E31.
- *archivo de texto plano / sin formato*: both usual in Spanish how-to pages (lenovo.com/mx, pchardwarepro.com); *texto sencillo* not found → E23.
- *bases de correlación consistente*: search returned only English sources; no evidence either way.
