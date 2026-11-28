# Language and science flags: German Chapter 10 (Sections 10.1, 10.2, 10.3, 10.5; 10.4 terms only)

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5), 2026-11-22.
Role file `translations/de/agents/checker_lang_de.md` (v1). Read in full: `translations/de/spec/stil_de.md`,
`translations/de/spec/termbase_de_book.md` (v0.3, all sections), `translations/de/agents/translator_de.md`,
`translations/de/checks/lang_flags.md` (pilot), CLAUDE.md rules 1–4; the translator's `checks/ch10/notes.md`,
`terms_new.md`, `titles.md`, `english_issues.md`. Compared paragraph by paragraph `book/src/ch10_0{1,2,3,5}{,_practice,_solutions}.tex`
with `translations/de/src/` (same names); for 10.4 only the term consistency with the rest of the chapter and the diff of the
`eqchain` switch. Figure strings out of scope (brief).

Printed text: `translations/de/de_ch10.pdf` (build 14:32), read with `pdftotext`. That build contains German 10.1, 10.2, 10.4,
practice and solutions, but the **English** main text of 10.3 and 10.5 (and the opener's section list shows the English
titles of 10.3 and 10.5); the word-order check for 10.3 and 10.5 was therefore done on the LaTeX source, with a script that
lists every place where two inline formulas, a formula and a `\val`/`\SI`, or a `\ref` and a formula meet with only space
between them.

