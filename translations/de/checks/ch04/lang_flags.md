# Language and science flags: German edition, Chapter 4

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md`.

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`,
`translations/de/termwork/english_gloss_candidates.md` (rows for Chapter 4), `translations/de/agents/translator_de.md`
(including the provisional v1.1 rules), `translations/de/checks/os_items_full.md`, `translations/de/checks/lang_flags.md`
(pilot), CLAUDE.md rules 1–4, and the translator's `checks/ch04/notes.md`, `terms_new.md`, `titles.md`,
`english_issues.md`.

Compared paragraph by paragraph: English `book/src/ch04_opener.tex`, `ch04_01.tex` … `ch04_04.tex` with `_practice` and
`_solutions`, against the German files of the same names in `translations/de/src/`, and `translations/de/macros/ch04.tex`.
Printed text: `translations/de/de_ch04.pdf` (build of 2026-11-22 15:26, 31 pages), read with `pdftotext`. Figure strings
are out of scope (brief).

Line numbers refer to the German files in `translations/de/src/` unless another file is named. Severity: **error**
(wrong, or reads as wrong math or physics), **should-fix** (a native editor would change it), **suggestion** (a clear
improvement, editor's choice). "Now" quotes the source with line breaks collapsed to spaces.

## Mechanical results

A script compared, file by file, the sequences of `\label`, `\ref`/`\eqref`, `\val`, `\begin{…}`, `\term`,
`\includegraphics`, `\input`, and line counts of `\practiceitem`, `\challengeitem`, `\solution`, `\step`, `\section`,
`\subsection`, equations, figures, examples, derivations, Math notes and Key ideas.

- All 13 files: identical multisets of every command and key; `\label`, `\ref`, `\begin` and `\term` also agree in order.
  Same equations, figures, tables, examples, derivations, practice items and challenges, in the same order.
- `\val` order differs only inside single sentences, from German word order (no key lost or added): `ch04_01_practice`
  (s41-e5-m/T, s41-p1-q/Tcold), `ch04_02` (s42-w-Vvap/atm, s42-we-Tfc/Tf/atm, s42-ht-Ti/Tf), `ch04_03` (s43-hp-Th/Tc and
  -C pairs), `ch04_03_solutions` (s43-p2-dS-mag/T0), `ch04_04` (s44-hep-CTmax/Cmax-T, S20paper/Tlow, ice-share-l/T),
  `ch04_04_practice` and `_solutions` (s44-p1-cp700-drcp/T, p1-const-s/T). All correct.
- Word-order trap: a script listed every pair of formulas, `\SI`/`\num`/`\val` values and "Gl./Abbildung/Abschnitt~\ref"
  with only whitespace between them. Apart from the `${}=…$` continuation chains (one expression split for reflow), the
  only hit is `\SI{\val{s43-cl-t1}}{…}\SI{\val{s43-cl-t2}}{…}` (ch04_03.tex:554, also `s43-e6-t1/t2` in the 4.3
  solutions), taken over from the English; the minus comes from the negative value, so the print correctly reads as a
  sum. A grep of the PDF text for "Gl. 4.x" followed by a sign or symbol found nothing. The pilot's lesson has been
  applied throughout; L12 and L16 are the separable-verb variant (stil_de.md §3a).
- No „du"; no „Sie" in running text; quotation marks „…"; en dashes with spaces; no decimal point in German text or math
  outside `\SI`, `\num`, `\val`; lists of decimal numbers use semicolons (provisional rule, OS item 7).
- Printed PDF: one English word value appears in the German print (L1). Figure labels in the PDF are still English
  (strings pending; out of scope).

## Flags

### L1
- **Where:** ch04_02.tex:374 (`\val{s42-tr-n}`), printed in de_ch04.pdf, Section 4.2, Trouton paragraph
- **Severity:** error
- **Now:** the PDF prints „Von diesen bilden die six Flüssigkeiten von Diethylether bis Toluol …"
- **Proposed:** word value `s42-tr-n` = „sechs" in `translations/de/strings/ch04_02.py` (no change to the .tex)
- **Reason:** English word in the German print; the translator foresaw it (note 7), but the build still shows "six".

### L2
- **Where:** ch04_01.tex:455–456; ch04_02.tex:46; ch04_01_solutions.tex:110
- **Severity:** should-fix
- **Now:** „geht Wärme reversibel über, über einen nur infinitesimalen Temperaturunterschied" / „und Wärme tritt nur über einen infinitesimalen Temperaturunterschied über die Systemgrenze" / „Wärme geht nur über einen infinitesimalen Temperaturunterschied reversibel über"
- **Proposed:** „geht Wärme reversibel über, bei einem nur infinitesimalen Temperaturunterschied" / „und Wärme tritt nur bei einem infinitesimalen Temperaturunterschied über die Systemgrenze" / „Wärme geht nur bei einem infinitesimalen Temperaturunterschied reversibel über"
- **Reason:** "across a difference" rendered as „über", which then collides with the „über" of „übergehen"/„über die Systemgrenze".

### L3
- **Where:** ch04_01.tex:451–453
- **Severity:** should-fix
- **Now:** „Die Regel, dass Wärme von warm nach kalt fließt, die Abschnitt~\ref{sec-ch02-systems} in die Definition der Wärme aufgenommen hat, ist also eine Folge des zweiten Hauptsatzes."
- **Proposed:** „Abschnitt~\ref{sec-ch02-systems} hat die Regel, dass Wärme von warm nach kalt fließt, in die Definition der Wärme aufgenommen; sie ist also eine Folge des zweiten Hauptsatzes."
- **Reason:** The relative „die" follows „Wärme" (also feminine) and is first read as referring to it; the verb of the main clause comes 20 words late.

### L4
- **Where:** ch04_01.tex:337–338
- **Severity:** should-fix
- **Now:** „Die meiste Chemie spielt sich in einem zur Luft offenen Glaskolben oder in einem Gefäß in einem Wasserbad ab,"
- **Proposed:** „Chemische Vorgänge laufen meist in einem zur Luft offenen Glaskolben oder in einem Gefäß in einem Wasserbad ab,"
- **Reason:** „Die meiste Chemie" is a calque of "most chemistry".

### L5
- **Where:** ch04_02.tex:25–26
- **Severity:** should-fix
- **Now:** „Die thermodynamische Definition einer Entropieänderung fasst das genau,"
- **Proposed:** „Die thermodynamische Definition einer Entropieänderung präzisiert das,"
- **Reason:** „etwas genau fassen" is not the German for "make precise".

### L6
- **Where:** ch04_02.tex:110
- **Severity:** should-fix
- **Now:** „weil sie im reversiblen Wärme liefert und bei der Expansion ins Vakuum keine."
- **Proposed:** „weil sie beim reversiblen Vorgang Wärme liefert und bei der Expansion ins Vakuum keine."
- **Reason:** The elliptic „im reversiblen" next to „Wärme" is first parsed as „reversiblen Wärme".

### L7
- **Where:** ch04_02.tex:281–282
- **Severity:** should-fix
- **Now:** „aus einer Flüssigkeit, die nahe Raumtemperatur \SI{\val{s42-w-Vliq}}{\milli\litre} pro Mol einnimmt,"
- **Proposed:** „aus einer Flüssigkeit, die bei etwa Raumtemperatur ein Volumen von \SI{\val{s42-w-Vliq}}{\milli\litre} pro Mol einnimmt,"
- **Reason:** Term base G locks "near room temperature" = „bei etwa Raumtemperatur" („nahe Raumtemperatur" without article is the pilot's L23 defect); the noun also ran into the number.

### L8
- **Where:** ch04_02.tex:385–388
- **Severity:** should-fix
- **Now:** „Ein plausibles Bild für diese Regelmäßigkeit ist, dass das Sieden bei \val{s42-atm}~atm bei Flüssigkeiten, die bei ähnlichen Temperaturen sieden, eine Flüssigkeit aus dicht gepackten Molekülen in einen Dampf mit etwa demselben Volumen pro Molekül verwandelt."
- **Proposed:** „Ein plausibles Bild für diese Regelmäßigkeit: Bei Flüssigkeiten, die bei ähnlichen Temperaturen sieden, verwandelt das Sieden bei \val{s42-atm}~atm eine Flüssigkeit aus dicht gepackten Molekülen in einen Dampf mit etwa demselben Volumen pro Molekül."
- **Reason:** Three „bei" in a row and the verb after 25 words (stil_de.md §3, Satzklammer).

### L9
- **Where:** ch04_02_solutions.tex:126, 129, 130, 135 (`C_\mathrm{W}`, `T_\mathrm{W}`, `\Delta S_\mathrm{W}`)
- **Severity:** should-fix (for OS: touches §4a)
- **Now:** „$C_\mathrm{W}=…$", „$C_\mathrm{Cu}(T_\mathrm{Cu}-T)=C_\mathrm{W}(T-T_\mathrm{W})$", „$T=(C_\mathrm{Cu}T_\mathrm{Cu}+C_\mathrm{W}T_\mathrm{W})/(C_\mathrm{Cu}+C_\mathrm{W})$", „$\Delta S_\mathrm{W}=C_\mathrm{W}\ln(…)$"
- **Proposed:** replace every `\mathrm{W}` in this solution by `\mathrm{H_2O}`: „$C_\mathrm{H_2O}$", „$T_\mathrm{H_2O}$", „$\Delta S_\mathrm{H_2O}$"
- **Reason:** In this chapter T_w means "warm" about 100 times; here the water is the cold body, so T_W (case-only difference) invites exactly the wrong reading. A substance subscript (§4a: H₂O stays) matches C_Cu and needs no explanation.

### L10
- **Where:** ch04_03.tex:35
- **Severity:** should-fix
- **Now:** „Der Dampf expandiert durch eine Turbine, die den Generator antreibt,"
- **Proposed:** „Der Dampf entspannt sich in einer Turbine, die den Generator antreibt,"
- **Reason:** "expands through" is a calque; German power engineering says the steam „entspannt sich in der Turbine".

### L11
- **Where:** ch04_03.tex:38–39
- **Severity:** should-fix
- **Now:** „an der Turbine verlässt die Arbeit die Anlage, und im Kondensator verlässt sie $q_\mathrm{k}$,"
- **Proposed:** „an der Turbine verlässt die Arbeit die Anlage, und im Kondensator verlässt $q_\mathrm{k}$ die Anlage,"
- **Reason:** With object-first order „verlässt sie $q_\mathrm{k}$" reads as "it (the work) leaves q_k".

### L12
- **Where:** ch04_03.tex:52–58
- **Severity:** should-fix
- **Now:** „Der erste Hauptsatz verlangt dann $q_\mathrm{w}+q_\mathrm{k}+w=0$, sodass die Arbeit, die die Maschine in einem Zyklus verrichtet, [Gleichung eq-ch04-car-firstlaw] beträgt, die aufgenommene Wärme abzüglich der abgegebenen (Abbildung~\ref{fig-ch04-car-flows}a)."
- **Proposed:** „Der erste Hauptsatz verlangt dann $q_\mathrm{w}+q_\mathrm{k}+w=0$; für die Arbeit, die die Maschine in einem Zyklus verrichtet, gilt also [Gleichung eq-ch04-car-firstlaw unverändert] Sie ist die aufgenommene Wärme abzüglich der abgegebenen (Abbildung~\ref{fig-ch04-car-flows}a)."
- **Reason:** The finite verb „beträgt" stands alone after the displayed equation (stil_de.md §3a, pilot L18).

### L13
- **Where:** ch04_03.tex:60
- **Severity:** should-fix
- **Now:** „Der \term{Wirkungsgrad} einer Wärmekraftmaschine ist ihr Verhältnis,"
- **Proposed:** „Der \term{Wirkungsgrad} einer Wärmekraftmaschine ist das Verhältnis der beiden,"
- **Reason:** „ihr" is first read as the engine's ("its ratio"), not as "the ratio of work and q_w".

### L14
- **Where:** ch04_03.tex:78–79 (caption of fig-ch04-car-flows, panel b)
- **Severity:** should-fix
- **Now:** „Eine Luft-Wärmepumpe mit der in einem Feldtest gemessenen mittleren Leistung braucht Arbeit in Höhe von …"
- **Proposed:** „Eine Luft-Wärmepumpe mit der in einem Feldtest gemessenen mittleren Leistungszahl braucht Arbeit in Höhe von …"
- **Reason:** In a physics text „Leistung" is power (W); the English "performance" means the coefficient of performance.

### L15
- **Where:** ch04_03.tex:144–145
- **Severity:** should-fix
- **Now:** „das Gas tauscht also mit jedem Reservoir nur Wärme aus, solange seine eigene Temperatur gleich der des Reservoirs ist."
- **Proposed:** „das Gas tauscht also mit jedem Reservoir nur so lange Wärme aus, wie seine eigene Temperatur gleich der des Reservoirs ist."
- **Reason:** „nur Wärme" reads as "only heat (no work)"; the English restriction is on when heat is exchanged.

### L16
- **Where:** ch04_03.tex:364–369 (Beispiel ex-ch04-car-plant, Lösung)
- **Severity:** should-fix
- **Now:** „Je Megajoule Strom nimmt es \SI{\val{s43-pl-in}}{\mega\joule} Wärme auf und gibt \[ \frac{1-\eta}{\eta}=\frac{\val{s43-pl-1meta}}{\val{s43-pl-eta}} =\val{s43-pl-rej} \] Megajoule ab."
- **Proposed:** „Je Megajoule Strom nimmt es \SI{\val{s43-pl-in}}{\mega\joule} Wärme auf, und die abgegebene Wärme beträgt in Megajoule \[ \frac{1-\eta}{\eta}=\frac{\val{s43-pl-1meta}}{\val{s43-pl-eta}} =\val{s43-pl-rej}. \]" (and delete „Megajoule ab.")
- **Reason:** The separable verb „gibt … ab" spans a displayed equation and leaves „Megajoule ab." stranded (stil_de.md §3a).

