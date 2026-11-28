# Language and science flags: German Chapter 0 (Grundlagen)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
claude-opus-5-5, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` (v1).

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (with
`termwork/english_gloss_candidates.md`, no Ch. 0 rows), `translations/de/agents/translator_de.md` (v1.1 rules),
`translations/de/checks/lang_flags.md` (pilot), `translations/de/checks/os_items_full.md`, CLAUDE.md rules 1–4, the
translator's `checks/ch00/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`.

Compared paragraph by paragraph: `book/src/ch00_opener.tex`, `ch00_01*.tex`, `ch00_02*.tex`, `ch00_03*.tex` (sections,
practice, solutions) against `translations/de/src/` (same names). Printed text: `translations/de/de_ch00.pdf` (build of
2026-11-22 14:59, newer than every source file), read with `pdftotext`. Word values read from
`book/compute/out/ch00_0*.tex`. Figure strings are out of scope (brief).

Line numbers refer to the German files in `translations/de/src/`. Severity: **error** (wrong, or prints as wrong
math or as English), **should-fix** (a native editor would change it), **suggestion** (a clear improvement, editor's
choice). "Now" and "Proposed" are exact source strings; "/" separates two replacements; "¶" marks a line break in
the source.

## Mechanical results

- Counts per file (script, comment lines excluded): `\label`, `\ref`, `\eqref`, `\val`, `\begin`, `\term`, `\step`,
  `\practiceitem`, `\challengeitem`, `\solution`, `\figimage`, `\eqbreak`, `\SI`, `\num` are identical in all ten
  files. Every `\val` key of the English is present with the same multiplicity; order differs only where German word
  order moves a key (ch00_02_practice: `s02-p2-tc/tk` before `s02-p2-a/b`, `s02-p5-t` before `s02-p5-a1`; ch00_03:
  `s03-step` before `s03-per100`, `s03-h1` before `s03-onepct`, `s03-sq-h300` before `s03-sq-e300`, and the like).
  Correct.
- No typed decimal point in German text or math outside `\SI`, `\num`, `\val`. No "du", no "Sie" in running text
  (only in Jetzt Sie, items and solutions), no `"`, `` ` ``, em dash. Quotation marks are „…“ as Unicode.
- Box names (Kurzbeispiel, Aus der Praxis, Häufiger Irrtum, Beispiel with Vorgehen/Lösung/Jetzt Sie/Ergebnis,
  Rückblick, (Konzept)) follow stil_de.md §5. Subscripts: Δ_r (r), v_rms (rms), V_i/V_f (i, f) and A_s (s) are
  explained once at first use (§4a).
- **Word values print in English** (see L1): 14 `\val` keys whose values are words or dates appear in the PDF as
  "ten", "two", "three", "six", "seven", "five", "four", "one", "November 7, 1773", "January 10, 1891",
  "March 12, 1891". The German entries belong in `strings/ch00_0*.py` (VALUES), which are still pending.

## Flags

### L1
- **Where:** printed text, from `\val` word values; fix in `translations/de/strings/ch00_01.py`, `ch00_02.py`,
  `ch00_03.py` (VALUES) and one source change in ch00_03.tex:282
- **Severity:** error
- **Now:** PDF reads „um ten Stellen“, „um two Stellen“ (text and Lösung Ü0.1), „in Schritten von three“, „um three
  Stellen“, „Nach six Halbwertszeiten“, „nach seven Halbwertszeiten“, „um 0,30, five Mal so viel“, „das sind three
  Halbwertszeiten“, „vom November 7, 1773“, „vom January 10, 1891“, „am March 12, 1891 in Nature“, „etwa ten
  Meilen“, „etwa four-mal so viel“, „also etwa one“. Source ch00_03.tex:282: `\val{s03-sq-ratio}-mal so viel`
- **Proposed:** VALUES `s01-pfx-step-word`: "drei", `s01-cc-exp-word`: "zehn", `s01-cc-shift-word`: "zwei",
  `s01-qe-shift-word`: "drei", `s02-ex-n6`: "sechs", `s02-ex-n7`: "sieben", `s02-bl-fallx`: "fünf",
  `s02-c1-nw`: "drei", `s03-fr-date`: "7. November 1773", `s03-po-date`: "10. Januar 1891", `s03-po-nature`:
  "12. März 1891", `s03-fe-miles`: "zehn", `s03-sq-ratio`: "vier", `s03-c2-k1`: "eins". Source:
  `\val{s03-sq-ratio} Mal so viel`
