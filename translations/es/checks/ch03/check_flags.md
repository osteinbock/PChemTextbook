# Chapter 3 check (Spanish): fidelity, language, fluency, completeness

- **Checker:** Spanish chapter checker for Chapter 3, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/checker_es.md` version 1. Not the translator.
- **Date:** 2026-11-24, 20:35–20:45 ET (`pilot/now_et.sh`).
- **Rules read in full:** `spec/estilo_es.md` 0.4; `spec/termbase_es_book.md` 0.3 (sections A, B Chapters 0–4, F, G
  in full; other chapters searched for Chapter 3 terms); `spec/strings_glossary_es.md` 0.3; `strings/README.md`;
  `checks/pilot_check.md`; `checks/review_pilot_gpt.md`; `translations/de/checks/os_comments_2026-11-23.md`;
  CLAUDE.md hard rules 1–4.
- **Files read, sentence by sentence against English 2.1 (commit `0130b9a0`):** `src/ch03_opener.tex`,
  `ch03_01*.tex`, `ch03_02*.tex`, `ch03_03*.tex` (10 files) against `book/src/ch03_*`; `strings/ch03_01.py`,
  `ch03_02.py`, `ch03_03.py` (English templates in their comments, from `book/compute/ch03/`);
  `build/compute/out/ch03_0{1,2,3}_es.tex`; the translator's `checks/ch03/notes.md`, `english_issues.md`,
  `terms_new.md`, `titles.md`.
- **Build checked:** `es_tr03.pdf` (20:30 ET, newer than every source and strings file) read with
  `pdftotext -layout`, and `build/html_es_tr03/` (alt attributes, `<details>` long descriptions, data-table headers,
  captions, aria labels, page titles); the five figure previews `build/look/es_ch03_*.png` viewed. No new build was
  needed (no slot taken).

## Mechanical results

- **Gate (es_tr03):** GATE PASSED: PDF/UA-2 pass, `/Lang es`, axe 0 violations in 44 runs, reflow FAIL 0 (4 OK-SCROLL
  tables), numbers 0 problems, labels 57 compared and 0 differ, English fallbacks 0, English left 0.
- **`english_left.py es_tr03.pdf build/html_es_tr03 --allow checks/english_allow.txt`** (rerun): 0 hits, 0 allowed.
- **`collisions_es.py es_tr03.pdf`:** 4 candidates, all false hits (two displayed fractions in Example 3.3,
  "kJ / K" and "kJ / mol" stacked; "24.0 h = 8.64 × 10⁴ s" in a solution; one equation with "J K⁻¹ mol⁻¹ −28.84").
- **`numbers_es.py`** (gate): 10 Spanish files, 0 with problems; every `\val` key as often as in the English.
- **Structure count** (script, comments stripped): `\label`, `\ref`, `\eqref`, `\val`, `\term`, environments, `\step`,
  practice/challenge/solution items, `\figimage`, `\keyidea`, `\index`, `\num`, `\SI` identical in all 10 files. Two
  differences, both intended: `\val` order differs in `ch03_01.tex` (two sentences reordered: the ammonia sentence
  and "En consecuencia" at the triple point); two extra `\en{}` in `ch03_03.tex` (DSC expansion, *unfolding*, R59c,
  R45).
- **Register:** *nosotros* in running text, *usted* in every exercise, Método, Ahora usted; no *tú*, *vos*,
  *vosotros*. Feature names from `strings_es.py`. Cross-references lowercase, "ec." only in parentheses. Percent
  with thin space. No R38 class (a) or (b) word. Term base followed; equivalents named once at the definition
  (*número estequiométrico*, *avance de reacción*, *bomba calorimétrica*, *entalpía de enlace promedio*, *óxido
  nítrico*); dir/inv explained once; Δ_unf explained once (R45).
- **Generated text:** the five figure texts (alt, long description, CSV heads, TikZ labels, matplotlib labels)
  are Spanish and say what the English says; no label collision in the previews.

## Flags

Line numbers are those of the Spanish file. Multi-line Now strings are given in code blocks with their line break.

### E1
- **Where:** `src/ch03_02.tex:6-7` (key idea; repeated in the chapter summary)
- **Class:** A fidelity — **Severity:** should-fix
- **Now:**
```
dan estimaciones más
aproximadas para
```
- **Proposed:**
```
dan estimaciones menos
precisas para
```
- **Reason:** "rougher estimates": *más aproximado* is often read as "closer to the true value", the opposite sense.

### E2
- **Where:** `src/ch03_02.tex:15`
- **Class:** A fidelity — **Severity:** should-fix
- **Now:** `da una estimación más aproximada, que`
- **Proposed:** `da una estimación menos precisa, que`
- **Reason:** as E1 ("a rougher estimate").

### E3
- **Where:** `src/ch03_02.tex:101` (note to table 3.2)
- **Class:** A fidelity — **Severity:** should-fix
- **Now:** `partir de sus entalpías de combustión medidas con la ecuación~\ref{eq-ch03-frm-sum}.`
- **Proposed:** `partir de sus entalpías de combustión medidas, mediante la ecuación~\ref{eq-ch03-frm-sum}.`
- **Reason:** "medidas con la ecuación" says the enthalpies were measured with an equation; the English calculates
  with it.

### E4
- **Where:** `src/ch03_03.tex:87` (caption of figure 3.4)
- **Class:** A fidelity (R43f) — **Severity:** should-fix
- **Now:** `calienta el agua que la rodea.`
- **Proposed:** `calienta el agua que rodea la bomba.`
- **Reason:** the only feminine antecedent of *la* is *la muestra*; the water surrounds the bomb ("the surrounding
  water").

### E5
- **Where:** `src/ch03_02.tex:307`
- **Class:** A fidelity (R43f) — **Severity:** should-fix
- **Now:** `las etiquetas de los alimentos, que tienen en cuenta`
- **Proposed:** `las etiquetas de los alimentos; esos factores tienen en cuenta`
- **Reason:** *que* attaches to the nearer noun (the labels); the English says the factors allow for the
  unabsorbed part.

### E6
- **Where:** `src/ch03_02.tex:309`
- **Class:** B language — **Severity:** should-fix
- **Now:** `\val{s32-oxy-gluc}\,\%, que es de nuevo la tendencia`
- **Proposed:** `\val{s32-oxy-gluc}\,\%, lo que muestra de nuevo la tendencia`
- **Reason:** a relative referring to the whole preceding clause needs *lo que*; *que es* points to "un 53 %".

### E7
- **Where:** `src/ch03_01.tex:120`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `se evapora al vapor que coexiste con ella`
- **Proposed:** `se convierte en el vapor que coexiste con ella`
- **Reason:** *evaporarse al vapor* calques "evaporate into the vapor" and reads as a tautology.

### E8
- **Where:** `src/ch03_01.tex:121`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `Cuando se evapora a la misma temperatura al gas`
- **Proposed:** `Cuando, a la misma temperatura, se convierte en el gas`
- **Reason:** as E7; *se evapora … al gas ideal* is not Spanish.

### E9
- **Where:** `src/ch03_03.tex:494`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `evaporación al vapor que coexiste con el líquido`
- **Proposed:** `conversión en el vapor que coexiste con el líquido`
- **Reason:** same calque as E7 ("evaporation into the coexisting vapor").

### E10
- **Where:** `src/ch03_03_practice.tex:53`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `La entalpía de vaporización del agua al vapor que coexiste con`
- **Proposed:** `La entalpía de vaporización del agua, con formación del vapor que coexiste con`
- **Reason:** same calque ("vaporization of water into the coexisting vapor").

### E11
- **Where:** `src/ch03_01.tex:160` (caption of figure 3.1)
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `es igual a las entalpías de fusión y de vaporización puestas`
- **Proposed:** `es igual a la suma de las entalpías de fusión y de vaporización, puestas`
- **Reason:** one enthalpy "equal to" two enthalpies leaves out the sum the English means by "added end to end".

### E12
- **Where:** `src/ch03_01.tex:190`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `aquí hasta dióxido de carbono gaseoso`
- **Proposed:** `en este caso para dar dióxido de carbono gaseoso`
- **Reason:** *aquí hasta* is a literal "here to"; the products need a verb.

### E13
- **Where:** `src/ch03_01_practice.tex:43`
- **Class:** C fluency (pronoun rule) — **Severity:** should-fix
- **Now:** `el agua que forma la combustión del`
- **Proposed:** `el agua que se forma en la combustión del`
- **Reason:** *que* reads first as subject ("water that forms the combustion").

### E14
- **Where:** `src/ch03_03.tex:175`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `conocida por la química general`
- **Proposed:** `conocida de los cursos de química general`
- **Reason:** *conocida por* makes general chemistry the agent ("known by"); English "familiar from".

### E15
- **Where:** `src/ch03_03.tex:276`
- **Class:** C fluency — **Severity:** should-fix
- **Now:** `explica el párrafo siguiente, lo que explica`
- **Proposed:** `muestra el párrafo siguiente, lo que explica`
- **Reason:** *explica … explica* in one clause (OS's German pattern P5, word repetition).

### E16
- **Where:** `src/ch03_02.tex:445`
- **Class:** C fluency (R43d) — **Severity:** should-fix
- **Now:** `habría costado mucho más que promediar los enlaces`
- **Proposed:** `habría introducido un error mucho mayor que el de promediar los enlaces`
- **Reason:** *costar* leaves open what is lost; the English "cost" means error (same family as *cuesta el factor*).

### E17
- **Where:** `src/ch03_02.tex:444`
- **Class:** B language — **Severity:** should-fix
- **Now:** `\SI{\val{s32-liq-err}}{\kilo\joule\per\mole}, es decir, del`
- **Proposed:** `\SI{\val{s32-liq-err}}{\kilo\joule\per\mole}, es decir, en un`
- **Reason:** after *difieren … en no más de X*, the rephrased percent needs the same preposition (*en un 0.4 %*).

### E18
- **Where:** `strings/ch03_02.py:93` (s32-fig-fuels-long)
- **Class:** C fluency (R43d, read aloud) — **Severity:** should-fix
- **Now:** `energía liberada por gramo de #0 a #1 kJ por gramo`
- **Proposed:** `energía liberada por gramo, de #0 a #1 kJ por gramo`
- **Reason:** spoken without a pause, "por gramo de cero" reads as "per gram of zero".

