# Chapter 26 check flags (Spanish edition)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date:** 2026-11-24, 23:48 ET.
- **Source:** English 2.1, `book/src/ch26_*` at commit 0130b9a0.
- **Files read in full:** `translations/es/src/ch26_opener.tex`, `ch26_01.tex`, `ch26_01_practice.tex`,
  `ch26_01_solutions.tex`, `ch26_02*.tex`, `ch26_03*.tex`; `translations/es/strings/ch26_01.py`, `ch26_02.py`,
  `ch26_03.py`; `build/compute/out/ch26_0{1,2,3}_es.tex` (alt texts and long descriptions with the numbers filled in);
  the English counterparts in `book/src/` and the English figure texts (`build/compute/out/ch26_0*.tex`); the
  translator's notes `checks/ch26/notes.md`, `titles.md`, `terms_new.md`, `english_issues.md`.
- **Build checked:** `es_tr26.pdf` (pdftotext -layout) and `build/html_es_tr26/` (table headers, details
  summaries), orchestrator build of about 23:35 ET; gate `es_tr26` passed (PDF/UA-2, axe 0, reflow 0, numbers 0,
  labels 0, fallbacks 0, English left 0).

## Mechanical results

| Check | Result |
| --- | --- |
| `english_left.py es_tr26.pdf build/html_es_tr26 --allow checks/english_allow.txt` | 0 hits, 0 allowed |
| `collisions_es.py es_tr26.pdf` | 0 candidates |
| `numbers_es.py ch26_opener ch26_01 … ch26_03_solutions` | 10 files, 0 with problems |
| Structure (script: `\label`, `\ref`, `\eqref`, `\val`, `\begin`, `\term`, `\step`, items, `\figimage`) | identical to the English in every file; `\val` order differs in 26.1 and 26.3 (sentence order only, same multiset) |
| "(también X)" equivalents | two, both at a `\term` in 26.1: *ensamble*, *colectivo* (row "ensemble") and *ensamble canónico* (row "canonical ensemble"); none of the three occurs in Chapters 0–25 (grep of `src/ch*_*.tex`), and none is used as a plain word in Chapter 26 |
| Other "[once: yes]" equivalents as plain words (script over all term-base rows) | hits only in another sense: *razón* = reason (26.2:42), *ajustada* = fitted (26.1:410, strings 26.1), *celda* = phase-space cell (26.2:422); not flagged |
| Fixed rules | no *rapidez*; no "la Δ"; no *devuelve*, *por un factor*, *n veces más*, *temperatura absoluta*, *ecuación de velocidad*; "en equilibrio" only for "at equilibrium"; gas names in words in every alt text and long description ("HD" kept as letters, as in the English); register: *nosotros* in text and Method steps, *usted* in every exercise and Ahora usted |

## Flags

### E1
- **Where:** src/ch26_01.tex:22
- **Class:** B (term) · **Severity:** should-fix
- **Now:** `queda muy por debajo de cualquier cantidad medible`
- **Proposed:** `queda muy por debajo de todo lo que puede medirse`
- **Reason:** *cantidad* is the book's term for amount of substance; here it is an everyday word (translator lesson 2.1).

### E2
- **Where:** src/ch26_01.tex:309
- **Class:** B (term) · **Severity:** should-fix
- **Now:** `solo en una cantidad despreciable`
- **Proposed:** `solo de forma despreciable`
- **Reason:** As E1: *cantidad* used for "an amount" of ln Q.

### E3
- **Where:** src/ch26_03.tex:100
- **Class:** B (term) · **Severity:** should-fix
- **Now:** `queda por encima del fondo de su pozo de potencial en una cantidad`
- **Proposed:** `queda por encima del fondo de su pozo de potencial en un valor`
- **Reason:** As E1 (an amount of energy); the sentence continues "igual a la energía del punto cero".

### E4
- **Where:** src/ch26_03.tex:207
- **Class:** B (term) · **Severity:** should-fix
- **Now:** `queda por debajo de los átomos separados en una cantidad igual`
- **Proposed:** `queda por debajo de los átomos separados en un valor igual`
- **Reason:** As E1 and E3.

### E5
- **Where:** src/ch26_01.tex:369
- **Class:** C (pronoun rule) · **Severity:** should-fix
- **Now:** `medida desde la del par separado`
- **Proposed:** `medida desde la energía del par separado`
- **Reason:** "medida … la del" can attach to the nearer feminine noun *distancia* ("a distance measured from that of the separated pair"); the English measures the energy.