Line numbers refer to the German files. "Now" quotes are whitespace-normalized where the source breaks the line; the
replacement is meant for the same text with its original line breaks. Severity: **error** (wrong, or reads as wrong math
or physics), **should-fix** (a native editor would change it), **suggestion** (clear improvement, editor's choice).

## Mechanical results

- Same `\label`, `\ref`/`\eqref`, `\begin{…}` environments, `\term` counts, `\SI` counts, `\caption`, `\step`, `\eqbreak`,
  `\practiceitem`/`\challengeitem`/`\solution` keys and order as the English in all 15 files of 10.1–10.5.
- `\val` keys: same multiset everywhere. Order differs only where German word order moves a key: 10.2 (5 positions,
  `s102-yt-fold/h`, `s102-f2-inv0/inv1/tmax`), 10.3 (2, `s103-n-fac/T`), 10.4 (12, pilot), 10.5 (7), 10.5 practice (3).
  All checked; correct.
- 10.4: the working-tree diff against the reviewed pilot changes only the ten displays from `align` to `eqchain` with
  `\eqbreak` (32 lines); no word changed. Terms of 10.4 agree with the rest of the chapter: `\khin`/`\krueck` and `\Eahin`
  as in 10.3, „Hinreaktion/Rückreaktion", „Hochdruckgrenzfall" (regime) as in 10.5, „empfohlen", „Datenbewertung",
  „Rekombination", „einzelner (umkehrbarer) Schritt" before „Elementarschritt" is defined in 10.5 (as in the English),
  „Arrhenius-Diagramm (auch Arrhenius-Plot)", „Reaktionsverlauf". No conflict found.
- No „du"; „Sie" only in items, challenges and „Jetzt Sie"; no decimal point in German text or math; „…" quotes; no
  em dash; no English left except the §3b glosses. `\term` holds German terms. Box names as in stil_de.md §5.

## Flags

### L1
- **Where:** ch10_05.tex:38–39
- **Severity:** error
- **Now:** „hat $v=k[\mathrm{A}]^2$, wobei nach der Konvention aus Abschnitt~\ref{sec-ch10-rates} $v=-\tfrac{1}{2}\,\mathrm{d}[\mathrm{A}]/\mathrm{d}t$ ist."
- **Proposed:** „hat $v=k[\mathrm{A}]^2$, wobei $v=-\tfrac{1}{2}\,\mathrm{d}[\mathrm{A}]/\mathrm{d}t$ ist, nach der Konvention aus Abschnitt~\ref{sec-ch10-rates}."
- **Reason:** The print reads „Abschnitt 10.1 v = −½ d[A]/dt", a section number running into a formula (stil_de.md §3a).

### L2
- **Where:** ch10_02.tex:417–418 and 421 (box „Gleichmäßiger Abbau des Blutalkohols"); ch10_02_practice.tex:37–38 and 83–84
- **Severity:** error
- **Now:** (a) „in dem die Ausscheidung in erste Ordnung übergeht"; (b) „solange die Ausscheidung nullter Ordnung bleibt"; (c) „wo die Ausscheidung in erste Ordnung übergeht"; (d) „behandeln Sie die Ausscheidung als erster Ordnung"
- **Proposed:** (a) „in dem der Abbau in erste Ordnung übergeht"; (b) „solange der Abbau nullter Ordnung bleibt"; (c) „wo der Abbau in erste Ordnung übergeht"; (d) „behandeln Sie den Abbau als Vorgang erster Ordnung"
- **Reason:** Ethanol is removed by liver metabolism, not excreted; German Wikipedia (Blutalkoholkonzentration) says „Abbau" or „Ethanolelimination" and keeps „ausgeschieden" for the small unchanged part. The box itself says „Die Leber baut Ethanol … ab". (d) is also ungrammatical („als erster Ordnung").

### L3
- **Where:** ch10_01.tex:45–47
- **Severity:** should-fix
- **Now:** „Bei einem Reaktanten sind sowohl $\nu_\mathrm{J}$ negativ als auch die Konzentration fallend, sodass $v$ positiv ist"
- **Proposed:** „Bei einem Reaktanten ist $\nu_\mathrm{J}$ negativ, und die Konzentration fällt, sodass $v$ positiv ist"
- **Reason:** A predicative participle („fallend") paired with an adjective in „sowohl … als auch" is an English construction.

### L4
- **Where:** ch10_01.tex:152–154
- **Severity:** should-fix
- **Now:** „so bleibt die Geschwindigkeitskonstante in molaren Einheiten gleich der in Moleküleinheiten, multipliziert mit dem Faktor hoch Gesamtordnung minus eins."
- **Proposed:** „so ist die Geschwindigkeitskonstante in molaren Einheiten gleich der in Moleküleinheiten, multipliziert mit dem Faktor hoch Gesamtordnung minus eins."
- **Reason:** „bleibt … gleich" reads as "stays unchanged", the opposite of the point; "leaves" is a calque here.

### L5
- **Where:** ch10_01.tex:225–232
- **Severity:** should-fix
- **Now:** (a) „lagert sich Stickstoffdioxid paarweise zu farblosem Distickstofftetroxid zusammen"; (b) „sind am Ende etwa \val{s101-f-dimpct}\,\% des Stickstoffdioxids gepaart"; (c) „des ungepaarten Gases"
- **Proposed:** (a) „dimerisiert Stickstoffdioxid zu farblosem Distickstofftetroxid"; (b) „sind am Ende etwa \val{s101-f-dimpct}\,\% des Stickstoffdioxids dimerisiert"; (c) „des nicht dimerisierten Gases"
- **Reason:** "pairs up/paired/unpaired" are calques; a German chemist says „dimerisieren" (and „gepaart" suggests electron pairing).

### L6
- **Where:** ch10_01.tex:234–235
- **Severity:** should-fix
- **Now:** „Die Extinktion des braunen Gases ist hier kein besserer Führer;"
- **Proposed:** „Die Extinktion des braunen Gases ist hier ebenso wenig zuverlässig;"
- **Reason:** Calque of "no truer a guide"; „Führer" is not used for a measured signal.

### L7
- **Where:** ch10_01.tex:248
- **Severity:** should-fix
- **Now:** „und bis \val{s101-fp-year} kamen Blitze auf etwa \SI{\val{s101-fp-ns}}{\nano\second}."
- **Proposed:** „und bis \val{s101-fp-year} lösten Blitze etwa \SI{\val{s101-fp-ns}}{\nano\second} auf."
- **Reason:** „kamen … auf" first reads as „aufkommen" (arose); the English says the flashes resolved 1 ns, parallel to „löste … auf" before.

### L8
- **Where:** ch10_01.tex:426–428
- **Severity:** should-fix
- **Now:** „und eine doppelt-logarithmische Auftragung von $k_\mathrm{eff}$ gegen $[\mathrm{B}]_0$ liefert $\beta$ als Steigung"
- **Proposed:** „und ein doppelt-logarithmisches Diagramm von $k_\mathrm{eff}$ gegen $[\mathrm{B}]_0$ liefert $\beta$ als Steigung"
- **Reason:** Term base (B, Kap. 0) locks "log-log plot" as „doppelt-logarithmisches Diagramm".

### L9
- **Where:** ch10_01_practice.tex:91; ch10_01_solutions.tex:146; ch10_03_practice.tex:53; ch10_03_solutions.tex:88–89; ch10_05.tex:449; ch10_05_practice.tex:108–109
- **Severity:** should-fix
- **Now:** (a) „muss innerhalb von \val{s101-c3-pct}\,\% ihres Anfangswerts bleiben"; (b) „innerhalb von \val{s101-c3-pct}\,\% seines Anfangswerts bleibt"; (c) „nach der es innerhalb von \val{s103-p6-pct}\,\% seines Endwerts bleibt"; (d) „Das Verhältnis liegt innerhalb von \val{s103-p6-pct}\,\% seines Endwerts"; (e) „bleibt sie innerhalb von \val{s105-tol}\,\% von $k_0$"; (f) „bis es innerhalb von \val{s105-c3-pct}\,\% seines quasistationären Werts liegt"
- **Proposed:** (a) „darf höchstens um \val{s101-c3-pct}\,\% von ihrem Anfangswert abweichen"; (b) „um höchstens \val{s101-c3-pct}\,\% von seinem Anfangswert abweicht"; (c) „nach der es um höchstens \val{s103-p6-pct}\,\% von seinem Endwert abweicht"; (d) „Das Verhältnis weicht um höchstens \val{s103-p6-pct}\,\% von seinem Endwert ab"; (e) „weicht sie um höchstens \val{s105-tol}\,\% von $k_0$ ab"; (f) „bis es um höchstens \val{s105-c3-pct}\,\% von seinem quasistationären Wert abweicht"
- **Reason:** Calque of "within x % of", already flagged in the pilot (L23); „innerhalb von 1 % seines Werts" also reads as "inside 1 % of the value".

### L10
- **Where:** ch10_02.tex:7, 436, 450 (table header), 465, 470, 485; ch10_02_solutions.tex:69
- **Severity:** should-fix
- **Now:** (a) „die Auftragung, die über mehrere Halbwertszeiten gerade bleibt"; (b) „gibt die gerade Auftragung die Ordnung an"; (c) „Gerade Auftragung"; (d) „gegen $t$ ist gerade, was die zweite Ordnung anzeigt"; (e) „Die Steigung der geraden Auftragung"; (f) „Nur die Auftragung, die zur Ordnung einer Reaktion passt, ist gerade;"; (g) „Nur $\ln c_\mathrm{A}$ gegen $t$ ist gerade,"
- **Proposed:** (a) „die Auftragung, die über mehrere Halbwertszeiten linear bleibt"; (b) „gibt die lineare Auftragung die Ordnung an"; (c) „Lineare Auftragung"; (d) „gegen $t$ ist linear, was die zweite Ordnung anzeigt"; (e) „Die Steigung der linearen Auftragung"; (f) „Nur die Auftragung, die zur Ordnung einer Reaktion passt, ist linear;"; (g) „Nur $\ln c_\mathrm{A}$ gegen $t$ ist linear,"
- **Reason:** German calls a plot „linear" (or says „ergibt eine Gerade"); „gerade Auftragung", especially as a table header, also reads as "even" or "just". „sehen nahezu gerade aus" (504) can stay.

### L11
- **Where:** ch10_02.tex:100–101
- **Severity:** should-fix
- **Now:** „und die Konzentration fällt entlang einer nahezu geraden Linie der Steigung $-k[\mathrm{A}]_0$, deren Betrag"
- **Proposed:** „und die Konzentration fällt nahezu linear mit der Steigung $-k[\mathrm{A}]_0$, deren Betrag"
- **Reason:** Term base G: „nicht: gerade Linie, Gerade von Steigung".

### L12
- **Where:** ch10_02.tex:266–267
- **Severity:** should-fix
- **Now:** „so ist die Zahl der Zusammentreffen pro Volumen- und Zeiteinheit zweifach proportional zur Konzentration von A, einmal für jeden Partner."
- **Proposed:** „so enthält die Zahl der Zusammentreffen pro Volumen- und Zeiteinheit die Konzentration von A zweimal als Faktor, einmal für jeden Partner."
- **Reason:** „zweifach proportional" has no meaning in German ("twice over" is lost).

### L13
- **Where:** ch10_03.tex:5–7 (Kernaussage)
- **Severity:** should-fix
- **Now:** „mit einer Geschwindigkeit, die die Summe ihrer Geschwindigkeitskonstanten festlegt, und deren Verhältnis ist die Gleichgewichtskonstante $K_\mathrm{c}$;"
- **Proposed:** „mit einer Geschwindigkeit, die von der Summe ihrer Geschwindigkeitskonstanten bestimmt wird; deren Verhältnis ist die Gleichgewichtskonstante $K_\mathrm{c}$;"
- **Reason:** With two feminine nouns, „die die Summe … festlegt" first reads "a rate that fixes the sum", the reverse of the claim.

### L14
- **Where:** ch10_03.tex:161–163
- **Severity:** should-fix
- **Now:** „legt das Verhältnis der beiden Geschwindigkeitskonstanten fest, während ihre Größe, und mit ihr die Relaxationszeit, Sache der Kinetik ist."
- **Proposed:** „legt das Verhältnis der beiden Geschwindigkeitskonstanten fest, während deren Beträge, und mit ihnen die Relaxationszeit, Sache der Kinetik sind."
- **Reason:** „ihre Größe" (singular) attaches to the subject, die freie Standardreaktionsenthalpie; the English means the sizes of the rate constants.

### L15
- **Where:** ch10_03.tex:208–210
- **Severity:** should-fix
- **Now:** „Er besteht sie innerhalb der Zuverlässigkeit, die die Datenbewertung für die Geschwindigkeitskonstanten angibt, eines Faktors \val{s103-n-fd} für die Dissoziation und \val{s103-n-fr} für die Rekombination."
- **Proposed:** „Die Prüfung ist bestanden, denn die Abweichung liegt innerhalb der Zuverlässigkeit, die die Datenbewertung für die Geschwindigkeitskonstanten angibt: Faktor \val{s103-n-fd} für die Dissoziation und \val{s103-n-fr} für die Rekombination."
- **Reason:** „Er besteht sie" makes the comparison pass itself, and the genitive apposition „eines Faktors" dangles.

### L16
- **Where:** ch10_03.tex:309–310
- **Severity:** should-fix
- **Now:** „mit einer Geschwindigkeitskonstante, die kaum eine Bedingung ändert."
- **Proposed:** „mit einer Geschwindigkeitskonstante, auf die kaum eine äußere Bedingung Einfluss hat."
- **Reason:** Both nouns are singular, so the natural reading is "a rate constant that hardly changes any condition".

### L17
- **Where:** ch10_03.tex:324–326
- **Severity:** should-fix
- **Now:** „Ohne ihre rechte Seite beschriebe diese Gleichung den Zerfall von B allein, den die einzelne Exponentialfunktion $Q\mathrm{e}^{-k_2t}$ löst, so wie $C\mathrm{e}^{-st}$ die Gleichung für $u$ gelöst hat."
- **Proposed:** „Ohne ihre rechte Seite beschriebe diese Gleichung den Zerfall von B allein; gelöst würde sie von der einzelnen Exponentialfunktion $Q\mathrm{e}^{-k_2t}$, so wie $C\mathrm{e}^{-st}$ die Gleichung für $u$ gelöst hat."
- **Reason:** „den" refers to „Zerfall": a function does not solve a decay, it solves the equation.

### L18
- **Where:** ch10_03.tex:329–334
- **Severity:** should-fix
- **Now:** „…hebt die beiden Terme mit $Q$ auf, sodass die linke Seite zu [abgesetzte Gleichung] wird. Das muss zu jeder Zeit"
- **Proposed:** „…hebt die beiden Terme mit $Q$ auf, sodass sich für die linke Seite [abgesetzte Gleichung] ergibt. Das muss zu jeder Zeit" (better: „…, und für die linke Seite ergibt sich" before the display, then „Das muss …" after it, dropping „wird.")
- **Reason:** The verb „wird." stands alone after the display (stil_de.md §3a, pilot L18).

### L19
- **Where:** ch10_03_solutions.tex:8
- **Severity:** should-fix
- **Now:** „Ihr Betrag, weniger als die Hälfte von $RT$, bedeutet"
- **Proposed:** „Der Betrag von $\Delta_\mathrm{r}G^\circ$, weniger als die Hälfte von $RT$, bedeutet"
- **Reason:** After „die $\beta$-Form ist also begünstigt", „Ihr" attaches to the β form.

### L20
- **Where:** ch10_05.tex:219–220
- **Severity:** should-fix
- **Now:** „und ein Stoßpartner führt die Energie der neuen Bindung ab, ohne die das Paar wieder auseinanderflöge."
- **Proposed:** „und ein Stoßpartner führt die Energie der neuen Bindung ab; ohne ihn flöge das Paar wieder auseinander."
- **Reason:** „ohne die" refers to the energy or the bond, which states the wrong cause; the English means "without the third body".

### L21
- **Where:** ch10_05.tex:316–317
- **Severity:** should-fix
- **Now:** „Die Division durch $k_4[\mathrm{HBr}]/(k_3[\mathrm{Br_2}])$ ist dann eine Multiplikation mit ihrem Kehrwert,"
- **Proposed:** „Die Division durch $k_4[\mathrm{HBr}]/(k_3[\mathrm{Br_2}])$ ist dann eine Multiplikation mit dem Kehrwert dieses Ausdrucks,"
- **Reason:** „ihrem" refers to „Division".

### L22
- **Where:** ch10_05.tex:372–373; ch10_05_practice.tex:20; ch10_05_solutions.tex:26–28
- **Severity:** should-fix
- **Now:** (a) „wird in Schritt 1 gebildet und in den Schritten $-1$ und 2 verloren"; (b) „das in Schritt 1 gebildet und in den Schritten $-1$ und 2 verloren wird"; (c) „und in den Schritten $-1$ und 2 mit den Geschwindigkeiten $k_{-1}[\mathrm{OONO}]$ und $k_2[\mathrm{OONO}][\mathrm{NO}]$ verloren."
- **Proposed:** (a) „wird in Schritt 1 gebildet und geht in den Schritten $-1$ und 2 verloren"; (b) „das in Schritt 1 gebildet wird und in den Schritten $-1$ und 2 verloren geht"; (c) „und in den Schritten $-1$ und 2 mit den Geschwindigkeiten $k_{-1}[\mathrm{OONO}]$ und $k_2[\mathrm{OONO}][\mathrm{NO}]$ verbraucht."
- **Reason:** „verlieren" has no passive in this sense („wird verloren"); 10.5 line 162 already has the correct „verloren geht".

