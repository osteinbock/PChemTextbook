# German language audit: Chapters 19–27, front/back matter, and global strings

Audit date: 2026-11-23  
German paths below are relative to `translations/de/`; references beginning with `book/` are relative to the repository root.

## Scope and method

This is a read-only audit of the **current** source after the 2026-11-22 language flags and fixes. I did not treat an old flag as current unless I verified the wording and line in the present file. I reviewed:

- all 102 chapter files matching `src/ch19_*.tex` through `src/ch27_*.tex`;
- all six `src/frontmatter_*.tex` files;
- the 31 matching chapter string modules plus `strings/common.py`;
- all four Python files in `backmatter/`, including the generated data-card names, labels, prose, and credits;
- `opchem-de.sty` and the shared user-facing labels it defines;
- the matching English front matter and chapter passages where they establish meaning;
- `spec/stil_de.md`, the relevant termbase rows, the current chapter/frontmatter reports and fixes, and the current whole-book build flags.

That is 108 TeX files (21,247 physical lines), 32 string modules (3,064 lines), four backmatter modules (1,737 lines), and the 175-line German style overlay. `backmatter/strings_data_missing.py` is an extraction/completeness scaffold rather than rendered text: all 155 names, all 245 labels it lists, and all 15 credits have nonblank entries in `strings_data.py`; it is therefore covered as infrastructure but not treated as a second user-facing translation.

The 22 grouped findings below comprise **2 errors and 20 should-fix items**. Marginal stylistic preferences have been omitted. No science review was attempted.

## Actionable findings: Chapters 19–27

### C19-1 — should-fix — `src/ch19_04.tex:249–258`

- **Current German:**

  ```tex
  (Abschnitt~\ref{sec-ch19-diatomics}). Der Mittelwert der beiden Bindungen gleicher Atome beträgt
  \SI{\val{s194-pa-hf-mean}}{\kilo\joule\per\mole}, sodass
  \begin{align*}
    \Delta&=\SI{\val{s194-D0-HF}}{\kilo\joule\per\mole}\\
    &\quad-\SI{\val{s194-pa-hf-mean}}{\kilo\joule\per\mole}\\
    &=\SI{\val{s194-pa-hf-exc}}{\kilo\joule\per\mole}\\
    &=\SI{\val{s194-pa-hf-ev}}{\electronvolt}
  \end{align*}
  ist, mit \SI{\val{s194-eNA}}{\kilo\joule\per\mole} pro Elektronenvolt, und
  $|\chi_\mathrm{F}-\chi_\mathrm{H}|=\val{s194-pa-hf-ev}^{1/2}=\val{s194-pa-hf}$. Der Überschuss ist
  ```

- **Proposed replacement:**

  ```tex
  (Abschnitt~\ref{sec-ch19-diatomics}). Der Mittelwert der beiden Bindungen gleicher Atome beträgt
  \SI{\val{s194-pa-hf-mean}}{\kilo\joule\per\mole}. Damit erhalten wir
  \begin{align*}
    \Delta&=\SI{\val{s194-D0-HF}}{\kilo\joule\per\mole}\\
    &\quad-\SI{\val{s194-pa-hf-mean}}{\kilo\joule\per\mole}\\
    &=\SI{\val{s194-pa-hf-exc}}{\kilo\joule\per\mole}\\
    &=\SI{\val{s194-pa-hf-ev}}{\electronvolt}.
  \end{align*}
  Ein Elektronenvolt entspricht \SI{\val{s194-eNA}}{\kilo\joule\per\mole}; daher gilt
  $|\chi_\mathrm{F}-\chi_\mathrm{H}|=\val{s194-pa-hf-ev}^{1/2}=\val{s194-pa-hf}$. Der Überschuss ist
  ```
- **Rationale:** The finite verb of `sodass ... ist` is delayed across a four-line display, then the sentence resumes with the English-shaped `mit ... pro Elektronenvolt`. This is a genuinely difficult German sentence bracket, not merely a preference. The English at `book/src/ch19_04.tex:238–247` uses the looser English display continuation “so that [display], with ... per electronvolt, and ...”; German needs independent clauses here.

### C26-1 — should-fix — `src/ch26_01.tex:74–80`

