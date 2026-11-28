# Chapter 9 check flags (Spanish chapter checker, checker_es.md v1)

- **Checker:** fresh agent, Spanish chapter checker for Chapter 9; model Claude Opus 5.5 (`claude-opus-5-5`), high
  effort; not the translator.
- **Date and time:** 2026-11-24T22:04 ET (`pilot/now_et.sh`).
- **Source:** English 2.1, commit `0130b9a0` (`book/src/ch09_*`, `book/compute/ch09/ch09_02.py`, `ch09_03.py` for the
  figure texts).
- **Files read in full:** `translations/es/src/ch09_opener.tex`, `ch09_0{1,2,3}.tex`, `ch09_0{1,2,3}_practice.tex`,
  `ch09_0{1,2,3}_solutions.tex`; `translations/es/strings/ch09_0{1,2,3}.py`; `build/compute/out/ch09_0{2,3}_es.tex`
  (alt texts and long descriptions with the numbers filled in); the translator's `checks/ch09/notes.md`,
  `english_issues.md`, `terms_new.md`, `titles.md`; the English counterparts sentence by sentence.
- **Build checked:** `es_tr09.pdf` (2026-11-24 21:47, newer than every source and strings file; not rebuilt) through
  `pdftotext -layout`, and `build/html_es_tr09/` (Ch9.html, Ch9.S1–S3, Sx1–Sx2: `alt` attributes, `<details>` long
  descriptions, data-table headers). Gate evidence in `build/gate/es_tr09/`.
- **Rules:** `spec/estilo_es.md` 0.4, `spec/termbase_es_book.md` 0.3, `spec/strings_glossary_es.md`,
  `strings/README.md`, the pilot findings, and the orchestrator's rules of tonight (balanceada, densidad molar,
  concentración molar, tendencia a escapar; Δ symbols masculine; celda de combustible with pila de combustible named
  once at the 9.3 `\term`; volt and ampere as SI names).
- **Convention:** in **Now** and **Proposed**, `\n` marks a line break of the source file; everything else is the exact
  string.

## Mechanical results

| Check | Result |
| --- | --- |
| `english_left.py es_tr09.pdf build/html_es_tr09 --allow checks/english_allow.txt` | 0 hits, 0 allowed |
| English fallbacks (`build/gate/es_tr09/fallbacks.txt`) | empty |
| `collisions_es.py es_tr09.pdf` | 1 candidate, a false hit (ch09_03_solutions: "(ejemplo 9.3). Es 15 mV": parenthesis, then a new sentence) |
| `numbers_es.py` (gate `numbers.txt`) | 10 files, 0 problems (`\val` per file: 81, 25, 87, 198, 40, 172, 143, 44, 173, 1, as the English) |
| `labels_es.py` (gate `labels.txt`) | 57 labels, 0 differ |
| Structure (script: `\label`, `\ref`, `\eqref`, equation, figure, `\figimage`, `\figphoto`, items, solutions, `\term`, `\opchemterm`, `\index`, `\step`, `\begin` counts and the order of labels and references) | identical in all 10 files |
| PDF/UA-2 (gate `verapdf.txt`), reflow 320 px | pass; reflow 0 fail (one table scrolls in its focusable container, as designed) |
| Register | *nosotros* in running text, *usted* in every exercise, Ahora usted and Pruébelo; no *tú*, *vos*, *vosotros* |
| Orchestrator rules | *balanceada* (3 uses), no *equilibrada*; Δ symbols masculine (*ese Δ<sub>r</sub>G*, *un Δ<sub>r</sub>G*); *celda de combustible* everywhere, *pila de combustible* only at the 9.3 `\term`; *volt, ampere, coulomb, watt* (no *voltio, amperio, culombio, vatio*); *densidad molar*, *concentración molar*, *tendencia a escapar* do not occur in Chapter 9 |
| R43d calques | none of *por un factor*, *por qué factor*, *n veces más*, *devuelve* (math), *despejada para*, *cuántas veces supera*; no R38 (a) or (b) word (*rango, tasa, asumir, evidencia, remover, actualmente, eventualmente*) |
| "(también X)" against Chapters 0–8 | none of the 12 equivalents named in Chapter 9 is named earlier (grep of `src/ch0[0-8]_*.tex`); one is used earlier as a plain word (E11); the Daniell, lead–acid and lithium-ion pairs are named without a `\term` (E7–E9) |
| [once: yes] equivalents used as plain words in Chapter 9 (script over every term-base equivalent) | *cambio reversible* (E10); the other hits are *celda* (equivalent of *cubeta*, row "sample cell", a different sense in an electrochemistry chapter) and *valor absoluto* of a real number (row "modulus", the complex modulus): not flags (see "for OS" 3) |

