# Chapter 6 check (Spanish): fidelity, language, fluency, completeness

- **Checker:** Spanish chapter checker for Chapter 6, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/checker_es.md` version 1. Not the translator.
- **Date:** 2026-11-24, 21:36–21:50 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 in full; `spec/termbase_es_book.md` 0.3 (sections A, B Chapters 0–7, F, G
  in full; tonight's rows "balanced" and "amount density" included); `strings/README.md`; strings glossary rows for
  line styles and markers; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md`; CLAUDE.md hard rules 1–4.
- **Files read, sentence by sentence against English 2.1 (commit `0130b9a0`):** `src/ch06_opener.tex`,
  `ch06_01*.tex`, `ch06_02*.tex`, `ch06_03*.tex`, `ch06_04*.tex` (13 files) against `book/src/ch06_*`;
  `strings/ch06_01.py` to `ch06_04.py` against the English templates in `book/compute/ch06/`;
  `build/compute/out/ch06_0{1,2,3,4}_es.tex`; the translator's `checks/ch06/notes.md`, `english_issues.md`,
  `terms_new.md`, `titles.md`.
- **Build checked:** `es_tr06.pdf` (21:28 ET; gate passed 21:35) read with `pdftotext -layout`, and
  `build/html_es_tr06/` (page titles, `<details>` summaries, data-table headers, aria labels, the chapter summary page
  `Ch6.Sx1.html`, the opener page); the nine figure previews `build/look/es_ch06_*.png` viewed. No build run.

## Mechanical results

- **Gate evidence (`build/gate/es_tr06/`):** veraPDF PDF/UA-2 PASS; labels 71 compared, 0 differ; numbers 13 files,
  0 problems; fallbacks none; English left 0; reflow FAIL 0 (8 OK-SCROLL tables).
- **`english_left.py es_tr06.pdf build/html_es_tr06 --allow checks/english_allow.txt`** (rerun): 0 hits, 0 allowed.
- **`collisions_es.py es_tr06.pdf`** (and `--words`): 1 candidate, a false hit ("ecuación 6.4 y, a partir de ella",
  R6.6 of 6.2: the "y" follows the equation number). Words before N.N numbers are all reference words or ordinary
  prose ("radio 1.0 mm", "a 298 K"); no real collision.
- **`numbers_es.py ch06`:** 13 Spanish files, 0 with problems; every `\val` key as often as in the English.
- **Structure count** (script): `\label`, `\ref`, `\eqref` (same order), `\term`, environments, `\step`,
  practice/challenge/solution items, `\figimage`, `\SI` identical in all 13 files; display math identical. Intended
  differences only: `\num{0.1}` for the English bare `0.1` (6.2, 6.2 solutions; comma build), `\en{bumping}` (6.4),
  "densidad molar" inside `\text{}` (6.1 solutions).
- **Equivalents named once** ("(también X)", seven in the chapter): *formas polimórficas*, *cambio de fase*, *línea de
  equilibrio entre fases*, *temperatura de ebullición* (6.1), *transición de fase de primer orden* (6.3), *ecuación de
  Laplace*, *ascensión capilar* (6.4). Grep of `src/ch0[0-5]_*.tex`: none of the seven is named in parentheses in an
  earlier chapter (no second naming). But *cambio de fase* is already used as a plain term in Chapters 3 and 4 (see
  For OS 3), and it is used once more in 6.1 after its naming (E24). Inside Chapter 6 every other equivalent appears
  only at its naming.
- **Tonight's term-base rows:** "densidad molar" used for every "amount density" (6.1 text, example, Table 6.1 header,
  practice, solutions; 6.4 practice); no "densidad de cantidad de sustancia". No balanced equation in Chapter 6;
  "ajustad-" occurs only in the fitting sense (6.1 caption, 6.3 "recta ajustada").
- **Register:** *nosotros* in running text, *usted* in Ahora usted, Método and every exercise; no *tú*, *vos*,
  *vosotros*. No R38 class (a) or (b) word (*actualmente, eventualmente, asumir, rango, evidencia, tasa, remover,
  reportar, devuelve* in the programming sense). Percent with thin space, "ec." only in parentheses, “…” quotes.
