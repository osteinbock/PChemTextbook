# Language and science flags: German Chapter 13 (Experimentelle Belege für Quanten)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
claude-opus-5-5, high effort, 2026-11-22.

Read in full: `translations/de/agents/checker_lang_de.md`, `translations/de/spec/stil_de.md`,
`translations/de/agents/translator_de.md`, `translations/de/checks/lang_flags.md` (pilot), `translations/de/checks/os_items_full.md`,
CLAUDE.md rules 1–4. Read in the term base `translations/de/spec/termbase_de_book.md`: header, sections A, D (Ch. 13–20),
F, G, H, I, and targeted lookups in E. Compared paragraph by paragraph: `book/src/ch13_opener.tex`, `ch13_01.tex` …
`ch13_04.tex` with `_practice` and `_solutions` against the same files in `translations/de/src/`; the figure strings
`translations/de/strings/ch13_01.py` … `ch13_04.py`; the printed text of `translations/de/de_ch13.pdf` (pdftotext);
the translator's `checks/ch13/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`. One free source checked:
German Wikipedia, "Beteigeuze" (masculine: "ein … Riesenstern", "Er wird auch … genannt").

Line numbers refer to `translations/de/src/` unless another file is named. Severity: **error** (wrong, or reads as wrong
math or physics), **should-fix** (a native editor would change it), **suggestion** (a clear improvement, editor's
choice). Every **Now** text below is an exact, unique substring of the named file (checked by script). Where a flag has
several replacements, apply each pair (a), (b), … as written.

## Mechanical results

- Counts of `\label`, `\ref`/`\eqref`, `\val` keys, `\begin{…}`, `\item`, `\term`/`\opchemterm` and figures are identical
  to the English in all 13 file pairs. The `\val` order differs in three files only because German word order moves a
  key by one place (13.2 solutions: `s132-p1-pct10`/`nu10`, `s132-p6-ra`/`xa`, `rb`/`xb`; 13.3: `gr-r298`/`Troom`,
  `gr-r1000`/`T1000`, `cu-dev`/`T100`; 13.4: `lam54-pm`/`dg-V`); each was read and is correct.
