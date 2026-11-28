# Check flags, Chapter 27 (Spanish full run)

- Checker: Spanish chapter checker (role `translations/es/agents/checker_es.md`, version 1), not the translator.
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- Date: 2026-11-24, 23:34 ET.
- Source: English 2.1, `book/src/ch27_*` at commit 0130b9a0.
- Files read in full: `translations/es/src/ch27_opener.tex`, `ch27_01.tex`, `ch27_01_practice.tex`,
  `ch27_01_solutions.tex`, `ch27_02.tex`, `ch27_02_practice.tex`, `ch27_02_solutions.tex`;
  `translations/es/strings/ch27_01.py`, `ch27_02.py`; the English counterparts in `book/src/` and the figure texts of
  `book/compute/ch27/ch27_02.py`; the translator's `checks/ch27/notes.md`, `terms_new.md`, `titles.md`,
  `english_issues.md`.
- Build checked: `translations/es/es_tr27.pdf` (23:18 ET) and `translations/es/build/html_es_tr27/` (23:22 ET), both newer
  than every Chapter 27 source (latest 23:15 ET), so no rebuild. Gate `build/es_tr27_gate.txt`: passed. Read: PDF
  pages 2, 4, 8, 9 as images (figures 27.1–27.3, eq. 27.5), the HTML `<img alt>` texts, `<details>` long descriptions,
  data-table headers, the chapter page, summary and solutions pages.

## Mechanical results

- Structure (script over `\label`, `\ref`, `\eqref`, `\val`, `\begin`, items, `\term`, `\step`, `\figimage`, `\index`,
  `\SI`, `\emph`): identical to the English and in the English order, except (1) `\eqbreak` 7 → 8 in `ch27_01.tex`
  (eq. 27.5, intended) and (2) two `\val` keys swapped in the solution of R27.3 (`chl-ch27-rat-electronic` (b):
  "menor que el valor medido, X, en un factor de Y"), a Spanish word order with the same numbers.
- `numbers_es.py`: 7 Spanish files, 0 problems (`\val` 94, 28, 150, 111, 51, 180, 0).
- `english_left.py es_tr27.pdf build/html_es_tr27 --allow checks/english_allow.txt`: 0 hits.
- `collisions_es.py es_tr27.pdf`: 0 candidates.
- **Eq. 27.5** (`eq-ch27-rat-steric`): content identical to the English, P ≈ (puntos de silla equivalentes) ×
  q_V,nueva/q_R,perd, with the §6a subscripts. In print it is set on one line (page 4). In the HTML the extra
  `\eqbreak` splits the parenthesis over two rows, each its own MathML element (`≈(\text{puntos de silla}` and
  `\qquad\text{ equivalentes})`); the 320 px test passes and nothing is lost. Only the line breaking differs.
- Named-once equivalents: one, *teoría del complejo activado*, at the `\term` of transition-state theory (27.1), the
  term base's "[once: yes]" row 27.01. grep of `translations/es/src/ch*_*.tex` for chapters 0–26: no earlier naming
  (Chapter 11 uses *teoría del estado de transición* without `\term` and without the equivalent). A script over all
  248 "[once: yes]" equivalents of the term base finds none used as a plain word in Chapter 27 (one false hit, the label
  `fig-ch10-mec-falloff`). *Punto de silla* for the pass throughout, as Chapter 11.
- *rapidez*: 0. Δ: masculine everywhere (*Δ‡H es el mismo*, *Δ‡S° se vuelve más negativo*). Gas and molecule names in
  alt texts and long descriptions: in words (*etano*); C–H and C–D are bonds. Register: *nosotros* in text, *usted* in
  every practice item, challenge and "Ahora usted".
- Box names: "del ejemplo breve" (P27.10, P27.14) and "la nota de matemáticas" (27.2) are generic references, lowercase
  without quotation marks, as in Chapters 1–6 (`ch04_01.tex:388`, `ch05_02.tex:228` and others); not flagged.

## Flags

