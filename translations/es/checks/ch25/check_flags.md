# Check flags, Chapter 25 (Spanish full run)

- **Checker:** Spanish chapter checker (role `agents/checker_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort, a fresh agent, not the translator. Flags only; nothing else was edited.
- **Date and time:** 2026-11-24T23:21 ET (`pilot/now_et.sh`).
- **Rules read:** `spec/estilo_es.md` 0.4 (in full); `spec/termbase_es_book.md` 0.3 (in full; every "[once: yes]"
  equivalent of the whole term base also scanned by script against the chapter); `spec/strings_glossary_es.md`;
  `strings/README.md`; `checks/pilot_check.md`; `checks/review_pilot_gpt.md`;
  `translations/de/checks/os_comments_2026-11-23.md` P3-P5; CLAUDE.md hard rules 1-4; `agents/translator_es.md` 2.1
  (lessons and grep list); the orchestrator's rulings of the brief (equipartition theorem / equipartition of energy
  not flagged; rapidez; Δ masculine; gas names in words in alt texts and long descriptions; box names in quotes).
- **Files read:** English `book/src/ch25_opener.tex`, `ch25_0{1,2,3,4}{,_practice,_solutions}.tex` (English 2.1,
  commit 0130b9a0) and the figure texts of `book/compute/ch25/ch25_0{1,2,3,4}.py` (as quoted in the strings
  modules); Spanish `translations/es/src/ch25_*.tex` (13 files), `strings/ch25_0{1,2,3,4}.py`; the translator's
  `checks/ch25/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.
- **Build checked:** `es_tr25.pdf` (23:01 ET) and `build/html_es_tr25/` (23:05 ET), both newer than every source and
  strings file (latest 22:53 ET), so no rebuild. PDF read with `pdftotext -enc UTF-8 -layout`; HTML alt attributes,
  `<details>` long descriptions, data-table headers, the summary page and the solution links read from all Ch. 25
  pages of the job.

## Mechanical results

- Gate `es_tr25`: passed (veraPDF UA-2, axe 0 violations, reflow, numbers, 77 labels, 0 fallbacks, 0 English left).
- `english_left.py es_tr25.pdf build/html_es_tr25 --allow checks/english_allow.txt`: **0 hits, 0 allowed.**
- `collisions_es.py es_tr25.pdf`: 2 candidates, both false: "298 K: 0.701 % 0 0 1000 …" is a label of Figure 25.3
  followed by its axis ticks; "ecuación 22.11 y, como" has a word between the number and the next phrase.
- `numbers_es.py`: the 13 Chapter 25 files have 0 problems (`\val` 122, 24, 193, 160, 25, 176, 166, 33, 131, 124, 24,
  142, 0).
- Structure (own script, English against Spanish, every file): the `\label`, `\ref`, `\eqref`, `\val` and `\begin`
  sequences are identical and in the same order, and the `\item`, `\term`, `\index` and image counts match, except
  that `ch25_02_solutions.tex` has the same `\val` multiset in a different order (chl-ch25-par-flame (b): the formula
  "dR %/x = dT %" is written out in words; same numbers, no change of meaning).
- Equivalents named once: *ley de distribución de Boltzmann* (25.1), *temperatura vibracional* (25.2, the English
  "or vibrational temperature"), *longitud de onda térmica de De Broglie* (25.3), *energía promedio* (25.4). Each
  appears once, in parentheses at its `\term`; none occurs in `ch0*_*.tex`, `ch1*_*.tex`, `ch2[0-4]_*.tex` or their
  strings modules (search over the joined text). The translator's note 2 says 18.2 and 18.4 use *energía promedio*
  as a plain word: they do not (they use *promedio* alone). *Temperatura rotacional* is [once: no] and follows the
  English "often called". One equivalent is used as a plain word: *temperatura vibracional* in two solutions (E7,
  E8). No other "[once: yes]" form of the term base occurs in the chapter (*razón*, *rapidez*, *alrededores*,
  *temperatura absoluta*, *autovalor*, *niveles energéticos* and the rest: 0).
- Orchestrator and translator rules: *rapidez* 0; Δ masculine with one slip (E4); no gas formula in any alt text or
  long description (script over all 16 `-alt`/`-long` strings; alt texts 135-156 characters); box names: *el recuadro
  “Idea errónea frecuente”* and *el apartado “Ahora usted”* are quoted; *la nota de matemáticas* and *el ejemplo
  breve* are lowercase without quotes, as in every earlier chapter (house convention, not flagged); *ecuación de
  velocidad*, *dentro de un* (as "within x %"), *devuelve*, *por qué factor*, *por un factor*, *n veces más*: 0;
  *en equilibrio* only for "at equilibrium" / "equilibrium mixture". Register: *nosotros* in text and in Método,
  *usted* in every exercise and Ahora usted; no *tú*, *vos*, *vosotros*. Percent `\,\%` throughout; “…” quotation
  marks; "ec." only in parentheses; "mil millones" for billions.
- Pilot findings for 25.1 (`pilot_check.md` S25-1 to S25-13, `review_pilot_gpt.md` 8 items): all fixed and none
  recurs, except S25-4 (number words typed in the alt text and long description of Figure 25.2: *cinco*, *siete*,
  *cuatro*, which the English script computes with `WORDS[...]`). The pilot kept it because the strings tool has no
  word placeholder; it is still so (see "For OS" 3). Two 25.1-type patterns do recur elsewhere in the chapter:
  *contiene … veces la población* (E1, E3; the pilot's *contiene moléculas en proporción a*) and *solo* before the
  verb where it restricts a later phrase (E13, E23-E25; R43d, pilot S10-1).
- Generated text: Spanish throughout (opener, summary page, data-table headers, CSV headings, interface words). The
  HTML solution links carry the tooltip "Solución de P25.n", where the glossary has "Resolución de P10.4" (book-wide
  string, as Ch. 24 E26; "For OS" 4). `\en{National Bureau of Standards}` is tagged `lang="en"` in the HTML.
- Doubtful wording, searched: *flexión* / *modo de flexión* for the bend is the word of UNAM infrared course notes and
  of LibreTexts en español (with *estiramiento simétrico*): it stands. *No aplica* for "none" in a table cell: no
  Fundéu or DPD page found either way (weak evidence; flagged only as a suggestion, E15, E16).

## Flags

Line numbers refer to the Spanish file. In a Now or Proposed string, "\n" marks a line break in the source (in the
strings modules followed by the 8-space indentation shown). A script confirmed that each Now string occurs exactly
once in its file.

**E1.** Where: `src/ch25_01.tex:344` (Derivation 25.2). Class: B. Severity: should-fix.
Now: `estados de la misma energía contiene $g_i$ veces la población de uno de sus estados`
Proposed: `estados de la misma energía tiene una población $g_i$ veces la de uno de sus estados`
Reason: a level does not "contain a population"; the pilot's *contiene moléculas en proporción a* pattern (R43e).

**E2.** Where: `src/ch25_01.tex:135-136` (Example 25.1). Class: C. Severity: suggestion.
Now: `y con solo siete moléculas, en\nnúmeros enteros, las poblaciones no pueden seguir una curva suave.`
Proposed: `y con solo siete moléculas las poblaciones,\nque son números enteros, no pueden seguir una curva suave.`
Reason: the inserted *en números enteros* floats between the molecules and the populations; say which are integers.

**E3.** Where: `src/ch25_01_solutions.tex:113` (chl-ch25-bol-shift). Class: B. Severity: should-fix.
Now: `contiene $\mathrm{e}^{-\val{s251-c1-x}}=\val{s251-c1-e}$ veces la población del estado fundamental`
Proposed: `tiene una población $\mathrm{e}^{-\val{s251-c1-x}}=\val{s251-c1-e}$ veces la del estado fundamental`
Reason: as E1 (R43e).

**E4.** Where: `src/ch25_01_solutions.tex:87` (prc-ch25-bol-laser). Class: B. Severity: should-fix.
Now: `positiva, $\beta$ tendría que ser negativo`
Proposed: `positivo, $\beta$ tendría que ser negativo`
Reason: Δ symbols are masculine (orchestrator rule); "Como $\Delta\varepsilon$ es positiva".

**E5.** Where: `src/ch25_02_practice.tex:31-32` (prc-ch25-par-co2). Class: A. Severity: should-fix.
Now: `el valor deducido para\nese modo solo a partir de dos bandas Raman`
Proposed: `el valor deducido para\nese modo por sí solo a partir de dos bandas Raman`
Reason: English "the value deduced for it alone"; *solo a partir de* reads "only from two Raman bands".

**E6.** Where: `src/ch25_02_solutions.tex:86` (prc-ch25-par-co2). Class: B. Severity: suggestion.
Now: `el valor deducido para ese modo solo)`
Proposed: `el valor deducido para ese modo por sí solo)`
Reason: the same phrase as E5; *por sí solo* cannot be read as the adverb "only".

**E7.** Where: `src/ch25_02_solutions.tex:22` (prc-ch25-par-reactor). Class: B. Severity: should-fix.
Now: `\solution{prc-ch25-par-reactor}{La temperatura vibracional es`
Proposed: `\solution{prc-ch25-par-reactor}{La temperatura característica vibracional es`
Reason: *temperatura vibracional* is the [once: yes] equivalent named at the 25.2 `\term`; never again as a plain word.

**E8.** Where: `src/ch25_02_solutions.tex:49` (prc-ch25-par-oxygen). Class: B. Severity: should-fix.
Now: `\solution{prc-ch25-par-oxygen}{La temperatura vibracional es`
Proposed: `\solution{prc-ch25-par-oxygen}{La temperatura característica vibracional es`
Reason: as E7.

**E9.** Where: `src/ch25_02_solutions.tex:44-45` (prc-ch25-par-five). Class: C. Severity: should-fix.
Now: `el yodo ya sube lo bastante por su escalera como para que\nun modelo de cinco niveles ya se desvíe en un uno por ciento.`
Proposed: `el yodo sube ya lo bastante por su escalera como para que\nun modelo de cinco niveles se desvíe en un uno por ciento.`
Reason: *ya … ya* twice in one sentence; the English has "already" once.

**E10.** Where: `src/ch25_02_solutions.tex:121-122` (chl-ch25-par-flame). Class: B. Severity: suggestion.
Now: `y por debajo de la temperatura\nadiabática,`
Proposed: `y por debajo de la temperatura\nde llama adiabática,`
Reason: the challenge names the quantity *temperatura de llama adiabática*; *temperatura adiabática* alone is vaguer.

**E11.** Where: `strings/ch25_02.py` (s252-fig1-long, panel a). Class: B. Severity: should-fix.
Now: `pasa por #9 a #10 K y alcanza #11 a #12 K`
Proposed: `pasa por #9, a #10 K, y alcanza #11, a #12 K`
Reason: R43d alt-text row: read aloud, "pasa por 5 a 1830 K" and "alcanza 5.62 a 6000 K" sound like ranges (pilot S10-4).

**E12.** Where: `src/ch25_03.tex:14-15`. Class: C. Severity: should-fix.
Now: `explica buena parte de por qué la\nsección~\ref{sec-ch04-entropy} encontró el helio y el hidrógeno muy por debajo de la regla de Trouton,`
Proposed: `explica buena parte de por qué, en la\nsección~\ref{sec-ch04-entropy}, el helio y el hidrógeno quedaban muy por debajo de la regla de Trouton,`
Reason: an inanimate subject with the English verb ("Section 4.2 found helium …") is a calque (role lesson).

**E13.** Where: `src/ch25_03.tex:68-69`. Class: A. Severity: should-fix.
Now: `Un término solo baja a la\nmitad del primero cuando`
Proposed: `Un término baja a la\nmitad del primero solo cuando`
Reason: "falls to half only when"; *solo baja a la mitad* reads "falls only to half" (R43d, *solo* next to what it restricts).

**E14.** Where: `src/ch25_03.tex:18-20`. Class: C. Severity: suggestion.
Now: `Ambos recuentos son sumas sobre niveles de energía que, para una molécula que se mueve a través de un\nlitro o que gira a temperatura ambiente, están tan próximos entre sí que las sumas se convierten en\nintegrales.`
Proposed: `Ambos recuentos son sumas sobre niveles de energía. Para una molécula que se mueve a través de un\nlitro, o que gira sobre sí misma a temperatura ambiente, esos niveles están tan próximos entre sí que las sumas se convierten en\nintegrales.`
Reason: three stacked *que* in one clause; two sentences read as Spanish, and *gira sobre sí misma* keeps "end over end".

**E15.** Where: `src/ch25_03.tex:309` (Table 25.2, NH3). Class: B. Severity: suggestion.
Now: `& no aplica & \val{s253-tab-nh3-sig}`
Proposed: `& ninguna & \val{s253-tab-nh3-sig}`
Reason: the English cell says "none" (no single Θ_R); *no aplica* is a calque of "does not apply" (R38 b; weak evidence).

**E16.** Where: `src/ch25_03.tex:310` (Table 25.2, CH4). Class: B. Severity: suggestion.
Now: `& no aplica & \val{s253-tab-ch4-sig}`
Proposed: `& ninguna & \val{s253-tab-ch4-sig}`
Reason: as E15.

**E17.** Where: `src/ch25_03.tex:386-387`. Class: C. Severity: should-fix.
Now: `como dice la\napertura del capítulo del nitrógeno del aire.`
Proposed: `como dice del\nnitrógeno del aire la apertura del capítulo.`
Reason: the *de* chain reads "the opener of the chapter of the nitrogen of the air"; 25.2 already writes *afirmaba del aire la apertura del capítulo*.

**E18.** Where: `src/ch25_03_solutions.tex:79-80` (prc-ch25-trr-ortho). Class: C. Severity: should-fix.
Now: `y el calor de esa parte lo retira el\nrefrigerador de esta etapa en lugar de hacer hervir líquido almacenado;`
Proposed: `y el calor de esa parte lo retira el\nrefrigerador de esta etapa, no la evaporación de líquido almacenado;`
Reason: the subject of *hacer hervir* is the refrigerator; the English contrasts two ways of removing the heat.

**E19.** Where: `src/ch25_03_solutions.tex:68-69` (prc-ch25-trr-water). Class: B. Severity: suggestion.
Now: `aunque gire\nalrededor de tres ejes.`
Proposed: `aunque gira\nalrededor de tres ejes.`
Reason: a stated fact ("even though it turns about three axes"); the subjunctive makes it hypothetical.

**E20.** Where: `src/ch25_03_solutions.tex:67` (prc-ch25-trr-water). Class: C. Severity: suggestion.
Now: `algo menor que el de \val{s253-ex-qr} del $\mathrm{N_2}$`
Proposed: `algo menor que el valor del $\mathrm{N_2}$, \val{s253-ex-qr}`
Reason: *el de 51.x del N₂* (two *de* around the number) reads stiffly.

**E21.** Where: `strings/ch25_03.py` (s253-f2-alt). Class: B. Severity: should-fix.
Now: `"Porcentaje de parahidrógeno en el equilibrio frente a T: supera #0 por debajo de #1 K y está "\n        "a #2 punto del límite, #3, por encima de #4 K."`
Proposed: `"Porcentaje de parahidrógeno en el equilibrio frente a T: más del #0 % por debajo de #1 K y a "\n        "#2 punto del límite del #3 % por encima de #4 K."`
Reason: read aloud, "supera 99 por debajo de 25 K" has no unit and sounds like "99 below 25 K"; the limit "25" also lacks percent (R43d; about 140 characters).

**E22.** Where: `strings/ch25_04.py` (s254-fig1-alt). Class: B. Severity: suggestion.
Now: `"cerca de #2 K y la vibración, solo #3 R a #4 K."`
Proposed: `"cerca de #2 K y la vibración, solo #3 R, a #4 K."`
Reason: R43d alt-text row (value, comma, its temperature); the long description of the same figure already does so.

**E23.** Where: `src/ch25_04.tex:14-15`. Class: A. Severity: should-fix.
Now: `El primer\ncálculo de Hund solo concordaba con ellas a costa de dar`
Proposed: `Un cálculo\ntemprano de Hund concordaba con ellas solo a costa de dar`
Reason: English "Hund's early calculation" (not his first of several); and "matched them only by giving", *solo* next to *a costa de*.

**E24.** Where: `src/ch25_04.tex:159`. Class: A. Severity: should-fix.
Now: `Una vibración solo alcanza el límite cuando su escalón`
Proposed: `Una vibración alcanza el límite solo cuando su escalón`
Reason: "reaches the limit only when"; R43d, as E13.

**E25.** Where: `src/ch25_04.tex:360-361`. Class: A. Severity: should-fix.
Now: `Ambas solo alcanzan sus valores clásicos, $R$ por\nvibración, cuando`
Proposed: `Ambas alcanzan sus valores clásicos, $R$ por\nvibración, solo cuando`
Reason: "reach their classical values only when $T$ exceeds"; as E13.

**E26.** Where: `src/ch25_04.tex:245-246`. Class: C. Severity: should-fix.
Now: `Una escalera vibracional real\nse estrecha hacia arriba (sección~\ref{sec-ch22-vibration}), así que`
Proposed: `En una escalera vibracional real,\nlos escalones se acortan hacia arriba (sección~\ref{sec-ch22-vibration}), así que`
Reason: a ladder that *se estrecha* gets narrower, not its rungs closer (R43g); 25.2 writes *los escalones se acortan*.

**E27.** Where: `src/ch25_04.tex:273-274` (misconception box). Class: B. Severity: suggestion.
Now: `décima de $R$ a \SI{\val{s254-mc-T10}}{\kelvin} hasta nueve décimas a \SI{\val{s254-mc-T90}}{\kelvin},`
Proposed: `décima de $R$, a \SI{\val{s254-mc-T10}}{\kelvin}, hasta nueve décimas, a \SI{\val{s254-mc-T90}}{\kelvin},`
Reason: R43d holds in prose (role lesson): "de R a 1100 K" can be heard as a range.

**E28.** Where: `src/ch25_04.tex:283-285`. Class: C. Severity: should-fix.
Now: `La parte vibracional completa el análisis de la sección~\ref{sec-ch02-heatcap}, que encontró que las\nvibraciones “absorben más energía por kelvin a medida que sube la temperatura” y mostró la lenta subida\nde la capacidad calorífica del nitrógeno en la figura~\ref{fig-ch02-cap-gases}.`
Proposed: `La parte vibracional completa el análisis de la sección~\ref{sec-ch02-heatcap}, donde vimos que las\nvibraciones “absorben más energía por kelvin a medida que sube la temperatura” y donde la\nfigura~\ref{fig-ch02-cap-gases} mostró la lenta subida de la capacidad calorífica del nitrógeno.`
Reason: inanimate subject with "found" and *que encontró que* (as E12); the quotation matches 2.3 and stays.

**E29.** Where: `src/ch25_04.tex:506`. Class: C. Severity: should-fix.
Now: `dan una capacidad calorífica que mide un calorímetro:`
Proposed: `dan una capacidad calorífica que puede medirse con un calorímetro:`
Reason: *que mide un calorímetro* also reads "that measures a calorimeter" (pronoun rule: a *que* with two readings).

## Counts

| Class | error | should-fix | suggestion | total |
| --- | --- | --- | --- | --- |
| A fidelity | 0 | 5 | 0 | 5 |
| B language or term | 0 | 7 | 7 | 14 |
| C fluency | 0 | 7 | 3 | 10 |
| D completeness | 0 | 0 | 0 | 0 |
| **All** | **0** | **19** | **10** | **29** |

About 233 paragraph units (text paragraphs, captions, practice items, solutions); 19 of them (8 %) have a should-fix.

## Verdict

The chapter reads as fluent, correct university Spanish; a Spanish-speaking professor would stumble at the
sentences above, mostly English sentence frames (inanimate subjects with "found", *solo* before the verb, stacked
*que*), not at terms. Its meaning is the English one: no number, sign, condition, held-fixed quantity or distinction
(state/level, population/ratio, equilibrium/frozen mixture) changed; the five A flags are scope or wording slips
(*solo*, "early" as *primer*) that would be read with a slightly different claim.

## For OS (at most 5)

1. Equipartition: row 13.02 names *teorema de equipartición* once and row 25.04 makes it the preferred form for
   "equipartition theorem". The orchestrator ruled that both forms are fine; the translator wrote *la equipartición
   de la energía* and *La equipartición no se aplica aquí* for "The theorem does not apply here". Not flagged; the
   term-base owner may retire the duplicate.
2. The *solo* + verb pattern: I flagged only the four "only when / only by" cases where a second reading exists
   (E13, E23-E25). Idiomatic *solo depende de*, *solo cambia a través de* were left. Please confirm that line.
3. S25-4 (pilot, kept): the Figure 25.2 alt text and long description still type *cinco*, *siete*, *cuatro*, which
   the English computes. It needs a word placeholder in `compute/run_es.py`, not a translator fix.
4. HTML tooltips "Solución de P25.n" (book-wide; glossary §6 has "Resolución de P10.4"). Same as Ch. 24 E26; one fix
   in the HTML string layer.
5. *No aplica* (E15, E16): no normative source found either way; native reviewer to confirm *ninguna* or a dash.

## Source wording? (R43c; English 2.1 candidates)

- `book/src/ch25_04.tex:398-399`: "In between lies a peak, the Schottky heat capacity, also called the two-level heat
  capacity." The apposition names the peak itself the heat capacity; the peak is usually the Schottky anomaly
  (term base 25.04, context column). Candidate: "In between lies a peak, the Schottky anomaly; the contribution itself is the Schottky, or
  two-level, heat capacity."
- `book/src/ch25_03.tex:115`: "make $\Lambda$ shorter, in proportion to $(mT)^{-1/2}$" says the shortening, not
  $\Lambda$, is proportional. Candidate: "make $\Lambda$ shorter, since $\Lambda$ is proportional to $(mT)^{-1/2}$".
- The translator's `english_issues.md` items (25.1 lines 9, 16/279, 127, 346-348, 421) stand; the Spanish states the
  meaning in each, as R43c asks.