## Flags

### E1
- **Where:** `translations/es/src/ch09_01.tex:175`
- **Class:** A fidelity. **Severity:** error
- **Now:** `en equilibrio entre los dos sentidos`
- **Proposed:** `en el límite entre los dos sentidos`
- **Reason:** English "poised between the two directions"; "en equilibrio" says the cell is at chemical equilibrium, which the same section denies (line 242: the composition lies far from equilibrium) and the book's equilibrium/reversible distinction forbids.

### E2
- **Where:** `translations/es/src/ch09_01_solutions.tex:4`
- **Class:** A fidelity. **Severity:** error
- **Now:** `la celda está en equilibrio entre funcionar`
- **Proposed:** `la celda está en el límite entre funcionar`
- **Reason:** Same as E1 ("poised between running forward and backward"); a cell at almost zero current is not at equilibrium (its Δ<sub>r</sub>G = −zFE ≠ 0).

### E3
- **Where:** `translations/es/src/ch09_opener.tex:5`
- **Class:** B language. **Severity:** should-fix
- **Now:** `la electrólisis hace funcionar la misma química en sentido inverso`
- **Proposed:** `la electrólisis lleva a cabo esa misma química en sentido inverso`
- **Reason:** R43e: *hacer funcionar* is said of machines, not of a reaction or "chemistry" (calque of "runs"); the same pattern recurs in E4–E6.

### E4
- **Where:** `translations/es/src/ch09_01.tex:28`
- **Class:** B language. **Severity:** should-fix
- **Now:** `hace funcionar su reacción en sentido`
- **Proposed:** `lleva a cabo su reacción en sentido`
- **Reason:** R43e, as E3 ("runs its reaction backward").

### E5
- **Where:** `translations/es/src/ch09_01.tex:347`
- **Class:** B language. **Severity:** should-fix
- **Now:** `hace funcionar la reacción de la celda en sentido inverso`
- **Proposed:** `obliga a la reacción de la celda a transcurrir en sentido inverso`
- **Reason:** R43e, as E3; the proposal is the wording line 95 already uses for the same idea.

### E6
- **Where:** `translations/es/src/ch09_03.tex:200`
- **Class:** B language. **Severity:** should-fix
- **Now:** `Un electrolizador hace funcionar la misma reacción en sentido inverso`
- **Proposed:** `Un electrolizador lleva a cabo la misma reacción en sentido inverso`
- **Reason:** R43e, as E3.

### E7
- **Where:** `translations/es/src/ch09_01.tex:38–39`
- **Class:** B term. **Severity:** should-fix
- **Now:** `Para la pila de Daniell (también celda de\nDaniell) son`
- **Proposed:** `Para la pila de Daniell son`
- **Reason:** R11 and tonight's rule: equivalents are named only at a `\term`; the English has no `\term` for the Daniell cell (see "for OS" 1).

### E8
- **Where:** `translations/es/src/ch09_03.tex:55`
- **Class:** B term. **Severity:** should-fix
- **Now:** `La batería de plomo-ácido (también acumulador de plomo) de un automóvil`
- **Proposed:** `La batería de plomo-ácido de un automóvil`
- **Reason:** As E7: no `\term` for the lead–acid battery in the English; the term-base row is still open (native).