- **Figures:** labels fit except one (E25). Alt texts and long descriptions follow R43d ("va desde #a, a #b K, hasta
  …"; "entre #a y #b MPa").

## Flags

### E1
- **Where:** `strings/ch06_01.py:128-129` (s61-fk-alt, Figure 6.3)
- **Class:** A fidelity. **Severity:** error
- **Now:** `el diamante es estable solo sobre una línea '` and `'que sube desde unos #0 GPa; a alta temperatura es aproximado.'`
- **Proposed:** `el diamante es estable solo por encima de una línea '` and `'que parte de unos #0 GPa; a alta temperatura es aproximado.'` (filled in: 156 characters)
- **Reason:** English "stable only above a line"; read aloud, "estable solo sobre una línea" says "stable only on a
  line", a different phase diagram.

### E2
- **Where:** `src/ch06_02.tex:298` (caption, Figure 6.6)
- **Class:** A fidelity. **Severity:** error
- **Now:** `el vapor supera al hielo antes de que pueda`
- **Proposed:** `el vapor desplaza al hielo como fase estable antes de que pueda`
- **Reason:** English "overtakes" (falls below); in a chemical-potential figure "el vapor supera al hielo" reads "the
  vapor's potential exceeds the ice's", the opposite, and 6.2 uses "supera" in that sense two paragraphs later
  (lines 374, 377).

### E3
- **Where:** `src/ch06_02.tex:290`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `superar al hielo. La línea del líquido`
- **Proposed:** `desplazar al hielo como fase estable. La línea del líquido`
- **Reason:** As E2 ("could overtake the ice"); "superar" reads as "rise above" in a chemical-potential argument.

### E4
- **Where:** `src/ch06_02.tex:203` (Idea errónea frecuente)
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `de modo que el líquido lo supera en el punto de fusión.`
- **Proposed:** `de modo que en el punto de fusión el líquido pasa a tener el potencial químico más bajo.`
- **Reason:** As E2; "lo supera" can be read as the liquid exceeding ice (in enthalpy or potential); the next sentence
  needs the liquid below ice.

### E5
- **Where:** `src/ch06_02.tex:225`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `volumen molar gana más.`
- **Proposed:** `volumen molar es aquella cuyo potencial químico más sube.`
- **Reason:** English "gains more" (more chemical potential); "la fase … gana más" without an object reads "wins more",
  the opposite of being disfavored.

### E6
- **Where:** `src/ch06_02.tex:255`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `que favorece la presión no depende`
- **Proposed:** `favorecida por la presión no depende`
- **Reason:** "La fase que favorece la presión" parses first as "the phase that favors the pressure" (que = subject);
  English "which phase pressure favors".

### E7
- **Where:** `src/ch06_02_practice.tex:26` (P6.10 b)
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `(b) ¿Qué fase favorece la`
- **Proposed:** `(b) ¿A qué fase favorece la`
- **Reason:** Same reversal as E6 ("Which phase favors the pressure?"); the personal *a* fixes the object.

### E8
- **Where:** `src/ch06_02.tex:309`
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `El logaritmo del potencial químico del vapor`
- **Proposed:** `El logaritmo que aparece en el potencial químico del vapor`
- **Reason:** English "the logarithm in the chemical potential"; "el logaritmo del potencial químico" is ln μ (R43f).

### E9
- **Where:** `src/ch06_03.tex:64` (Deducción 6.1)
- **Class:** A fidelity. **Severity:** should-fix
- **Now:** `porque joules por mol divididos por kelvins por metros cúbicos por mol dan`
- **Proposed:** `porque joules por mol divididos por el producto de kelvins y metros cúbicos por mol dan`
- **Reason:** English "kelvins times cubic meters per mole"; "kelvins por metros cúbicos por mol" reads as K per m³ per
  mol, which does not give the stated unit.

### E10
- **Where:** `src/ch06_03.tex:192-193`
- **Class:** B language (R43d). **Severity:** should-fix
- **Now (two lines):**
  ```
  significativas. Por eso la pendiente de la línea de sublimación supera la de la línea de
  vaporización en la proporción de las entalpías, \val{s63-tab-Hratio}.
  ```
- **Proposed:**
  ```
  significativas. Por eso el cociente entre la pendiente de la línea de sublimación y la de la línea de
  vaporización es el de las entalpías, \val{s63-tab-Hratio}.
  ```
- **Reason:** "supera … en la proporción de las entalpías, 1.13" reads as an excess of 1.13 (R43d row "by what factor A
  exceeds B"); English "steeper in the ratio of the enthalpies".

### E11
- **Where:** `src/ch06_02.tex:355`
- **Class:** B language (R43d). **Severity:** should-fix
- **Now:** `\val{s62-vapfus} veces mayor que la que abre`
- **Proposed:** `\val{s62-vapfus} veces la que abre`
- **Reason:** "n veces mayor" is on the R43d avoid list (read as n or n + 1); the sentence reads "abre una diferencia
  unas 7 veces la que abre un kelvin de sobreenfriamiento".

### E12
- **Where:** `src/ch06_01_solutions.tex:93` (R6.1 b)
- **Class:** B language (R43d). **Severity:** should-fix
- **Now:** `crítica su densidad responde con una intensidad \val{s61-p1-idratio} veces mayor.`
- **Proposed:** `crítica el aumento de su densidad por bar es \val{s61-p1-idratio} veces el del gas ideal.`
- **Reason:** "veces mayor" (R43d), and "con una intensidad … mayor" leaves the compared quantity unnamed; English
  "responds X times more strongly" than the ideal gas of the same sentence.

### E13
- **Where:** `src/ch06_04.tex:47`
- **Class:** B language (R43d). **Severity:** should-fix
- **Now:** `supera al agua en un factor de \val{s64-hg-water-ratio}.`
- **Proposed:** `tiene una tensión superficial \val{s64-hg-water-ratio} veces la del agua.`
- **Reason:** "supera … en un factor de" mixes excess and ratio (R43d), and "el mercurio supera al agua" compares the
  liquids, not their surface tensions.

### E14
- **Where:** `src/ch06_01_solutions.tex:39-40` (P6.4 b)
- **Class:** C fluency. **Severity:** should-fix
- **Now (two lines):**
  ```
  La presión del punto triple ha recorrido una fracción \val{s61-e3b-frac} del
  camino entre la marca inferior y la superior,
  ```
- **Proposed:**
  ```
  La presión del punto triple está a una fracción \val{s61-e3b-frac} del
  camino que va de la marca inferior a la superior,
  ```
- **Reason:** A pressure does not "travel" a way; English "lies 0.79 of the way from the lower tick to the upper one"
  (direction kept with "que va de … a").

### E15
- **Where:** `src/ch06_04_solutions.tex:106` (R6.10)
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `Este valor ha recorrido una fracción`
- **Proposed:** `Esta presión se sitúa a una fracción`
- **Reason:** As E14 (English "This lies a fraction … of the way from 373 K to 393 K").

### E16
- **Where:** `src/ch06_01.tex:300`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `a \SI{\val{s61-iso-T}}{\kelvin} hasta \SI{\val{s61-path-plo}}{\bar} y enfriarlo`
- **Proposed:** `hasta \SI{\val{s61-path-plo}}{\bar}, manteniendo \SI{\val{s61-iso-T}}{\kelvin}, y enfriarlo`
- **Reason:** "Al bajar la presión a 304 K" reads first as "lowering the pressure to 304 K" (*bajar a* takes the
  target); English "lowering the pressure at 304 K to 25 bar".

### E17
- **Where:** `src/ch06_01_solutions.tex:59` (P6.6)
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `(3) Baje la presión a \SI{\val{s61-e5-T}}{\kelvin} hasta`
- **Proposed:** `(3) Manteniendo \SI{\val{s61-e5-T}}{\kelvin}, baje la presión hasta`
- **Reason:** As E16. (Steps 2 and 4, "Caliéntelo a 300 bar hasta 700 K", "Enfríe a 1 bar hasta 400 K", read right
  because the unit is not the verb's quantity; left.)

### E18
- **Where:** `src/ch06_03.tex:297`
- **Class:** C fluency (pronoun rule). **Severity:** should-fix
- **Now:** `respecto del comportamiento ideal, que aumenta la pendiente,`
- **Proposed:** `respecto del comportamiento ideal, la cual aumenta la pendiente,`
- **Reason:** "que" can point to "el comportamiento ideal"; it is the departure that steepens the curve. "la cual"
  agrees only with "la desviación".

### E19
- **Where:** `src/ch06_03.tex:470`
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `desde la roca caliente la base del hielo`
- **Proposed:** `desde la roca lleve la base del hielo`
- **Reason:** "la roca caliente" reads first as "the hot rock" (adjective), not the verb *calentar*; the sentence must be
  re-read.

### E20
- **Where:** `src/ch06_03_solutions.tex:54` (P6.15 c)
- **Class:** C fluency. **Severity:** should-fix
- **Now:** `La presión de vapor baja al enfriar más de lo que admite la`
- **Proposed:** `Al enfriar, la presión de vapor baja más de lo que admite la`
- **Reason:** "al enfriar más" attaches "más" to the cooling ("on cooling further"); English "falls further on cooling
  than the estimate allows".

### E21
- **Where:** `src/ch06_03.tex:449`
- **Class:** C fluency (pronoun rule). **Severity:** should-fix
- **Now:** `la presión sube a medida que crece.`
- **Proposed:** `la presión sube a medida que el hielo crece.`
- **Reason:** The unstated subject of "crece" defaults to "la presión" (a tautology); English "as it [the ice] grows".

### E22
- **Where:** `src/ch06_04.tex:334`
- **Class:** C fluency (pronoun rule). **Severity:** should-fix
- **Now:** `para que una gota no cambie su presión`
- **Proposed:** `para que una gota no cambie la presión del vapor`
- **Reason:** "su presión" can be the drop's (which is raised by 2γ/r); English "leaves its [the vapor's] pressure
  unchanged".

### E23
- **Where:** `src/ch06_04.tex:402`
- **Class:** B language. **Severity:** should-fix
- **Now:** `una cuestión de velocidades, que la termodinámica no responde.`
- **Proposed:** `una cuestión de velocidades a la que la termodinámica no responde.`
- **Reason:** *responder* takes *a* for the question answered; "que" also lets "velocidades" be the antecedent.

### E24
- **Where:** `src/ch06_01.tex:42`
- **Class:** B term (R11). **Severity:** should-fix
- **Now:** `impulsa el cambio de fase`
- **Proposed:** `impulsa la transición`
- **Reason:** *cambio de fase* is named once seven lines earlier ("(también cambio de fase)", line 35); R11: never again.

### E25
- **Where:** `strings/ch06_02.py:14` (label in `ch06_02_three`, Figure 6.4)
- **Class:** D completeness (figure). **Severity:** should-fix (for OS: tool)
- **Now:** `"liquid": "líquido",`
- **Proposed:** a per-figure offset for `ch06_02_three` only, for example `("líquido", {"dy": 0.6})` there; the shared key
  cannot move, because the same label sits correctly below its line in panel (b) of `ch06_02_mu_t`.
- **Reason:** In `build/look/es_ch06_02_three.png` the word "líquido" lies on the liquid line (the translator's note
  10); the module format has one value per English string for all three figures, so this needs a tool change.

### E26
- **Where:** `strings/ch06_01.py:99, 105` (s61-fw-long)
- **Class:** D completeness (R1, R61). **Severity:** suggestion (for OS: tool)
- **Now:** `(mil millones de pascales)` and `Los círculos vacíos marcan tres puntos triples`
- **Proposed:** keep until the runner exposes them; then `(#n Pa)` with the English exponent and a word value for
  "three" (as `s104-b-nT` in 10.4).
- **Reason:** The English computes both ("10⁹" from the axis maximum, "three" from `NUM_WORDS`); the Spanish types them,
  as the pilot's S25-4. Correct today; stale if the script changes.

### E27
- **Where:** `src/ch06_01.tex:130`
- **Class:** C fluency (pronoun rule). **Severity:** suggestion
- **Now:** `mientras que la evaporación al aire la compara solo con`
- **Proposed:** `mientras que la evaporación al aire compara $p^*$ solo con`
- **Reason:** The clitic "la" can point to "la presión total" just before it.

### E28
- **Where:** `src/ch06_01.tex:385`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `el diamante tiene la energía libre de Gibbs mayor`
- **Proposed:** `el diamante tiene la mayor energía libre de Gibbs`
- **Reason:** Postposed "mayor" after a four-word term reads stiffly.

### E29
- **Where:** `src/ch06_02.tex:254`
- **Class:** C fluency (pronoun rule). **Severity:** suggestion
- **Now:** `menos que el del líquido al comprimirlo`
- **Proposed:** `menos que el del líquido al comprimir`
- **Reason:** "lo" can be the solid or the liquid; both are compressed.

### E30
- **Where:** `src/ch06_03.tex:420`
- **Class:** B language. **Severity:** suggestion
- **Now:** `se mantiene dentro de un pequeño porcentaje hasta`
- **Proposed:** `se cumple con un error de un pequeño tanto por ciento hasta`
- **Reason:** "dentro de un pequeño porcentaje" calques "to within a few percent".

### E31
- **Where:** `src/ch06_04.tex:163`
- **Class:** C fluency (pronoun rule). **Severity:** suggestion
- **Now:** `Su aire fluye hacia la burbuja grande hasta que la pequeña se ha encogido a un casquete`
- **Proposed:** `El aire de la burbuja pequeña fluye hacia la grande hasta que la pequeña queda reducida a un casquete`
- **Reason:** "Su" follows "la de la grande", so it can point to the large bubble; "encogerse a" is a calque of "shrunk
  to".

### E32
- **Where:** `src/ch06_04.tex:207`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `el menisco es cóncavo, hueco hacia el aire`
- **Proposed:** `el menisco es cóncavo, con la concavidad hacia el aire`
- **Reason:** "hueco hacia el aire" is a literal "hollow toward the air"; the long description already says "cóncava hacia
  el aire".

### E33
- **Where:** `src/ch06_04_solutions.tex:68-69` (P6.25)
- **Class:** B language. **Severity:** suggestion
- **Now (two lines):**
  ```
  Multiplicada por
  $N_\mathrm{A}=\val{s64-NA}\times10^{23}\ \mathrm{mol^{-1}}$, esto da
  ```
- **Proposed:**
  ```
  Al multiplicarla por
  $N_\mathrm{A}=\val{s64-NA}\times10^{23}\ \mathrm{mol^{-1}}$, se obtienen
  ```
- **Reason:** The participle agrees with "cantidad" but the subject is "esto".

### E34
- **Where:** `strings/ch06_01.py:113` (s61-fc-alt, Figure 6.2)
- **Class:** A fidelity. **Severity:** suggestion
- **Now:** `'supera #0 atm, y a #1 atm el sólido pasa directo a gas.'`
- **Proposed:** `'supera #0 atm, así que a #1 atm el sólido pasa directamente a gas.'` (filled in: about 155 characters)
- **Reason:** English "so": the cause (triple point above 1 atm) is the figure's message; "y" drops it.

### E35
- **Where:** `src/ch06_03_practice.tex:53` (R6.8)
- **Class:** B language (§9). **Severity:** suggestion
- **Now:** `El patinador del recuadro de la idea errónea frecuente`
- **Proposed:** `El patinador del recuadro “Idea errónea frecuente”`
- **Reason:** The box is named by its feature name; lowercase "la idea errónea frecuente" reads as a description.

### E36
- **Where:** `src/ch06_03.tex:396`
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `el producto nunca pasa por el líquido`
- **Proposed:** `el producto nunca pasa por la fase líquida`
- **Reason:** "pasar por el líquido" reads as passing through a body of liquid.

### E37
- **Where:** `src/ch06_04_practice.tex:10` (P6.20)
- **Class:** C fluency. **Severity:** suggestion
- **Now:** `de un agua abierta a la atmósfera`
- **Proposed:** `de agua abierta a la atmósfera`
- **Reason:** "un agua" for a mass noun reads oddly.

### E38
- **Where:** `src/ch06_03.tex:104`
- **Class:** B language. **Severity:** suggestion
- **Now:** `se anulan ambas`
- **Proposed:** `se anulan las dos magnitudes`
- **Reason:** "ambas" for an entropy and a volume (mixed gender) reads wrong; "las dos magnitudes" avoids the agreement.

### E39
- **Where:** `src/ch06_04.tex:175-176`
- **Class:** C fluency (R35). **Severity:** suggestion
- **Now (two lines):**
  ```
  porque sus moléculas son atraídas por el vidrio al menos con la
  misma intensidad que entre sí
  ```
- **Proposed:**
  ```
  porque el vidrio atrae sus moléculas al menos con la
  misma intensidad con que se atraen entre sí
  ```
- **Reason:** *ser* passive with an elliptic comparison ("que entre sí" lacks its verb).

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 2 | 7 | 1 | 10 |
| B language or term | 0 | 6 | 4 | 10 |
| C fluency | 0 | 9 | 8 | 17 |
| D completeness | 0 | 1 | 1 | 2 |
| **All** | **2** | **23** | **14** | **39** |

About 235 reading units (≈150 text paragraphs, captions and boxes, 38 practice items, 38 solutions, 10 alt texts and
long descriptions); 25 of them carry an error or should-fix: about 11 percent.

## Verdict

The chapter reads as fluent, careful university Spanish; numbers, equations, signs, held-fixed conditions, the
term base and the register match the English throughout, and the alt texts and long descriptions follow R43d. The
meaning slips are local but cluster in 6.2: verbs that compare chemical potentials (*superar*, *ganar*, *favorecer*)
are used without saying which potential is higher, so in four places a reader can take the opposite direction (E1–E7).
After the should-fix list, a Spanish-speaking professor would find little that reads translated.

## For OS

1. **E25 (tool):** the figure-string module cannot place one shared label differently in two figures; Figure 6.4 needs
   a per-figure offset for "líquido".
2. **E26 (tool):** computed number words and superscript exponents in long descriptions are not placeholders (as the
   pilot's S25-4); the Spanish types them.
3. **Cross-chapter (not Chapter 6's to fix):** *cambio de fase*, the equivalent named once in 6.1, is used as a plain
   term before its naming in `src/ch03_01.tex:8, 65, 180, 261` and `src/ch04_04.tex:525` ("un cambio de fase añade").
   Either those become *transición de fase* or the once-naming moves to 3.1. Also `src/ch03_01.tex:104` table header
   "$T$ de ebullición/K" against the 6.1 naming of *temperatura de ebullición* (a header, probably fine).
4. **Term base, row "phase boundary" (open, native):** *curva de coexistencia* now titles Section 6.3 ("Curvas de
   coexistencia") and appears about 20 times. It is correct and clear; whether Spanish courses say *curva de
   equilibrio (entre fases)* more often is the native reviewer's question, and a change would touch a section title.

## Source wording? (R43c, English 2.2 candidates)

1. `book/src/ch06_04_practice.tex:12-13` (prc-ch06-srf-soap a): "By what factor does the excess pressure … exceed that
   inside an air bubble" asks for a ratio (solution: "The factor is 2"); the translator's item 1, agreed. Candidate:
   "What is the ratio of …".
2. `book/src/ch06_02.tex:198, 279, 287` ("the liquid overtakes it", "could overtake the ice", "the vapor overtakes
   ice") and `:218` ("the phase with the larger molar volume gains more"): in a chemical-potential argument the winner
   is the lower line, so "overtake" and "gain" leave the direction to the reader; the Spanish took the wrong reading in
   E2–E5. Candidate: "falls below", "rises more". Optional; the English reads correctly in context.