### L17
- **Where:** ch04_03.tex:449
- **Severity:** should-fix
- **Now:** „Beide Grenzen wachsen über alle Grenzen, wenn sich die beiden Temperaturen einander nähern,"
- **Proposed:** „Beide Grenzen wachsen unbegrenzt, wenn sich die beiden Temperaturen einander nähern,"
- **Reason:** The locked phrase clashes with „Grenzen" (the COP limits) in the same clause; same local rewording as OS item 18.

### L18
- **Where:** ch04_03.tex:472 (Aus der Praxis)
- **Severity:** should-fix
- **Now:** „das durchschnittliche Gerät erreicht also etwa \val{s43-hp-frac}\,\% des Carnot-Wirkungsgrads."
- **Proposed:** „das durchschnittliche Gerät erreicht also etwa \val{s43-hp-frac}\,\% der Carnot-Grenze."
- **Reason:** For a heat pump the limit is a coefficient of performance (here about 6), not the engine efficiency 1 − T_k/T_w defined in this section; Ü (prc-ch04-car-mild) already says „Carnot-Grenze ihrer Leistungszahl". (German WP Leistungszahl does write "Carnot-Wirkungsgrad" here, hence not an error.)

### L19
- **Where:** ch04_03.tex:498–499
- **Severity:** should-fix
- **Now:** „Die beiden Formulierungen folgen auch auseinander, und jede zieht den Carnot-Wirkungsgrad als Grenze nach sich, der nichts anderes ist als $\Delta S_\mathrm{ges}\geq0$ für die beiden Reservoire."
- **Proposed:** „Die beiden Formulierungen lassen sich auch auseinander herleiten, und jede zieht die Carnot-Grenze des Wirkungsgrads nach sich, die nichts anderes ist als $\Delta S_\mathrm{ges}\geq0$ für die beiden Reservoire."
- **Reason:** An efficiency cannot "be" an inequality; the English "the Carnot limit" is the bound η ≤ 1 − T_k/T_w. „folgen auseinander" is rare outside logic texts.

