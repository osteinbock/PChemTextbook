# Language and science flags: German Chapter 14 (Wellenfunktionen, Operatoren und Messung)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
claude-opus-5-5, high effort, 2026-11-22.

Read: `translations/de/agents/checker_lang_de.md`; `translations/de/spec/stil_de.md` (in full);
`translations/de/spec/termbase_de_book.md` (sections A, D, F, G, H, I; B, C, E skimmed for headings only, since they
cover other chapters); `translations/de/agents/translator_de.md` (in full, including the v1.1/v1.2 book-wide rules);
`translations/de/checks/os_items_full.md`; the pilot's `translations/de/checks/lang_flags.md` (format and defect
kinds); `translations/de/termwork/english_gloss_candidates.md` (Ch. 14 rows and the orchestrator's drop list);
CLAUDE.md rules 1–4. Compared paragraph by paragraph: `book/src/ch14_opener.tex`, `ch14_01.tex` … `ch14_04.tex` with
`_practice` and `_solutions` against the same names in `translations/de/src/`; the figure strings
`translations/de/strings/ch14_01.py` … `ch14_04.py` and their output in
`translations/de/build/compute/out/ch14_0N_de.tex`; the printed text of `translations/de/de_ch14.pdf` (pdftotext).
Translator's files judged: `checks/ch14/notes.md` (10 notes), `terms_new.md` (11 rows), `titles.md`,
`english_issues.md`.

## Mechanical results

- `python -I translations/de/tools/collisions_de.py translations/de/de_ch14.pdf`: 1 candidate, a false hit
  ("1,00 eV 0,0381 eV nm2" is the numerator and denominator of the displayed fraction for $k^2$ in Example 14.1).
  Reading every sentence with math found no further word-order collision; the `${}=…$` continuations match the English.
- Script count over all 13 file pairs: identical numbers of `\label`, `\ref`, `\eqref`, `\val`, `\begin{…}`, `\term`,
  `\step`, items, solutions and `\figimage`; labels, items and figures in the English order; the multiset of `\val`
  keys is identical in every file (the Brussels look-back reorders day and month, correctly).
- No decimal point in German text or math outside `\SI`, `\num`, `\val`; no "du"; no "Sie" in running text; no
  straight double quotes; „…" throughout. Box names follow §5 (Mathe, Kurzbeispiel, Häufiger Irrtum, Rückblick,
  Herleitung, Beispiel/Vorgehen/Lösung/Jetzt Sie/Ergebnis).
- Term base: Kreiswellenzahl (never Wellenzahl for $k$), Periodendauer, Hamilton-Operator with the one gloss
  (engl. *Hamiltonian*) the gloss list asks for in 14.1 ("normalized" was dropped from the list, correctly not
  glossed), Bornsche Wahrscheinlichkeitsinterpretation, Kopenhagener Deutung, Observable „(messbare Größe)" once,
  Unschärfe, Heisenbergsche Unschärferelation, Isofläche, Bra-Vektor/Ket-Vektor/Bra-Ket, tiefstes Niveau,
  Grundniveau, „anzutreffen", „über alle Grenzen", „-mal so groß", ⟨v⟩ for $v_\mathrm{mean}$ (D20). No Level, Plot,
  Fit, normalisiert, Potenzial, Foto-, Rate, Wendepunkt, „herausheben" or „überqueren".
- §3b: the "eigen" sentence of the 14.3 Math note is dropped; Schrödinger's title stands in German without the
  English gloss. No other German-word explanation in the chapter.
- Translator's note 9 is already resolved: the built long description prints „Abbildung 14.3" (point, not comma).
- Numbers: the German types no number the English does not type.

Line numbers refer to the German files in `translations/de/src/`. Where a **Now** text spans a line break, it is given
as a code block with the break exactly as in the file.

## Flags

### L1
- **Where:** ch14_01.tex:541 (misconception box)
- **Severity:** suggestion
- **Now:** `in einer gleichmäßigen Strömung`
- **Proposed:** `in einer stationären Strömung`
- **Reason:** "steady flow" is „stationäre Strömung" in German physics, and the word then echoes „stationär" of the box, which is the point of the analogy.

