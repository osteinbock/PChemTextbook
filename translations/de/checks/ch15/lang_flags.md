# Language and science flags: German Chapter 15 (Einschluss, Tunneleffekt und Schwingung)

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5), 2026-11-22.
Read: `translations/de/agents/checker_lang_de.md`, `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`
(sections A, D, F–I in full, the rest scanned for Chapter 15 terms), `translations/de/agents/translator_de.md`,
`translations/de/checks/lang_flags.md` (pilot), `translations/de/checks/os_items_full.md`, CLAUDE.md rules 1–4.
I compared paragraph by paragraph: `book/src/ch15_opener.tex`, `ch15_01*.tex`, `ch15_02*.tex`, `ch15_03*.tex` against the German
files of the same names in `translations/de/src/`, plus `translations/de/strings/ch15_01.py` to `ch15_03.py`, the rendered long
descriptions in `translations/de/build/compute/out/ch15_0N_de.tex`, and the printed text of `translations/de/de_ch15.pdf`
(pdftotext). I also read the translator's `notes.md`, `terms_new.md`, `titles.md` and `english_issues.md` in `checks/ch15/`.

## Mechanical results

- **Counts.** `\label`, `\ref`/`\eqref`, `\val`, `\begin{…}`, `\item` and `\term` agree exactly in all ten files (same multisets).
  In five files the order of `\val` keys differs, and in every case only German word order moves a key. Same equations, figures,
  tables, boxes and items, in the same order.
- **Collision net** (`collisions_de.py de_ch15.pdf`): 2 candidates, both false hits. They are the numerator and denominator of
  the displayed fraction κ = (1 eV / 0,0381 eV nm²)^½ and the same with 5 eV. I also read the PDF with my own patterns
  (unit followed by a number, number list) and found no real word-order collision. The translator put words between formulas and
  values everywhere it was needed ("insgesamt 16 Maxima", "den Wert", the colon before "0,564 gegenüber 0,318").
- No "du" anywhere, and no "Sie" in running text outside "Jetzt Sie" and the items. Quotes are „…", there are no decimal points
  in German text or math, and percentages are written `\,\%`. The box names follow §5. Subscripts follow §4a
  (x_tp → x_U, λ_calc → λ_ber).
- **Decimal-number lists:** two alt-text long descriptions list decimals with commas (L8, L9). The running text has none.