### L20
- **Where:** ch04_04.tex:157
- **Severity:** should-fix
- **Now:** „die durch den Kristall gleichmäßig ansteigt"
- **Proposed:** „die durch den Kristall stetig ansteigt"
- **Reason:** "smoothly" (without jumps) is not „gleichmäßig" (uniformly, constant slope); the curve in panel (b) bends.

### L21
- **Where:** ch04_04.tex:382, 388, 398 (twice), 399, 401, 405, 426
- **Severity:** should-fix
- **Now:** „auf einer dieser Sauerstoff-Sauerstoff-Verbindungen", „Ende seiner Verbindung", „vier Verbindungen zu Nachbarn, und jede Verbindung", „$2N$ Verbindungen", „Enden seiner Verbindung", „auf seinen Verbindungen", „teilen sich Verbindungen"
- **Proposed:** „auf einer dieser Brücken", „Ende seiner Brücke", „vier Brücken zu Nachbarn, und jede Brücke", „$2N$ Brücken", „Enden seiner Brücke", „auf seinen Brücken", „teilen sich Brücken"
- **Reason:** In a chemistry text „Verbindung" means a compound („der Kristall hat 2N Verbindungen"); the links are the hydrogen bonds the previous sentence calls „Wasserstoffbrücke".

### L22
- **Where:** ch04_04.tex:498–499
- **Severity:** should-fix
- **Now:** „bilden sie Wasserdampf, nur \SI{\val{s44-rx-wg}}{\joule\per\kelvin\per\mole}."
- **Proposed:** „bilden sie Wasserdampf, so beträgt sie nur \SI{\val{s44-rx-wg}}{\joule\per\kelvin\per\mole}."
- **Reason:** A conditional clause without a main clause is not grammatical German.

