# Check flags, Chapter 19 (Spanish full run)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort, a fresh agent, not the translator. Flags only; nothing else was edited.
- **Date and time:** 2026-11-24T22:56 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 (in full); `spec/termbase_es_book.md` 0.3 (header, sections A, D 13.01-20,
  F and G in full; every "[once: yes]" equivalent of every section scanned by script over the Ch. 19 sources and
  strings); `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5; `agents/translator_es.md` 2.1 ("Lessons from the first
  checks"); CLAUDE.md hard rules 1-4.
- **Files read:** English `book/src/ch19_opener.tex`, `ch19_0{1,2,3,4}{,_practice,_solutions}.tex` (English 2.1,
  commit 0130b9a0; `git diff 0130b9a0 -- book/src/ch19_*` is empty); Spanish `translations/es/src/ch19_*.tex` (13
  files), `strings/ch19_0{1,2,3,4}.py`, the generated `build/compute/out/ch19_0{1,2,3,4}_es.tex` against the English
  `build/compute/out/ch19_0{1,2,3,4}.tex`; the translator's `checks/ch19/notes.md`, `terms_new.md`, `titles.md`,
  `english_issues.md`.
- **Build checked:** `es_tr19.pdf` (22:40 ET) and `build/html_es_tr19/` (22:44 ET), both newer than every source
  (latest source 22:36), so no rebuild. PDF read with `pdftotext -enc UTF-8 -layout`; HTML data-table headers,
  `<details>` summaries and `alt` attributes read; figure previews `build/look/es_ch19_02_orbitals.png`,
  `es_ch19_04_levels.png`, `es_ch19_04_ionic.png` looked at (no label collisions, the moved label in 19.2(b) is clear).

## Mechanical results

- Gate `es_tr19` (orchestrator): `numbers.txt` 13 files, 0 problems; `labels.txt` 83 labels compared, 0 differ.
- `english_left.py es_tr19.pdf build/html_es_tr19 --allow checks/english_allow.txt`: **0 hits, 0 allowed.** HTML
  scan for English function words and interface words: none.
- `collisions_es.py es_tr19.pdf`: 1 candidate, false (line 1106: the displayed coefficient formula of 19.4, a
  fraction set in two lines).
- Structure (own script, English against Spanish, every file, comments stripped): identical counts of `\label`,
  `\ref`, `\eqref`, `\val`, environments, `\item`, `\term`, `\opchemterm`, `\SI`, `\num`, `\step`, `\index`; same
  label order, same `\ref` and `\val` key sets. One harmless difference: in `ch19_02.tex` (S at 100 and 300 pm) two
  `\val` change order inside one sentence.
- HTML data-table headers all Spanish (*Distancia internuclear R/pm*, *Densidad enlazante/a₀⁻³*, *Orbital que perdió
  el electrón*, *Porcentaje de carácter iónico*, ...); the 19.4 level CSV keeps the English file's ASCII *sigma*,
  *1pi*, *chi_M* (as the English), translated around them.
- Named-once equivalents: *distancia de equilibrio* (19.1), *LCAO* (19.2, with *CLOA*), *integral de traslape*,
  *integral coulómbica*, *orbital de enlace*, *orbital de antienlace* (19.2), *mezcla sp* (19.3), each once, in
  parentheses at its `\term`; none occurs in `ch0*_*.tex` or `ch1[0-8]_*.tex`, and none is used again in Ch. 19
  (sources and strings). Every other "[once: yes]" equivalent of the term base: no use in its row's sense. One use
  of a listed form in another sense, not flagged: *los alrededores de los núcleos* (19.2, the vicinity of the
  nuclei), not the thermodynamic surroundings (see For OS 3).
- Orchestrator rules: no *rapidez*; no Δ with an article (symbols with articles: *la D₀*, *la δ*, *la c²*, all
  agreeing with their nouns); gas names in words in every alt text and long description (*el nitrógeno molecular*,
  *el oxígeno molecular*, *fluoruro de hidrógeno*, *monóxido de carbono*), including the inline ones of the TikZ
  figure in 19.3. Register: *nosotros* in the text and the Method steps (as the pilot), *usted* in every exercise,
  Ahora usted and challenge; no *tú*, *vos*, *vosotros*. No R38 (a)/(b) word, no *devuelve*, *por un factor*, *por
  qué factor*, *despejada para*, *razón* as ratio, *temperatura absoluta*, *en equilibrio*, *dentro de un*, *ecuación
  de velocidad*. Percent `\,\%`; “…” quotation marks; R32 references.
- Pilot patterns that recur: R43d *supera … en un factor de* for a ratio (E14, E16); *de modo parecido a + noun*
  (pilot S14-2; E9); calqued verbs *entra en*, *encuentra* (E11, E24); a relative *que* after three masculine nouns
  (E13).
- Doubtful wording, searched (E of the role): *orden mezclado* for "mixed order" (19.3, six uses). A web search found
  no Spanish source with this phrase as a term; OpenStax Química 2ed (es) and UNAM lecture notes speak of *la mezcla
  s-p* and describe the order without the adjective. Absence is weak evidence; *mezclado* also reads as "shuffled".
  Flags E27, E28, E30, E32-E34.

## Flags

Line numbers are those of the Spanish file. "\n" in Now and Proposed marks a line break of the source; in the
Python strings modules "\n        " marks the break between two string literals (8 spaces). Every Now string occurs
exactly once in its file (checked by script).

**E1.** Where: `src/ch19_01.tex:211-212`. Class: B. Severity: should-fix.
Now: `el electrón 1, en el núcleo A, en\n$\varphi_\mathrm{A}(1)$, y el electrón 2, en el núcleo B, en $\varphi_\mathrm{B}(2)$`
Proposed: `el electrón 1, unido al núcleo A, en\n$\varphi_\mathrm{A}(1)$, y el electrón 2, unido al núcleo B, en $\varphi_\mathrm{B}(2)$`
Reason: *en el núcleo A* reads as "inside nucleus A"; the English "on nucleus A" means bound to it.

**E2.** Where: `src/ch19_01.tex:164-165`. Class: B. Severity: should-fix.
Now: `con los elementos en sus estados de referencia en cero.`
Proposed: `tomando como cero la entalpía de los elementos en sus estados de referencia.`
Reason: in an example set at 0 K, *en cero* reads as "at zero kelvin"; the English means their enthalpy of formation is zero.

**E3.** Where: `src/ch19_01.tex:119-120`. Class: C. Severity: suggestion.
Now: `, que da\n\SI{\val{s191-zpe-harm}}{\kilo\joule\per\mole}, porque el pozo`
Proposed: `, cuyo valor es de\n\SI{\val{s191-zpe-harm}}{\kilo\joule\per\mole}, porque el pozo`
Reason: *que da* follows *la sección* and can attach to it; the value belongs to the harmonic estimate.

**E4.** Where: `src/ch19_01.tex:10-11`. Class: C. Severity: suggestion.
Now: `una estructura\nde Lewis escribe la razón como un par de electrones compartido`
Proposed: `una estructura\nde Lewis representa la causa como un par de electrones compartido`
Reason: *escribir la razón como* is a literal rendering of "writes the reason as".

**E5.** Where: `src/ch19_01.tex:271-272`. Class: C. Severity: suggestion.
Now: `ganan al mantenerse separados; entre dos\nnúcleos, reunir ambos electrones donde los atraen ambos núcleos aporta más.`
Proposed: `bajan su energía al mantenerse separados; entre dos\nnúcleos, se gana más al reunir ambos electrones donde los atraen ambos núcleos.`
Reason: *ganan* without an object is incomplete in Spanish; the English "gain" means they lower their energy.

**E6.** Where: `strings/ch19_01.py:71-72` (s191-fig2-long). Class: C. Severity: should-fix.
Now: `cuyo "\n        "nivel marca una línea punteada en cero.`
Proposed: `cuyo "\n        "nivel está marcado por una línea punteada en cero.`
Reason: "cuya X marca Y" reads subject-first ("whose level marks a line"), the translator lesson on such clauses; read aloud.

**E7.** Where: `src/ch19_02.tex:51-52`. Class: C. Severity: should-fix.
Now: `es una conjetura, y el principio\nvariacional la convierte en una prueba.`
Proposed: `es una conjetura, y el principio\nvariacional permite contrastarla.`
Reason: *función de prueba … una prueba* uses one word in two senses in one sentence; "test" a guess is *contrastar*.

**E8.** Where: `src/ch19_02.tex:76`. Class: C. Severity: suggestion.
Now: `La primera mide en qué medida los dos orbitales atómicos ocupan el mismo espacio.`
Proposed: `La primera indica cuánto ocupan los dos orbitales atómicos el mismo espacio.`
Reason: *mide en qué medida* repeats the stem (P5).

**E9.** Where: `src/ch19_02.tex:85-86`. Class: B. Severity: should-fix.
Now: `de modo muy parecido a la integral\nde ortogonalidad`
Proposed: `de modo muy parecido a como lo hace la integral\nde ortogonalidad`
Reason: the comparison sets *modo* against *integral* (pilot S14-2); the English compares what the two integrals do.

**E10.** Where: `src/ch19_02.tex:139`. Class: C. Severity: should-fix.
Now: `también formas cerradas en $R/a_0$, que da \ref{chl-ch19-lca-united}.`
Proposed: `también formas cerradas en $R/a_0$, que se dan en \ref{chl-ch19-lca-united}.`
Reason: printed "que da R19.4" reads as "which gives R19.4"; the challenge gives the forms.

**E11.** Where: `src/ch19_02.tex:229-230`. Class: B. Severity: should-fix.
Now: `El solapamiento entra en los dos factores de normalización con signos\nopuestos`
Proposed: `El solapamiento aparece en los dos factores de normalización con signos\nopuestos`
Reason: *entrar en* for "enters" a formula is the R43e calque (*entra completo*).

**E12.** Where: `src/ch19_02.tex:258-259`. Class: C. Severity: suggestion.
Now: `Muy separados,\nambos orbitales tienen la energía`
Proposed: `Con los núcleos muy separados,\nambos orbitales tienen la energía`
Reason: the participle agrees with *orbitales* and makes the orbitals far apart; the English means the nuclei.

**E13.** Where: `src/ch19_02.tex:285-287`. Class: C. Severity: should-fix.
Now: `que es más profundo y está más\ncerca. El modelo de dos orbitales capta el enlace, pero su pozo es demasiado poco profundo y está\ndemasiado lejos.`
Proposed: `mínimo que es más profundo y está a menor\ndistancia. El modelo de dos orbitales capta el enlace, pero su pozo es demasiado poco profundo y está\na una distancia demasiado grande.`
Reason: *que* can point to *mínimo*, *cálculo* or *conjunto* (pronoun rule); *más cerca* / *demasiado lejos* lack the reference (smaller R).

**E14.** Where: `src/ch19_02.tex:362-363`. Class: B. Severity: should-fix.
Now: `la subida supera a la bajada en un factor de\n$(1+S)/(1-S)$ siempre que`
Proposed: `la subida es $(1+S)/(1-S)$ veces\nla bajada siempre que`
Reason: R43d: *A supera a B en un factor* can read as the excess A − B; the English is a ratio (the example writes it as *veces*).

**E15.** Where: `src/ch19_02.tex:369`. Class: C. Severity: suggestion.
Now: `Llenar por igual orbitales enlazantes y antienlazantes cuesta energía en el balance.`
Proposed: `Llenar por igual orbitales enlazantes y antienlazantes tiene un costo neto de energía.`
Reason: *en el balance* calques "on balance".

**E16.** Where: `src/ch19_02_practice.tex:8-9`. Class: B. Severity: should-fix.
Now: `calcule el factor $(1+S)/(1-S)$\nen que la subida del nivel antienlazante supera a la bajada del nivel enlazante.`
Proposed: `calcule el factor $(1+S)/(1-S)$,\nes decir, el cociente entre la subida del nivel antienlazante y la bajada del nivel enlazante.`
Reason: R43d row "find by what factor A exceeds B": say the ratio, not *supera … en*.

**E17.** Where: `src/ch19_02_practice.tex:71-72`. Class: B. Severity: should-fix.
Now: `Divida\neste valor en su resultado de (b) y el desplazamiento $E_+-\alpha$`
Proposed: `Descomponga\neste valor en la suma de su resultado de (b) y el desplazamiento $E_+-\alpha$`
Reason: *dividir* in a calculation reads as arithmetic division; the English "split into" is a sum of two parts.

**E18.** Where: `src/ch19_02_practice.tex:78-79`. Class: B. Severity: should-fix.
Now: `implica el resultado, en el nivel de las energías orbitales, para dos electrones`
Proposed: `implica el resultado, si se consideran solo las energías orbitales, para dos electrones`
Reason: *nivel* is the chapter's term for an energy level; "at the level of" is a calque (R43g).

**E19.** Where: `strings/ch19_02.py:61` (s192-f1-long). Class: B. Severity: should-fix.
Now: `baja de cero hacia #6 pm`
Proposed: `pasa por debajo de cero a unos #6 pm`
Reason: read aloud, *baja de cero hacia 81 pm* can mean "falls from zero toward 81 pm"; the English is "falls below zero at about 81 pm".