### L2
- **Where:** ch14_01_solutions.tex:133–134 (V14.2 a)
- **Severity:** should-fix
- **Now:**
```
heben sich die
Exponentialfunktionen weg
```
- **Proposed:**
```
fallen die
Exponentialfunktionen heraus
```
- **Reason:** „sich wegheben" is a blend of „sich aufheben" and „sich wegkürzen"; the locked phrase for "cancel" is „fällt heraus" / „kürzt sich weg" (term base G).

### L3
- **Where:** ch14_02.tex:98–99
- **Severity:** should-fix
- **Now:**
```
etwa die Summe zweier stationärer Zustände verschiedener Energie, die
derselbe Abschnitt behandelt,
```
- **Proposed:**
```
etwa die in demselben Abschnitt behandelte Summe zweier stationärer Zustände verschiedener Energie,
```
- **Reason:** The relative clause „die derselbe Abschnitt behandelt" attaches first to „Energie", not to „Summe".

### L4
- **Where:** ch14_02.tex:356
- **Severity:** suggestion
- **Now:** `Chemie sind Karten der`
- **Proposed:** `Chemie sind Darstellungen der`
- **Reason:** "maps of probability density" as „Karten" is a calque; the provisional book-wide choice for "map" (OS item 37) is to rephrase without „Karte". („Elektronendichtekarten" two lines later is the crystallographers' own term and stays.)

### L5
- **Where:** ch14_02_practice.tex:63 (V14.3)
- **Severity:** suggestion
- **Now:** `einer für jede Stelle, die $\int_{-\infty}^{\infty}\psi_1^*\psi_2\,\mathrm{d}x=0$ erfüllen.`
- **Proposed:** `einer für jede Stelle; die beiden Funktionen erfüllen $\int_{-\infty}^{\infty}\psi_1^*\psi_2\,\mathrm{d}x=0$.`
- **Reason:** The relative clause lands on „Stelle" and is only resolved by the plural verb; the reader stumbles.

### L6
- **Where:** ch14_02_solutions.tex:7 (Ü14.8)
- **Severity:** should-fix
- **Now:** `Dichte so viel Mal größer, wie ein Meter Nanometer enthält,`
- **Proposed:** `Dichte um den Faktor größer, der die Zahl der Nanometer in einem Meter angibt,`
- **Reason:** „… Mal größer" is the form the term base forbids ("times larger" = „-mal so groß"), and „so viel Mal …, wie ein Meter Nanometer enthält" is hard to parse.

### L7
- **Where:** ch14_04.tex:80
- **Severity:** should-fix
- **Now:** `Um zu sagen, wie weit die beiden von scharf entfernt sein müssen,`
- **Proposed:** `Um zu sagen, wie unscharf die beiden mindestens sein müssen,`
- **Reason:** „von scharf entfernt" is English word order ("how far from sharp"), not German.

### L8
- **Where:** ch14_04.tex:120
- **Severity:** should-fix
- **Now:** `Die Relation hat eine allgemeine Form für zwei beliebige Observablen, die wir ebenfalls ohne Beweis`
- **Proposed:** `Für zwei beliebige Observablen hat die Relation eine allgemeine Form, die wir ebenfalls ohne Beweis`
- **Reason:** The relative clause „die wir … angeben" attaches to „Observablen" (nearest), but what is stated without proof is the general form.

### L9
- **Where:** ch14_04.tex:176–177
- **Severity:** suggestion
- **Now:** `Impulsunschärfe gehen immer zusammen.`
- **Proposed:** `Impulsunschärfe gehen immer miteinander einher.`
- **Reason:** "come together" rendered as „gehen zusammen" is a calque; „gehen miteinander einher" is the German idiom.

### L10
- **Where:** ch14_04.tex:246
- **Severity:** should-fix
- **Now:** `eine schärfer definierte Geschwindigkeit hat als diese,`
- **Proposed:** `eine Geschwindigkeit hat, deren Unschärfe kleiner ist als dieser Wert,`
- **Reason:** „als diese" reads as "than this velocity"; the English compares with the spread just computed, and the German should say so.