### L23
- **Where:** ch10_05_practice.tex:45–46
- **Severity:** should-fix
- **Now:** „und \SI{\val{s105-p1}}{\bar} Stickstoff enthalten ${\val{s105-n5-cn2-m}\times10^{\val{s105-n5-cn2-e}}}\ \molekuel\,\mathrm{cm^{-3}}$."
- **Proposed:** „und Stickstoff bei \SI{\val{s105-p1}}{\bar} enthält ${\val{s105-n5-cn2-m}\times10^{\val{s105-n5-cn2-e}}}\ \molekuel\,\mathrm{cm^{-3}}$."
- **Reason:** Agreement („1 bar … enthalten"); „Stickstoff bei 1 bar" is the German phrase.

### L24
- **Where:** ch10_05_solutions.tex:91–93
- **Severity:** should-fix
- **Now:** „wenn $[\mathrm{N_2}]$ das \val{s105-p6-fac}-Fache von ${\val{s105-n5-kinf-m}\times10^{\val{s105-n5-kinf-e}}}\ \mathrm{s^{-1}}$ beträgt, geteilt durch ${\val{s105-n5-c0-m}\times10^{\val{s105-n5-c0-e}}}$ $\kcm$, also"
- **Proposed:** „wenn $[\mathrm{N_2}]$ gleich dem \val{s105-p6-fac}-Fachen von ${\val{s105-n5-kinf-m}\times10^{\val{s105-n5-kinf-e}}}\ \mathrm{s^{-1}}$, geteilt durch ${\val{s105-n5-c0-m}\times10^{\val{s105-n5-c0-e}}}$ $\kcm$, ist, also"
- **Reason:** „geteilt durch" after the finite verb hangs outside the quantity it belongs to.

### L25
- **Where:** ch10_02.tex:214, 228; ch10_02_practice.tex:9, 11, 75; ch10_03.tex:373, 452, 471, 495; ch10_03_practice.tex:37
- **Severity:** should-fix
- **Now:** „des Kohlenstoffs-14" (5×), „des (anfänglichen/bei $t=0$ vorhandenen) Molybdäns-99" (5×)
- **Proposed:** „des Kohlenstoff-14", „des (anfänglichen/bei $t=0$ vorhandenen) Molybdän-99"
- **Reason:** A hyphenated compound inflects at its end, and a number does not inflect; the genitive -s inside the compound is wrong (German Wikipedia avoids it with „des ¹⁴C").

### L26
- **Where:** ch10_03.tex:23 (subsection title)
- **Severity:** should-fix
- **Now:** „Annäherung mit der Summe der Geschwindigkeitskonstanten"
- **Proposed:** „Annäherung an das Gleichgewicht"
- **Reason:** The title does not say what the sum does („approach with the sum"); stil_de.md §5a asks for a short noun phrase from the content.

## Suggestions

### L27
- **Where:** ch10_01.tex:77 and 97 (caption)
- **Severity:** suggestion
- **Now:** „die Reaktionsgeschwindigkeit ist also das Negative dieser Steigung" / „Die Reaktionsgeschwindigkeit ist das Negative der Steigung der Tangente an die Sauerstoffkurve"
- **Proposed:** „die Reaktionsgeschwindigkeit ist also diese Steigung mit umgekehrtem Vorzeichen" / „Die Reaktionsgeschwindigkeit ist die Steigung der Tangente an die Sauerstoffkurve mit umgekehrtem Vorzeichen"
- **Reason:** „das Negative" outside algebra reads as "the bad side".

### L28
- **Where:** ch10_01.tex:110
- **Severity:** suggestion
- **Now:** „einem Produkt der Konzentrationen, jede in eine Potenz erhoben,"
- **Proposed:** „einem Produkt der Konzentrationen, jede mit einem eigenen Exponenten potenziert,"
- **Reason:** „in eine Potenz erheben" needs an ordinal („in die zweite Potenz").

### L29
- **Where:** ch10_01.tex:210
- **Severity:** suggestion
- **Now:** „und dem folgt ein gewöhnliches Manometer mühelos."
- **Proposed:** „was ein gewöhnliches Manometer mühelos verfolgt."
- **Reason:** „dem folgt" first reads as "after that follows".

### L30
- **Where:** ch10_01.tex:230–231; ch10_03.tex:133–134
- **Severity:** suggestion
- **Now:** „der Druck fällt von \SI{\val{s101-f-p0}}{\kilo\pascal} gegen \SI{\val{s101-f-pend}}{\kilo\pascal} statt gegen die \SI{\val{s101-f-pinf}}{\kilo\pascal} des ungepaarten Gases" / „Eine Lösung aus reiner $\alpha$-Lactose steigt gegen den Gleichgewichtsanteil von $\beta$, \val{s103-lac-feq}, und eine aus reiner $\beta$-Lactose fällt gegen ihn"
- **Proposed:** „der Druck fällt von \SI{\val{s101-f-p0}}{\kilo\pascal} auf \SI{\val{s101-f-pend}}{\kilo\pascal} zu statt auf die \SI{\val{s101-f-pinf}}{\kilo\pascal} des nicht dimerisierten Gases" / „Bei einer Lösung aus reiner $\alpha$-Lactose steigt der $\beta$-Anteil auf den Gleichgewichtswert \val{s103-lac-feq} zu, bei einer aus reiner $\beta$-Lactose fällt er auf ihn zu"
- **Reason:** „steigen/fallen gegen" for "toward" is not idiomatic outside limits („geht gegen null" stays).

### L31
- **Where:** ch10_01.tex:253; ch10_05.tex:153
- **Severity:** suggestion
- **Now:** „Reaktantkonzentrationen"
- **Proposed:** „Reaktantenkonzentrationen"
- **Reason:** Weak noun (der Reaktant, des Reaktanten) takes the linking -en, like „Patientenakte".

### L32
- **Where:** ch10_01.tex:394 (title); titles.md
- **Severity:** suggestion
- **Now:** „Isolierung eines Reaktanten"
- **Proposed:** „Isolation eines Reaktanten"
- **Reason:** The text says „Isolation eines Reaktanten" (21) and „Isolationsmethode"; one word throughout.

### L33
- **Where:** ch10_01.tex:434
- **Severity:** suggestion
- **Now:** „wie lange Methan in der Luft überdauert."
- **Proposed:** „wie lange Methan in der Luft verbleibt."
- **Reason:** „überdauern" is normally transitive.

### L34
- **Where:** ch10_01_practice.tex:57–58, 71
- **Severity:** suggestion
- **Now:** „Welche Größe würden Sie verwenden, um die folgenden Reaktionen zu verfolgen, Extinktion, Druck oder Leitfähigkeit, und warum?" / „liegt in riesigem Überschuss vor"
- **Proposed:** „Welche Messgröße – Extinktion, Druck oder Leitfähigkeit – würden Sie verwenden, um die folgenden Reaktionen zu verfolgen, und warum?" / „liegt in sehr großem Überschuss vor"
- **Reason:** The trailing list hangs between two clauses; „riesig" is colloquial.

### L35
- **Where:** ch10_02.tex:5–6 (Kernaussage); 164 (caption)
- **Severity:** suggestion
- **Now:** „ein Zerfall erster Ordnung halbiert sich in einer festen Zeit" / „Ein Zerfall erster Ordnung halbiert sich in gleichen Zeiten"
- **Proposed:** „bei einem Zerfall erster Ordnung halbiert sich die Konzentration in einer festen Zeit" / „Bei einem Zerfall erster Ordnung halbiert sich die Konzentration in gleichen Zeiten"
- **Reason:** A decay does not halve; the English is equally loose ("decay halves"), German makes the slip more visible. Caption second clause then needs „und ist daher" → „, daher ist er".

### L36
- **Where:** ch10_02.tex:126–127
- **Severity:** suggestion
- **Now:** „mit einer festen Wahrscheinlichkeit pro Zeiteinheit, die Temperatur und chemische Bindung kaum ändern."
- **Proposed:** „mit einer festen Wahrscheinlichkeit pro Zeiteinheit, auf die Temperatur und chemische Bindung kaum Einfluss haben."
- **Reason:** Garden path: „die … ändern" is first read with the probability as subject.

### L37
- **Where:** ch10_02.tex:179–180
- **Severity:** suggestion
- **Now:** „und lässt so den frühen Anstieg des Plasmaspiegels weg, während der Wirkstoff noch aufgenommen wird."
- **Proposed:** „und lässt so den frühen Anstieg des Plasmaspiegels während der Aufnahme weg."
- **Reason:** As written, the leaving-out happens while the drug is absorbed.

### L38
- **Where:** ch10_02.tex:234
- **Severity:** suggestion
- **Now:** „echte Radiokarbondaten werden zusätzlich"
- **Proposed:** „echte Datierungsergebnisse werden zusätzlich"
- **Reason:** „-daten" reads as "data"; German Wikipedia (Radiokarbonmethode) says „Datierungsergebnis", „14C-Alter".

### L39
- **Where:** ch10_02.tex:320; ch10_03.tex:326
- **Severity:** suggestion
- **Now:** „fällt nur wie $1/t$" / „mit einer Geschwindigkeit, die wie $\mathrm{e}^{-k_1t}$ fällt"
- **Proposed:** „fällt nur proportional zu $1/t$" / „mit einer Geschwindigkeit, die proportional zu $\mathrm{e}^{-k_1t}$ fällt"
- **Reason:** „wie" leaves the relation unstated (pilot L30).

### L40
- **Where:** ch10_02.tex:422–423
- **Severity:** suggestion
- **Now:** „und die einzelnen Abbaugeschwindigkeiten schwanken stark."
- **Proposed:** „und die Abbaugeschwindigkeiten einzelner Menschen schwanken stark."
- **Reason:** "individual rates" means rates of individuals.

### L41
- **Where:** ch10_02_solutions.tex:116–117
- **Severity:** suggestion
- **Now:** „(beide Zeiten mit einer Schutzstelle)"
- **Proposed:** „(beide Zeiten mit einer zusätzlichen Stelle)"
- **Reason:** „Schutzstelle" is not established (not found in German Wikipedia „Gleitkommazahl"; weak evidence); the plain phrase is clear to students.