### E19
- **Where:** `strings/ch03_02.py:75` (s32-fig-diag-long)
- **Class:** C fluency (read aloud) — **Severity:** should-fix
- **Now:** `rotulada más #2 kJ por mol`
- **Proposed:** `rotulada con el valor más #2 kJ por mol`
- **Reason:** "rotulada más 74.9" is heard as "labeled, plus 74.9"; the label needs *con*.

### E20
- **Where:** `strings/ch03_02.py:75` (s32-fig-diag-long)
- **Class:** A fidelity (direction) — **Severity:** suggestion
- **Now:** `Una flecha continua va directamente del nivel del metano hasta los productos`
- **Proposed:** `Una flecha continua baja directamente del nivel del metano a los productos`
- **Reason:** the English "leads … down"; the other two arrows keep *sube* and *baja*.

### E21
- **Where:** `strings/ch03_02.py:75` (s32-fig-diag-long)
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `A la izquierda, #0 kJ por debajo, está`
- **Proposed:** `A la izquierda, #0 kJ por debajo de él, está`
- **Reason:** English "below it" (the top level); *por debajo* alone has no reference point.

### E22
- **Where:** `strings/ch03_03.py:59` (s33-fig-dsc-long)
- **Class:** A fidelity — **Severity:** suggestion
- **Now:** `al mismo ritmo que la fracción de proteína desplegada`
- **Proposed:** `siguiendo la fracción de proteína desplegada`
- **Reason:** "in step with" means it follows the fraction (as the caption says, *que sigue*), not that both change at
  the same rate.

