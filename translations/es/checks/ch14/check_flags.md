# Check flags, Chapter 14 (Spanish full run)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort, a fresh agent, not the translator. Flags only; nothing else was edited.
- **Date and time:** 2026-11-24T22:21 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 (in full); `spec/termbase_es_book.md` 0.3 (header, section A and section D
  13.01-15 in full; every "[once: yes]" equivalent scanned by script over the Ch. 14 sources and strings);
  `spec/strings_glossary_es.md`; `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5; CLAUDE.md hard rules 1-4; orchestrator rules (*rapidez*
  never names a rate; Δ symbols masculine; gas names in words in alt texts).
- **Files read:** English `book/src/ch14_opener.tex`, `ch14_0{1,2,3,4}{,_practice,_solutions}.tex` (English 2.1,
  commit 0130b9a0; the English figure texts as quoted in the strings modules); Spanish `translations/es/src/ch14_*.tex`
  (13 files), `strings/ch14_0{1,2,3,4}.py`, the generated `build/compute/out/ch14_0{1,2,3,4}_es.tex` and `_esvals.tex`;
  the translator's `checks/ch14/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.
- **Build checked:** `es_tr14.pdf` (22:05 ET) and `build/html_es_tr14/` (22:09-22:11 ET), both newer than every source
  and strings file (latest 22:01 ET), so no rebuild. PDF read with `pdftotext -layout`; HTML alt attributes,
  `<details>` long descriptions, data-table headers, opener and chapter summary pages read; the seven figure previews
  in `build/look/` looked at (no label collisions).

## Mechanical results

- Gate `es_tr14` (build output): PDF/UA-2 pass, axe 0 violations, reflow 0 failures, labels 80/80, fallbacks 0.
- `english_left.py es_tr14.pdf build/html_es_tr14 --allow checks/english_allow.txt`: **0 hits, 0 allowed.**
- `collisions_es.py es_tr14.pdf`: 1 candidate, false (the displayed fraction 1.00 eV / 0.0381 eV nm² of Example 14.1).
- `numbers_es.py` (gate): 13 files, 0 problems (`\val` 83, 9, 120, 57, 12, 55, 76, 9, 71, 60, 11, 76, 2).
- Structure (own script, English against Spanish, every file): same `\label`, `\ref`/`\eqref`, `\val`, `\begin`,
  `\item`, `\figimage`/`\input` sets and the same order of labels, references and environments; `\term` 15, 7, 13, 10
  in both. One `\en{bracket}` (14.4), with a gloss.
- Pilot findings of `review_pilot_gpt.md` for 14.1: none recurs (*casi todo lo que queda de la parte III consiste en
  resolverla*; *la longitud de onda es menor / el doble de la exterior*; *el acento circunflejo señala un operador*;
  *en un punto fijo, el valor de Ψ traza … un círculo*; *el cociente entre …* in P14.2; *superposición* in R14.2 and in
  the text; the opener is Spanish). Pilot S14-1 (*momento lineal* at the first use) and S14-2, S14-3, S14-5, S14-7,
  S14-8 are fixed; S14-4 (joules / electronvoltios) stands by R18; S14-6 (*z = 1.6 + ib*) stands as accepted.
- Equivalents named once in this chapter (*operador hamiltoniano*, *conjugado complejo*, *ecuación de autovalores*,
  *autofunción*, *autovalor*, *autoestado*, *hermitiano*, *operador de momentum*, *relación de indeterminación de
  Heisenberg*, *notación bra-ket*): each once, in parentheses at its `\term`; none occurs in `ch0*_*.tex` or
  `ch1[0-3]_*.tex` (grep over the joined text, line breaks removed); none used again in Ch. 14 (sources, strings,
  generated texts). Two "[once: yes]" equivalents occur as plain words: *valor absoluto* for the modulus in 14.4 (E5,
  E6; see For OS 1) and *rapidez* as an everyday adverb, not a rate (E13). *Julio* is named in 0.1; Ch. 14 writes
  *joules* only.
- Orchestrator rules: *rapidez* never names a rate (one everyday use, E13); Δ masculine: two slips (E7, E8); no gas
  name in any alt text or long description. Register: *nosotros* in text, *usted* in every exercise, Ahora usted and
  challenge; no *tú*, *vos*, *vosotros*. Percent `\,\%` throughout (8 uses); “…” quotation marks; R32 references
  ("ec." only in parentheses); *sen* in every figure label, CSV header and alt text; no R38 (a) or (b) word, no
  *devuelve*, *por un factor*, *por qué factor*, *veces más*, *despejada para*, *razón* as ratio.
- Doubtful wording, searched (E of the role): *univaluada*, *continua*, *de cuadrado integrable* are the conditions in
  Universidad de Oviedo OCW and UNSL notes (supports 14.2). For the operator hat, Spanish sources found say *sombrero*
  (LibreTexts es: "operadores … marcados con sombreros") or write Ĥ without naming the mark; none found that calls it
  *acento circunflejo* (weak evidence; E15, E16).

## Flags