### L42
- **Where:** ch10_02_solutions.tex:122–123
- **Severity:** suggestion
- **Now:** „Die wiederholte Rechnung, mit vier Stellen nur, um die Verschiebung zu zeigen, ergibt"
- **Proposed:** „Die wiederholte Rechnung, mit vier Stellen, die nur die Verschiebung zeigen sollen, ergibt"
- **Reason:** English word order („mit vier Stellen nur").

### L43
- **Where:** ch10_03.tex:113–114
- **Severity:** suggestion
- **Now:** „auch wenn sie am Ende weniger Produkt enthält."
- **Proposed:** „auch wenn am Ende weniger Produkt vorliegt."
- **Reason:** A reaction does not contain product.

### L44
- **Where:** ch10_03.tex:139 (title)
- **Severity:** suggestion
- **Now:** „Verhältnis der Geschwindigkeitskonstanten und Gleichgewichtskonstante"
- **Proposed:** „Geschwindigkeitskonstanten und Gleichgewichtskonstante"
- **Reason:** The present title reads as two coordinated items with a missing article; the shorter one is plainer (§5a).

### L45
- **Where:** ch10_03.tex:180, 223–225, 272
- **Severity:** suggestion
- **Now:** „im Gas bei" / „würden sich weiterhin in die $\beta$-Form ausbreiten." / „die sich innerhalb von Mikrosekunden ins Gleichgewicht setzt"
- **Proposed:** „in der Gasphase bei" / „würden weiterhin in die $\beta$-Form übergehen." / „die innerhalb von Mikrosekunden ins Gleichgewicht kommt"
- **Reason:** Usual German phrasing; a molecule passes into a form, it does not spread into it.

### L46
- **Where:** ch10_03_practice.tex:34–35
- **Severity:** suggestion
- **Now:** „von Technetium-99m frei gespült"
- **Proposed:** „von Technetium-99m freigespült"
- **Reason:** Resultative compound, written together (Duden).

### L47
- **Where:** ch10_05.tex:14; 305–306
- **Severity:** suggestion
- **Now:** „was das Anfangsgesetz für dieselben Konzentrationen vorhersagt" / „Um welchen Faktor fällt die Geschwindigkeit unter das Anfangsgesetz,"
- **Proposed:** „was das anfängliche Geschwindigkeitsgesetz für dieselben Konzentrationen vorhersagt" / „Um welchen Faktor fällt die Geschwindigkeit unter den Wert des anfänglichen Geschwindigkeitsgesetzes,"
- **Reason:** „Anfangsgesetz" is a coinage; a rate cannot fall below a law.

### L48
- **Where:** ch10_05.tex:131–132
- **Severity:** suggestion
- **Now:** „setzt die Änderungsgeschwindigkeit seiner Konzentration $[\mathrm{I}]$ gleich null,"
- **Proposed:** „setzt die Änderungsgeschwindigkeit der Konzentration $[\mathrm{I}]$ des Zwischenprodukts gleich null,"
- **Reason:** „seiner" attaches to „Quasistationaritätsprinzip", the nearest neuter noun.

### L49
- **Where:** ch10_05.tex:217; 331
- **Severity:** suggestion
- **Now:** „der ein H-Atom am Produkt vergeudet" / „Bei \SI{\val{s105-ss-pbr2}}{\bar} von jedem Gas"
- **Proposed:** „der ein H-Atom mit dem Produkt verbraucht" / „Bei je \SI{\val{s105-ss-pbr2}}{\bar} beider Gase"
- **Reason:** Calques of "wastes … on" and "of each gas".

### L50
- **Where:** ch10_05_practice.tex:73
- **Severity:** suggestion
- **Now:** „Erklären Sie die Hälfte."
- **Proposed:** „Erklären Sie den Faktor $\tfrac12$."
- **Reason:** „die Hälfte erklären" reads as "explain half of it".

### L51
- **Where:** ch10_02.tex:261, 376, 430 (titles); titles.md
- **Severity:** suggestion
- **Now:** „Wenn sich zwei Moleküle treffen müssen" / „Geschwindigkeit ohne Konzentrationsabhängigkeit" / „Die Ordnung an einer Geraden erkennen"
- **Proposed:** „Reaktionen zweiter Ordnung" / „Reaktionen nullter Ordnung" / „Bestimmung der Ordnung aus Geraden"
- **Reason:** §5a asks for noun phrases; the first and third are a clause and an infinitive, literal from the English. Standard terms may be titles (§5a, CLAUDE.md rule 4).

## Translator's notes (notes.md, 9 items)

1. 10.4 switched to `eqchain`: **accept** (diff verified: only the ten displays, no words).
2. „Gesucht sind …" in examples: **accept** (pilot practice).
3. $k_\mathrm{eff}$ named „die effektive Geschwindigkeitskonstante": **accept** (§4a requires naming the quantity once).
4. Index „init": **accept**, keep (reads as Latin/international like i, f under D16; „anf" is unattested). Listed for OS.
5. Blood alcohol in mg/dL, nothing added: **accept**.
6. „scheinbare Aktivierungsenergie" for the composite constant: **accept**; it is not the local activation energy the term base guards against.
7. Three English glosses in 10.5: **accept**; all three are term-base items, *falloff* by OS's own choice.
8. Table 10.1 „Nr.": **accept**.
9. Title 10.3 „Umkehrbare Reaktionen und Folgereaktionen": **accept**.