Line numbers refer to `translations/de/src/` unless another file is named. Severity: **error** (wrong physics or reads as
wrong math), **should-fix** (a native editor would change it), **suggestion** (editor's choice).

## Flags

### L1
- **Where:** ch15_02.tex:133–134
- **Severity:** should-fix
- **Now:** „…in der Symmetrie des Quadrats, das eine Vierteldrehung in sich selbst überführt."
- **Proposed:** „…in der Symmetrie des Quadrats, das durch eine Vierteldrehung in sich selbst übergeht."
- **Reason:** „das" and „eine Vierteldrehung" are both case-ambiguous, so the first reading is "the square carries a quarter turn onto itself".

### L2
- **Where:** ch15_02.tex:38–40
- **Severity:** should-fix
- **Now:** „versuchen wir ein Produkt aus einer Funktion von $x$ allein und einer Funktion von $y$ allein, $\psi(x,y)=\psi_{n_x}(x)\,\psi_{n_y}(y)$, beide schon so benannt, wie sie sich erweisen werden."
- **Proposed:** „versuchen wir es mit einem Produkt aus einer Funktion von $x$ allein und einer Funktion von $y$ allein, $\psi(x,y)=\psi_{n_x}(x)\,\psi_{n_y}(y)$; die Bezeichnungen nehmen schon vorweg, was sich ergeben wird."
- **Reason:** "try a product" calqued as „ein Produkt versuchen" does not work in German, and „so benannt, wie sie sich erweisen werden" lacks the „als" that „sich erweisen" needs.

### L3
- **Where:** ch15_02.tex:275–276
- **Severity:** should-fix
- **Now:** „hat die zweite Ableitung von $\psi$ das entgegengesetzte Vorzeichen wie $\psi$."
- **Proposed:** „hat die zweite Ableitung von $\psi$ das zu $\psi$ entgegengesetzte Vorzeichen."
- **Reason:** „entgegengesetzt" takes „zu", not „wie" (colloquial). The locked phrase is „entgegengesetztes Vorzeichen" (term base G).

### L4
- **Where:** ch15_02.tex:240–241
- **Severity:** should-fix
- **Now:** „von den Ionen des Gitters angestoßen und angezogen."
- **Proposed:** „von den Ionen des Gitters abgestoßen und angezogen."
- **Reason:** "pushed and pulled" means repulsion and attraction. „angestoßen" means bumped, which implies a collision the physics does not have.

### L5
- **Where:** ch15_02.tex:540 (caption, Figure 15.x corrals)
- **Severity:** should-fix
- **Now:** „Keines der beiden ist der IBM-Corral von \val{s152-cr-year}."
- **Proposed:** „Keiner der beiden ist der IBM-Corral von \val{s152-cr-year}."
- **Reason:** The pronoun refers to the corrals, which are masculine in this translation („der IBM-Corral"). The neuter makes it refer to the images. The alt text in strings/ch15_02.py has „Bilder" as subject, so „keines" is correct there.

### L6
- **Where:** ch15_02_practice.tex:47 (V15.x `chl-ch15-tun-kie`)
- **Severity:** should-fix
- **Now:** „In einem groben Modell überqueren ein Wasserstoff- und ein Deuteriumatom dieselbe Rechteckbarriere"
- **Proposed:** „In einem groben Modell durchqueren ein Wasserstoff- und ein Deuteriumatom dieselbe Rechteckbarriere"
- **Reason:** „überqueren" means going over the top, which is the opposite of tunneling, the subject of this item. „Überqueren" is also a calque the book has already ruled out (OS item 14).

### L7
- **Where:** ch15_03.tex:20
- **Severity:** should-fix
- **Now:** „Beide Befunde folgen aus einem einzigen Modell, der Quantenfassung einer Masse an einer Feder."
- **Proposed:** „Beide Befunde folgen aus einem einzigen Modell, dem quantenmechanischen Gegenstück einer Masse an einer Feder."
- **Reason:** „Fassung" for "version" is a calque, the same defect as pilot L17.

### L8
- **Where:** strings/ch15_02.py, `s152-sq-long` (prints „Höhenlinien bei 0,5, 1,0 und 1,5")
- **Severity:** should-fix
- **Now:** „ist die Wellenfunktion mal L als Höhenlinien bei #5, #6 und #7 (durchgezogen, positiv)"
- **Proposed:** „ist die Wellenfunktion mal L als Höhenlinien bei #5; #6 und #7 (durchgezogen, positiv)"
- **Reason:** With decimal commas, the comma-separated list is ambiguous when read aloud or on screen. Rule v1.1 (provisional, OS item 7) says semicolons.

### L9
- **Where:** strings/ch15_03.py, `s153-fig1-long` (prints „bei 0,5, 1,5, 2,5, 3,5 und 4,5" and „y = ±1,00, ±1,73, ±2,24, ±2,65 und ±3,00")
- **Severity:** should-fix
- **Now:** „Waagerechte Linien bei #5, #6, #7, #8 " … „und #9" and „an den klassischen Umkehrpunkten y = ±#12, ±#13, ±#14, ±#15 und ±#16"
- **Proposed:** „Waagerechte Linien bei #5; #6; #7; #8 " … „und #9" and „an den klassischen Umkehrpunkten y = ±#12; ±#13; ±#14; ±#15 und ±#16"
- **Reason:** Same as L8. As printed, the list reads like the numbers 0,51 and 5,2.

## Suggestions

### L10
- **Where:** ch15_02.tex:58
- **Severity:** suggestion
- **Now:** „Nennen wir die erste Konstante $E_x$ und multiplizieren sie wieder mit $\psi_{n_x}$, so erhalten wir"
- **Proposed:** „Nennen wir die erste Konstante $E_x$ und multiplizieren die Gleichung wieder mit $\psi_{n_x}$, so erhalten wir"
- **Reason:** „sie" attaches to „Konstante". What is multiplied back is the equation, not the constant.

### L11
- **Where:** ch15_02.tex:377
- **Severity:** suggestion
- **Now:** „Glied für Glied gelesen, macht die Abschätzung"
- **Proposed:** „Gliedweise gelesen, macht die Abschätzung"
- **Reason:** The term base (G) locks "term by term" as „gliedweise".

### L12
- **Where:** ch15_02.tex:381
- **Severity:** suggestion
- **Now:** „Leichte Teilchen tunneln daher weit leichter als schwere."
- **Proposed:** „Leichte Teilchen tunneln daher weit eher als schwere."
- **Reason:** The play on „leicht … leichter" (light, easier) reads like a pun.

### L13
- **Where:** ch15_02.tex:360
- **Severity:** suggestion
- **Now:** „Die Wahrscheinlichkeit, das Teilchen anzutreffen, geht mit $|\psi|^2$,"
- **Proposed:** „Die Wahrscheinlichkeit, das Teilchen anzutreffen, ist proportional zu $|\psi|^2$,"
- **Reason:** „geht mit" is a calque of "goes as". It is lab slang at best („geht wie"), and the proportionality is the point.

### L14
- **Where:** ch15_opener.tex:7; ch15_02.tex:466–467
- **Severity:** suggestion
- **Now:** „mit jedem \SI{\val{s152-step}}{\nano\metre} Abstand etwa um den Faktor" / „mit jedem \SI{\val{s152-step}}{\nano\metre} Spaltbreite etwa um den Faktor zehn"
- **Proposed:** „mit je \SI{\val{s152-step}}{\nano\metre} Abstandsänderung etwa um den Faktor" / „mit je \SI{\val{s152-step}}{\nano\metre} Änderung der Spaltbreite etwa um den Faktor zehn"
- **Reason:** „jedem 0,1 nm Abstand" reads as a per-distance rate. The factor applies to each change of 0,1 nm in the gap.

### L15
- **Where:** ch15_02.tex:455–456 (Jetzt Sie, Beispiel 15.x)
- **Severity:** suggestion
- **Now:** „Um welchen Faktor steigt der Strom, wenn die Spitze für die Barriere von \SI{\val{s152-phi5}}{\electronvolt} nur um \SI{\val{s152-yt-step}}{\nano\metre} näher rückt?"
- **Proposed:** „Um welchen Faktor steigt der Strom bei der Barriere von \SI{\val{s152-phi5}}{\electronvolt}, wenn die Spitze nur um \SI{\val{s152-yt-step}}{\nano\metre} näher rückt?"
- **Reason:** Inside the wenn-clause, „für die Barriere" attaches to the tip's movement.

### L16
- **Where:** ch15_03.tex:32–33
- **Severity:** suggestion
- **Now:** „so spürt er eine Kraft zurück zu dieser Lage, und die Kraft wächst"
- **Proposed:** „so spürt er eine Kraft, die ihn zu dieser Lage zurückzieht, und die Kraft wächst"
- **Reason:** A noun with a bare directional phrase („Kraft zurück zu") is English syntax.

### L17
- **Where:** ch15_03.tex:520–521
- **Severity:** suggestion
- **Now:** „gehen die Massen der Kerne nicht in sie ein."
- **Proposed:** „gehen die Massen der Kerne nicht in die potentielle Energie ein."
- **Reason:** The nearest feminine noun is „Näherung", so „sie" first reads as "the approximation".

### L18
- **Where:** ch15_02.tex:299, 300, 303, 304, 327, 333, 353 (caption); ch15_02_solutions.tex:93
- **Severity:** suggestion (for OS)
- **Now:** „An der Wandfläche …", „an beiden Wandflächen", „nahe der hinteren Wandfläche"
- **Proposed:** „Am Rand der Wand …", „an beiden Rändern der Wand", „nahe dem hinteren Rand der Wand" (or „Vorderseite/Rückseite der Wand")
- **Reason:** „Wandfläche" is the surface of a wall in a room. For a one-dimensional barrier, German lecture notes speak of its edge or its sides at x = 0 and x = d. I did not search sources for this.

## Translator's notes, new terms and titles

- **Notes 1–10:** I agree with all ten.
  - Note 2: „Ansatz" is the right German word for a guessed form that is substituted to see whether it solves the equation. The variational „Testfunktion" (term base, OS 23) is a different concept and is defined in 18.1. Using it here would anticipate that chapter and blur it. Because the row is locked, OS should confirm.
  - Note 3: the STM gloss is justified under stil_de.md §3b (1). The English introduces the abbreviation once, and German literature uses it.
  - Note 7: German news coverage gives the 2023 citation as „für die Entdeckung und Synthese von Quantenpunkten" (Spektrum, Ärzteblatt).
  - Notes 1 („Bogen"), 4, 8 („Grenzstrukturen") and 10 („Probenglas") are good choices.
- **New terms (20):** all acceptable. One term is missing from the list: „Volumenkristall" (bulk crystal, used in the opener and
  15.2). It is attested in German quantum-dot texts (pro-physik.de, „Molekülcluster … Volumenkristall") and should be added.
  „Endzuschlag" has no source, but the text defines it in context, so it is acceptable.
- **Titles:** all follow §5a: short noun phrases, with standard terms used where they exist. None needs a change. The
  weakest are „Im Inneren einer Wand" and „Durch eine dünne Wand", which are literal but clear. „Nullpunktsdehnung"
  (example title) is coined but transparent.

## Counts

| Severity | Count |
| --- | --- |
| error | 0 |
| should-fix | 9 |
| suggestion | 9 |
| **total** | **18** |

## Verdict

The translation carries the physics, signs, conditions and limits over faithfully, and no printed sentence falls into the
word-order trap. The term base, subscripts, box names and register are used consistently. The should-fix items are local:
one case-ambiguous relative clause (L1), a few calques and word slips („ein Produkt versuchen", „Quantenfassung", „entgegengesetzt
wie", „angestoßen", „überqueren"), one wrong pronoun gender, and two comma-separated decimal lists in alt texts. Once these are
fixed, the chapter reads like native German textbook prose.

## For OS

1. Note 2: „Ansatz" instead of the locked „Testfunktion" in the derivation „Prüfung des Grundzustands". Recommendation: keep „Ansatz",
   because the meaning is a guessed solution, not a variational trial function.
2. Note 3: the English gloss „(engl. *scanning tunneling microscope*, STM)" lies outside the term base I list. Recommendation: keep it.
3. L18: „Wandfläche" for the face of a one-dimensional barrier (8 places), or „Rand der Wand".
4. L8, L9 depend on the still provisional semicolon rule for decimal lists (OS item 7).
5. Add „Volumenkristall" (bulk crystal) to the term base, Section D.

## English-source issues

- I confirm the translator's item: in 15.3 the symbol $a$ is μω/(2ħ) in the derivation and the Gaussian width in V15.x
  (`chl-ch15-osc-virial`). I found no other errors in the English source.
