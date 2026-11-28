# Language and science flags: German Chapter 26 (Thermodynamik aus Moleküleigenschaften)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` (v1).

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (sections A–C, E–I;
section D searched for the terms this chapter uses), `translations/de/agents/translator_de.md` (with the book-wide
rules v1.1, v1.2), `translations/de/checks/os_items_full.md`, the pilot's `translations/de/checks/lang_flags.md`,
CLAUDE.md rules 1–4. Compared paragraph by paragraph `book/src/ch26_opener.tex`, `ch26_01.tex` … `ch26_03.tex` with
`_practice` and `_solutions` against the German files of the same names in `translations/de/src/`; read
`translations/de/strings/ch26_01.py` … `ch26_03.py`, the translator's notes, new terms, titles and English issues in
`checks/ch26/`, and the printed text of `translations/de/de_ch26_tr.pdf` (pdftotext).

## Mechanical results

- `python -I translations/de/tools/collisions_de.py translations/de/de_ch26_tr.pdf`: 0 candidates. This result
  proves little, because pdftotext gets no usable text from the math glyphs of this PDF (they come out as
  replacement characters), so the net cannot see formulas. I read every sentence with math in the LaTeX source
  instead. I found no formula–formula, formula–number or equation-number–formula collision. The translator puts a
  word between them throughout („ist gleich", „beträgt", „den Wert", „ergibt sich … zu", „die Beziehung").
- Script count over all ten files: the same multisets of `\label`, `\ref`, `\eqref`, `\val`, `\begin{…}`, `\term`,
  `\step`, `\figimage`, practice items, challenges and solutions as the English. The `\val` order differs only in
  `ch26_03.tex` and `ch26_03_solutions.tex`, where German word order moves a key (correct). No „du"; „wir" in the
  text, „Sie" in the items and „Jetzt Sie". No English left, quotation marks „…", no em dashes, and no decimal point
  outside `\val`/`\SI`. Typed decimals are written as `2{,}5` and `1{,}5`.
- Number lists use semicolons (OS item 7) in the text, the captions, the items, the solutions and the long descriptions.
- Term base: used as locked throughout. This covers kanonisches Ensemble („auch Gesamtheit" once), kanonische
  Zustandssumme, Wärmebad, freie Energie / freie Enthalpie (also „die freie Energie und die freie Enthalpie" for
  "the free energies"), molare freie Standardenthalpie, molare Standardzustandssumme, Nullpunktsentropie, idealer
  Kristall, Symmetriezahl, Valenz- and Deformationsschwingung, Potentialtiefe, Stoffmengenanteil, ausgeschlossenes
  Volumen (OS item 2), „fällt heraus"/„kürzt sich weg" for cancel (OS item 30), „Logarithmieren", „Anwenden der
  Exponentialfunktion", „Van-’t-Hoff-Gleichung", Kohlenstoffmonoxid/-dioxid and „Gasflasche" (OS item 1). „Kolben"
  for flask is fine here (no piston in the chapter).

Line numbers refer to `translations/de/src/` unless another file is named. Every **Now** is an exact, unique
substring of the named file (checked by script). Flags with parts (a), (b) are two replacements in the same file.

## Flags

### L1
- **Where:** ch26_01.tex:277
- **Severity:** should-fix
- **Now:** `Oszillators, und deren Steigung gegen die Temperatur`
- **Proposed:** `Oszillators, und die Steigung dieses Ausdrucks gegen die Temperatur`
- **Reason:** „deren" attaches to „der mittleren Energie eines Oszillators", but Einstein's heat capacity of the crystal is the slope of the 3N-fold energy, as in the English "its slope".

### L2
- **Where:** ch26_03.tex:115 (translator's note 4, terms_new.md)
- **Severity:** should-fix
- **Now:** `$-T$, als Funktion der freien Enthalpie`
- **Proposed:** `$-T$, als freie Enthalpiefunktion`
- **Reason:** „Tabellen führen die linke Seite … als Funktion der freien Enthalpie" is read first as "tabulate it as a function of G" (like „als Funktion der Temperatur"). The compound names the quantity. It follows the pattern of the term base („molare freie Standardenthalpie"), and the later „die Funktion", „ihre Funktion" stay correct. The term choice goes to OS (item 1 below).

### L3
- **Where:** ch26_02.tex:399–400
- **Severity:** should-fix
- **Now:** (a) `Paulings Abzählung der Anordnungen der Wasserstoffatome, die die Eisregeln` (b) `erlauben, ergibt $R\ln\frac{3}{2}`
- **Proposed:** (a) `Paulings Abzählung der nach den Eisregeln erlaubten Anordnungen der Wasserstoffatome` (b) `ergibt $R\ln\frac{3}{2}`
- **Reason:** The relative clause „die die Eisregeln erlauben" can attach to „Wasserstoffatome" or „Anordnungen", and „die" can be subject or object ("which allow the ice rules"). The participle phrase has one reading only.

### L4
- **Where:** strings/ch26_01.py:48 (s261-fig1-alt)
- **Severity:** should-fix
- **Now:** `Das Maximum am Mittelwert wird vom breiten Buckel bei #0 Atomen zur Spitze bei #1.`
- **Proposed:** `Das Maximum am Mittelwert verengt sich vom breiten Buckel bei #0 Atomen zur Spitze bei #1.`
- **Reason:** „wird vom … zur …" has no predicate and does not say that the peak narrows. The English says "narrows from … to …", and the alt text is all a screen-reader user gets of the figure.

### L5
- **Where:** ch26_01_solutions.tex:109 (V26 virial, part b)
- **Severity:** should-fix
- **Now:** `Dieser Viskositätssatz liefert`
- **Proposed:** `Dieser an die Viskosität angepasste Parametersatz liefert`
- **Reason:** „Satz" alone reads as a theorem or law („Viskositätssatz"). The text says „Parametersatz", and the solution should say it too.

## Suggestions

### L6
- **Where:** ch26_01.tex:233 (Example 26.1, end)
- **Severity:** suggestion
- **Now:** `Die Probe ist scharf, weil sie`
- **Proposed:** `Die Energie der Probe ist scharf, weil die Probe`
- **Reason:** A sample is not „scharf" in German. The section is about the energy being sharp („scharfer Wert", term base G).

### L7
- **Where:** ch26_02.tex:426
- **Severity:** suggestion
- **Now:** `Als Abzählung von Zuständen gelesen, erreicht`
- **Proposed:** `Zählt man Zustände, so erreicht`
- **Reason:** The participle phrase dangles: its implied subject is the result, but the main clause's subject is „jedes Molekül".

### L8
- **Where:** ch26_02.tex:170–171 (Example 26.2, Vorgehen)
- **Severity:** suggestion
- **Now:** (a) `Weil der Vergleich bei der sechsten Stelle liegt, führen wir sechs oder sieben Stellen durch die` (b) `Rechnung, mehr als die vier`
- **Proposed:** (a) `Weil es beim Vergleich auf die sechste Stelle ankommt, rechnen wir durchgehend mit sechs oder sieben Stellen,` (b) `mehr als die vier`
- **Reason:** „Stellen durch die Rechnung führen" is a calque of "carry figures through the chain". „Der Vergleich liegt bei der sechsten Stelle" is also not idiomatic.

### L9
- **Where:** ch26_02.tex:452 (Rückblick)
- **Severity:** suggestion
- **Now:** `besuchten ihn Einstein und Paul Ehrenfest und wurden an der`
- **Proposed:** `wollten Einstein und Paul Ehrenfest ihn besuchen und wurden an der`
- **Reason:** „besuchten ihn … und wurden an der Haustür abgewiesen" contradicts itself, because they never got in. The English has "calling on him".

### L10
- **Where:** ch26_03.tex:407–408
- **Severity:** suggestion
- **Now:** (a) `in guter Übereinstimmung mit den \val{s263-x-KTm}, die sich für diese` (b) `Temperatur berechnen.`
- **Proposed:** (a) `in guter Übereinstimmung mit dem für diese` (b) `Temperatur berechneten Wert \val{s263-x-KTm}.`
- **Reason:** A dimensionless K in the plural („mit den 3,27") and the reflexive „die sich … berechnen" are both stiff. The fix moves the same `\val` key and changes nothing else.

### L11
- **Where:** ch26_03.tex:464 (Häufiger Irrtum)
- **Severity:** suggestion
- **Now:** `drücken die Waage dann unter 4`
- **Proposed:** `drücken den Wert dann unter 4`
- **Reason:** A balance is not pushed "below 4". The English "tilt the balance below 4" is already loose, and in German the image breaks.

### L12
- **Where:** ch26_03.tex:8–9 (opening sentence)
- **Severity:** suggestion
- **Now:** (a) `Ioddampf, in einem Quarzkolben eingeschlossen und auf \SI{\val{s263-en-T}}{\kelvin} erhitzt, bei` (b) `einem Druck von \SI{\val{s263-p0}}{\bar}, ist zu einem Gemisch`
- **Proposed:** (a) `Ioddampf, der in einem Quarzkolben eingeschlossen und bei einem Druck von \SI{\val{s263-p0}}{\bar} auf \SI{\val{s263-en-T}}{\kelvin} erhitzt wurde,` (b) `ist zu einem Gemisch`
- **Reason:** The loose phrase „…, bei einem Druck von 1 bar, ist …" hangs between the participle phrase and the verb, which leaves a long Satzklammer that the German reader has to sort out.

### L13
- **Where:** ch26_02_practice.tex:38 (Ü on CO, part a)
- **Severity:** suggestion
- **Now:** `jedes Molekül unabhängig von den anderen eine von gleich vielen, gleich wahrscheinlichen Anordnungen`
- **Proposed:** `jedes Molekül unabhängig von den anderen eine von gleich wahrscheinlichen Anordnungen, deren Zahl für alle Moleküle dieselbe ist,`
- **Reason:** „eine von gleich vielen" is hard to parse. The English "one of the same number of … arrangements" means that every molecule has the same number of choices.

### L14
- **Where:** ch26_02.tex:371
- **Severity:** suggestion
- **Now:** `bauten Clayton und Giauque sie aus ihren Wärmekapazitäten von festem und`
- **Proposed:** `bauten Clayton und Giauque sie aus den von ihnen gemessenen Wärmekapazitäten von festem und`
- **Reason:** „ihren Wärmekapazitäten" makes the heat capacities belong to Clayton and Giauque. The English "their heat capacities" means the ones they measured.

### L15
- **Where:** ch26_opener.tex:13 (Voraussetzungen)
- **Severity:** suggestion
- **Now:** `ihre Verschiebung mit der`
- **Proposed:** `ihre Änderung mit der`
- **Reason:** An equilibrium shifts, but its constant changes. „Verschiebung der Gleichgewichtskonstante" mixes the two.

## Translator's notes, new terms and titles

- **Notes (10):** I agree with 1–3 and 5–10. „Quadratisch gemittelte Schwankung" follows the locked rms-speed row and
  reads naturally, and „relative Schwankung" and „Streuung" are right. „Probe", „Wärmebad" and „Kopien" are right
  too. „Zählfaktor" and „Abzählung" are used consistently, including the label „Abzählung R ln 2". „Die freie Energie
  und die freie Enthalpie" for "the free energies" is correct (term base, OS 2). „Störstellen", „dissoziierter
  Anteil" (consistent with Ch. 8), „Promille", „Wasserbecken in Höhlen" and the Dutch quotation with its German
  gloss are all fine. I disagree with note 4: see L2.
- **New terms (10):** All are acceptable except „Funktion der freien Enthalpie" (L2, OS item 1).
  „Gleichgewichtsrotationskonstante" is long but transparent and follows „Gleichgewichtsbindungslänge". „Magnetisches
  Sektorfeld-Massenspektrometer" is redundant in German („Sektorfeld" already means the magnetic sector) but harmless.
- **Titles (25):** All are good short noun phrases (§5a). „Schwankungen der Energie" drops the English point "why
  the energy is sharp", but it is the standard heading, and the example title „Die Energieschwankung eines Mols Argon"
  carries the message. „Statistische und kalorimetrische Entropie" and „Isotopenaustausch" are better than literal
  renderings. No change proposed.

## Verdict

The German is accurate and reads like a German lecturer's text. Physics, signs, limits and conditions are carried
over exactly; the term base, the register and the number formats hold everywhere; and I found no word-order collision
anywhere, which is rare in this book. Five should-fix items remain: a relative pronoun with the wrong antecedent (L1),
a term that reads as "a function of G" (L2), an ambiguous relative clause (L3), a predicate-less alt text (L4) and
„Viskositätssatz" (L5). The ten suggestions are polish.

## For OS

1. **"Gibbs-energy function" −[G°(T) − H°(0)]/T** (JANAF): „freie Enthalpiefunktion" (proposed, L2) or the
   translator's „Funktion der freien Enthalpie". A web search found no German table using either form (weak
   evidence). The backmatter uses the translator's form too: `translations/de/backmatter/strings_data.py` lines 259
   and 464. Whatever OS decides should be applied there as well.

## English-source issues

1. ch26_01.tex:282 (Derivation 26.1): "particles of half-odd spin" should be "half-integer spin" (the German already
   says „halbzahligem Spin"). This is minor wording, not wrong physics.
2. The translator's item (2×2/1 next to 2×2/1², 26.3) is an inconsistency of notation only, and I agree that it does
   not need a change.
