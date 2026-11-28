# Check flags, Chapter 15 (Spanish full run)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort, a fresh agent, not the translator. Flags only; nothing else was edited.
- **Date and time:** 2026-11-24T22:43 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 (in full); `spec/termbase_es_book.md` 0.3 (header, section A, section D
  13.01-15 in full; every "[once: yes]" equivalent scanned by script over the Ch. 15 sources and strings);
  `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5; CLAUDE.md hard rules 1-4; orchestrator rules (*rapidez*
  never names a rate; Δ symbols masculine; gas names in words in alt texts).
- **Files read:** English `book/src/ch15_opener.tex`, `ch15_0{1,2,3}{,_practice,_solutions}.tex` (English 2.1,
  commit 0130b9a0; no change to these files since); Spanish `translations/es/src/ch15_*.tex` (10 files),
  `strings/ch15_0{1,2,3}.py`, the generated `build/compute/out/ch15_0{1,2,3}_es.tex`; the translator's
  `checks/ch15/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.
- **Build checked:** `es_tr15.pdf` (22:27 ET) and `build/html_es_tr15/`. PDF read with `pdftotext -layout`; HTML
  data-table headers and `<details>` summaries read; the six figure previews in `build/look/es_ch15_*.png` looked at
  (two in full: barrier, oscillator densities; no label collisions).

## Mechanical results

- Gate `es_tr15` (orchestrator): PDF/UA-2 pass, axe 0, reflow 0, labels 60 compared, 0 differ, fallbacks 0.
- `english_left.py es_tr15.pdf build/html_es_tr15 --allow checks/english_allow.txt`: **0 hits, 0 allowed.**
- `collisions_es.py es_tr15.pdf`: 2 candidates, both false (the displayed fraction 1 eV / 0.0381 eV nm² of 15.2 and
  of Example 15.2).
- `numbers_es.py` (rerun after the orchestrator's fix for pairs like (1,2)): 10 files, **0 problems** (`\val` 123, 23,
  110, 190, 18, 110, 156, 17, 142, 5). The gate's `numbers.txt` still shows the three pre-fix false alarms.
- Structure (own script, English against Spanish, every file, comments stripped): same `\label`, `\ref`, `\eqref`,
  `\val` sets, same environments, `\step`, `\term`, `\SI`, `\index`, practice items, challenges and solutions in the
  English order. Two harmless differences: one added `\en{scanning tunneling microscope}` (15.2, R59c), and in
  `ch15_01_solutions.tex` (balloon, part c) two `\val` change order inside one sentence.
- HTML data-table headers all Spanish (*Grupos CH*, *Electrones π, N*, *Estado / Cuadrado / Alargado*, *Molécula*,
  *Cociente hν/(kBT)*, *clásica, 1*, *ψ0 (normalizada)*); `arcsen` printed in the PDF and the HTML; *sen* in every
  label.
- Named-once equivalents: *condición de frontera* (15.1), *modelo de electrones libres* (15.1), *microscopio de
  barrido por efecto túnel* (15.2), *constante elástica* (15.3), each once, in parentheses at its `\term`; none occurs
  in `ch0*_*.tex` or `ch1[0-4]_*.tex`, and none is used again in Ch. 15 (sources and strings). No other "[once: yes]"
  equivalent occurs as a plain word (*valor absoluto*, *celda*, *rapidez*, *autovalor*, *niveles energéticos*,
  *julio*: none). *banda prohibida* (band gap) is used without a `\term`, as the English has none, so *brecha de
  energía* is rightly not named here.
- Orchestrator rules: no *rapidez*; no Δ with an article; the only alt-text formulas are Ag(111) and CdSe (in words:
  *seleniuro de cadmio*), no gas name. Register: *nosotros* in the text, *usted* in every exercise, Ahora usted and
  challenge; no *tú*, *vos*, *vosotros*. *momento lineal* at the first use (15.1), then *momento*. Percent `\,\%`;
  “…” quotation marks; R32 references; no R38 (a) word, no *devuelve*, *por un factor*, *por qué factor*, *despejada
  para*, *razón* as ratio. R43d "veces mayor / más delgada / más lejos": five places (E14-E17, E31-E32).
- Pilot patterns of `review_pilot_gpt.md`: none recurs as such; the new pattern here is "lowest" rendered as
  *inferior* / *más bajo* with an indefinite article (E1, E22), which reads as "lower".