**E1**
- Where: `src/ch27_01.tex:82–83` (alt text of figure 27.1)
- Class: A fidelity. Severity: should-fix.
- Now (two lines):
  ```
  la barrera va de un nivel más bajo a
      otro, y
  ```
- Proposed:
  ```
  la barrera está entre los niveles
      más bajos, y
  ```
- Reason: "un nivel más bajo a otro" reads "from one lower level to another"; the English says the barrier runs between
  the lowest levels, as the caption does.

**E2**
- Where: `src/ch27_01.tex:421` (example 27.1, Resolución)
- Class: A fidelity (R43f). Severity: error.
- Now: `los cuatro átomos de hidrógeno del metano puede ser atacado con el hidrógeno del OH en cualquiera de`
- Proposed: `los cuatro átomos de hidrógeno del metano puede ser atacado por el OH, con el hidrógeno de este en cualquiera de`
- Reason: "atacado con el hidrógeno del OH" makes the hydrogen of OH the attacking end; the oxygen end attacks and OH's
  own hydrogen takes one of three positions (as line 450 says).

**E3**
- Where: `src/ch27_01_solutions.tex:122` (R27.1 (c))
- Class: A fidelity (R43a.1). Severity: should-fix.
- Now: `así que cualquier $\nu^\ddagger$ dentro del límite da el mismo producto, como ocurre en`
- Proposed: `así que, en ese límite, cualquier $\nu^\ddagger$ da el mismo producto, como ocurre en`
- Reason: "in the limit" (x ≪ 1) is not "dentro del límite" (within a bound); the role lesson bans this *dentro de*.

**E4**
- Where: `src/ch27_01.tex:182`
- Class: C fluency (R43e). Severity: should-fix.
- Now: `Realizados con todas las suposiciones explícitas en la deducción~\ref{der-ch27-rat-tst}, estos pasos`
- Proposed: `Con todas las suposiciones enunciadas en la deducción~\ref{der-ch27-rat-tst}, estos pasos`
- Reason: calque of "carried out with"; "suposiciones explícitas en" is not how Spanish says "assumptions stated in".

**E5**
- Where: `src/ch27_01.tex:302`
- Class: C fluency. Severity: should-fix.
- Now: `Las potencias de la temperatura cuentan lo mismo.`
- Proposed: `Las potencias de la temperatura llevan a la misma conclusión.`
- Reason: in a section about counting states, "cuentan lo mismo" first reads as "count the same"; the English means
  "tell the same story".

**E6**
- Where: `src/ch27_01.tex:455`
- Class: C fluency (pronoun rule). Severity: should-fix.
- Now: `Sin embargo, solo explica parte de la`
- Proposed: `Sin embargo, el recuento solo explica parte de la`
- Reason: after "un atacante … pierde …", the omitted subject reads as the attacker; the English subject is the count.

**E7**
- Where: `src/ch27_02_solutions.tex:135` (R27.4 (c))
- Class: C fluency (pronoun rule). Severity: should-fix.
- Now: `El efecto túnel favorece al hidrógeno y lo elevaría.`
- Proposed: `El efecto túnel favorece al hidrógeno y elevaría el cociente.`
- Reason: *lo* attaches first to *hidrógeno*; the English "raise it" means the measured ratio.

**E8**
- Where: `src/ch27_02_solutions.tex:136` (R27.4 (c))
- Class: C fluency (pronoun rule). Severity: should-fix.
- Now: `que pueden moverlo en cualquiera de los dos`
- Proposed: `que pueden mover el cociente en cualquiera de los dos`
- Reason: *lo* follows *el carbono*; the English "move it" means the measured ratio.

**E9**
- Where: `src/ch27_02.tex:320`
- Class: C fluency. Severity: should-fix.
- Now: `El sencillo modelo del par C--H resulta quedar cerca de ese cociente medido.`
- Proposed: `El sencillo modelo del par C--H queda, por casualidad, cerca de ese cociente medido.`
- Reason: "resulta quedar" is a calque of "happens to come"; Spanish says it with an adverb.