### E9
- **Where:** `translations/es/src/ch09_03.tex:90`
- **Class:** B term. **Severity:** should-fix
- **Now:** `La pila de ion litio (también batería de iones de litio) de los teléfonos`
- **Proposed:** `La pila de ion litio de los teléfonos`
- **Reason:** As E7: no `\term` for the lithium-ion cell in the English.

### E10
- **Where:** `translations/es/src/ch09_01.tex:176`
- **Class:** B term. **Severity:** should-fix
- **Now:** `Para un cambio reversible a temperatura y presión`
- **Proposed:** `Para un proceso reversible a temperatura y presión`
- **Reason:** Term base "reversible change": preferred *proceso reversible*; *cambio reversible* is its [once: yes] equivalent, never named in Chapters 0–8, so it must not appear as a plain word.

### E11
- **Where:** `translations/es/src/ch02_01_practice.tex:5`
- **Class:** B term. **Severity:** suggestion
- **Now:** `Una batería recargable (el sistema)`
- **Proposed:** `Una pila recargable (el sistema)`
- **Reason:** 9.3 names *batería recargable* as the equivalent of *pila recargable* at its `\term`; its plain use in 2.1 precedes that naming (R11). The English says "rechargeable battery", so OS may prefer to keep it ("for OS" 2).

### E12
- **Where:** `translations/es/src/ch09_02.tex:7–8`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `A \SI{\val{s92-T25C}}{\celsius} (\SI{\val{s92-T25K}}{\kelvin}), un medidor de pH es un voltímetro\ncuya sonda cambia su potencial`
- **Proposed:** `Un medidor de pH es un voltímetro cuya sonda, a \SI{\val{s92-T25C}}{\celsius}\n(\SI{\val{s92-T25K}}{\kelvin}), cambia su potencial`
- **Reason:** Moving the temperature to the front makes it the condition of "is a voltmeter"; in the English, 25 °C qualifies only the 59.16 mV change (R43a.1). The proposal keeps the condition beside the change and away from the value.

### E13
- **Where:** `translations/es/src/ch09_02.tex:191`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `Su suma, \SI{\val{s92-mc-sum}}{\volt}, no tiene`
- **Proposed:** `La suma de los dos potenciales, \SI{\val{s92-mc-sum}}{\volt}, no tiene`
- **Reason:** Pronoun rule: "Su" follows "sus números de electrones" and can point to the electron numbers; the English means the sum of the two potentials.

### E14
- **Where:** `translations/es/src/ch09_03.tex:101`
- **Class:** B language. **Severity:** should-fix
- **Now:** `Los electrones toman el cable exterior, y la carga hace volver a ambos.`
- **Proposed:** `Los electrones recorren el cable exterior, y al recargar la celda ambos vuelven a su posición inicial.`
- **Reason:** "la carga" reads as the electric charge, which the section calls *carga* throughout (English "charging drives both back"); *tomar el cable* is a calque of "take the wire" (R43e).

### E15
- **Where:** `translations/es/src/ch09_03_solutions.tex:99`
- **Class:** B language. **Severity:** suggestion
- **Now:** `Tanto la carga de la membrana como un impulso`
- **Proposed:** `Tanto cargar la membrana como producir un impulso`
- **Reason:** "la carga de la membrana" reads first as the membrane's charge; the English says "Charging the membrane".

### E16
- **Where:** `translations/es/src/ch09_03.tex:431`
- **Class:** B language. **Severity:** should-fix
- **Now:** `Esa oscilación viaja a lo largo de la fibra nerviosa como la`
- **Proposed:** `Ese cambio del potencial se propaga a lo largo de la fibra nerviosa y constituye la`
- **Reason:** The English "swing" is one excursion of the potential, not an oscillation (R43g); "viaja ... como la señal" reads as a comparison ("travels like the signal") instead of "travels as the signal".

