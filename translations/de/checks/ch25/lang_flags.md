# Language and science flags: German Chapter 25 (Zustandssummen)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
claude-opus-5-5, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md`.

Read in full: `translations/de/spec/stil_de.md`, `translations/de/agents/translator_de.md` (including the v1.1/v1.2
rules), `translations/de/checks/os_items_full.md`, `translations/de/checks/lang_flags.md` (pilot), the term base
sections A, E, G and the Part V rows (`translations/de/spec/termbase_de_book.md`), CLAUDE.md rules 1–4.
Compared paragraph by paragraph: `book/src/ch25_opener.tex`, `ch25_01.tex` … `ch25_04.tex` with their `_practice`
and `_solutions` files against `translations/de/src/` (same names); figure strings `translations/de/strings/ch25_01.py`
… `ch25_04.py`; printed text of `translations/de/de_ch25_tr.pdf` (pdftotext). Translator's notes, new terms, titles
and English issues in `translations/de/checks/ch25/`.

Line numbers refer to the German files in `translations/de/src/` unless another file is named. Severity:
**error** (wrong, or prints wrong), **should-fix** (a native editor would change it), **suggestion** (editor's choice).

## Mechanical results

- Counts per file pair (13 pairs) of `\label`, `\ref`, `\eqref`, `\val` keys, `\begin{…}`, `\item`, `\term`,
  `\includegraphics`: identical multisets, and labels, environments and references in the same order. No missing or
  added equation, figure, table, box, practice item or challenge.
- No typed decimal point in German text or math; the only English word found is the proper name "National Bureau of
  Standards" (ch25_04.tex:380). No "du", no "Sie" in running text; „Jetzt Sie", „Ergebnis", „Mathe-Hinweis", box
  names as in stil_de.md §5.
- `collisions_de.py` on the PDF: one candidate (line 550, "298 K: 0,701 %"), a two-line figure label in Figure 25.two
  with a colon between unit and number: false hit. My own scan of the sources for formula–formula, formula–number and
  "Gl. n"–formula contacts found only the deliberate `${}=…$` continuations of split equations, as in the English.
- **Closing quotation marks:** all seven closing marks in this chapter are ASCII `"` instead of U+201C “. With babel
  `ngerman` the `"` is a shorthand and eats the next character: the PDF prints „Quantengrößeëines" (25.3),
  „effektiv”hat (25.2) and the same lost space after „Jetzt Sie". These are the only ASCII closing quotes in the whole
  German source tree. Flag L1.
- Term base: Zustandssumme (with engl. *partition function* once), Entartung, Besetzung, statistisches Gewicht (with
  engl. *weight* once), thermische Wellenlänge (with De-Broglie form once), Symmetriezahl, Ortho-/Parawasserstoff,
  Schottky-Wärmekapazität (Schottky-Anomalie once), Gleichverteilungssatz, Adiabatenexponent, Valenz- und
  Deformationsschwingung, asymmetrischer Kreisel, Normalsiedepunkt used as locked throughout. §4a: ΔS_Umg, W_Umg, Θ_R,
  Θ_V kept as the table says; the new N_o/N_u follows E_o/E_u.

## Flags

### L1
- **Where:** ch25_01.tex:92; ch25_02.tex:107; ch25_03.tex:15; ch25_03.tex:475; ch25_04.tex:289; ch25_04.tex:302;
  ch25_04_practice.tex:23
- **Severity:** error
- **Now / Proposed** (seven replacements; in each, the only change is ASCII `"` to “):
  - ch25_01.tex: **Now:** `„$N$ Fakultät", das` **Proposed:** `„$N$ Fakultät“, das`
  - ch25_02.tex: **Now:** `Das Wort „effektiv" hat` **Proposed:** `Das Wort „effektiv“ hat`
  - ch25_03.tex: **Now:** `der „Quantengröße" eines` **Proposed:** `der „Quantengröße“ eines`
  - ch25_03.tex: **Now:** `„Liquefied hydrogen, flammable gas" (verflüssigter` **Proposed:** `„Liquefied hydrogen, flammable gas“ (verflüssigter`
  - ch25_04.tex: **Now:** `mehr Energie aufnehmen",` **Proposed:** `mehr Energie aufnehmen“,`
  - ch25_04.tex: **Now:** `den das „Jetzt Sie" unten` **Proposed:** `den das „Jetzt Sie“ unten`
  - ch25_04_practice.tex: **Now:** `aus dem „Jetzt Sie" in Beispiel` **Proposed:** `aus dem „Jetzt Sie“ in Beispiel`