- **Current German:**

  ```tex
  Weil das Argument nur Verhältnisse festlegt, ist der Anteil der Kopien im Zustand $i$ gleich dem
  Boltzmann-Faktor dieses Zustands, geteilt durch die Summe aller Boltzmann-Faktoren. Diese Summe,
  \begin{equation}
    Q=\sum_i\mathrm{e}^{-\beta E_i},
    \label{eq-ch26-can-Q}
  \end{equation}
  ist die \term{kanonische Zustandssumme}. Sie ist eine Summe über die Zustände der ganzen Probe, nicht
  ```

- **Proposed replacement:**

  ```tex
  Weil das Argument nur Verhältnisse festlegt, ist der Anteil der Kopien im Zustand $i$ gleich dem
  Boltzmann-Faktor dieses Zustands, geteilt durch die Summe aller Boltzmann-Faktoren. Diese Summe ist
  die \term{kanonische Zustandssumme}:
  \begin{equation}
    Q=\sum_i\mathrm{e}^{-\beta E_i},
    \label{eq-ch26-can-Q}
  \end{equation}
  Sie erstreckt sich über die Zustände der ganzen Probe, nicht
  ```
- **Rationale:** The display splits the elementary clause `Diese Summe ist ...` between subject and finite verb. Defining the term before the display removes the disruptive sentence bracket without changing content.

No other current chapter-text or chapter-string defect met the actionable threshold. In particular, the English technical glosses that remain are marked with `\engl`, proper names/software labels are intentional, and the chapter string modules contain no assigned `TODO` values.

## Actionable findings: Front matter

### FM-1 — should-fix — `src/frontmatter_instructors.tex:17–20`

- **Current German:** `Der Text liegt als \LaTeX{} in ..., eine Datei je Abschnitt, mit den Übungen und Lösungen in eigenen Dateien. ... Die Datenwerte stehen in ..., jeder mit seiner Quelle, die Bilder anderer Urheber in ... mit ihren Lizenzen.`
- **Proposed replacement:** `Der Text liegt im \LaTeX{}-Format unter \path{book/src/} vor, mit einer Datei je Abschnitt und eigenen Dateien für Übungen und Lösungen. Keine Zahl im Text ist von Hand getippt. Die Datenwerte stehen jeweils mit ihrer Quelle in \path{book/registry/data.json}; die Bilder anderer Urheber stehen mit ihren Lizenzen in \path{book/registry/images.json}.`
- **Rationale:** The first sentence uses a loose English apposition; the last joins two independent locative statements by commas and omits the second verb. The result is translationese and syntactically hard to parse.

### FM-2 — should-fix — `src/frontmatter_instructors.tex:47–50`

- **Current German:** `fünf Prüfer lasen den Entwurf dann unabhängig voneinander, auf Fachinhalt, Zahlen, Stil, Didaktik und den Build; ein Redakteur entschied über ihre Befunde`
- **Proposed replacement:** `fünf Prüfer prüften den Entwurf dann unabhängig voneinander auf Fachinhalt, Zahlen, Stil, Didaktik und den Build; ein Redakteur entschied, wie mit ihren Befunden umzugehen war`
- **Rationale:** German does not use `einen Entwurf auf etwas lesen`; the comma before `auf` does not repair the construction. One also decides how to handle findings, not normally “über Befunde”.

### FM-3 — should-fix — `src/frontmatter_preface.tex:68–69`

- **Current German:** `Fünf unabhängige Prüfer lasen jeden Entwurf auf Fachinhalt, Zahlen, Stil, Didaktik und den technischen Build. Ein Redakteur entschied dann über ihre Befunde.`
- **Proposed replacement:** `Fünf unabhängige Prüfer prüften jeden Entwurf auf Fachinhalt, Zahlen, Stil, Didaktik und den technischen Build. Ein Redakteur entschied dann, wie mit ihren Befunden umzugehen war.`
- **Rationale:** This repeats the nonidiomatic construction in FM-2 and should be corrected in parallel.

### FM-4 — should-fix — `src/frontmatter_instructors.tex:60–61`

- **Current German:** `Prüfer melden; nur der Redakteur ändert den Text.`
- **Proposed replacement:** `Prüfer melden ihre Befunde; nur der Redakteur ändert den Text.`
- **Rationale:** Unlike English “Checkers report”, bare `Prüfer melden` is incomplete in this sense; German expects an object or `sich`.

### FM-5 — should-fix — `src/frontmatter_instructors.tex:79–81`

- **Current German:** `wenn Sie dieses Buch nennen, auf die Lizenz verlinken und Ihre Änderungen angeben.`
- **Proposed replacement:** `sofern Sie angemessene Urheber- und Rechteangaben zu diesem Buch machen, auf die Lizenz verlinken und Ihre Änderungen angeben.`
- **Rationale:** `ein Buch nennen` means merely to mention/name it and does not idiomatically express the English licensing instruction “credit this book”.