### E6
- **Where:** src/ch26_01.tex:381
- **Class:** C (pronoun rule) · **Severity:** suggestion
- **Now:** `que ahora podemos atribuir a la forma del potencial.`
- **Proposed:** `una temperatura que ahora podemos atribuir a la forma del potencial.`
- **Reason:** The relative *que* follows "la figura~\ref{…}," and can be read as the figure; the English traces the Boyle temperature.

### E7
- **Where:** src/ch26_01_practice.tex:41–42
- **Class:** C (ambiguity) · **Severity:** should-fix
- **Now:**
  ```
  la variación de la temperatura de la capa que
  causaría una variación de energía de esa magnitud, $\Delta E_\mathrm{rms}/C_V$.}
  ```
- **Proposed:**
  ```
  la variación de temperatura que una variación de energía de esa
  magnitud causaría en la capa, $\Delta E_\mathrm{rms}/C_V$.}
  ```
- **Reason:** With *que* first and the subject after the verb, the sentence also reads "the temperature change that would cause an energy change", the reverse causation.

### E8
- **Where:** src/ch26_01_practice.tex:72
- **Class:** B · **Severity:** suggestion
- **Now:** `la muestra unida tiene el único factor`
- **Proposed:** `la muestra unida tiene un solo factor`
- **Reason:** "the single factor (2N)! in place of N! N!" means one factor instead of two; *el único factor* says "the only factor".

### E9
- **Where:** src/ch26_01.tex:21
- **Class:** C · **Severity:** suggestion
- **Now:** `dispersión de esa energía relativa a su media`
- **Proposed:** `dispersión de esa energía en relación con su media`
- **Reason:** *energía relativa a su media* reads first as "the energy relative to its mean" (adjective on the nearer noun); the English means the spread relative to the mean.

### E10
- **Where:** src/ch26_02.tex:359
- **Class:** C · **Severity:** should-fix
- **Now:** `capacidades caloríficas del monóxido de carbono sólido y líquido y de sus entalpías de transición`
- **Proposed:** `medidas de la capacidad calorífica del monóxido de carbono sólido y líquido y de sus entalpías de transición`
- **Reason:** "a partir de sus capacidades caloríficas del monóxido de carbono" puts a possessive and a *de* complement on one noun, a literal "their heat capacities of CO"; with the proposal the line reads "a partir de sus medidas de la capacidad calorífica del monóxido de carbono … y de sus entalpías de transición".

### E11
- **Where:** src/ch26_02.tex:385
- **Class:** C (pronoun rule) · **Severity:** should-fix
- **Now:** `de las disposiciones de los hidrógenos que permiten`
- **Proposed:** `de las disposiciones de los hidrógenos permitidas por`
- **Reason:** "los hidrógenos que permiten las reglas del hielo" also reads "the hydrogens that allow the ice rules"; the participle removes the reversible *que*.

### E12
- **Where:** src/ch26_02.tex:286
- **Class:** B (precise term) · **Severity:** suggestion
- **Now:** `por el estiramiento de una molécula que rota`
- **Proposed:** `por el alargamiento de una molécula que rota`
- **Reason:** The same section uses *estiramiento* for the stretching vibrations (line 320); *alargamiento* keeps centrifugal stretching apart from the vibrational mode.

### E13
- **Where:** src/ch26_02.tex:220
- **Class:** C · **Severity:** suggestion
- **Now:** `La misma ecuación pone en números las excepciones`
- **Proposed:** `La misma ecuación cuantifica las excepciones`
- **Reason:** *poner en números* calques "puts into numbers".

### E14
- **Where:** src/ch26_02_practice.tex:61–62
- **Class:** C · **Severity:** should-fix
- **Now (1):** `\SI{\val{s262-c2-d2-M}}{\gram\per\mole}; sus temperaturas características rotacionales,`
- **Proposed (1):** `\SI{\val{s262-c2-d2-M}}{\gram\per\mole}, y sus temperaturas características rotacionales son`
- **Now (2):** `\SI{\val{s262-c2-d2-thR}}{\kelvin}, y sus temperaturas`
- **Proposed (2):** `\SI{\val{s262-c2-d2-thR}}{\kelvin}. Sus temperaturas`
- **Reason:** As written, "sus temperaturas rotacionales, …, y sus temperaturas vibracionales … mantienen todas las moléculas en v=0" makes both sets of temperatures the subject of *mantienen*; only the vibrational temperatures keep the molecules in v=0.

