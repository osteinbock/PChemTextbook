# Check flags, Chapter 24 (Spanish full run)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort, a fresh agent, not the translator. Flags only; nothing else was edited.
- **Date and time:** 2026-11-24T23:09 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 (in full); `spec/termbase_es_book.md` 0.3 (header, section A, and sections
  E Ch. 21-27 in full; every "[once: yes]" equivalent of the whole term base scanned by script, 248 forms);
  `spec/strings_glossary_es.md`; `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5; CLAUDE.md hard rules 1-4; `agents/translator_es.md` 2.1
  (its lessons and grep list); the orchestrator's rules of the brief (rapidez, Δ masculine, gas names in words in alt
  texts and long descriptions, box names in quotes in running text).
- **Files read:** English `book/src/ch24_opener.tex`, `ch24_0{1,2,3}{,_practice,_solutions}.tex` (English 2.1, commit
  0130b9a0) and the figure texts of `book/compute/ch24/ch24_0{1,2,3}.py`; Spanish `translations/es/src/ch24_*.tex`
  (10 files), `strings/ch24_0{1,2,3}.py`, the generated `build/compute/out/ch24_0{1,2,3}_es.tex`; the translator's
  `checks/ch24/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.
- **Build checked:** `es_tr24.pdf` (23:02 ET) and `build/html_es_tr24/` (23:06 ET), both newer than every source and
  strings file (latest 22:50 ET), so no rebuild. PDF read with `pdftotext -enc UTF-8 -layout`; HTML alt attributes,
  `aria-label` and `title` attributes, `<summary>` labels, `<details>` long descriptions, data-table headers and
  captions read from all pages of the job.

## Mechanical results

- `english_left.py es_tr24.pdf build/html_es_tr24 --allow checks/english_allow.txt`: **0 hits, 0 allowed.**
- `collisions_es.py es_tr24.pdf`: 1 candidate, false: "1.3 ppm, 166 Hz 1" is the fat label of Figure 24.5 followed
  by an axis tick of the same panel.
- `numbers_es.py ch24`: 10 files, 0 problems (`\val` 147, 22, 150, 119, 29, 148, 104, 32, 119, 1).
- Structure (own count, English against Spanish, every file): the `\label`, `\ref`, `\eqref` and `\begin` sequences
  are the same and in the same order, and the `\item`, `\term`, `\step` and `\includegraphics` counts match. The only
  difference is two added `\en{}` spans (FID in 24.3, *white* in R24.7), both allowed by R59b/R59d.
- Equivalents named once in this chapter (*razón giromagnética*, *desprotegido*, *sistema rotatorio*, *relajación
  espín-red*, *relajación espín-espín*, *agente de contraste*, *resonancia de espín electrónico*, *interacción
  hiperfina*, *marca de espín*; the acronyms NMR, MRI, EPR, ESR): each appears once, in parentheses at its `\term`.
  None occurs in `ch0*_*.tex`, `ch1*_*.tex` or `ch2[0-3]_*.tex` (grep over the joined text, line breaks removed).
  RMN, IRM and RPE are not used before Ch. 24 (13.1 mentions *resonancia magnética nuclear* in words only). The
  equivalent *factor g* of the g-value row is deliberately not named (translator note 1; see "for OS" 1). *Torque*
  follows 16.1, which names *momento de fuerza* once.
- No other "[once: yes]" equivalent occurs as a plain word, except the allowed ones: *con suficiente rapidez* (an
  adverb, 24.2) and *valor absoluto* for the real number γ (24.1). The elliptical *el agente* for the contrast agent
  is flagged (E19). *Trompo* (24.1) is the toy, not the rotor row's *trompo simétrico*.
- Orchestrator and translator rules: *rapidez* never names a rate; Δ masculine, with one slip (E13); no gas formula
  in an alt text or long description (24.2 writes *cloroformo deuterado*; CH2, CH3 and OH are groups, as in the
  English); one box name without quotes (E12); *ecuación de velocidad*, *dentro de un*, *temperatura absoluta*,
  *devuelve* (for a function), *por qué factor*, *n veces más*: 0. Register: *nosotros* in text, *usted* in every
  exercise and in Ahora usted; no *tú*, *vos*, *vosotros*. Percent with `\,\%` throughout; “…” quotation marks with
  the period outside; "ec." only in parentheses; R28 rayas correct in the 24.1 solutions.