### E23
- **Where:** `strings/ch03_03.py:32` (CSV head, HTML data table)
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `"Fraction unfolded": "Fracción desplegada"`
- **Proposed:** `"Fraction unfolded": "Fracción de proteína desplegada"`
- **Reason:** the fraction is not unfolded; the protein is.

### E24
- **Where:** `src/ch03_01.tex:354-355`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
restante empuja hacia
atrás la atmósfera.
```
- **Proposed:**
```
restante sirve para
desplazar la atmósfera.
```
- **Reason:** *empujar hacia atrás* is a literal "push back" (*sirve para*, since *se emplean* precedes).

### E25
- **Where:** `src/ch03_01_practice.tex:36`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `que se emplea en empujar hacia atrás la atmósfera`
- **Proposed:** `que se emplea en desplazar la atmósfera`
- **Reason:** as E24.

### E26
- **Where:** `src/ch03_01_solutions.tex:76`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `que empujan hacia atrás`
- **Proposed:** `que desplazan`
- **Reason:** as E24 (gives "que desplazan la atmósfera con el trabajo …").

### E27
- **Where:** `src/ch03_01_practice.tex:58`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `El dióxido de carbono escapa contra la atmósfera.`
- **Proposed:** `El dióxido de carbono escapa venciendo la presión atmosférica.`
- **Reason:** *escapar contra* is a literal "escape against".

### E28
- **Where:** `src/ch03_01.tex:43`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `Este libro escribe $^\circ$ en todo momento.`
- **Proposed:** `Este libro usa siempre $^\circ$.`
- **Reason:** *en todo momento* is "at every moment", not "throughout".

### E29
- **Where:** `src/ch03_01.tex:60`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `sustancias solas, libre de`
- **Proposed:** `sustancias mismas, libre de`
- **Reason:** *las sustancias solas* can read as "lone substances".

### E30
- **Where:** `src/ch03_opener.tex:6`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `Ambos números salen de una breve tabla`
- **Proposed:** `Ambos números se obtienen de una breve tabla`
- **Reason:** *salir* is colloquial for an opener (term base F "comes out").

### E31
- **Where:** `src/ch03_02.tex:10`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `Estos números salen de una`
- **Proposed:** `Estos números se obtienen de una`
- **Reason:** as E30.

### E32
- **Where:** `src/ch03_opener.tex:8`
- **Class:** C fluency (pronoun rule) — **Severity:** suggestion
- **Now:** `miden sus valores y los traslada a otras temperaturas`
- **Proposed:** `miden sus valores y lleva esos valores a otras temperaturas`
- **Reason:** after *los calorímetros miden*, *y los traslada* is first attached to the calorimeters; only the verb
  number shows the subject is the chapter.

### E33
- **Where:** `src/ch03_02.tex:44-45`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
los mismos elementos en las mismas cantidades están
detrás de ambos lados de toda ecuación ajustada.
```
- **Proposed:**
```
ambos lados de toda ecuación ajustada contienen
los mismos elementos en las mismas cantidades.
```
- **Reason:** *estar detrás de* calques "stand behind".