- No decimal point in German text or math outside `\SI`, `\num`, `\val`; no English words left; no "du"; quotes „…".
  Box names follow stil_de.md §5. Word values print correctly ("Sieben Linien", "die sieben Linien", "drei
  Komponenten", "vier Zeilen", "etwa ein Elektron pro Sekunde", "zwei Stunden").
- `collisions_de.py` on `de_ch13.pdf`: 5 candidates. Three are the Balmer table rows and one is the fraction J / J s in
  Beispiel 13.3 (false hits); one is real (L1). Reading found one more collision (L2).
- Term base: used as locked throughout (Kreiswellenzahl, Gangunterschied, Periodendauer, Gleichverteilungssatz with
  „(Äquipartitionstheorem)", Schwarzkörperstrahlung with „(Hohlraumstrahlung)", Plancksches Strahlungsgesetz /
  Planck-Verteilung, Gegenspannung, Austrittsarbeit, Grenzfrequenz, „h quer", Seriengrenze, tiefstes/oberes/unteres
  Niveau, Energienullpunkt, Welle-Teilchen-Dualismus, Kernspinresonanz, umgekehrt proportional, über alle Grenzen,
  kürzt sich weg). The four section-I glosses of Chapter 13 (angular wavenumber, path difference, work function,
  stopping potential) are present once each. Subscripts E_o, E_u follow §4a. §3b (Fraunhofer) is applied: the German
  color names stand as on the plate, with no explanation.

## Errors

### L1
- **Where:** ch13_02_solutions.tex:21 (Ü13.10 b)
- **Severity:** error
- **Now:** `und nahe \SI{\val{s132-p1-nu10}}{\giga\hertz} \val{s132-p1-pct10}\,\% erreicht.`
- **Proposed:** `und in der Nähe von \SI{\val{s132-p1-nu10}}{\giga\hertz} den Wert \val{s132-p1-pct10}\,\% erreicht.`
- **Reason:** Word-order trap, unit then number: the print reads „nahe 11 GHz 10 % erreicht".

### L2
- **Where:** ch13_01.tex:408
- **Severity:** error
- **Now:** `betragen die ersten drei \val{s131-st-nu1},`
- **Proposed:** `betragen die ersten drei Frequenzen \val{s131-st-nu1},`
- **Reason:** Verb-second order puts the number word next to the first value: the print reads „die ersten drei 220, 440 und 660 Hz".

## Should-fix

### L3
- **Where:** ch13_01_solutions.tex:97 (V13.1 d); ch13_01_solutions.tex:108 (V13.2); ch13_02_practice.tex:37 (Ü13.15 a)
- **Severity:** should-fix
- **Now / Proposed:**
  (a) ch13_01_solutions.tex: `also bei \val{s131-c1-x0}, \val{s131-c1-x1},` → `also bei \val{s131-c1-x0}; \val{s131-c1-x1};`
  (b) ch13_01_solutions.tex: `liegen die Punkte bei \val{s131-c2-x1}, \val{s131-c2-x2}, \val{s131-c2-x3} und` → `liegen die Punkte bei \val{s131-c2-x1}; \val{s131-c2-x2}; \val{s131-c2-x3} und`
  (c) ch13_02_practice.tex: `$x=\val{s132-p6-xa}$, \val{s132-p6-xb} und` → `$x=\val{s132-p6-xa}$; \val{s132-p6-xb} und`
- **Reason:** Lists of decimal numbers take semicolons (os_items 7): the print reads „bei 0, 0,200, 0,400 und 0,600 m", „bei 0,400, 0,800, 1,20 und 1,60 m", „bei x = 0,5, 2 und 5".

### L4
- **Where:** ch13_02.tex:268
- **Severity:** should-fix
- **Now:** `Beteigeuze sieht rotorange aus, und ihr Maximum liegt`
- **Proposed:** `Beteigeuze sieht rotorange aus, und sein Maximum liegt`
- **Reason:** Beteigeuze is masculine in German (Wikipedia: „ein … Riesenstern", „Er").

### L5
- **Where:** ch13_02.tex:165–166 (caption of Figure 13.5)
- **Severity:** should-fix
- **Now / Proposed:**
  (a) `\caption{Die klassische Physik läuft bei kurzen Wellenlängen davon, wo die Plancksche Verteilung` → `\caption{Bei kurzen Wellenlängen wächst die klassische Vorhersage über alle Grenzen, während die Plancksche Verteilung`
  (b) `umkehrt. Spektrale Energiedichte` → `wieder abfällt. Spektrale Energiedichte`
- **Reason:** "runs away" and "turns over" are calqued: physics does not „davonlaufen", and a distribution does not „umkehren".

### L6
- **Where:** ch13_02.tex:234 (Derivation 13.1)
- **Severity:** should-fix
- **Now:** `Für die andere Nullstelle ist $f(x)=5(1-\mathrm{e}^{-x})-x$ an der Stelle`
- **Proposed:** `Für die andere Nullstelle betrachten wir $f(x)=5(1-\mathrm{e}^{-x})-x$; es ist`
- **Reason:** „f(x) = … an der Stelle f(4) = +0,908" is garbled: „an der Stelle" needs an x value, not a function value.

### L7
- **Where:** ch13_02.tex:324
- **Severity:** should-fix
- **Now:** `ihres Maximalwerts von der Kurve ab`
- **Proposed:** `des Maximalwerts der Kurve von ihr ab`
- **Reason:** „ihres" refers back to „die gemessenen Punkte", so it says "their maximum"; the English means the curve's maximum.

### L8
- **Where:** ch13_02.tex:370–371
- **Severity:** should-fix
- **Now / Proposed:**
  (a) `wird mit der Gegenspannung $V_\mathrm{s}$ gemessen (engl.` → `wird mit der Gegenspannung $V_\mathrm{s}$ (engl.`
  (b) `\textit{stopping potential}, daher der Index s), der bremsenden Spannung` → `\textit{stopping potential}, daher der Index s) gemessen, der bremsenden Spannung`
- **Reason:** The English gloss stands after the verb, away from its term, and pushes the apposition „der bremsenden Spannung" another clause away from „Gegenspannung".

### L9
- **Where:** ch13_02.tex:465–466
- **Severity:** should-fix
- **Now / Proposed:**
  (a) `Sie sind keine tabellierte Austrittsarbeit von Natrium, die davon` → `Sie sind keine tabellierte Austrittsarbeit von Natrium; diese hängt davon`
  (b) `abhängt, wie die Oberfläche präpariert ist.` → `ab, wie die Oberfläche präpariert ist.`
- **Reason:** After „keine", the relative clause reads as restrictive ("not a work function that depends on the surface"), which inverts the point; the English clause is non-restrictive.

### L10
- **Where:** ch13_02.tex:13 and 155–156
- **Severity:** should-fix
- **Now / Proposed:**
  (a) `Kasten bei \SI{\val{s132-Troom}}{\kelvin} legt sie allein in das sichtbare Licht` → `Kasten bei \SI{\val{s132-Troom}}{\kelvin} entfallen nach ihr allein auf das sichtbare Licht`
  (b) `Das Plancksche Gesetz legt dann nur` → `Nach dem Planckschen Gesetz entfällt dann nur`
  (c) `der klassischen Energie in den sichtbaren` → `der klassischen Energie auf den sichtbaren`
- **Reason:** "puts energy into visible light" is calqued; German says that energy „entfällt auf" a range.

### L11
- **Where:** ch13_03.tex:103–104
- **Severity:** should-fix
- **Now / Proposed:**
  (a) `\SI{\val{s133-h9-nm1}}{\nano\metre}, nur` → `\SI{\val{s133-h9-nm1}}{\nano\metre}, liegen nur`
  (b) `noch \SI{\val{s133-gap89}}{\nano\metre}, und dazwischen` → `noch \SI{\val{s133-gap89}}{\nano\metre} auseinander, und dazwischen`
- **Reason:** „Die letzten beiden … nur noch 1,4 nm" has no verb; the ellipsis does not reach across the full stop.

### L12
- **Where:** ch13_03.tex:149
- **Severity:** should-fix
- **Now:** `Eine Formel mit einer Konstante, die jede Linie der Tabelle so genau trifft, ist kein Zufall, und`
- **Proposed:** `Dass eine Formel mit nur einer Konstante jede Linie der Tabelle so genau trifft, ist kein Zufall, und`
- **Reason:** „die" attaches to the nearer „Konstante", so the constant matches the lines; also, it is the match, not the formula, that is "no coincidence".

### L13
- **Where:** ch13_03.tex:195
- **Severity:** should-fix
- **Now:** `genau die Differenz davon,`
- **Proposed:** `genau die Energiedifferenz fort,`
- **Reason:** „trägt … die Differenz davon" ("the difference of it") is not German for "carries away exactly the difference".

### L14
- **Where:** ch13_03.tex:340 (Common misconception)
- **Severity:** should-fix
- **Now:** `Leichte Atome, die steife Bindungen halten, schwingen schnell und nehmen große Stufen, schwere Atome`
- **Proposed:** `Leichte Atome, die durch steife Bindungen gehalten werden, schwingen schnell und haben große Stufen, schwere Atome`
- **Reason:** „die steife Bindungen halten" reads as "atoms that hold stiff bonds"; the English is passive ("held by stiff bonds"). „Stufen nehmen" see L15.

### L15
- **Where:** ch13_03.tex:341 and 517
- **Severity:** should-fix
- **Now / Proposed:**
  (a) `in weichen Festkörpern dagegen schwingen langsam und nehmen kleine, wie` → `in weichen Festkörpern dagegen schwingen langsam und haben kleine, wie`
  (b) `nehmen kleine Stufen und nehmen noch Energie auf` → `haben kleine Stufen und nehmen noch Energie auf`
- **Reason:** "take small steps" is calqued; a vibration „hat" small energy steps (and (b) repeats „nehmen").