### L23
- **Where:** ch04_04.tex:547–549
- **Severity:** should-fix
- **Now:** „und lässt für die Standardreaktion einen Gesamtgewinn von \SI{\val{s44-nh3-Stot}}{\joule\per\kelvin\per\mole}."
- **Proposed:** „und für die Standardreaktion bleibt ein Gesamtgewinn von \SI{\val{s44-nh3-Stot}}{\joule\per\kelvin\per\mole}."
- **Reason:** "leaves a gain" needs „übrig lassen"; „lässt … einen Gesamtgewinn" is incomplete.

### L24
- **Where:** ch04_04_solutions.tex:23–24 and 74–75
- **Severity:** should-fix
- **Now:** „und seine Fläche ist die Breite mal dem Mittelwert seiner beiden Höhen:" / „Jedes Trapez ist seine Breite mal dem Mittelwert seiner beiden Höhen;"
- **Proposed:** „und seine Fläche ist das Produkt aus Breite und Mittelwert seiner beiden Höhen:" / „Die Fläche jedes Trapezes ist das Produkt aus seiner Breite und dem Mittelwert seiner beiden Höhen;"
- **Reason:** „mal" is no preposition, so the dative is wrong after „ist"; and a trapezoid is not its area. (In the Math note, ch04_04.tex:142, the dative apposition is correct.)

## Suggestions

### L25
- **Where:** ch04_01.tex:186 (caption of fig-ch04-spo-narrow); the axis label in strings must follow
- **Severity:** suggestion (for OS)
- **Now:** „geteilt durch ihren Wert $W_\mathrm{gleich}$ bei gleichmäßiger Aufteilung"
- **Proposed:** „geteilt durch ihren Wert $W_\mathrm{max}$ bei gleichmäßiger Aufteilung"
- **Reason:** „W gleich" read aloud (screen reader, lecture) sounds like "W equals"; the even split is the maximum, and max is a kept Latin subscript (§4a).

### L26
- **Where:** ch04_01.tex:296; ch04_02.tex:142; ch04_03.tex:208
- **Severity:** suggestion
- **Now:** „der Quotientenregel aus dem Mathe-Hinweis oben" (and twice more)
- **Proposed:** „der Regel für den Logarithmus eines Quotienten aus dem Mathe-Hinweis oben" (likewise at the other two places)
- **Reason:** Consistency with Chapter 2 (flag L2 there): the term base uses „Quotientenregel" for the derivative rule. The cross-reference makes the meaning clear, so editor's choice.

### L27
- **Where:** ch04_02.tex:366–368; ch04_02_solutions.tex:97; ch04_04.tex:319
- **Severity:** suggestion
- **Now:** „in einer einzigen gestreckten Gestalt", „in viele Gestalten", „jede Gestalt", „Kettengestalten", „viele Gestalten"
- **Proposed:** „in einer einzigen gestreckten Konformation", „in viele Konformationen", „jede Konformation", „Kettenkonformationen", „viele Konformationen"
- **Reason:** A German chemist says „Konformation"; „Gestalt" sounds old-fashioned (§3a).

### L28
- **Where:** ch04_01.tex:463–464; ch04_01_practice.tex:16–17; ch04_02_practice.tex:69–70
- **Severity:** suggestion
- **Now:** „Berechnen Sie die Entropieänderungen des Kaffees, des Raums und insgesamt," / „die Entropieänderung des Argons, der Umgebung und insgesamt" / „die Entropieänderung des Kupfers, des Wassers und insgesamt"
- **Proposed:** „Berechnen Sie die Entropieänderung des Kaffees, die des Raums und die gesamte," / „die Entropieänderung des Argons, die der Umgebung und die gesamte" / „die Entropieänderung des Kupfers, die des Wassers und die gesamte"
- **Reason:** An adverb coordinated with two genitives is an English construction ("and in total").