### E17
- **Where:** `translations/es/src/ch09_03_solutions.tex:91`
- **Class:** B language. **Severity:** should-fix
- **Now:** `es decir, la hace oscilar`
- **Proposed:** `es decir, la hace variar en`
- **Reason:** As E16: the impulse changes the potential once by 100 mV; *oscilar* says it oscillates with that amplitude.

### E18
- **Where:** `translations/es/src/ch09_03_solutions.tex:92`
- **Class:** B language. **Severity:** should-fix
- **Now:** `crece en proporción a esa oscilación`
- **Proposed:** `crece en proporción a esa variación`
- **Reason:** As E17.

### E19
- **Where:** `translations/es/src/ch09_03_solutions.tex:123`
- **Class:** B language. **Severity:** should-fix
- **Now:** `solo para arrastrar la aritmética`
- **Proposed:** `solo para no perder precisión en los cálculos intermedios`
- **Reason:** Calque of "carry the arithmetic"; *arrastrar* in Spanish arithmetic means carrying a digit, which is not the sense.

### E20
- **Where:** `translations/es/src/ch09_03.tex:219`
- **Class:** B language. **Severity:** should-fix
- **Now:** `cuyos ánodo y cátodo`
- **Proposed:** `cuyo ánodo y cuyo cátodo`
- **Reason:** *cuyo* agrees with the noun that follows; the plural before two coordinated singular nouns is not standard Spanish.

### E21
- **Where:** `translations/es/src/ch09_03.tex:199–200`
- **Class:** B language. **Severity:** should-fix
- **Now:** `hasta que el voltaje conviene\nal motor o a la red`
- **Proposed:** `hasta alcanzar el voltaje\nadecuado para el motor o la red`
- **Reason:** *convenir a* for "suits" is a calque, and the indicative after *hasta que* reads oddly for this general statement.

### E22
- **Where:** `translations/es/src/ch09_03.tex:192`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `(\SI{\val{s93-q-TK}}{\kelvin}), y la pérdida tiene un`
- **Proposed:** `(\SI{\val{s93-q-TK}}{\kelvin}). La pérdida tiene un`
- **Reason:** The reordering (notes 7) left one sentence chained by three *y* ("… a un voltaje de …, solo el … %, y a una temperatura de …, y la pérdida …"); a period before the new subject reads as Spanish.

### E23
- **Where:** `translations/es/strings/ch09_03.py:49` (s93-fig-alt; PDF and HTML alt text)
- **Class:** B term. **Severity:** should-fix
- **Now:** `'Diagrama de potenciales de una neurona en un eje: el de reposo, cerca del nivel del ion potasio; el máximo del impulso, cerca del nivel del ion sodio.'`
- **Proposed:** `'Diagrama de potenciales de una neurona en un eje: el de reposo queda cerca de la barra del potasio, y el máximo del impulso, cerca de la del sodio.'`
- **Reason:** In a physiology context *nivel de potasio* / *nivel de sodio* means the ion's concentration in the blood or cell, so a listener hears "near the potassium concentration"; the English "level" is the potassium bar on the axis (147 characters, no number).

### E24
- **Where:** `translations/es/strings/ch09_03.py:62` (s93-fig-long)
- **Class:** B term. **Severity:** should-fix
- **Now:** `#6 milivolts por encima del nivel del ion potasio`
- **Proposed:** `#6 milivolts por encima del potencial de equilibrio del ion potasio`
- **Reason:** As E23; the earlier sentence of the description has just named this bar as the potassium ion's equilibrium potential.

### E25
- **Where:** `translations/es/strings/ch09_03.py:62` (s93-fig-long)
- **Class:** B term. **Severity:** should-fix
- **Now:** `#8 milivolts por debajo del nivel del ion sodio`
- **Proposed:** `#8 milivolts por debajo del potencial de equilibrio del ion sodio`
- **Reason:** As E24.