### L16
- **Where:** ch13_03.tex:521
- **Severity:** should-fix
- **Now:** `Entropien nahe dem absoluten Nullpunkt begonnen hat.`
- **Proposed:** `Entropien nahe dem absoluten Nullpunkt berechnet hat.`
- **Reason:** „seine Entropien … begonnen hat" is a calque of "start its entropies"; entropies are not „begonnen".

### L17
- **Where:** ch13_03_solutions.tex:72 (Ü13.22 a)
- **Severity:** should-fix
- **Now:** `denselben Wert wie die gemessenen`
- **Proposed:** `derselbe Wert wie die gemessenen`
- **Reason:** Case: the apposition belongs to the nominative „der Wert" in „ergibt sich … der Wert".

### L18
- **Where:** ch13_04.tex:62
- **Severity:** should-fix
- **Now:** `Die Wellenlänge fällt mit dem Kehrwert der Quadratwurzel der Potentialdifferenz;`
- **Proposed:** `Die Wellenlänge ist umgekehrt proportional zur Quadratwurzel der Potentialdifferenz;`
- **Reason:** „fällt mit dem Kehrwert" leaves the relation vague; the term base renders "inversely proportional" as „umgekehrt proportional".

### L19
- **Where:** ch13_04.tex:77 and 286; ch13_04_practice.tex:14; ch13_04_solutions.tex:39
- **Severity:** should-fix
- **Now / Proposed:**
  (a) ch13_04.tex: `Davisson schrieb dieselbe Abkürzung` → `Davisson schrieb dieselbe Kurzformel`
  (b) ch13_04.tex: `nach der Abkürzung aus dem Kurzbeispiel` → `nach der Kurzformel aus dem Kurzbeispiel`
  (c) ch13_04_practice.tex: `prüfen Sie sie mit der Abkürzung aus dem Kurzbeispiel` → `prüfen Sie sie mit der Kurzformel aus dem Kurzbeispiel`
  (d) ch13_04_solutions.tex: `Die Abkürzung ergibt` → `Die Kurzformel ergibt`