**E20.** Where: `strings/ch19_02.py:66` (s192-f1-long). Class: B. Severity: suggestion.
Now: `más profundo y más cercano que el mínimo de la curva enlazante`
Proposed: `más profundo y a menor distancia que el mínimo de la curva enlazante`
Reason: "closer in" means at a smaller internuclear distance; *más cercano* leaves "to what" open.

**E21.** Where: `strings/ch19_02.py:79-80` (s192-f2-long). Class: B. Severity: should-fix.
Now: `con valores positivos hasta unos #15 pm "\n        "del punto medio.`
Proposed: `con valores positivos a menos de unos #15 pm "\n        "del punto medio.`
Reason: "positive within about 30 pm of the midpoint"; *hasta unos 30 pm del punto medio* reads as a point, not a band.

**E22.** Where: `src/ch19_03.tex:7-8`. Class: A. Severity: should-fix.
Now: `mide \SI{\val{s193-re-n2p}}{\pico\metre}, es decir,\n\SI{\val{s193-dre-n2}}{\pico\metre} más que el del $\mathrm{N_2}$`
Proposed: `mide \SI{\val{s193-re-n2p}}{\pico\metre} y supera en\n\SI{\val{s193-dre-n2}}{\pico\metre} al del $\mathrm{N_2}$`
Reason: *es decir* presents the second value as a restatement of the first; it is a separate fact (the lengthening).

