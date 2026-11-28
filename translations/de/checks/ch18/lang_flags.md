# Language and science flags: German Chapter 18 (Mehrelektronenatome)

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5, high effort),
2026-11-22. Role file `translations/de/agents/checker_lang_de.md` v1.

Read: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (sections A, D, F, G, H, I in full;
B, C, E for the terms this chapter uses), `translations/de/agents/translator_de.md` (with the v1.1/v1.2 book-wide rules),
`translations/de/checks/os_items_full.md`, the pilot flags `translations/de/checks/lang_flags.md`, CLAUDE.md rules 1–4.
Compared paragraph by paragraph: `book/src/ch18_opener.tex`, `ch18_01.tex` … `ch18_04.tex` with `_practice` and
`_solutions` against `translations/de/src/` (same names); figure strings `translations/de/strings/ch18_01.py` …
`ch18_04.py`; printed text of `translations/de/de_ch18.pdf` (pdftotext). Translator's files in `checks/ch18/`
(notes.md, terms_new.md, titles.md, english_issues.md).

Line numbers refer to the German files in `translations/de/src/` unless another file is named. Severity:
**error** (wrong, or reads as wrong math or physics), **should-fix** (a native editor would change it),
**suggestion** (a clear improvement, editor's choice).

## Mechanical results

- `\label`, `\ref`/`\eqref`, `\val`, `\begin{…}`, `\item`, `\term`: same multisets as the English in all 13 files.
  The `\val` order differs only in ch18_01.tex and ch18_04.tex, where German word order moves a key within its
  sentence; correct.
- `\index`: three English-only `\index{…|see{…}}` cross-references are dropped (variational principle, screening,
  Aufbau principle), as the translator's note 2 explains: the German has one name for each. Accepted.
- `collisions_de.py de_ch18.pdf`: 5 candidates, all false hits (level labels in Figure 18.6 and Table 18.3, the
  Boltzmann chain of the In practice box, „Ions braucht 14,0-mal", „1 eV den 8065,54 cm⁻¹"). A source scan for two
  math tokens separated only by white space found one real collision (L1).
- No English left in the PDF text, no decimal point in German text or math, „…" quotes correct, no „du", no „Sie" in
  running text. Box names follow stil_de.md §5. Figure strings: decimal commas, alt texts within about 150 characters.

## Flags

### L1
- **Where:** ch18_01_solutions.tex:117–119 (V18.3 b)
- **Severity:** error
- **Now:** „Für $\Delta V=E_1$ beträgt $|H_{12}|$ \val{s181-c3a-gap} des Abstands; für … beträgt $|H_{12}|$ \val{s181-c3b-gap} davon"
- **Proposed:** replace „\val{s181-c3a-gap} des Abstands" by „das \val{s181-c3a-gap}-Fache des Abstands" and „\val{s181-c3b-gap} davon" by „das \val{s181-c3b-gap}-Fache davon"
- **Reason:** The print reads „|H12| 0,060 des Abstands", a product; a bare decimal fraction with a genitive is also not German.

### L2
- **Where:** ch18_01.tex:235; ch18_01.tex:402; ch18_01_solutions.tex:38
- **Severity:** should-fix
- **Now:** „beträgt nur \val{s181-g-dens} des wahren Werts" / „beträgt $|H_{12}|$ nur \val{s181-sl-gap} von" / „beträgt nur \val{s181-p3-ratio} des Abstands"
- **Proposed:** „beträgt nur das \val{s181-g-dens}-Fache des wahren Werts" / „beträgt $|H_{12}|$ nur das \val{s181-sl-gap}-Fache von" / „beträgt nur das \val{s181-p3-ratio}-Fache des Abstands"
- **Reason:** Same idiom as L1 („nur 0,24 des wahren Werts"): German says „das 0,24-Fache" (fractions like 5/16 are fine as they are).

### L3
- **Where:** ch18_01.tex:312; ch18_04.tex:356; ch18_04_practice.tex:61–62 (V18.10 c); ch18_04_solutions.tex:117
- **Severity:** should-fix
- **Now:** „mischen die beiden Funktionen nicht" / „Nur Niveaus mit demselben $J$ mischen auf diese Weise" / „Im Quecksilber mischt ${}^{3}\mathrm{P}_{1}$ mit dem darüberliegenden" … „zwei Niveaus, die mischen," / „${}^{3}\mathrm{P}_{2}$ kann mit"
- **Proposed:** „mischen sich die beiden Funktionen nicht" / „Nur Niveaus mit demselben $J$ mischen sich auf diese Weise" / „Im Quecksilber mischt sich ${}^{3}\mathrm{P}_{1}$ mit dem darüberliegenden" … „zwei Niveaus, die sich mischen," / „${}^{3}\mathrm{P}_{2}$ kann sich mit"
- **Reason:** Intransitive „mischen" is a calque of English "mix"; German uses „sich mischen" (the transitive uses, „die Neigung mischt ψ₁ mit …", are correct and stay).

### L4
- **Where:** ch18_01_solutions.tex:102 (V18.2 b)
- **Severity:** should-fix
- **Now:** „darin heben sich die Terme in $c^3$ weg"
- **Proposed:** „darin heben sich die Terme in $c^3$ auf"
- **Reason:** „sich wegheben" is regional, like „sich herausheben" (OS item 30); the chapter elsewhere says „heben sich auf".

### L5
- **Where:** ch18_04.tex:108–109 (Math note)
- **Severity:** should-fix
- **Now:** „mit sechs Spinorbitalen anstelle der Moleküle, von denen zwei ausgewählt werden:"
- **Proposed:** replace „anstelle der Moleküle, von denen zwei ausgewählt werden:" by „von denen zwei ausgewählt werden, anstelle der Moleküle:"
- **Reason:** The relative clause attaches to „Moleküle"; the English chooses two of the spin–orbitals (translator rule v1.1: relative clauses on the wrong noun).

## Suggestions

### L6
- **Where:** ch18_01.tex:189; ch18_01_solutions.tex:24 (Ü18.3 a)
- **Severity:** suggestion
- **Now:** „Fehler liegt auf der hohen Seite, wie Gl.~\ref{eq-ch18-app-bound} es verlangt, und ist viel größer" / „über $E_1$, auf der hohen Seite, wie es das"
- **Proposed:** „Fehler ist positiv, wie Gl.~\ref{eq-ch18-app-bound} es verlangt, und viel größer" / „über $E_1$, also zu hoch, wie es das"
- **Reason:** „auf der hohen Seite" is a calque of "on the high side".

### L7
- **Where:** ch18_03.tex:381–382
- **Severity:** suggestion
- **Now:** „Die Relativität macht solche Elektronen effektiv schwerer und zieht die s-Orbitale zusammen, auch das äußere 6s-Orbital." (line break after „und")
- **Proposed:** „Relativistisch betrachtet werden solche Elektronen effektiv schwerer, und die s-Orbitale ziehen sich zusammen, auch das äußere 6s-Orbital."
- **Reason:** „Die Relativität macht" renders "Relativity makes" literally; German names the theory or uses the adverb.

### L8
- **Where:** ch18_04.tex:247
- **Severity:** suggestion
- **Now:** „wirken die Lücken ungefähr wie positive Ladungen"
- **Proposed:** „wirken die Löcher ungefähr wie positive Ladungen"
- **Reason:** „Löcher" is the usual word for vacancies of a shell; German Wikipedia, „Hundsche Regeln", writes „als ‚Löcher' auffassen".

### L9
- **Where:** ch18_04.tex:243–245
- **Severity:** suggestion
- **Now:** „Für die zweite Regel lautet ein grobes Bild, dass Elektronen, deren Bahndrehimpulse sich zu einem großen $L$ addieren, im gleichen Sinn um den Kern laufen und sich daher seltener begegnen."
- **Proposed:** „Für die zweite Regel gibt es ein grobes Bild: Elektronen, deren Bahndrehimpulse sich zu einem großen $L$ addieren, laufen im gleichen Sinn um den Kern und begegnen sich daher seltener."
- **Reason:** A picture does not „lauten"; the colon also removes the long dass-clause.

### L10
- **Where:** ch18_02.tex:445
- **Severity:** suggestion
- **Now:** „steht hinter der Reihenfolge, in der sich die Unterschalen"
- **Proposed:** „liegt der Reihenfolge zugrunde, in der sich die Unterschalen"
- **Reason:** "lies behind" is „zugrunde liegen" in German.

### L11
- **Where:** ch18_03.tex:136–137 (Example 18.4)
- **Severity:** suggestion
- **Now:** „und Ausklammern schreibt $\psi(1,2)$ als Ortsanteil mal Spinanteil,"
- **Proposed:** „und Ausklammern ergibt $\psi(1,2)$ als Produkt aus Ortsanteil und Spinanteil,"
- **Reason:** An operation does not „schreiben"; calque of "taking it out writes".

### L12
- **Where:** strings/ch18_04.py, s184-fig2-alt
- **Severity:** suggestion
- **Now:** „Linien nur je Spalte."
- **Proposed:** „Linien nur innerhalb der Spalten."
- **Reason:** „nur je Spalte" is unclear when read aloud; the English says "only within each column" (153 characters, about the limit).

## Translator's notes, new terms and titles

- **Notes 1–10:** all accepted. Testfunktion with „(engl. *trial function*, auch Probefunktion)" follows the term base
  and section I; ψ_T, E_T follow D23; „Testenergie" is the natural analogue. „Paulisches Ausschließungsprinzip, kurz
  Pauli-Prinzip" is right (German Wikipedia: „Das Pauli-Prinzip, auch Pauli-Verbot oder Paulisches
  Ausschließungsprinzip"). „Rumpf", „Argonrumpf", „Edelgasrumpf" are the usual words. „Knick"/„scharfe Spitze mit einem
  Knick" for cusp is acceptable; I found no established German word (German Wikipedia „Basissatz" only cites Katos
  Theorem; weak evidence). E_ber (note 3), Nullstelle (note 6, locked in G), the positive rewording of the 89-fold rate
  (note 8, keeps the meaning and avoids „Rate"), „Landésche Intervallregel" (note 9, locked) are fine.
- **New terms (13):** all acceptable as proposed (Testenergie, Schar/Funktionenschar, Rumpf, Ortsanteil/Spinanteil,
  Matrixelement/Diagonal-/Nichtdiagonalelement, prozentuale Abweichung, Austauscheffekt/Austauschvorteil, Quantentopf,
  effektive Quantenzahl, Kovalenzradius, Knick, Hydridion, Abzählung).
- **Titles:** all follow stil_de.md §5a: short noun phrases from the content, standard names kept („Termsymbole und
  Hundsche Regeln", „Variationsprinzip und Störungstheorie"). The derivation title („Warum eine Testenergie nicht unter
  dem Grundzustand liegen kann") is a clause, as in the English; see OS item 3.

## Verdict

The German carries the physics faithfully: every bound, sign, inequality and limit means what the English means, the
term base is followed (Testfunktion, obere Schranke, Säkulargleichungen, Abschirmung, Durchdringung, Aufbauprinzip,
Russell-Saunders-Kopplung, Interkombinationslinie), and the translator handled the word-order trap well almost
everywhere. The one error is a formula-number collision in a solution (L1), tied to the recurring non-German "0,24 of"
idiom (L2); the rest are a reflexive verb, a regional verb, one misattached relative clause and light polish. With L1–L5
applied, a German lecturer would accept the chapter as native writing.

## For OS

1. **„Nullstelle" for the roots E± of the secular quadratic** (term base G, locked; translator's note 6). It reads a
   little oddly in „Die untere Nullstelle $E_-$ ist eine Testenergie"; „Lösung" would collide with the solutions c₁, c₂.
   I kept the locked form.
2. **„mischen" (L3):** physicists sometimes say „die Zustände mischen" intransitively in speech; if OS accepts that
   jargon, L3 can be dropped.
3. **Derivation title as a clause** („Warum eine Testenergie nicht unter dem Grundzustand liegen kann"): keep, as the
   English, or shorten to a noun phrase such as „Die Testenergie als obere Schranke".

## English-source issues

- The translator's one item (ch18_02.tex, "the same 5/16 in both ions", helium is not an ion) is correct; translated
  as „in beiden Fällen". I found no further errors in the English.