- **Reason:** Next to a formula, „Abkürzung" reads as "abbreviation"; the English "shortcut" is a short formula.

### L20
- **Where:** strings/ch13_04.py (s134-f1-alt, s134-f1-long)
- **Severity:** should-fix
- **Now / Proposed:**
  (a) `Vier Streifen mit Punkten für` → `Vier Felder mit Punkten für`
  (b) `Vier übereinanderliegende waagerechte Streifen haben` → `Vier übereinanderliegende waagerechte Felder haben`
  (c) `senkrechte Lage im Streifen ist zufällig. Streifen (a) enthält` → `senkrechte Lage im Feld ist zufällig. Feld (a) enthält`
  (d) `Streifen (b) mit #3 Punkten` → `Feld (b) mit #3 Punkten`
  (e) `Streifen (c) mit #4 Punkten` → `Feld (c) mit #4 Punkten`
  (f) `Streifen (d) mit #5 Punkten` → `Feld (d) mit #5 Punkten`
- **Reason:** In this section „Streifen" means the interference fringes; using it for the panels as well makes the description ambiguous for a screen-reader user ("Streifen (b) … noch keine deutlichen Interferenzstreifen").

## Suggestions

### L21
- **Where:** ch13_03.tex:62, 91, 264
- **Severity:** suggestion
- **Now / Proposed:**
  (a) `benennt das Natrium.` → `zeigt das Natrium an.`
  (b) `ein Linienspektrum die Atome benennt, die es erzeugt haben` → `ein Linienspektrum die Atome verrät, die es erzeugt haben`
  (c) `benennen, das sie absorbiert hat.` → `anzeigen, das sie absorbiert hat.`
- **Reason:** "names the element" means "identifies"; „benennen" mainly means "give a name to".

### L22
- **Where:** ch13_02.tex:191 and 193
- **Severity:** suggestion
- **Now / Proposed:**
  (a) `Die ganze Kurve gleitet zu kürzeren` → `Die ganze Kurve verschiebt sich zu kürzeren`
  (b) `Das Maximum gleitet mit ihr` → `Das Maximum verschiebt sich mit ihr`
- **Reason:** „gleiten" is a literal "slide"; „verschieben" also echoes „Verschiebungsgesetz".

### L23
- **Where:** ch13_02.tex:451 (Beispiel 13.2)
- **Severity:** suggestion
- **Now:** `knapp innerhalb des roten Endes des sichtbaren Bereichs.`
- **Proposed:** `knapp innerhalb des sichtbaren Bereichs, an seinem roten Ende.`
- **Reason:** One is not "inside an end"; the English "just inside the red end" means inside the range, near its red end.

