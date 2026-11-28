# Language and science flags: German Chapter 6 (Phasengleichgewichte reiner Stoffe)

Checker: German science-and-language checker, fresh reviewer (not the translator). Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file: `translations/de/agents/checker_lang_de.md` (version 1).

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (all sections A–I),
`translations/de/agents/translator_de.md` (including the provisional v1.1 rules), `translations/de/checks/lang_flags.md`
(pilot), `translations/de/checks/os_items_full.md`, `translations/de/strings/README.md`, the Chapter 6 rows of
`translations/de/termwork/english_gloss_candidates.md`, and CLAUDE.md rules 1–4. Compared paragraph by paragraph: English
`book/src/ch06_opener.tex`, `ch06_01.tex` … `ch06_04.tex` with `_practice` and `_solutions`, against the same names in
`translations/de/src/`; German figure strings `translations/de/strings/ch06_01.py` … `ch06_04.py` against the English
texts in `book/compute/ch06/ch06_0N.py`, and the built German texts in `translations/de/build/compute/out/ch06_0N_de.tex`.
Printed text: `translations/de/de_ch06.pdf` (built 15:48, after the last edit of any German source or string file at
15:38), read with `pdftotext`. Translator's notes read: `checks/ch06/notes.md`, `terms_new.md`, `titles.md`,
`english_issues.md`.