### E15
- **Where:** src/ch26_02_solutions.tex:135
- **Class:** C · **Severity:** suggestion
- **Now:** `tiene casi la misma entropía. (c)`
- **Proposed:** `tiene casi la misma entropía que el $\mathrm{D_2}$. (c)`
- **Reason:** "por eso también el HD … tiene casi la misma entropía" leaves "the same as what" open; the English compares HD with D₂.

### E16
- **Where:** src/ch26_03.tex:264; src/ch26_03_solutions.tex:41–42
- **Class:** B (R43e calqued verb) · **Severity:** should-fix
- **Now (1):** `que contiene solo el \val{s263-we-pop}\,\% de los átomos`
- **Proposed (1):** `en el que se encuentra solo el \val{s263-we-pop}\,\% de los átomos`
- **Now (2):**
  ```
  es la altura del nivel superior, que
  contiene el \val{s263-p3-pop}\,\% de los átomos
  ```
- **Proposed (2):**
  ```
  es la altura del nivel superior, en el que
  se encuentra el \val{s263-p3-pop}\,\% de los átomos
  ```
- **Reason:** "a level holds atoms" is the R43e calque *contiene moléculas*; in (1) and (2) the *que* also follows *altura*.

### E17
- **Where:** src/ch26_03.tex:278
- **Class:** C · **Severity:** should-fix
- **Now:** `conservada hasta \val{s263-dec}~$\mathrm{kJ\,mol^{-1}}$`
- **Proposed:** `expresada con una precisión de \val{s263-dec}~$\mathrm{kJ\,mol^{-1}}$`
- **Reason:** "kept to 0.01 kJ/mol" is a precision; *conservada hasta 0.01 kJ/mol* reads as "kept up to (a value of) 0.01 kJ/mol".

### E18
- **Where:** src/ch26_03.tex:315; strings/ch26_03.py:51 (s263-f1-alt)
- **Class:** A · **Severity:** suggestion
- **Now (1):** `la recta calculada difiere`
- **Proposed (1):** `la línea calculada difiere`
- **Now (2):** `la recta calculada con funciones de`
- **Proposed (2):** `la línea calculada con funciones de`
- **Reason:** The English says "the computed line"; the curve is only "nearly a straight line" (the long description and line 323 say so), so *recta* claims more. Alt text stays at 148 characters.

### E19
- **Where:** src/ch26_03.tex:304
- **Class:** A · **Severity:** suggestion
- **Now:** `muestran también hacia dónde se inclina la balanza`
- **Proposed:** `muestran también en qué punto se inclina la balanza`
- **Reason:** "where the balance tips" is the tipping point (K = 1, near the temperature found next); *hacia dónde* asks which side wins.

### E20
- **Where:** src/ch26_03.tex:452
- **Class:** C · **Severity:** suggestion
- **Now:** `inclinan luego la balanza por debajo de`
- **Proposed:** `hacen luego que $K$ quede por debajo de`
- **Reason:** "inclinar la balanza por debajo de 4" mixes the metaphor with a number; the line then reads "hacen luego que K quede por debajo de 4".

### E21
- **Where:** src/ch26_03_solutions.tex:63
- **Class:** C · **Severity:** should-fix
- **Now:** `y omitirlos deja contados por defecto los estados de`
- **Proposed:** `y, si se omiten, el recuento se queda corto en los estados de`
- **Reason:** *deja contados por defecto* is not Spanish usage for "undercounts"; with the proposal the line reads "… el recuento se queda corto en los estados de los productos".

### E22
- **Where:** src/ch26_03_solutions.tex:133
- **Class:** C · **Severity:** should-fix
- **Now:** `moléculas por millón, supera su cantidad`
- **Proposed:** `moléculas por millón, supera a la cantidad que daría el emparejamiento`
- **Reason:** *su cantidad al azar* ("its random amount") is opaque; the line then reads "… supera a la cantidad que daría el emparejamiento al azar en aproximadamente …", as practice item (c) puts it.

### E23
- **Where:** strings/ch26_02.py:47–48 (s262-fig-alt)
- **Class:** B · **Severity:** should-fix
- **Now (1):** `calorimétrica se acerca a R ln(#0/#1)`
- **Proposed (1):** `calorimétrica es cercano a R ln(#0/#1)`
- **Now (2):** `y queda algo bajo R ln #2`
- **Proposed (2):** `y algo menor que R ln #2`
- **Reason:** *queda algo bajo R ln 2* reads aloud as "stays somewhat low"; "somewhat below" is *algo menor que* / *por debajo de*. The plain "algo por debajo de" would bring the alt text to 159 characters; the proposal is 150.

