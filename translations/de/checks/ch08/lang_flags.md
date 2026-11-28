# Language and science flags: German Chapter 8 (chemical equilibrium)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
claude-opus-5-5, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` (v1).

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (sections A, B incl.
Kapitel 8, C, F, G, H, I), `translations/de/agents/translator_de.md` (incl. the provisional v1.1 rules),
`translations/de/checks/os_items_full.md`, the pilot's `translations/de/checks/lang_flags.md`, CLAUDE.md rules 1–4.
Compared paragraph by paragraph: `book/src/ch08_opener.tex`, `ch08_01.tex` … `ch08_04.tex` with `_practice` and
`_solutions` against the same names in `translations/de/src/`; `translations/de/macros/ch08.tex`; printed text of
`translations/de/de_ch08_tr.pdf` (pdftotext) for the word-order check. The Haber-Bosch line edited after that build
was read in the source (ch08_04.tex:407–409) and is correct. Translator's notes in `translations/de/checks/ch08/`
(notes.md, terms_new.md, titles.md, english_issues.md). Figure strings are out of scope.

Line numbers refer to the German files in `translations/de/src/`. Severity: **error** (wrong, or reads as wrong math
or physics), **should-fix** (a native editor would change it), **suggestion** (a clear improvement, editor's choice).
"Now" and "Proposed" are exact source strings, so each fix can be applied as a string replacement (a line break in
the source is shown as ⏎).

## Mechanical results

- `\label`, `\ref`, `\eqref`, `\val`, `\begin{…}` keys: the same multisets as the English in all 13 files. `\val`
  order differs only where German word order moves a key: ch08_03.tex (`s83-ac-pKa` / `s83-T`, Essigsäure sentence)
  and ch08_04.tex (`s84-ar-y`, `s84-y200`, `s84-T`, `s84-p`, argon sentence). Both correct.
- Counts of `\item`, `\term`, `\SI`, `\step`, figures, tables, equations, boxes, practice items and challenges:
  equal to the English, same order. `\opchemterm` and its index entry kept (8.2).
- No decimal point in German text or math outside `\SI`, `\num`, `\val`; no "du"; no "Sie" in running text; quotes
  „…“ throughout; dashes as stil_de.md §2. Box names follow stil_de.md §5 (Häufiger Irrtum, Aus der Praxis,
  Kurzbeispiel, Mathe-Hinweis, Vorgehen/Lösung/Jetzt Sie, Ergebnis). Lists of decimal numbers use semicolons
  (8.4 solution V, ln φ values).
- Word-order scan (source tokens and PDF text): one collision, flag L1.
- Word values: `s84-q-side1`–`3` and `s84-q-nreal` still print "above", "below", "two" in de_ch08_tr.pdf
  (translator's note 9). The German sentences read correctly with „über“, „unter“, „zwei“; recheck after
  `strings/ch08_04.py` exists.
- D19: K_a, K_w, K_sp kept; the school forms K_S (8.3, line 33–34), K_W (line 148–149) and K_L (line 288–289) are each
  named once; the subscripts a and sp are explained once („von engl. *acid*“, „sp von engl. *solubility product*“).
  Done as decided. K_B (line 156) goes beyond D19, see "for OS" 2.

## Flags

### L1
- **Where:** ch08_04.tex:212–213
- **Severity:** error
- **Now:** „Geben wir dem Einsatzgemisch von⏎Tabelle~\ref{tab-ch08-cmp-nh3} \SI{\val{s84-ar-a}}{\mole} Argon zu“
- **Proposed:** „Geben wir dem Einsatzgemisch von⏎Tabelle~\ref{tab-ch08-cmp-nh3} noch \SI{\val{s84-ar-a}}{\mole} Argon zu“
- **Reason:** The print reads „Tabelle 8.2 0,40 mol Argon“, a table number running into a value.

### L2
- **Where:** ch08_01.tex:69
- **Severity:** should-fix
- **Now:** „$\xi=\SI{\val{s81-n0}}{\mole}$, der freien Enthalpie, die die beiden Gase hätten, wenn sie in“
- **Proposed:** „$\xi=\SI{\val{s81-n0}}{\mole}$; das ist die freie Enthalpie, die die beiden Gase hätten, wenn sie in“
- **Reason:** The dative apposition attaches to „bei ξ = 1 mol“ instead of the end value after „bis“ (accusative).

### L3
- **Where:** ch08_01.tex:196–197
- **Severity:** should-fix
- **Now:** „Mit welchen Stoffmengen an Reaktanten und Produkten ein Gefäß auch beginnt,⏎die Zusammensetzung im Gleichgewicht macht $Q$ gleich demselben $K$.“
- **Proposed:** „Mit welchen Stoffmengen an Reaktanten und Produkten man in einem Gefäß auch beginnt,⏎im Gleichgewicht nimmt $Q$ stets denselben Wert $K$ an.“
- **Reason:** „macht Q gleich demselben K“ is a calque of "makes Q equal to"; a vessel does not „beginnen mit“.

### L4
- **Where:** ch08_01_solutions.tex:57–58; ch08_03.tex:78–79; ch08_03.tex:480; ch08_03_solutions.tex:25–26
- **Severity:** should-fix
- **Now / Proposed (four replacements):**
  1. „weil sich Stickstoff und⏎Sauerstoff herausheben“ → „weil Stickstoff und⏎Sauerstoff herausfallen“
  2. „hebt sich⏎die Konvention heraus“ → „fällt⏎die Konvention heraus“
  3. „in der sich Phosphat und Wasser herausheben“ → „in der Phosphat und Wasser herausfallen“
  4. „so hebt sich $\mathrm{H^+}$⏎heraus“ → „so fällt $\mathrm{H^+}$⏎heraus“
- **Reason:** „sich herausheben“ means "stand out" (Austrian math: "factor out"), not "cancel"; the term base
  (G, "drops out; cancels") locks „fällt heraus; kürzt sich weg“. The same calque is in other chapters (for OS 1).

### L5
- **Where:** ch08_02.tex:296; ch08_04.tex:392
- **Severity:** should-fix
- **Now:** „ergibt sich die Gerade ausdrücklich,“ / „Der Druck geht ausdrücklich in“
- **Proposed:** „ergibt sich die Gerade explizit,“ / „Der Druck geht explizit in“
- **Reason:** "explicitly" in mathematics is „explizit“; „ausdrücklich“ means "expressly" (said in words).

### L6
- **Where:** ch08_04.tex:386
- **Severity:** should-fix
- **Now:** „zieht die Shift-Reaktion die Reformierung dagegen voran“
- **Proposed:** „treibt die Shift-Reaktion die Reformierung dagegen voran“
- **Reason:** „voranziehen“ is not idiomatic; the German idiom is „vorantreiben“ (as in 8.2: „treibt … voran“).

### L7
- **Where:** ch08_03.tex:321–322
- **Severity:** should-fix
- **Now:** „Ein zugesetztes Ion, das das Salz selbst⏎enthält,“
- **Proposed:** „Ein zugesetztes Ion, das auch im Salz selbst⏎vorkommt,“
- **Reason:** With „das das“ the clause also reads "an ion that contains the salt"; the relative pronoun's role is ambiguous.

### L8
- **Where:** ch08_02.tex:382–385 (caption, Figure 8.2)
- **Severity:** should-fix
- **Now:** „fällt zwischen Raumtemperatur und der⏎  Reaktortemperatur um einen Faktor von etwa⏎  $\val{s82-a-drop}\times10^{\val{s82-a-drop-exp}}$, bis \SI{\val{s82-a-TR}}{\kelvin}, fast entlang⏎  einer Geraden.“
- **Proposed:** „fällt zwischen Raumtemperatur und der⏎  Reaktortemperatur von \SI{\val{s82-a-TR}}{\kelvin} fast entlang einer Geraden um einen Faktor von etwa⏎  $\val{s82-a-drop}\times10^{\val{s82-a-drop-exp}}$.“
- **Reason:** The detached „bis 700 K“ after the factor reads as "a factor of … up to 700 K"; the English says "the converter temperature of 700 K".

### L9
- **Where:** ch08_03_practice.tex:69–72 (V8.x, acid load)
- **Severity:** should-fix
- **Now:** „Angenommen, eine starke Säure fügt⏎\SI{\val{s83-p2-load}}{\milli\mole\per\litre} Wasserstoffionen, die mit Hydrogencarbonat zu⏎gelöstem Kohlenstoffdioxid reagieren, dem Plasma aus dem Kasten „Aus der Praxis“ in⏎Abschnitt~\ref{sec-ch08-solution} zu.“
- **Proposed:** „Angenommen, eine starke Säure führt dem Plasma aus dem Kasten „Aus der Praxis“ in⏎Abschnitt~\ref{sec-ch08-solution} zusätzlich \SI{\val{s83-p2-load}}{\milli\mole\per\litre} Wasserstoffionen zu, die mit Hydrogencarbonat zu⏎gelöstem Kohlenstoffdioxid reagieren.“
- **Reason:** The separable verb „fügt … zu“ spans 20 words and a relative clause (stil_de.md §3); „zusätzlich“ keeps „Abschnitt 8.3“ and the value apart.

## Suggestions

### L10
- **Where:** ch08_01.tex:205–207 (Math note)
- **Severity:** suggestion
- **Now:** „Eine⏎Änderung um $RT$, also um \SI{\val{s81-RT}}{\kilo\joule\per\mole} bei \SI{\val{s81-T}}{\kelvin},⏎in $\Delta_\mathrm{r}G^\circ$ multipliziert“
- **Proposed:** „Eine⏎Änderung von $\Delta_\mathrm{r}G^\circ$ um $RT$, also um \SI{\val{s81-RT}}{\kilo\joule\per\mole} bei \SI{\val{s81-T}}{\kelvin},⏎multipliziert“
- **Reason:** „in ΔrG°“ trails the apposition and is hard to attach.

### L11
- **Where:** ch08_01.tex:470 (Quick example)
- **Severity:** suggestion
- **Now:** „-mal so viel wie der Gleichgewichtsdruck“
- **Proposed:** „-mal so hoch wie der Gleichgewichtsdruck“
- **Reason:** A pressure is „hoch“; „so viel“ fits amounts (pilot L34).

### L12
- **Where:** ch08_01_practice.tex:77–79 (V8.x, 1 atm)
- **Severity:** suggestion
- **Now:** „Zeigen Sie, dass⏎sich $K$ beim Wechsel“ … „Faktor $(\val{s81-atm})^{-\Delta\nu_\mathrm{g}}$ multipliziert.“
- **Proposed:** „Zeigen Sie, dass⏎$K$ beim Wechsel“ … „Faktor $(\val{s81-atm})^{-\Delta\nu_\mathrm{g}}$ zu multiplizieren ist.“
- **Reason:** „K multipliziert sich mit“ is not German; a reflexive "multiplies itself".

### L13
- **Where:** ch08_01_solutions.tex:33–34
- **Severity:** suggestion
- **Now:** „$\Delta_\mathrm{r}G^\circ$ das Vorzeichen, auf $+\SI{\val{s81-a-G-m}}{\kilo\joule\per\mole}$, und“
- **Proposed:** „$\Delta_\mathrm{r}G^\circ$ das Vorzeichen und wird zu $+\SI{\val{s81-a-G-m}}{\kilo\joule\per\mole}$, und“
- **Reason:** „das Vorzeichen, auf +32,9 kJ mol⁻¹“ has no verb for „auf“.

### L14
- **Where:** ch08_01_solutions.tex:71–72
- **Severity:** suggestion
- **Now:** „in Übereinstimmung im Rahmen der Rundung der⏎Tabelle.“
- **Proposed:** „was im Rahmen der Rundung der⏎Tabelle übereinstimmt.“
- **Reason:** Stiff nominal chain (stil_de.md §3).

### L15
- **Where:** ch08_01_solutions.tex:118–119
- **Severity:** suggestion
- **Now:** „also geht⏎$\ln(x_\mathrm{B}/x_\mathrm{A})\to-\infty$ und mit ihm die Steigung.“
- **Proposed:** „also strebt⏎$\ln(x_\mathrm{B}/x_\mathrm{A})$ gegen $-\infty$ und mit ihm die Steigung.“
- **Reason:** „geht … → −∞“ says "goes" twice, once in words and once as the arrow.

### L16
- **Where:** ch08_02.tex:147–148
- **Severity:** suggestion
- **Now:** „Bei der Ammoniaksynthese hebt⏎das $Q$ über $K$,“
- **Proposed:** „Bei der Ammoniaksynthese steigt⏎$Q$ dadurch über $K$,“
- **Reason:** The pronoun „das“ before Q is first read as an article („das Q“).

### L17
- **Where:** ch08_02.tex:172
- **Severity:** suggestion
- **Now:** „sagte es allerdings voraus, dass“
- **Proposed:** „würde es allerdings voraussagen, dass“
- **Reason:** „sagte“ reads as past indicative; the counterfactual needs the „würde“ form.

### L18
- **Where:** ch08_02.tex:181 (Common misconception)
- **Severity:** suggestion
- **Now:** „sodass die Zugabe von mehr Reaktant ein Gleichgewicht“
- **Proposed:** „sodass jede Zugabe eines Reaktanten ein Gleichgewicht“
- **Reason:** „Reaktant“ is a count noun; „mehr Reaktant“ is a calque of "more of a reactant".

### L19
- **Where:** ch08_02.tex:197–198
- **Severity:** suggestion
- **Now:** „senkt dieselbe Zugabe $Q$ um \val{s82-mb-pct}\,\% und bildet⏎Ammoniak.“
- **Proposed:** „senkt dieselbe Zugabe $Q$ um \val{s82-mb-pct}\,\%, und es bildet sich⏎Ammoniak.“
- **Reason:** The addition does not itself form ammonia.

### L20
- **Where:** ch08_02.tex:341 (Example 8.2)
- **Severity:** suggestion
- **Now:** „damit $\ln K(T_2)=“
- **Proposed:** „damit ist $\ln K(T_2)=“
- **Reason:** The clause has no verb.

### L21
- **Where:** ch08_02.tex:398–399
- **Severity:** suggestion
- **Now:** „Die Biegung⏎ist“
- **Proposed:** „Die Krümmung⏎ist“
- **Reason:** A curve's bend is „Krümmung“ („Gekrümmte Arrhenius-Diagramme“ in Ch. 10).

### L22
- **Where:** ch08_02.tex:409–410
- **Severity:** suggestion
- **Now:** „Das liegt weit unter⏎den $\val{s82-a-K}\times10^{\val{s82-a-K-exp}}$, die $K$ allein“
- **Proposed:** „Das liegt weit unter⏎dem Wert $\val{s82-a-K}\times10^{\val{s82-a-K-exp}}$, den $K$ allein“
- **Reason:** A single number with plural article and pronoun („den …, die“) reads oddly.

### L23
- **Where:** ch08_02_solutions.tex:108–109
- **Severity:** suggestion
- **Now:** „überschreitet diesen kleinen Wert etwa⏎\SI{\val{s82-p2-dT}}{\kelvin} früher.“
- **Proposed:** „überschreitet diesen kleinen Wert schon bei einer um etwa⏎\SI{\val{s82-p2-dT}}{\kelvin} tieferen Temperatur.“
- **Reason:** „früher“ is temporal; the English "earlier" means "at a lower temperature".

### L24
- **Where:** ch08_03.tex:66
- **Severity:** suggestion
- **Now:** „In der Gegenrichtung liefern Tabellen von“
- **Proposed:** „Umgekehrt liefern Tabellen von“
- **Reason:** Calque of "in the other direction".

### L25
- **Where:** ch08_03.tex:93–94
- **Severity:** suggestion
- **Now:** „Seine⏎Lehre liegt im Maßstab.“
- **Proposed:** „Lehrreich⏎ist er wegen des Maßstabs.“
- **Reason:** „Seine Lehre liegt im Maßstab“ is a literal rendering no German text would use.

### L26
- **Where:** ch08_03.tex:106–107
- **Severity:** suggestion
- **Now:** „das ganze⏎$\Delta_\mathrm{r}G^\circ$ ausmacht und mehr.“
- **Proposed:** „sogar mehr als das ganze⏎$\Delta_\mathrm{r}G^\circ$ ausmacht.“
- **Reason:** The trailing „und mehr“ is an English construction.

### L27
- **Where:** ch08_03.tex:126
- **Severity:** suggestion
- **Now:** „weil sich in verdünntem Wasser Molalitäts-“
- **Proposed:** „weil sich in verdünnter wässriger Lösung Molalitäts-“
- **Reason:** „verdünntes Wasser“ is not meaningful; see also the English-source list.

### L28
- **Where:** ch08_03.tex:243–244 (caption, Figure 8.3)
- **Severity:** suggestion
- **Now:** „den Anteil ein halb“
- **Proposed:** „den Anteil einhalb“
- **Reason:** The number word is written as one word.

### L29
- **Where:** ch08_03.tex:267–268 (In practice box)
- **Severity:** suggestion
- **Now:** „und mit dem⏎normalen Hydrogencarbonat im Plasma von“
- **Proposed:** „und mit der⏎normalen Hydrogencarbonatkonzentration im Plasma von“
- **Reason:** A substance does not have a value in mmol L⁻¹; its concentration does.

### L30
- **Where:** ch08_03.tex:365–366; ch08_03_solutions.tex:82–83
- **Severity:** suggestion
- **Now:** „\val{s83-we-fall} weniger als in reinem Wasser“ / „\val{s83-ws-fall} weniger als in reinem Wasser“
- **Proposed:** „\val{s83-we-fall} kleiner als in reinem Wasser“ / „\val{s83-ws-fall} kleiner als in reinem Wasser“
- **Reason:** „um einen Faktor … weniger“ is colloquial; the molality is „um einen Faktor kleiner“.

### L31
- **Where:** ch08_03.tex:459–460
- **Severity:** suggestion
- **Now:** „deshalb trägt⏎ein transformierter Wert stets seine Bedingungen mit sich.“
- **Proposed:** „deshalb wird⏎ein transformierter Wert stets mit seinen Bedingungen angegeben.“
- **Reason:** „trägt … mit sich“ is a calque of "carries its conditions".

### L32
- **Where:** ch08_03.tex:487
- **Severity:** suggestion
- **Now:** „Die Kopplung zählt noch mehr bei den Konzentrationen“
- **Proposed:** „Noch wichtiger wird die Kopplung bei den Konzentrationen“
- **Reason:** „zählt mehr“ is a calque of "matters more".

### L33
- **Where:** ch08_03.tex:493–494
- **Severity:** suggestion
- **Now:** „von Glucose-6-phosphat zu Glucose also diese Konstante“
- **Proposed:** „von Glucose-6-phosphat zu Glucose diese Konstante“
- **Reason:** „also … also nur“ in one clause.

### L34
- **Where:** ch08_03_solutions.tex:101
- **Severity:** suggestion
- **Now:** „Der Standardwert legte $N>\val{s83-e6-dG}/\val{s83-atp-dG}=\val{s83-e6-std}$ nahe, also“
- **Proposed:** „Der Standardwert würde $N>\val{s83-e6-dG}/\val{s83-atp-dG}=\val{s83-e6-std}$ nahelegen, also“
- **Reason:** As in L17: "would suggest" needs the „würde“ form.

### L35
- **Where:** ch08_04.tex:135–136
- **Severity:** suggestion
- **Now:** „; hier ist es ohne die Auftragung⏎gefunden.“
- **Proposed:** „; hier finden wir es ohne die Auftragung.“
- **Reason:** The state passive „ist gefunden“ is stiff.

### L36
- **Where:** ch08_04.tex:212
- **Severity:** suggestion
- **Now:** „Ein inertes Gas im Einsatzgemisch zerstört die Quadratwurzel nicht.“
- **Proposed:** „Auch mit einem inerten Gas im Einsatzgemisch bleibt der Weg über die Quadratwurzel offen.“
- **Reason:** A square root cannot be „zerstört“; the English "spoil" refers to the shortcut.

### L37
- **Where:** ch08_04.tex:259–260
- **Severity:** suggestion
- **Now:** „etwas weniger als⏎die \val{s84-y200} des Einsatzgemischs $1{:}3$.“
- **Proposed:** „etwas weniger als⏎der Wert \val{s84-y200} beim Einsatzgemisch $1{:}3$.“
- **Reason:** As in L22: a single value with a plural article.

### L38
- **Where:** ch08_04.tex:421–422 (In practice box)
- **Severity:** suggestion
- **Now:** „verdichtet und⏎zurückgeführt, eine \term{Rückführung}, die schließlich fast das ganze Einsatzgemisch umsetzt.“
- **Proposed:** „verdichtet und⏎wieder in den Reaktor geleitet; diese \term{Rückführung} setzt schließlich fast das ganze Einsatzgemisch um.“
- **Reason:** „zurückgeführt, eine Rückführung“ repeats itself.

### L39
- **Where:** ch08_04_solutions.tex:24
- **Severity:** suggestion
- **Now:** „die Näherung trägt also.“
- **Proposed:** „die Näherung ist also berechtigt.“
- **Reason:** „trägt“ is colloquial here.

## Counts

| Severity | Count |
| --- | --- |
| error | 1 |
| should-fix | 8 |
| suggestion | 30 |
| **total** | **39** |

## Translator's notes (10)

1. Dissoziation for acid "ionization", Säuredissoziationskonstante for "acidity constant": **accept**.
2. K_B named once beside K_S, K_W, K_L: **accept**, but it goes beyond D19 (for OS 2).
3. "ICE table" rendered as the table of initial, change and equilibrium values (engl. *ICE table*): **accept**; it
   matches `termwork/english_gloss_candidates.md` (row for 8.04).
4. Einsatzgemisch for "feed": **accept** (neutral for gases; also used for the SO₂ and methanol feeds).
5. Reaktor, Ammoniakreaktor for "converter": **accept**.
6. Hydrogencarbonat in the clinical box: **accept**. Spektrum's lexicon titles the entry
   „Hydrogencarbonat-Kohlensäure-Puffer“; DocCheck has „Bicarbonat-Puffer“. Both are in use.
7. scheinbar (K′, pK′): **accept** (for OS 3).
8. „Gekoppelte Reaktionen“ (8.3) and „Gekoppelte Gleichgewichte“ (8.4): **accept** the term base (for OS 4).
9. Word values above/below/two: mechanical, pending `strings/ch08_04.py`; the German sentences are built correctly.
10. b_acid → b_Säure via `\dechachtbsaeure`: **accept** (stil_de.md §4a; „Säure“ needs no explanation).

## New terms (18)

All 18 rows of `terms_new.md` **accepted**: Einsatzgemisch; (Ammoniak-)Reaktor; Dissoziation (der Säure);
Säuredissoziationskonstante; Basenkonstante; Autoprotolysekonstante; scheinbare Gleichgewichtskonstante, scheinbarer
pK′-Wert; transformierte freie Bildungsenthalpie; Reaktionsvolumen; Wassergas-Shift-Reaktion (chemie.de lexicon
title); Dampfreformierung, Reformer; Bruttoreaktion der Reformierung; Umschlagtemperatur (as in Ch. 5); Branntkalk,
Kalkofen; Gleichung vierten Grades; Probewert; the purge rendered as „ein kleiner Gasstrom wird abgezogen“
(process engineering also says „Purgegas“ and „ausschleusen“, but the plain wording reads better in a textbook);
Hydrogencarbonat.

## Titles (stil_de.md §5a)

All 32 titles in `titles.md` **accepted**. They are short noun phrases, standard terms where the English has them,
and none is a clause. „Der Bezug der Gleichgewichtskonstante“ (for "What the equilibrium constant refers to") is
the least concrete, but it covers the subsection (standard pressure, K_p, K_c, reversed equations), and I have no
better short title.

## Free sources consulted (6 searches)

- „hebt sich heraus“ for cancelling terms: no physics or chemistry source found using it. The usual forms are
  „heben sich auf“ and „fallen weg“, and the term base locks „fällt heraus; kürzt sich weg“. A search that finds
  nothing is weak evidence (L4).
- „scheinbare Gleichgewichtskonstante“ (biochemistry): no German lexicon entry found. English sources use
  "apparent" or "conditional constant". The evidence is thin either way (OS 3).
- „gekoppelte Gleichgewichte“: used as a subchapter title in a C.C. Buchner school chemistry book and in Spektrum's
  lexicon. Wegscheider (1911) writes „simultane Gleichgewichte“ (OS 4).
- Purge in ammonia plants: only patents found („Purgegas“, „ausgeschleust“). Not used for a flag.
- Bicarbonate buffer: Spektrum „Hydrogencarbonat-Kohlensäure-Puffer“, DocCheck „Bicarbonat-Puffer“ (note 6).
- Water–gas shift: chemie.de lexicon title „Wassergas-Shift-Reaktion“ (term accepted).

## Verdict

Every statement, sign, inequality, limit and number of the English is carried over correctly. The term base,
D19, the box names and the wir/Sie register hold throughout, and most of the chapter reads like German written by
a chemist. The one error is the word-order collision „Tabelle 8.2 0,40 mol“ (L1). The should-fix items are small
calques („sich herausheben“, „ausdrücklich“, „voranziehen“, „macht Q gleich K“), two attachment problems and one
long verb bracket. Once these are fixed, the chapter can go to the build gate. The suggestions are polish.

## For OS

1. „sich herausheben“ for "cancel" also appears outside Chapter 8: ch09_01.tex:275, ch09_02_solutions.tex:6,
   ch09_03.tex:386, ch10_05.tex:464, ch10_05_practice.tex:97. Proposed: apply L4's fix book-wide („fällt heraus“,
   „kürzt sich weg“, „heben sich auf“).
2. K_B („in der Schule meist K_B“, ch08_03.tex:156) goes beyond D19, which names K_S, K_W, K_L. Keep it, since it
   completes the set, or drop it if D19 is meant narrowly.
3. „scheinbare Gleichgewichtskonstante“ against „apparente Gleichgewichtskonstante“ for K′. No free German source
   settles this. The translator's choice is transparent German.
4. The near-identical titles „Gekoppelte Reaktionen“ (8.3, energy coupling) and „Gekoppelte Gleichgewichte“ (8.4,
   simultaneous equilibria) name two different concepts. The term base's form is attested in school use;
   „Simultane Gleichgewichte“ would keep them apart.

## English-source issues

- ch08_03.tex:119 (English), "since in dilute water the molality and concentration scales nearly coincide":
  "dilute water" should be "dilute aqueous solution" (German L27).