### FM-6 — should-fix — `src/frontmatter_preface.tex:43–44`

- **Current German:** `enden mit einer ähnlichen Aufgabe, die Sie selbst versuchen können.`
- **Proposed replacement:** `enden mit einer ähnlichen Aufgabe, die Sie selbst bearbeiten können.`
- **Rationale:** One can `sich an einer Aufgabe versuchen`, but not idiomatically `eine Aufgabe versuchen`; `bearbeiten` is the normal textbook collocation.

### FM-7 — should-fix — `src/frontmatter_preface.tex:46–47`

- **Current German:** `Kästen Aus der Praxis verbinden die Physik mit Labor, Medizin und Industrie, während ein Rückblick ein Stück ihrer Geschichte erzählt.`
- **Proposed replacement:** `Kästen \emph{Aus der Praxis} verbinden die Physik mit Labor, Medizin und Industrie, während ein \emph{Rückblick} ein Stück der Fachgeschichte erzählt.`
- **Rationale:** The feminine pronoun `ihrer` can refer to `Physik`, `Medizin`, or `Industrie` and attaches most naturally to the nearest feminine noun. English says “A look back tells a piece of **its** history”, where “its” refers to the subject/physics. The German needs an unambiguous referent.

### FM-8 — should-fix — `src/frontmatter_preface.tex:89–93`

- **Current German:** `Die Quelldateien, ... sind alle offen, damit andere ... auf seiner Grundlage ein eigenes beginnen können.`
- **Proposed replacement:** `Die Quelldateien, das Datenregister, die Skripte und die Regeldateien, nach denen die Agenten arbeiteten, sind sämtlich frei zugänglich, damit andere das Buch verbessern, um ausgelassene Themen erweitern oder darauf aufbauend ein eigenes Buch beginnen können.`
- **Rationale:** `Dateien sind offen` is an English calque in this context, and the ellipsis `ein eigenes` leaves the key noun unstated in an already long coordination.

### FM-9 — should-fix — `src/frontmatter_preface.tex:100–102`

- **Current German:** `Jedes Kapitel durchlief eine unabhängige Sprachprüfung und die Prüfungen des Builds auf Barrierefreiheit, Zahlen und Satz.`
- **Proposed replacement:** `Jedes Kapitel durchlief eine unabhängige Sprachprüfung sowie Build-Prüfungen zu Barrierefreiheit, Zahlen und Drucksatz.`
- **Rationale:** `Prüfungen des Builds` suggests that the build is being examined, while `Satz` can mean a sentence rather than typesetting. The proposal names the intended checks unambiguously.

## Actionable findings: Backmatter and generated strings

### BM-1 — should-fix — `backmatter/strings_back.py:15`

- **Current German:** `Jede Zeile liest sich als Gleichung:`
- **Proposed replacement:** `Jede Zeile ist als Gleichung zu lesen:`
- **Rationale:** `liest sich als` is a direct calque of English “reads as”; German uses `ist ... zu lesen` here.

### BM-2 — should-fix — `backmatter/strings_back.py:140–142`

- **Current German:** `dem Datenregister des Buches, derselben Datei, die die Rechnungen lesen`
- **Proposed replacement:** `dem Datenregister des Buches, derselben Datei, die von den Rechenskripten eingelesen wird`
- **Rationale:** In German, calculations do not “read” a file; programs/scripts read it in. The current wording exposes the English “the same file the calculations read”.

### BM-3 — error — `backmatter/strings_back.py:142–144`

- **Current German:** `ausgewertete Referenzdaten, etwa Stoffeigenschaften von Fluiden, die aus an viele Experimente angepassten Referenzgleichungen berechnet sind.`
- **Proposed replacement:** `empfohlene Referenzdaten, etwa aus Referenzgleichungen berechnete Stoffeigenschaften von Fluiden; die Gleichungen sind an zahlreiche Experimente angepasst.`
- **Rationale:** The locked termbase maps English “evaluated (data, value, expression)” to `empfohlen`, not `ausgewertet`. In addition, the current relative clause can grammatically modify `Fluiden` rather than `Stoffeigenschaften`. The English source is “evaluated reference data, such as fluid properties computed from reference equations fitted to many experiments.”

### BM-4 — should-fix — `backmatter/strings_back.py:159–160`