- Doubtful wording, searched (E of the role): *cara* for the face of a barrier (15.2, eight uses). A web search for
  *bordes / caras de la barrera* in Spanish lecture notes found neither phrase; OpenStax Física universitaria 3 §7.6
  and UNAM Química cuántica notes describe the barrier without naming its faces. Absence is weak evidence; for OS 1.

## Flags

Line numbers are those of the Spanish file. "\n" in Now and Proposed marks a line break of the source (no Now string
contains a TeX macro beginning with `\n`). Every Now string occurs exactly once in its file (checked by script).

**E1.** Where: `src/ch15_01.tex:19`. Class: A. Severity: should-fix.
Now: `con un peldaño inferior que queda por encima de cero`
Proposed: `y cuyo peldaño más bajo queda por encima de cero`
Reason: *un peldaño inferior* is "a lower rung"; the English says the lowest rung lies above zero.

**E2.** Where: `src/ch15_01.tex:111-112`. Class: B. Severity: should-fix.
Now: `los niveles están cuatro veces\nmás separados`
Proposed: `la separación entre los niveles\nse cuadruplica`
Reason: R43d: *n veces más separados* reads as n or n + 1 times; "four times as far apart".

**E3.** Where: `src/ch15_01.tex:212`. Class: B. Severity: should-fix.
Now: `Este valor cuadrático medio es lo que`
Proposed: `Este valor medio del cuadrado es lo que`
Reason: R43g: Spanish *valor cuadrático medio* names the root-mean-square value; the English means the mean square ⟨p²⟩ (and line 117 rightly uses *momento cuadrático medio* for the rms momentum).

**E4.** Where: `src/ch15_01.tex:278`. Class: A. Severity: should-fix.
Now: `la parte cuántica se aparta de ella como máximo en`
Proposed: `la probabilidad cuántica se aparta de ella como máximo en`
Reason: R43f: *la parte cuántica* reads as the second (oscillating) term of the formula; the English "quantum share" is the whole quantum probability, which differs from the classical share by at most 1/(nπ).

**E5.** Where: `src/ch15_01.tex:327`. Class: C. Severity: should-fix.
Now: `una caja cuya longitud fija la molécula.`
Proposed: `una caja cuya longitud viene dada por la molécula.`
Reason: pronoun rule: *cuya longitud fija la molécula* also reads "whose length fixes the molecule".

**E6.** Where: `src/ch15_01.tex:188-189`. Class: C. Severity: suggestion.
Now: `porque la ecuación de Schrödinger lee la energía cinética en\nlo pronunciada que es la curvatura de la función de onda`
Proposed: `porque, en la ecuación de Schrödinger, la energía cinética\ndepende de cuánto se curva la función de onda`
Reason: *leer X en lo pronunciada que es* is a literal rendering of "reads the kinetic energy from how sharply".

**E7.** Where: `src/ch15_01.tex:56`. Class: B. Severity: suggestion.
Now: `solo se cumple donde la energía potencial es finita`
Proposed: `se cumple solo donde la energía potencial es finita`
Reason: R43d "only if" row: *solo* before the verb also allows "merely holds"; the English restricts where.

**E8.** Where: `src/ch15_01_solutions.tex:94`. Class: C. Severity: should-fix.
Now: `que para este $n$ es $2/n$ con muchas cifras,`
Proposed: `que para este $n$ coincide con $2/n$ en muchas cifras,`
Reason: *es 2/n con muchas cifras* is not Spanish for "is 2/n to many figures".

**E9.** Where: `src/ch15_02.tex:18-20`. Class: C. Severity: should-fix.
Now: `lo que explica la\ncorriente de \val{s152-stm-year}, una enzima que hace pasar hidrógeno a través de su barrera y un\nanillo de átomos que encierra electrones.`
Proposed: `lo que explica la\ncorriente de \val{s152-stm-year}, el paso de hidrógeno a través de la barrera de una enzima y el\nconfinamiento de electrones por un anillo de átomos.`
Reason: *explicar una enzima, un anillo*: in Spanish one explains a phenomenon, not an object (R43e).

**E10.** Where: `src/ch15_02.tex:81`. Class: B. Severity: should-fix.
Now: `Su factor previo se descompone como`
Proposed: `Su prefactor se descompone como`
Reason: *factor previo* is not a Spanish term; 14.2 (solutions) writes *prefactor*.