### E26
- **Where:** `translations/es/src/ch09_01.tex:204`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `Dejemos que la reacción avance una cantidad`
- **Proposed:** `Supongamos que la reacción avanza una cantidad`
- **Reason:** *Dejemos que* calques "Let the reaction advance"; Spanish derivations write *Supongamos que*.

### E27
- **Where:** `translations/es/src/ch09_01.tex:35`
- **Class:** B language. **Severity:** suggestion
- **Now:** `una solución o un fundido`
- **Proposed:** `una solución o una sustancia fundida`
- **Reason:** *un fundido* as a noun is foundry jargon; the general sense of "melt" reads more naturally spelled out.

### E28
- **Where:** `translations/es/src/ch09_01.tex:145`
- **Class:** B language. **Severity:** suggestion
- **Now:** `un gas burbujea sobre un platino sumergido`
- **Proposed:** `un gas burbujea sobre platino sumergido`
- **Reason:** "un platino" makes the metal a countable object; the English says "over platinum", as line 24 of 9.2 does in Spanish.

### E29
- **Where:** `translations/es/src/ch09_03.tex:111`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `ningún margen así ampara a una pila de ion litio`
- **Proposed:** `una pila de ion litio no cuenta con ese margen`
- **Reason:** *amparar* (to shelter, protect legally) is an odd verb for "no such margin covers".

### E30
- **Where:** `translations/es/src/ch09_03.tex:131`
- **Class:** B language. **Severity:** suggestion
- **Now:** `los metales desnudos`
- **Proposed:** `los metales por sí solos`
- **Reason:** "bare metals" means the metals alone, without host materials; *desnudo* reads as uncoated metal.

### E31
- **Where:** `translations/es/src/ch09_03.tex:98`
- **Class:** A fidelity. **Severity:** suggestion
- **Now:** `Una celda en funcionamiento no contiene`
- **Proposed:** `Una celda real no contiene`
- **Reason:** "A working cell" contrasts a practical cell with the bare-metal estimate just made; *en funcionamiento* (in operation) shifts the contrast to running against idle.

### E32
- **Where:** `translations/es/src/ch09_02.tex:253`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `sustituye al coeficiente del ion cloruro por sí solo`
- **Proposed:** `sustituye al coeficiente de actividad del ion cloruro aislado`
- **Reason:** "por sí solo" can attach to γ± (γ± by itself) or to the chloride ion; the English means the coefficient of the chloride ion alone.

### E33
- **Where:** `translations/es/src/ch09_01.tex:369`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `Esta es la ley de Faraday de la electrólisis de la química general`
- **Proposed:** `Es la ley de Faraday de la electrólisis que se estudia en química general`
- **Reason:** A *de* chain of three; "de la química general" can read as part of the law's name.

### E34
- **Where:** `translations/es/src/ch09_02_solutions.tex:32`
- **Class:** B language. **Severity:** suggestion
- **Now:** `para que el potencial resulte con una precisión de`
- **Proposed:** `para que el potencial quede determinado hasta`
- **Reason:** *con una precisión de* twice in one clause (lines 31–32).

### E35
- **Where:** `translations/es/src/ch09_02.tex:369–371`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `Frente a cualquier referencia fija, el potencial del electrodo disminuye, por cada unidad que\naumenta el pH, en la pendiente de Nernst, que a \SI{\val{s92-T}}{\kelvin} vale\n\SI{\val{s92-slope}}{\milli\volt}.`
- **Proposed:** `Frente a cualquier referencia fija, el potencial del electrodo disminuye en la pendiente de\nNernst por cada unidad que aumenta el pH; a \SI{\val{s92-T}}{\kelvin}, esa pendiente vale\n\SI{\val{s92-slope}}{\milli\volt}.`
- **Reason:** The inserted "por cada unidad que aumenta el pH" splits verb and amount; the trailing relative clause carries the value (English trailing apposition).