### L29
- **Where:** ch04_02.tex:437 („fügte"), 493 („verlangte"); ch04_03.tex:46 („kostete"), 86 („verlangte"), 561 („erzeugte")
- **Severity:** suggestion
- **Now:** e.g. „Ein Wirkungsgrad von 1 verlangte $q_\mathrm{k}=0$"
- **Proposed:** „Ein Wirkungsgrad von 1 würde $q_\mathrm{k}=0$ verlangen" (likewise „würde … hinzufügen", „würde … verlangen", „würde … kosten", „würde keine erzeugen")
- **Reason:** Weak Konjunktiv II forms equal the preterite and read as past fact.

### L30
- **Where:** ch04_01.tex:25
- **Severity:** suggestion
- **Now:** „Eis schmilzt auf der Arbeitsplatte einer Küche."
- **Proposed:** „Eis schmilzt auf der Arbeitsplatte in der Küche."
- **Reason:** The genitive sounds stiff for "on a kitchen counter".

### L31
- **Where:** ch04_01.tex:194–195
- **Severity:** suggestion
- **Now:** „(der Exponent ist $\log_{10}2$, die Potenz, in die man 10 erheben muss, um 2 zu erhalten)"
- **Proposed:** „(der Exponent ist $\log_{10}2$, die Hochzahl, mit der man 10 potenzieren muss, um 2 zu erhalten)"
- **Reason:** In German „Potenz" is the result 10^x, not the exponent.

### L32
- **Where:** ch04_01.tex:444–445
- **Severity:** suggestion
- **Now:** „Im letzten Schritt sind die beiden Brüche auf den gemeinsamen Nenner $T_\mathrm{w}T_\mathrm{k}$ gebracht."
- **Proposed:** „Im letzten Schritt werden die beiden Brüche auf den gemeinsamen Nenner $T_\mathrm{w}T_\mathrm{k}$ gebracht."
- **Reason:** The state passive reads oddly for a step being done.

### L33
- **Where:** ch04_01.tex:450–451
- **Severity:** suggestion
- **Now:** „es sei denn, eine verrichtete Arbeit treibt die Übertragung an,"
- **Proposed:** „es sei denn, Arbeit wird verrichtet, um die Übertragung anzutreiben,"
- **Reason:** „eine verrichtete Arbeit" as an agent is unidiomatic.

### L34
- **Where:** ch04_01_practice.tex:62, 65; ch04_01_solutions.tex:114
- **Severity:** suggestion
- **Now:** „in einer bestimmten Hälfte" (twice), „in die bestimmte Hälfte"
- **Proposed:** „in einer vorgegebenen Hälfte" (twice), „in die vorgegebene Hälfte"
- **Reason:** "the given half"; „die bestimmte Hälfte" is odd German.

### L35
- **Where:** ch04_02.tex:34–36
- **Severity:** suggestion
- **Now:** „Reversibel einem System zugeführt, das groß genug ist, um bei \SI{\val{s42-df-T1}}{\kelvin} zu bleiben, erhöhen \SI{\val{s42-df-q}}{\kilo\joule} Wärme seine Entropie um"
- **Proposed:** „Führen wir einem System, das groß genug ist, um bei \SI{\val{s42-df-T1}}{\kelvin} zu bleiben, reversibel \SI{\val{s42-df-q}}{\kilo\joule} Wärme zu, so steigt seine Entropie um"
- **Reason:** A fronted participle phrase whose subject comes 15 words later is an English pattern.

### L36
- **Where:** ch04_02.tex:307; ch04_03.tex:175–176
- **Severity:** suggestion
- **Now:** „obwohl es \SI{\val{s42-fw-span}}{\kelvin} überspannt" / „weil sie dieselben beiden Temperaturen überspannt"
- **Proposed:** „obwohl es sich über \SI{\val{s42-fw-span}}{\kelvin} erstreckt" / „weil sie zwischen denselben beiden Temperaturen verläuft"
- **Reason:** „überspannen" (bridges, arches) for "spans" is a calque.

### L37
- **Where:** ch04_02.tex:225–227
- **Severity:** suggestion
- **Now:** „Das Erwärmen bei konstantem Volumen nimmt auf beiden Wegen \SI{\val{s42-tp-qheat}}{\kilo\joule} auf. Die isotherme Expansion nimmt dagegen \SI{\val{s42-tp-qexpA}}{\kilo\joule} auf,"
- **Proposed:** „Beim Erwärmen bei konstantem Volumen nimmt das Gas auf beiden Wegen \SI{\val{s42-tp-qheat}}{\kilo\joule} auf. Bei der isothermen Expansion nimmt es dagegen \SI{\val{s42-tp-qexpA}}{\kilo\joule} auf,"
- **Reason:** The gas takes up heat, not the process.

### L38
- **Where:** ch04_02.tex:354–355
- **Severity:** suggestion
- **Now:** „Von den beiden Erwärmungsschritten gewinnt die Flüssigkeit pro Kelvin mehr Entropie als das Eis,"
- **Proposed:** „Bei den beiden Erwärmungsschritten gewinnt die Flüssigkeit pro Kelvin mehr Entropie als das Eis,"
- **Reason:** The liquid is not one of the steps.

### L39
- **Where:** ch04_02.tex:418; 433
- **Severity:** suggestion
- **Now:** „Der Dampf ist in beiden Fällen ziemlich derselbe," / „Der größte Teil des Fehlbetrags stammt vom Dampf."
- **Proposed:** „Der Dampf ist in beiden Fällen weitgehend gleich," / „Der größte Teil der Abweichung stammt vom Dampf."
- **Reason:** „ziemlich derselbe" is colloquial; „Fehlbetrag" is a bookkeeping word.

### L40
- **Where:** ch04_02_solutions.tex:55–57
- **Severity:** suggestion
- **Now:** „(a) Bei konstantem Volumen ist nach Gl.~\ref{eq-ch04-ent-heat}, mit $C_V=nC_{V,\mathrm{m}}$ und $C_{V,\mathrm{m}}=\SI{\val{s42-e4-cv}}{…}$, sodass für ein Mol $C_V=\SI{\val{s42-e4-cv}}{\joule\per\kelvin}$ ist, die Entropieänderung"
- **Proposed:** „(a) Bei konstantem Volumen ist $C_V=nC_{V,\mathrm{m}}$ mit $C_{V,\mathrm{m}}=\SI{\val{s42-e4-cv}}{\joule\per\kelvin\per\mole}$, für ein Mol also $C_V=\SI{\val{s42-e4-cv}}{\joule\per\kelvin}$. Nach Gl.~\ref{eq-ch04-ent-heat} ist die Entropieänderung"
- **Reason:** „ist … die Entropieänderung" brackets 25 words and three formulas.

### L41
- **Where:** ch04_02_solutions.tex:76–77; 84; 121–122
- **Severity:** suggestion
- **Now:** „sich aneinander vorbei zu bewegen" / „die nahe \SI{\val{s42-tr-bz-Tb}}{\kelvin} siedet" / „bei einer niedrigeren Temperatur erhält als dem Schmelzpunkt, bei dem"
- **Proposed:** „sich aneinander vorbeizubewegen" / „die bei etwa \SI{\val{s42-tr-bz-Tb}}{\kelvin} siedet" / „bei einer niedrigeren Temperatur erhält als am Schmelzpunkt, an dem"
- **Reason:** Particle verb written together (Duden); „nahe" + number as in L7; comparison case.

### L42
- **Where:** ch04_03.tex:34; 42
- **Severity:** suggestion
- **Now:** „wo die Wärme des brennenden Brennstoffs es in heißen Dampf verwandelt." / „liegt an der Rückhälfte ihres Zyklus."
- **Proposed:** „wo die bei der Verbrennung des Brennstoffs freigesetzte Wärme es in heißen Dampf verwandelt." / „liegt an der zweiten Hälfte ihres Zyklus, dem Rückweg."
- **Reason:** „brennenden Brennstoffs" doubles the stem; „Rückhälfte" is not a German word.

### L43
- **Where:** ch04_03.tex:105
- **Severity:** suggestion
- **Now:** „Das Buch wurde erst bekannt, nachdem"
- **Proposed:** „Das Buch wurde erst weithin bekannt, nachdem"
- **Reason:** Fidelity: the English says "widely known"; the book was known to a few before 1834.

### L44
- **Where:** ch04_03.tex:137–138
- **Severity:** suggestion
- **Now:** „In heutiger Form führt der \term{Carnot-Prozess} ein ideales Gas in vier reversiblen Schritten zwischen zwei Reservoiren herum"
- **Proposed:** „In heutiger Form führt der \term{Carnot-Prozess} ein ideales Gas durch vier reversible Schritte zwischen zwei Reservoiren"
- **Reason:** „herumführen" ("show around") is odd for a cycle.

### L45
- **Where:** ch04_03.tex:316; 546–549
- **Severity:** suggestion
- **Now:** „Alle \SI{\val{s43-gp-q}}{\kilo\joule}, die über den Temperaturabstand gehen, senken" / „nehmen wir an, dass alle \SI{\val{s43-cl-qh}}{\mega\joule} der von seiner Kohle freigesetzten Wärme bei der Dampftemperatur eintraten und dass die \SI{\val{s43-cl-qc-mag}}{\mega\joule}, die es nicht in Strom umwandelt, es bei der Kondensatortemperatur verließen,"
- **Proposed:** „Je \SI{\val{s43-gp-q}}{\kilo\joule}, die über den Temperaturabstand gehen, senken" / „nehmen wir an, dass je \SI{\val{s43-cl-qh}}{\mega\joule} der von seiner Kohle freigesetzten Wärme bei der Dampftemperatur eintreten und die \SI{\val{s43-cl-qc-mag}}{\mega\joule}, die es nicht in Strom umwandelt, es bei der Kondensatortemperatur verlassen,"
- **Reason:** „alle 1,00 kJ" reads as "all of the 1.00 kJ"; the preterite turns a supposition into past fact.

### L46
- **Where:** ch04_03.tex:343–344
- **Severity:** suggestion
- **Now:** „Der Abdampf kondensiert bei \SI{\val{s43-pl-pcond-kPa}}{\kilo\pascal}, wo Wasser bei \SI{\val{s43-pl-Tc}}{\kelvin} siedet."
- **Proposed:** „Der Abdampf kondensiert bei \SI{\val{s43-pl-pcond-kPa}}{\kilo\pascal}, einem Druck, bei dem Wasser bei \SI{\val{s43-pl-Tc}}{\kelvin} siedet."
- **Reason:** „wo" after a pressure value reads as a place.

### L47
- **Where:** ch04_03.tex:414, 417
- **Severity:** suggestion
- **Now:** „in Rohrschlangen im Kühlraum" / „durch ein enges Ventil"
- **Proposed:** „in Rohrschlangen im Innenraum" / „durch ein Drosselventil"
- **Reason:** „Kühlraum" is a walk-in cold room; the term base has „Drosselung" for throttling.

### L48
- **Where:** ch04_03.tex:462–465
- **Severity:** suggestion
- **Now:** „lieferten Luft-Wärmepumpen im Mittel \val{s43-hp-spf}-mal so viel Wärme wie den Strom, den sie verbrauchten (einzelne Geräte reichten von \val{s43-hp-spf-lo} bis \val{s43-hp-spf-hi}), … Keiner der Hauptsätze wird verletzt."
- **Proposed:** „lieferten Luft-Wärmepumpen im Mittel \val{s43-hp-spf}-mal so viel Wärme, wie sie an Strom verbrauchten (die Werte einzelner Geräte lagen zwischen \val{s43-hp-spf-lo} und \val{s43-hp-spf-hi}), … Weder der erste noch der zweite Hauptsatz wird verletzt."
- **Reason:** The pumps do not deliver the electricity; „Geräte reichten von" is a calque; "neither law" means the two laws in play.

### L49
- **Where:** ch04_03.tex:557
- **Severity:** suggestion
- **Now:** „Tatsächlich verbrennt die Kohle weit heißer als der Dampf,"
- **Proposed:** „Tatsächlich ist die Kohleflamme weit heißer als der Dampf,"
- **Reason:** „verbrennt heißer" is unidiomatic.

### L50
- **Where:** ch04_03_practice.tex:5–6, 14
- **Severity:** suggestion
- **Now:** „kaltem Wasser, das aus der Tiefsee bei \SI{\val{s43-e1-Tc-C}}{\degreeCelsius} heraufgepumpt wird" / „Ein Gefrierschrank hält seinen Inhalt bei"
- **Proposed:** „kaltem Wasser von \SI{\val{s43-e1-Tc-C}}{\degreeCelsius}, das aus der Tiefsee heraufgepumpt wird" / „Ein Gefrierschrank hält seinen Inhalt auf"
- **Reason:** The temperature belongs to the water, not to the pumping; „auf … halten" as in Ü prc-ch04-spo-freezer.

### L51
- **Where:** ch04_04.tex:36
- **Severity:** suggestion
- **Now:** „$W=1$ bedeutet wohlgemerkt nicht,"
- **Proposed:** „Wohlgemerkt bedeutet $W=1$ nicht,"
- **Reason:** German typesetting avoids a sentence that starts with a formula.

### L52
- **Where:** ch04_04.tex:51–52 (translator note 6)
- **Severity:** suggestion
- **Now:** „eine \term{absolute Entropie}, oft auch nach dem dritten Hauptsatz benannt."
- **Proposed:** „eine \term{absolute Entropie}, oft auch „Entropie nach dem dritten Hauptsatz“ genannt."
- **Reason:** „nach dem dritten Hauptsatz benannt" does not say what the name is.

### L53
- **Where:** ch04_04.tex:373–375; 379; 389
- **Severity:** suggestion
- **Now:** „Manche Kristalle behalten eingefrorene Unordnung, … und behalten daher" / „hier ist das Abzählen schwieriger" / „Solche gemeinsamen Umlagerungen"
- **Proposed:** „Manche Kristalle enthalten eingefrorene Unordnung, … und behalten daher" / „hier ist das Abzählen verwickelter" / „Solche konzertierten Umlagerungen"
- **Reason:** Repetition; "subtle" is not "harder"; „konzertiert" is the chemist's word for "concerted".

### L54
- **Where:** ch04_04.tex:307; 429
- **Severity:** suggestion
- **Now:** „Das lässt weit mehr Möglichkeiten," / „lässt sich an kalorimetrischen Messungen an realem Eis prüfen."
- **Proposed:** „Das eröffnet weit mehr Möglichkeiten," / „lässt sich anhand kalorimetrischer Messungen an realem Eis prüfen."
- **Reason:** „lässt Möglichkeiten" is unidiomatic; „an … an" repeated.

### L55
- **Where:** ch04_04_practice.tex:35–36; 65
- **Severity:** suggestion
- **Now:** „lagert sich braunes Stickstoffdioxid teilweise paarweise zu farblosem Distickstofftetroxid zusammen," / „läuft bei etwa \SI{\val{s44-p1-T}}{\kelvin}."
- **Proposed:** „dimerisiert braunes Stickstoffdioxid teilweise zu farblosem Distickstofftetroxid," / „wird bei etwa \SI{\val{s44-p1-T}}{\kelvin} betrieben."
- **Reason:** Two stacked adverbs; „dimerisieren" is the chemist's verb; a process „läuft ab" or „wird betrieben".

### L56
- **Where:** ch04_04_solutions.tex:90–91; 132
- **Severity:** suggestion
- **Now:** „weil die breiten Trapeze dort unter der Kurve hindurchschneiden, wo sie sich am stärksten krümmt" / „deshalb laufen Kalköfen bei Rotglut."
- **Proposed:** „weil die breiten Trapeze dort unter der Kurve bleiben, wo sie sich am stärksten krümmt" / „deshalb werden Kalköfen bei Rotglut betrieben."
- **Reason:** „hindurchschneiden" is a calque of "cut beneath"; furnaces are operated, they do not „laufen".

### L57
- **Where:** ch04_03.tex:21–22 (first use of "cycle")
- **Severity:** suggestion
- **Now:** „eine Vorrichtung, die in Zyklen arbeitet"
- **Proposed:** „eine Vorrichtung, die in Zyklen (Kreisprozessen) arbeitet"
- **Reason:** German thermodynamics names the cyclic process „Kreisprozess" (WP „Carnot-Prozess": Kreisprozess about 8×, Zyklus 5×); naming it once lets „Zyklus" stand elsewhere. Not in the term base; see "New terms".

