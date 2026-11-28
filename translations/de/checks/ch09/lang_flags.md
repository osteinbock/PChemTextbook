# Language and science flags: German Chapter 9 (Elektrochemie)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` v1.

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md` (all sections, A–I),
`translations/de/agents/translator_de.md` (with the provisional v1.1 rules), `translations/de/checks/lang_flags.md`
(pilot), `translations/de/checks/os_items_full.md`, CLAUDE.md rules 1–4. Compared paragraph by paragraph:
`book/src/ch09_opener.tex`, `ch09_01.tex` … `ch09_03.tex` with `_practice` and `_solutions` against the same names in
`translations/de/src/`; `translations/de/macros/ch09.tex`; the translator's `checks/ch09/notes.md`, `terms_new.md`,
`titles.md`, `english_issues.md`. Printed text: `translations/de/de_ch09.pdf` (build 2026-11-22 15:27, newer than every
source file) through `pdftotext`; the math glyphs drop out of the extracted text, so the word-order check also ran
over the LaTeX source (script: every pair of math, `\SI`, `\num`, `\val` or "Gl./Abbildung … \ref" tokens with
nothing but space between them). Figure strings (`strings/ch09_*.py`) are out of scope per the brief; the
alt texts and long descriptions written inside the `.tex` files (two photos, Daniell schematic) were checked.

Line numbers refer to the German files in `translations/de/src/` unless stated. Severity: **error** (wrong, or reads as
wrong math or physics), **should-fix** (a native editor would change it), **suggestion** (a clear improvement,
editor's choice).

## Mechanical results

- All 10 files: the same `\label` keys (24), `\ref`/`\eqref` keys, `\val` keys (985), environments, `\item`s,
  `\term`s, `\SI` counts and `\step`s as the English, in the same order. Six `\val` pairs swap places because of
  German word order (s91-RTF/s91-T; s92-slope/s92-T25C/s92-T25K twice; s92-e7-dEdT/s92-T; s92-slope/s92-T;
  s93-cc-4/s93-T); all correct.
- No decimal point in German text or math outside `\SI`, `\num`, `\val`; percent with `\,`; „…" quotes; no "du",
  no "Sie" in running text; Gl./Abbildung/Abschnitt references written as stil_de §2 says.
- Word-order trap: no formula–formula, formula–number or "Gl. n.m"–formula collision in the source scan; one
  unit–formula pair ("je 0,025 mol kg⁻¹ KH₂PO₄", 9.2:389) is ordinary chemical usage. No separable verb is left
  stranded after a display. One printed unit problem, L1.
- Box names, Vorgehen/Lösung/Jetzt Sie/Ergebnis, Ü/V labels follow stil_de §5. §4a: w_nvol, a_links/a_rechts,
  E°_rechts/E°_links, [J]_innen/[J]_außen correct; "mem" explained once at first use (9.3:377), as §4a requires.
  §3b glosses at Zellspannung, Standardwasserstoffelektrode, Konzentrationselement match `english_gloss_candidates.md`.

## Flags

### L1
- **Where:** ch09_03.tex:260–262
- **Severity:** error
- **Now:** „das entspricht $2F\times\SI{\val{s93-co-drive}}{\volt}$ ${}=\SI{\val{s93-co-drive-G}}{\kilo\joule\per\mole}$ pro Mol gelösten Eisens."
- **Proposed:** „das entspricht $2F\times\SI{\val{s93-co-drive}}{\volt}$ ${}=\SI{\val{s93-co-drive-G}}{\kilo\joule\per\mole}$, bezogen auf das gelöste Eisen."
- **Reason:** The print reads „276 kJ mol⁻¹ pro Mol gelösten Eisens", that is kJ per mole per mole; the English has "kJ mol⁻¹ of iron dissolved".

### L2
- **Where:** ch09_01.tex:275; ch09_02.tex:85–86; ch09_02_solutions.tex:6; ch09_03.tex:386
- **Severity:** should-fix
- **Now:** „die sich heraushebt, weil" / „so heben sich die Wasserstoffanteile heraus;" / „Konstante heraushebt." / „und hebt sich heraus."
- **Proposed:** „die herausfällt, weil" / „so fallen die Wasserstoffanteile heraus;" / „Konstante weghebt." / „und hebt sich weg."
- **Reason:** Term base G locks "cancels" as „fällt heraus; kürzt sich weg". „Herausheben" is Austrian school German for factoring out (ausklammern), not for cancelling; in Germany it is not used for this at all.

### L3
- **Where:** ch09_02_solutions.tex:9, 18–19, 60, 135; ch09_02.tex:148, 153, 278–279, 349; ch09_03.tex:179, 230, 252, 263, 270, 275, 369; ch09_03_practice.tex:24, 28; ch09_03_solutions.tex:32, 40, 44–48
- **Severity:** should-fix
- **Now:** „Sauerstoffpaar(s)", „Eisenpaar", „Zinkpaar", „Zinnpaar", „Silberpaar", „Iodpaar", „Wasserstoffpaar(s)", „Metallpaar(s)", „Eisen(III)-Eisen(II)-Paar", „Eisen(II)-Paars"
- **Proposed:** „Sauerstoff-Redoxpaar(s)", „Eisen-Redoxpaar", „Zink-Redoxpaar", „Zinn-Redoxpaar", „Silber-Redoxpaar", „Iod-Redoxpaar", „Wasserstoff-Redoxpaar(s)", „Metall-Redoxpaar(s)" (as 9.2:46 already writes), „Redoxpaar Eisen(III)/Eisen(II)", „Redoxpaars Eisen(II)/Eisen" (string replacement of each compound; bare „Paar" as an anaphor right after „Redoxpaar", 9.2:28, 87, 110–115, 277, can stay)
- **Reason:** Term base G: "oxygen couple / iron couple → Sauerstoff- / Eisen-Redoxpaar; nicht: Paar". „Sauerstoffpaar" also reads as a pair of oxygen atoms.

### L4
- **Where:** ch09_01.tex:170–171
- **Severity:** should-fix
- **Now:** „geht Gl.~\ref{eq-ch05-gib-wnonexp} in die Gleichheit $w_\mathrm{nvol}=\Delta G$ über, die Herleitung~\ref{der-ch09-cel-drg} umformt zu"
- **Proposed:** „geht Gl.~\ref{eq-ch05-gib-wnonexp} in die Gleichheit $w_\mathrm{nvol}=\Delta G$ über, und Herleitung~\ref{der-ch09-cel-drg} macht daraus"
- **Reason:** „die Herleitung … umformt" can be read with „die" as subject (the equality transforms the derivation); „umformt zu" also puts the particle after the verb.

### L5
- **Where:** ch09_01.tex:204–205 (Herleitung 9.1)
- **Severity:** should-fix
- **Now:** „Da ihre rechte Elektrode gegenüber der linken auf dem Potential $E$ liegt, gibt die Zelle"
- **Proposed:** „Da die rechte Elektrode der Zelle gegenüber der linken auf dem Potential $E$ liegt, gibt die Zelle"
- **Reason:** „ihre" first attaches to the electrons (or the mass) of the sentence before; the cell is named only afterward.

### L6
- **Where:** ch09_01.tex:118
- **Severity:** should-fix
- **Now:** „Ist die Reaktion so formuliert, wie das Schema sie liest, so bedeutet"
- **Proposed:** „Ist die Reaktion so formuliert, wie es das Schema vorgibt, so bedeutet"
- **Reason:** Calque of "as the diagram reads"; a diagram does not read a reaction.

### L7
- **Where:** ch09_01.tex:352–353
- **Severity:** should-fix
- **Now:** „so läuft es vorwärts, löst sein Zink auf und liefert Arbeit."
- **Proposed:** „so arbeitet es in Vorwärtsrichtung, löst sein Zink auf und liefert Arbeit."
- **Reason:** Term base G: "cell runs → die Zelle arbeitet; nicht: läuft".

### L8
- **Where:** ch09_02.tex:111–112
- **Severity:** should-fix
- **Now:** „die bereitwillig Elektronen aufnimmt" / „die sie bereitwillig abgibt"
- **Proposed:** „die leicht Elektronen aufnimmt" / „die sie leicht abgibt"
- **Reason:** „bereitwillig" is a calque of "readily" and makes the ions willing (style_guide §2); chemists say „leicht".

### L9
- **Where:** ch09_02.tex:215–216
- **Severity:** should-fix
- **Now:** „$Q$ schrumpft also auf den Quotienten der Halbreaktion allein"
- **Proposed:** „$Q$ reduziert sich also auf den Quotienten der Halbreaktion allein"
- **Reason:** „schrumpfen" says the value gets smaller; the English "shrinks to" means the expression loses terms.

### L10
- **Where:** ch09_02.tex:377
- **Severity:** should-fix
- **Now:** „die Spannung über die Membran folgt"
- **Proposed:** „die Spannung über der Membran folgt"
- **Reason:** A voltage lies „über dem Widerstand / über der Membran" (dative); the accusative reads as motion across.

### L11
- **Where:** ch09_02_solutions.tex:29 (Ü9.12)
- **Severity:** should-fix
- **Now:** „damit das Potential auf 0,1~mV folgt,"
- **Proposed:** „damit sich das Potential auf 0,1~mV genau ergibt,"
- **Reason:** „auf 0,1 mV folgen" is not German; the English means "follows to 0.1 mV precision".

### L12
- **Where:** ch09_03.tex:30–32
- **Severity:** should-fix
- **Now:** „Batterieaufdrucke geben sie in Milliamperestunden an, also als die Ladung, die ein Strom von einem Milliampere in einer Stunde transportiert."
- **Proposed:** „Batterieaufdrucke geben sie in Milliamperestunden an; eine Milliamperestunde ist die Ladung, die ein Strom von einem Milliampere in einer Stunde transportiert."
- **Reason:** As written, the capacity itself is said to be the charge of 1 mA in one hour; the English apposition defines the unit.

### L13
- **Where:** ch09_03.tex:81; ch09_03_practice.tex:86 (V9.9 b)
- **Severity:** should-fix
- **Now:** „als \SI{\val{s93-la-V12}}{\volt}-Batterie" / „Ein \SI{\val{s93-np-V}}{\volt}-Bleiakkumulator"
- **Proposed:** „als \val{s93-la-V12}-V-Batterie" / „Ein \val{s93-np-V}-V-Bleiakkumulator"
- **Reason:** The print shows „12 V-Batterie"; Duden requires hyphens throughout a compound with a number and unit symbol („12-V-Batterie").

### L14
- **Where:** ch09_03.tex:322–323 (Aus der Praxis)
- **Severity:** should-fix
- **Now:** „über Eisen und lässt das Eisen als Anode zurück."
- **Proposed:** „über Eisen, sodass das Eisen zur Anode wird."
- **Reason:** Calque of "leaves the iron as the anode"; „zurücklassen" means to leave something behind in a place.

### L15
- **Where:** ch09_03.tex:327
- **Severity:** should-fix
- **Now:** „Der Block ist mit dem Stahl verbunden und korrodiert an seiner Stelle."
- **Proposed:** „Der Block ist mit dem Stahl verbunden und korrodiert anstelle des Stahls."
- **Reason:** With „der Block" as subject, „an seiner Stelle" first reads as "at its own location".

### L16
- **Where:** ch09_03.tex:372–373; ch09_03.tex:447–450 (Beispiel 9.3)
- **Severity:** should-fix
- **Now:** „Eine Nervenzelle enthält Kaliumionen innen mit \SI{\val{s93-c-k-in}}{\milli\mole\per\litre} und außen mit \SI{\val{s93-c-k-out}}{\milli\mole\per\litre}. Ließe ihre Membran" / „Ein Neuron enthält Kaliumionen mit \SI{\val{s93-c-k-in}}{\milli\mole\per\litre} innen und \SI{\val{s93-c-k-out}}{\milli\mole\per\litre} außen sowie Natriumionen mit \SI{\val{s93-c-na-in}}{\milli\mole\per\litre} innen und \SI{\val{s93-c-na-out}}{\milli\mole\per\litre} außen."
- **Proposed:** „In einer Nervenzelle beträgt die Konzentration der Kaliumionen innen \SI{\val{s93-c-k-in}}{\milli\mole\per\litre} und außen \SI{\val{s93-c-k-out}}{\milli\mole\per\litre}. Ließe die Membran" / „In einem Neuron betragen die Konzentrationen der Kaliumionen innen \SI{\val{s93-c-k-in}}{\milli\mole\per\litre} und außen \SI{\val{s93-c-k-out}}{\milli\mole\per\litre}, die der Natriumionen innen \SI{\val{s93-c-na-in}}{\milli\mole\per\litre} und außen \SI{\val{s93-c-na-out}}{\milli\mole\per\litre}."
- **Reason:** A cell cannot „enthalten" ions outside itself; the English "holds … at" is a concentration statement. The `\val` order is unchanged.

### L17
- **Where:** ch09_03.tex:380–381
- **Severity:** should-fix
- **Now:** „Der Gleichgewichtspunkt folgt aus der freien Enthalpie, die nötig ist, um ein Mol eines Ions J mit der Ladungszahl $z_\mathrm{J}$ von außen nach innen zu bringen."
- **Proposed:** „Der Gleichgewichtspunkt folgt aus der Änderung der freien Enthalpie, wenn ein Mol eines Ions J mit der Ladungszahl $z_\mathrm{J}$ von außen nach innen gebracht wird."
- **Reason:** „die nötig ist" says the Gibbs energy change is positive; it can have either sign and is zero at the balance point that the paragraph derives.

### L18
- **Where:** ch09_03.tex:414
- **Severity:** should-fix
- **Now:** „Eine ruhende Nervenzelle liegt nahe dem Gleichgewichtspotential des Kaliums, weil ihre Membran"
- **Proposed:** „Das Membranpotential einer ruhenden Nervenzelle liegt nahe dem Gleichgewichtspotential des Kaliums, weil die Membran"
- **Reason:** The English metonymy "a cell sits near a potential" does not carry into German; a cell does not „liegen nahe" a potential.

### L19
- **Where:** ch09_03_practice.tex:45–47 (Ü9.24)
- **Severity:** should-fix
- **Now:** „Steigen die Kaliumionen außerhalb einer Zelle von \SI{\val{s93-c-k-out}}{\milli\mole\per\litre} auf \SI{\val{s93-e6-out}}{\milli\mole\per\litre}, während die Konzentration innen bei \SI{\val{s93-c-k-in}}{\milli\mole\per\litre} bleibt,"
- **Proposed:** „Steigt die Konzentration der Kaliumionen außerhalb einer Zelle von \SI{\val{s93-c-k-out}}{\milli\mole\per\litre} auf \SI{\val{s93-e6-out}}{\milli\mole\per\litre}, während sie innen bei \SI{\val{s93-c-k-in}}{\milli\mole\per\litre} bleibt,"
- **Reason:** Ions do not rise in mmol/L; the second clause already speaks of the concentration.

### L20
- **Where:** ch09_03_solutions.tex:73 (V9.7 b)
- **Severity:** should-fix
- **Now:** „Ionen durch. Ihr Volumen beträgt"
- **Proposed:** „Ionen durch. Das Volumen der Zelle beträgt"
- **Reason:** „Ihr" attaches to the ions just named, not to the cell.

### L21
- **Where:** ch09_03.tex:298–299 (long description, Abbildung 9.4)
- **Severity:** should-fix
- **Now:** „die wie Perlen an einer Schnur einer gekrümmten Korngrenze folgen"
- **Proposed:** „die einer gekrümmten Korngrenze wie Perlen an einer Schnur folgen"
- **Reason:** „einer Schnur einer gekrümmten Korngrenze" is first parsed as a genitive ("the string of a grain boundary"); a screen-reader listener cannot reread.

### L22
- **Where:** ch09_03_practice.tex:51 (V9.7); ch09_03_solutions.tex:63–64
- **Severity:** should-fix
- **Now:** „mit einer flächenbezogenen Kapazität von" / „das Produkt aus flächenbezogener Kapazität und Spannung"
- **Proposed:** „mit einer spezifischen Membrankapazität von" / „das Produkt aus spezifischer Membrankapazität und Spannung"
- **Reason:** „spezifische Membrankapazität (≈ 1 µF/cm²)" is the physiology term (DocCheck Flexikon „Membrankapazität"); „Membran-" also keeps it apart from the battery capacity (translator's note 10).

## Suggestions

### L23
- **Where:** ch09_01.tex:20–21
- **Severity:** suggestion
- **Now:** „Später lieferte sie den Strom für die Signale, die bei den Versuchen gesendet wurden, ein Kabel durch den Atlantik zu legen."
- **Proposed:** „Später lieferte sie den Strom für die Signale, die während der Versuche gesendet wurden, ein Kabel durch den Atlantik zu verlegen."
- **Reason:** The infinitive has to reach back over the relative clause; „während" and „verlegen" (cables are „verlegt") ease it.

### L24
- **Where:** ch09_01.tex:112; ch09_02.tex:26
- **Severity:** suggestion
- **Now:** „Nach Konvention wird die Zellreaktion" / „Nach Konvention ist ihr Potential"
- **Proposed:** „Vereinbarungsgemäß wird die Zellreaktion" / „Vereinbarungsgemäß ist ihr Potential"
- **Reason:** „Nach Konvention" is a calque of "by convention".

### L25
- **Where:** ch09_01.tex:105
- **Severity:** suggestion
- **Now:** „In Worten liest es sich als „Zinkmetall"
- **Proposed:** „In Worten heißt es: „Zinkmetall"
- **Reason:** „sich lesen als" is English "reads as".

### L26
- **Where:** ch09_01.tex:165–166
- **Severity:** suggestion
- **Now:** „Eine geringe Verringerung der äußeren Spannung lässt die Reaktion langsam vorwärts laufen, eine geringe Erhöhung treibt sie langsam rückwärts."
- **Proposed:** „Senken wir die äußere Spannung geringfügig, so läuft die Reaktion langsam vorwärts; erhöhen wir sie geringfügig, so läuft sie langsam rückwärts."
- **Reason:** „geringe Verringerung" is a jingle and a noun chain; verbs read better (stil_de §3).

### L27
- **Where:** ch09_01.tex:230
- **Severity:** suggestion
- **Now:** „wie viele Mol Formelumsatz wir zu zählen beschließen"
- **Proposed:** „wie viele Mol Formelumsatz wir zugrunde legen"
- **Reason:** „zu zählen beschließen" is a literal "choose to count".

### L28
- **Where:** ch09_01.tex:343–344
- **Severity:** suggestion
- **Now:** „Die Quelle verrichtet an der Zelle pro Mol Formelumsatz die Arbeit $zF$, multipliziert mit ihrer Spannung,"
- **Proposed:** „Die Quelle verrichtet an der Zelle pro Mol Formelumsatz eine Arbeit, die gleich dem Produkt aus $zF$ und ihrer Spannung ist,"
- **Reason:** „die Arbeit $zF$" first states a work with the unit of charge.

### L29
- **Where:** ch09_01_practice.tex:27–28 (Ü9.4)
- **Severity:** suggestion
- **Now:** „Eine Raffinationszelle im Labor führe einen Strom von \SI{\val{s91-e3-I}}{\ampere} während \SI{\val{s91-e3-h}}{\hour} bei einer Zellspannung von"
- **Proposed:** „Durch eine Raffinationszelle im Labor fließe ein Strom von \SI{\val{s91-e3-I}}{\ampere}, und zwar \SI{\val{s91-e3-h}}{\hour} lang, bei einer Zellspannung von"
- **Reason:** „während 3 h" sounds Swiss/Austrian; „einen Strom führen" is wiring jargon.

### L30
- **Where:** ch09_01_practice.tex:63 (V9.1)
- **Severity:** suggestion
- **Now:** „und erklären Sie, wohin der Unterschied geht."
- **Proposed:** „und erklären Sie, wo der Unterschied bleibt."
- **Reason:** „wo … bleibt" is the German idiom for "where does it go".

### L31
- **Where:** ch09_01_solutions.tex:16
- **Severity:** suggestion
- **Now:** „Anionen wandern durch die Brücke zum Zinkraum, in dem Zinkionen hinzukommen, und Kationen zum Chlorraum,"
- **Proposed:** „Anionen wandern durch die Brücke zur Zinkhalbzelle, in der Zinkionen hinzukommen, und Kationen zur Chlorhalbzelle,"
- **Reason:** „Zinkraum/Chlorraum" are coinages; „Halbzelle" is the usual word (and the Daniell alt text already uses it).

### L32
- **Where:** ch09_01_solutions.tex:70 (Ü9.7)
- **Severity:** suggestion
- **Now:** „${}=\num{\val{s91-e6-ratio}}$-mal $RT/F$;"
- **Proposed:** „${}=\num{\val{s91-e6-ratio}}$, also das \num{\val{s91-e6-ratio}}-Fache von $RT/F$;"
- **Reason:** „42,8-mal RT/F" mixes the adverb „-mal" with a quantity; German says „das 42,8-Fache von".

### L33
- **Where:** ch09_02.tex:87
- **Severity:** suggestion
- **Now:** „Nehmen wir das Paar A rechts und das Paar B links, beide für dieselbe Zahl $z$ von Elektronen formuliert."
- **Proposed:** „Das Redoxpaar A stehe rechts, das Redoxpaar B links, beide für dieselbe Zahl $z$ von Elektronen formuliert."
- **Reason:** A free-standing „Nehmen wir …" sentence reads like an unfinished question.

### L34
- **Where:** ch09_02.tex:248
- **Severity:** suggestion
- **Now:** „Gesättigte Kaliumchloridlösung enthält \SI{\val{s92-ref-b}}{\mole\per\kilo\gram} mit"
- **Proposed:** „Gesättigte Kaliumchloridlösung hat eine Molalität von \SI{\val{s92-ref-b}}{\mole\per\kilo\gram} mit"
- **Reason:** A solution does not „enthalten" a molality.

### L35
- **Where:** ch09_02.tex:370–371
- **Severity:** suggestion
- **Now:** „löst den pH-Wert auf \val{s92-res-pH} auf."
- **Proposed:** „erfasst den pH-Wert auf \val{s92-res-pH} genau."
- **Reason:** „den pH-Wert auflösen" is first read as "dissolve".

### L36
- **Where:** ch09_02.tex:78 and 517–518
- **Severity:** suggestion
- **Now:** „aus thermischen Daten" / „mit den thermischen Tabellen"
- **Proposed:** „aus thermochemischen Daten" / „mit den thermochemischen Tabellen"
- **Reason:** German says „thermochemische Daten" for formation enthalpies and entropies; „thermisch" suggests heat transport.

### L37
- **Where:** ch09_02.tex:492–493 (Abbildung 9.2, caption)
- **Severity:** suggestion
- **Now:** „liegt jeder Wert \SI{\val{s92-hc-shift}}{\milli\volt} tiefer, zu wenig, um es zu sehen."
- **Proposed:** „liegt jeder Wert \SI{\val{s92-hc-shift}}{\milli\volt} tiefer, zu wenig, um im Diagramm sichtbar zu sein."
- **Reason:** „es" has no antecedent.

### L38
- **Where:** ch09_03.tex:64
- **Severity:** suggestion
- **Now:** „Beide Platten enden als Blei(II)-sulfat,"
- **Proposed:** „An beiden Platten entsteht Blei(II)-sulfat,"
- **Reason:** „enden als" is a literal "end as".

### L39
- **Where:** ch09_03.tex:126–127
- **Severity:** suggestion
- **Now:** „also einen Faktor \val{s93-spec-ratio} weniger."
- **Proposed:** „also um den Faktor \val{s93-spec-ratio} weniger."
- **Reason:** The measure needs „um den Faktor".

### L40
- **Where:** ch09_03.tex:337–339
- **Severity:** suggestion
- **Now:** „An Magnesium braucht es mindestens \SI{\val{s93-pr-mg}}{\kilo\gram} oder an Aluminium \SI{\val{s93-pr-al}}{\kilo\gram}, dessen"
- **Proposed:** „An Magnesium sind mindestens \SI{\val{s93-pr-mg}}{\kilo\gram} nötig, an Aluminium \SI{\val{s93-pr-al}}{\kilo\gram}; dessen"
- **Reason:** „es braucht" is southern regional usage.

### L41
- **Where:** ch09_03.tex:409
- **Severity:** suggestion
- **Now:** „ein negatives Inneres ist es, was ein solches Kation festhält."
- **Proposed:** „ein negatives Zellinneres hält ein solches Kation fest."
- **Reason:** The cleft sentence copies English "is what"; German does not need it.

### L42
- **Where:** ch09_03.tex:427–428
- **Severity:** suggestion
- **Now:** „und das Potential schwingt zum Gleichgewichtspotential des Natriums hin."
- **Proposed:** „und das Potential verschiebt sich rasch zum Gleichgewichtspotential des Natriums hin."
- **Reason:** „schwingen" suggests an oscillation.

### L43
- **Where:** ch09_03_practice.tex:89 (V9.9)
- **Severity:** suggestion
- **Now:** „Nennen Sie zwei Gründe für die Lücke."
- **Proposed:** „Nennen Sie zwei Gründe für den Unterschied."
- **Reason:** „Lücke" is a literal "gap".

### L44
- **Where:** titles (`checks/ch09/titles.md`; ch09_02.tex:307, ch09_01.tex:367)
- **Severity:** suggestion
- **Now:** „Die Instabilität von Kupfer(I) in Wasser" / „Aluminiumgewinnung"
- **Proposed:** „Disproportionierung von Kupfer(I)" / „Schmelzflusselektrolyse von Aluminium" (the second optional)
- **Reason:** §5a: a standard term may be the title, and these name what the example and box actually do. All other titles are good short German noun phrases and none matches the German Atkins or Wedler headings that I know of.

## Translator's notes (notes.md, 10 items)

1. Indices links/rechts: accept; extends §4a y_links/y_rechts consistently. Add E°_rechts/E°_links and a_links/a_rechts to the §4a table (for OS, item 2 below).
2. mem explained at 9.3: accept (first use in the book).
3. English glosses: accept. The SHE parenthesis is long but justified by the candidate list.
4. "voltaic cell" → „auch galvanisches Element genannt": accept.
5. Zellspannung/Standardzellspannung vs. Standardpotential: accept; applied consistently.
6. „pH-Sonde": not accepted as it stands; see OS item 1.
7. Example titles as noun phrases: accept; better title for 9.2 in L44.
8. „im Bild weiß und auf Englisch beschriftet": accept in substance (it helps a screen-reader user), but it adds to the English; for OS (item 3).
9. „leere" Zelle: accept.
10. „flächenbezogene Kapazität": proposal „spezifische Membrankapazität" (L22).

## New terms (terms_new.md, 37 rows)

Accept 35 as written (Halbreaktion, Elektronenleiter, Elektrodenraum, Diffusionspotential, Zellreaktion, Ladungszahl,
Gas-/Chlorelektrode, Silber-Silberchlorid-Elektrode, Redoxelektrode, gesättigte Kalomelelektrode,
Standardreduktionspotential, Stromausbeute, Faradaysches Gesetz der Elektrolyse, Leerlaufspannung, Sekundärzelle,
Nennspannung/Nennkapazität, Entladeschlussspannung, Knopfzelle, Alkali-Mangan-Zelle der Größe AA,
Zink-Mangandioxid-Zelle, Elektrolyseur, Stapel, Gasdiffusionsschicht, verzinkter Stahl, Weißblech, nichtrostender
Stahl, Korngrenze, ausgelagert, Loch, Warmwasserspeicher, Primäraluminium, Kryolith, Umkehrpotential, Erregungsschwelle
(attested beside „Schwellenpotential", DocCheck/Kenhub), Natrium-Kalium-Pumpe, Hyperkaliämie, Blutgasanalysator,
nationale Metrologieinstitute, transformierte freie Standardbildungsenthalpie; Kapitel 8 writes „transformierte freie
Bildungsenthalpie" for the same English, close enough). Two proposals: pH probe (OS item 1); specific capacitance →
„spezifische Membrankapazität" (L22).

## Free sources consulted (5 searches)

- „spezifische Membrankapazität": DocCheck Flexikon, article „Membrankapazität" („liegt … immer bei etwa 1 μF/cm²").
  Supports L22.
- pH probe: chemie.de Lexikon „Einstabmesskette" and „pH-Elektrode", Uni Ulm „pH-Messung", Mettler-Toledo
  pH-Fibel: the combined glass and Ag/AgCl reference probe is the „Einstabmesskette", commonly called „pH-Elektrode";
  „pH-Sonde" did not appear (absence is weak evidence).
- Firing threshold: Kenhub, DocCheck, Spektrum Lexikon use „Schwellenwert/Schwellenpotential", Kenhub also
  „Erregungsschwelle". Translator's term fine.
- „hebt sich heraus": Austrian school books (öbv, Mathematrix AT) use „herausheben" for factoring out before
  cancelling; no source uses it for cancelling. Supports L2.
- „Schmelzflusselektrolyse" (Aluminium, Kryolith): lernhelfer.de Schülerlexikon, chemie.de „Hall-Héroult-Prozess".
  Supports the optional title in L44.

## Counts

| Severity | Count |
| --- | --- |
| error | 1 |
| should-fix | 21 |
| suggestion | 22 |
| **total** | **44** |

## Verdict

The physics of the chapter is carried over correctly: every sign, inequality, limit and direction of change in the
cell conventions, the Nernst equation, the temperature coefficient and the membrane potentials means what the English
means, the numbering and `\val` keys match exactly, and the word-order trap of the pilot does not recur. The one error is a
doubled "per mole" in the corrosion paragraph (L1); the should-fix items are a locked term-base form ignored throughout
(„Sauerstoffpaar" for Sauerstoff-Redoxpaar, L3), the Austrian „sich herausheben" for cancelling (L2), several pronouns and
metonymies that attach to the wrong noun in German (L5, L16, L18, L20), and a handful of calques. With the error and the
should-fix items applied, the chapter reads as German written by an electrochemist.

## For OS (unsure)

1. **pH probe.** The translator writes „pH-Sonde" (notes.md 6). German labs say „pH-Elektrode" or, for the combined probe,
   „Einstabmesskette" (chemie.de). Proposal: „pH-Einstabmesskette" once at 9.2:379 („Eine pH-Einstabmesskette vereint die
   Glaselektrode …"), „pH-Elektrode" elsewhere (9.2:7, 379, 410, 415), and in 9.1:151 „die Elektrode im Inneren der
   meisten pH-Messketten". Or keep „pH-Sonde" if OS finds it natural.
2. **§4a additions:** E°_rechts/E°_links (Gl. 9.3) and a_links/a_rechts (Gl. 9.9) are not in the table; the translator
   extended the y_links/y_rechts row. Confirm and add.
3. **Added words in a long description** (notes.md 8): „im Bild weiß und auf Englisch beschriftet" adds "auf Englisch"
   to the English. Helpful for screen readers; it goes beyond "nothing added".
4. **Scope of „nicht: Paar"** (L3): I read the term-base row as forbidding the compounds („Sauerstoffpaar"), not a bare
   „Paar" used as an anaphor right after „Redoxpaar". If OS means every „Paar", nine more places change (9.2:28, 87,
   110–115, 277).
5. **Small integer from `\val`:** Ü9.19 prints „eine Batterie aus 3 solchen Zellen" (`\val{s93-e7-n}`); stil_de §1 wants
   „drei" in running text, which needs a word-value entry in `strings_de.py`. The English also prints the digit.

## English-source issues

- ch09_01_solutions.tex:52 (P9.5): "Two electrons pass per mole of reaction" should be "two moles of electrons"; the German
  already says „zwei Mol Elektronen" (silent correction, correct).