- Generated text: the HTML pages have Spanish interface words throughout, but the solution links say "Solución de
  P24.n", where the glossary has "Resolución de P10.4" (E26, a book-wide string).
- Doubtful wording, searched (E of the role): *imagen potenciada en T1* is used by the Spanish pages of Mayo Clinic
  and of the Clínica Universidad de Navarra, and the Merck Manual writes *ponderadas en T1*: both are current, so the
  translator's choice stands. *Cuadruplete* (UNED) and *cuarteto* (Alicante) are both used for the NMR quartet: it
  stands. *Químico farmacéutico* is the professional title of pharmacists in Chile (Universidad de Chile, USACH) and
  Peru (Cayetano Heredia): this supports E5.

## Flags

Line numbers refer to the Spanish file. In a Now or Proposed string, "\n" marks a line break in the source. None
of these strings contains a TeX macro beginning with `\n`. A script confirmed that each of the 41 Now strings occurs
exactly once in its file.

**E1.** Where: `src/ch24_01.tex:5-6` (key idea). Class: C. Severity: should-fix.
Now: `radio a la frecuencia de Larmor lo invierten,`
Proposed: `radio a la frecuencia de Larmor invierten su orientación,`
Reason: the clitic *lo* can point to *núcleo*, *imán* or the nearer *campo* (pronoun rule); the English flips the nucleus.

**E2.** Where: `src/ch24_01.tex:279` (Math note). Class: B. Severity: suggestion.
Now: `que es mucho menor que el propio $x$.`
Proposed: `que es mucho menor que la propia $x$.`
Reason: two lines earlier the same note writes *con $x$ sustituida*, and Spanish letters are feminine; one gender for x.

**E3.** Where: `src/ch24_01.tex:169`. Class: C. Severity: suggestion.
Now: `Un espectrómetro se nombra por la frecuencia`
Proposed: `Un espectrómetro se designa por la frecuencia`
Reason: *nombrarse por* is a literal "is named by"; *designarse por* (or *se denomina según*) is the usual verb.

**E4.** Where: `src/ch24_01_practice.tex:4`. Class: B. Severity: should-fix.
Now: `Los químicos farmacéuticos registran`
Proposed: `Los químicos que desarrollan fármacos registran`
Reason: *químico farmacéutico* is a pharmacist's professional title in Chile and Peru (searched); the English means medicinal chemists.

**E5.** Where: `src/ch24_01_solutions.tex:131-132`. Class: B. Severity: should-fix.
Now: `los isótopos están en el cociente de sus\nabundancias,`
Proposed: `el cociente entre los números de núcleos de los dos isótopos es el de sus\nabundancias,`
Reason: R43e calque ("hold the isotopes in the ratio"); isotopes cannot "be in a ratio" (compare *contiene moléculas en proporción a*).

**E6.** Where: `src/ch24_02.tex:77`. Class: A. Severity: should-fix.
Now: `deja más densidad electrónica a su alrededor.`
Proposed: `deja más densidad electrónica alrededor de esos protones.`
Reason: R43f: *su* points to *el silicio*, the subject; the English says that silicon leaves density around the TMS protons.

**E7.** Where: `src/ch24_02.tex:111-112`. Class: A. Severity: should-fix.
Now: `la circulación que\ninduce el campo es más débil`
Proposed: `la circulación\ninducida por el campo es más débil`
Reason: *la circulación que induce el campo* reads first as "the circulation that induces the field", which reverses cause and effect.

**E8.** Where: `src/ch24_02.tex:157`. Class: C. Severity: should-fix.
Now: `Es el más alejado de todos, a`
Proposed: `Es el que aparece más hacia campo bajo de todos, a`
Reason: *el más alejado* does not say from what; the English means furthest downfield.

**E9.** Where: `src/ch24_02.tex:381` (box "En la práctica"). Class: C. Severity: should-fix.
Now: `carácter parcial de doble enlace. Espectros a`
Proposed: `carácter parcial de doble enlace. Los espectros registrados a`
Reason: a sentence opening on a bare plural noun is an English pattern (translator lessons 2.1).