**E11.** Where: `src/ch15_02.tex:360-361`. Class: A. Severity: should-fix.
Now: `la amplitud disminuye aproximadamente en el factor\n$\mathrm{e}^{-\kappa d}$.`
Proposed: `la amplitud disminuye, multiplicándose aproximadamente por el factor\n$\mathrm{e}^{-\kappa d}$.`
Reason: R43d "falls by the factor f (f < 1)": *disminuye en el factor f* means divided by f, which for f = e^{−κd} would be an increase. Source wording too (list below).

**E12.** Where: `src/ch15_02.tex:361`. Class: B. Severity: should-fix.
Now: `La probabilidad de encontrar la partícula va como $|\psi|^2$`
Proposed: `La probabilidad de encontrar la partícula es proporcional a $|\psi|^2$`
Reason: *ir como* calques "goes as"; Spanish says *es proporcional a* or *varía como*.

**E13.** Where: `src/ch15_02.tex:469-470`. Class: C. Severity: should-fix.
Now: `y el único átomo del\nvértice de la punta que está más cerca de ella.`
Proposed: `y el único átomo del\nvértice de la punta que está más cerca de la superficie.`
Reason: pronoun rule: *ella* can point to *la punta* as well as *la superficie*.

**E14.** Where: `src/ch15_02.tex:480`. Class: B. Severity: should-fix.
Now: `$\val{s152-mh-me}^{1/2}=\val{s152-rh}$ veces mayor.`
Proposed: `$\val{s152-mh-me}^{1/2}=\val{s152-rh}$ veces el del electrón.`
Reason: R43d and term base "times larger": *n veces mayor* reads as n or n + 1.

**E15.** Where: `src/ch15_02.tex:482`. Class: B. Severity: should-fix.
Now: `necesita una barrera \val{s152-rh} veces más delgada,`
Proposed: `necesita una barrera más delgada en un factor de \val{s152-rh},`
Reason: R43d: *n veces más delgada* (as *n veces más pequeño*); *menor en un factor de n*.

**E16.** Where: `src/ch15_02_solutions.tex:54`. Class: B. Severity: should-fix.
Now: `debe ser \val{s152-rh4} veces más delgada,`
Proposed: `debe ser más delgada en un factor de \val{s152-rh4},`
Reason: as E15.

**E17.** Where: `src/ch15_02.tex:491`. Class: B. Severity: should-fix.
Now: `\val{s152-rd4} veces mayor, y la fracción transmitida`
Proposed: `mayor en un factor de \val{s152-rd4}, y la fracción transmitida`
Reason: as E14; matches line 488, *mayor en el factor*.

**E18.** Where: `src/ch15_02_solutions.tex:105`. Class: B. Severity: should-fix.
Now: `$\kappa_\mathrm{H}$ es la misma, así que`
Proposed: `$\kappa_\mathrm{H}$ es el mismo, así que`
Reason: the same file writes *el mismo $\kappa$* (line 85); one gender for the symbol.

**E19.** Where: `src/ch15_02.tex:175-176`. Class: C. Severity: suggestion.
Now: `La simetría produce degeneración, y\nromper la simetría la elimina.`
Proposed: `La simetría produce degeneración, y\nal romper la simetría la degeneración desaparece.`
Reason: pronoun rule: *la* can point to *simetría* (nearest) or *degeneración*.

**E20.** Where: `src/ch15_02.tex:243-244`. Class: C. Severity: suggestion.
Now: `Además, un electrón que se mueve a través de un cristal es empujado y atraído\npor los iones de la red cristalina.`
Proposed: `Además, los iones de la red cristalina empujan y atraen a un electrón que se mueve a\ntravés de un cristal.`
Reason: R35: passive with *ser* where Spanish uses the active.

**E21.** Where: `src/ch15_02.tex:38`. Class: C. Severity: suggestion.
Now: `Como cada término del paréntesis contiene una sola dirección,`
Proposed: `Como cada término del paréntesis se refiere a una sola dirección,`
Reason: R43e: a term does not "contain" a direction ("involves only one direction").

**E22.** Where: `src/ch15_03.tex:194-195`. Class: A. Severity: should-fix.
Now: `y añade un rasgo, un nivel más bajo situado medio escalón\npor encima del fondo del pozo.`
Proposed: `y añade un rasgo: su nivel más bajo está medio escalón\npor encima del fondo del pozo.`
Reason: *un nivel más bajo* is "a lower level"; the English feature is the lowest level, half a step up (as E1).