- **Reason:** English words and US dates in the German print; stil_de.md §3a requires a free-standing number word
  („vier Mal so viel“), so the hyphen must go once the value is a word.

### L2
- **Where:** ch00_02.tex:291–292
- **Severity:** error
- **Now:** `für Iod-131¶\SI{\val{s02-i-k}}{\per\day} mal diese Zahl.`
- **Proposed:** `bei Iod-131 das Produkt aus \SI{\val{s02-i-k}}{\per\day} und dieser Zahl.`
- **Reason:** The print reads „für Iod-131 0,0864 d−1 mal diese Zahl“: the mass number runs into the value (word-order
  trap, stil_de.md §3a).

### L3
- **Where:** ch00_01.tex:332–334
- **Severity:** should-fix
- **Now:** `In der Beziehung¶$\Delta_\mathrm{r}G=\Delta_\mathrm{r}H-T\Delta_\mathrm{r}S$ für eine Reaktion (Index r von engl.¶\textit{reaction}), die aus der allgemeinen Chemie vertraut ist, geben Tabellen`
- **Proposed:** `In der aus der allgemeinen Chemie vertrauten Beziehung $\Delta_\mathrm{r}G=\Delta_\mathrm{r}H-T\Delta_\mathrm{r}S$ für eine Reaktion (Index r von engl. \textit{reaction}) geben Tabellen`
- **Reason:** The relative clause now attaches to „Reaktion“ (nearest feminine noun), not to the relation.

### L4
- **Where:** ch00_01.tex:287–288 (Häufiger Irrtum)
- **Severity:** should-fix
- **Now:** `\textit{Man meint leicht, dass sich ein Druck oder eine Konzentration so logarithmieren lässt, wie sie¶dastehen, als hätte $\ln p$ eine eigene Bedeutung.}`
- **Proposed:** `\textit{Man meint leicht, dass sich ein Druck oder eine Konzentration unverändert logarithmieren lässt, als hätte $\ln p$ eine eigene Bedeutung.}`
- **Reason:** „wie sie dastehen“ (plural) does not agree with „ein Druck oder eine Konzentration … lässt“.

### L5
- **Where:** ch00_02.tex:49
- **Severity:** should-fix
- **Now:** `fällt der Faktor $\mathrm{e}^{-kt}$ gegen null, ohne sie je zu erreichen.`
- **Proposed:** `nähert sich der Faktor $\mathrm{e}^{-kt}$ der Null, ohne sie je zu erreichen.`
- **Reason:** „sie“ has no feminine antecedent; „gegen null“ is the adverbial number, not the noun „die Null“.

### L6
- **Where:** ch00_02.tex:87
- **Severity:** should-fix
- **Now:** `Der Logarithmus steigt mit $x$ stetig an;`
- **Proposed:** `Der Logarithmus nimmt mit wachsendem $x$ ständig zu;`
- **Reason:** In German mathematics „stetig“ means continuous; the conclusion that follows (positive above 1, negative
  below) needs "always increasing", which the English "steadily" means.

### L7
- **Where:** ch00_02.tex:336–338
- **Severity:** should-fix
- **Now:** `Moleküle, nach der allgemeinen Chemie $v_\mathrm{rms}=(3RT/M)^{1/2}$ mit der molaren Masse $M$ (Index¶rms von engl. \textit{root mean square}), steigt`
- **Proposed:** `Moleküle, $v_\mathrm{rms}$ (Index rms von engl. \textit{root mean square}), nach der allgemeinen Chemie gleich $(3RT/M)^{1/2}$ mit der molaren Masse $M$, steigt`
- **Reason:** Placed after „molaren Masse $M$“, the gloss on rms reads as if it explained M.

### L8
- **Where:** ch00_02.tex:339 and 346
- **Severity:** should-fix
- **Now:** `ist ein Produkt zweier Änderungsgeschwindigkeiten.` / `die beiden Änderungsgeschwindigkeiten multiplizieren`
- **Proposed:** `ist ein Produkt zweier Ableitungen.` / `die beiden Ableitungen multiplizieren`
- **Reason:** One of the two "rates" is per kelvin (df/dT); the book-wide provisional rule (os_items_full.md 13)
  allows „Geschwindigkeit“ only per unit time.