## Translator's notes (notes.md, 10 items)

1. **Word subscripts.** Kaffee, Raum, Küche (macro `\dechvierKueche` because of the umlaut in `\mathrm`), Eis, Meer: accept;
   they follow §4a's principle (book-internal English words become German), are short and read at once. Umg (T_Umg,
   q_Umg) follows the locked ΔS_Umg: accept. Gefrierschrank: accept, though long (15 letters); no shorter word is as
   clear. gleich: propose W_max instead (L25). N_Zelle and T_min are in §4a and used as locked.
2. **Water as W.** T_W next to T_w is a collision in this chapter: the only distinction is case, T_w ("warm") occurs about
   100 times, and in the quench solution the water is the cold body. Propose `\mathrm{H_2O}` (L9, for OS).
3. **English named once.** Accept all three (*working substance* without a `\term` is justified by the candidates list,
   4.03; COP stays in formulas) and „(Nernstsches Wärmetheorem)" as the term base asks; see "For OS" 4 on its position.
4. **Glaskolben for flask and bulb.** Accept (v1.1 rule, consistent with Chapter 2). Heavy in 4.1 (about 15 times), but
   „Kolben" for the piston appears in 4.2 practice and 4.3, so one word throughout is right.
5. **Carnot plate quoted in English.** Accept; the long description must transcribe what the image shows.
6. **"Third-law entropy".** Accept the paraphrase; at 4.4:51–52 make the name explicit (L52).
7. **Word value s42-tr-n.** Confirmed: the current PDF prints "six" (L1).
8. **Jahresarbeitszahl.** Optional addition; see "For OS" 5.
9. **Titles.** Accept; see "Titles".
10. **heiß/kalt in text, w/k in subscripts.** Accept; „das heiße Reservoir bei $T_\mathrm{w}$" reads without comment,
    as TUC1 does.