Line numbers refer to the German files in `translations/de/src/` unless another file is named. In **Now** and
**Proposed**, a source line break is shown as a space. Severity: **error** (wrong, or reads as wrong math or physics),
**should-fix** (a native editor would change it), **suggestion** (a clear improvement, editor's choice).

## Mechanical results

- **Counts per file** (comments stripped): `\label`, `\ref`/`\eqref`, `\val`, `\begin{…}`, `\term`, `\SI`, display
  math agree with the English in all 13 files, with the same keys. `\val` order differs in seven places, each because
  German word order moves a key by one or two positions (`s61-w-Tm/atm`, `s61-sc-75-100/tab-p75/p100`,
  `s61-rj-298/T298`, `s62-mc-gap/ex-dT`, `s63-rel-298/Troom`, `s63-e4-Tb/atm-bar`, `s64-gw/T`, `s64-caplen/T`); each was
  read and is correct.
- **Equations, figures, tables, boxes, items:** same number and order as the English. Box names follow stil_de.md §5
  (Kernaussage, Mathe-Hinweis, Häufiger Irrtum, Kurzbeispiel, Aus der Praxis, Herleitung, Beispiel with
  Vorgehen/Lösung/Jetzt Sie/Ergebnis, Konzept, Rechentechnik); the cross-reference „Kasten „Häufiger Irrtum““ in V6.8 is
  right.
- **Register:** no „du“; „Sie“ only in items, examples and „Jetzt Sie“. Quotation marks are „…“ throughout; no ASCII
  quotes.
- **Decimal comma:** no decimal point in German text or math outside `\SI`, `\num`, `\val`; typed decimals in math are
  `0{,}1`. Every percent is `\,\%`. The printed PDF shows no decimal point and no English word (scan of the whole
  `pdftotext` output; the 51 „??“ are the cross-chapter references of the draft build).
- **Word-order trap:** a script scan for two formulas, values or references with only white space between them found
  two hits, both a value times $k_\mathrm{B}T$ (6.4, lines 399–400), as in the English. Reading every sentence with math
  found no collision; the translator inserted words where needed („den Ausdruck“ in the freeze-drying box, „den Wert“ in
  6.2).
- **Subscripts (§4a):** $r_\mathrm{krit}$ as the table requires; $\Delta G_\mathrm{krit}$ by analogy (translator's note
  4). Kept English subscripts (trs, fus, vap, sub, c, s, ex, i, f, m, id) were all introduced in Chapters 0–3, so none
  needs a new explanation here; checked in the German sources of Chapters 0–3.
- **English named once (§3b):** *polymorphs*, *phase boundary* (6.1) and *nucleation* (6.4), exactly the three rows of
  `english_gloss_candidates.md`. Term-base alternatives named once: Phasenumwandlung, Polymorphe, Koexistenzlinie,
  Kapillardruck, Kapillaraszension, Randwinkel, Nukleation.
- **Figure strings:** every alt text is within the length limit; numbers come only from placeholders (the built texts
  keep the minus signs, for example „von −200 bis 300“ in `s64-fig-long`). Labels, CSV headings and the TikZ labels of
  the capillary figure are German.

## Flags

### L1
- **Where:** ch06_02.tex:352
- **Severity:** error
- **Now:** „Die Größe des Abstands bestimmt die Umwandlungsentropie.“
- **Proposed:** „Die Größe des Abstands wird von der Umwandlungsentropie bestimmt.“
- **Reason:** Read in the normal subject–verb–object order, the sentence says the gap determines the entropy of transition, the inverse of the English ("is set by").

### L2
- **Where:** ch06_04.tex:99 (first Math note)
- **Severity:** error
- **Now:** „Teilt man die Fläche durch das Volumen, so kürzen sich“
- **Proposed:** „Teilt man den Flächenzuwachs durch den Volumenzuwachs, so kürzen sich“
- **Reason:** Area divided by volume is 3/r, not 2/r; the operation meant is $\mathrm{d}A_\mathrm{s}/\mathrm{d}V$ (the English "the first by the second" refers to the two increments).

### L3
- **Where:** ch06_01.tex:234–235
- **Severity:** should-fix
- **Now:** „Hinter dem Ventil fällt der Druck auf \val{s61-atm}~atm, unter den Tripelpunkt, wo keine Flüssigkeit existieren kann.“
- **Proposed:** „Hinter dem Ventil fällt der Druck auf \val{s61-atm}~atm, also unter den Tripelpunktsdruck; dort kann keine Flüssigkeit existieren.“
- **Reason:** „wo“ attaches to „Tripelpunkt“, the one point where the liquid does exist; the English "where" refers to the region below it.

### L4
- **Where:** ch06_01.tex:431; ch06_01_practice.tex:60–61 (V6.2 c); ch06_01.tex:301–302
- **Severity:** should-fix
- **Now:** „Ein Diamant an einem Ring liegt tief in der Graphitfläche von Abbildung~\ref{fig-ch06-pha-carbon},“ / „innerhalb der Diamantfläche gezüchtet“ / „bringen es in die Gasfläche“
- **Proposed:** „Ein Diamant in einem Ring liegt tief im Stabilitätsbereich des Graphits in Abbildung~\ref{fig-ch06-pha-carbon},“ / „innerhalb des Stabilitätsbereichs des Diamanten gezüchtet“ / „bringen es in den Bereich des Gases“
- **Reason:** „Graphitfläche“ and „Diamantfläche“ read as the surface of a graphite sheet or a diamond facet; German writes „Stabilitätsbereich“ or „Stabilitätsfeld“ for an area of a phase diagram (search 5). A diamond sits „in“ a ring, not „an“ it.

### L5
- **Where:** ch06_01.tex:377; ch06_01_practice.tex:52–53 (V6.1 c); ch06_01_solutions.tex:93–94
- **Severity:** should-fix
- **Now:** „dient der Druck als Stellrad für die Stärke des Lösungsmittels.“ / „die Stärke von überkritischem Kohlenstoffdioxid als Lösungsmittel allein über den Druck einstellen kann“ / „die Stärke des Lösungsmittels lässt sich also über den Druck einstellen“
- **Proposed:** „wird der Druck zur Stellschraube für das Lösevermögen.“ / „das Lösevermögen von überkritischem Kohlenstoffdioxid allein über den Druck einstellen kann“ / „das Lösevermögen lässt sich also über den Druck einstellen“
- **Reason:** In a box on coffee and hops and an item about food chemistry, „Stärke“ is first read as starch; the translator's own term is „Lösevermögen“ (same box). The German metaphor for "dial" is „Stellschraube“; „Stellrad“ is a calque.

### L6
- **Where:** ch06_02.tex:52–54
- **Severity:** should-fix
- **Now:** „Am Normalschmelzpunkt liegt die molare Enthalpie von flüssigem Wasser um $\Delta_\mathrm{fus}H=\SI{\val{s62-dfusH}}{\kilo\joule\per\mole}$ über der von Eis und seine molare Entropie um $\Delta_\mathrm{fus}S=\SI{\val{s62-dfusS}}{\joule\per\kelvin\per\mole}$ darüber.“
- **Proposed:** „Am Normalschmelzpunkt hat flüssiges Wasser eine um $\Delta_\mathrm{fus}H=\SI{\val{s62-dfusH}}{\kilo\joule\per\mole}$ höhere molare Enthalpie als Eis und eine um $\Delta_\mathrm{fus}S=\SI{\val{s62-dfusS}}{\joule\per\kelvin\per\mole}$ höhere molare Entropie.“
- **Reason:** „seine“ attaches to the nearest neuter noun, „Eis“, so the sentence first says the entropy of ice is higher.

### L7
- **Where:** ch06_02.tex:299–300 (caption of Figure 6.6)
- **Severity:** should-fix
- **Now:** „Unterhalb des Tripelpunktsdrucks überholt der Dampf das Eis, bevor die Flüssigkeit es kann; Eis sublimiert daher.“
- **Proposed:** „Unterhalb des Tripelpunktsdrucks überholt der Dampf das Eis noch vor der Flüssigkeit; Eis sublimiert daher.“
- **Reason:** „bevor die Flüssigkeit es kann“ copies the English ellipsis "before the liquid can"; German needs the verb or a different construction.

### L8
- **Where:** ch06_04.tex:164 (Common misconception)
- **Severity:** should-fix
- **Now:** „Ihre Luft strömt in die große Blase,“
- **Proposed:** „Die Luft der kleinen Blase strömt in die große Blase,“
- **Reason:** After „Zwei Seifenblasen … werden nicht gleich groß“, „Ihre Luft“ reads as the air of both bubbles; the English "Its air" is the small one's.

### L9
- **Where:** ch06_04.tex:427–430 (box „Siedesteine und Siedeverzug“)
- **Severity:** should-fix
- **Now:** „Ein Lufteinschluss mit dem Radius \SI{\val{s64-ip-rb}}{\milli\metre} etwa wächst, sobald der Dampfdruck höchstens \SI{\val{s64-ip-pb}}{\bar} erreicht (die eingeschlossene Luft hilft dabei), nur \SI{\val{s64-ip-dTb}}{\kelvin} über dem Siedepunkt;“
- **Proposed:** „Ein Lufteinschluss mit dem Radius \SI{\val{s64-ip-rb}}{\milli\metre} zum Beispiel wächst, sobald der Dampfdruck höchstens \SI{\val{s64-ip-pb}}{\bar} erreicht (die eingeschlossene Luft hilft dabei), also schon \SI{\val{s64-ip-dTb}}{\kelvin} über dem Siedepunkt;“
- **Reason:** „etwa“ right after a value reads as "about 0.1 mm", not "for example"; the trailing „nur … über dem Siedepunkt“ has nothing to attach to.

### L10
- **Where:** ch06_01.tex:85 (Math note)
- **Severity:** should-fix
- **Now:** „Eine logarithmische Achse setzt jeden Druck in einen Abstand, der zu $\log_{10}p$ proportional ist,“
- **Proposed:** „Auf einer logarithmischen Achse liegt jeder Druck in einem Abstand, der zu $\log_{10}p$ proportional ist,“
- **Reason:** „in einen Abstand setzen“ is a calque of "places at a distance"; it is not German.

### L11
- **Where:** strings/ch06_01.py:109–110 (`s61-fk-alt`)
- **Severity:** should-fix
- **Now:** „…: Diamant ist nur oberhalb einer Linie ab etwa #0 GPa stabil; der heiße Teil ist ungefähr.“
- **Proposed:** „…: Diamant ist nur oberhalb einer Linie ab etwa #0 GPa stabil; der Hochtemperaturteil ist unsicher.“
- **Reason:** „ungefähr“ cannot be a predicate of a part of a diagram, and „der heiße Teil“ is colloquial. The proposal is 150 characters (English 143, limit 153).

## Suggestions

### L12
- **Where:** ch06_opener.tex:6–7; ch06_01.tex:10, 11, 13, 15, 49–50
- **Severity:** suggestion
- **Now:** „Beides lässt sich aus einer einzigen Karte ablesen, in der der Druck gegen die Temperatur aufgetragen ist.“ / „ergeben eine Karte mit der Temperatur auf der einen Achse“ / „tragen sie in eine Karte ein“
- **Proposed:** „Beides lässt sich aus einem einzigen Diagramm ablesen, in dem der Druck gegen die Temperatur aufgetragen ist.“ / „ergeben eine Art Landkarte mit der Temperatur auf der einen Achse“ (the following „Karte“ can then stay) / „tragen sie in ein Diagramm ein“
- **Reason:** German does not call a p–T diagram a „Karte“; introduced once as „eine Art Landkarte“, the metaphor works. See For OS, item 2.

### L13
- **Where:** ch06_01.tex:35
- **Severity:** suggestion
- **Now:** „ist der Übergang einer Phase in eine andere.“
- **Proposed:** „ist die Umwandlung einer Phase in eine andere.“
- **Reason:** „Phasenübergang … ist der Übergang“ defines the word by itself.

### L14
- **Where:** ch06_01.tex:58–59
- **Severity:** suggestion
- **Now:** „die Menge der Bedingungen, unter denen zwei Phasen im Gleichgewicht koexistieren.“
- **Proposed:** „also die Gesamtheit der Bedingungen, unter denen zwei Phasen im Gleichgewicht koexistieren.“
- **Reason:** „Menge“ is a set in mathematics but an amount in ordinary German; the apposition reads more easily with „also“.

### L15
- **Where:** ch06_01.tex:59–60
- **Severity:** suggestion
- **Now:** „Eine Bewegung innerhalb einer Fläche ändert nur Temperatur und Druck einer einzigen Phase, während das Überschreiten einer Phasengrenzlinie,“
- **Proposed:** „Bewegt man sich innerhalb einer Fläche, so ändern sich nur Temperatur und Druck einer einzigen Phase, während das Überschreiten einer Phasengrenzlinie,“
- **Reason:** The nominal subject „Eine Bewegung“ is the stiff style stil_de.md §3 asks to avoid.

### L16
- **Where:** ch06_01.tex:43
- **Severity:** suggestion
- **Now:** „Ein Topf mit siedendem Wasser bleibt daher bei seinem Siedepunkt, wie stark der Brenner auch heizt.“
- **Proposed:** „Ein Topf mit siedendem Wasser bleibt daher auf der Siedetemperatur, wie stark der Brenner auch heizt.“
- **Reason:** A temperature is meant; the term base allows „Siedetemperatur“ exactly there.

### L17
- **Where:** ch06_01.tex:325; ch06_01_solutions.tex:84
- **Severity:** suggestion
- **Now:** „also \val{s61-sc-ratio}-mal so viel wie bei \SI{\val{s61-tab-p1}}{\bar}“ / „das ist \val{s61-p1-ratio}-mal so viel.“
- **Proposed:** „also \val{s61-sc-ratio}-mal so groß wie bei \SI{\val{s61-tab-p1}}{\bar}“ / „das ist \val{s61-p1-ratio}-mal so groß.“
- **Reason:** A density and a rate of increase are „groß“, not „viel“ (pilot L34).

### L18
- **Where:** ch06_01.tex:358–359
- **Severity:** suggestion
- **Now:** „Bei \SI{\val{s61-iso-T}}{\kelvin} erhöht eine Druckerhöhung von \val{s61-tab-p75} auf \SI{\val{s61-tab-p100}}{\bar} die Dichte um den Faktor \val{s61-sc-75-100},“
- **Proposed:** „Erhöht man bei \SI{\val{s61-iso-T}}{\kelvin} den Druck von \val{s61-tab-p75} auf \SI{\val{s61-tab-p100}}{\bar}, so steigt die Dichte um den Faktor \val{s61-sc-75-100},“
- **Reason:** „erhöht eine Druckerhöhung“ repeats the word.

### L19
- **Where:** ch06_01.tex:387
- **Severity:** suggestion
- **Now:** „Diamant packt seine Atome dichter, mit einem molaren Volumen von“
- **Proposed:** „Im Diamant sind die Atome dichter gepackt, mit einem molaren Volumen von“
- **Reason:** A crystal that "packs its atoms" is an English construction.

### L20
- **Where:** ch06_02.tex:248; ch06_02_practice.tex:29; ch06_03.tex:181; ch06_03_practice.tex:6–7
- **Severity:** suggestion
- **Now:** „weil seine Flüssigkeit dichter ist als sein Feststoff“ / „dessen Feststoff dichter ist als seine Flüssigkeit“ (twice) / „dichter oder weniger dicht als seine Flüssigkeit“
- **Proposed:** „weil flüssiges Wasser dichter ist als Eis“ / „dessen feste Phase dichter ist als die flüssige“ (twice) / „dichter oder weniger dicht als flüssiges Kohlenstoffdioxid“
- **Reason:** "its liquid", "its solid" as possessions of a substance are calques; German names the phase.

### L21
- **Where:** ch06_02.tex:229; ch06_03.tex:146
- **Severity:** suggestion
- **Now:** „jedes zusätzliche bar erhöht sein chemisches Potential“ / „jedes zusätzliche bar den Schmelzpunkt“
- **Proposed:** „jedes zusätzliche Bar Druck erhöht sein chemisches Potential“ / „jedes zusätzliche Bar Druck den Schmelzpunkt“
- **Reason:** Used as a noun with an article, the unit is written out („das Bar“, Duden); the symbol stays after numbers.

### L22
- **Where:** ch06_02.tex:140 (Math note)
- **Severity:** suggestion
- **Now:** „die Differenz der Steigungen mal dem Abstand vom Schnittpunkt.“
- **Proposed:** „also das Produkt aus der Differenz der Steigungen und dem Abstand vom Schnittpunkt.“
- **Reason:** „mal dem Abstand“ mixes cases; „das Produkt aus … und …“ is the plain idiom (pilot L25).

### L23
- **Where:** ch06_02.tex:177–178 (Example 6.2)
- **Severity:** suggestion
- **Now:** „also um $\Delta_\mathrm{fus}S$ mal die \SI{\val{s62-ex-dT}}{\kelvin} Abkühlung,“
- **Proposed:** „also um $\Delta_\mathrm{fus}S$ mal die Abkühlung um \SI{\val{s62-ex-dT}}{\kelvin},“
- **Reason:** „die 10 K Abkühlung“ is English noun-adjunct order.

### L24
- **Where:** ch06_02.tex:184–186 (Example 6.2)
- **Severity:** suggestion
- **Now:** „denn aus $\ln(p_2/p_1)=\val{s62-ex-ratio}$ folgt $p_2/p_1=\mathrm{e}^{\val{s62-ex-ratio}}=\val{s62-ex-fac}$, weil die Exponentialfunktion den Logarithmus rückgängig macht.“
- **Proposed:** „denn aus $\ln(p_2/p_1)=\val{s62-ex-ratio}$ folgt durch Anwenden der Exponentialfunktion, die den Logarithmus rückgängig macht, $p_2/p_1=\mathrm{e}^{\val{s62-ex-ratio}}=\val{s62-ex-fac}$.“
- **Reason:** „denn … weil“ stacks two causes; the term base names the operation („Anwenden der Exponentialfunktion“).

### L25
- **Where:** ch06_02.tex:204–206 (Common misconception)
- **Severity:** suggestion
- **Now:** „liegt die Flüssigkeit \SI{\val{s62-ex-dT}}{\kelvin} über dem Schmelzpunkt um \SI{\val{s62-mc-gap}}{\joule\per\mole} unter dem Eis,“
- **Proposed:** „liegt die Flüssigkeit bei einer Temperatur \SI{\val{s62-ex-dT}}{\kelvin} über dem Schmelzpunkt um \SI{\val{s62-mc-gap}}{\joule\per\mole} unter dem Eis,“
- **Reason:** As written, „liegt die Flüssigkeit 10 K über dem Schmelzpunkt“ is first parsed as the clause.

### L26
- **Where:** ch06_02.tex:350
- **Severity:** suggestion
- **Now:** „also diese Abschätzung, um den Schnittpunkt herum geschrieben.“
- **Proposed:** „also diese Abschätzung, auf den Schnittpunkt bezogen.“
- **Reason:** "written around the crossing" is a calque.

### L27
- **Where:** ch06_02_practice.tex:13–14 (Ü6.9 b)
- **Severity:** suggestion
- **Now:** „Um wie viel nähert er sich über die \SI{\val{s62-e1-dT}}{\kelvin} der Flüssigkeit an?“
- **Proposed:** „Um wie viel nähert er sich bei dieser Erwärmung um \SI{\val{s62-e1-dT}}{\kelvin} der Flüssigkeit an?“
- **Reason:** „über die 10 K“ is a calque of "over the 10 K".

### L28
- **Where:** ch06_01_practice.tex:32–34 (Ü6.5 b)
- **Severity:** suggestion
- **Now:** „Schätzen Sie unter der Annahme, dass er zwischen diesen Werten linear mit der Temperatur steigt, ab, wie weit die beiden Siedepunkte auseinanderliegen.“
- **Proposed:** „Nehmen Sie an, dass er zwischen diesen Werten linear mit der Temperatur steigt, und schätzen Sie ab, wie weit die beiden Siedepunkte auseinanderliegen.“
- **Reason:** The separable verb is split by a long clause, and „…, ab, wie“ is hard to read.

### L29
- **Where:** ch06_03.tex:177
- **Severity:** suggestion
- **Now:** „sinkt der Schmelzpunkt über diesen Schritt um“
- **Proposed:** „sinkt der Schmelzpunkt auf dieser Strecke um“
- **Reason:** "over this step" is a calque.

### L30
- **Where:** ch06_03.tex:313–316
- **Severity:** suggestion
- **Now:** „ist ein Standardweg zur Verdampfungsenthalpie einer neuen Flüssigkeit.“ / „für diesen Bereich des Wassers um“
- **Proposed:** „ist ein Standardverfahren, um die Verdampfungsenthalpie einer neuen Flüssigkeit zu bestimmen.“ / „für Wasser in diesem Bereich um“
- **Reason:** „Weg zur Verdampfungsenthalpie“ is a calque of "route to"; the range belongs to the temperature, not to the water.

### L31
- **Where:** ch06_03.tex:406–407 (box „Gefriertrocknung“)
- **Severity:** suggestion
- **Now:** „um den Faktor \val{s63-fd-ratio} weniger als am Produkt.“
- **Proposed:** „um den Faktor \val{s63-fd-ratio} kleiner als am Produkt.“
- **Reason:** A factor goes with a comparative of size, not with „weniger“.

### L32
- **Where:** ch06_04.tex:10–12
- **Severity:** suggestion
- **Now:** „lassen sie außer Acht, weil sie jede Phase als großen Körper mit ebener Grenzfläche behandeln.“
- **Proposed:** „lassen die Oberfläche außer Acht, weil sie jede Phase als großen Körper mit ebener Grenzfläche behandeln.“
- **Reason:** After the sentence split, the first „sie“ can be read as the excess pressures; two „sie“ with different antecedents in one clause.

### L33
- **Where:** ch06_04.tex:20
- **Severity:** suggestion
- **Now:** „wie es die Kurve der potentiellen Energie aus Abschnitt~\ref{sec-ch01-real} für ein Paar von Gasmolekülen beschreibt.“
- **Proposed:** „wie es die Potentialkurve aus Abschnitt~\ref{sec-ch01-real} für ein Paar von Gasmolekülen beschreibt.“
- **Reason:** The term base (D) locks „Potentialkurve“ for "potential-energy curve".

### L34
- **Where:** ch06_04.tex:39–40
- **Severity:** suggestion
- **Now:** „der Form mit der kleinsten Oberfläche für ihr Volumen.“
- **Proposed:** „der Form mit der kleinsten Oberfläche bei gegebenem Volumen.“
- **Reason:** „für ihr Volumen“ is literal; the German idiom is „bei gegebenem Volumen“.

### L35
- **Where:** ch06_04.tex:62 (table heading)
- **Severity:** suggestion
- **Now:** „Hauptsächliche Anziehung“
- **Proposed:** „Vorherrschende Anziehung“
- **Reason:** „hauptsächlich“ as an attributive adjective is weak German; „vorherrschend“ is the usual word.

### L36
- **Where:** ch06_04.tex:87–88
- **Severity:** suggestion
- **Now:** „Der Zug einer gekrümmten Oberfläche entlang ihrer selbst drückt zusammen, was in ihr liegt;“
- **Proposed:** „Eine gekrümmte Oberfläche, die in ihrer eigenen Ebene zieht, drückt zusammen, was sie umschließt;“
- **Reason:** „entlang ihrer selbst“ is a calque of "along itself".

### L37
- **Where:** ch06_04.tex:334
- **Severity:** suggestion
- **Now:** „In einem Dampf, der so groß ist, dass ein einzelner Tropfen seinen Druck nicht ändert,“
- **Proposed:** „In einem so großen Dampfvolumen, dass ein einzelner Tropfen seinen Druck nicht ändert,“
- **Reason:** A vapor is not „groß“; its volume is.

### L38
- **Where:** ch06_04_practice.tex:18 (Ü6.22 b); ch06_04_practice.tex:50 (V6.9)
- **Severity:** suggestion
- **Now:** „Was sagt das darüber, ob der Fluss aufhört,“ / „Was sagt der Vergleich über die Bildung von Tropfen in Luft, die keine Partikel enthält?“
- **Proposed:** „Was sagt das darüber aus, ob der Fluss aufhört,“ / „Was sagt der Vergleich über die Bildung von Tropfen in Luft aus, die keine Partikel enthält?“
- **Reason:** In written German the verb is „aussagen über“.

### L39
- **Where:** ch06_04_solutions.tex:19–20 (Ü6.22 b)
- **Severity:** suggestion
- **Now:** „Der Überdruck $4\gamma/r$ ist, mit demselben $\gamma$, wie weit der Film auch gedehnt wird, umgekehrt proportional zum Radius.“
- **Proposed:** „Weil $\gamma$ gleich bleibt, wie weit der Film auch gedehnt wird, ist der Überdruck $4\gamma/r$ umgekehrt proportional zum Radius.“
- **Reason:** Two inserted phrases split the predicate; the English participle phrase becomes a clause in German.

### L40
- **Where:** strings/ch06_01.py:97–98 (`s61-fc-alt`)
- **Severity:** suggestion
- **Now:** „Der Tripelpunkt liegt über #0 atm, bei #1 atm wird der Feststoff direkt zu Gas.“
- **Proposed:** „Der Tripelpunkt liegt über #0 atm; bei #1 atm wird der Feststoff daher direkt zu Gas.“
- **Reason:** Comma splice; the English "so" is lost (153 characters with the change, within the limit of 160).

### L41
- **Where:** strings/ch06_01.py:94–96 (`s61-fw-long`) and 106–108 (`s61-fc-long`)
- **Severity:** suggestion
- **Now:** „Die Flächen sind mit Eis, andere Eisformen, Flüssigkeit, Dampf und überkritisches Fluid beschriftet;“ / „Die Flächen sind mit Feststoff, Flüssigkeit, Gas und überkritisches Fluid beschriftet;“
- **Proposed:** „Die Flächen sind beschriftet mit „Eis“, „andere Eisformen“, „Flüssigkeit“, „Dampf“ und „überkritisches Fluid“;“ / „Die Flächen sind beschriftet mit „Feststoff“, „Flüssigkeit“, „Gas“ und „überkritisches Fluid“;“
- **Reason:** Without quotation marks the labels must take the dative after „mit“ („anderen Eisformen“, „überkritischem Fluid“); quoting them keeps the label text.

### L42
- **Where:** strings/ch06_02.py:19 (label in `ch06_02_lowp`)
- **Severity:** suggestion
- **Now:** "Eis und Flüssig-\nkeit gleich"
- **Proposed:** "Eis und Wasser\ngleich"
- **Reason:** The same figure labels the liquid line „Wasser“ (translator's note 9); the shorter word also removes the hyphenation.

### L43
- **Where:** strings/ch06_03.py:24 (`s63-fig-alt`)
- **Severity:** suggestion
- **Now:** „Auftragung von ln des Dampfdrucks gegen 1/T für Wasser:“
- **Proposed:** „Auftragung des Logarithmus des Dampfdrucks gegen 1/T für Wasser:“
- **Reason:** „ln des …“ reads the symbol as a word; a screen reader says „L N des“. (The proposal has 147 characters, under the limit of 160.)

## Counts

| Severity | Count |
| --- | --- |
| error | 2 |
| should-fix | 9 |
| suggestion | 32 |
| **total** | **43** |

## Free sources for doubtful wording

Five searches (2026-11-22). Absence in a search is weak evidence.

1. Areas of a p–T diagram (L4, For OS 1): spektrum.de and chemie.de lexicon entries „Phasendiagramm“ describe the lines
   (Dampfdruckkurve, Sublimationsdruckkurve, Schmelzdruckkurve) and their meeting at the triple point; the areas are not
   named „Fläche“ there.
2. „Stellschraube“ for supercritical CO₂ (L5): the hits (Fraunhofer ICT poster, patents, KIT theses) say that the
   „Lösungseigenschaften“ are set („eingestellt“) by pressure and temperature; the word „Stellschraube“ itself did not
   appear in these hits, „Stellrad“ in none. My proposal rests on general usage of the idiom.
3. „Druckeinkochtopf“ (translator's note 7): attested as a product name with German manuals (22 L pressure canners with
   gauge, for jars only), distinct from „Schnellkochtopf“ and „Einkochautomat“. The translator's choice is right.
4. Siedeverzug, Siedestein (note 8): standard laboratory words; not searched.
5. Diamond and graphite areas (L4): patents and older literature write „Stabilitätsbereich des Diamanten“, „Stabilitätsfeld“,
   „Stabilitätsbereich des Graphits“ for the areas of the carbon phase diagram.

## Translator's notes (10): judgment

1. Gasflasche, Stahlflasche: accept; follows the provisional rule (os_items_full.md, item 1).
2. „nach links / nach rechts geneigt“ with „zu tieferer / höherer Temperatur hin“: accept; correct for all three diagrams.
3. Young-Laplace-Gleichung for "Laplace equation", Laplace-Druck (Kapillardruck): accept (term base B).
4. $r_\mathrm{krit}$, $\Delta G_\mathrm{krit}$: accept; add $\Delta G_\mathrm{crit}$ to the §4a row of $r_\mathrm{crit}$ (For OS 4).
5. Normalschmelzpunkt: accept.
6. No new subscript explanation; three §3b glosses: accept, confirmed against Chapters 0–3 and the gloss list.
7. Druckeinkochtopf: accept (search 3).
8. Siedeverzug, Siedestein: accept.
9. „Wasser“ as line label in the 6.2 figures: accept; one label in the same figure still says „Flüssig-keit“ (L42).
   The „Kompressionsfaktor“ in `common.py` against the locked „Realgasfaktor“ is a Chapter 1 matter and should go to that
   chapter's owner.
10. „Person“ for "skater", „in der Lebensmittelchemie“, „Coffein“, „Hilfslinien“: accept; „Person“ reads naturally in
    the misconception box and in V6.8. For the box title see For OS 3.

## New terms (30): judgment

All 30 rows are accepted as proposed. Remarks: „Resublimation“ for deposition, „Ehrenfest-Klassifikation“,
„Lambda-Übergang“ and „Curie-Punkt“ are the standard German forms; „Lösevermögen“ should then be used throughout the
supercritical-CO₂ passages instead of „Stärke“ (L5); „auf dem Untergrund aufliegend“ for "grounded" is clear, though
glaciology also writes „aufliegendes Eis“. One term to add: "area (of a phase diagram)", „Fläche“ in this translation;
proposal „Bereich“ or, for a named phase, „Stabilitätsbereich“ (For OS 1).

## Titles (stil_de.md §5a): judgment

All 33 titles are short German noun phrases and read like German lecture headings; none copies a German commercial
heading as far as I can tell (the check against the German Atkins and Wedler contents pages is not part of this role).
The three deliberate departures („Graphit und Diamant“, „Koexistenz zweier Phasen“, „Keimbildung neuer Phasen“) are
improvements. Only „Kaffee ohne Coffein“ is a question for OS (For OS 3).

## Verdict

The chapter carries the physics over faithfully: signs, directions of change, the leaning melting lines, the conditions
of the Clapeyron and Kelvin equations and the nucleation argument all mean what the English means, and the term base,
§4a and the box names are applied with care. The two errors are local and easy to fix: a sentence whose German word
order inverts cause and effect (L1) and a Math note that names the wrong division (L2); the should-fix items are
misattached pronouns and relative clauses, one starch ambiguity, the „Fläche“ compounds and two calques. Once these are
applied, the chapter reads as native German textbook prose.

## For OS (at most 5)

1. **Areas of a phase diagram: „Fläche“ or „Bereich“.** The translation writes „Fläche“ throughout (Hauptflächen,
   Gasfläche, Graphitfläche, Diamantfläche, „eine Phase füllt eine Fläche“). „Fläche“ is fine alone, but its compounds
   read as surfaces (L4). German sources write „Stabilitätsbereich“/„Stabilitätsfeld“ (search 5). Decide whether
   „Bereich“ becomes the book-wide term (it affects Chapters 6 and 7, where 7.4 also writes „Flächen“ beside „Zweiphasengebiete“, and the key idea of 6.1).
2. **„Karte“ for the English "map" of a phase diagram** (opener, 6.1; L12). Keep the metaphor with „eine Art Landkarte“
   once, or write „Diagramm“ everywhere?
3. **Box title „Kaffee ohne Coffein“.** The everyday German phrase is „entkoffeinierter Kaffee“ (Duden: Koffein, also
   Coffein). Alternative title „Entkoffeinierter Kaffee“; and a book-wide choice of Coffein (IUPAC-near, like Caesium) or
   Koffein.
4. **$\Delta G_\mathrm{crit}$ → $\Delta G_\mathrm{krit}$:** add to the stil_de.md §4a row for $r_\mathrm{crit}$ (translator's
   note 4).

## English-source issues

None found. The translator's two observations (`water`/`mercury` as both color names and node text in
`ch06_04_capillary.tex`; "melting line" and "melting curve" for nearly the same thing) are correct and need no change in
the English.
