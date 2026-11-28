# Language and science flags: German Chapter 27 (Theorie des Übergangszustands)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` (v1).

Read: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (header, sections A, D/E rows for
kinetics, TST and statistical thermodynamics, section I), `translations/de/agents/translator_de.md` (with the book-wide
rules v1.1, v1.2), `translations/de/checks/os_items_full.md`, the pilot's `translations/de/checks/lang_flags.md` (format
and defect kinds), CLAUDE.md rules 1–4. Compared paragraph by paragraph `book/src/ch27_opener.tex`, `ch27_01.tex`,
`ch27_02.tex` with `_practice` and `_solutions` against the German files of the same names in `translations/de/src/`;
read `translations/de/strings/ch27_01.py`, `ch27_02.py`, the translator's `notes.md`, `terms_new.md`, `titles.md`,
`english_issues.md`, the German Chapter 11 (`src/ch11_01.tex`, `ch11_02.tex`) for the term „Übergangszustand", and the
printed text of `translations/de/de_ch27.pdf` (pdftotext). One free source checked: German Wikipedia, „Theorie des
Übergangszustandes".

## Mechanical results

- `python -I translations/de/tools/collisions_de.py translations/de/de_ch27.pdf`: 0 candidates. Reading every sentence
  with math I found no formula–formula, formula–number or equation-number–formula collision; the translator writes
  „den Wert … hat", „beträgt", „ist gleich", „ergibt … den Wert" throughout.
- Script count over all seven files: identical sequences of `\label`, `\ref`/`\eqref`, `\begin{…}`,
  `\practiceitem`/`\challengeitem`/`\solution` keys, and identical multisets of `\val` keys, `\term` and `\step` as the
  English. No decimal point in German text or math outside `\val`, `\SI`, `\num`; no leftover English words; no „du".
- Register „wir"/„Sie" as required; „…" quotes; box names per §5 (Kernaussage, Herleitung, Beispiel with Vorgehen /
  Lösung / Jetzt Sie, Kurzbeispiel, Mathe-Hinweis, Häufiger Irrtum, Rückblick); „Man meint leicht" opens the
  misconception box as in other chapters.