**E23.** Where: `src/ch19_03.tex:20`. Class: C. Severity: suggestion.
Now: `Llenada con las reglas que llenan los orbitales atómicos`
Proposed: `Llenada con las mismas reglas que los orbitales atómicos`
Reason: rules as the subject of *llenar* is an English inanimate-subject construction.

**E24.** Where: `src/ch19_03.tex:61`. Class: B. Severity: should-fix.
Now: `Un orbital 2s de un átomo encuentra por igual el lóbulo positivo y el negativo de un orbital`
Proposed: `Un orbital 2s de un átomo se solapa por igual con el lóbulo positivo y con el negativo de un orbital`
Reason: *encontrar un lóbulo* calques "meets"; the sense is the overlap with both lobes (R43e).

**E25.** Where: `src/ch19_03.tex:178`. Class: C. Severity: suggestion.
Now: `lo que cuesta energía en el balance`
Proposed: `lo que tiene un costo neto de energía`
Reason: as E15.

**E26.** Where: `src/ch19_03.tex:259-260`. Class: C. Severity: suggestion.
Now: `del $\mathrm{O_2}$ encuentran el\npar $1\pi_\mathrm{g}$`
Proposed: `del $\mathrm{O_2}$ llegan al\npar $1\pi_\mathrm{g}$`
Reason: *encontrar* for "meet" is literal; electrons filling a ladder *llegan a* a level.

