# Chapter 21 check (Spanish full run): fidelity, Spanish, fluency, completeness

- Checker: Spanish chapter checker (`agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort; not
  the translator. Date and time: 2026-11-24T23:25 ET.
- Read in full: CLAUDE.md; `agents/checker_es.md`, `agents/translator_es.md` 2.1; `spec/estilo_es.md` 0.4; term base
  0.3 (sections A, D, E, F, G in full; the "[once: yes]" equivalents of B and C by script);
  `spec/strings_glossary_es.md`; `strings/README.md`; `checks/pilot_check.md`, `pilot_fixes.md`, `review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5; the translator's `checks/ch21/` notes, titles, terms_new,
  english_issues.
- Compared sentence by sentence: `book/src/ch21_*.tex` (English 2.1, 0130b9a0) against `translations/es/src/ch21_*.tex`
  (opener, 21.1-21.3 with practice and solutions); `strings/ch21_01.py`, `ch21_02.py`, `ch21_03.py`; generated texts
  `build/compute/out/ch21_0[123]_es.tex`; PDF `es_tr21.pdf` (pdftotext); HTML `build/html_es_tr21` (alt texts,
  `<details>` long descriptions, table headers, titles, chapter summary).
- Build checked: `es_tr21` (PDF 23:10, HTML 23:14 ET), newer than every source (last edit 22:59): not rebuilt. Gate
  `es_tr21`: PASSED.

## Mechanical results

- Structure (script, English vs Spanish, all 10 files): `\label`, `\ref`, `\eqref`, `\val` (keys and counts),
  `\begin{…}`, `\item`, `\term`, `\index`, `\SI`, `\num`: identical in every file. (`\index{SALC|see…}` became
  `\index{CLAS|see…}`, as the translator notes.)
- `numbers_es.py` (gate): 10 files, 0 problems. `labels_es.py`: 46 labels, 0 differ.
- `english_left.py es_tr21.pdf build/html_es_tr21 --allow checks/english_allow.txt`: 0 hits, 0 allowed. Fallbacks: 0.
- `collisions_es.py es_tr21.pdf`: 0 candidates; `--words`: reference words all Spanish ("de 1.633 D" etc. are prose).
- "sen" prints from `\sin` in PDF and HTML (5 `<mi>sen</mi>` in 21.2, none "sin").
- Named-once equivalents: the five "(también X)" of this chapter (plano especular 21.1, matriz de la representación
  21.2, SALC 21.3, activa en IR 21.3, transición no permitida 21.3) appear nowhere in Chapters 0-20 (grep of
  `src/ch0*_*.tex`, `ch1*_*.tex`, `ch20_*.tex`) nor in Chapters 22-27, each at its `\term`, once. Script search of the
  chapter for every "[once: yes]" equivalent of the whole term base used as a plain word: no hit (*orbital de enlace*,
  *balón*, *tensión*, *transición fundamental* correctly avoided). No *rapidez*, no Δ, no *tú/vosotros*; *usted* in
  every exercise, "Ahora usted" and Pruébelo; *nosotros* in text. Alt texts and long descriptions name substances in
  words.

## Flags

### E1
- **Where**: `src/ch21_01.tex:340`
- **Class**: A fidelity. **Severity**: should-fix
- **Now**: `y ningún eje de orden dos perpendicular a este.`
- **Proposed**: `y ningún eje de orden dos perpendicular a ese eje.`
- **Reason**: *este* can point to the nearer *enlace C=C*; read so, the claim is false (the C₂ axis itself is perpendicular to the C=C bond); English "perpendicular to that" = to the axis (R43f).

### E2
- **Where**: `src/ch21_01.tex:143-144` (Table 21.1 header; also HTML `<th>`)
- **Class**: B language. **Severity**: should-fix
- **Now**: `Producto & antes $E$ & antes $C_2$ & antes $\sigma_\mathrm{v}(xz)$` and `& antes $\sigma_\mathrm{v}'(yz)$\\`
- **Proposed**: `Producto & tras $E$ & tras $C_2$ & tras $\sigma_\mathrm{v}(xz)$` and `& tras $\sigma_\mathrm{v}'(yz)$\\`
- **Reason**: *antes E* is not Spanish (*antes de*) and reads "before E", the reverse of "first E"; *tras* ("luego C₂, tras E" = C₂ applied after E) is right and shorter than *antes*, so the width fix of titles.md still holds.

### E3
- **Where**: `src/ch21_02.tex:128`
- **Class**: A fidelity. **Severity**: should-fix
- **Now**: `Sumando las columnas de la figura`
- **Proposed**: `Sumando los elementos de cada columna de la figura`
- **Reason**: "Adding down the columns" sums within each column; *sumando las columnas* reads as adding the columns to one another.

### E4
- **Where**: `src/ch21_02.tex:284`
- **Class**: A fidelity. **Severity**: should-fix
- **Now**: `perpendicular al eje principal o único elemento de simetría`
- **Proposed**: `sea porque es perpendicular al eje principal, sea porque es el único elemento de simetría`
- **Reason**: The Spanish reads "perpendicular to (the principal axis or the only symmetry element)"; the English means the plane is perpendicular to the axis or is itself the only element besides E (Cs). See "source wording?" 1.

### E5
- **Where**: `src/ch21_02.tex:260-261`
- **Class**: B language. **Severity**: error
- **Now**: `cualquier cosa que conserva su signo` and `pero lo invierte bajo la media vuelta`
- **Proposed**: `cualquier cosa que conserve su signo` and `pero lo invierta bajo la media vuelta`
- **Reason**: After a nonspecific antecedent (*cualquier cosa que*) Spanish requires the subjunctive.

### E6
- **Where**: `src/ch21_02.tex:391`
- **Class**: C fluency. **Severity**: should-fix
- **Now**: `necesaria para las bases cuyas funciones llevan las operaciones unas sobre otras`
- **Proposed**: `necesaria para las bases en las que las operaciones llevan unas funciones sobre otras`
- **Reason**: Read subject-first, "whose functions carry the operations onto one another" (translator lesson on *cuya X …* clauses).

### E7
- **Where**: `src/ch21_02.tex:445-446`
- **Class**: C fluency. **Severity**: should-fix
- **Now** (two lines):
  ```
  una en cada átomo de hidrógeno, que el plano de simetría que pasa por su propio átomo deja sin
  cambios.
  ```
- **Proposed**: `una en cada átomo de hidrógeno, siempre que cada función quede sin cambios bajo la reflexión en el plano que pasa por su propio átomo.`
- **Reason**: Stacked *que … que* with a fronted object; *su propio átomo* can attach to the plane; the proposal keeps the condition and names the function.

### E8
- **Where**: `src/ch21_03.tex:74` (Math note)
- **Class**: C fluency. **Severity**: should-fix
- **Now**: `ecuación~\ref{eq-ch21-chr-reduce} la reduce.`
- **Proposed**: `ecuación~\ref{eq-ch21-chr-reduce} reduce esa representación.`
- **Reason**: *la* points first to the nearer *traza* or *matriz*, not to the larger representation (pronoun rule).

### E9
- **Where**: `src/ch21_03.tex:150`
- **Class**: C fluency. **Severity**: should-fix
- **Now**: `es nulo, y permanece en el`
- **Proposed**: `es nulo, y el orbital permanece en el`
- **Reason**: The elided subject of *permanece* is grammatically *su solapamiento*; the orbital stays on oxygen.

### E10
- **Where**: `src/ch21_03_practice.tex:27`
- **Class**: A fidelity. **Severity**: should-fix
- **Now**: `antisimétrico es la más alta, y la de la flexión, la más baja.`
- **Proposed**: `antisimétrico tiene el mayor número de onda, y la de la flexión, el menor.`
- **Reason**: *la banda más alta* reads as the tallest (most intense) band; the English means highest in wavenumber (R43g).

### E11
- **Where**: `src/ch21_03_solutions.tex:50-51`
- **Class**: A fidelity. **Severity**: should-fix
- **Now**: `da la banda más alta,` and `la flexión, la más baja,`
- **Proposed**: `da la banda de mayor número de onda,` and `la flexión, la de menor número de onda,`
- **Reason**: As E10.

### E12
- **Where**: `src/ch21_03.tex:335-336`
- **Class**: B language. **Severity**: should-fix
- **Now**: `Ahora usted del ejemplo~\ref{ex-ch21-sel-ch2o}`
- **Proposed**: `“Ahora usted” del ejemplo~\ref{ex-ch21-sel-ch2o}`
- **Reason**: Box names in running text take quotation marks (orchestrator rule); unquoted, "en el apartado Ahora usted" reads as "now you". Earlier chapters quote it.

### E13
- **Where**: `src/ch21_02.tex:292`, `src/ch21_02.tex:436`, `src/ch21_02_practice.tex:13-14`
- **Class**: B language. **Severity**: should-fix
- **Now**: `de la matriz del ejemplo breve dice`; `usando el ejemplo breve para $C_3$`; (practice, two lines) `matriz del ejemplo` / `breve para escribir`
- **Proposed**: `de la matriz del “Ejemplo breve” dice`; `usando el “Ejemplo breve” para $C_3$`; `matriz del “Ejemplo` / `breve” para escribir`
- **Reason**: Box name in running text (same rule as E12). Chapters 2-20 also write *del ejemplo breve* unquoted (about 9 places): see "for OS" 2.

### E14
- **Where**: `src/ch21_03.tex:270` (Example 21.3, Método)
- **Class**: C fluency. **Severity**: should-fix
- **Now**: `Después la reducimos`
- **Proposed**: `Después reducimos esta representación`
- **Reason**: *la* can point to the nearer *cada operación* (pronoun rule).

### E15
- **Where**: `src/ch21_01.tex:173` (alt text of Figure 21.2, read aloud)
- **Class**: C fluency. **Severity**: should-fix
- **Now**: `Diagrama de flujo de preguntas de sí o no sobre ejes de rotación, planos de simetría e inversión que asigna los grupos puntuales de este libro.`
- **Proposed**: `Diagrama de flujo que asigna los grupos puntuales de este libro mediante preguntas de sí o no sobre ejes de rotación, planos de simetría e inversión.`
- **Reason**: *inversión que asigna* attaches the relative clause to "inversion"; same length.

### E16
- **Where**: `src/ch21_01.tex:256`
- **Class**: C fluency. **Severity**: suggestion
- **Now**: `una reflexión invierte la componente de un vector perpendicular al`
- **Proposed**: `una reflexión invierte, en todo vector, la componente perpendicular al`
- **Reason**: *perpendicular* (no gender) can agree with *vector*; the proposal attaches it to the component.

### E17
- **Where**: `src/ch21_01.tex:19`
- **Class**: B language. **Severity**: suggestion
- **Now**: `pronto se vuelve una conjetura`
- **Proposed**: `pronto se reduce a conjeturas`
- **Reason**: "becomes guesswork" is a mass sense; *una conjetura* is one conjecture.

### E18
- **Where**: `src/ch21_01_solutions.tex:51`
- **Class**: B language. **Severity**: suggestion
- **Now**: `de forma distinta que los terminales`
- **Proposed**: `de forma distinta de los terminales`
- **Reason**: Standard regime is *distinto de*.

### E19
- **Where**: `src/ch21_01_solutions.tex:70`
- **Class**: C fluency. **Severity**: suggestion
- **Now**: `y lo refleja en`
- **Proposed**: `y la reflexión lo lleva a`
- **Reason**: *reflejar en (un punto)* reads as reflecting in the point; English "reflects it to".

### E20
- **Where**: `src/ch21_03.tex:141`, `src/ch21_03.tex:144`
- **Class**: C fluency. **Severity**: suggestion
- **Now**: `combinación $\mathrm{a}_1$ se combina con 2s`; `La combinación $\mathrm{b}_2$ se combina`
- **Proposed**: `combinación $\mathrm{a}_1$ se mezcla con 2s`; `La combinación $\mathrm{b}_2$ se mezcla`
- **Reason**: Same stem twice (P5); *se mezcla* is the verb of the alt text and of line 137.

### E21
- **Where**: `src/ch21_03.tex:383` (box “En la práctica”)
- **Class**: B language. **Severity**: suggestion
- **Now**: `simetría obliga a ser nulas.`
- **Proposed**: `simetría anula.`
- **Reason**: *obligar a ser nulas* calques "forces to zero".

### E22
- **Where**: `src/ch21_03.tex:305`
- **Class**: B language. **Severity**: suggestion
- **Now**: `y pasando por el átomo de nitrógeno`
- **Proposed**: `y que pasa por el átomo de nitrógeno`
- **Reason**: Adjectival gerund.

### E23
- **Where**: `src/ch21_02.tex:188-189`
- **Class**: B language. **Severity**: suggestion
- **Now**: `se separan en tres piezas de $1\times1$, una por` and `orbital, y cada pieza es por sí misma`
- **Proposed**: `se descomponen en tres bloques de $1\times1$, uno por` and `orbital, y cada bloque es por sí mismo`
- **Reason**: Linear algebra says *bloques* (the chapter itself writes *bloques de 2×2* in R21 and *se separa en bloques* in 21.3).

### E24
- **Where**: `src/ch21_03_solutions.tex:123`
- **Class**: B language. **Severity**: suggestion
- **Now**: `las rotaciones se llevan`
- **Proposed**: `las rotaciones corresponden a`
- **Reason**: *se llevan* is colloquial for "take".

### E25
- **Where**: `src/ch21_02.tex:167`
- **Class**: C fluency. **Severity**: suggestion
- **Now**: `de la circunferencia unidad comprueba la fórmula`
- **Proposed**: `de la circunferencia unidad permite comprobar la fórmula`
- **Reason**: Inanimate subject with an English verb (translator lesson).

### E26
- **Where**: `src/ch21_03.tex:34`
- **Class**: C fluency. **Severity**: suggestion
- **Now**: `El argumento se traslada a`
- **Proposed**: `El argumento se extiende a`
- **Reason**: "carries over" rendered literally.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 5 | 0 | 5 |
| B language or term | 1 | 3 | 6 | 10 |
| C fluency | 0 | 6 | 5 | 11 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **1** | **14** | **11** | **26** |

Paragraphs (more than 15 words, all 10 files): 139; with at least one error or should-fix: 17 (12 %).

## Verdict

The chapter reads as competent university Spanish on group theory: terms follow the term base, the five equivalents are
named once at their `\term` and nowhere else in the book, register and box mechanics hold, and nothing is missing or
left in English. Its meaning is the English one apart from four places where a pronoun or a coordination lets a Spanish
reader take a different claim (E1, E3, E4, E10/E11); the rest are fluency points of the pilot's kind (pronouns with two
candidates, *cuya*-clauses read subject-first, stacked relatives).