### L9
- **Where:** ch00_02.tex:297–298
- **Severity:** should-fix
- **Now:** `um $\mathrm{d}\ln x=\mathrm{d}x/x$ ändert, um¶den Schritt als Bruchteil von $x$.`
- **Proposed:** `um $\mathrm{d}\ln x=\mathrm{d}x/x$ ändert, also um den Schritt, gemessen als Bruchteil von $x$.`
- **Reason:** The bare second „um …“ reads like the start of an „um … zu“ clause; for students weak in calculus the
  meaning ("by the step taken as a fraction of x") must be explicit.

### L10
- **Where:** ch00_02_practice.tex:19 and 21; ch00_02_solutions.tex:54
- **Severity:** should-fix
- **Now:** `Ein verschlossener, starrer Stahlzylinder mit einem Volumen von` / `Der Zylinder wird in einem Wasserbad` / `halb so schnell wie im starren Zylinder.`
- **Proposed:** `Eine verschlossene, starre Stahlflasche mit einem Volumen von` / `Die Flasche wird in einem Wasserbad` / `halb so schnell wie in der starren Stahlflasche.`
- **Reason:** Provisional book-wide choice (translator_de.md v1.1, os_items_full.md 1): Stahlflasche where the steel
  matters; it also separates the rigid vessel from the piston cylinder of part (b).

### L11
- **Where:** ch00_02_practice.tex:70; ch00_02_solutions.tex:133
- **Severity:** should-fix
- **Now:** `und berechnen Sie ihren Wert.` / `beträgt ihr Wert`
- **Proposed:** `und berechnen Sie den Wert der zweiten Ableitung.` / `beträgt der Wert der zweiten Ableitung`
- **Reason:** „ihr“ attaches to the nearest feminine noun, „potentielle Energie“ in the item and „Steigung“ in the
  solution, not to the second derivative.

### L12
- **Where:** ch00_03.tex:27 and 35
- **Severity:** should-fix
- **Now:** `viel bereitwilliger weiter` / `wie bereitwillig das Zwischenprodukt weiterreagiert`
- **Proposed:** `viel leichter weiter` / `wie leicht das Zwischenprodukt weiterreagiert`
- **Reason:** „bereitwillig“ (willingly) gives the molecule a will; German chemists say a species „reagiert leicht“
  (style_guide.md §2, anthropomorphism).

### L13
- **Where:** ch00_03.tex:159–160
- **Severity:** should-fix
- **Now:** `Argon, der dritte Term, bringt die Summe bis auf \val{s03-dt-threepct}\,\% an sie heran.`
- **Proposed:** `mit Argon, dem dritten Term, liegt die Teilsumme nur noch \val{s03-dt-threepct}\,\% darunter.`
- **Reason:** „die Summe … an sie heran“ uses „Summe“ for both the partial and the full sum, and the sentence becomes
  hard to parse.

### L14
- **Where:** ch00_03.tex:124 (Rückblick)
- **Severity:** should-fix
- **Now:** `verfolgte, wie sie sich änderte,`
- **Proposed:** `verfolgte, wie sich diese änderte,`
- **Reason:** „sie“ follows „maß sie“ (Pockels) and first reads as Pockels herself, not the surface tension.

### L15
- **Where:** ch00_03.tex:260–261
- **Severity:** should-fix
- **Now:** `und die Terme in¶den Punkten höhere Potenzen von $\Delta x$ enthalten.`
- **Proposed:** `und die Auslassungspunkte für Terme mit höheren Potenzen von $\Delta x$ stehen.`
- **Reason:** „die Terme in den Punkten“ is a literal rendering of "the terms in the dots"; a student reading the
  Taylor series for the first time needs to be told what the dots stand for.

### L16
- **Where:** ch00_03_practice.tex:30 (Ü atmosphere b)
- **Severity:** should-fix
- **Now:** `erklären Sie, warum sie zu hoch ist.`
- **Proposed:** `erklären Sie, warum Ihre Abschätzung zu hoch ausfällt.`
- **Reason:** „sie“ attaches to the nearest feminine noun, „die anerkannte Masse“, which is not too high.