- **Current German:** `Diese Tabellen stellen die Werte der Karten nebeneinander, die am häufigsten verglichen werden.`
- **Proposed replacement:** `Diese Tabellen stellen die am häufigsten miteinander verglichenen Werte der Karten nebeneinander.`
- **Rationale:** By position, `die am häufigsten verglichen werden` most readily modifies `Karten`, whereas the English says the **values** are most often compared. Fronting the modifier removes the misleading attachment.

### BM-5 — should-fix — `backmatter/strings_back.py:174–179`

- **Current German:** `Standarddruck ...; Ionen in wässriger Lösung nach der Konvention, dass H$^{+}$(aq) die Bildungsenthalpie und die Entropie null hat.`
- **Proposed replacement:** `Standarddruck $p^\circ=\SI{1}{\bar}$; für Ionen in wässriger Lösung gilt die Konvention, dass Bildungsenthalpie und Entropie von H$^{+}$(aq) gleich null gesetzt werden.`
- **Rationale:** The current semicolon is followed by a fragment, and `eine Größe null haben` is not idiomatic German. The proposal states the convention directly.

### BM-6 — should-fix — `backmatter/strings_back.py:192–195`

- **Current German:** `auf der Ein-Bar-Basis des Buches`
- **Proposed replacement:** `bei dem im Buch verwendeten Standarddruck von \SI{1}{\bar}`
- **Rationale:** `Ein-Bar-Basis` is an English compound calque (“one-bar basis”). German normally states the pressure condition.

### BM-7 — error — `backmatter/strings_data.py:90`

- **Current German:** `"Eisen, alpha"`
- **Proposed replacement:** `"α-Eisen"`
- **Rationale:** `alpha` is residual English/spelled-out Greek in a rendered German card title. The same file correctly uses `α-D-Glucose` and `β-Carotin`, and `α-Eisen` is the normal German phase name. English key: `iron, alpha`.

### BM-8 — should-fix — `backmatter/strings_data.py:75, 93, 96–98, 100, 103, 112, 117, 122, 128`

- **Current German and proposed replacements:**

  - line 75: `Chlorid-Ion` → `Chloridion`
  - line 93: `Wasserstoff-Ion` → `Wasserstoffion`
  - line 96: `Hydroxid-Ion` → `Hydroxidion`
  - line 97: `Hydrogenphosphat-Ion` → `Hydrogenphosphation`
  - line 98: `Hydrogensulfat-Ion` → `Hydrogensulfation`
  - line 100: `Wasserstoff-Molekülion, Diwasserstoff-Kation` → `Wasserstoffmolekülion, Diwasserstoffkation`
  - line 103: `Dihydrogenphosphat-Ion` → `Dihydrogenphosphation`
  - line 112: `Kalium-Ion` → `Kaliumion`
  - line 117: `Permanganat-Ion` → `Permanganation`
  - line 122: `Distickstoff-Kation` → `Distickstoffkation`
  - line 128: `Disauerstoff-Kation` → `Disauerstoffkation`

- **Rationale:** These are ordinary German Fachwort compounds, which the house style writes together. The chapter text already uses forms such as `Wasserstoffion`, `Chloridion`, `Hydroxidion`, and `Kaliumion`. Hyphens in names containing oxidation-state parentheses (`Kupfer(II)-Ion`, etc.) are a separate, justified case and are not flagged.

### BM-9 — should-fix — `backmatter/strings_data.py:376`

- **Current German:** `Spin-Bahn-Kopplungskonstante (Grundzustand, {0})`
- **Proposed replacement:** `Spin-Bahn-Konstante (Grundzustand, {0})`
- **Rationale:** The locked termbase distinguishes `Spin-Bahn-Kopplung` from the `Spin-Bahn-Konstante`; the current label blends the two and conflicts with Chapter 17.

### BM-10 — should-fix — `backmatter/strings_data.py:381–386`

- **Current German:** three occurrences of `Ortho-para-Umwandlung`
- **Proposed replacement:** `Ortho-Para-Umwandlung` in all three labels.
- **Rationale:** The two coordinated nominal combining forms take parallel capitalization. The current chapter text uses `Ortho-Para-Umwandlung` (`src/ch25_03_practice.tex:37`, `src/ch25_04.tex:473`).

### BM-11 — should-fix — `backmatter/strings_data.py:479–480`

