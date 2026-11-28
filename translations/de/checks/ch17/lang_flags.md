# Language and science flags: German Chapter 17 (Atome mit einem Elektron)

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5), 2026-11-22.
Read in full: `translations/de/agents/checker_lang_de.md`, `translations/de/spec/stil_de.md`,
`translations/de/spec/termbase_de_book.md`, `translations/de/agents/translator_de.md` (incl. the v1.1/v1.2 book-wide
rules), `translations/de/checks/os_items_full.md`, the pilot flags `translations/de/checks/lang_flags.md`, CLAUDE.md
rules 1–4. Compared paragraph by paragraph: `book/src/ch17_opener.tex`, `ch17_01.tex` … `ch17_03.tex` with
`_practice` and `_solutions` against the same names in `translations/de/src/`; the figure strings
`translations/de/strings/ch17_01.py` … `ch17_03.py` (against the English templates in `book/compute/ch17/`); the
printed text of `translations/de/de_ch17.pdf` (pdftotext, UTF-8); the translator's `notes.md`, `terms_new.md`,
`titles.md`, `english_issues.md` in this folder.

Line numbers refer to the German files in `translations/de/src/`. Severity: **error** (wrong, or reads as wrong
physics), **should-fix** (a German chemist would change it), **suggestion** (editor's choice). Where a Now text
contains a line break, it is shown in a code block exactly as in the file (line break included, no leading spaces
unless shown).

## Mechanical results

- **Collision net** (`python -I translations/de/tools/collisions_de.py translations/de/de_ch17.pdf`): 5 candidates, all
  false hits: three are the arrow labels of Figure 17.2a ("121,6 nm 102,6 nm 97,3 nm", "656,5 nm …"), one is the
  orbital labels of Figure 17.5 ("1s 2s 2p 3s 3p 3d"), one is the numerator and denominator of the displayed fraction
  in 17.3 ("109 737,32 cm−1" over "137,0362² × 16"). Reading every sentence with math found no formula–formula or
  formula–number collision in running text; the translator inserted words where needed ("genau $2l+1$", "den Wert",
  "die Wellenlänge").
- **Counts** (script): `\label`, `\ref`, `\eqref`, `\val`, `\begin{…}`, `\term`, `\index`, `\practiceitem`,
  `\challengeitem`, `\solution`, `\step` are identical in all ten files. Labels, refs and environments are in the
  English order; `\val` order differs only by word order in `ch17_02_solutions.tex` and `ch17_03.tex` (same keys).
- No decimal point in German text or math (only `\tabcolsep{4.5pt}`, code). No "du", no "Sie" in running text,
  „…" quotes throughout, box names per §5, decimal commas in figure strings and alt texts.
- §4a: $r_\mathrm{w}$ (for $r_\mathrm{mp}$), $E_\mathrm{SB}$, $\lambda_\mathrm{ber}$, $\lambda_\mathrm{gem}$ used
  consistently in text, tables, items and solutions. §3b glosses: *boundary surface* (17.2) and *spin–orbit
  coupling* (17.3), as the candidate list says. Term base: locked forms used throughout (Bohrscher Radius,
  Hauptquantenzahl, Bahndrehimpulsquantenzahl with „Nebenquantenzahl" once, Isofläche, Richtungsquantelung,
  Spin-Bahn-Kopplung, Termsymbol, Feinstrukturkonstante, „von NIST empfohlen" for *evaluated*, „Man meint leicht"
  for *tempting to think*, „bleibt … hinter … zurück", „kürzt sich weg", „Energienullpunkt").
- Word values hard-coded in long-description templates („die ersten sieben" in `s171-f2-long`) follow the pilot's
  practice (`strings/ch10_04.py`); not flagged.

## Flags

### L1
- **Where:** ch17_03.tex:161
- **Severity:** error
- **Now:** „Eine halbzahlige Quantenzahl kann eine Bahnbewegung nicht hervorbringen."
- **Proposed:** „Eine Bahnbewegung kann keine halbzahlige Quantenzahl hervorbringen."
- **Reason:** Both nouns are feminine, so case does not mark the subject; a reader takes the first as subject and reads "a half-integer quantum number cannot produce orbital motion", the reverse of the English.

### L2
- **Where:** ch17_01.tex:432, 537–539; ch17_01_solutions.tex:66; ch17_03.tex:18
- **Severity:** should-fix
- **Now (a), ch17_01.tex:** „lässt die Relativität und den Spin des Elektrons"
- **Proposed (a):** „lässt relativistische Effekte und den Spin des Elektrons"
- **Now (b), ch17_01.tex:**
  ```
  Die
  Relativität würde ein solches Wachstum hervorrufen
  ```
- **Proposed (b):**
  ```
  Relativistische Effekte würden ein solches Wachstum hervorrufen
  ```
- **Now (c), ch17_01.tex:** „und sie ist wahrscheinlich die Hauptursache des Rests."
- **Proposed (c):** „und sie sind wahrscheinlich die Hauptursache des Rests."
- **Now (d), ch17_01_solutions.tex:** „wahrscheinlich die Relativität, die hier größer ist"
- **Proposed (d):** „wahrscheinlich die relativistische Korrektur, die hier größer ist"
- **Now (e), ch17_03.tex:** „noch die Relativität enthält."
- **Proposed (e):** „noch relativistische Effekte enthält."
- **Reason:** "Relativity" in the sense of relativistic corrections is „relativistische Effekte" in German lecture notes (RWTH, Bielefeld, TU Dortmund scripts on the fine structure); „die Relativität" alone is a calque. (b) and (c) go together.

### L3
- **Where:** ch17_01_solutions.tex:164 (V17.x series, part b)
- **Severity:** should-fix
- **Now:** „ist die Infrarotlinie aus \ref{chl-ch13-dis-infrared}, die sie in Luft vorhergesagt hat)"
- **Proposed:** „ist die Infrarotlinie, die \ref{chl-ch13-dis-infrared} in Luft vorhergesagt hat)"
- **Reason:** The relative pronoun attaches to „Infrarotlinie", so the line "predicted itself"; in the English the earlier challenge predicted the line.

### L4
- **Where:** ch17_03_practice.tex:51–52 (Ü transitions, part c)
- **Severity:** should-fix
- **Now:** „(c)~Wie weit liegen die beiden Linien von den 3d-Niveaus,"
- **Proposed:** „(c)~Wie weit liegen die beiden Linien, die von den 3d-Niveaus ausgehen und"
- **Reason:** „die auf 3p … enden" attaches to „3d-Niveaus" (levels do not end on a level); the lines do. With the fix the sentence reads „… Linien, die von den 3d-Niveaus ausgehen und die auf 3p ²P₃/₂ enden, in der Wellenlänge auseinander?"

### L5
- **Where:** ch17_02.tex:72–78
- **Severity:** should-fix
- **Now (a):**
  ```
  Das 1s-Elektron wird am
  wahrscheinlichsten im Abstand
  ```
- **Proposed (a):**
  ```
  Der wahrscheinlichste Abstand des 1s-Elektrons ist also
  ```
- **Now (b):** „r_\mathrm{w}=\frac{a_0}{Z}"
- **Proposed (b):** „r_\mathrm{w}=\frac{a_0}{Z}."
- **Now (c):**
  ```
  \end{equation}
  angetroffen.
  ```
- **Proposed (c):**
  ```
  \end{equation}
  ```
- **Reason:** The participle „angetroffen." stands alone after the display (stil_de.md §3a: no verb spanning a displayed equation). Apply (a)–(c) together.

### L6
- **Where:** ch17_03.tex:244–250
- **Severity:** should-fix
- **Now (a):** „eines Elektrons nimmt die Werte"
- **Proposed (a):** „eines Elektrons hat die Werte"
- **Now (b):** „j&=\tfrac{1}{2}\quad(l=0)"
- **Proposed (b):** „j&=\tfrac{1}{2}\quad(l=0)."
- **Now (c):**
  ```
  \end{align}
  an.
  ```
- **Proposed (c):**
  ```
  \end{align}
  ```
- **Reason:** The separable verb „nimmt … an" spans Eq. 17.x and leaves „an." alone on the next line (§3a). Apply (a)–(c) together.

### L7
- **Where:** ch17_02.tex:37
- **Severity:** should-fix
- **Now:** „Um zu fragen, wie weit"
- **Proposed:** „Um herauszufinden, wie weit"
- **Reason:** "To ask how far …, we add up" is a calque; in German one does not add probabilities "in order to ask".

### L8
- **Where:** ch17_02.tex:458
- **Severity:** should-fix
- **Now:** „Orbitalen ist ein Tausch."
- **Proposed:** „Orbitalen ist eine Abwägung."
- **Reason:** "is a trade" (trade-off) is not „ein Tausch" (an exchange of goods).

### L9
- **Where:** ch17_03.tex:475
- **Severity:** should-fix
- **Now:** „zeigen die Regel bei der Arbeit."
- **Proposed:** „zeigen, wie die Regel wirkt."
- **Reason:** "the rule at work" rendered literally; a rule does not work at a job in German.

### L10
- **Where:** ch17_01_solutions.tex:107–108 (V17.x laplacian, part b)
- **Severity:** should-fix
- **Now (a):** „Die Produktregel nimmt nacheinander die drei Faktoren"
- **Proposed (a):** „Die Produktregel leitet nacheinander die drei Faktoren"
- **Now (b):** „und $f'$ vor."
- **Proposed (b):** „und $f'$ ab."
- **Reason:** „Faktoren vornehmen" is not German for "takes the factors in turn"; the product rule differentiates them in turn.

### L11
- **Where:** ch17_01_solutions.tex:64 (Ü lithium, part b)
- **Severity:** should-fix
- **Now:** „zwar mehrfach so schwer wie das"
- **Proposed:** „zwar um ein Vielfaches schwerer als das"
- **Reason:** „mehrfach" means "repeatedly"; "several times heavier" is „um ein Vielfaches schwerer".

### L12
- **Where:** ch17_01.tex:45–46
- **Severity:** should-fix
- **Now:**
  ```
  macht $\mu$ nur wenig kleiner, beim Wasserstoff zur
  reduzierten Masse
  ```
- **Proposed:**
  ```
  verkleinert $\mu$ nur wenig, beim Wasserstoff auf die reduzierte Masse
  ```
- **Reason:** „macht … kleiner, … zur reduzierten Masse" has no verb that governs „zur"; the sentence does not parse.

### L13
- **Where:** ch17_03.tex:65; ch17_03.tex:100 (long description of Figure 17.7)
- **Severity:** should-fix
- **Now (a):** „den Spalt steil änderte."
- **Proposed (a):** „den Polspalt steil änderte."
- **Now (b):** „im Spalt unter der scharfen Kante"
- **Proposed (b):** „im Polspalt unter der scharfen Kante"
- **Reason:** Two sentences earlier „zwei enge Spalte" are the beam slits; the gap between the pole pieces needs its own word (English: slits vs. gap).

### L14
- **Where:** ch17_01.tex:37
- **Severity:** should-fix
- **Now:** „die Energie fällt über alle Grenzen, wenn sich beide nähern"
- **Proposed:** „die Energie sinkt unbegrenzt, wenn sich beide nähern"
- **Reason:** The locked phrase „wächst über alle Grenzen" is for growth; a falling quantity does not fall „über" all bounds (os_items_full.md item 18 reworded the same way: „unbegrenzt").

### L15
- **Where:** ch17_02.tex:263
- **Severity:** should-fix
- **Now:** „sogar jenseits dessen von 2p liegt."
- **Proposed:** „sogar weiter außen liegt als das von 2p."
- **Reason:** „jenseits dessen von 2p" is ungrammatical (a demonstrative genitive cannot take „von").

### L16
- **Where:** ch17_01_practice.tex:27 (Ü ionize2, part a)
- **Severity:** suggestion
- **Now:** „Wie viel Energie, in Elektronenvolt, entfernt sein Elektron?"
- **Proposed:** „Wie viel Energie in Elektronenvolt ist nötig, um sein Elektron zu entfernen?"
- **Reason:** Energy as the agent that "removes" the electron is English; German asks what is needed.

### L17
- **Where:** ch17_02_practice.tex:33 and 53
- **Severity:** suggestion
- **Now (a):** „veranschaulichender Fall)"
- **Proposed (a):** „Fall zur Veranschaulichung)"
- **Now (b):** „(ein veranschaulichender Wert)"
- **Proposed (b):** „(ein angenommener Wert)"
- **Reason:** „veranschaulichend" as an attribute is stiff; the other chapters write „(ein für diese Aufgabe gewählter Wert)" for a similar note.