## New terms (terms_new.md, 24 rows)

Accepted as proposed: Niederdruckgrenzfall/-grenzwert; Verbreiterungsfaktor; Badgas; Desaktivierung (German Wikipedia
„Lindemann-Mechanismus" uses „desaktiviert"); Inhibierungsterm, Inhibierungsverhältnis; scheinbare Aktivierungsenergie;
Ansatz, ansetzen, Exponentialansatz (ODE sense; no clash with the locked QM „Testfunktion"); lineare Differentialgleichung
erster Ordnung; Lebensdauer; Mutarotation; Mutter-/Tochternuklid; Technetiumgenerator; Aktivität (radioaktiv); Einheitenbetrachtung;
Sekante; Strömungsapparatur, Mischkammer, Beobachtungszelle; Manometer; (Volumen-)Mischungsverhältnis, ppb (Milliardstel);
Versuch; Partialbruchzerlegung; Menschen ohne Gewöhnung, Gewohnheitstrinker.

Changed:
- **elimination (drug), eliminated → Ausscheidung:** proposal „Elimination" as the general term (pharmacology), „Abbau" for
  ethanol, „Ausscheidung" only for excretion of the unchanged substance (amoxicillin may keep it). See L2.
- **guard figure → Schutzstelle:** proposal: paraphrase „eine zusätzliche Stelle"; no source for „Schutzstelle" (L41).
- **energize → anregen:** accepted for the verb, but see OS item 1.

## Titles (titles.md)

All accepted except: 10.3 „Annäherung mit der Summe der Geschwindigkeitskonstanten" (L26, should-fix); 10.3 „Verhältnis
der Geschwindigkeitskonstanten und Gleichgewichtskonstante" (L44); 10.1 „Isolierung eines Reaktanten" (L32); three 10.2
subsection titles (L51). Chapter title, all example, box and derivation titles: accepted.

## Free sources consulted (4 phrases)

- „Lindemann-Mechanismus" (de.wikipedia): A* is „angeregtes Molekül", the reverse step „desaktiviert"; „Fall-off-Kurve";
  „Übergangsbereich" does not occur (absence weak evidence).
- „Blutalkoholkonzentration" (de.wikipedia): „Abbau", „Ethanolelimination", „Abbaurate"; „ausgeschieden" only for the
  unchanged fraction (L2).
- „Gleitkommazahl" (de.wikipedia): neither „Schutzziffer" nor „Schutzstelle" (L41).
- „Radiokarbonmethode" (de.wikipedia): „konventionelles 14C-Alter", „Datierungsergebnis"; isotope written ¹⁴C, genitive
  „des ¹⁴C" (L25, L38).

## Counts

| Severity | Count |
| --- | --- |
| error | 2 |
| should-fix | 24 |
| suggestion | 25 |
| **total** | **51** |

## Verdict

The four new sections carry the physics, signs, limits and units of the English faithfully, follow the term base and the
§4a subscripts almost everywhere, keep the wir/Sie register, and avoid the pilot's word-order collisions with one exception
(L1). The remaining defects are a wrong process name for ethanol (L2), a group of pronouns and relative clauses that attach
to the wrong noun in German (L13, L14, L16, L17, L19, L20, L21), and a few calques the pilot already named („innerhalb von
x %", „gerade Auftragung"). With the errors and should-fix items applied, the chapter reads as German written by a chemist.

## For OS (unsure; at most 5)

1. **„energize" → „anregen"** (10.5: „regt A in Schritt 1 an", „anregende Stöße", „Anregung"). The term base locks
   „energiereiches Molekül A*" and says „nicht: angeregt (elektronisch)". The translator keeps the noun but uses the verb;
   German Wikipedia „Lindemann-Mechanismus" itself writes „angeregtes Molekül". I would accept the verb; the alternative is
   „Stoßaktivierung" (classic, pairs with „Desaktivierung", but the term base also avoids „aktiviert").
2. **Lists of numbers with decimal commas** separated by commas, e.g. the 10.2 caption „bei 1,02, 2,04 und 3,07 h", the
   ln-values in Ü10.x solutions (10.2) and the Euler values in 10.3. A semicolon („1,02; 2,04 und 3,07 h") is the usual
   German remedy; stil_de.md §1 has no rule. Book-wide decision, not a chapter fix.
3. **Index „init"** in V10 (chl-ch10-mec-ssa): keep (translator and checker agree) or „anf"?
4. **Term-base row for "elimination"** (terms_new): „Elimination" generally, „Abbau" for ethanol, „Ausscheidung" only for
   excretion (L2).
5. **10.2 subsection titles** written as clauses (L51): rename to the standard „Reaktionen zweiter/nullter Ordnung", or
   keep the English-style descriptive titles?

## English-source issues

None found. One looseness, not an error: the 10.2 key idea and Figure 10.3 caption say "first-order decay halves"
(the concentration halves); see L35.