**E27.** Where: `src/ch19_03.tex:293`. Class: B. Severity: should-fix.
Now: `En el orden mezclado del $\mathrm{N_2}$`
Proposed: `En el orden con mezcla s-p del $\mathrm{N_2}$`
Reason: *orden mezclado* reads as "a shuffled order"; the text's own pair is *con mezcla / sin mezcla* (see Mechanical results, searched wording).

**E28.** Where: `src/ch19_03.tex:297`. Class: B. Severity: should-fix.
Now: `algo que solo explica el orden mezclado`
Proposed: `algo que solo el orden con mezcla explica`
Reason: as E27; *solo* before *explica* also allows "which merely explains"; the English is "which only the mixed order explains".

**E29.** Where: `src/ch19_03.tex:357-358`. Class: C. Severity: suggestion.
Now: `y exactamente esta energía se pierde del\nenlace cuando el electrón se va.`
Proposed: `y es exactamente esta energía la que\npierde el enlace cuando el electrón se va.`
Reason: *perderse del enlace* calques "is lost from the bond".

**E30.** Where: `src/ch19_03.tex:416`. Class: B. Severity: should-fix.
Now: `en el orden mezclado de la`
Proposed: `en el orden con mezcla de la`
Reason: as E27.

**E31.** Where: `src/ch19_03_practice.tex:27-28`. Class: B. Severity: should-fix.
Now: `el reactivo\n“oxígeno singlete” de la fotoquímica`
Proposed: `el\n“oxígeno singlete” reactivo de la fotoquímica`
Reason: before the noun, *el reactivo* reads as the noun "reagent/reactant" (term-base word for reactant), not the adjective.

