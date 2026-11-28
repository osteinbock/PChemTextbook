# Chapter 7 check (Spanish): fidelity, language, fluency, completeness

- **Checker:** Spanish chapter checker for Chapter 7, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/checker_es.md` version 1. Not the translator.
- **Date:** 2026-11-24, about 21:00–21:35 ET (`pilot/now_et.sh`: 21:32).
- **Rules read:** `spec/estilo_es.md` 0.4 in full; `spec/termbase_es_book.md` 0.3 (sections A, B Chapters 0–9, F, G
  in full; other sections searched), including tonight's rows "balanced" (*balanceada*) and "amount density"
  (*densidad molar*); `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3–P5; CLAUDE.md hard rules 1–4.
- **Files read against English 2.1 (commit `0130b9a0`, no later change to `book/src/ch07_*` or
  `book/compute/ch07/`):** `src/ch07_opener.tex` and all 15 `src/ch07_0{1..5}{,_practice,_solutions}.tex`, sentence
  by sentence against `book/src/ch07_*`; `strings/ch07_0{1..5}.py` against the English templates in
  `book/compute/ch07/`; `build/compute/out/ch07_0*_es.tex` (texts with numbers filled in); the translator's
  `checks/ch07/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.
- **Build checked:** `es_tr07.pdf` (21:14 ET, newer than every source and strings file, latest 21:10) read with
  `pdftotext`; `build/html_es_tr07/` (summaries, data-table headers, long descriptions). No build needed, no slot taken.
- **Earlier chapters:** every "(también X)" of Chapter 7 grepped against `src/ch0[0-6]_*.tex`, and every approved
  equivalent of the whole term base grepped in Chapter 7 (script).

## Mechanical results

- **Gate es_tr07** (existing evidence, `build/gate/es_tr07/`): PDF/UA-2 PASS; reflow FAIL 0 (7 OK-SCROLL tables);
  numbers 16 files, 0 problems; labels 103 compared, 0 differ; English fallbacks 0; English left 0.
- **`english_left.py es_tr07.pdf build/html_es_tr07 --allow checks/english_allow.txt`** (rerun): 0 hits, 0 allowed.
- **`collisions_es.py es_tr07.pdf`:** 4 candidates, all false hits (a displayed fraction "0.2056 bar / 4.3 × 10⁴ bar";
  "273.15 K − 2.16 K", as in the English; the fraction "65.0/342.30" in a solution).
- **`numbers_es.py ch07`:** 16 Spanish files, 0 with problems.
- **Structure count** (script): `\term`, `\opchemterm`, `\label`, `\ref` (same order), equation, eqchain, align, figure,
  table environments, practice, challenge and solution items, `\step`, boxes, `\index`: identical in all 16 files.
- **Register:** *nosotros* in text, *usted* in every exercise, Método, Ahora usted; no *tú*, *vos*, *vosotros*.
  Feature names as in §9; cross-references lowercase, "ec." only in parentheses; percent with thin space; “ ” quotes;
  Δ_mix explained once at its first use in the book (7.2, R45); R38 (a)/(b) words: none.
- **"(también X)" check:** the 13 equivalents named in Chapter 7 (*disolución*, *disolvente*, *magnitud molar
  parcial*, *disolución ideal*, *disolución diluida ideal*, *elevación del punto de ebullición*, *descenso del punto
  de congelación*, *recta de unión*, *etapa teórica*, *temperatura crítica de disolución*, *curva liquidus*,
  *actividad acuosa*, *coeficiente de actividad iónico medio*) are all "[once: yes]" rows and none is named in
  Chapters 0–6: no second naming. The reverse check found two equivalents used as running text: *cambio
  espontáneo* (named once in 4.1; E5) and *temperatura de ebullición* (never named; E1–E4). *balanceada*/*ajustada*:
  "balanced" does not occur in English Chapter 7; *ajustada* occurs only as "fitted" (7.1, correct). "Amount density"
  does not occur; "amount concentration" does (E7–E12).

## Flags

### Terms and consistency

**E1.** Where: `src/ch07_02.tex:480` (caption, fig-ch07-idl-deviation). Class: B. Severity: should-fix.
Now: `dividida por la presión de vapor del líquido puro a la temperatura de ebullición de la mezcla`
Proposed: `dividida por la presión de vapor del líquido puro en el punto de ebullición de la mezcla`
Reason: English "boiling point"; *temperatura de ebullición* is the once-only equivalent of *punto de ebullición* (6.01), never named, and is not to be used as running text (R11).

**E2.** Where: `src/ch07_02.tex:503`. Class: B. Severity: should-fix.
Now: `la temperatura de ebullición en ese`
Proposed: `el punto de ebullición en ese`
Reason: as E1 (English "the boiling point at that end").

**E3.** Where: `strings/ch07_02.py:37` (CSV header, HTML data table). Class: B. Severity: should-fix.
Now: `"Boiling point/K": "Temperatura de ebullición/K",`
Proposed: `"Boiling point/K": "Punto de ebullición/K",`
Reason: as E1.

**E4.** Where: `strings/ch07_05.py:34` (CSV header). Class: B. Severity: should-fix.
Now: `"Boiling point/K": "Temperatura de ebullición/K",`
Proposed: `"Boiling point/K": "Punto de ebullición/K",`
Reason: as E1. (`ch07_04.py` "Boiling temperature" → *Temperatura de ebullición* translates "temperature" and stays.)

**E5.** Where: `src/ch07_01_solutions.tex:67`. Class: B. Severity: should-fix.
Now: `negativo, como exige un cambio espontáneo a temperatura y presión constantes.}`
Proposed: `negativo, como exige un proceso espontáneo a temperatura y presión constantes.}`
Reason: *cambio espontáneo* was named once in 4.1 as the equivalent of *proceso espontáneo*; never again (R11).

**E6.** Where: `src/ch07_02.tex:336` and `:403`. Class: B. Severity: should-fix.
Now 1: `su tendencia a escapar (sección~\ref{sec-ch05-fugacity})` Proposed 1: `su tendencia de escape (sección~\ref{sec-ch05-fugacity})`
Now 2: `la tendencia a escapar del gas disuelto` Proposed 2: `la tendencia de escape del gas disuelto`
Reason: 7.2 cites 5.4, which introduces the term as *“tendencia de escape”*; one term for one concept (translator listed *tendencia a escapar* as new).

**E7.** Where: `src/ch07_02.tex:381–382` (table note, tab-ch07-idl-henry). Class: B. Severity: should-fix.
Now:
```
(concentración de cantidad de
  sustancia disuelta por unidad de presión parcial) con la concentración de cantidad de sustancia