**E23.** Where: `src/ch15_03.tex:95-96`. Class: C. Severity: should-fix.
Now: `Sube abruptamente cuando los átomos\nse aproximan más, un pozo de la forma que`
Proposed: `Sube abruptamente cuando los átomos\nse aproximan más. Resulta así un pozo de la forma que`
Reason: trailing apposition (P3): *un pozo* hangs after the clause and seems to name the approach.

**E24.** Where: `src/ch15_03.tex:143-144`. Class: C. Severity: should-fix.
Now: `la magnitud que fijaba la velocidad relativa de\ndos moléculas que chocan en la ecuación~\ref{eq-ch11-cls-vrel}.`
Proposed: `la magnitud que, en la ecuación~\ref{eq-ch11-cls-vrel}, fijaba la velocidad relativa de\ndos moléculas que chocan.`
Reason: *moléculas que chocan en la ecuación* (molecules colliding in the equation).

**E25.** Where: `src/ch15_03.tex:163`. Class: C. Severity: should-fix.
Now: `lleva el \val{s153-rm-hshare}\,\% de cada estiramiento`
Proposed: `aporta el \val{s153-rm-hshare}\,\% de cada estiramiento`
Reason: R43e: *llevar un porcentaje del estiramiento* calques "carries".

**E26.** Where: `src/ch15_03.tex:380-381`. Class: C. Severity: should-fix.
Now: `Tiene \val{s153-pb15-peaks} máximos\nentre los puntos de retorno, situados en $y=\pm\val{s153-vbig-tp}$.`
Proposed: `Entre los puntos de retorno,\nsituados en $y=\pm\val{s153-vbig-tp}$, tiene \val{s153-pb15-peaks} máximos.`
Reason: *situados* agrees with *máximos* as well as *puntos de retorno*; the peaks are not at ±5.57.

**E27.** Where: `src/ch15_03.tex:382`. Class: A. Severity: should-fix.
Now: `y la curva clásica pasa por la mitad de ellos.`
Proposed: `y la curva clásica pasa por en medio de ellos.`
Reason: *pasa por la mitad de ellos* also reads "passes through half of them"; the English "runs through their middle".

**E28.** Where: `strings/ch15_03.py:102` (s153-fig2-long). Class: A. Severity: should-fix.
Now: `pasa por la mitad de las `
Proposed: `pasa por en medio de las `
Reason: as E27; read aloud "through half of the oscillations".

**E29.** Where: `src/ch15_03.tex:521`. Class: C. Severity: should-fix.
Now: `las masas de los núcleos no intervienen en ella.`
Proposed: `las masas de los núcleos no intervienen en la energía potencial.`
Reason: pronoun rule: *ella* follows *la aproximación habitual*; the English "it" is the potential energy.

**E30.** Where: `src/ch15_03.tex:518`. Class: B. Severity: should-fix.
Now: `Con la masa reducida y la escalera de niveles a mano,`
Proposed: `Una vez establecidas la masa reducida y la escalera de niveles,`
Reason: *a mano* is "handy" or "by hand", a calque of "in hand".

**E31.** Where: `src/ch15_03_solutions.tex:65`. Class: B. Severity: should-fix.
Now: `cuyo punto de retorno está \val{s153-p2-q} veces más lejos que la amplitud de un`
Proposed: `cuyo punto de retorno está a una distancia de \val{s153-p2-q} veces la amplitud de un`
Reason: R43d: *n veces más lejos que* reads as n or n + 1; "lies q times as far out as".

**E32.** Where: `src/ch15_03_solutions.tex:116`. Class: B. Severity: should-fix.
Now: `hace que el punto de retorno sea $3^{1/2}$ veces mayor,`
Proposed: `multiplica el punto de retorno por $3^{1/2}$,`
Reason: as E14.

**E33.** Where: `src/ch15_03.tex:215-216`. Class: C. Severity: suggestion.
Now: `y probamos la\nfunción de prueba`
Proposed: `y ensayamos la\nfunción de prueba`
Reason: P5: *probamos … de prueba*, the same stem twice.

**E34.** Where: `src/ch15_03.tex:314`. Class: C. Severity: suggestion.
Now: `termina en los puntos de retorno (puntos),`
Proposed: `termina en los puntos de retorno (marcados con puntos),`
Reason: *(puntos)* after *puntos de retorno* reads as a repetition, not as the plot mark.