**E32.** Where: `src/ch19_03_practice.tex:39`. Class: B. Severity: should-fix.
Now: `orden mezclado del $\mathrm{N_2}$`
Proposed: `orden con mezcla del $\mathrm{N_2}$`
Reason: as E27; the item already says *orden sin mezcla* for the other one.

**E33.** Where: `src/ch19_03_solutions.tex:64`. Class: B. Severity: should-fix.
Now: `el orden mezclado, llenan`
Proposed: `el orden con mezcla, llenan`
Reason: as E27.

**E34.** Where: `src/ch19_03_solutions.tex:71`. Class: B. Severity: should-fix.
Now: `selecciona el orden mezclado.`
Proposed: `selecciona el orden con mezcla.`
Reason: as E27.

**E35.** Where: `src/ch19_04.tex:7`. Class: C. Severity: should-fix.
Now: `Dos cargas $+e$ y $-e$ mantenidas a la longitud de enlace de una molécula`
Proposed: `Dos cargas $+e$ y $-e$ separadas por la longitud de enlace de una molécula`
Reason: *mantenidas a la longitud* calques "held at the bond length"; the opening sentence of the section.

**E36.** Where: `src/ch19_04.tex:26-27`. Class: C. Severity: should-fix.
Now: `La\nfigura~\ref{fig-ch19-pol-levels} muestra el resultado para el HF, que deduce esta subsección.`
Proposed: `La\nfigura~\ref{fig-ch19-pol-levels} muestra para el HF el resultado que deduce esta subsección.`
Reason: *que* follows *el HF* and can point to it (pronoun rule); the subsection derives the outcome.