### L18
- **Where:** ch17_03.tex:136
- **Severity:** suggestion
- **Now:** „als Bestätigung der Bohrschen Theorie gelesen"
- **Proposed:** „als Bestätigung der Bohrschen Theorie aufgefasst"
- **Reason:** "was read as" is „wurde aufgefasst" or „gedeutet"; „gelesen" in this sense is a calque.

### L19
- **Where:** ch17_02.tex:419 (In-practice box)
- **Severity:** suggestion
- **Now:** „vagabundierende elektrische Felder"
- **Proposed:** „elektrische Streufelder"
- **Reason:** "stray fields" is „Streufelder" in German physics; „vagabundierend" belongs to stray currents.

### L20
- **Where:** ch17_02.tex:18
- **Severity:** suggestion
- **Now:** „halbe Länge eines Bakteriums"
- **Proposed:** „halbe Länge eines Bakteriums der Art"
- **Reason:** „eines Bakteriums *Escherichia coli*" lacks the link German uses for a species name; the result reads „eines Bakteriums der Art *Escherichia coli*" (translator's note 9).

## Translator's notes, new terms and titles

- **Notes 1–10:** agreed. $r_\mathrm{w}$ (note 1) follows D20 and is consistent everywhere; $E_\mathrm{SB}$ and
  $\lambda_\mathrm{ber}$/$\lambda_\mathrm{gem}$ (note 2) follow §4a. „Hunderttausendstel"/„Zehntausendstel" (note 3)
  read well with the \val digits („etwa 1 Hunderttausendstel", „um 1,1 bis 1,3 Hunderttausendstel"). Note 4
  („wasserstoffähnlich (auch wasserstoffartig)"), note 6 („Spin-up", „Spin-down"), note 7 (Nebenquantenzahl once,
  as the term base asks), note 8 (two glosses) and note 10 (layout) need no change. Note 5: see OS item 2. Note 9:
  see L20.
- **18 new terms:** all acceptable. „elektrische Feldkonstante" is the PTB/SI-brochure form; „Keule", „Knotenkugel",
  „Knotenkegel", „Rumpf", „Polschuh", „Prismenspektroskop", „Ruheenergie", „Kugelschale", „Zentrifugalterm" are
  standard. „innerer Drehimpuls" is correct; see OS item 3.
- **Titles** (stil_de.md §5a): short, fresh noun phrases; none borrowed. „Zwei Spuren statt einer ungeraden Zahl"
  compresses the English meaning but is clear in context; „Erlaubte Übergänge" for "Which lines appear" and
  „Die Orbitalformen der Chemie" are good. No change proposed.

## Verdict

The translation is accurate and reads like German lecture notes; numbers, signs, inequalities and every key carry
over exactly, and the term base and §4a are applied consistently. One error (L1, a sentence whose case-ambiguous
word order reverses the claim) and fourteen should-fix items (two verbs left alone after displays, two relative
clauses attached to the wrong noun, „Relativität" for relativistic effects, and a few calques) need applying; the
five suggestions are the editor's choice.

## For OS

1. Add $r_\mathrm{mp}\to r_\mathrm{w}$ (most probable radius, Kap. 17 only) to the §4a table next to D20
   (translator's note 1); I agree with it.
2. „Geschwindigkeitskonstanten der spontanen Emission pro Atom" (17.3, D lines) for "rates of spontaneous emission":
   correct under §3 (no „Rate"), but physicists say „Übergangswahrscheinlichkeit" or „Einstein-Koeffizient A". Keep,
   and check that Chapters 21–23 use the same phrase.
3. „innerer Drehimpuls" (17.3) for "intrinsic angular momentum": German Wikipedia and most physics texts call spin
  „Eigendrehimpuls". Either is correct; „Eigendrehimpuls" would be the more familiar word.

## English-source issues

None found.