```
Proposed:
```
(concentración molar
  disuelta por unidad de presión parcial) con la concentración molar
```
Reason: "amount concentration" is *concentración molar* in Chapter 0 (`ch00_02.tex:525`) and in teaching texts; the IUPAC-literal form is avoided for the same reason as tonight's *densidad molar* row. No term-base row yet (for OS 4).

**E8.** Where: `src/ch07_02_practice.tex:37`. Class: B. Severity: should-fix.
Now: `concentración de cantidad de sustancia de \SI{\val{s72-cw}}{\mole\per\litre}, y el gas`
Proposed: `concentración molar de \SI{\val{s72-cw}}{\mole\per\litre}, y el gas`
Reason: as E7.

**E9.** Where: `src/ch07_02_practice.tex:77–78`. Class: B. Severity: should-fix.
Now:
```
tome la concentración de
cantidad de sustancia del agua igual a
```
Proposed:
```
tome la concentración
molar del agua igual a
```
Reason: as E7.

**E10.** Where: `src/ch07_03.tex:347`. Class: B. Severity: should-fix.
Now: `la concentración de cantidad de sustancia del soluto.`
Proposed: `la concentración molar del soluto.`
Reason: as E7.

**E11.** Where: `src/ch07_03_solutions.tex:81`. Class: B. Severity: should-fix.
Now: `dividida por la concentración de cantidad de sustancia,`
Proposed: `dividida por la concentración molar,`
Reason: as E7.

**E12.** Where: `src/ch07_05.tex:140`. Class: B. Severity: should-fix.
Now: `con concentraciones de cantidad de sustancia usan del mismo modo`
Proposed: `con concentraciones molares usan del mismo modo`
Reason: as E7.

**E13.** Where: `src/ch07_02.tex:129` (caption, fig-ch07-idl-mixing). Class: B. Severity: should-fix.
Now: `\caption{La mezcla disminuye la energía libre de gases ideales en todas las composiciones,`
Proposed: `\caption{Mezclar disminuye la energía libre de Gibbs de los gases ideales en todas las composiciones,`
Reason: G itself is *energía libre de Gibbs* (only compounds drop "de Gibbs", OS 7); *energía libre* alone also fits Helmholtz; *la mezcla* reads as "the mixture".

**E14.** Where: `src/ch07_03.tex:367–368`. Class: B. Severity: should-fix.
Now 1: `medidas con una celda de porcelana porosa que llevaba` Proposed 1: `medidas con un recipiente de porcelana porosa que llevaba`
Now 2: `de cobre, conectada a un manómetro` Proposed 2: `de cobre, conectado a un manómetro`
Reason: R40 and term base: *celda* is reserved for electrochemical cells; Pfeffer's cell is a vessel; *conectado* then names the vessel, not the membrane (the English connects the cell).

### Fidelity, referents and pronouns

**E15.** Where: `src/ch07_03.tex:482–484`. Class: A. Severity: should-fix.
Now:
```
se extrae mediante una diferencia de presión a través de la membrana, mayor
del lado de la sangre y mayor que esta pequeña presión osmótica, que filtra el agua a través de la
misma membrana.
```
Proposed:
```
se extrae por filtración a través de la misma membrana, mediante una diferencia de presión
más alta del lado de la sangre y mayor que esta pequeña presión osmótica.
```
Reason: "que filtra" follows *presión osmótica* and makes the osmotic pressure filter the water (R43f); the pressure difference does it.

**E16.** Where: `src/ch07_04.tex:208`. Class: A. Severity: should-fix.
Now: `así que la composición cambia paso a paso a lo largo de la columna mientras la temperatura baja.`
Proposed: `así que la composición cambia paso a paso al subir por la columna, mientras la temperatura baja.`
Reason: English "up the column"; without the direction the falling temperature has no sense of where (R43a.2).

**E17.** Where: `src/ch07_02.tex:169`. Class: A. Severity: should-fix.
Now: `grande, su potencial químico sube desde el valor en la mezcla`
Proposed: `grande, el potencial químico del dióxido de carbono extraído sube desde el valor en la mezcla`
Reason: *su* points first to *una mezcla grande*; the English "its" is the removed CO₂ (pronoun rule).

**E18.** Where: `src/ch07_02.tex:490`. Class: C. Severity: should-fix.
Now: `y cada componente escapa de ella con más facilidad`
Proposed: `y cada componente escapa de la mezcla con más facilidad`
Reason: *ella* can point to *la ley de Raoult* or *la desviación*, the nearer feminine nouns.

**E19.** Where: `src/ch07_02.tex:423`. Class: C. Severity: should-fix.
Now: `y la presión parcial del oxígeno es su parte de ella, según la`
Proposed: `y la presión parcial del oxígeno es la parte de esa diferencia que le corresponde, según la`
Reason: *ella* can point to *la presión parcial del vapor de agua*; the share is of the dry-air pressure.

**E20.** Where: `src/ch07_01.tex:121`. Class: C. Severity: should-fix.
Now: `así que la evaluamos en los`
Proposed: `así que evaluamos la tangente en los`
Reason: *la* can be *la curva* or *la recta tangente*; only the tangent is evaluated at the ends.

**E21.** Where: `src/ch07_01.tex:260`. Class: C. Severity: should-fix.
Now: `$n_\mathrm{A}\mu_\mathrm{A}^*+n_\mathrm{B}\mu_\mathrm{B}^*$, y la mezcla a temperatura y presión`
Proposed: `$n_\mathrm{A}\mu_\mathrm{A}^*+n_\mathrm{B}\mu_\mathrm{B}^*$, y mezclarlos a temperatura y presión`
Reason: *la mezcla … la cambia* reads as "the mixture changes it"; the English means the act of mixing.

**E22.** Where: `src/ch07_01.tex:332`. Class: C. Severity: should-fix.
Now: `fija el otro una vez que se conoce su valor en una composición`
Proposed: `fija el otro una vez que se conoce el valor de este en una composición`
Reason: *su* can be the measured potential; the English needs the other one's value.

**E23.** Where: `src/ch07_05.tex:104`. Class: C. Severity: should-fix.
Now: `cuando su potencial químico es demasiado bajo`
Proposed: `cuando el potencial químico de esa agua es demasiado bajo`
Reason: *su* reads as the microbes' chemical potential; the English means the water's.

**E24.** Where: `src/ch07_02.tex:45`. Class: C. Severity: should-fix.
Now: `Cuanto menos contiene una mezcla de un gas, más ha bajado su potencial químico.`
Proposed: `Cuanto menos hay de un gas en una mezcla, más ha bajado el potencial químico de ese gas.`
Reason: English word order; *su* can be the mixture's.

**E25.** Where: `src/ch07_01.tex:162`. Class: C. Severity: should-fix.
Now: `acerca las moléculas de agua que los rodean más de lo que`
Proposed: `acerca entre sí las moléculas de agua que los rodean, que quedan más juntas de lo que`
Reason: *acerca … más de lo que están* lacks the comparison word (*juntas*); the next line "están en el agua pura" completes the proposal.

**E26.** Where: `src/ch07_03.tex:305–306`. Class: B. Severity: should-fix.
Now 1: `\SI{\val{s73-mc-b}}{\mole\per\kilo\gram}, la glucosa en agua se congela` Proposed 1: `\SI{\val{s73-mc-b}}{\mole\per\kilo\gram}, una solución acuosa de glucosa se congela`
Now 2: `por debajo del agua pura y la sacarosa en agua` Proposed 2: `por debajo del agua pura y una de sacarosa`
Reason: *la glucosa … se congela* says the sugar freezes; the solution does.

### Quantitative phrasings (R43d)

**E27.** Where: `src/ch07_02.tex:396`. Class: B. Severity: should-fix.
Now: `el dióxido de carbono se disuelve en ese mismo factor más fácilmente`
Proposed: `el dióxido de carbono alcanza en solución una fracción molar mayor en ese mismo factor`
Reason: "dissolves that many times more readily": *se disuelve en un factor más fácilmente* is not Spanish; x = p/K_H makes the ratio a mole-fraction ratio.

**E28.** Where: `src/ch07_02_solutions.tex:74`. Class: B. Severity: should-fix.
Now: `mayor en el cociente de las presiones,`
Proposed: `mayor en un factor igual al cociente de las presiones,`
Reason: *mayor en el cociente* reads as adding the ratio (R43d, "by a factor").

**E29.** Where: `src/ch07_05.tex:61`. Class: B. Severity: should-fix.
Now: `los factores en que las presiones parciales superan las`
Proposed: `los cocientes entre las presiones parciales y los valores de las`
Reason: R43d row "by what factor A exceeds B": *superar* reads as an excess A − B; the γ are ratios.

**E30.** Where: `src/ch07_04_solutions.tex:83`. Class: B. Severity: should-fix.
Now: `de \val{s74-p1-r-hi}, a \SI{\val{s74-p1-T-hi}}{\kelvin}, a \val{s74-p1-r-lo}, a`
Proposed: `desde \val{s74-p1-r-hi}, a \SI{\val{s74-p1-T-hi}}{\kelvin}, hasta \val{s74-p1-r-lo}, a`
Reason: four *a* in a row: the range and its temperatures cannot be told apart (R43d *desde … hasta*).

**E31.** Where: `strings/ch07_01.py:38` (s71-fig-long, read aloud). Class: B. Severity: should-fix.
Now: `baja hasta un mínimo de #4 cm³ mol⁻¹ a una fracción molar de #5`
Proposed: `baja hasta un mínimo de #4 cm³ mol⁻¹, a una fracción molar de #5`
Reason: read aloud, "de 53.1 … a una fracción molar de 0.06" sounds like a range (R43d alt-text row).

### Language and fluency

**E32.** Where: `src/ch07_05.tex:218`. Class: B. Severity: should-fix.
Now: `y por eso $\gamma_\pm$ se llama`
Proposed: `y por eso $\gamma_\pm$ recibe el nombre de coeficiente`
Reason: "*se llama* / medio." leaves the adjective without its noun ("is called a mean").

**E33.** Where: `src/ch07_05.tex:50`. Class: B. Severity: should-fix.
Now: `Escapa al vapor con más facilidad, que es la desviación positiva`
Proposed: `Escapa al vapor con más facilidad, lo que constituye la desviación positiva`
Reason: a relative *que* cannot refer to a whole clause.

**E34.** Where: `src/ch07_05.tex:37`. Class: B. Severity: should-fix.
Now: `El alejamiento de la solución ideal lo lleva el \term{coeficiente de actividad}`
Proposed: `La desviación respecto de la solución ideal la recoge el \term{coeficiente de actividad}`
Reason: calqued "is carried by" (R43e); the book's word for departure is *desviación*.

**E35.** Where: `src/ch07_05.tex:179`. Class: B. Severity: should-fix.
Now: `actividad del ion sodio solo,`
Proposed: `actividad del ion sodio por sí solo,`
Reason: *solo* after the noun can read as "only"; the English means "alone".

**E36.** Where: `strings/ch07_05.py:57` (s75-fig-alt). Class: B. Severity: should-fix.
Now: `"Log del coeficiente de actividad medio frente a la raíz de la fuerza iónica: NaCl y CaCl2 "`
Proposed: `"Logaritmo del coeficiente de actividad medio en función de la raíz de la fuerza iónica: NaCl y CaCl2 "`
Reason: a screen reader says "Log" as a word; *en función de* is the term-base form. To stay within 160 characters, also end the alt text `"siguen su ley límite cerca de cero y luego se curvan."` (153 characters).

**E37.** Where: `src/ch07_03_practice.tex:29`. Class: C. Severity: should-fix.
Now: `¿Cuece la pasta el agua salada a una temperatura notablemente más alta?`
Proposed: `¿Se cuece la pasta en el agua salada a una temperatura notablemente más alta?`
Reason: verb–object–subject order; on first reading the pasta cooks the water.

**E38.** Where: `src/ch07_04.tex:351`. Class: C. Severity: should-fix.
Now: `pero que, al congelarse, dan sólidos puros separados dan un`
Proposed: `pero que, al congelarse, forman sólidos puros separados dan un`
Reason: *dan … dan* in one clause (P5).

**E39.** Where: `src/ch07_02_practice.tex:42` and `src/ch07_02_solutions.tex:71`. Class: B. Severity: should-fix.
Now 1: `y en la profundidad.` Proposed 1: `y a esa profundidad.`
Now 2: `En la profundidad,` Proposed 2: `A esa profundidad,`
Reason: *en la profundidad* reads as "in the deep"; the English means "at that depth".

### Completeness and mechanics

**E40.** Where: `strings/ch07_04.py:77` (s74-f1-long). Class: D. Severity: should-fix.
Now: `"cuatro peldaños, cada uno horizontal hasta la curva del vapor y luego hacia abajo hasta la "`
Proposed: no text change until the tool gives a placeholder for the computed word (the English writes `NUM_WORD[len(steps)]`); then `"#n peldaños, …"` with the Spanish word value, as `s74-dist-n-word` does in the text.
Reason: R1/R61, as the pilot's S25-4: a computed number word is typed in the Spanish template; correct today, stale if the script changes.

### Suggestions (read stiffly; the editor may leave them)

**E41.** Where: `src/ch07_04.tex:111`. Class: B. Severity: suggestion.
Now: `como en un balancín que se equilibra en`
Proposed: `como en una palanca que se equilibra en`
Reason: R9: the seesaw is *balancín* in Spain but *subibaja*/*sube y baja* in much of Latin America, where *balancín* is also a rocking chair (memory); *palanca* fits *regla de la palanca*.

**E42.** Where: `src/ch07_02.tex:7` (key idea). Class: C. Severity: suggestion.
Now: `de modo que la mezcla disminuye la energía libre`
Proposed: `de modo que mezclar disminuye la energía libre`
Reason: right after "En una mezcla ideal", *la mezcla* reads as the mixture.

**E43.** Where: `src/ch07_04.tex:328`. Class: C. Severity: suggestion.
Now: `Las dos capas se forman por el equilibrio entre los términos de`
Proposed: `Las dos capas se forman por la competencia entre los términos de`
Reason: *equilibrio* in a section on phase equilibrium suggests the wrong sense of "balance".

**E44.** Where: `src/ch07_02.tex:347`. Class: B. Severity: suggestion.
Now: `cualquier soluto que se disuelve`
Proposed: `cualquier soluto que se disuelva`
Reason: subjunctive after *cualquier … que*.

**E45.** Where: `src/ch07_02.tex:464`. Class: B. Severity: suggestion.
Now: `a la que la temperatura de ebullición de la mezcla cambia`
Proposed: `a la que el punto de ebullición de la mezcla cambia`
Reason: English "the temperature at which the mixture boils"; avoids the unnamed equivalent of E1.

**E46.** Where: `strings/ch07_03.py:35` (s73-fig-long). Class: B. Severity: suggestion.
Now: `de pendiente #4 kelvin kilogramo por mol`
Proposed: `de pendiente #4 kelvin kilogramos por mol`
Reason: unit names in words take the plural (term base G; English "kelvin kilograms per mole").

**E47.** Where: `src/ch07_01_practice.tex:19`. Class: C. Severity: suggestion.
Now: `\practiceitem{prc-ch07-pmq-salts}{Una química disuelve`
Proposed: `\practiceitem{prc-ch07-pmq-salts}{Un químico disuelve`
Reason: "Una química … un segundo químico" pairs two genders where the English draws no contrast; *una química* can also be read as "a chemistry".

**E48.** Where: `src/ch07_02.tex:392`. Class: C. Severity: suggestion.
Now: `y nosotros convertimos cada uno`
Proposed: `y aquí convertimos cada uno`
Reason: an explicit *nosotros* is emphatic in Spanish; the English "we" is not.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 3 | 0 | 3 |
| B language or term | 0 | 26 | 4 | 30 |
| C fluency | 0 | 10 | 4 | 14 |
| D completeness | 0 | 1 | 0 | 1 |
| **all** | **0** | **40** | **8** | **48** |

Kinds among the should-fix flags: term consistency 14 (E1–E14: *punto de ebullición* 4, *proceso espontáneo* 1,
*tendencia de escape* 1, *concentración molar* 6, *energía libre de Gibbs* 1, *celda* 1); referents and pronouns 12
(E15–E26); quantitative phrasings 5 (E27–E31); other language and fluency 8; typed number word 1. About 35 of roughly
280 paragraphs and items (12 %) carry at least one should-fix.

## Verdict

The chapter reads as competent, fluent university Spanish. Register, feature names, cross-references and term-base
forms hold, and nothing is added or dropped. No number, sign, condition, quantity held fixed or distinction of the
English is changed: there are no errors. What a Spanish-speaking professor would correct is a
small number of referents (a relative clause that makes the osmotic pressure filter the blood, "up the column" lost,
*su*/*ella* pointing to the nearer noun), quantitative idioms built on English "by a factor"/"exceeds", and term
drift against earlier chapters (*tendencia de escape*, *concentración molar*, *cambio espontáneo*, and the unnamed
equivalent *temperatura de ebullición*).

## For OS

1. *disolución* is named once in 7.1 and then again inside three later equivalents (*disolución ideal*, *disolución
   diluida ideal*, *temperatura crítica de disolución*), each its own "[once: yes]" row: one regional split named four
   times. Recommend marking the three compound rows "[once: no]" (the translator raises the same point, notes item 2).
2. *temperatura de ebullición* is the "[once: yes]" equivalent of *punto de ebullición* (row 6.01) but was never named
   in Chapter 6; Chapter 7 used it seven times (E1–E4, E45). Either name it once in 6.1 or mark it "[once: no]".
3. K_b and K_f: the subscripts b and f (boiling, freezing) do not read as Spanish and are not explained; R45's list
   names T_b and T_m but not these. Explain once at their first use in 7.3, or add them to the R45 list?
4. A term-base row is missing for "amount concentration" (*concentración molar*, as Chapter 0; E7–E12).
5. A term-base row for "escaping tendency" (*tendencia de escape*, 5.4) would keep 5.4 and 7.2 together (E6).
   Evidence is thin: a search found no Spanish teaching source for either form; the argument is consistency.

## Source wording? (English 2.2 candidates)

- `book/compute/ch07/ch07_03.py:311` (s73-fig-long): missing space after the comma, "at every molality,1.02 K at 0.3
  moles per kilogram"; a screen reader runs the words together.
- `book/src/ch07_03.tex:452–454`: "a pressure difference across the membrane, higher on the blood side and larger than
  this small osmotic pressure, which filters water": "which" can attach to the osmotic pressure (see E15).
- `book/src/ch07_01.tex:121` and `ch07_01_practice.tex` (chl-ch07-pmq-tangent): "the two intercepts of the tangent":
  only the value at x_B = 0 is an intercept in the usual sense (translator's `english_issues.md`; the Spanish's
  *ordenadas de la tangente en los extremos* is right).

## Doubtful wording checked (E)

- *curva de rocío* / *curva de burbuja* (7.4): used in Argentine engineering notes (UNCuyo, UNC) and UNAM theses for
  the dew-point and bubble-point curves of a binary T–x diagram; kept.
- *tendencia de escape* (5.4) against *tendencia a escapar* (7.2): no Spanish teaching source found for either form
  in one search (weak evidence); E6 rests on consistency.
- *coeficientes de actividad de cada ion* for "single-ion activity coefficients" (7.5): no settled Spanish form found
  (*coeficiente de actividad iónico individual* appears only in passing); kept.