**E37.** Where: `src/ch19_04.tex:38` (caption). Class: C. Severity: suggestion.
Now: `integral de resonancia ajustada al dipolo medido del HF más adelante en esta sección;`
Proposed: `integral de resonancia ajustada, más adelante en esta sección, al dipolo medido del HF;`
Reason: as placed, *más adelante* attaches to the dipole, not to the fitting.

**E38.** Where: `src/ch19_04.tex:84-85` (Math note). Class: B. Severity: suggestion.
Now: `le pone\nnúmeros)`
Proposed: `lo ilustra\ncon números)`
Reason: *ponerle números* calques "puts numbers to it".

**E39.** Where: `src/ch19_04.tex:113-114`. Class: B. Severity: should-fix.
Now: `que corresponde\nal átomo más bajo,`
Proposed: `que corresponde\nal átomo cuyo orbital está más bajo,`
Reason: an atom is not "lower"; its orbital is (R43g; the section defines B as the atom whose orbital lies lower).

**E40.** Where: `src/ch19_04.tex:152-153`. Class: C. Severity: suggestion.
Now: `y el HF\nmuestra cuáles se quedan atrás.`
Proposed: `y el HF\nmuestra cuáles quedan al margen.`
Reason: *quedarse atrás* ("fall behind") is literal for "stay behind" (take no part).

**E41.** Where: `src/ch19_04.tex:270-271`. Class: C. Severity: should-fix.
Now: `no tienen por\nqué estirarse igual,`
Proposed: `las dos escalas no tienen por\nqué ser proporcionales,`
Reason: *estirarse igual* calques "stretch alike"; the claim is that the two scales need not be proportional (their ratios differ in P19.25).

**E42.** Where: `src/ch19_04.tex:381`. Class: B. Severity: should-fix.
Now: `la carga parcial del átomo más bajo como`
Proposed: `la carga parcial del átomo cuyo orbital está más bajo como`
Reason: as E39.

**E43.** Where: `src/ch19_04.tex:381-382`. Class: C. Severity: suggestion.
Now: `El doble de la\necuación~\ref{eq-ch19-pol-coef} menos uno deja`
Proposed: `Multiplicar por dos la\necuación~\ref{eq-ch19-pol-coef} y restar uno deja`
Reason: *el doble de la ecuación* reads as a quantity; name the operation (R42).

**E44.** Where: `src/ch19_04.tex:417`. Class: C. Severity: suggestion.
Now: `sí se inclinan hacia el oxígeno. Sin embargo, el orbital`
Proposed: `sí se inclinan hacia el oxígeno. No obstante, el orbital`
Reason: third *Sin embargo* in four lines of the box (lines 414, 417; vary connectives).

**E45.** Where: `src/ch19_04.tex:478-479`. Class: C. Severity: suggestion.
Now: `apuntan en contra del dipolo del par de iones`
Proposed: `apuntan en sentido opuesto al dipolo del par de iones`
Reason: *apuntar en contra de* calques "point against".

**E46.** Where: `src/ch19_04_practice.tex:22`. Class: C. Severity: should-fix.
Now: `y se estiran igual las dos escalas?`
Proposed: `y son proporcionales las dos escalas?`
Reason: as E41.

**E47.** Where: `src/ch19_04_solutions.tex:8-9`. Class: C. Severity: suggestion.
Now: `El NaH tiene la\ndiferencia mayor, en \SI{\val{s194-p-hyd-diff}}{\electronvolt}.`
Proposed: `En el NaH, la\ndiferencia es \SI{\val{s194-p-hyd-diff}}{\electronvolt} mayor.`
Reason: *la diferencia mayor, en X eV* is an English trailing phrase ("larger difference, by X eV").

**E48.** Where: `src/ch19_04_solutions.tex:37`. Class: C. Severity: should-fix.
Now: `así que las escalas no se estiran igual.`
Proposed: `así que las escalas no son proporcionales.`
Reason: as E41.

