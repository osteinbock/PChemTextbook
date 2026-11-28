# Language and science flags: German Chapter 3 (Thermochemie)

Checker: German science-and-language checker, fresh reviewer (not the translator). Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file: `translations/de/agents/checker_lang_de.md` (version 1).

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (all sections, including H
and I), `translations/de/agents/translator_de.md` (including the provisional v1.1 rules), `translations/de/checks/lang_flags.md`
(pilot), `translations/de/checks/os_items_full.md`, `translations/de/termwork/english_gloss_candidates.md` (Chapter 3 rows),
and CLAUDE.md rules 1–4. Compared paragraph by paragraph: English `book/src/ch03_opener.tex`, `ch03_01.tex` … `ch03_03.tex`
with `_practice` and `_solutions`, against the same names in `translations/de/src/`. Printed text: `translations/de/de_ch03.pdf`
(built 2026-11-22 15:37, after the last edit of any German source file at 15:17), read with `pdftotext`. Translator's
notes read: `checks/ch03/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`. Figure strings are out of scope for
this check.

Line numbers refer to the German files in `translations/de/src/`. In **Now** and **Proposed**, a source line break is
shown as a space. Severity: **error** (wrong, or reads as wrong math or physics, or prints wrongly), **should-fix** (a
native editor would change it), **suggestion** (a clear improvement, editor's choice).

## Mechanical results

- **Counts per file** (comments stripped): `\label`, `\ref`, `\eqref`, `\val`, `\begin{…}`, `\item`, `\term`, `\input`
  agree with the English in all ten files; the same keys occur. `\val` order differs in six places, all because German
  word order moves a key by one position (`s31-e2-m/t`, `s32-ex-qday/day`, `s33-sens-lys/dT`, `s33-k-400/-err`,
  `s33-e1-I/V/t`, `s33-e5-dH0/T0`); each was read and is correct.
- **Equations, figures, tables, boxes, items:** same number and order as the English. Box names follow stil_de.md §5
  (Kernaussage, Aus der Praxis, Mathe-Hinweis, Häufiger Irrtum, Kurzbeispiel, Herleitung, Beispiel with
  Vorgehen/Lösung/Jetzt Sie/Ergebnis, Konzept, Rechentechnik).
- **Register:** no „du“; „Sie“ only in items, examples and „Jetzt Sie“ (the other hits are the pronoun „sie“ at sentence
  start). No ASCII or English quotation marks; one „Bombe“ with correct „…“.
- **Decimal comma:** no decimal point in German text or math outside `\SI`, `\num`, `\val`. The printed figure labels
  of Figure 3.1 still show points („45.05 kJ mol−1“): figure strings, out of scope here.
- **Subscripts (§4a):** first-use explanations are short, correct and occur once each: trs, vap, fus, sub, c, r (3.1),
  f, at (3.2). Chapters 0–2 contain no process subscript (checked in English and German), so Chapter 3 is the right
  place. Book-specific subscripts are German as the table requires: $C_\mathrm{Kal}$, $n_\mathrm{Gas}$,
  $\Delta_\mathrm{entf}$, and $\Delta H_\mathrm{rück}$/$\Delta H_\mathrm{hin}$ (macro `\rueck`). Two remarks: L18 (c
  already meant „critical“ in Chapter 1) and OS item 4 (r is explained at the definition, two paragraphs after its
  first appearance).
- **English named once (§3b):** *mole of reaction*, *extent of reaction* (3.1) and *differential scanning calorimetry*
  (3.3), as `english_gloss_candidates.md` lists; term-base alternatives given once (Umsatzvariable, stöchiometrische
  Zahl, Hessscher Wärmesatz, Kalorimeterkonstante).
- **Term base:** followed throughout (Reaktanten, Formelumsatz, stöchiometrischer Koeffizient, Reaktionslaufzahl,
  Standardreaktionsenergie/Reaktionsenergie, abgeschlossenes System, Meereshöhe, freie Enthalpie, Anpassung, Kolben,
  Dewar-Gefäß, Wasserstoffbrücke, „man meint leicht“). v1.1 rules hold: semicolons in the list of five terms (3.3,
  ammonia example), „über die Systemgrenze“, rates per kelvin not called „Geschwindigkeit“ („pro Kelvin um“, „Leistung“).
- **Word-order trap:** a script over the source (formula, number or „Gl. n“ next to each other with no word between)
  plus a read of the PDF found four cases: L2–L4 and one in the 3.2 text that is fine („1,07 g O₂“, a mass of O₂).
- **Printed English word:** the word value `s33-lys-nlabs` prints „six“ (L5).

## Flags

### L1
- **Where:** ch03_02.tex:286
- **Severity:** error
- **Now:** „weil die Bildungsenthalpie des Ethins Bildungsenthalpie \SI{\val{s32-tab-c2h2}}{\kilo\joule\per\mole} über Graphit und Wasserstoff liegt“
- **Proposed:** „weil die Bildungsenthalpie des Ethins \SI{\val{s32-tab-c2h2}}{\kilo\joule\per\mole} über Graphit und Wasserstoff liegt“
- **Reason:** A duplicated word breaks the sentence. The print reads „des Ethins Bildungsenthalpie 226,7 kJ mol−1“.

### L2
- **Where:** ch03_03.tex:96–97
- **Severity:** error
- **Now:** „Bei \SI{\val{s33-T0}}{\kelvin} beträgt das Produkt $RT$ \SI{\val{s33-RT0}}{\kilo\joule\per\mole}, wenig gegenüber“
- **Proposed:** „Bei \SI{\val{s33-T0}}{\kelvin} hat das Produkt $RT$ den Wert \SI{\val{s33-RT0}}{\kilo\joule\per\mole}, wenig gegenüber“
- **Reason:** Word-order trap. The print reads „das Produkt RT 2,479 kJ mol−1“, so it looks like RT × 2,479.

### L3
- **Where:** ch03_02_solutions.tex:50–52 (`prc-ch03-frm-nh`)
- **Severity:** error
- **Now:** „ergibt Gl.~\ref{eq-ch03-frm-sum} $\Delta_\mathrm{at}H^\circ=“
- **Proposed:** „ergibt Gl.~\ref{eq-ch03-frm-sum} die Atomisierungsenthalpie $\Delta_\mathrm{at}H^\circ=“
- **Reason:** Word-order trap. The print reads „Gl. 3.6 ΔatH∘ = 472,7 …“, an equation number running into a formula.

### L4
- **Where:** ch03_03_practice.tex:55–56 (`chl-ch03-cal-vap`)
- **Severity:** error
- **Now:** „(gesättigten) Dampf beträgt bei \SI{\val{s33-T0}}{\kelvin} \SI{\val{s33-p2-vap298}}{\kilo\joule\per\mole}.“
- **Proposed:** „(gesättigten) Dampf beträgt \SI{\val{s33-p2-vap298}}{\kilo\joule\per\mole} bei \SI{\val{s33-T0}}{\kelvin}.“
- **Reason:** Word-order trap. In the print two numbers meet: „bei 298,15 K 43,99 kJ mol−1“.

### L5
- **Where:** ch03_03.tex:259 (`\val{s33-lys-nlabs}`); fix in `translations/de/strings/ch03_03.py`
- **Severity:** error (in the current print; the fix is pending tooling, translator's note 9)
- **Now:** printed „Als six Labore Lysozym …“
- **Proposed:** German word value „sechs“ for `s33-lys-nlabs` in `strings/ch03_03.py`, giving „Als sechs Labore Lysozym …“
- **Reason:** An English word in the German print. This is a build item, not a text change.

### L6
- **Where:** ch03_01.tex:50
- **Severity:** should-fix
- **Now:** „Standardenthalpien in alten und neuen Tabellen stimmen weit innerhalb der Messgenauigkeit überein.“
- **Proposed:** „Standardenthalpien in alten und neuen Tabellen unterscheiden sich um weit weniger als die Messunsicherheit.“
- **Reason:** „weit innerhalb der Messgenauigkeit“ is a calque of "to well within the precision"; the term base also prefers „Unsicherheit“.

### L7
- **Where:** ch03_01.tex:87–88
- **Severity:** should-fix
- **Now:** „Flüssigkeiten, deren Moleküle Wasserstoffbrücken bilden, fallen heraus.“
- **Proposed:** „Flüssigkeiten, deren Moleküle Wasserstoffbrücken bilden, fallen aus der Reihe.“
- **Reason:** „herausfallen“ means "drop out". The term base (G) locks „fällt heraus“ for exactly that sense, and the Mathe-Hinweis uses it so a page later. The English means "stand out".

### L8
- **Where:** ch03_01.tex:159–160 (caption, Figure 3.1)
- **Severity:** should-fix
- **Now:** „Die Sublimationsenthalpie ist gleich der Summe von Schmelz- und Verdampfungsenthalpie, aneinandergereiht.“
- **Proposed:** „Aneinandergereiht ergeben Schmelz- und Verdampfungsenthalpie die Sublimationsenthalpie.“
- **Reason:** The trailing participle can only attach to „Summe“, and a sum is not lined up. The English "added end to end" refers to the two enthalpies, drawn as arrows.

### L9
- **Where:** ch03_01.tex:333–338
- **Severity:** should-fix
- **Now:** „Er bietet außerdem eine Prüfung für jeden Satz von Messwerten.“ … „Ein Satz gemessener Enthalpien, der diese Prüfung nicht besteht, enthält einen Fehler,“
- **Proposed:** „Er erlaubt außerdem, beliebige Messwerte zu prüfen.“ … „Gemessene Enthalpien, die diese Prüfung nicht bestehen, enthalten einen Fehler,“
- **Reason:** „Satz“ (set) appears twice, right after „der Satz von Hess“ and „der Satz gilt“ (law). A reader first takes „Satz von Messwerten“ as a law.

### L10
- **Where:** ch03_02.tex:39–40
- **Severity:** should-fix
- **Now:** „ist null, weil es sich aus sich selbst zu bilden nichts ändert.“
- **Proposed:** „ist null, weil seine Bildung aus sich selbst nichts verändert.“
- **Reason:** The sentence is ungrammatical. The infinitive with the reflexive „sich … zu bilden“ has no proper place in the clause.

### L11
- **Where:** ch03_02.tex:281–283
- **Severity:** should-fix
- **Now:** „Ein Gramm Glucose, das viel von seinem Sauerstoff selbst mitbringt, nimmt nur \SI{\val{s32-o2g-gluc}}{\gram} $\mathrm{O_2}$ auf, ein Gramm Octan dagegen \SI{\val{s32-o2g-c8h18}}{\gram}, und es setzt entsprechend weniger frei.“
- **Proposed:** „Ein Gramm Glucose, das viel von seinem Sauerstoff selbst mitbringt, nimmt nur \SI{\val{s32-o2g-gluc}}{\gram} $\mathrm{O_2}$ auf, ein Gramm Octan dagegen \SI{\val{s32-o2g-c8h18}}{\gram}; die Glucose setzt entsprechend weniger frei.“
- **Reason:** Wrong antecedent (v1.1). „es“ points to the nearest neuter noun, „ein Gramm Octan“, so the sentence says that octane releases less. That is the opposite of the meaning.

### L12
- **Where:** ch03_02.tex:301–302
- **Severity:** should-fix
- **Now:** „Das Fett enthält nur \val{s32-oxy-tris}\,\% Sauerstoff nach Masse, Glucose \val{s32-oxy-gluc}\,\%,“
- **Proposed:** „Das Fett besteht nur zu \val{s32-oxy-tris}\,\% (Massenanteil) aus Sauerstoff, Glucose zu \val{s32-oxy-gluc}\,\%,“
- **Reason:** „nach Masse“ is a calque of "by mass". Line 270 already has the German idiom („dessen Masse zur Hälfte aus Sauerstoff besteht“).

### L13
- **Where:** ch03_02.tex:427–429
- **Severity:** should-fix
- **Now:** „tiefer, als eine Struktur mit abwechselnden Einfach- und Doppelbindungen es ansetzen würde.“
- **Proposed:** „tiefer, als es eine Struktur mit abwechselnden Einfach- und Doppelbindungen erwarten ließe.“
- **Reason:** A structure does not „ansetzen“ anything. This is a calque of "would put it".

### L14
- **Where:** ch03_03_solutions.tex:47 (`prc-ch03-cal-dscflow` b)
- **Severity:** should-fix
- **Now:** „Ein Dreieck, das auf halber Höhe $h$ die Breite $w$ hat, ist an seiner Grundlinie $2w$ breit;“
- **Proposed:** „Ein Dreieck der Höhe $h$, das auf halber Höhe die Breite $w$ hat, ist an seiner Grundlinie $2w$ breit;“
- **Reason:** „auf halber Höhe $h$“ reads as "at the half height h", so h looks like half the height and the area $wh$ then seems to be off by 2. The English has the same looseness (see the English-source list).

## Suggestions

### L15
- **Where:** ch03_01.tex:35; ch03_03.tex:15 and 92
- **Severity:** suggestion
- **Now:** „Die meisten Tabellen führen ihre Werte bei \SI{\val{s31-T0}}{\kelvin},“ / „Die Tabellen führen ihre Werte allerdings bei \SI{\val{s33-T0}}{\kelvin},“ / „Die Tabellen führen dagegen $\Delta_\mathrm{c}H^\circ$,“
- **Proposed:** „Die meisten Tabellen nennen ihre Werte für \SI{\val{s31-T0}}{\kelvin},“ / „Die Tabellen nennen ihre Werte allerdings für \SI{\val{s33-T0}}{\kelvin},“ / „Die Tabellen enthalten dagegen $\Delta_\mathrm{c}H^\circ$,“
- **Reason:** „führen“ without „auf“ for "list" sounds like bookkeeping jargon; „nennen“ or „enthalten“ is plainer.

### L16
- **Where:** ch03_01.tex:36–37
- **Severity:** suggestion
- **Now:** „und diese übliche Temperatur ist so verbreitet,“
- **Proposed:** „und diese vereinbarte Temperatur ist so verbreitet,“
- **Reason:** „übliche … verbreitet“ says the same thing twice. "conventional" here means "agreed".

### L17
- **Where:** ch03_01.tex:41
- **Severity:** suggestion
- **Now:** „Name und Form erinnern an die Lademarke an Schiffsrümpfen,“
- **Proposed:** „Name und Form erinnern an die Freibordmarke an Schiffsrümpfen,“
- **Reason:** In German WP „Schiffsmaße“, the ring Plimsoll campaigned for is the „Freibordmarke (Plimsoll-Marke)“; „Lademarken“ are the lines beside it.

### L18
- **Where:** ch03_01.tex:186–187
- **Severity:** suggestion
- **Now:** „$\Delta_\mathrm{c}H^\circ$ (c von engl. \textit{combustion}, Verbrennung)“
- **Proposed:** „$\Delta_\mathrm{c}H^\circ$ (c hier von engl. \textit{combustion}, Verbrennung)“
- **Reason:** Chapter 1 introduced c as „von engl. *critical*“ ($T_\mathrm{c}$). One word tells the reader that the letter now means something else.

### L19
- **Where:** ch03_01.tex:266–267
- **Severity:** suggestion
- **Now:** „sondern eine Folge des ersten Hauptsatzes, über die Zustandsfunktionseigenschaft der Enthalpie“
- **Proposed:** „sondern eine Folge des ersten Hauptsatzes, vermittelt durch die Eigenschaft der Enthalpie, eine Zustandsfunktion zu sein“
- **Reason:** An avoidable nominal chain (stil_de.md §3).

### L20
- **Where:** ch03_01.tex:335
- **Severity:** suggestion
- **Now:** „bildet einen geschlossenen Kreisprozess,“
- **Proposed:** „bildet einen Kreisprozess,“
- **Reason:** A Kreisprozess is closed by definition (compare „Born-Haber-Kreisprozess“).

### L21
- **Where:** ch03_01.tex:367–368
- **Severity:** suggestion
- **Now:** „Mit dieser Zahl hängen Reaktionsenthalpie und Reaktionsenergie zusammen über“
- **Proposed:** „Mit dieser Zahl sind Reaktionsenthalpie und Reaktionsenergie verknüpft durch“
- **Reason:** „zusammenhängen über“ is colloquial, and the split verb spans the displayed equation.

### L22
- **Where:** ch03_01.tex:388
- **Severity:** suggestion
- **Now:** „ändert eine Änderung von $n_\mathrm{Gas}$ das Volumen um“
- **Proposed:** „verschiebt eine Änderung von $n_\mathrm{Gas}$ das Volumen um“
- **Reason:** „ändert … Änderung“ is a repetition (as in pilot L41).

### L23
- **Where:** ch03_01.tex:251
- **Severity:** suggestion
- **Now:** „kann bei Raumtemperatur unbegrenzt stehen,“
- **Proposed:** „kann bei Raumtemperatur beliebig lange stehen,“
- **Reason:** „unbegrenzt stehen“ is not idiomatic for "stand indefinitely".

### L24
- **Where:** ch03_01_solutions.tex:72
- **Severity:** suggestion
- **Now:** „Mit vernachlässigten Lösungsenthalpien setzt jedes Mol“
- **Proposed:** „Vernachlässigt man die Lösungsenthalpien, so setzt jedes Mol“
- **Reason:** A calque of "With the enthalpies of dissolving neglected".

### L25
- **Where:** ch03_01_practice.tex:12–13 (`prc-ch03-trn-standard` b)
- **Severity:** suggestion
- **Now:** „eine Tabelle, die noch \val{s31-atm}~atm als Standarddruck verwendet,“
- **Proposed:** „eine Tabelle, die noch \val{s31-atm}~atm als Standarddruck verwendete,“
- **Reason:** The main clause is in Konjunktiv („angäbe“), so the relative clause should be too.

### L26
- **Where:** ch03_02.tex:187–189
- **Severity:** suggestion
- **Now:** „stimmt gut mit dem Messwert aus Abschnitt~\ref{sec-ch03-transitions} überein, \SI{\val{s32-ch4-meas}}{\kilo\joule\per\mole};“
- **Proposed:** „stimmt gut mit dem Messwert aus Abschnitt~\ref{sec-ch03-transitions}, \SI{\val{s32-ch4-meas}}{\kilo\joule\per\mole}, überein;“
- **Reason:** The value is an apposition to „Messwert“. Placed after the particle „überein“, it dangles.

### L27
- **Where:** ch03_02.tex:407–408
- **Severity:** suggestion
- **Now:** „pro $\mathrm{CH_2}$-Gruppe um denselben Zuwachs wachsen.“
- **Proposed:** „pro $\mathrm{CH_2}$-Gruppe um denselben Betrag zunehmen.“
- **Reason:** „Zuwachs wachsen“ is a figura etymologica.

### L28
- **Where:** ch03_02.tex:443–446; ch03_03.tex:276
- **Severity:** suggestion
- **Now:** „gelten aber am besten als erste Schätzung“ / „liefert die Antwort, sobald sie jede Spezies der Reaktion aufführt.“ / „sobald sich Produkte und Reaktanten in ihrer Wärmekapazität unterscheiden.“
- **Proposed:** „sind aber am besten als erste Schätzung zu verstehen“ / „liefert die Antwort, sofern sie jede Spezies der Reaktion aufführt.“ / „wenn sich Produkte und Reaktanten in ihrer Wärmekapazität unterscheiden.“
- **Reason:** „gelten am besten als“ is not idiomatic. „sobald“ is temporal ("as soon as"), while the English "whenever" is a condition.

### L29
- **Where:** ch03_02_practice.tex:40–43 (`chl-ch03-frm-co2` c)
- **Severity:** suggestion
- **Now:** „Um welchen Faktor übertrifft Octan das Methan beim Kohlenstoffdioxid pro Megajoule, und warum“
- **Proposed:** „Wievielmal so viel Kohlenstoffdioxid pro Megajoule wie Methan setzt Octan frei, und warum“
- **Reason:** „übertrifft … beim Kohlenstoffdioxid“ is stilted (pilot L39).

### L30
- **Where:** ch03_02.tex:20–21
- **Severity:** suggestion
- **Now:** „die Standardreaktionsenthalpie für die Herstellung von einem Mol der Verbindung“
- **Proposed:** „die Standardreaktionsenthalpie für die Bildung von einem Mol der Verbindung“
- **Reason:** The term defined here is the Bildungsenthalpie. „Herstellung“ suggests manufacture.

### L31
- **Where:** ch03_03.tex:53–54
- **Severity:** suggestion
- **Now:** „Der üblichere Weg verbrennt einen Standardstoff mit zertifizierter Verbrennungsenergie. Der übliche Standard ist Benzoesäure,“
- **Proposed:** „Üblicher ist es, einen Standardstoff mit zertifizierter Verbrennungsenergie zu verbrennen. Als Standard dient meist Benzoesäure,“
- **Reason:** A path that burns something, and „üblichere … übliche“ in two consecutive sentences.

### L32
- **Where:** ch03_03.tex:170–171
- **Severity:** suggestion
- **Now:** „ein wärmeisolierender Schaumstoffbecher mit Deckel, Rührer und Thermometer“
- **Proposed:** „ein Styroporbecher mit Deckel, Rührer und Thermometer“
- **Reason:** This is the name German school and practical instructions use for the coffee-cup calorimeter (for example IQB HU Berlin, „isoliertes Gefäß, z. B. Styroporbecher“). Styropor is a trade name in generic use, so this is the editor's choice.

### L33
- **Where:** ch03_03.tex:214–216
- **Severity:** suggestion
- **Now:** „Zieht man die des gefalteten Proteins ab, als gerade Basislinie von unterhalb des Übergangs aus fortgesetzt, so bleibt“
- **Proposed:** „Zieht man die Wärmekapazität des gefalteten Proteins ab, die als gerade Basislinie von unterhalb des Übergangs her fortgesetzt wird, so bleibt“
- **Reason:** The participle phrase attaches only loosely to the bare pronoun „die“.

### L34
- **Where:** ch03_03.tex:259–260
- **Severity:** suggestion
- **Now:** „Labore Lysozym unter nahezu gleichen Bedingungen maßen, bei pH~\val{s33-lys-pH-il}, lagen“
- **Proposed:** „Labore Lysozym unter nahezu gleichen Bedingungen bei pH~\val{s33-lys-pH-il} maßen, lagen“
- **Reason:** The afterthought after the verb is English word order.

### L35
- **Where:** ch03_03.tex:266–267
- **Severity:** suggestion
- **Now:** „wie der nächste Absatz erklärt; das erklärt einen großen Teil des Abstands zum repräsentativen Wert der Abbildung.“
- **Proposed:** „wie der nächste Absatz erklärt; darauf geht ein großer Teil des Abstands zum repräsentativen Wert der Abbildung zurück.“
- **Reason:** „erklärt … erklärt“ is a repetition.

### L36
- **Where:** ch03_03_solutions.tex:133–134 (`chl-ch03-cal-phase`)
- **Severity:** suggestion
- **Now:** „dieser Wert verfehlt die Verdampfungsenthalpie fast vollständig.“
- **Proposed:** „diesem Wert fehlt die Verdampfungsenthalpie fast vollständig.“
- **Reason:** "misses" here means "leaves out". „verfehlen“ reads as "fails to hit (a target value)".

### L37
- **Where:** ch03_02.tex:203; ch03_02_solutions.tex:20; ch03_03.tex:423
- **Severity:** suggestion
- **Now:** „\step{Vorgehen} Gl.~\ref{eq-ch03-frm-sum} mit …“ / „Gl.~\ref{eq-ch03-frm-sum} ergibt“ / „(Gl.~\ref{eq-ch03-frm-sum}). Gl.~\ref{eq-ch02-cap-dh-poly} mit …“
- **Proposed:** „Gleichung~\ref{…}“ in these three sentence-initial places
- **Reason:** In German, an abbreviation is written out at the start of a sentence (pilot L29).

### L38
- **Where:** ch03_01.tex:332
- **Severity:** suggestion
- **Now:** „Die Beziehung Gl.~\ref{eq-ch03-trn-sub} ist der Satz von Hess“
- **Proposed:** „Die Beziehung in Gl.~\ref{eq-ch03-trn-sub} ist der Satz von Hess“
- **Reason:** An apposition with a bare reference number reads clipped.

## Counts

| Severity | Count |
| --- | --- |
| error | 5 |
| should-fix | 9 |
| suggestion | 24 |
| **total** | **38** |

## Translator's notes (10): judgment

1. ΔH_rück = −ΔH_hin: **accept**. It extends D1 consistently, uses the shared macro, and prints upright.
2. Subscript explanations: **accept**. Each is short, correct and appears once. See L18 (c) and OS item 4 (r).
3. English named once plus the term-base alternatives: **accept**. These are exactly the Chapter 3 rows of the gloss list.
4. Ethen, Ethin, Octan: **accept**. Whether to add „(Acetylen)“ once goes to OS (item 3).
5. „auch in Kilokalorien“: **accept**. Without „auch“ the sentence is false for EU labels. It still adds a word to the English, so it goes to OS (item 5).
6. Brennwert/Heizwert: **accept**. These are the current German norm terms, assigned in the right order (higher = Brennwert).
7. Heizrate: **accept**. It is standard DSC wording (Uni Jena PC-II DSC script, Netzsch and Mettler application notes), and it is per unit time, so it does not touch the rule against "Geschwindigkeit".
8. Exzesswärmekapazität: **accept provisionally**. A search found no German source for either form (weak evidence), so it goes to OS (item 2).
9. Word value „six“: **confirmed**. The current PDF prints „six“ (L5).
10. „Wer sorgfältig thermochemisch arbeitet“: **accept**. It is natural and gender-neutral.

## New terms (21): judgment

Accepted as proposed: Brennwert/Heizwert; Synthesegas; Heizrate; Probenzelle/Referenzzelle (right for protein
micro-DSC; materials DSC says „Tiegel“, which WP „Dynamische Differenzkalorimetrie“ uses); Übergangstemperatur and
Mittelpunkt der Entfaltung (the English also varies between "midpoint temperature" and "midpoint"); Zweizustandsmodell;
Lysozym aus Hühnereiweiß; Gärung/Gärlösung; Gärtank; Branntkalk/Kalkstein; Gefrierschrank mit No-Frost-Technik;
Verbrühung; Ammoniakreaktor; Gasheizung; Ethen/Ethin/Octan; Benzoesäure/Oxalsäure/Tristearin; Tiegel/Zünddraht;
Hydrierung. Exzesswärmekapazität is accepted provisionally (OS item 2).

My proposals: **Plimsoll-Zeichen** accepted, but **Lademarke → Freibordmarke** (L17). **Schaumstoffbecher →
Styroporbecher** (L32, editor's choice).

## Titles (stil_de.md §5a): judgment

All 25 titles in `titles.md` are short German noun phrases, as German lecture notes have them; none is a calque that
reads oddly. All are accepted. „Der Satz von Hess“ with its article and „Die Wärme eines Methanolreaktors“ / „Die
Wärme in einem Ammoniakreaktor“ are fine. One small remark: the two example titles use different prepositions („eines“,
„in einem“); making them parallel is optional. No title matches a German Atkins or Wedler heading as far as I can
judge without their contents pages (stil_de.md §6 leaves that check to a reviewer with access).

## Verdict

The chapter carries the physics over faithfully: every sign, inequality, direction of change and condition matches
the English, the term base and §4a are applied with care, and the first-use subscript explanations are short, correct
and placed once. The defects are of the known kinds: three word-order collisions (L2–L4), a duplicated word left from
a late edit (L1), the pending word value „six“ (L5), and a handful of calques and misattached pronouns (L6–L14, with
L11 inverting the meaning). Once the errors and should-fix items are applied, the chapter reads as native German
textbook prose. What remains is polish.

## For OS (at most 5)

1. **„Peak“ or „Maximum“ in DSC (3.3: caption of the DSC figure, lines 221, 237, 242, 245, 253, 257; `prc-ch03-cal-dscflow` and its
   solution).** The translation writes „Maximum“, but it also speaks of „die Fläche unter dem Maximum“ and „die Fläche
   zwischen dem Maximum und der Basislinie“, and a maximum is a point. German DSC usage writes „Peak“ and „Peakfläche“
   (Uni Jena PC-II script; Netzsch and Mettler-Toledo application notes). Proposal: „Peak“ (Duden: der Peak) for the
   feature, „Maximum“ only for its top („am Maximum des Peaks“). This is a term-base addition, so I did not file it as
   a flag.
2. **Exzesswärmekapazität or Überschusswärmekapazität** for "excess heat capacity". No German source turned up for
   either; absence in a search is weak evidence.
3. **„Ethin (Acetylen)“ once** at its first mention (table 3.2 or text). Acetylen is still the everyday and industrial
   name; the term base has no row for it.
4. **Δ_r explained at its definition** (3.1, line 208), two paragraphs after its first appearance in the thermochemical
   equation (line 184). Keep this, or move the explanation to line 186 alongside c?
5. **„auch in Kilokalorien“** (3.2, line 297): the word „auch“ adds to the English to keep the sentence true for EU
   labels. Confirm.

## English-source issues

- ch03_03_solutions.tex, `chl-ch03-cal-fat` (a): the exponent in `\val{s33-p1-n}\times10^{-4}` is typed by hand
  (CLAUDE.md rule 1), as the translator reported. Confirmed.
- ch03_03_solutions.tex, `prc-ch03-cal-dscflow` (b): "A triangle that is $w$ wide at half its height $h$" lets $h$ be
  read as half the height; "A triangle of height $h$ that is $w$ wide at half its height" is unambiguous (see L14).