- **Current German:** `Sättigungskorrelation für gelösten Sauerstoff (Süßwasser unter Luft, {0}~atm, {1}--{2})`
- **Proposed replacement:** `Sättigungskorrelation für gelösten Sauerstoff (Süßwasser im Gleichgewicht mit Luft bei {0}~atm, {1}--{2})`
- **Rationale:** `Süßwasser unter Luft` is not idiomatic and inadequately conveys the saturation condition. English source: “fresh water under air”.

## Deliberate open decisions and implementation issues — not counted as defects

The following current forms were already identified as editorial, layout, termbase-scope, or tooling choices. They should not be silently “corrected” as if they were objective errors:

- **Whole-book B21:** the generated `Quellen` pages retain English locator/source notes beyond the citation titles (`checks/book_build_flags.md:112–119`). The stated OS choice is either to translate those notes or to add a German notice that they remain in English.
- **Whole-book B23:** `Effizienz` for FRET transfer efficiency and `Flasche` for a gas cylinder are correct in context; the overbroad forbidden-form triggers in the termbase need narrower scope (`checks/book_build_flags.md:125–130`). There is no source-language defect at those occurrences.
- **Front matter:** `src/frontmatter_preface.tex:63–65` says titles were checked against commercial books although the German titles were newly formulated; whether to commission a German-title comparison or qualify the sentence is an editorial/content decision. Likewise, whether to add German-source paths to `src/frontmatter_instructors.tex` and how the German title/translation line should relate to the English DOI (`src/frontmatter_copyright.tex:23–27`) were already left to OS.
- **Chapter 19:** `frontal` for axial overlap (`src/ch19_01.tex:309`) remains an explicit terminology choice, not an error.
- **Chapter 20:** figure labels `freies Paar` in `strings/ch20_01.py:11–12` deliberately abbreviate the locked `freies Elektronenpaar` for available width.
- **Chapter 21:** the compact table heading `Linear, Rotationen` at `src/ch21_02.tex:214, 244` is an acknowledged layout/editorial choice; `Lineare Funktionen, Rotationen` is clearer if it fits.
- **Chapter 22:** `Fingerprint-Bereich` (`src/ch22_05.tex:307`) and `bemaltes Bienenstockbrett` (`src/ch22_04.tex:430`) remain weak-evidence terminology choices, not objective defects.
- **Chapter 23:** `radiativ` beside `strahlungslos` (`src/ch23_02.tex:157, 182, 193, 204, 208, 214`) and `Geschwindigkeitsgleichungen` rather than field-specific `Ratengleichungen` (`src/ch23_03.tex:54`) are recorded editorial choices.
- **Chapter 24/backmatter:** `Relaxationsrate` (`src/ch24_03.tex:351`, `src/ch24_03_solutions.tex:51`, `backmatter/strings_data.py:445–446`) is the usual NMR term but conflicts with the broad “never Rate” house rule; it needs a scoped exception, not a local rewrite.
- **Chapter 25:** `Multiplikationsregel` (`src/ch25_01.tex:30, 320`; `src/ch25_02.tex:381`; `src/ch25_03.tex:42`) versus Chapter 4’s `Abzählregel` awaits a book-wide choice. Configuration tuples inserted by `\val` still print commas (for example `src/ch25_01.tex:71, 122–131` and `src/ch25_01_solutions.tex:24–29`); rendering them as `(7; 3)` needs German value-format tooling, not manual prose edits.
- **Chapter 27:** the text now bridges `aktivierter Komplex` to `Übergangszustand` at `src/ch27_01.tex:21`; retaining that working term is deliberate. The broader `statistische Mechanik`/`statistische Thermodynamik` naming choice also remains editorial.

## Recurring patterns and clean areas

- The few remaining chapter-level problems are sentence-bracket problems around displayed equations. The old chapter flags otherwise appear to have been applied correctly.
- The front/back findings chiefly come from English syntax transferred too closely: `liest sich als`, calculations that “read” a file, `Süßwasser unter Luft`, `Ein-Bar-Basis`, and long clauses resumed after a display.
- Generated data-card strings show a smaller consistency cluster: compounds with `Ion/Kation`, one residual `alpha`, `Ortho-Para` capitalization, and one locked Spin-Bahn term.
- I found no actionable defect in `src/frontmatter_title.tex`, `src/frontmatter_authors.tex`, `src/frontmatter_version.tex`, `strings/common.py`, or the user-facing labels in `opchem-de.sty`.
- I found no unmarked residual English in Chapters 19–27. Remaining English in credits consists of work titles, license names/text quoted as published, identifiers, or the deliberately open B21 source notes.