### E34
- **Where:** `src/ch03_02.tex:276`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `es oxígeno en la mitad de su masa`
- **Proposed:** `tiene la mitad de su masa en oxígeno`
- **Reason:** "half oxygen by mass"; the present wording reads oddly.

### E35
- **Where:** `src/ch03_02.tex:187-188`
- **Class:** B language — **Severity:** suggestion
- **Now:**
```
da el
propio $\Delta_\mathrm{f}H^\circ$
```
- **Proposed:**
```
da la
propia $\Delta_\mathrm{f}H^\circ$
```
- **Reason:** the chapter elsewhere gives the symbols the gender of the quantity (*la ΔrU*, *medida … ΔfH°*).

### E36
- **Where:** `src/ch03_02.tex:384`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `necesaria para romper los reactivos en átomos`
- **Proposed:** `necesaria para descomponer los reactivos en átomos`
- **Reason:** one breaks bonds, not reactants; the section uses *descomponer* elsewhere.

### E37
- **Where:** `src/ch03_02.tex:425`
- **Class:** A fidelity — **Severity:** suggestion
- **Now:** `Las entalpías de enlace fallan claramente`
- **Proposed:** `Las entalpías de enlace fallan gravemente`
- **Reason:** "fail badly" is about size; *claramente* weakens it.