**E10**
- Where: `src/ch27_02_solutions.tex:132` (R27.4 (c))
- Class: C fluency. Severity: suggestion.
- Now: `(c) Los dos coinciden de cerca a ambas temperaturas.`
- Proposed: `(c) Ambos concuerdan bien a las dos temperaturas.`
- Reason: "coincidir de cerca" is a calque of "agree closely".

**E11**
- Where: `src/ch27_02.tex:300`
- Class: C fluency. Severity: suggestion.
- Now: `Un efecto tan grande apoya que el`
- Proposed: `Un efecto tan grande apoya la idea de que el`
- Reason: "apoyar que" with the indicative reads oddly ("supports that"); "apoya la idea de que" keeps the strength of
  "supports".

**E12**
- Where: `src/ch27_02_solutions.tex:141` (R27.4 (c))
- Class: C fluency. Severity: suggestion.
- Now: `Sí apoyan que el enlace con el hidrógeno se rompe en la etapa limitante de la`
- Proposed: `Sí apoyan la idea de que el enlace con el hidrógeno se rompe en la etapa limitante de la`
- Reason: as E11.

**E13**
- Where: `src/ch27_01.tex:27`
- Class: B language (R27). Severity: suggestion.
- Now: `tabla~\ref{tab-ch11-cls-steric}, y después deducimos de ella`
- Proposed: `tabla~\ref{tab-ch11-cls-steric} y después deducimos de ella`
- Reason: serial comma in a list of three verbs with one subject ("Construimos …, la ponemos …, y después deducimos").

**E14**
- Where: `src/ch27_01.tex:54`
- Class: C fluency. Severity: suggestion.
- Now: `se deduce de la mecánica estadística sin nada más`
- Proposed: `se deduce solo de la mecánica estadística`
- Reason: "sin nada más" for "alone" reads as an afterthought; *solo* next to what it restricts.

**E15**
- Where: `src/ch27_02.tex:35`
- Class: C fluency. Severity: suggestion.
- Now: `traslaciones y rotaciones por separado, y la entropía`
- Proposed: `traslaciones y rotaciones independientes, y la entropía`
- Reason: "se pierden … por separado" can read as "are lost separately"; the English means the translations and rotations
  of the separate molecules.

**E16**
- Where: `src/ch27_02.tex:318`
- Class: B term. Severity: suggestion.
- Now: `Las fundamentales medidas`
- Proposed: `Las frecuencias fundamentales medidas`
- Reason: the noun is needed in Spanish (term base "fundamental (banda fundamental)"); "las fundamentales" alone is
  English shorthand.

**E17**
- Where: `src/ch27_02.tex:330–331`
- Class: C fluency (R43d in prose). Severity: suggestion.
- Now (two lines):
  ```
  pasa de \val{s272-w-kie}, a \SI{\val{s272-w-T}}{\kelvin}, a \val{s272-hi-kie}, a
  \SI{\val{s272-e-Thi}}{\kelvin}.
  ```
- Proposed:
  ```
  a \SI{\val{s272-w-T}}{\kelvin} vale \val{s272-w-kie}, y a
  \SI{\val{s272-e-Thi}}{\kelvin} vale \val{s272-hi-kie}.
  ```
- Reason: "pasa de 6.71, a 293 K, a 2.21, a 705 K" uses *a* three ways in one line; the role lesson prefers splitting
  value and condition, which this does with the condition first.

**E18**
- Where: `src/ch27_02.tex:410`
- Class: B language. Severity: suggestion.
- Now: `sección~\ref{sec-ch10-mechanisms} la incumplen a presión baja`
- Proposed: `sección~\ref{sec-ch10-mechanisms} no la cumplen a presión baja`
- Reason: *incumplir* is for rules and obligations; an assumption "is not met" (*no se cumple*).

**E19**
- Where: `src/ch27_01_practice.tex:66` (R27.3)
- Class: B language. Severity: suggestion.
- Now: `tiene un nivel fundamental cuatro veces`
- Proposed: `tiene un nivel fundamental cuádruplemente`
- Reason: "cuatro veces degenerado" is a calque of "fourfold"; Spanish writes *cuádruplemente degenerado* (as
  *doblemente*, *triplemente* in 15.2 and 16.1).