**E35.** Where: `src/ch15_03.tex:283`. Class: B. Severity: suggestion.
Now: `un paso $\mathrm{d}x$ es igual a`
Proposed: `un incremento $\mathrm{d}x$ es igual a`
Reason: term base: *paso* is the step of a calculation; the element dx is *incremento*.

**E36.** Where: `src/ch15_03.tex:504`. Class: C. Severity: suggestion.
Now: `rara vez aportan un escalón así,`
Proposed: `rara vez aportan un escalón de ese tamaño,`
Reason: *Así, … un escalón así* in one sentence (P5).

**E37.** Where: `src/ch15_03_practice.tex:24`. Class: C. Severity: suggestion.
Now: `de la masa reducida de este del ejemplo~\ref{ex-ch15-osc-hcl}.`
Proposed: `de la masa reducida del $\mathrm{H^{35}Cl}$ hallada en el ejemplo~\ref{ex-ch15-osc-hcl}.`
Reason: *de este del ejemplo* stacks two *de* and leaves *este* to point to the right molecule.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 6 | 0 | 6 |
| B language or term | 0 | 12 | 2 | 14 |
| C fluency | 0 | 9 | 8 | 17 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **0** | **27** | **10** | **37** |

About 25 of about 230 paragraphs, items and figure texts (about 155 prose paragraphs and boxes, 62 practice items and
solutions, 13 alt texts and long descriptions) carry a should-fix: about 11 %.

## Verdict

The chapter reads as competent, clear university Spanish with the right register, the term base followed and every
number, figure text and table in order; a Spanish-speaking professor would notice a dozen sentences built from English
(*explica una enzima*, *va como*, *a mano*, *lleva el 97 %*) and the recurring *n veces mayor / más delgada*. The
meaning is the English one except where a word choice shifts it: "lowest" rendered as *un peldaño inferior* / *un
nivel más bajo* (E1, E22), *disminuye en el factor e^{−κd}* (E11), *la parte cuántica* (E4) and *pasa por la mitad de
ellos* (E27-E28); none changes a number or an equation.

## For OS

1. *cara* for the face of a barrier or wall (15.2: *la cara de la pared*, *las dos caras*, *la cara opuesta*, *la
   propia cara*, eight uses; also 15.2 solutions): no Spanish source found that names the faces of a potential
   barrier; *borde* or *extremo* may be what a lecture says. Native reviewer; not flagged.
2. Term-base row "times larger / smaller / faster" is open (native) and R43d lists only *más grande / más rápido*;
   translators keep writing *veces mayor*, *veces más delgada*, *veces más lejos* (E14-E17, E31-E32). Suggest the row
   and R43d name these forms explicitly.
3. *valor cuadrático medio* (E3): Spanish uses it for the rms value; the book needs separate words for ⟨p²⟩ (mean
   square) and its root. A term-base row ("mean square: *valor medio del cuadrado*") would settle it book-wide.
4. Translator's open choices, no evidence against them: *x*<sub>r</sub> for *x*<sub>tp</sub> (§6a, open native),
   *resorte* (not *muelle*), *cianina de trimetino*, *nucleido*, *lipoxigenasa-1 de soja*.

## Source wording? (R43c; English 2.2 candidates)

- `book/src/ch15_02.tex:340`: "the amplitude falls roughly by the factor e^{−κd}": falling by a factor below 1 is
  loose (falling by a factor f usually means dividing by f); "is multiplied by the factor e^{−κd}" would be exact (as
  pilot S25-1; E11).
- `book/src/ch15_03_practice.tex:59-61` and `ch15_03_solutions.tex:139`: *a* is the Gaussian width there but the
  exponent constant μω/(2ħ) in Derivation 15.x (`ch15_03.tex:204-248`) (translator's item 1, confirmed); a third *a*
  is the amplitude in the integral of `ch15_03_practice.tex:69` (`arcsin(x/a)`), and 15.2's corral caption uses *a*
  for a semi-major axis. Candidate: σ for the width, *x*<sub>tp</sub> in the integral.
- `book/src/ch15_01.tex:263`: "the quantum share departs from it by at most 1/(nπ)": "share" can be read as the
  second, oscillating term; "the quantum probability" would be unambiguous (E4).