### L17
- **Where:** ch00_03_practice.tex:42–43 (V barometer a)
- **Severity:** should-fix
- **Now:** `und aus seiner linearen¶Näherung.`
- **Proposed:** `und aus der linearen Näherung dieses Ausdrucks.`
- **Reason:** „seiner“ can only refer to „Höhengewinn“ (masculine); the approximation is of the formula.

### L18
- **Where:** ch00_03_solutions.tex:97–99 (V Caesar)
- **Severity:** should-fix
- **Now:** `am schwächsten, die Lebewesen und Ozeane¶aufnehmen und abgeben;`
- **Proposed:** `am schwächsten, denn Lebewesen und Ozeane nehmen diese Gase auf und geben sie ab;`
- **Reason:** The relative pronoun „die“ first reads as the article of „Lebewesen“ (garden path).

### L19
- **Where:** ch00_03_solutions.tex:68 and 69; terms_new.md row "shortfall"
- **Severity:** should-fix
- **Now:** `erschiene der Fehlbetrag etwas größer` / `der relative Fehlbetrag ist also`
- **Proposed:** `erschiene die Abweichung etwas größer` / `die relative Abweichung ist also`
- **Reason:** „Fehlbetrag“ is a sum of money missing; the term base already gives "relative error" as „relative
  Abweichung“ (G), and the item text says „bleibt … zurück“.

## Suggestions

### L20
- **Where:** ch00_01.tex:28–29
- **Severity:** suggestion
- **Now:** `dass das Komma um \val{s01-cc-exp-word} Stellen links von seinem Platz in¶\val{s01-cc-mant} steht, und das ergibt`
- **Proposed:** `dass das Komma gegenüber \val{s01-cc-mant} um \val{s01-cc-exp-word} Stellen nach links rückt, und das ergibt`
- **Reason:** The English says the point "moves"; the next paragraphs use „rückt“, and the movement is the idea a weak
  student needs.

### L21
- **Where:** ch00_01.tex:166
- **Severity:** suggestion
- **Now:** `von einem Meter pro Sekundenquadrat erteilt`
- **Proposed:** `von einem Meter pro Quadratsekunde erteilt`
- **Reason:** School and university sources write „Meter pro Quadratsekunde“ or „Meter pro Sekunde zum Quadrat“;
  „Sekundenquadrat“ was not found (see sources).

### L22
- **Where:** ch00_01.tex:351–352 (caption, Abbildung 0.1)
- **Severity:** suggestion
- **Now:** `Eine Wasserstoffbrücke erfordert nur einige Male so viel Energie, wie die thermische¶  Energie bei Raumtemperatur beträgt, eine kovalente Bindung etwa zweihundertmal so viel.`
- **Proposed:** `Eine Wasserstoffbrücke erfordert nur wenige Vielfache der thermischen Energie bei Raumtemperatur, eine kovalente Bindung etwa das Zweihundertfache.`
- **Reason:** „einige Male“ means "on several occasions"; the comparison clause is also heavy for a caption's first
  sentence.

### L23
- **Where:** ch00_02.tex:47–48
- **Severity:** suggestion
- **Now:** `und mit $k$¶in reziproken Tagen steht $t$ in Tagen.`
- **Proposed:** `und ist $k$ in reziproken Tagen angegeben, so ist $t$ in Tagen einzusetzen.`
- **Reason:** „steht t in Tagen“ is unidiomatic.

### L24
- **Where:** ch00_02.tex:81
- **Severity:** suggestion
- **Now:** `Die Umkehrung der Exponentialfunktion heißt \term{natürlicher Logarithmus}; mit ihm können wir`
- **Proposed:** `Die Umkehrung der Exponentialfunktion heißt \term{natürlicher Logarithmus}; er macht rückgängig, was die Exponentialfunktion bewirkt, und mit ihm können wir`
- **Reason:** The English image "undoes what the exponential does" is lost, yet Beispiel 0.2 (line 140) refers back to
  „die Regel, dass der Logarithmus die Exponentialfunktion rückgängig macht“.