### E36
- **Where:** `translations/es/src/ch09_03.tex:109`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `se las arregla a unos`
- **Proposed:** `funciona a unos`
- **Reason:** *arreglárselas* is colloquial for a textbook sentence.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 2 | 1 | 1 | 4 |
| B language or term | 0 | 18 | 6 | 24 |
| C fluency | 0 | 2 | 6 | 8 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **2** | **21** | **13** | **36** |

Paragraphs (text paragraphs, opener blocks, practice items, solutions, alt texts and long descriptions): about 187;
paragraphs with at least one error or should-fix: 18, about 10 %.

Pattern for the translator role: an English verb with an inanimate subject translated by its dictionary equivalent
(*hacer funcionar* a reaction ×4, *tomar el cable*, *convenir al motor*, *ampara*, *arrastrar la aritmética*,
*oscilación* for a single swing), and *en equilibrio* for "poised", the one word this chapter must never use loosely.

## Verdict

The chapter reads as correct, mostly fluent university Spanish: terms follow the term base, the register holds, every
number, sign, equation, figure and cross-reference matches the English, and nothing is left in English. Its meaning is
the English one except at one point that matters: twice the cell at zero current is called *en equilibrio*, which the
section itself contradicts (E1, E2). The rest is a handful of calqued verb combinations and a few equivalents named
where no `\term` stands.

## For OS

1. **Equivalents without a `\term` (E7–E9).** The English defines no term for the Daniell, lead–acid and lithium-ion
   cells, but the term base gives each an equivalent [once: yes]. Tonight's rule names equivalents only at a `\term`,
   so the checker proposes to drop the three; then these pairs have no place in the text, and the back-matter table of
   regional variants takes the term base's section instead (BUILD.md allows that). Alternative: allow naming at the
   first use where the English has no `\term` (what the translator did, notes 1).
2. **ch02 *batería recargable* (E11).** English "rechargeable battery" in 2.1 becomes the term-base equivalent of
   *pila recargable* named in 9.3. Keep (battery = *batería*) or change to *pila recargable*.
3. **Term-base rows that make the once-check noisy** (approved rows, not questioned in substance): "modulus — *valor
   absoluto* [once: yes]" is the complex modulus, but *valor absoluto* of a real number is used in Chapters 0–9 (about
   15 times) in its ordinary sense; "sample cell — *celda* (Mexico) [once: yes]" makes every electrochemical *celda* a
   hit. A note in the "Context or distinction" column of each row would let the script skip them.

## Source wording? (R43c, for the English 2.2 candidate list)

1. `book/compute/ch09/ch09_03.py:414, 422–423` (s93-fig-alt, s93-fig-long): "near the potassium ion level", "below the
   sodium ion level". In a physiology figure "potassium level" also reads as the potassium concentration; "near the
   potassium equilibrium potential" (as the caption says) is unambiguous. The Spanish proposals E23–E25 state the
   meaning the figure supports.
2. `book/src/ch09_02.tex:404–405`: "a Gibbs energy falls with temperature at a rate equal to the entropy" (already in
   the translator's `english_issues.md`): "rate" is a slope per kelvin, not a rate in time.

## Doubtful wording (E): web checks

- *apilamiento* (fuel-cell stack): used in Spanish patent text (OEPM, ES 2796859 T3: "apilamiento de celdas de
  combustible") and Mexican theses, beside the English *stack*; kept.
- *potencial de inversión* (reversal potential): used in Spanish physiology sources (Lecturio es, UNAM Facultad de
  Medicina practice notes) as a synonym of the equilibrium potential; kept.
- *electrodo saturado de calomelanos*: LibreTexts español (Análisis instrumental, 23.1 Electrodos de referencia) uses
  the form; kept.
- Not searched, judged from the text: *polo* for terminal, *hiperpotasemia*, *platino platinado*, *pendiente de
  Nernst*, *solución amortiguadora patrón* (standard forms; no flag).