Line numbers are those of the Spanish file. "\n" in Now and Proposed marks a line break of the source (no Now string
contains a TeX macro beginning with `\n`). Every Now string occurs exactly once in its file (checked by script).

**E1.** Where: `src/ch14_02.tex:149`. Class: A. Severity: should-fix.
Now: `Por la nota de matemáticas, el área bajo ella es`
Proposed: `Por la nota de matemáticas, el área bajo esta campana es`
Reason: R43f: *ella* follows *la función de onda*; the English "it" is the square of ψ (the bell), and the area under ψ itself is not *I*.

**E2.** Where: `src/ch14_02.tex:138-139`. Class: C. Severity: should-fix.
Now: `porque la constante sale de la integral elevada\nal cuadrado,`
Proposed: `porque la constante sale de la integral\ncomo $N^2$,`
Reason: *elevada al cuadrado* agrees with *la integral* as well as *la constante* and reads "the squared integral"; the English means the constant comes out squared.

**E3.** Where: `src/ch14_02_solutions.tex:86`. Class: C. Severity: should-fix.
Now: `porque una constante sale de la integral elevada al cuadrado,`
Proposed: `porque una constante, elevada al cuadrado, sale de la integral,`
Reason: as E2.

**E4.** Where: `src/ch14_03_solutions.tex:174-175`. Class: A. Severity: should-fix.
Now: `Las dos coincidirían solo si el\nmomento estuviera bien definido.`
Proposed: `$\langle E\rangle$ y $\langle p\rangle^2/(2m_\mathrm{e})$ coincidirían solo si el\nmomento estuviera bien definido.`
Reason: R43f: feminine *Las dos* points to the two speeds just named (*velocidad cuadrática media*, *velocidad media*); the English "the two" are ⟨E⟩ and ⟨p⟩²/(2mₑ).

**E5.** Where: `src/ch14_04.tex:124`. Class: B. Severity: should-fix.
Now: `indican el valor absoluto de este número complejo`
Proposed: `indican el módulo de este número complejo`
Reason: term base "modulus" → *módulo*; *valor absoluto* is its "[once: yes]" equivalent, named at `\term{módulo}` in 14.1, and is not used again as a plain word.

**E6.** Where: `src/ch14_04.tex:126`. Class: B. Severity: should-fix.
Now: `Su valor absoluto es`
Proposed: `Su módulo es`
Reason: as E5.

**E7.** Where: `src/ch14_04.tex:170`. Class: B. Severity: should-fix.
Now: `así que $\Delta x$ es infinita,`
Proposed: `así que $\Delta x$ es infinito,`
Reason: orchestrator rule: Δ symbols are masculine.

**E8.** Where: `src/ch14_04_solutions.tex:25`. Class: B. Severity: should-fix.
Now: `y una $\Delta x$ infinita.`
Proposed: `y un $\Delta x$ infinito.`
Reason: as E7.

**E9.** Where: `src/ch14_02.tex:54`. Class: C. Severity: should-fix.
Now: `y un resultado para una $\psi$ así que no la tenga contiene un error.`
Proposed: `y si un resultado para una $\psi$ así no tiene esa unidad, contiene un error.`
Reason: garden path: *así que* is first read as the conjunction "so", and *la* lies two clauses away from *unidad*.

**E10.** Where: `src/ch14_02.tex:333-334`. Class: C. Severity: should-fix.
Now: `Para la interpretación de Copenhague, por\neso la teoría no necesita decir`
Proposed: `Según la interpretación de Copenhague, esta es\nla razón por la que la teoría no necesita decir`
Reason: *Para X, por eso …* leaves *eso* without a referent in its own clause; the English "this is why" points back to the complementarity just stated.

**E11.** Where: `src/ch14_01_practice.tex:47`. Class: B. Severity: should-fix.
Now: `Una cuerda pulsada vibra como $\sin kx\cos\omega t$.`
Proposed: `La vibración de una cuerda pulsada se describe con $\sin kx\cos\omega t$.`
Reason: *vibra como X* reads "vibrates like X"; calque of "vibrates as".

**E12.** Where: `src/ch14_01_practice.tex:13-14`. Class: C. Severity: suggestion.
Now: `y calcule\nel cociente entre`
Proposed: `y halle\nel cociente entre`
Reason: *Calcule … y calcule* in one item part (OS P5, repetition).

**E13.** Where: `src/ch14_02_solutions.tex:44-45`. Class: B. Severity: suggestion.
Now: `decae con\nsuficiente rapidez`
Proposed: `decae lo\nbastante deprisa`
Reason: *rapidez* is the "[once: yes]" equivalent of *velocidad* (rate), named in 10.1; here it is an everyday adverb, not a rate, but the book keeps the word for that one naming (see For OS 2).

**E14.** Where: `src/ch14_04.tex:313` (table note). Class: C. Severity: suggestion.
Now: `momento de una medición.}`
Proposed: `instante de una medición.}`
Reason: in a chapter where *momento* is momentum, *en el momento de una medición* makes a reader stop; the same note already says *en el instante t*.