## New terms (terms_new.md, 21 rows)

All accepted, with two remarks:

- Kaltdampfprozess: accept. German WP has no article of that title, but uses the word in three articles
  (Clausius-Rankine-Kreisprozess, Dampfstrahlkälteanlage, Kühlschifffahrt; the last says household refrigerators work
  this way).
- Eisregeln: accept, always in quotation marks as in the text: German WP „Eisregeln" is an article about rules for ice
  skating rinks; the chemistry articles (WP „Eis") do not use the term. Weak evidence either way.
- Luft-Wärmepumpe: WP „Wärmepumpe" uses it; Erdwärmepumpe is not used there (it says Erdwärme, Erdreich), but it is the
  everyday name. Accept both.

Proposed additions for the term base: cycle (thermodynamic) → Kreisprozess for the process, Zyklus/Umlauf for one pass
(L57); link (O–O in ice) → Brücke (L21); conformation, chain shape → Konformation (L27); concerted rearrangement →
konzertierte Umlagerung (L53); throttle valve → Drosselventil (L47); Carnot limit of a heat pump or refrigerator →
Carnot-Grenze (der Leistungszahl) (L18).

## Titles (titles.md, stil_de.md §5a)

All 38 titles are short German noun phrases written from the content; none is a literal title and none matches a German
commercial heading beyond standard terms (Carnot-Prozess, dritter Hauptsatz, Clausius-Ungleichung). Accept all but one:

- Derivation in 4.2, „Entropieänderung eines idealen Gases bei Änderung von Temperatur und Volumen" (11 words, „Änderung"
  twice): propose „Entropieänderung bei Erwärmung und Expansion", which names the two reversible steps of the derivation.