### L25
- **Where:** ch00_02.tex:88–89
- **Severity:** suggestion
- **Now:** `Wie die¶Exponentialfunktion nimmt er nur eine reine Zahl als Argument.`
- **Proposed:** `Wie bei der Exponentialfunktion muss sein Argument eine reine Zahl sein.`
- **Reason:** „nimmt … als Argument“ is a calque of "takes … as its argument".

### L26
- **Where:** ch00_02.tex:174–175
- **Severity:** suggestion
- **Now:** `ein Faktor zwei erhöht sie um¶\val{s02-log2} und \val{s02-ln2}.`
- **Proposed:** `ein Faktor zwei erhöht sie um \val{s02-log2} bzw. \val{s02-ln2}.`
- **Reason:** German marks the pairing ("respectively") explicitly.

### L27
- **Where:** ch00_02.tex:194 and 198 (Aus der Praxis)
- **Severity:** suggestion
- **Now:** `Das Fenster umfasst nur` / `Breite des Fensters`
- **Proposed:** `Der Bereich umfasst nur` / `Breite des Bereichs`
- **Reason:** The box title and first sentence say „Bereich“; „Fenster“ appears without introduction (English
  "window").

### L28
- **Where:** ch00_02.tex:450 and 461
- **Severity:** suggestion
- **Now:** `ist die Zeit unterwegs` / `für das Volumen unterwegs`
- **Proposed:** `ist die laufende Zeit` / `für das laufende Volumen`
- **Reason:** „laufende Variable“ is the usual German phrase; „das Volumen unterwegs“ sounds odd.

### L29
- **Where:** ch00_02.tex:486
- **Severity:** suggestion (locked phrase; see "for OS")
- **Now:** `dass $t$ über alle Grenzen wächst`
- **Proposed:** `dass $t$ unbegrenzt wächst`
- **Reason:** In a sentence about the „obere Grenze“ of an integral, „über alle Grenzen“ plays on the integration
  limit and can confuse a beginner.

### L30
- **Where:** ch00_02.tex:501
- **Severity:** suggestion
- **Now:** `Jeder Kern zerfällt genau einmal, gleichgültig, wie groß die Halbwertszeit ist, wie es sein muss.`
- **Proposed:** `Jeder Kern zerfällt, wie es sein muss, genau einmal, gleichgültig, wie groß die Halbwertszeit ist.`
- **Reason:** At the end, „wie es sein muss“ attaches to the half-life clause.

### L31
- **Where:** ch00_02.tex:228 (caption, Abbildung 0.2)
- **Severity:** suggestion
- **Now:** `Eine exponentielle Abnahme fällt auf einer linearen Achse immer langsamer ab`
- **Proposed:** `Eine exponentiell abnehmende Größe fällt auf einer linearen Achse immer langsamer ab`
- **Reason:** „eine Abnahme fällt ab“ is a tautology.

### L32
- **Where:** ch00_02.tex:532; titles.md
- **Severity:** suggestion (title, for OS)
- **Now:** `\subsection{Exponentialfunktionen als Geraden}`
- **Proposed:** `\subsection{Halblogarithmische Diagramme}`
- **Reason:** Read literally the title says that exponentials are straight lines; the subsection is about the plot
  that makes them straight, and „halblogarithmisches Diagramm“ is its locked term.

### L33
- **Where:** ch00_03.tex:72–73
- **Severity:** suggestion
- **Now:** `ist also plausibel eine einzige Schicht¶von Molekülen.`
- **Proposed:** `ist also vermutlich eine einzige Schicht von Molekülen.`
- **Reason:** Adverbial „plausibel“ is a calque of "plausibly".

### L34
- **Where:** ch00_03.tex:113; ch00_03_practice.tex:19 (notes.md 10, "bulk oil")
- **Severity:** suggestion
- **Now:** `wenn er die Dichte von gewöhnlichem flüssigem Öl hatte.` / `dass er die Dichte von gewöhnlichem flüssigem Öl hat.`
- **Proposed:** `wenn er dieselbe Dichte hatte wie das Öl selbst.` / `dass er dieselbe Dichte hat wie das Öl selbst.`
- **Reason:** The film is liquid oil too; "bulk" contrasts the film with the oil in quantity, which „das Öl selbst“
  says plainly.