**E49.** Where: `src/ch19_04_solutions.tex:127`. Class: B. Severity: should-fix.
Now: `en una cantidad parecida, en sentidos opuestos`
Proposed: `por un margen parecido, en sentidos opuestos`
Reason: *cantidad* is the book's term for amount of substance (translator lesson); here it is an amount of error.

**E50.** Where: `src/ch19_04_solutions.tex:131`. Class: C. Severity: should-fix.
Now: `El par de iones iguala a los átomos donde`
Proposed: `El par de iones tiene la misma energía que los átomos donde`
Reason: *igualar a los átomos* calques "matches the atoms"; say what is equal.

**E51.** Where: `src/ch19_04_solutions.tex:145-146`. Class: C. Severity: should-fix.
Now: `y\nque después la atracción entre los iones lo arrastre hacia él;`
Proposed: `y\nque después los dos iones se acerquen por su atracción mutua;`
Reason: *lo* can be the electron or the potassium atom and *él* the chlorine atom or the electron (pronoun rule).

**E52.** Where: `strings/ch19_04.py:67` (s194-fig-alt). Class: B. Severity: suggestion.
Now: `en ocho diatómicas:`
Proposed: `en ocho moléculas diatómicas:`
Reason: *diatómicas* as a noun is clipped; with *moléculas* the alt text is 154 characters, under the runner's limit of 160.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 1 | 0 | 1 |
| B language or term | 0 | 21 | 3 | 24 |
| C fluency | 0 | 11 | 16 | 27 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **0** | **33** | **19** | **52** |

About 30 of about 270 paragraphs, items and figure texts (about 170 prose paragraphs and boxes, 76 practice items
and solutions, 22 alt texts, long descriptions and CSV/figure label sets) carry a should-fix: about 11 %. Six of the
33 should-fixes are one wording (*orden mezclado*).

## Verdict

The chapter reads as clear, correct university Spanish with the right register, the term base followed, every
equivalent named once at its `\term`, and every number, equation, table and figure text in order; a
Spanish-speaking professor would stop at *orden mezclado*, at a handful of calqued verbs (*entra en*, *encuentra
el lóbulo*, *se estiran igual*, *iguala a los átomos*) and at *el átomo más bajo*. The meaning is the English one
throughout; the only fidelity flag (E22) is an *es decir* that turns an added fact into a restatement, and no flag
changes a number, sign or equation.

## For OS

1. A term-base row for "mixed / unmixed order" (s-p mixing, Ch. 19 and probably Ch. 20): *orden con mezcla (s-p)*
   / *orden sin mezcla*; the translator wrote *orden mezclado* six times (E27-E34).
2. *se inclina hacia* for an orbital or electrons that "lean toward" an atom (19.4: keyidea, text, solutions; six
   uses) is a figurative calque a native reader may accept (*la balanza se inclina*); *se desplaza hacia* or *está
   polarizado hacia* would be the textbook phrasing. Native reviewer; not flagged.
3. Scope of the *alrededores* row (named-once equivalent of *entorno*): 19.2 uses *los alrededores de los núcleos*
   for the vicinity of the nuclei. Like *celda* and *valor absoluto*, it should be off limits only in its row's
   sense; not flagged. A scope note in the term base would settle it.

## Source wording? (R43c; English 2.2 candidates)

- `book/src/ch19_04.tex:108-109` and `:365`: "the lower atom" for the atom whose orbital lies lower; the section
  defines B that way at line 41, but "lower atom" alone is loose (E39, E42).
- `book/src/ch19_01.tex:155-156`: "with the elements in their reference states at zero" in an example set at 0 K can
  be read as "at zero kelvin"; "with zero enthalpy of formation for the elements in their reference states" (E2).
- `book/src/ch19_03.tex:239-240`: "B2 holds its atoms X times as strongly" means the ratio of the dissociation
  energies (translator's item 3, confirmed; the Spanish states the ratio).