- Chapter title „Entropie und die Richtung spontaner Vorgänge": keep; the translator's alternative „Entropie und der
  zweite Hauptsatz" is plainer but loses "arrow of change". OS's choice.

## Free sources consulted (role file point 6)

1. de.wikipedia „Carnot-Prozess": "Carnot-Kreisprozess oder -Zyklus"; Kreisprozess about 8×, Zyklus about 5× (L57).
2. de.wikipedia „Leistungszahl": writes „Carnot-Wirkungsgrad für eine reversible Wärmepumpe" and calls the reciprocal of
   the Carnot factor the limit of the Leistungszahl; hence L18 is should-fix, not error.
3. de.wikipedia „Jahresarbeitszahl" (redirects to „Wärmepumpe"): JAZ = yearly heat delivered / electrical energy used;
   uses „Luft-Wärmepumpe", not „Erdwärmepumpe".
4. de.wikipedia search „Kaltdampfprozess": no article, three articles use the word (see above).
5. de.wikipedia „Eisregeln": skating-rink rules; „Eis": hydrogen bonds named „Wasserstoffbrücken", no word for the
   O–O link (supports L21's „Brücke"; absence is weak evidence).
6. Duden (via search) on „deren/derer": both accepted after a preposition („innerhalb deren oder derer"); I therefore
   do not flag „oberhalb derer" (ch04_04_practice.tex:86).

## For OS (unsure; at most 5)

1. **Water subscript in the 4.2 quench solution (L9).** §4a locks C_W for water (Chapter 3), but in Chapter 4 T_W meets
   T_w (warm). Use `\mathrm{H_2O}` here (my proposal), or keep W?
2. **W_gleich or W_max (L25)** in the caption of fig-ch04-spo-narrow and axis label.
3. **Kreisprozess (L57).** Name it once in 4.3 and add it to the term base?
4. **„(Nernstsches Wärmetheorem)" at the S = 0 statement (4.4:33).** Historically Nernst's theorem is the weaker form
   (ΔS → 0 for transitions between condensed phases), which the book states at 4.4:55. German WP equates the names, and
   the term base asks for the gloss at the `\term`. Keep it there, or move it to line 55?
5. **„(Jahresarbeitszahl)" once in the heat-pump box (translator note 8).** The English names no term, but the box
   describes exactly the JAZ that German field tests report. An addition like D14's RGT-Regel; I would add it.

## English-source issues

- ch04_03.tex:253–254: "The Clausius statement, near the end of this section, extends the result to any working
  substance." The subsection near the end is the Clausius inequality; the Clausius statement is in "The second law in
  three forms". Possibly "Clausius inequality" was meant; the German follows the English („Formulierung von Clausius").
- Agree with the translator's two items (`\celsius` in the lime solution; the operator-less `\SI…\SI` pair in the
  Clausius sum, which prints correctly).

## Counts

| Severity | Count |
| --- | --- |
| error | 1 |
| should-fix | 23 |
| suggestion | 33 |
| **total** | **57** |

## Verdict

The German carries the physics of Chapter 4 faithfully: every sign, inequality, limit and condition means what the
English means, the structure and every `\val` key are intact, and the pilot's word-order lesson is applied, so no formula
collides with a number or an equation reference. The one error is a build artifact (the word value "six" printed in the
German text), and the should-fix items are single words or constructions that mislead a careful reader (Verbindung for an
O–O link, Leistung for a coefficient of performance, „nur Wärme", „ihr Verhältnis", T_W beside T_w) or English patterns
(„expandiert durch", „über … über", stranded verbs after displays). With those fixed, a German lecturer would accept the
chapter as native writing.