### L35
- **Where:** ch00_03.tex:114–115
- **Severity:** suggestion
- **Now:** `die schwarzen Stellen von Seifenhäutchen, deren Dicke andere zu¶\SI{\val{s03-ra-soap}}{\nano\metre} gemessen hatten, \val{s03-ra-soapratio}-mal so viel.`
- **Proposed:** `die schwarzen Stellen von Seifenfilmen, deren Dicke andere zu \SI{\val{s03-ra-soap}}{\nano\metre} gemessen hatten, also \val{s03-ra-soapratio}-mal so dick.`
- **Reason:** „so viel“ fits amounts; the comparison is of thickness. German colloid texts speak of (schwarzen)
  Seifenfilmen or Seifenlamellen.

### L36
- **Where:** ch00_03.tex:149
- **Severity:** suggestion
- **Now:** `versetzte, ihre Sprengkraft auf`
- **Proposed:** `versetzte, die Sprengkraft der Explosion auf`
- **Reason:** „ihre“ first attaches to „Druckwelle“, the nearer feminine noun.

### L37
- **Where:** ch00_03.tex:312–313
- **Severity:** suggestion
- **Now:** `ist dieselbe Gerade weit weniger¶nachsichtig,`
- **Proposed:** `taugt dieselbe Gerade weit weniger,`
- **Reason:** „nachsichtig“ personifies the line; the paragraph's last sentence already uses „taugt“.

### L38
- **Where:** ch00_01_practice.tex:31–32
- **Severity:** suggestion
- **Now:** `verschieden, die eine Person als¶$E_\mathrm{m}=hc/(N_\mathrm{A}\lambda)$, die andere als`
- **Proposed:** `verschieden, als $E_\mathrm{m}=hc/(N_\mathrm{A}\lambda)$ und als`
- **Reason:** „die eine Person … die andere“ is stiff; the item needs only the two expressions.

### L39
- **Where:** ch00_02_solutions.tex:132
- **Severity:** suggestion
- **Now:** `die Steigung steigt also durch null`
- **Proposed:** `die Steigung geht also von negativen zu positiven Werten über`
- **Reason:** „steigt durch null“ is a calque; the wording matches the maximum criterion in 0.2.

### L40
- **Where:** ch00_03_solutions.tex:73–74
- **Severity:** suggestion
- **Now:** `Oberhalb dieser Höhe liest man¶eine Höhe am Barometer mit dem Logarithmus ab.`
- **Proposed:** `Oberhalb dieser Höhe berechnet man die Höhe aus dem Barometerstand mit dem Logarithmus.`
- **Reason:** One reads a pressure off a barometer and computes the height; „Höhe … Höhe“ also repeats.

### L41
- **Where:** ch00_03.tex:33–34
- **Severity:** suggestion
- **Now:** `Die¶genäherten Behandlungen brauchen nichts davon.`
- **Proposed:** `Die Näherungen brauchen nichts davon.`
- **Reason:** „genäherte Behandlung“ is a literal rendering of "approximate treatment".

## Free sources consulted (6 phrases)

- „photometrisches Strahlungsäquivalent“ (K_cd): German Wikipedia „Candela“ uses exactly this term. Translator's
  choice confirmed.