- §4a subscripts: q‡_voll, q_V,neu, q_R,verl, A_Stoß (macro from Ch. 11) as the table requires; Θ_R, Θ_V, v_rel,
  E_min, k_cat kept. §3b: „(engl. *transition-state theory*, TST)" at the `\term` in 27.1 (term base: once, 27.01);
  „Übergangsbereich (engl. *falloff*)" in 27.2 is correct, because term base section I names *falloff* for Chapters 10
  and 27 (translator's note 7 needs no change).
- Term base used as locked except „activated complex" (see L1 and OS item 1): freie Aktivierungsenthalpie,
  Aktivierungsenthalpie/-entropie, Transmissionskoeffizient, kinetischer / primärer / sekundärer Isotopeneffekt,
  Tunneleffekt, Nullpunktsenergie, Zustandssumme, Symmetriezahl, sterischer Faktor, Stoßtheorie, Potentialfläche,
  Reaktionskoordinate, Hochdruckgrenzfall/-grenzwert, energiereiche Moleküle, empfohlen (evaluated), Wechselzahl.
- Figure strings: German labels, CSV headings, alt texts (131 and 149 characters) and long descriptions read correctly;
  every number placeholder used once; decimal comma throughout.

**On the translator's notes.** (1) „aktivierter Komplex": the English Chapter 27 never says "transition state" except
in "transition-state theory"; it says "activated complex", then "complex", and counts complexes as molecules (number
density, „jeder Komplex verlässt die Strecke"). The German Chapter 11 follows the term base and writes
„Übergangszustand" throughout, with „(aktivierter Komplex, eine ältere Bezeichnung)" once. Chapter 27 therefore
switches terms without saying so; German Wikipedia uses both words as synonyms, does not call „aktivierter Komplex"
old, and writes „Der Übergangszustand steht mit den Edukten in einem Gleichgewicht" in the singular. The switch reads
well in Chapter 27, but it breaks the locked term and needs one bridge to Chapter 11 (L1; decision in OS item 1).
(2) „Häufigkeit … pro Zeiteinheit" for the rate per complex: correct and clear. (3) „Rückkreuzen": acceptable; the
English does not define it as a term. (5) „freie Standardaktivierungsenthalpie": correct analogy. (6) „Nullpunktsgrenze",
„Nullpunktsbild": readable in context, where „Grenze" is introduced before. (8) „Gesucht ist …": the book's usual
example form. (9) Fachinformation, Huntington-Krankheit, in den USA zugelassen: correct. (10) see OS item 2.
**New terms (23):** all acceptable; „Probelage" (VTST trial position) is a coinage but transparent in its sentence.
**Titles:** all short noun phrases or the plain standard name, none literal or borrowed; „Der größte mögliche
C-H-Isotopeneffekt" and „Der sterische Faktor von Hydroxylradikal und Methan" turn the two question titles well.

Line numbers refer to `translations/de/src/` unless another file is named. Every **Now** is an exact, unique substring
of the named file (checked by script).

## Flags

### L1
- **Where:** ch27_01.tex:21 (first use of the term in the running text, at the `\term` of the theory)
- **Severity:** should-fix
- **Now:** `TST) behandelt den aktivierten Komplex`
- **Proposed:** `TST) behandelt den aktivierten Komplex (den Übergangszustand)`
- **Reason:** Chapter 11 taught „Übergangszustand" and called „aktivierter Komplex" an older name; without this bridge the reader meets a different term for the same thing (if OS item 1 goes the other way, this flag is replaced by the term change).

### L2
- **Where:** ch27_02.tex:386–387 (lipoxygenase paragraph)
- **Severity:** should-fix
- **Now:** (a) `der so weit über der Grenze` (b) `liegt, wie in jenem Abschnitt als Zeichen dafür`
- **Proposed:** (a) `der derart weit über der Grenze` (b) `liegt, wie schon in jenem Abschnitt als Zeichen dafür`
- **Reason:** „so weit über der Grenze liegt, wie in jenem Abschnitt" reads as a comparison („as far above the limit as in that section"); the English says the effect is read as a tunneling sign, as in Section 15.2.

### L3
- **Where:** ch27_01_solutions.tex:18 (Ü27.2)
- **Severity:** should-fix
- **Now:** `Jede Reaktion, langsam oder schnell, teilt`
- **Proposed:** `Jede Reaktion, langsam oder schnell, enthält`
- **Reason:** "shares this factor" as „teilt diesen Faktor" reads as „divides this factor" in a calculation.

### L4
- **Where:** ch27_02.tex:96 and 97
- **Severity:** suggestion
- **Now:** (a) `fällt um das Verhältnis der beiden Standardkonzentrationen` (b) `wächst um dasselbe Verhältnis`
- **Proposed:** (a) `fällt im Verhältnis der beiden Standardkonzentrationen` (b) `wächst im selben Verhältnis`
- **Reason:** „um das Verhältnis fallen" suggests subtracting the ratio; „im Verhältnis" is the German for a change by a factor (the solutions use „um den Faktor").

### L5
- **Where:** ch27_01_practice.tex:67 (V27.2)
- **Severity:** suggestion
- **Now:** `\val{s271-Pc-fh2}, um ihr Verhältnis.}`
- **Proposed:** `\val{s271-Pc-fh2}, mit ihrem Verhältnis.}`
- **Reason:** „um ihr Verhältnis korrigieren" suggests an additive correction; the solution multiplies by the ratio.

### L6
- **Where:** ch27_02.tex:156
- **Severity:** suggestion
- **Now:** `und $A$ hier bei der Temperatur der Messungen genommen.`
- **Proposed:** `und $A$ hier auf die Temperatur der Messungen bezogen.`
- **Reason:** „genommen" is a calque of "taken at".

### L7
- **Where:** ch27_02.tex:82
- **Severity:** suggestion
- **Now:** `Entropien aus Zustandssummen in Abschnitt~\ref{sec-ch26-entropy} machen es genau.`
- **Proposed:** `Entropien aus Zustandssummen in Abschnitt~\ref{sec-ch26-entropy} machen diese Aussage genau.`
- **Reason:** „machen es genau" leaves „es" without a clear antecedent (S = k ln W or the ratio).

### L8
- **Where:** ch27_01.tex:14
- **Severity:** suggestion
- **Now:** `die die Reaktanten beim Zusammentreten aufgeben`
- **Proposed:** `die die Reaktanten bei ihrer Vereinigung aufgeben`
- **Reason:** „zusammentreten" is said of committees, not molecules; the chapter itself says „sich vereinigen" (27.2).

## Verdict

The translation is accurate: every statement, sign, limit and number carries over, the mechanics match the English
exactly, and the collision check is clean. The German reads as a chemist writes it; the only real defects are one
misreadable comparison (L2), one „teilt" that reads as division (L3), and the unannounced switch from Chapter 11's
„Übergangszustand" to „aktivierter Komplex" (L1). The rest are small suggestions.

## For OS

1. **activated complex (Ch. 27):** keep „aktivierter Komplex"/„Komplex" in Chapter 27, with the bridge of L1
   (recommended: the English uses only "activated complex" here and counts complexes as molecules; German Wikipedia uses
   both words as synonyms), or replace every occurrence (14 of „aktivierter Komplex", many more of „Komplex") by „Übergangszustand" as the locked term base requires. If
   the first: the term base row and Chapter 11's „(aktivierter Komplex, eine ältere Bezeichnung)" should say „auch
   aktivierter Komplex" instead of „ältere Bezeichnung", since Chapter 27 uses it as the working term.
2. **statistical mechanics:** no term base row; the German book mixes „statistische Mechanik" (25.1, 26.1) and
   „statistische Thermodynamik" (4.1, 25.1, 27.1, preface, title of Part V). One book-wide choice would help.

## English-source issues

- None found by this check. The translator's item (exponent written `/RT` in displays, `/(RT)` in text; `…]/2k_\mathrm{B}T` in
  `eq-ch27-act-kie`) is a style point, not an error; I agree it is worth unifying in the English.
