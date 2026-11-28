# Language and science flags: German Chapter 5

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5), 2026-11-22.
Role file `translations/de/agents/checker_lang_de.md` (v1). Read in full: `translations/de/spec/stil_de.md`,
`translations/de/spec/termbase_de_book.md`, `translations/de/agents/translator_de.md` (including the provisional v1.1/v1.2
rules), `translations/de/checks/lang_flags.md` (pilot), `translations/de/checks/os_items_full.md`, CLAUDE.md rules 1–4.
Compared paragraph by paragraph: `book/src/ch05_opener.tex`, `ch05_01.tex` … `ch05_04.tex` with `_practice` and
`_solutions` against the same names in `translations/de/src/`; figure strings `translations/de/strings/ch05_01.py` …
`ch05_04.py`; printed text of `translations/de/de_ch05.pdf` (27 pages, build of 2026-11-22 15:53, read with `pdftotext`).
Judged the translator's `checks/ch05/notes.md` (10 items), `terms_new.md` (17 rows), `titles.md` and `english_issues.md`.

Line numbers refer to the German files in `translations/de/src/` unless another file is named. Severity: **error**
(wrong, or reads as wrong physics), **should-fix** (a native editor would change it), **suggestion** (a clear
improvement, editor's choice). Where the old text spans a source line break, this is marked „⏎".

## Mechanical results

- **Collision scanner** (`python -I translations/de/tools/collisions_de.py translations/de/de_ch05.pdf`): 1 candidate,
  PDF line 812, „7,17 J bar−1 mol−1 29,17 J K−1 mol−1". False hit: numerator and denominator of the fraction in the
  display of Example 5.2 (`ch05_02.tex:431–432`). A source grep for `\ref{…}` or a unit directly followed by math found
  no real collision. The translator put a word between every formula, value and equation number I read.
- **Counts** (script over all 13 file pairs): `\label`, `\ref`, `\eqref`, `\begin{…}`, `\term`, `\SI`, `\step`,
  `\practiceitem`, `\challengeitem`, `\solution` identical in number and keys. `\val`: identical multisets in every
  file; the order differs only where German word order moves a key within a sentence (ch05_01: `s51-fc-H`/`s51-T`,
  `s51-fc-eff`/`s51-T`; ch05_01_practice, ch05_01_solutions, ch05_02_practice (list reordered as „bei T₁, T, T₂ der
  Reihe nach p₁; p; p₂"), ch05_03, ch05_04, ch05_04_practice (Z list after the pressures), ch05_04_solutions). All correct.
- No decimal point in German text or math outside `\SI`/`\num`/`\val`; no „du"; no straight or English quotes; lists of
  decimal numbers take semicolons (provisional rule, OS item 7) in Ü5.15, V5.5, Example 5.4, V5.8 and its solution.
- §4a subscripts: ΔS_Umg, ΔS_ges, T_Umg, w_vol, w_nvol, y_links, y_rechts applied; no English book subscript left.
  §3b: „engl. *Helmholtz energy*", „engl. *Gibbs energy*" once at the definitions, as the term base (I) requires.
  Box names per §5 („Häufiger Irrtum", „Aus der Praxis", „Mathe-Hinweis", „Jetzt Sie", „Ergebnis").
- Figure strings: all four modules complete, decimal commas, alt texts within about 150 characters.

## Flags

### L1
- **Where:** ch05_02.tex:256 and 397
- **Severity:** error
- **Now:** „und das ⏎ Eigenvolumen $b$ fällt heraus" / „das Eigenvolumen über $b$ zu ⏎ negativen"
- **Proposed:** „Eigenvolumen $b$ fällt heraus" → „ausgeschlossene Volumen $b$ fällt heraus"; „das Eigenvolumen über $b$" → „das ausgeschlossene Volumen über $b$"
- **Reason:** In German „Eigenvolumen" is the molecules' own volume, while b (Kovolumen) is about four times that (OS item 2). Chapter 1 now writes „ausgeschlossenes Volumen", so this text gives b the wrong meaning and contradicts Ch. 1.

### L2
- **Where:** ch05_01.tex:459–461
- **Severity:** should-fix
- **Now:** „und die Richtung, in der es reagiert, bestimmt die freie Reaktionsenthalpie bei ⏎ seiner tatsächlichen Zusammensetzung, die Abschnitt~\ref{sec-ch08-constant} mit ⏎ $\Delta_\mathrm{r}G^\circ$ verknüpft."
- **Proposed:** „und über die Richtung, in der es reagiert, entscheidet die freie Reaktionsenthalpie bei seiner tatsächlichen Zusammensetzung; Abschnitt~\ref{sec-ch08-constant} verknüpft diese Größe mit $\Delta_\mathrm{r}G^\circ$."
- **Reason:** Read subject-first, the sentence says the direction determines the reaction Gibbs energy. The relative clause „die … verknüpft" attaches to „Zusammensetzung", not to the reaction Gibbs energy.

### L3
- **Where:** ch05_01_practice.tex:68 (V5.1 c)
- **Severity:** should-fix
- **Now:** „welches Oxid Kohlenstoff bei dieser ⏎ Temperatur reduzieren kann"
- **Proposed:** „welches Oxid sich bei dieser Temperatur mit Kohlenstoff reduzieren lässt"
- **Reason:** Both noun phrases can be nominative or accusative, so „welches Oxid Kohlenstoff … reduzieren kann" first reads as "which oxide can reduce carbon".

### L4
- **Where:** ch05_04.tex:255–256 (caption, Figure 5.4)
- **Severity:** should-fix
- **Now:** „aus Isothermen, die Referenz-Zustandsgleichungen ⏎ wiedergeben, die an Messdaten angepasst sind"
- **Proposed:** „aus Isothermen nach Referenz-Zustandsgleichungen, die an Messdaten angepasst sind"
- **Reason:** „Isothermen, die Referenz-Zustandsgleichungen wiedergeben" reads as isotherms that reproduce the equations of state, the reverse of the English.

### L5
- **Where:** ch05_02.tex:103
- **Severity:** should-fix
- **Now:** „Rundweg ist also eine Konsistenzprüfung"
- **Proposed:** „Hin- und Rückweg ist also eine Konsistenzprüfung"
- **Reason:** „Rundweg" (a hiking loop) is a calque of "round trip". „Hin- und Rückweg" keeps the masculine gender, so „Er zeigt" can stay.

### L6
- **Where:** ch05_02.tex:435 (Example 5.2)
- **Severity:** should-fix
- **Now:** „In der Inversionstemperatur kürzen sich alle Einheiten außer dem Kelvin weg,"
- **Proposed:** „Im Ausdruck für die Inversionstemperatur kürzen sich alle Einheiten außer dem Kelvin weg,"
- **Reason:** A temperature has no inside. The English "in" refers to the expression.

### L7
- **Where:** ch05_03.tex:249
- **Severity:** should-fix
- **Now:** „Die Reaktionsenthalpie ist oft der bequemere Griff,"
- **Proposed:** „Die Reaktionsenthalpie ist oft die bequemere Größe,"
- **Reason:** This is a calque of "handle". German does not use „Griff" in this figurative sense.

### L8
- **Where:** ch05_04.tex:20
- **Severity:** should-fix
- **Now:** „haben die doppelte freie Enthalpie wie ein Mol."
- **Proposed:** „haben eine doppelt so große freie Enthalpie wie ein Mol."
- **Reason:** „die doppelte X wie" is ungrammatical. German says „doppelt so … wie" or „das Doppelte von".

### L9
- **Where:** ch05_04.tex:344
- **Severity:** should-fix
- **Now:** „Bei den einigen zehn bar einer Gasflasche erreicht er"
- **Proposed:** „Bei einigen zehn bar, wie in einer Gasflasche, erreicht er"
- **Reason:** A definite article before „einige" is ungrammatical.

### L10
- **Where:** ch05_04_solutions.tex:99 (V5.9 c)
- **Severity:** should-fix
- **Now:** „bleibt etwas zurück, weil ein konstantes $b$"
- **Proposed:** „bleibt etwas hinter den Messwerten zurück, weil ein konstantes $b$"
- **Reason:** The term base locks "falls short" as „bleibt hinter … zurück". Without „hinter …" the sentence only says "stays back a little".

## Suggestions

### L11
- **Where:** ch05_01.tex:14 and 131
- **Severity:** suggestion
- **Now:** „Die freie Energie dient für Zustandsänderungen" / „In der Chemie dient die freie Energie vor allem für"
- **Proposed:** „Die freie Energie eignet sich für Zustandsänderungen" / „In der Chemie eignet sich die freie Energie vor allem für"
- **Reason:** „dienen für" is colloquial. The standard construction is „dienen zu"/„dienen als", and „sich eignen für" is plainer.

### L12
- **Where:** ch05_01.tex:91 (Math note)
- **Severity:** suggestion
- **Now:** „präzisiert dies als die natürlichen Variablen jeder Funktion."
- **Proposed:** „fasst dies mit den natürlichen Variablen jeder Funktion genauer."
- **Reason:** „etwas als … präzisieren" is a calque of "makes this precise as".

### L13
- **Where:** ch05_01.tex:111
- **Severity:** suggestion
- **Now:** „nur $\Delta A$ frei zur Verfügung, um Arbeit zu werden,"
- **Proposed:** „nur $\Delta A$ frei zur Verfügung, um in Arbeit überzugehen,"
- **Reason:** Energy „geht in Arbeit über". It does not „become" work.

### L14
- **Where:** ch05_01.tex:192
- **Severity:** suggestion
- **Now:** „so wie Kalkstein, der in einem heißen"
- **Proposed:** „so wie bei Kalkstein, der in einem heißen"
- **Reason:** The sentence compares a reaction, so it needs „bei". Without it, limestone is compared with a reaction.

### L15
- **Where:** ch05_01.tex:204
- **Severity:** suggestion
- **Now:** „Bei konstanter Temperatur und konstantem Druck gilt für sie"
- **Proposed:** „Bei konstanter Temperatur und konstantem Druck gilt für die Nicht-Volumenarbeit"
- **Reason:** The nearest antecedent of „sie" is „die gesamte Arbeit", but the inequality is about w_nvol. The English "it" is just as loose.

### L16
- **Where:** ch05_01.tex:369–372 (caption, Figure 5.1)
- **Severity:** suggestion
- **Now:** „Berechnet mit ⏎ $\Delta_\mathrm{r}H^\circ$ und $\Delta_\mathrm{r}S^\circ$, festgehalten bei ihren Werten bei ⏎ \SI{\val{s51-T}}{\kelvin}, für reinen"
- **Proposed:** „Berechnet mit den Werten von $\Delta_\mathrm{r}H^\circ$ und $\Delta_\mathrm{r}S^\circ$ bei \SI{\val{s51-T}}{\kelvin}, als temperaturunabhängig angenommen, für reinen"
- **Reason:** „festgehalten bei ihren Werten bei" stacks two „bei" and is a literal rendering of "held at".

### L17
- **Where:** strings/ch05_01.py:39 (s51-fig-alt)
- **Severity:** suggestion
- **Now:** „Zersetzung von Calciumcarbonat gegen die Temperatur:"
- **Proposed:** „Zersetzung von Calciumcarbonat über der Temperatur:"
- **Reason:** A decomposition is not plotted "against" anything. „über der Temperatur" is the German plotting idiom, and the length stays the same.

### L18
- **Where:** strings/ch05_02.py:43 (s52-f-alt)
- **Severity:** suggestion
- **Now:** „die Messung bei #1 K."
- **Proposed:** „die Messwerte bei #1 K."
- **Reason:** The measured values change sign, not the measurement.

### L19
- **Where:** ch05_02.tex:14
- **Severity:** suggestion
- **Now:** „auftreten, nennen die natürlichen Variablen jeder Funktion,"
- **Proposed:** „auftreten, geben die natürlichen Variablen jeder Funktion an,"
- **Reason:** „nennen" is a calque of "name". Changes in an equation do not „nennen" anything.

### L20
- **Where:** ch05_02.tex:270
- **Severity:** suggestion
- **Now:** „Expandieren \SI{\val{s52-du-n}}{\mole} Stickstoff"
- **Proposed:** „Expandiert \SI{\val{s52-du-n}}{\mole} Stickstoff"
- **Reason:** The value is 1,00 mol, which takes a singular verb.

### L21
- **Where:** ch05_02_solutions.tex:91 (Ü5.14)
- **Severity:** suggestion
- **Now:** „teilt das Produkt,"
- **Proposed:** „steht im Nenner,"
- **Reason:** „X teilt das Produkt" means "X shares" or "X is a divisor of" the product. The English means it divides it.

### L22
- **Where:** ch05_03.tex:52–53
- **Severity:** suggestion
- **Now:** „reicht die Spanne also nur ⏎ über einen Faktor \val{s53-S-ratio}."
- **Proposed:** „beträgt die Spanne also nur einen Faktor \val{s53-S-ratio}."
- **Reason:** „reicht … über einen Faktor" is not idiomatic.

### L23
- **Where:** ch05_03.tex:67
- **Severity:** suggestion
- **Now:** „weil sein molares Volumen um so viel größer ist."
- **Proposed:** „weil sein molares Volumen um diesen Faktor größer ist."
- **Reason:** „um so viel größer" reads as an added amount, not as the factor 1400.

### L24
- **Where:** ch05_03.tex:138; ch05_04.tex:89
- **Severity:** suggestion
- **Now:** „Logarithmus über alle Grenzen;" / „außerdem über alle Grenzen;"
- **Proposed:** „Logarithmus unbegrenzt;" / „außerdem unbegrenzt;"
- **Reason:** The locked „über alle Grenzen" is the idiom for growth (G, "grows without limit"). For a falling quantity, „unbegrenzt" reads better, as already chosen in Ch. 0 (OS item 18).

### L25
- **Where:** ch05_03.tex:215
- **Severity:** suggestion
- **Now:** „So klein er ist, der Druckterm entscheidet"
- **Proposed:** „So klein er auch ist, der Druckterm entscheidet"
- **Reason:** A concessive clause outside the sentence frame takes „auch". Without it the word order looks like an error.

### L26
- **Where:** ch05_03.tex:411
- **Severity:** suggestion
- **Now:** „fasst dieses Argument quantitativ."
- **Proposed:** „führt dieses Argument quantitativ aus."
- **Reason:** „ein Argument quantitativ fassen" is a calque of "makes quantitative".

### L27
- **Where:** ch05_03.tex:421
- **Severity:** suggestion
- **Now:** „hundert Kelvin von Raumtemperatur entfernt, und"
- **Proposed:** „hundert Kelvin ober- und unterhalb der Raumtemperatur, und"
- **Reason:** This avoids „entfernt … entfernt" in one sentence (line 422 repeats it).

### L28
- **Where:** ch05_04.tex:9
- **Severity:** suggestion
- **Now:** „wie ein ideales Gas von nur"
- **Proposed:** „wie ein ideales Gas bei nur"
- **Reason:** A gas is „bei" or „unter" a pressure, not „von" one.

### L29
- **Where:** ch05_04.tex:115
- **Severity:** suggestion
- **Now:** „Schreiben wir $f=\varphi p$ in Gl.~\ref{eq-ch05-fug-f} und verwenden"
- **Proposed:** „Setzen wir $f=\varphi p$ in Gl.~\ref{eq-ch05-fug-f} ein und verwenden"
- **Reason:** "Writing … in" an equation is „einsetzen" in German.

### L30
- **Where:** ch05_04.tex:168
- **Severity:** suggestion
- **Now:** „Abweichung von $Z$ von 1"
- **Proposed:** „Abweichung des Realgasfaktors $Z$ von 1"
- **Reason:** „von … von" back to back is hard to parse.

### L31
- **Where:** ch05_04.tex:349–350
- **Severity:** suggestion
- **Now:** „hat eine um ⏎ \val{s54-lead-pct}\,\% unter seinem Druck liegende Fugazität."
- **Proposed:** „hat eine Fugazität, die \val{s54-lead-pct}\,\% unter seinem Druck liegt."
- **Reason:** The participial attribute is a stiff nominal chain (stil_de.md §3).

### L32
- **Where:** ch05_04.tex:339 (subsection title); checks/ch05/titles.md
- **Severity:** suggestion
- **Now:** „Wann die Fugazität zählt"
- **Proposed:** „Größe des Realgasanteils"
- **Reason:** §5a asks for short noun phrases. This is a clause, and „zählt" is colloquial, while the subsection is about how large RT ln φ gets. All other Chapter 5 titles are good.

### L33
- **Where:** ch05_01.tex:290; checks/ch05/terms_new.md
- **Severity:** suggestion
- **Now:** „ein thermodynamischer Grenzwirkungsgrad von"
- **Proposed:** „ein thermodynamischer Wirkungsgrad von"
- **Reason:** German fuel-cell sources write „thermodynamischer Wirkungsgrad" (η_th = ΔG/ΔH, DECHEMA electrochemistry slides) or „idealer Wirkungsgrad" (KIT). I found no source for „Grenzwirkungsgrad". „höchstens" already carries the limit.

### L34
- **Where:** ch05_03.tex:12–13 (opener)
- **Severity:** suggestion (style, see "for OS" 4)
- **Now:** „eine Geologin, die ein Gestein deutet, oder ein Chemiker, der einen Reaktor betreibt"
- **Proposed:** no change without a book-wide rule
- **Reason:** The English is neutral ("a geologist … a chemist"). Mixed feminine and masculine generics are a register choice that stil_de.md does not settle.

## Translator's notes, new terms and titles

- **Notes 1–2 (G and A names, "older name"):** Agreed. In German „freie Energie" and „freie Enthalpie" are the main
  names (term base A, H1), so „älter" would be false. „Das Wort ‚frei' im Namen" keeps the explanation, and it is
  true of both German names. The format „(Helmholtz-Energie; engl. *Helmholtz energy*)" follows term base I.
- **Note 3 (Umschlagtemperatur):** Acceptable and clearer than „Übergangstemperatur" or „Inversionstemperatur".
  German learning sites state the T = ΔH/ΔS relation without a fixed name, and I found no university source for
  „Umschlagtemperatur" (weak evidence). For OS.
- **Note 4 (Eulersches Kriterium, Integrabilitätsbedingung):** „Integrabilitätsbedingung" is what German lecture notes
  write (Bonn, Saarland exercise sheets; Stuttgart notes cite the Satz von Schwarz). Keeping the book's "Euler" name is
  right, since nothing is added. For OS: whether to name „Satz von Schwarz" once.
- **Note 5 (Fluchttendenz):** Agreed, consistent with OS item 26 (Ch. 7).
- **Notes 6–9 (Branntkalk/Calcit/Kalkofen, Ethin, Gasflasche/Stahlflasche/Glaskolben/Gefäß, Reaktor):** Agreed. They
  follow §4, §3a and the provisional rules (OS items 1, 15).
- **Note 10 (Steigung instead of "rate"):** Agreed. It applies OS item 13 consistently: keyidea 5.3, misconception
  5.2, Ü5.9 solution.
- **terms_new.md (17 rows):** All acceptable except „thermodynamischer Grenzwirkungsgrad" (L33). „chemisches
  Standardpotential", „freie Standardumwandlungsenthalpie", „Realgasanteil" and „Referenz-Zustandsgleichung" are
  sound and should go into the term base.
- **titles.md:** All titles are fresh short noun phrases per §5a, except „Wann die Fugazität zählt" (L32). The chapter
  title „Freie Enthalpie und thermodynamische Grundgleichungen" reads well. Its „Grundgleichungen" sits beside the
  locked „Fundamentalgleichung" in the text, which is acceptable for a title.

## Free sources for doubtful wording (3 searches)

- „Umschlagtemperatur" (ΔG = 0): only generic pages (AMBOSS, chemie.de, studyflix) with T = ΔH/ΔS and no fixed name.
  No lecture note uses the word. Absence is weak evidence.
- „Integrabilitätsbedingung" / Satz von Schwarz for Maxwell relations: Bonn (Karcher, *Thermodynamik und
  Differentialformen*), Saarland exercise sheet, Stuttgart HM3 notes. „Eulersches Kriterium" does not appear in this sense.
- Fuel cell ΔG/ΔH: „thermodynamischer Wirkungsgrad η_th = 0,83" (DECHEMA slides), „idealer Wirkungsgrad" (KIT IPC),
  TU Clausthal lecture notes.

## For OS

1. „Umschlagtemperatur" for the crossover temperature (no source found; alternative „Grenztemperatur"). Add it to the
   term base if kept.
2. Name the „Satz von Schwarz" once next to „Eulersches Kriterium (oder Integrabilitätsbedingung)" in the 5.2 Math
   note? It would add to the English. German students know the name from analysis.
3. The term base still locks „excluded volume → Eigenvolumen", while OS item 2 provisionally changed it to
   „ausgeschlossenes Volumen (Kovolumen)". Chapter 5 kept the locked row (L1). Confirm the change book-wide.
4. Generic persons: mixed „eine Geologin … ein Chemiker" (5.3). Is there a book-wide rule (generic masculine,
   alternating, neutral)?

## Counts

| Severity | Count |
| --- | --- |
| error | 1 |
| should-fix | 9 |
| suggestion | 24 |
| **total** | **34** |

## Verdict

The German of Chapter 5 is careful, idiomatic textbook prose. Physics, signs, inequalities and conditions are carried
over faithfully, and the structure, keys and numbers match the English exactly. The word-order trap that dominated the
pilot is absent: the scanner's only hit is a fraction. The one error is the term-base word „Eigenvolumen" for b (L1),
which Chapter 1 has already replaced. The should-fix items are local: two subject-object ambiguities (L2, L3), one
misattached relative clause (L4), and a few calques and grammar slips. Once these are fixed, the chapter reads as
written in German.

## English-source issues

- None of substance. The translator's note (`\celsius` in 5.1 against `\degreeCelsius` in Ü5.17, identical output)
  is confirmed and harmless.