**E15.** Where: `src/ch14_01.tex:101`. Class: B. Severity: suggestion (for OS / native).
Now: `El acento circunflejo señala un operador,`
Proposed: `El sombrero sobre el símbolo señala un operador,`
Reason: *acento circunflejo* names the accent on a letter; Spanish quantum notes found say *sombrero* (or *gorro*) for the operator hat (search, weak evidence).

**E16.** Where: `src/ch14_03.tex:37`. Class: B. Severity: suggestion (for OS / native).
Now: `y su acento circunflejo, como en la`
Proposed: `y su sombrero, como en la`
Reason: as E15; one word for the hat in both places.

**E17.** Where: `src/ch14_04_practice.tex:12-13`. Class: C. Severity: suggestion.
Now: `Explique por qué los valores\nbien definidos de la energía y del momento a la vez no contradicen el principio de incertidumbre.`
Proposed: `Explique por qué el hecho de que\nla energía y el momento estén bien definidos a la vez no contradice el principio de incertidumbre.`
Reason: *a la vez* trails the noun phrase it qualifies (English order, OS P4).

**E18.** Where: `src/ch14_01.tex:255-256`. Class: A. Severity: suggestion.
Now: `en que avanzan en un sentido\ndeterminado.`
Proposed: `en que tienen un sentido\ndeterminado.`
Reason: English "in having a direction"; functions of *x* alone do not advance, and the next sentences say which motion each describes.

**E19.** Where: `src/ch14_02.tex:209`. Class: C. Severity: suggestion.
Now: `sin llegar nunca a alcanzarlo.`
Proposed: `sin alcanzarlo nunca.`
Reason: *llegar a alcanzar* is redundant.

**E20.** Where: `src/ch14_04.tex:355-356`. Class: C. Severity: suggestion.
Now: `Un bra seguido de un ket se cierra en un\n\term{bracket}`
Proposed: `Un bra seguido de un ket forma un\n\term{bracket}`
Reason: *cerrarse en* calques "closes into".

**E21.** Where: `src/ch14_04_solutions.tex:103`. Class: C. Severity: suggestion.
Now: `se cierran en cuatro brackets,`
Proposed: `forman cuatro brackets,`
Reason: as E20.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 2 | 1 | 3 |
| B language or term | 0 | 5 | 3 | 8 |
| C fluency | 0 | 4 | 6 | 10 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **0** | **11** | **10** | **21** |

About 11 of about 260 paragraphs, items and figure texts (about 170 prose paragraphs and boxes, 76 practice items and
solutions, 7 alt texts and long descriptions) carry a should-fix: about 4 %.

## Verdict

The chapter reads as clear, well-built university Spanish, close to a native lecturer's notes; register, term base,
named-once equivalents, numbers and all figure texts are in order, and no English is left. The meaning is the English
one throughout except for two referents that point at the wrong quantity (*ella* after *función de onda*, E1; *Las
dos* after two speeds, E4); the other should-fixes are two term slips (*valor absoluto* for the modulus, E5-E6), two
Δ genders and four sentences where agreement or a conjunction misleads for a moment.

## For OS

1. Term base row "modulus": *valor absoluto* is "[once: yes]", but Ch. 0-3 use *valor absoluto* 22 times for the
   absolute value of a real number, and 14.1 (following the English) says *el módulo es el valor absoluto de siempre*.
   Suggest "[once: no]" or a context note (real numbers: *valor absoluto*; complex numbers: *módulo*); E5-E6 stand
   either way.
2. *rapidez* "[once: yes]" (Mexico, rate): Ch. 2, 4, 6 and 10 use *rapidez* as an everyday word ("con qué rapidez");
   the rule "never names a rate" may want a scope note so that checkers do not flag every everyday use (E13).
3. *operador de momentum* is named once (14.3) because the row says "[once: yes]"; next to *momento lineal* it may
   look odd (translator's note 4); native reviewer.
4. *acento circunflejo* against *sombrero* / *gorro* for the operator hat (E15-E16): native reviewer.

## Source wording? (R43c; English 2.2 candidates)

- `book/src/ch14_01.tex:107`: "the energy levels that Eq. 14.1 gives for the hydrogen atom": Eq. 14.1 is
  one-dimensional; the hydrogen atom needs its three-dimensional form (translator's item 1; confirmed).
- `book/src/ch14_04.tex:305`: "placed in a mixture of the plane waves": *mixture* is a statistical mixture in quantum
  mechanics; the state of Example 14.3 is a superposition (translator's item 2; the Spanish says *superposición*).
- `book/src/ch14_03.tex:115`: "it returns −ħk e^{−ikx}, the momentum of a particle …": the apposition makes the
  function the momentum (R43f; translator's item 4; the Spanish says *cuyo factor es el momento*).
- `book/src/ch14_02.tex:136` and `ch14_02_solutions.tex` (chl-ch14-bor-sum): "the constant comes out of the integral
  squared" can be read as "the squared integral"; "comes out of the integral as its square" would be unambiguous
  (E2-E3).