### E24
- **Where:** src/ch26_03.tex:259, 268 (Example 26.3)
- **Class:** C · **Severity:** suggestion
- **Now (1):** `doble de masa, y $\Lambda^3$ es proporcional a $m^{-3/2}$, así que`
- **Proposed (1):** `doble de masa, y $\Lambda^3$ es proporcional a $m^{-3/2}$, por lo que`
- **Now (2):** `y $\Theta_\mathrm{V}=\SI{\val{s263-we-ThV}}{\kelvin}$, así que`
- **Proposed (2):** `y $\Theta_\mathrm{V}=\SI{\val{s263-we-ThV}}{\kelvin}$ da`
- **Reason:** *así que* occurs six times in the Resolución of the example (21 times in 26.3), twice within one sentence at lines 267–268; translator lesson "vary así que".

### E25
- **Where:** src/ch26_01.tex:322–323
- **Class:** B (box name) · **Severity:** suggestion
- **Now:**
  ```
  (la nota de
  matemáticas de la sección~\ref{sec-ch04-spontaneous})
  ```
- **Proposed:**
  ```
  (el recuadro “Nota de
  matemáticas” de la sección~\ref{sec-ch04-spontaneous})
  ```
- **Reason:** Box names in running text take quotation marks (orchestrator, 2026-11-24). The earlier chapters write "la nota de matemáticas" unquoted (8.1, 8.2, 17.2, 22.3 and others), so this is a book-wide question (for OS, item 2).

### E26
- **Where:** src/ch26_01.tex:233
- **Class:** B (doubtful wording, E) · **Severity:** suggestion
- **Now:** `del cobre macizo a`
- **Proposed:** `del cobre masivo a`
- **Reason:** "bulk copper" against a cluster: *macizo* means "solid, not hollow"; Spanish nanoscience writes *material masivo* (memory). One web search (es, "cobre masivo" nanopartículas) found no instance of either, which is weak evidence.

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 0 | 2 | 2 |
| B language or term | 0 | 6 | 4 | 10 |
| C fluency | 0 | 8 | 6 | 14 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **0** | **14** | **12** | **26** |

Share of paragraphs with at least one should-fix: 15 of about 174 units (114 text paragraphs, 26 items, 26
solutions, 8 alt texts and long descriptions), about 9 %.

## Verdict

The chapter reads as careful university Spanish: the register, the term base, the R43d phrasings (*en un factor de*,
*multiplicándose por*, *de lo debido*, values separated from their temperatures in prose and long descriptions) and
the alt texts follow the rules, and no number, sign, condition, held-fixed quantity or distinction differs from
English 2.1. What a Spanish-speaking professor would still change is local: *cantidad* used as an everyday word four
times, a handful of reversible *que* clauses (E5, E7, E11), one elliptical sentence that gives two subjects one verb
(E14), and a few literal verb choices (*contiene* for a level, *deja contados por defecto*, *conservada hasta*).

## For OS

1. **rms spread.** "Root-mean-square spread" is *dispersión cuadrática media* (26.1 and the strings, eight times).
   Term base row "root mean square (rms)" (A, open native) prescribes *raíz cuadrática media*, and Chapter 12 writes
   *raíz del desplazamiento cuadrático medio* for rms, keeping *X cuadrático medio* for the mean square. Chapter 14.4
   defines *dispersión* as *la desviación cuadrática media*, the rms deviation. In 26.1 the text says "su raíz
   cuadrada" at the definition, so the meaning is clear in context, but the book's two conventions differ. A
   term-base decision, not a translator slip; no change proposed until the row is settled.
2. **Box names in running text** (E25): the quotation-mark rule against the unquoted "la nota de matemáticas" used
   in every earlier chapter. Decide once for the book.
3. **Ensemble with two equivalents** (translator note 1): *colectividad (también ensamble o colectivo)* follows the
   row, which marks both "[once: yes]"; the row is open (native). No objection from this check.

## Source wording? (English 2.2 candidates)

- `book/src/ch26_01.tex:116–118`: "differentiating the sum gives −⟨E²⟩" (the factor 1/Q is meant); already listed by
  the translator in `english_issues.md`. Confirmed: the sentence is right only with 1/Q in mind.
- `book/src/ch26_01.tex:13`: "a real gas, however, is a crowd" uses the book's term "real gas" for an actual gas;
  already listed by the translator. Confirmed.
- `book/src/ch26_02_practice.tex:58–60`: "their rotational temperatures X, Y, and Z K, and their vibrational
  temperatures, … and above, keep every molecule in v=0" can be read with both sets of temperatures as the subject
  of "keep" (the cause of E14).