### E38
- **Where:** `src/ch03_02_practice.tex:50-51`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
predeciría la estimación, y cómo se compara la diferencia con la que se obtiene de las
entalpías de hidrogenación del texto?
```
- **Proposed:**
```
predeciría la estimación? Compare la diferencia con la que se obtiene de las
entalpías de hidrogenación del texto.
```
- **Reason:** *¿cómo se compara X con Y?* calques "how does X compare with Y".

### E39
- **Where:** `src/ch03_02_solutions.tex:104-105`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
su combustión forma el mismo único $\mathrm{CO_2}$
que la del metano,
```
- **Proposed:**
```
su combustión forma, como la del metano, un solo
$\mathrm{CO_2}$,
```
- **Reason:** *el mismo único CO₂* is not idiomatic.

### E40
- **Where:** `src/ch03_02_solutions.tex:113`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `\SI{\val{s32-p2-kek}}{\kilo\joule\per\mole}$, es decir,`
- **Proposed:** `\SI{\val{s32-p2-kek}}{\kilo\joule\per\mole}$, un valor`
- **Reason:** *es decir* restates; the English adds a comparison ("which is 76 kJ less").

### E41
- **Where:** `src/ch03_03.tex:384-385`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
Calentar la síntesis del
amoníaco en \SI{\val{s33-sens-dT}}{\kelvin} cambia
```
- **Proposed:**
```
Elevar en \SI{\val{s33-sens-dT}}{\kelvin} la temperatura de la síntesis del
amoníaco cambia
```
- **Reason:** one heats a reactor, not a synthesis.

### E42
- **Where:** `src/ch03_03.tex:464`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `{\joule\per\kelvin\per\mole} a lo largo de`
- **Proposed:** `{\joule\per\kelvin\per\mole} en un intervalo de`
- **Reason:** *a lo largo de 401.85 K* reads stiffly; same wording in `ch03_03_solutions.tex` (steam, vap, phase).

### E43
- **Where:** `src/ch03_03.tex:415`
- **Class:** B language (R43d, scope of *solo*) — **Severity:** suggestion
- **Now:** `Cada conjunto de coeficientes solo es válido en su propio intervalo`
- **Proposed:** `Cada conjunto de coeficientes es válido solo en su propio intervalo`
- **Reason:** R43d: *solo* before the phrase it restricts.

### E44
- **Where:** `src/ch03_01.tex:415`
- **Class:** B language (R43d) — **Severity:** suggestion
- **Now:** `Las dos solo difieren en un`
- **Proposed:** `Las dos difieren solo en un`
- **Reason:** as E43.

### E45
- **Where:** `src/ch03_03_solutions.tex:119`
- **Class:** B language (R43d) — **Severity:** suggestion
- **Now:** `La ley de Kirchhoff solo es válida mientras`
- **Proposed:** `La ley de Kirchhoff es válida solo mientras`
- **Reason:** as E43.

### E46
- **Where:** `src/ch03_03.tex:99`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `poco frente a una energía de combustión típica`
- **Proposed:** `un valor pequeño frente a una energía de combustión típica`
- **Reason:** *poco* as a predicate of a value is colloquial.

### E47
- **Where:** `src/ch03_03_practice.tex:73`
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `al líquido durante todo el camino hasta`
- **Proposed:** `al líquido directamente hasta`
- **Reason:** *durante todo el camino* is a literal "all the way".

### E48
- **Where:** `src/ch03_03_solutions.tex:136-137`
- **Class:** C fluency — **Severity:** suggestion
- **Now:**
```
al líquido durante todo
el camino hasta
```
- **Proposed:**
```
al líquido directamente
hasta
```
- **Reason:** as E47.

### E49
- **Where:** `src/ch03_03_solutions.tex:134`
- **Class:** A fidelity — **Severity:** suggestion
- **Now:** `{\kilo\joule\per\mole}$, a menos de`
- **Proposed:** `{\kilo\joule\per\mole}$, a solo`
- **Reason:** the value that follows is the difference itself; "within" includes it, *a menos de* states strictly less.

### E50
- **Where:** `src/ch03_03.tex:84` (long description of figure 3.4)
- **Class:** C fluency — **Severity:** suggestion
- **Now:** `salen a través de la tapa y de la tapa de la camisa`
- **Proposed:** `salen a través de la tapa roscada y de la tapa de la camisa`
- **Reason:** *tapa y tapa* heard aloud; the screw cap is named in the same description.

### E51 (for OS)
- **Where:** `src/ch03_01.tex:181` (also `ch03_02.tex:45, 157`, `ch03_02_practice.tex:14`)
- **Class:** B term — **Severity:** suggestion
- **Now:** `ecuación química ajustada`
- **Proposed:** `ecuación química balanceada`
- **Reason:** no term-base row for "balanced equation"; *ajustada* is Spain's form, and OpenStax Química 2ed §5.3 writes
  *ecuación balanceada* (search summary): by R10 a row is needed before changing four places.

## Counts

| Class | Error | Should-fix | Suggestion | Total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 5 | 4 | 9 |
| B language or term | 0 | 2 | 5 | 7 |
| C fluency | 0 | 12 | 23 | 35 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **0** | **19** | **32** | **51** |

Share of paragraphs with at least one should-fix: 16 of about 164 reading units (103 text paragraphs, 27 practice
and challenge items, 27 solutions, opener 2, 5 figure texts), about 10 %.

## Verdict

The chapter reads as correct, clear university Spanish, and its meaning is the English one: every number, sign,
direction, condition and held-fixed quantity survived, and the register, terms and equivalents follow the rules.
What a Spanish-speaking professor would still notice are a handful of English constructions (*se evapora al vapor*,
*aquí hasta*, *empuja hacia atrás*, *están detrás de*) and three relative clauses or clitics that attach to the
wrong noun (E4, E5, E13); E1–E2 (*más aproximadas* for "rougher") is the one place where a reader could take the
opposite sense.

## For OS (at most 5)

1. **E51, "balanced equation":** no term-base row; *ajustada* (Spain) against *balanceada* (Latin America,
   OpenStax es). A row first, then four places change.
2. **Unit names *volt*, *ampere*** (`ch03_03_solutions.tex`, electrical calibration; translator's note 5): SI forms
   by analogy with R18; Spain says *voltio*, *amperio*. No rule covers them; for the native reviewer.
3. **Δ_unf as *despliegue*** (§6a row open, native): the translator's proposal in `terms_new.md`; I found Spanish DSC
   sources writing *desplegamiento* and *desnaturalización* (search summary, UNAM and whey-protein papers), none
   writing *despliegue*. Weak evidence; for the native reviewer.
4. **"Excess heat capacity" = *capacidad calorífica de exceso*:** no source found that uses the phrase (search, absence
   is weak evidence); the native reviewer may prefer *capacidad calorífica en exceso*.

## Source wording? (R43c, for the English 2.2 candidate list)

1. `book/src/ch03_02.tex:418`: "Forgetting the condensation would have cost far more than the averaging of the
   bonds": "cost" stands for an error; "would have caused a far larger error than averaging the bonds" says it.
2. `book/src/ch03_03.tex:344`: "the two routes cost the same": the routes change the enthalpy by the same amount
   anyway; meant is that the two warmings take up the same heat.

No error of science, sign or number found in the English (agrees with the translator's `english_issues.md`).

## Evidence for the doubtful phrases (E)

- *ecuación balanceada*: OpenStax Química 2ed, §5.3 Entalpía (openstax.org, search summary): "la ecuación
  balanceada".
- *capacidad calorífica de exceso*: no Spanish source found with the phrase; UNAM REQ article and others say
  *CDB*, *desplegamiento*, *desnaturalización* (search summaries). Absence is weak evidence.
- *estimación aproximada* for "rough estimate" is OpenStax es usage (§7.5), so E2's *más aproximada* is a comparative
  of a usual phrase; the ambiguity is in the comparative, which can mean "closer".