## For OS

1. Term-base row "symmetry-adapted linear combination" (open, no source): preferred *combinación lineal adaptada por
   simetría (CLAS)*. Spanish course pages found by search write *combinaciones lineales adaptadas a la simetría* and
   mostly keep the English acronym SALC (Universidad de Alicante qce node96/98; UNAM amyd.quimica.unam.mx course pages;
   Universidad de Almería material via search summary; UAH Tema 2; LibreTexts es Química inorgánica cap. 5). No
   course page with *adaptada por simetría* was found (search summary only, weak). The chapter's own subsection title
   is *Orbitales adaptados a la simetría*. Suggest *adaptada a la simetría*, and a native decision on CLAS vs SALC as the
   shown acronym.
2. "Ejemplo breve" in running text: Chapters 2-20 write *del ejemplo breve* unquoted, while “Ahora usted” is quoted.
   E13 applies the quotation rule; a book-wide decision (and one pass) is needed either way.
3. E2 assumes the Table 21.1 width problem was the word *primero*; *tras* is shorter than the current *antes*.

## Source wording? (English 2.2 candidates)

1. `book/src/ch21_02.tex:274-275` "perpendicular to the principal axis or the molecule's only symmetry element besides
   E": parses also as "perpendicular to [the axis or the only element]"; e.g. "whether it is perpendicular to the
   principal axis or is the molecule's only symmetry element besides E".
2. `book/src/ch21_01.tex:290-292` "The rare groups … are chiral too": molecules of those groups are chiral, not the
   groups (the translator's english_issues item 1).
3. `book/src/ch21_01.tex:246-247` "reverses the part of a vector perpendicular to the plane": "the component of a
   vector that is perpendicular to the plane" would remove the attachment ambiguity (minor).
