# Language and science flags: German Chapter 19 (Bindungen zwischen zwei Atomen)

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID `claude-opus-5-5`,
high effort), 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` v1.

Read: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (sections D, G, I and the
rows used here), `translations/de/agents/translator_de.md` (incl. the v1.1/v1.2 book-wide rules),
`translations/de/checks/os_items_full.md`, `translations/de/checks/lang_flags.md` (pilot), CLAUDE.md rules 1–4.
Compared paragraph by paragraph: `book/src/ch19_opener.tex`, `ch19_01.tex` … `ch19_04.tex` with `_practice`
and `_solutions` against the same files in `translations/de/src/`; the figure strings
`translations/de/strings/ch19_01.py` … `ch19_04.py` (against the English templates in
`book/compute/ch19/ch19_0N.py`); the printed draft `translations/de/de_ch19.pdf` (pdftotext). The
translator's `checks/ch19/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.

Line numbers refer to `translations/de/src/` unless another file is named. Severity: **error** (wrong, or reads
as wrong math or physics), **should-fix** (a native editor would change it), **suggestion** (a clear
improvement, editor's choice).

## Mechanical results

- **Collision net** (`python -I translations/de/tools/collisions_de.py translations/de/de_ch19.pdf`):
  2 candidates, both false hits. "−6 H 1s" is an axis tick next to a figure label (`fig-ch19-pol-levels`), and
  "1204,1 cm−1 −1099,5 cm−1" is a real subtraction in the solution of `chl-ch19-dia-states`. On reading, I found
  no real formula–formula, formula–number or equation-number–formula collisions in the text.
- **Counts** (script over all 13 file pairs): `\label`, `\ref`/`\eqref`, `\val` keys, `\begin{…}`, `\item`,
  `\term`, figures: identical multisets in every file. `\val` order differs only where German word order moves
  a key: `ch19_01.tex` (`s191-NAkT`/`s191-T298`, 2 positions) and `ch19_01_practice.tex` (V/R pairs of
  chl-ch19-pai-vbcurve, 6 positions). All of these are correct.
- No decimal point in German text or math outside `\SI`/`\num`/`\val`. No "du", no "Sie" in running text. Quotes
  are „…“. Box names follow §5. g/u follow §3b. No subscript needs a §4a explanation (E_el, E_ea, μ_ion, χ_M,
  Z_eff stay, as the table says).
- Term base: all locked terms are used as locked (Potentialkurve, Born-Oppenheimer-Näherung,
  Gleichgewichtsbindungslänge with „(der Gleichgewichtsabstand)“ once, Potentialtiefe, Boden der Potentialmulde,
  Valenzbindungstheorie (VB-Theorie), Spinpaarung, ionische Grenzstrukturen, Resonanz with the Mesomerie note
  once, Hybridisierung/Hybridorbitale, LCAO, Überlappungs-/Coulomb-/Resonanzintegral, Säkulardeterminante,
  bindend/antibindend, Knotenebene, s-p-Mischung, Bindungsordnung, heteronukleares zweiatomiges Molekül,
  Elektronenaffinität, Mulliken-Elektronegativität, Dipolmoment, Partialladungen, Debye, ionischer Grenzfall,
  prozentualer Ionencharakter, freies Elektronenpaar, Lewis-Formel, Testfunktion, Fluorwasserstoff,
  Chlorwasserstoff). Term base section I lists no 19.x term, so no "engl." glosses are due.

## Flags

### L1
- **Where:** ch19_03.tex:12 and 16–17
- **Severity:** should-fix
- **Now:** „Sauerstoff reagiert umgekehrt.“ / „liefern keinen Grund für diese entgegengesetzten Reaktionen.“ (line break after „entgegengesetzten“)
- **Proposed:** „Beim Sauerstoff ist es umgekehrt.“ / „liefern keinen Grund für dieses gegensätzliche Verhalten.“
- **Reason:** In a chemistry text, „reagieren“ and „Reaktionen“ mean chemical reactions. The English "responds" means how the bond changes on ionization.

### L2
- **Where:** ch19_03.tex:131
- **Severity:** should-fix
- **Now:** „Ein 2s-Elektron hält sich mehr Zeit nahe am Kern auf“
- **Proposed:** „Ein 2s-Elektron hält sich häufiger in Kernnähe auf“
- **Reason:** Calque of "spends more time"; „sich mehr Zeit aufhalten“ is not German.

### L3
- **Where:** ch19_01.tex:309; ch19_03.tex:59; ch19_03.tex:101
- **Severity:** should-fix
- **Now:** „wenn sich zwei Orbitale stirnseitig entlang der Achse überlappen“ / „kleiner als die stirnseitige“ / „stirnseitige Überlappung spaltet“
- **Proposed:** „wenn sich zwei Orbitale frontal entlang der Achse überlappen“ / „kleiner als die frontale“ / „frontale Überlappung spaltet“
- **Reason:** German teaching material describes σ overlap as „frontal“ or „entlang der Kernverbindungsachse“ and π overlap as „seitlich“. A search found no source for „stirnseitige Überlappung“; absence in a search is weak evidence, but students will look up „frontale Überlappung“.

### L4
- **Where:** ch19_04.tex:5, 123–125, 279, 419; ch19_04_solutions.tex:21, 106
- **Severity:** should-fix
- **Now / Proposed:**
  - 5: „neigt sich das bindende Orbital zu dem Atom, dessen“ → „ist das bindende Orbital zu dem Atom hin verschoben, dessen“
  - 123–125: „Das bindende Orbital neigt sich zu dem Atom, dessen Orbital tiefer liegt, und das antibindende Orbital neigt sich, nach derselben Rechnung mit $E_-$, zur anderen Seite.“ → „Das bindende Orbital ist zu dem Atom hin verschoben, dessen Orbital tiefer liegt, und das antibindende Orbital ist, nach derselben Rechnung mit $E_-$, zur anderen Seite hin verschoben.“
  - 279: „sagt voraus, wohin sich die bindenden Elektronen neigen, und das Dipolmoment misst, wie weit sie sich verschieben.“ → „sagt voraus, zu welchem Atom hin sich die bindenden Elektronen verschieben, und das Dipolmoment misst, wie weit.“
  - 419: „neigen sich die Elektronen der $\sigma$- und $\pi$-Bindungen durchaus zum Sauerstoff.“ → „sind die Elektronen der $\sigma$- und $\pi$-Bindungen durchaus zum Sauerstoff hin verschoben.“ (line break after „$\sigma$- und“)
  - solutions 21: „das bindende Orbital neigt sich nur wenig zum Brom.“ → „das bindende Orbital ist nur wenig zum Brom hin verschoben.“
  - solutions 106: „das antibindende Orbital neigt sich also zu A.“ → „das antibindende Orbital ist also zu A hin verschoben.“
- **Reason:** "leans toward" is a calque. „Sich neigen“ means to tilt physically; German says that electron density or an orbital is shifted toward an atom („verschoben“, „polarisiert“).

### L5
- **Where:** ch19_04.tex:447–453
- **Severity:** should-fix
- **Now:** „Bis auf die Bindungslänge zusammengebracht, ziehen sich die beiden Ionen mit der Coulomb-Energie [display, ending `&=\SI{\val{s194-na-coul}}{\electronvolt}`] an, wobei die Konstante im Zähler …“
- **Proposed:** „Bis auf die Bindungslänge zusammengebracht, ziehen sich die beiden Ionen an, und zwar mit der Coulomb-Energie [display, ending `&=\SI{\val{s194-na-coul}}{\electronvolt},`] wobei die Konstante im Zähler …“ (that is: insert „an, und zwar“ after „Ionen“ on line 448, add a comma at the end of the display's last line, and delete „an, “ at the start of line 453)
- **Reason:** stil_de.md §3a says a separable verb must not span a displayed equation. As written, „an,“ stands alone after the display.

### L6
- **Where:** ch19_04.tex:475
- **Severity:** should-fix
- **Now:** „gibt sein Elektron daher vermutlich lange ab, bevor sich die beiden berühren“
- **Proposed:** „gibt sein Elektron daher vermutlich ab, lange bevor sich die beiden berühren“
- **Reason:** „lange ab[geben]“ reads as "gives it up for a long time". The English means "well before the two touch".

### L7
- **Where:** ch19_02.tex:461–463
- **Severity:** should-fix
- **Now:** „Die Nullpunktsenergie der Schwingung des Ions, nach seinen gemessenen Schwingungskonstanten \SI{\val{s192-zpe-ev}}{\electronvolt}, ergibt zu $D_0$ addiert die Tiefe der Potentialmulde,“
- **Proposed:** „Die Nullpunktsenergie der Schwingung des Ions, die nach seinen gemessenen Schwingungskonstanten \SI{\val{s192-zpe-ev}}{\electronvolt} beträgt, ergibt zu $D_0$ addiert die Tiefe der Potentialmulde,“
- **Reason:** Without a verb, the print reads „Schwingungskonstanten 0,14 eV“, as if the constants were 0.14 eV.

### L8
- **Where:** strings/ch19_01.py:41–42 (s191-fig1-long)
- **Severity:** should-fix
- **Now:** „und nähert sich der Null, die sie bei #10 pm bis auf #9 eV erreicht.“
- **Proposed:** „und nähert sich der Null; bei #10 pm liegt sie bei #9 eV.“
- **Reason:** The garbled clause says that the curve reaches zero. The English says it approaches zero and is still at −0.0x eV at 300 pm.

### L9
- **Where:** ch19_01_practice.tex:42–43; ch19_01_solutions.tex:56
- **Severity:** should-fix
- **Now:** „eine an seinem endständigen Ethin-Kohlenstoffatom“ (line break after „seinem“) / „Die C-H-Bindung am Ethin-Kohlenstoffatom“
- **Proposed:** „eine an seinem endständigen Kohlenstoffatom der Dreifachbindung“ / „Die C-H-Bindung am endständigen Kohlenstoffatom“
- **Reason:** Propyne contains no ethyne, so „Ethin-Kohlenstoffatom“ misleads. "Acetylenic carbon" means a carbon atom of the C≡C group (see translator note 1).

### L10
- **Where:** ch19_01.tex:10
- **Severity:** suggestion
- **Now:** „statt sie als Ionen weiterzugeben“
- **Proposed:** „statt sie unter Bildung von Ionen abzugeben“
- **Reason:** As written, the electrons are passed on "as ions".

### L11
- **Where:** ch19_01.tex:427 (Häufiger Irrtum)
- **Severity:** suggestion
- **Now:** „Die Ursache läuft andersherum.“
- **Proposed:** „Der Zusammenhang ist umgekehrt.“
- **Reason:** Calque of "The cause runs the other way".

### L12
- **Where:** ch19_02.tex:287–288; strings/ch19_01.py:39
- **Severity:** suggestion
- **Now:** „schneidet die Null nahe“ (line break after „Null“) / „schneidet die Null bei #4 pm“
- **Proposed:** „schneidet die Nulllinie nahe“ / „schneidet die Nulllinie bei #4 pm“
- **Reason:** A curve crosses the zero line; „die Null schneiden“ is loose.

### L13
- **Where:** ch19_02.tex:398, 406 (`tab-ch19-lca-ladder` and its note)
- **Severity:** suggestion
- **Now:** „Minimaler Gauß-Satz“ / „Im minimalen Gauß-Satz ersetzen“
- **Proposed:** „Minimaler Gauß-Funktionensatz“ / „Im minimalen Gauß-Funktionensatz ersetzen“ (check the column width after the change)
- **Reason:** German students read „Gauß-Satz“ as Gauss's theorem (Gaußscher Satz). The longer compound also matches „Funktionensatz“ in the rows below.

### L14
- **Where:** ch19_04.tex:17–18
- **Severity:** suggestion
- **Now:** „so übernimmt das bindende Orbital mehr von seinem Charakter vom tieferen“
- **Proposed:** „so hat das bindende Orbital mehr vom Charakter des tieferen“
- **Reason:** The double „von … vom“ is clumsy.

### L15
- **Where:** ch19_04.tex:123
- **Severity:** suggestion
- **Now:** „größer als ein halb ist“
- **Proposed:** „größer als $\tfrac{1}{2}$ ist“
- **Reason:** „ein halb“ is not standard spelling („einhalb“); the fraction is clearer next to the equation.

### L16
- **Where:** ch19_03.tex:256
- **Severity:** suggestion
- **Now:** „Sie drängen sich auf dem kurzen Raum zwischen zwei kleinen Atomen“
- **Proposed:** „Sie drängen sich auf engem Raum zwischen zwei kleinen Atomen“
- **Reason:** „auf engem Raum“ is the idiom; „kurzer Raum“ is a calque of "short space".

### L17
- **Where:** strings/ch19_01.py:48–49 (s191-fig2-alt)
- **Severity:** suggestion
- **Now:** „Gepaarte Spins ergeben eine flachere Mulde als gemessene Konstanten;“
- **Proposed:** „Gepaarte Spins ergeben eine flachere Mulde als die aus gemessenen Konstanten;“
- **Reason:** As written, the well is compared with the constants. The alt text stays under 150 characters.

## Translator's notes (checks/ch19/notes.md)

1. Ethen (Ethylen), Ethin (Acetylen): accept. Exception: „Ethin-Kohlenstoffatom“ for the acetylenic carbon of propyne (L9).
2. „Potentialmulde“ for "well": accept. This is consistent with the locked „Boden der Potentialmulde“ and avoids the particle-in-a-box „Potentialtopf“.
3. „Funktionensatz“ before 20.3: accept; it follows the English. For the "minimal Gaussian set", see L13.
4. No "engl." glosses: accept. I checked: `termwork/english_gloss_candidates.md` has no 19.x entry.
5. No subscript explanations: accept (stil_de.md §4a lists E_el, E_ea, μ_ion as staying unexplained).
6. g and u: accept; this matches §3b exactly.
7. „übrigens“, „Wohlgemerkt“ (once), „Dabei richten sich …“: accept (D5).
8. „Leiter“ in quotation marks, „Sprossen“: accept.
9. Word values „ein“, „keinen“, „zwei“, „null“: accept; all four read correctly in context.
10. Example titles as noun phrases: accept.

## New terms (checks/ch19/terms_new.md)

Accept all 15 rows (Elektronenpaarbindung, Potentialmulde, Zwei-Orbital-Modell, Funktionensatz, vereinigtes Atom,
Kernverbindungsachse, Kernabstand, paramagnetisch/diamagnetisch, Photoelektronenspektroskopie, Singulettsauerstoff,
Superoxidion/Peroxidion, Termenergie, Alkalihalogenide/Halogenwasserstoffe, Ionenbindung, Hybrid in the table head).
One change: write „minimaler Gauß-Funktionensatz“ rather than „minimaler Gauß-Satz“ (L13). The brief speaks of 14
new terms; the file has 15 rows.

## Titles (checks/ch19/titles.md)

Accept all 31. They are short noun phrases, rewritten from the content (§5a), and none is a literal calque. The
standard ones („σ- und π-Bindungen“, „Die s-p-Mischung“, „Photoelektronenspektroskopie“, „Elektronegativität“,
„Übergang zur Ionenbindung“) are field names. „Ein Elektron, zwei Kerne“ keeps the English image and reads
naturally in German. The titles were not checked against the German Atkins or Wedler contents pages (§6; no
access).

## Verdict

The translation is faithful and reads as German throughout. Every equation, value and argument carries over, the
term base is applied as locked, and there are no word-order collisions. I found 0 errors, 9 should-fix and 8
suggestions. The should-fix items are calques ("leans", "responds", "spends more time", "end-on"), one separable
verb spanning a display, two misplaced or verbless phrases, a garbled clause in one long description, and
„Ethin-Kohlenstoffatom“. All can be fixed as string replacements, and the chapter is ready once they are applied.

## For OS

1. **„frontal“ vs „stirnseitig“ (L3).** My evidence is a search of teaching material (lecture slides and learning
   portals use „frontal“ / „entlang der Kernverbindungsachse“); I found no German textbook source either way. If
   OS prefers to name the axis instead, „axial“ is the alternative.
2. **„Funktionensatz“ before „Basissatz“ (note 3).** German software and papers say „Basissatz“, and students will
   meet that word. Keeping the English order (definition in 20.3) is defensible, but OS may prefer
   „Basissatz“ from 19.2 on.
3. **Singulettsauerstoff vs Singulett-Sauerstoff.** The German Wikipedia writes the hyphenated form; the
   translator wrote one word, like Singulettzustand. Either is correct; one form should be chosen for the book.

## English-source issues

None new. The translator's point on `book/src/ch19_04_solutions.tex:132–136` (LiF crossing distance in pm, KCl in
nm) is correct and is not an error.