- **Reason:** stil_de.md §2 requires U+201C; the babel shorthand turns `"e` into ë and swallows the space after the
  quote in print.

### L2
- **Where:** ch25_01.tex:169
- **Severity:** should-fix
- **Now:** beide Konfigurationen unterliegen dem Kompromiss
- **Proposed:** beide Konfigurationen haben ein kleineres Gewicht als der Kompromiss
- **Reason:** „einer Sache unterliegen" is first read as "to be subject to"; the English says both lose to the
  compromise.

### L3
- **Where:** ch25_02.tex:127
- **Severity:** should-fix
- **Now:** und ${}^{2}\mathrm{P}_{1/2}$, gemessen
- **Proposed:** und ${}^{2}\mathrm{P}_{1/2}$, laut Messung
- **Reason:** „gemessen 882 cm⁻¹ darüber" is a calque of "measured 882 cm⁻¹ above it"; German puts the source of the
  value as „laut Messung".

### L4
- **Where:** ch25_01_solutions.tex:154 (V25.2 d)
- **Severity:** should-fix
- **Now:** von einigen zehn bis einigen hundert
- **Proposed:** von einigen Dutzend bis einigen Hundert
- **Reason:** „einigen zehn" is not German for "tens".

### L5
- **Where:** ch25_02_solutions.tex:122 (V25.3 c)
- **Severity:** should-fix
- **Now:** und unter den adiabatischen
- **Proposed:** und unter der adiabatischen Flammentemperatur von
- **Reason:** An adjective before a bare value with unit („unter den adiabatischen 2230 K") has no noun; the English
  ellipsis does not carry over.

### L6
- **Where:** ch25_03_practice.tex:63 (V25.6 a)
- **Severity:** should-fix
- **Now:** Nennen Sie die Form mit dem größeren Spingewicht Orthodeuterium, geben Sie
- **Proposed:** Bezeichnen Sie die Form mit dem größeren Spingewicht als Orthodeuterium, geben Sie
- **Reason:** In an exercise „Nennen Sie …" reads as the task "state the form", and „Orthodeuterium" then dangles;
  the English defines a name.

### L7
- **Where:** ch25_04.tex:264 (caption of Figure 25.n2)
- **Severity:** should-fix
- **Now:** ohne Kernspingewichte summiert, die nur unterhalb
- **Proposed:** ohne die Kernspingewichte summiert, da diese nur unterhalb
- **Reason:** The relative clause can attach to „Niveaus" and then says that the levels matter only below the boiling
  point; the English says the spin weights do.

### L8
- **Where:** ch25_04.tex:364
- **Severity:** should-fix
- **Now:** wie drei unabhängige Oszillatoren einer
- **Proposed:** wie drei unabhängige Oszillatoren mit ein und derselben
- **Reason:** „Oszillatoren einer Frequenz" reads as "of some frequency"; the Einstein model's point is one common
  frequency (the next sentence says „Modell mit einer einzigen Frequenz").

### L9
- **Where:** ch25_04_solutions.tex:100 (V25.4 c)
- **Severity:** should-fix
- **Now:** Die Schwingungswellenzahl fällt mit der reduzierten Masse und steigt mit der Kraftkonstante
- **Proposed:** Die Schwingungswellenzahl nimmt mit wachsender reduzierter Masse ab und mit wachsender Kraftkonstante zu
- **Reason:** „fällt mit X" also reads "falls together with X", the opposite direction; the German must state it.

## Suggestions

### L10
- **Where:** ch25_03_solutions.tex:16 and 17 (Ü25.13)
- **Severity:** suggestion
- **Now / Proposed** (two replacements):
  - **Now:** `zählt also überall, wo es` **Proposed:** `ist also überall wichtig, wo es`
  - **Now:** `und das zählt nur, wo Atome` **Proposed:** `und das spielt nur eine Rolle, wo Atome`
- **Reason:** „zählen" for "matter" is an anglicism.

### L11
- **Where:** ch25_04.tex:19
- **Severity:** suggestion
- **Now:** gab David Dennison die richtige Behandlung
- **Proposed:** lieferte David Dennison die richtige Beschreibung
- **Reason:** „eine Behandlung geben" is a calque of "gave the treatment".

### L12
- **Where:** ch25_04.tex:285 (Common misconception)
- **Severity:** suggestion
- **Now:** während die Boltzmann-Verteilung sie wenige auf einmal hebt
- **Proposed:** während die Boltzmann-Verteilung sie nach und nach hebt, jeweils nur wenige
- **Reason:** „wenige auf einmal" as an adverbial is a literal "a few at a time".

### L13
- **Where:** ch25_02.tex:242
- **Severity:** suggestion
- **Now:** Bahnbewegung seiner Elektronen um die Achse in beiden Richtungen umlaufen kann
- **Proposed:** Bahnbewegung seiner Elektronen um die Achse in beiden Richtungen erfolgen kann
- **Reason:** A motion does not „umlaufen"; electrons do.

### L14
- **Where:** ch25_02.tex:274
- **Severity:** suggestion
- **Now:** auf vier Stellen wollen
- **Proposed:** auf vier Stellen brauchen
- **Reason:** „wollen" is colloquial for "want … to four figures" in a textbook.

## Counts

| Severity | Count |
| --- | --- |
| error | 1 (seven places) |
| should-fix | 8 |
| suggestion | 5 |
| **total** | **14** |

## Translator's notes, new terms and titles

- **Notes 1–10:** all accepted. W_Umg (D17 analogy) and N_o/N_u (E_o/E_u analogy) are right; „Konfiguration größten
  Gewichts", „wird mit dem Faktor … multipliziert" / „schrumpft auf das …-Fache" (the German avoids the sign
  ambiguity of „sinkt um den Faktor 0,355"), „Ergebnis:", the merged Schottky gloss, the quoted English sign, the
  spaced tick labels, „in der Luft um uns herum" and „Normalwasserstoff" all read correctly. Note 8 is a tool issue
  (`numbers_de.py` exempts `x=2.9` in the English but not `x=2{,}9` in the German); the German is correct.
- **New terms (14):** all acceptable. Normalwasserstoff, Ortho-/Paradeuterium, Spingewicht, eigentliche Drehung,
  geometrische Reihe, thermische Energie, Kugeltank and „C_p,m im idealen Gaszustand" are standard;
  Zwei-Niveau-Wärmekapazität, Multiplizität (dice) and „halbe Drehung" are plain and clear; „Rotationskonstante im
  Gleichgewichtsabstand" is a description, fine. Multiplikationsregel: see item 1 for OS.
- **Titles (37):** short noun groups as stil_de.md §5a asks; standard names („Die Boltzmann-Verteilung", „Translation
  und Rotation", „Symmetriezahlen") are allowed. No change needed. The 25.3 example title rightly drops the English
  question form.

## Verdict

The German carries the physics of the English without loss: signs, limits, directions of change and conditions match
in all four sections, the practice items and the solutions, and the translator handled the one real trap of this
chapter ("falls by a factor below 1") better than the English. The one error is mechanical: ASCII closing quotes that
babel turns into misprints in seven places. The eight should-fix items are local wording (a calque, two ambiguous
attachments, two ellipses, one unclear task); after them a German lecturer would accept the chapter as written in
German.

## For OS

1. **„Multiplikationsregel" (25.1 twice, 25.2, 25.3) for the rule of the first Math note of 4.1**, which the German
   Chapter 4 calls „Abzählregel" (the English: "counting rule" in 4.1, "multiplication rule" in Ch. 25). Unify on
   „Abzählregel" in Ch. 25? Left as the translator wrote it.
2. **Configuration tuples "(4, 2, 1)", "(7, 3)"** in text, captions and alt texts: with decimal commas a reader may
   pause at "(7, 3)". Semicolons as in os_items item 7 ("(7; 3)") would need a German value format for the
   `s251-…-c*` keys. Left as is.
3. **Add W_Umg and N_o/N_u to the stil_de.md §4a table** (translator's note 1); I agree with both.
4. **`tools/numbers_de.py`** false positive on `x=2{,}9` (translator's note 8): a tool fix, no text change.

## English-source issues

1. "falls by the factor exp(−Δε/k_BT)" (ch25_01.tex:16–17, 279; ch25_02.tex:273–275, 295; s252-fig2-long): with a
   factor below 1, "falls by" literally means division; "is multiplied by" would be exact (translator's issue 1;
   suggestion only).
2. Ch. 25 calls the rule of the 4.1 Math note "the multiplication rule of Section 4.1" (ch25_01.tex:27, 295;
   ch25_02.tex:358; ch25_03.tex:40); Section 4.1 itself never names it so and later says "the counting rule"
   (ch04_01.tex:276).