**E20**
- Where: `src/ch27_02_solutions.tex:75` (P27.11)
- Class: C fluency. Severity: suggestion.
- Now: `está más alto que el estiramiento C--H`
- Proposed: `está a un número de onda más alto que el estiramiento C--H`
- Reason: "lies higher" means at a higher wavenumber; "el estiramiento está más alto" leaves the quantity unnamed.

**E21**
- Where: `src/ch27_01.tex:241` (derivation 27.1)
- Class: C fluency. Severity: suggestion.
- Now: `es una energía dividida entre una energía por un`
- Proposed: `es una energía dividida entre el producto de una energía por un`
- Reason: "dividida entre una energía por un tiempo" can be read as (E/E)·t; naming the product fixes the grouping.

## Counts

| Class | Error | Should-fix | Suggestion | Total |
| --- | --- | --- | --- | --- |
| A fidelity | 1 | 2 | 0 | 3 |
| B language or term | 0 | 0 | 4 | 4 |
| C fluency | 0 | 6 | 8 | 14 |
| D completeness | 0 | 0 | 0 | 0 |
| Total | 1 | 8 | 12 | 21 |

Paragraphs with at least one should-fix or error: 8 of about 125 (text paragraphs, figure texts, practice items and
solutions), about 6 %.

## Verdict

Chapter 27 reads to a Spanish-speaking professor as careful, well-built Spanish with few English traces; the long
derivations are clear, the terms follow the term base and Chapter 11 (*punto de silla*, *recomendado*, *energía libre de
activación*), and the alt texts and long descriptions read well aloud. The meaning is the English one except for one
misidentified attacker in example 27.1 (E2) and two weakened conditions (E1, E3); the rest are pronoun and
calque fixes.

## For OS (at most 5)

1. *Ritmo* (`ch27_01.tex` lines 55, 123, 137, 151, 171, 180, 228; `ch27_01_solutions.tex:121`) names the per-complex
   rate of crossing (s⁻¹). The term base row "rate (general, of a process)" says *velocidad*; the translator departs from
   it on purpose so that *velocidad* stays for the rate of reaction and the speed *v* in the same sentences (notes item
   4). It reads correctly; whether a native chemist would prefer *frecuencia de cruce* is a question for the native
   reviewer, not a flag.
2. *Región de transición* for "falloff" (`ch27_02.tex:413`), the term-base form (open, native), sits in a chapter about
   the transition state; the sentence points back to figure 10.x, so the reading holds, but the native reviewer should
   see the collision.
3. *Varias veces más lenta / más deprisa* (opener; 27.2 key idea) for "several-fold": R43d warns against "n veces más";
   with the vague *varias* no claim changes. Left for the native reviewer.
4. New terms from memory only: *laxo* (loose complex), *recruce* (recrossing), *cuasiequilibrio*, *tramo* (`terms_new.md`).
5. Eq. 27.5 in the HTML: the parenthesis opens in one MathML row and closes in the next (see mechanical results). Content
   identical; acceptable unless OS wants the break outside the parenthesis.

## Source wording? (R43c, candidates for English 2.2)

1. `book/src/ch27_01.tex:393–394`, "each of methane's four hydrogen atoms can be met with the hydrogen of OH in any of
   three positions": the agent is implicit and "met with the hydrogen" invites the misreading of E2 (the translator's
   `english_issues.md` item 1 agrees). Candidate: "OH can attack each of methane's four hydrogen atoms with its own
   hydrogen in any of three positions about the C–H–O line".
2. `book/src/ch27_02.tex:25`, "Tunneling can exceed this limit": tunneling lets the isotope effect exceed the limit; the
   subject is the process, not the ratio. Candidate: "With tunneling, the ratio can exceed this limit".
3. `book/src/ch27_01.tex:222`, "an energy divided by an energy times a time": the grouping (energy × time) is left to the
   reader. Candidate: "an energy divided by the product of an energy and a time".