- „Abklinglagerung“: Swiss BAG guidance ("Abklinglagerung … für alle Radionuklide mit einer Halbwertszeit von weniger
  als 100 Tagen") and Universität Ulm („Abklinglager“). Confirmed.
- „Strahlenschutztresor“: DIN 6850 title „Strahlenschutzbehälter, Strahlenschutztische und Strahlenschutztresore …“.
  Confirmed.
- Pockels' trough: German Wikipedia „Agnes Pockels“ calls the device „Schieberinne“ and says nothing of the
  material; „Blechtrog“ follows the English "tin trough" and is fine.
- „Meter pro Sekundenquadrat“: Lernhelfer, Studyflix and Wikibooks write „Meter pro Quadratsekunde“ or „Meter pro
  Sekunde zum Quadrat“; the form with „Sekundenquadrat“ did not appear (absence in a search is weak evidence) (L21).
- Black soap films: German course material and IUPAC terminology speak of „schwarzen Filmen“ of Seifenlamellen
  (L35).

## Translator's notes, new terms and titles

**notes.md (10 items).** 1 accept (i, f, rms explained; move the rms gloss, L7). 2 accept; add s (surface) to the
stil_de.md §4a table. 3 accept. 4 accept. 5 accept (term base G). 6 accept. 7 accept. 8 accept. 9 for OS (below);
my view: name „Stammfunktion“ once. 10 accept Braunschweig, „relative Dichte“, „Tasse („cup“)“ and the table's
„Strahlungsäquivalent“; for "bulk oil" see L34.

**terms_new.md (27 terms).** Accept 26: Zerfallskonstante, Eulersche Zahl, Tangente/Sekante, Logarithmengesetze,
arithmetisches Mittel, Serumhalbwertszeit, Packungsbeilage, Wirkstoff, photometrisches Strahlungsäquivalent (WP
Candela), Lichtstärke, relative Standardunsicherheit, the BIPM/CGPM names, definierte Einheit, Referenzmenge,
US-Standardatmosphäre, Skalierungsgesetz, Rückstellkraft (already in term base D), relative Dichte, Bogenmaß/Grad,
Pendelkörper, Höhengewinn, Strahlenschutztresor (DIN 6850), Abklinglagerung (BAG), (Blech-)Trog, and the subscripts
rms, i, f and s (two rows, explained once). Change 1: "shortfall" → „Abweichung“ / „relative Abweichung“, not
„Fehlbetrag“ (L19).

**titles.md.** The titles follow stil_de.md §5a: short noun phrases, nothing borrowed. Good choices: „Die
Einheitenprobe“, „Abklinglagerung von Iod-131“, „Ölfilm und Moleküllänge“, „Vom Teich zum Trog“, and dropping "in
physical chemistry" from 0.2. One change proposed: „Exponentialfunktionen als Geraden“ → „Halblogarithmische
Diagramme“ (L32). Minor: some subsection titles carry an article („Die Kettenregel“, „Das Integral als Fläche“), most
do not („Ableitungsregeln“); editor's choice.

**Clarity of the elementary math.** The German explanations of powers, logarithms, derivatives, integrals and the
Taylor series are as complete and as stepwise as the English; operations are named („Logarithmieren beider
Seiten“), and the rules are derived, not listed. The places where a weak student could stumble are L5 (null), L6
(„stetig“), L9 (dx/x), L15 (the dots of the series) and L24 (the "undo" image).

## Counts

| Severity | Count |
| --- | --- |
| error | 2 |
| should-fix | 17 |
| suggestion | 22 |
| **total** | **41** |

## Verdict

Physics and mathematics are carried over correctly: every sign, condition, limit, unit and direction of change
matches the English, the structure is identical, the term base and the subscript rules are followed, and the
German reads as competent textbook prose. The two errors are the English word values and dates in the print (L1,
which will vanish once the pending `strings/ch00_*.py` hold German values, plus one `-mal` in the source) and one
word-order collision (L2). Most should-fix items are pronouns and relative clauses that attach to the wrong noun.
Once those are fixed, the chapter can be released.

## For OS

1. **„Stammfunktion“ (notes.md 9).** The English never names the antiderivative in 0.2, but uses "antiderivative"
   from Chapter 2 on (ch02_03, ch15_01, ch16_03 solutions). I recommend naming it once in 0.2 in both editions
   („Eine solche Funktion heißt \term{Stammfunktion} und wird …“); every German student knows the word from school.
2. **„wächst über alle Grenzen“** (term base G, locked) next to the „obere Grenze“ of an integral (L29): keep the
   locked phrase, or allow „unbegrenzt“ in sentences about integration limits?
3. **Build gate for word values.** Chapter 0 built and printed with 14 English word values (L1) without a warning.
   The build check could fail when a word value has no German entry.
4. **stil_de.md §4a additions:** s in A_s (surface), and rms, i, f, to the list of explained English subscripts
   (notes.md 1–2).
5. **Stahlflasche** (L10) applies the provisional choice of os_items_full.md 1; the term base row still locks
   „Stahlzylinder“.

## English-source issues

- 0.2 introduces the antiderivative ("Such a function is written ∫f dx") without naming it, while Chapter 2 and later
  solutions use the word "antiderivative" as known (see For OS 1).
- Figure 0.3 caption: "the U.S. Standard Atmosphere at 1600 m, a tabulated model value in which the air cools with
  height". A value does not contain cooling air; "from a tabulated model in which the air cools with height" is
  meant. (The German copies the same wording.)