**E10.** Where: `src/ch24_02.tex:330` (caption of Figure 24.3). Class: C. Severity: suggestion.
Now: `y las constantes de velocidad son elegidas`
Proposed: `y las constantes de velocidad son valores elegidos`
Reason: a passive with *ser* where Spanish says what was chosen (R35); the English "are chosen" means chosen values.

**E11.** Where: `src/ch24_02.tex:376` (box title). Class: A. Severity: suggestion (title, for OS's list).
Now: `\begin{practice}{La rotación del enlace amida de un repelente de insectos}`
Proposed: `\begin{practice}{La rotación en torno al enlace amida de un repelente de insectos}`
Reason: the molecule turns about the bond, and the bond itself does not rotate; the box text says *gira en torno a su enlace amida*.

**E12.** Where: `src/ch24_02_practice.tex:49`. Class: B. Severity: should-fix.
Now: `El recuadro En la práctica de la sección`
Proposed: `El recuadro “En la práctica” de la sección`
Reason: box names in running text take quotation marks (orchestrator, 2026-11-24); without them the name reads as "the box, in practice, of section".

**E13.** Where: `src/ch24_02_practice.tex:56-57`. Class: B. Severity: error.
Now: `Con la\n$\Delta^\ddagger H=\SI{\val{s242-deet-dH}}{\kilo\joule\per\mole}$ medida y la`
Proposed: `Con el\n$\Delta^\ddagger H=\SI{\val{s242-deet-dH}}{\kilo\joule\per\mole}$ medido y la`
Reason: Δ symbols are masculine (orchestrator rule); both the article and the participle must change.

**E14.** Where: `src/ch24_02_solutions.tex:71-72`. Class: C. Severity: should-fix.
Now: `de modo que está más cerca del caso de\nsegundo orden, y sus multipletes`
Proposed: `de modo que ese espectro está más cerca del caso de\nsegundo orden, y sus multipletes`
Reason: the grammatical subject of *está* and the owner of *sus* is *el cociente*; the English means the benchtop spectrum (pronoun rule).

**E15.** Where: `src/ch24_02_solutions.tex:124-125`. Class: C. Severity: should-fix.
Now: `No coinciden\ndos líneas, porque`
Proposed: `Ninguna línea\ncoincide con otra, porque`
Reason: *No coinciden dos líneas* reads as "two (particular) lines do not coincide"; the English means that no two lines coincide.

**E16.** Where: `src/ch24_03.tex:17`. Class: C. Severity: should-fix.
Now: `se suma en una magnetización neta`
Proposed: `da, al sumarse, una magnetización neta`
Reason: *sumarse en* calques "adds to"; Spanish says what the summed excess gives.

**E17.** Where: `src/ch24_03.tex:27-28`. Class: C. Severity: should-fix.
Now: `Hay algo más de momentos orientados a lo largo del campo\nque en contra de él.`
Proposed: `Los momentos orientados a lo largo del campo son algo más numerosos\nque los orientados en contra de él.`
Reason: *algo más de momentos* is not idiomatic Spanish for "slightly more of the moments".

**E18.** Where: `src/ch24_03.tex:164-165`. Class: C. Severity: suggestion.
Now: `no se puede distinguir de frecuencias más cercanas que\naproximadamente $1/T_2$.`
Proposed: `no se puede distinguir de frecuencias que difieran de la suya en menos de\naproximadamente $1/T_2$.`
Reason: the comparison of a frequency with 1/T2 is elliptical and reads as if frequencies were compared with a time; the proposal keeps the English claim.

**E19.** Where: `src/ch24_03.tex:364-368`, `src/ch24_03_practice.tex:37, 39`, `src/ch24_03_solutions.tex:50, 52, 57, 59, 64`. Class: B. Severity: should-fix.
Reason: *el agente* is the elliptical form of *agente de contraste*, the equivalent named once at the `\term` in 24.3 (*medio de contraste* is the preferred form). After the definition, the equivalent is not used as a plain word in its row's sense (see "for OS" 2). The pairs below are each unique in their file:
- `src/ch24_03.tex` Now: `Si se encuentra con el agente a` Proposed: `Si se encuentra con el medio de contraste a`
- `src/ch24_03.tex` Now: `y el agente la relaja` Proposed: `y este la relaja`
- `src/ch24_03.tex` Now: `el agente se` Proposed: `el medio de contraste se`
- `src/ch24_03_practice.tex` Now: `¿A qué concentración del agente se` Proposed: `¿A qué concentración del medio de contraste se`
- `src/ch24_03_practice.tex` Now: `que sin el agente tiene` Proposed: `que sin el medio de contraste tiene`
- `src/ch24_03_solutions.tex` Now: `así que el agente aumenta la` Proposed: `así que el medio de contraste aumenta la`
- `src/ch24_03_solutions.tex` Now: `así que el agente debe añadir` Proposed: `así que el medio de contraste debe añadir`
- `src/ch24_03_solutions.tex` Now: `y el agente añade los` Proposed: `y el medio de contraste añade los`
- `src/ch24_03_solutions.tex` Now: `(c) El agente` Proposed: `(c) El medio de contraste`
- `src/ch24_03_solutions.tex` Now: `(c) el agente añade la misma velocidad` Proposed: `(c) el medio de contraste añade la misma velocidad`

**E20.** Where: `src/ch24_03.tex:392-393`. Class: C. Severity: should-fix.
Now: `en un mismo campo, su resonancia está\nmucho más alta.`
Proposed: `en un mismo campo, la resonancia del electrón aparece\na una frecuencia mucho más alta.`
Reason: *su* can point to the nearer *protón* (pronoun rule), and a resonance *está alta* is loose; the English means the electron's resonance frequency.

**E21.** Where: `src/ch24_03_practice.tex:61`. Class: C. Severity: should-fix.
Now: `debe ser más estrecha que su separación`
Proposed: `debe ser más estrecha que la separación entre ambas`
Reason: *su* reads as the line's own separation; the English means the separation of the two lines.

**E22.** Where: `src/ch24_03.tex:262` and `src/ch24_03_solutions.tex:54`. Class: C. Severity: suggestion.
Now (`ch24_03.tex`): `a partir del $T_1$ almacenado de la sustancia gris` Proposed: `a partir del valor de $T_1$ registrado para la sustancia gris`
Now (`ch24_03_solutions.tex`): `como el $T_1$ almacenado` Proposed: `como el valor de $T_1$ de partida`
Reason: *almacenado* is a literal rendering of "stored" (data in a program); a Spanish reader expects the value given or recorded.

**E23.** Where: `src/ch24_03.tex:314` and `331`. Class: C. Severity: suggestion.
Now: `amplían el mapa hasta una imagen` Proposed: `convierten el mapa en una imagen`
Now: `el\nlíquido aparece como lo más brillante` Proposed: `el\nlíquido es lo más brillante de la imagen`
Reason: both are literal ("extend the map to an image", "appears brightest") and read stiffly.

**E24.** Where: `strings/ch24_02.py:50-51` (s242-f1-alt, read aloud). Class: B. Severity: should-fix.
Now: `cuadruplete de área #0 hacia #1 ppm, ` Proposed: `cuadruplete (área #0) cerca de #1 ppm, `
Now: `línea única de área #2 hacia #3 ppm y triplete de área #4 hacia #5 ppm.` Proposed: `línea única (área #2) cerca de #3 ppm y triplete (área #4) cerca de #5 ppm.`
Reason: R43d: read aloud, "de área dos hacia tres punto siete" runs the area and the position together, and *hacia* also means "toward". The new text is about 152 characters, within the runner's limit of 160.

**E25.** Where: `strings/ch24_02.py:74-75` (s242-f2-long). Class: C. Severity: should-fix.
Now: `eje horizontal va desde más #0 Hz, a la izquierda, hasta menos #1 Hz, a la ` Proposed: `eje horizontal representa la frecuencia respecto del punto medio entre dos sitios separados por #2 Hz, `
Now: `derecha, del punto medio entre dos sitios separados por #2 Hz; sin intercambio, ` Proposed: `desde más #0 Hz, a la izquierda, hasta menos #1 Hz, a la derecha; sin intercambio, `
Reason: *a la derecha, del punto medio* reads as "to the right of the midpoint"; the axis is the frequency measured from the midpoint. R61 allows the placeholders to move.

**E26.** Where: `strings/ch24_03.py:71` (s243-fig3-alt) and `:84` (s243-fig3-long). Class: B. Severity: should-fix.
Now: `separadas por intervalos iguales a, con` Proposed: `separadas por intervalos iguales de valor a, con`
Now: `muestran que las líneas vecinas están separadas por a.` Proposed: `muestran que las líneas vecinas están separadas por la distancia a.`
Reason: a screen reader speaks the symbol *a* as the preposition ("iguales a, …", "separadas por a"), so the listener hears an unfinished phrase.

**E27.** Where: `strings_es.py:119` (book-wide HTML string; seen in `build/html_es_tr24/Ch24.Sx2.html`). Class: D. Severity: should-fix.
Now: `('title="Solution of ', 'title="Solución de '),`
Proposed: `('title="Solution of ', 'title="Resolución de '),`
Reason: `strings_glossary_es.md` §6 (approved, OS 17) has "Resolución de P10.4", so that *solución* never collides with the chemical solution. This is a book build string, outside the chapter files; it goes to the owner of the build. Ch. 16 shows it too.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 2 (E6, E7) | 1 (E11) | 3 |
| B language or term | 1 (E13) | 6 (E4, E5, E12, E19, E24, E26) | 1 (E2) | 8 |
| C fluency | 0 | 10 (E1, E8, E9, E14, E15, E16, E17, E20, E21, E25) | 5 (E3, E10, E18, E22, E23) | 15 |
| D completeness | 0 | 1 (E27) | 0 | 1 |
| **All** | **1** | **19** | **7** | **27** |

Note: E19 covers ten occurrences in three files and counts as one flag. About 15 %
of the chapter's paragraphs, practice items and solutions (about 22 of 150, counted by hand) contain at least one
should-fix or error.

## Verdict

To a Spanish-speaking professor the chapter reads as careful, fluent university Spanish. The register holds, the
term base is followed, every equivalent is named once at its `\term`, and the quantitative idioms of R43d are handled
well ("unas … veces esa diferencia", "dividida entre", "el cociente entre"). Its meaning is the English one: no number,
sign, condition or held-fixed quantity was changed. Two sentences can be misread: in E7 the cause and effect swap,
and in E6 *su* points to the wrong noun. The remaining flags are pronouns that can point to two nouns, a few English
sentence shapes, one feminine Δ, and three alt and long-description phrases that do not survive being read aloud.

## For OS (at most 5)

1. **Term-base row "g-value" (24.03):** the approved equivalent *factor g* [once: yes] is also the chapter's and
   17.3's word for the signed g-factors (*factor g nuclear*, *factor $g$ del electrón*), which the English keeps apart
   from the positive g-value of EPR. The translator did not name it, rightly in my view. I propose "[once: no]" or a
   note in the "Context or distinction" column.
2. **E19:** is the elliptical *el agente* a use of the named-once equivalent *agente de contraste*? I read it as one,
   and Spanish radiology says *el medio de contraste* or *el contraste* in full. If OS accepts *el agente* as an
   ordinary noun, E19 falls.
3. **Subscript w** in *T*<sub>1,w</sub> (R24.7, explained as "(w, del inglés *white*)"): §6a and the front-matter
   table of R45 have no row for it. The choice is to keep w with its explanation (as now) or to change it to b
   (*blanca*) in both files (translator note 6).
4. **E27** is book-wide (`strings_es.py`), not a Chapter 24 file; the glossary's approved *Resolución de* is not what
   the build prints.

## Source wording? (R43c, for the English 2.2 candidate list)

- `book/src/ch24_01.tex:87-90` (caption of Table 24.1), the translator's item: "shift each frequency slightly, by
  tens of parts per million for 1H". This holds for the shielding relative to a bare nucleus (water 25.7 ppm, 24.2),
  but a reader who compares it with the δ scale (about 10 ppm for protons, Table 24.2) reads it as the spread of
  shifts. "by some tens of parts per million (the shielding; shifts relative to TMS span about 10 ppm for 1H)" or
  similar would remove the ambiguity. This is wording, not an error.
- `book/src/ch24_03.tex:151-152`: "cannot be told apart from frequencies closer than about 1/T2" is elliptical
  ("closer to it than"); the Spanish proposal of E18 states the meaning.