### L11
- **Where:** ch14_04.tex:268 (misconception box, statement)
- **Severity:** should-fix
- **Now:** `spiegle ungeschickte Instrumente wider`
- **Proposed:** `spiegle unvollkommene Messgeräte wider`
- **Reason:** „ungeschickt" describes people, not instruments; "clumsy instruments" is „unvollkommene Messgeräte" in German.

### L12
- **Where:** ch14_04.tex:324
- **Severity:** suggestion
- **Now:** `$\mathrm{e}^{\mathrm{i}kx}$ und $\mathrm{e}^{-\mathrm{i}kx}$ gesetzt hat`
- **Proposed:** `$\mathrm{e}^{\mathrm{i}kx}$ und $\mathrm{e}^{-\mathrm{i}kx}$ versetzt hat`
- **Reason:** The German idiom is „in einen Zustand versetzen", not „setzen".

### L13
- **Where:** ch14_04_solutions.tex:60 (Ü14.27 c)
- **Severity:** should-fix
- **Now:** `wenn auch eine weit geringere als die einigen Elektronenvolt des Einschlusses in einem Atom.`
- **Proposed:** `wenn auch eine weit geringere als im Atom, wo der Einschluss einige Elektronenvolt kostet.`
- **Reason:** The German compares a „Rolle" with „Elektronenvolt", and „die einigen" is not idiomatic.

## Translator's notes, new terms and titles

**Notes (10):** all ten choices are sound. Note 1 (drop the "eigen" sentence entirely) follows §3b and reads better
than the permitted remnant. Note 2 is a new §3b case (OS list, item 2 below). Notes 3, 5, 6, 7, 8 and 10 are good
choices; note 8 (mixture → Überlagerung) also fixes the physics, and its English issue is real. Note 4 is a real
burden (OS list, item 1). Note 9 is already fixed in the build.

**New terms (11):** four rows are not new (time-independent/time-dependent Schrödinger equation, eigenvalue equation,
linear/position/momentum operator, angular wavenumber are term base rows already). The rest are correct and can be
entered: Geschwindigkeitsunschärfe, gaußförmige Wellenfunktion, Natriumdampf-Niederdrucklampe,
Flugzeit-Photoelektronenspektrometer, Überlappung, Kollaps (der Wellenfunktion), das Bra-Ket.

**Titles (§5a):** all are short noun phrases built from the content, and standard terms stand as titles („Die
Unschärferelation", „Stationäre Zustände", „Normierung", „Erwartungswerte", „Kommutatoren"). None copies a German
Atkins or Wedler heading beyond standard names. One title reads against its own text (OS list, item 3).

## Verdict

The translation carries the physics of Chapter 14 over without a wrong or weakened claim: signs, directions of
turning, conditions on acceptable wavefunctions, the measurement rules and the bound all mean what the English means,
and the term base is used as locked. The German reads as a German text; the eight should-fix flags are relative
clauses that attach to the wrong noun, two calques and two unidiomatic comparisons, and none is a word-order collision.
Ready after the flags are applied.

## For OS

1. **Born interpretation (translator's note 4):** the locked long form „Bornsche Wahrscheinlichkeitsinterpretation"
   stands six times in 14.2–14.3 and weighs on the sentences. Allow „Bornsche Deutung" after the first use (a term base
   row)? Checker's view: yes.
2. **§3b table:** add 14.3, Schrödinger's title „Quantisierung als Eigenwertproblem" (the English translates it; the
   German gives the original only), as the translator did.
3. **Example 14.4 title** „Geschwindigkeit eines Elektrons im Atom": the text after the example says it gives no
   speed of the electron but a spread. „Geschwindigkeitsunschärfe eines Elektrons im Atom" would match; the English
   keeps the twist with a question title, which §5a does not allow.
4. **Word value „zwei" in the §3a pattern** (14.2 misconception box): the rule gives „zwei Mal so groß"; Duden and most
   German texts write „doppelt so groß" for two. Allow „doppelt" for the value two (a string-table change)?

## English-source issues

The translator's two are correct: ch14_04.tex:305 "mixture" should be "superposition"; ch14_02.tex:267 and
ch14_03.tex:358 call the angular wavenumber $k$ "wavenumber", which in this book is $\tilde\nu$. No further issue found.