### L24
- **Where:** ch13_03.tex:157
- **Severity:** suggestion
- **Now:** `wenn man sie umkehrt.`
- **Proposed:** `wenn man ihren Kehrwert bildet.`
- **Reason:** "turned upside down" means taking 1/λ; „umkehren" also reads as solving the formula for n.

### L25
- **Where:** ch13_02.tex:494
- **Severity:** suggestion
- **Now:** `die Zahl der Photonen mal dem Impuls jedes`
- **Proposed:** `die Zahl der Photonen mal der Impuls jedes`
- **Reason:** „mal" is not a preposition; both factors stay in the nominative.

### L26
- **Where:** ch13_04.tex:439
- **Severity:** suggestion
- **Now:** `keine Schwäche der besonderen Blende ist`
- **Proposed:** `keine Schwäche gerade dieser Blende ist`
- **Reason:** "the particular mask" means this specific mask, not a special one.

### L27
- **Where:** ch13_03.tex:44
- **Severity:** suggestion
- **Now:** `Sonnenlicht trägt eines,`
- **Proposed:** `Auch das Sonnenlicht zeigt eines,`
- **Reason:** "Sunlight carries one" is calqued; German light „zeigt" a spectrum.

## Counts

| Severity | Count |
| --- | --- |
| error | 2 |
| should-fix | 18 |
| suggestion | 7 |
| **total** | **27** |

## Translator's notes, new terms and titles

- **Notes 1–10:** all accepted. „Portion" for packet reads as textbook German and is used consistently; „Lichtquanten"
  as title is good. Notes 2 (V_s, gloss and index s), 3 (E_o, E_u), 5 (UKW), 7 (1/N for "one part in N"), 8 (word values
  „ein"/„zwei" only in nominative and accusative: checked in print, correct), 9 (Interferenzstreifen, Klasse) and 10
  (Bragg-Gleichung, Wien-Konstante) are sound. Note 4: „in deutscher Schreibschrift" is a recognized synonym of
  Kurrentschrift and is safe; see OS item 2. Note 6: the name Beteigeuze is right, but its gender is masculine (L4).
- **New terms (21):** all acceptable as written; none conflicts with a locked row. „Erreger" (dipper) and „Wellenwanne"
  are the school-physics words; „Kontaktspannung", „Grenzwellenlänge/Grenzenergie" (following „Grenzfrequenz"),
  „Klasse/Klassenbreite" and „zeitlicher Verlauf" are good choices. „Flammenprobe" is fine (schools also say
  „Flammenfärbung").
- **Titles (stil_de.md §5a):** all short German noun phrases, none literal; the rewrites of "Counting in radians"
  („Kreiswellenzahl und Kreisfrequenz"), "A prediction that runs away" („Die Ultraviolettkatastrophe") and "Why a
  baseball goes straight" („Die Wellenlänge eines Baseballs") are good. Standard terms as titles are allowed. No match
  with German commercial headings is evident, but they were not checked against the tables of contents (§6).

## Verdict

The chapter reads as competent German textbook prose. Physics, signs, limits and numbers are carried over faithfully;
the term base, the §3b and §4a rules and the register hold throughout. The defects are the familiar ones: two
word-order collisions (L1, L2), the decimal-number lists without semicolons (L3), a few relative clauses or
possessives that attach to the wrong noun (L7, L9, L12, L14), and a handful of calques („davonlaufen", „Energie in …
legen", „Stufen nehmen", „Abkürzung"). Once the errors and should-fix items are applied, the chapter can go to OS.

## For OS

1. **Subscript s in V_s (stopping potential):** the translator keeps s and explains it once („engl. *stopping
   potential*, daher der Index s"). Add it to the explained list of stil_de.md §4a (Ch. 13)? os_items 19 already lists
   an s for "surface" from another chapter; the two meanings never meet. Recommendation: yes.
2. **Fraunhofer plate (§3b):** stil_de.md proposes „Kurrentschrift"; the translator wrote „in deutscher Schreibschrift"
   (a synonym in the standard references), because the script on the plate could not be identified for certain. Keep?
3. **„Portion" for a packet of light** sets the wording for later chapters (photons, quanta). Confirm as the book-wide
   choice, or prefer „Energieportion" / „Quant" in some places?

## English-source issues

None beyond the translator's note (13.1:123, "further apart" for a distance; US usage prefers "farther"). No error in
physics, numbers or references found.
