# Language and science flags: German Chapter 7 (Mixtures and solutions)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file `translations/de/agents/checker_lang_de.md` v1.

Read in full: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de_book.md`,
`translations/de/agents/translator_de.md` (with the provisional v1.1 rules), `translations/de/checks/os_items_full.md`,
`translations/de/checks/lang_flags.md` (pilot), CLAUDE.md rules 1–4. Compared paragraph by paragraph: `book/src/ch07_opener.tex`,
`ch07_01.tex` … `ch07_05.tex` with `_practice` and `_solutions`, against the same names in `translations/de/src/`. Print text
from `translations/de/de_ch07.pdf` (build of 2026-11-22 15:20, read with `pdftotext`). Translator's notes:
`checks/ch07/notes.md`, `terms_new.md`, `titles.md`, `english_issues.md`. Figure strings are out of scope (no
`strings/ch07_*.py` exists yet; the PDF still shows English figure labels, for example "ΔmixG/nRT and its two terms").

Line numbers are those of the German files in `translations/de/src/`. Severity: **error** (wrong, reads as wrong math or
physics, or English in print), **should-fix** (a native editor would change it), **suggestion** (editor's choice).

## Mechanical results

- Script count per file (opener, 5 sections, 5 practice, 5 solutions) of `\label`, `\ref`/`\eqref`, `\val` keys,
  `\begin{…}`, `\term`, `\item` and of every other macro name: identical multisets in all 16 files. `\val` order differs
  only where German word order moves a key by one or two places (for example `s71-T-C` before `s71-lead-V`,
  `s72-do-10` after the temperatures); all correct.
- Same equations, figures, tables, examples, derivations, practice items and challenges, in the English order.
- No "du"; "Sie" only in practice items, challenges and "Jetzt Sie"; quotation marks „…“; dashes with spaces; decimal
  comma in text and math; lists of decimals with semicolons (rule v1.1) in Ü/V items and solutions; `Gl.`, `Abbildung`
  written out as stil_de.md §2 asks; box names per §5 („Häufiger Irrtum“, „Aus der Praxis“, „Jetzt Sie“, „Mathe-Hinweis“).
- Term base: every Chapter 7 row and every core row used as locked (Stoffmengenanteil, freie Mischungsenthalpie,
  Dampfdruckdiagramm, Siedediagramm, Konode, Hebelgesetz, theoretischer Boden (Trennstufe), Rektifikation once, Ionenwolke,
  Gibbssche Phasenregel, Liquiduslinie, Eutektikum, ideale Zählung, Wasserstoffbrücke, „man meint leicht“, „über alle
  Grenzen“, „unbegrenzt“ per OS item 18). No forbidden form found (Molenbruch is not repeated; it was named once in 1.1).
  English named once per §3b: *van 't Hoff factor*, *tie line*, *theoretical plate*, *ionic atmosphere*; K_b and K_f
  subscripts explained once (§4a). No German-in-English cases in Chapter 7 (§3b).
- **Not in order:** the word values `s74-dist-n-word`, `s74-p1-Nhand-word`, `s74-p1-n-word` print in English (L1).
- Word-order trap: a script over the source plus a search of the PDF text found ten collisions (L1–L10 below, all errors).

## Errors

### L1
- **Where:** ch07_04.tex:68 (caption, Abbildung 7.7) and 198; ch07_04_solutions.tex:84 and 87 (V7.9)
- **Severity:** error
- **Now:** print reads „mit four Stufen einer Destillation“, „und four Stufen heben …“, „also sind eight theoretische Böden nötig“, „ergibt ebenfalls eight Böden“
- **Proposed:** no change in the .tex; add the German word values to the chapter's string module (`strings/ch07_04.py`, word values): `"s74-dist-n-word": "vier"`, `"s74-p1-Nhand-word": "acht"`, `"s74-p1-n-word": "acht"`
- **Reason:** stil_de.md §1: word values need a German entry; English words now stand in the printed German text.

### L2
- **Where:** ch07_01.tex:234–235
- **Severity:** error
- **Now:** „Für eine Probe mit festen Stoffmengen ergab sich in Abschnitt~\ref{sec-ch05-maxwell}
$\mathrm{d}G=V\,\mathrm{d}p-S\,\mathrm{d}T$ (Gl.~\ref{eq-ch05-max-dg}).“
- **Proposed:** „Für eine Probe mit festen Stoffmengen ergab sich in Abschnitt~\ref{sec-ch05-maxwell} die Beziehung
$\mathrm{d}G=V\,\mathrm{d}p-S\,\mathrm{d}T$ (Gl.~\ref{eq-ch05-max-dg}).“
- **Reason:** print reads „Abschnitt 5.2 dG = V dp − S dT“: section number and formula meet.

### L3
- **Where:** ch07_02.tex:167–169 (Aus der Praxis, CO₂ capture)
- **Severity:** error
- **Now:** „Stoffmengenanteil von \val{s72-ip-yair}, beträgt die Mindestarbeit bei \SI{\val{s72-T-r}}{\kelvin}
\SI{\val{s72-ip-w-air}}{\kilo\joule\per\mole} oder“
- **Proposed:** „Stoffmengenanteil von \val{s72-ip-yair}, beträgt die Mindestarbeit bei \SI{\val{s72-T-r}}{\kelvin} den Wert
\SI{\val{s72-ip-w-air}}{\kilo\joule\per\mole} oder“
- **Reason:** print reads „bei 298 K 19,2 kJ mol−1“: two numbers side by side.

### L4
- **Where:** ch07_02.tex:348–349
- **Severity:** error
- **Now:** „Setzen wir es dem des Dampfs gleich und schreiben in Gl.~\ref{eq-ch07-idl-mugas} $p_\mathrm{B}=K_\mathrm{H}x_\mathrm{B}$,“
- **Proposed:** „Setzen wir es dem des Dampfs gleich und setzen in Gl.~\ref{eq-ch07-idl-mugas} den Ausdruck $p_\mathrm{B}=K_\mathrm{H}x_\mathrm{B}$ ein,“
- **Reason:** print reads „in Gl. 7.7 pB = KH xB“, which looks like 7.7 multiplied by p_B.

### L5
- **Where:** ch07_02.tex:398–401
- **Severity:** error
- **Now:** „Wasser im Gleichgewicht mit Luft von \val{s72-atm}~atm enthält
bei \SI{\val{s72-p3-t10}}{\degreeCelsius} (\SI{\val{s72-p3-T10}}{\kelvin})
\SI{\val{s72-do-10}}{\milli\gram\per\litre} Sauerstoff, bei“
- **Proposed:** „Wasser im Gleichgewicht mit Luft von \val{s72-atm}~atm enthält
\SI{\val{s72-do-10}}{\milli\gram\per\litre} Sauerstoff bei \SI{\val{s72-p3-t10}}{\degreeCelsius} (\SI{\val{s72-p3-T10}}{\kelvin}), bei“
- **Reason:** print reads „(283,2 K) 11,3 mg L−1“: two values meet; the English order is also correct German here.

### L6
- **Where:** ch07_02_practice.tex:54–56 (V7.3)
- **Severity:** error
- **Now:** „Druck lautet die Gibbs-Duhem-Gleichung aus Abschnitt~\ref{sec-ch07-partial}
$x_\mathrm{A}\,\mathrm{d}\mu_\mathrm{A}+x_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B}=0$.“
- **Proposed:** „Druck lautet die Gibbs-Duhem-Gleichung
$x_\mathrm{A}\,\mathrm{d}\mu_\mathrm{A}+x_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B}=0$ (Abschnitt~\ref{sec-ch07-partial}).“
- **Reason:** print reads „Abschnitt 7.1 xA dμA + …“: section number and formula meet.

### L7
- **Where:** ch07_02_solutions.tex:41–43 (Ü7.9 c)
- **Severity:** error
- **Now:** „beträgt die Summe in Gl.~\ref{eq-ch07-idl-gmix}
$\val{s72-e3-x}\times(\val{s72-e3-lnb})+“
- **Proposed:** „beträgt die Summe in Gl.~\ref{eq-ch07-idl-gmix} also
$\val{s72-e3-x}\times(\val{s72-e3-lnb})+“
- **Reason:** print reads „in Gl. 7.8 0,400×(−0,9163)“: an equation number runs into a product.

### L8
- **Where:** ch07_05.tex:246–249 (Kurzbeispiel, ionic strength)
- **Severity:** error
- **Now:** „Nach Gl.~\ref{eq-ch07-act-ionic} trägt das NaCl
\SI{\val{s75-qe-Ina}}{\mole\per\kilo\gram} zur Ionenstärke bei, und das $\mathrm{MgSO_4}$ trägt
$\tfrac12(“
- **Proposed:** „Nach Gl.~\ref{eq-ch07-act-ionic} trägt das NaCl den Wert
\SI{\val{s75-qe-Ina}}{\mole\per\kilo\gram} zur Ionenstärke bei, und das $\mathrm{MgSO_4}$ trägt den Wert
$\tfrac12(“
- **Reason:** print reads „das NaCl 0,150 mol kg−1“ and „das MgSO4 ½(0,0100 × 2² …)“: formula meets number twice.

### L9
- **Where:** ch07_05.tex:399–400 (Häufiger Irrtum)
- **Severity:** error
- **Now:** „beträgt das gemessene $\gamma_\pm$ von NaCl
\val{s75-na-g2}, etwa ein Zehntel unter 1, und das von $\mathrm{CaCl_2}$ \val{s75-ca-g2}.“
- **Proposed:** „liegt das gemessene $\gamma_\pm$ von NaCl bei
\val{s75-na-g2}, etwa ein Zehntel unter 1, und das von $\mathrm{CaCl_2}$ bei \val{s75-ca-g2}.“
- **Reason:** print reads „von NaCl 0,903“ and „von CaCl2 0,729“: formula meets number.

### L10
- **Where:** ch07_05_solutions.tex:81 (Ü7.34)
- **Severity:** error
- **Now:** „Der Term ist für $\mathrm{CaCl_2}$ \val{s75-e6-ratio}-mal so groß,“
- **Proposed:** „Für $\mathrm{CaCl_2}$ ist der Term \val{s75-e6-ratio}-mal so groß,“
- **Reason:** print reads „für CaCl2 4,6-mal“: formula meets number.

## Should-fix

### L11
- **Where:** ch07_01.tex:100–101
- **Severity:** should-fix
- **Now:** „Bei sorgfältiger Arbeit passt man die Dichten vieler Mischungen mit einer einzigen glatten Funktion der
Zusammensetzung an.“
- **Proposed:** „Bei sorgfältiger Arbeit passt man an die Dichten vieler Mischungen eine einzige glatte Funktion der
Zusammensetzung an.“
- **Reason:** One adapts a function to the data („an die Daten anpassen“), not the data to a function.

### L12
- **Where:** ch07_01.tex:88–91
- **Severity:** should-fix
- **Now:** „Ein nützlicher Bezug ist eine
Mischung, deren … Ethanol und Wasser weichen von diesem Bezug ab,“
- **Proposed:** „Ein nützlicher Vergleichsfall ist eine
Mischung, deren … Ethanol und Wasser weichen von diesem Vergleichsfall ab,“
- **Reason:** „Bezug“ alone for "reference" is a calque; as a noun phrase it reads as "relation" or "subscription".

### L13
- **Where:** ch07_01.tex:275–276
- **Severity:** should-fix
- **Now:** „aus einem Bereich
hohen chemischen Potentials in einen Bereich niedrigen über.“
- **Proposed:** „aus einem Bereich
hohen in einen Bereich niedrigen chemischen Potentials über.“
- **Reason:** „in einen Bereich niedrigen“ leaves the adjective without its noun.

### L14
- **Where:** ch07_01.tex:344–345
- **Severity:** should-fix
- **Now:** „Beide Kurven stammen aus einer einzigen angepassten Dichtefunktion, sie gehorchen ihr also
exakt.“
- **Proposed:** „Beide Kurven stammen aus einer einzigen angepassten Dichtefunktion, sie erfüllen die Gleichung also
exakt.“
- **Reason:** „ihr“ attaches to the nearest feminine noun, „Dichtefunktion“, not to the Gibbs–Duhem equation.

### L15
- **Where:** ch07_02.tex:141–143; ch07_02_practice.tex:69–70 (V7.4 c); ch07_02_solutions.tex:124–125
- **Severity:** should-fix
- **Now:** „…\SI{\val{s72-trace-mu}}{\kilo\joule\per\mole}$,
gegenüber $-\SI{\val{s72-half-mu}}{\kilo\joule\per\mole}$ bei einem Stoffmengenanteil von einhalb.“ (and „bei einem Stoffmengenanteil von einhalb“ in V7.4 and its solution)
- **Proposed:** „…\SI{\val{s72-trace-mu}}{\kilo\joule\per\mole}$,
verglichen mit $-\SI{\val{s72-half-mu}}{\kilo\joule\per\mole}$ bei einem Stoffmengenanteil von 0,5.“ (and „bei einem Stoffmengenanteil von 0,5“ in V7.4 and its solution)
- **Reason:** two „gegenüber“ in one sentence with two meanings (relative to, compared with); „von einhalb“ is not German usage.

### L16
- **Where:** ch07_02.tex:154
- **Severity:** should-fix
- **Now:** „Rückwärts gelesen, setzen dieselben Zahlen einen Preis für das Trennen.“
- **Proposed:** „Rückwärts gelesen, beziffern dieselben Zahlen den Preis des Trennens.“
- **Reason:** "set a price on" calqued; „einen Preis setzen für“ is not idiomatic.

### L17
- **Where:** ch07_02.tex:176
- **Severity:** should-fix
- **Now:** „das \val{s72-ip-ratio-lo}- bis \val{s72-ip-ratio-hi}fache der Mindestarbeit“
- **Proposed:** „das \val{s72-ip-ratio-lo}- bis \val{s72-ip-ratio-hi}-Fache der Mindestarbeit“
- **Reason:** print „3,7- bis 3,9fache“; stil_de.md §3a: digit values join with a hyphen; as a noun, „-Fache“ (Duden).

### L18
- **Where:** ch07_02.tex:285–286 (Mathe-Hinweis, Stirling)
- **Severity:** should-fix
- **Now:** „die beiden liegen \val{s72-st-pct}\,\% auseinander, und ihr relativer Fehler schrumpft weiter, wenn $N$ wächst.“
- **Proposed:** „die beiden liegen \val{s72-st-pct}\,\% auseinander, und der relative Fehler der Näherung schrumpft weiter, wenn $N$ wächst.“
- **Reason:** „ihr“ attaches to „die beiden“ (both values), but the error belongs to the approximation.

### L19
- **Where:** ch07_02.tex:356–358
- **Severity:** should-fix
- **Now:** „Der gelöste Stoff in einer ideal verdünnten Lösung hängt also ebenso
logarithmisch von seinem Stoffmengenanteil ab wie eine Komponente einer idealen Lösung, mit einer
anderen Konstante.“
- **Proposed:** „Das chemische Potential des gelösten Stoffs in einer ideal verdünnten Lösung hängt also ebenso
logarithmisch von seinem Stoffmengenanteil ab wie das einer Komponente einer idealen Lösung, nur mit einer
anderen Konstante.“
- **Reason:** As written, the solute itself "depends logarithmically" on its mole fraction.

### L20
- **Where:** ch07_02.tex:511–513
- **Severity:** should-fix
- **Now:** „Eine hinreichend große positive
Abweichung verschafft Ethanol und Wasser eine Mischung, die bei tieferer Temperatur siedet als jede
der beiden reinen Flüssigkeiten,“
- **Proposed:** „Bei Ethanol und Wasser führt eine hinreichend große positive
Abweichung zu einer Mischung, die bei tieferer Temperatur siedet als jede
der beiden reinen Flüssigkeiten,“
- **Reason:** „verschafft … eine Mischung“ is a calque of "gives … a mixture"; nobody is provided with anything.

### L21
- **Where:** ch07_02_solutions.tex:23–24 (Ü7.8 b)
- **Severity:** should-fix
- **Now:** „während der
Stoffmengenanteil selbst \val{s72-e2-ratio-y}-mal kleiner ist.“
- **Proposed:** „während der
Stoffmengenanteil selbst um den Faktor \val{s72-e2-ratio-y} kleiner ist.“
- **Reason:** Term base G ("times larger": not „mal größer“); „-mal kleiner“ is the same calque.

### L22
- **Where:** ch07_03.tex:40–41
- **Severity:** should-fix
- **Now:** „die mit einer Steigung gleich ihrer negativen molaren Entropie fällt,“
- **Proposed:** „die mit einer Steigung fällt, die gleich minus ihrer molaren Entropie ist,“
- **Reason:** „ihre negative molare Entropie“ reads as an entropy that is negative.

### L23
- **Where:** ch07_03.tex:45–46, 107–108, 144
- **Severity:** should-fix
- **Now:** „Die Lösung siedet
daher oberhalb und gefriert unterhalb des reinen Lösungsmittels,“ / „und die Lösung siedet oberhalb des
reinen Lösungsmittels.“ / „und die Lösung gefriert unterhalb des reinen Lösungsmittels.“
- **Proposed:** „Die Lösung siedet
daher bei höherer und gefriert bei tieferer Temperatur als das reine Lösungsmittel,“ / „und die Lösung siedet bei höherer Temperatur als das
reine Lösungsmittel.“ / „und die Lösung gefriert bei tieferer Temperatur als das reine Lösungsmittel.“
- **Reason:** „oberhalb des Lösungsmittels“ is spatial in German (above the solvent); the English shorthand does not carry over.

### L24
- **Where:** ch07_03.tex:271–272, 287–288; ch07_03_solutions.tex:60–61
- **Severity:** should-fix
- **Now:** „verhalten sich nicht als völlig unabhängige
Teilchen“ (three times; line breaks differ)
- **Proposed:** „verhalten sich nicht wie völlig unabhängige
Teilchen“ (each time)
- **Reason:** „sich verhalten wie“ is the German construction; „sich als … verhalten“ is not.

### L25
- **Where:** ch07_03.tex:342–343
- **Severity:** should-fix
- **Now:** „Setzen wir das ein und kürzen $\mu_\mathrm{A}^*(p)$ weg,
so erhalten wir“
- **Proposed:** „Setzen wir das ein, so fällt $\mu_\mathrm{A}^*(p)$ heraus, und wir erhalten“
- **Reason:** „kürzen“ is for factors in fractions; a summand that cancels „fällt heraus“ (term base G).

### L26
- **Where:** ch07_03.tex:440
- **Severity:** should-fix
- **Now:** „Die Umkehrosmose trennt Süßwasser aus Meerwasser ab, ohne es zu sieden,“
- **Proposed:** „Die Umkehrosmose trennt Süßwasser aus Meerwasser ab, ohne es zum Sieden zu bringen,“
- **Reason:** „sieden“ is intransitive.

### L27
- **Where:** ch07_04.tex:232 (caption, Abbildung 7.8)
- **Severity:** should-fix
- **Now:** „eine Destillation kommt deshalb nicht über ihn
  hinaus.“
- **Proposed:** „eine Destillation kommt deshalb nicht darüber
  hinaus.“
- **Reason:** „das Azeotrop“ is neuter (term base); „ihn“ is wrong gender.

### L28
- **Where:** ch07_04.tex:349–350
- **Severity:** should-fix
- **Now:** „weil Wasserstoffbrücken zwischen ungleichen
Molekülen ihr Mischen Wärme freisetzen lassen, während sie die Entropie senken.“
- **Proposed:** „weil sich zwischen ungleichen
Molekülen Wasserstoffbrücken bilden, sodass beim Mischen Wärme frei wird und die Entropie sinkt.“
- **Reason:** „ihr Mischen Wärme freisetzen lassen“ is a stiff chain, and "formed between unlike molecules" is lost.

### L29
- **Where:** ch07_05.tex:108 (Aus der Praxis); ch07_05_solutions.tex:67 (Ü7.33 b)
- **Severity:** should-fix
- **Now:** „Frisches Fleisch,
mit \val{s75-ip-meat}, bietet ihnen allen Nahrung,“ / „die ideale Konfitüre böte also beiden Nahrung.“
- **Proposed:** „Frisches Fleisch,
mit \val{s75-ip-meat}, lässt sie alle wachsen,“ / „in der idealen Konfitüre könnten also beide wachsen.“
- **Reason:** Meaning: the English "supports" refers to growth set by water activity, not to food supply.

### L30
- **Where:** ch07_05.tex:174–177
- **Severity:** should-fix
- **Now:** „Diese Wahl legt die Wechselwirkungen
zwischen gelöstem Stoff und Lösungsmittel in $\mu_\mathrm{B}^\circ$, das die verdünnte Lösung
festlegt, und überlässt“
- **Proposed:** „Diese Wahl ordnet die Wechselwirkungen
zwischen gelöstem Stoff und Lösungsmittel dem Wert $\mu_\mathrm{B}^\circ$ zu, den die verdünnte Lösung
festlegt, und überlässt“
- **Reason:** „etwas in etwas legen“ is a calque of "places in"; it also repeats „legt … festlegt“.

### L31
- **Where:** ch07_05.tex:401–404 (Häufiger Irrtum)
- **Severity:** should-fix
- **Now:** „fällt
ungefähr mit der inversen sechsten Potenz ihres Abstands ab,“ / „Die Coulomb-Energie zweier Ionen fällt nur mit dem Kehrwert ihres Abstands ab,“
- **Proposed:** „fällt
ungefähr mit der sechsten Potenz ihres Abstands ab,“ / „Die Coulomb-Energie zweier Ionen ist nur umgekehrt proportional zu ihrem Abstand,“
- **Reason:** stil_de.md §3a: no „invers“ calques; German says a quantity „fällt mit der sechsten Potenz des Abstands ab“.

## Suggestions

### L32
- **Where:** ch07_01.tex:29; ch07_02.tex:138
- **Severity:** suggestion
- **Now:** „Seine Steigung nach $n_\mathrm{B}$“ / „Steigung der Summe nach $x_\mathrm{B}$“
- **Proposed:** „Seine Steigung bezüglich $n_\mathrm{B}$“ / „Steigung der Summe bezüglich $x_\mathrm{B}$“
- **Reason:** „nach“ belongs to „ableiten“; with „Steigung“ the mixture reads oddly.

### L33
- **Where:** ch07_01.tex:146–147
- **Severity:** suggestion
- **Now:** „ein Minimum, den Wert
$\val{s71-fig-VBmin}\ \mathrm{cm^3\,mol^{-1}}$,“
- **Proposed:** „ein Minimum von
$\val{s71-fig-VBmin}\ \mathrm{cm^3\,mol^{-1}}$,“
- **Reason:** The apposition „ein Minimum, den Wert …“ does not agree in case.

### L34
- **Where:** ch07_01.tex:324–325
- **Severity:** suggestion
- **Now:** „sodass sich die Komponente, die in
größerer Menge vorliegt, weniger ändert.“
- **Proposed:** „sodass sich das chemische Potential der Komponente, die in
größerer Menge vorliegt, weniger ändert.“
- **Reason:** The component does not change; its chemical potential does (the English is loose too).

### L35
- **Where:** ch07_02.tex:69–70
- **Severity:** suggestion
- **Now:** „lautet das
$\Delta_\mathrm{mix}G$ ${}=“
- **Proposed:** „gilt
$\Delta_\mathrm{mix}G$ ${}=“
- **Reason:** „das ΔmixG“ is first read as article plus symbol.

### L36
- **Where:** ch07_02.tex:144–145
- **Severity:** suggestion
- **Now:** „Pro Mol entfernter Verunreinigung sind die letzten Spuren aus diesem Grund am schwersten zu
entfernen.“
- **Proposed:** „Pro Mol gerechnet sind die letzten Spuren einer Verunreinigung aus diesem Grund am schwersten zu
entfernen.“
- **Reason:** „entfernter … entfernen“ in one sentence.

### L37
- **Where:** ch07_02.tex:395
- **Severity:** suggestion
- **Now:** „also hält warmes Wasser weniger Gas als kaltes.“
- **Proposed:** „also löst warmes Wasser weniger Gas als kaltes.“
- **Reason:** "holds" calqued as „hält“.

### L38
- **Where:** ch07_02_practice.tex:61
- **Severity:** suggestion
- **Now:** „proportional zu $x_\mathrm{B}$ ist, was das Henry-Gesetz ist.“
- **Proposed:** „proportional zu $x_\mathrm{B}$ ist, und das ist das Henry-Gesetz.“
- **Reason:** „was … ist“ is a calque of "which is".

### L39
- **Where:** ch07_03.tex:307
- **Severity:** suggestion
- **Now:** „als ein kleiner, reaktionsträger.“
- **Proposed:** „als ein kleiner, kaum wechselwirkender.“
- **Reason:** "inert" here means weakly interacting, set against "strongly interacting"; „reaktionsträge“ means unreactive.

### L40
- **Where:** ch07_03.tex:367; ch07_03.tex:479
- **Severity:** suggestion
- **Now:** „wo die Teilchen wenige sind und weit auseinander liegen.“ / „und weil sie wenige sind, ist er klein.“
- **Proposed:** „wo es nur wenige Teilchen gibt, die weit auseinander liegen.“ / „und weil es nur wenige sind, ist er klein.“
- **Reason:** „wenige sein“ used as a predicate is unidiomatic.

### L41
- **Where:** ch07_03.tex:441–442 and 457–458; ch07_03_practice.tex:68, 71; ch07_03_solutions.tex:121–129
- **Severity:** suggestion
- **Now:** „den kleinsten Druck … die kleinste Energie“, „Die kleinste Arbeit“, „die kleinste Arbeit pro Volumen“
- **Proposed:** „den Mindestdruck … den Mindestenergiebedarf“, „Die Mindestarbeit“, „die Mindestarbeit pro Volumen“ (throughout 7.3)
- **Reason:** 7.2 says „Mindestarbeit“ for the same "least work"; the sub-agents of 7.2 and 7.3 diverge.

### L42
- **Where:** ch07_03_practice.tex:31 and 36 (Ü7.17)
- **Severity:** suggestion
- **Now:** „Ein Straßendienst braucht“ / „Braucht der Straßendienst“
- **Proposed:** „Ein Winterdienst braucht“ / „Braucht der Winterdienst“
- **Reason:** „Winterdienst“ is what the road crew that spreads salt is called in German.

### L43
- **Where:** ch07_03.tex:371
- **Severity:** suggestion
- **Now:** „eine Membran aus Kupferhexacyanoferrat“
- **Proposed:** „eine Membran aus Kupfer(II)-hexacyanoferrat(II)“
- **Reason:** de.wikipedia „Pfeffersche Zelle“ names the membrane exactly this way (note 7 is otherwise accepted).

### L44
- **Where:** ch07_04.tex:42; ch07_04.tex:74
- **Severity:** suggestion
- **Now:** „der danebenliegenden Flüssigkeit“ / „der geraden Flüssigkeitslinie (der Siedekurve)“
- **Proposed:** „der koexistierenden Flüssigkeit“ / „der geraden Flüssigkeitskurve (der Siedekurve)“
- **Reason:** "beside it" is not spatial; the section otherwise says „Flüssigkeitskurve“.

### L45
- **Where:** ch07_04.tex:311 and 317 (long description of Abbildung 7.9)
- **Severity:** suggestion
- **Now:** „mit dünnem Hals und einem Kolben oben“ / „über einem diesigen unteren Teil“
- **Proposed:** „mit dünnem Hals und einer Kugel oben“ / „über einem trüben unteren Teil“
- **Reason:** „Kolben“ is the flask; „diesig“ describes hazy air.

### L46
- **Where:** ch07_04.tex:339–340
- **Severity:** suggestion
- **Now:** „selbst wo
$\Delta_\mathrm{mix}G$ selbst negativ ist.“
- **Proposed:** „auch dort, wo
$\Delta_\mathrm{mix}G$ selbst negativ ist.“
- **Reason:** „selbst … selbst“ in one clause.

### L47
- **Where:** ch07_04.tex:281–282
- **Severity:** suggestion
- **Now:** „die mit Wasser ein neues
Azeotrop bildet und es abführt.“
- **Proposed:** „die mit Wasser ein neues
Azeotrop bildet und das Wasser abführt.“
- **Reason:** „es“ can mean the azeotrope (neuter) as well as the water.

### L48
- **Where:** ch07_05.tex:39
- **Severity:** suggestion
- **Now:** „strebt in jeder Lösung gegen 1, wenn $x_\mathrm{A}\to1$ geht,“
- **Proposed:** „strebt in jeder Lösung für $x_\mathrm{A}\to1$ gegen 1,“
- **Reason:** Read aloud, „wenn x_A gegen 1 geht geht“.

### L49
- **Where:** ch07_05.tex:258; ch07_05.tex:229–230
- **Severity:** suggestion
- **Now:** „weil die elektrostatische Energie neben der thermischen Energie klein
ist.“ / „und einmal in seiner
Antwort auf das Feld der anderen.“
- **Proposed:** „weil die elektrostatische Energie klein gegenüber der thermischen Energie
ist.“ / „und einmal in seiner
Reaktion auf das Feld der anderen.“
- **Reason:** „klein neben“ and „Antwort“ (for "response") are calques.

### L50
- **Where:** ch07_05_practice.tex:14 (Ü7.29); ch07_05_solutions.tex:13 (Ü7.28)
- **Severity:** suggestion
- **Now:** „den Betrag $RT\ln\gamma_\mathrm{B}$, um den“ / „Ethanol, hier die kleinere Komponente,“
- **Proposed:** „den Wert $RT\ln\gamma_\mathrm{B}$, um den“ / „Ethanol, hier die Nebenkomponente,“
- **Reason:** „Betrag“ is locked for |x| (term base G); "minor component" is not „kleinere Komponente“.

## Translator's notes (9), new terms (22) and titles

- **Notes 1–9:** all accepted. Note 3 (substance subscripts capitalized, $x_\mathrm{Ethanol}$, $x_\mathrm{Phenol}$) is
  correct German and consistent in 7.2–7.5; it is a book-wide choice, so it goes to OS. Note 7: accept, with the
  oxidation states in L43. Note 8: „Fluchttendenz“ matches the German Chapter 5 (5.4).
- **New terms (22):** all accepted. Evidence checked: „Siedekurve“ and „Taukurve“ (also „Kondensationskurve“) are the
  names in de.wikipedia „Siedediagramm“. „Fluchttendenz“: de.wikipedia „Fugazität“ paraphrases it ("die Tendenz eines Stoffes,
  eine Phase zu verlassen") and names Lewis's "escaping tendency". I found no German source that uses the noun
  „Fluchttendenz“ itself. That is weak evidence, and the term is already in Chapter 5. „Salzlake“ for brine in the food box
  of 7.5 next to „Sole“ in 7.3/7.4 fits each context and is fine.
- **Titles:** all accepted (stil_de.md §5a). They are short standard noun phrases, with no near-verbatim commercial
  match. The derivation title „Mischen zweier idealer Gase bei konstanter Temperatur und konstantem Druck“ is long, like
  the English one, and stays.

## Verdict

The chapter reads as competent German written by a chemist. The physics, signs, limits and units carry over correctly,
the term base is applied throughout, and the three sub-agents of 7.3–7.5 stayed consistent with each other and with
7.1–7.2, except for the 7.2/7.3 „Mindestarbeit“/„kleinste Arbeit“ split. The real defects are the word-order trap (nine
collisions, L2–L10, mostly a section or equation number, or a formula, running into a value), the English word values in
7.4 (L1), and about twenty native-speaker fixes, the largest group being pronouns with the wrong antecedent, wrong gender
and calques. Once the errors and should-fix items are applied, the chapter is ready.

## For OS

1. Substance names as subscripts: German capitalized ($x_\mathrm{Ethanol}$, $x_\mathrm{Phenol}$, as in 7.2–7.5) or the
   English lowercase forms. This is a book-wide choice.
2. The gloss „Van-’t-Hoff-Faktor (engl. *van 't Hoff factor*)“ (7.3) is nearly identical in both languages; §3b says to
   skip glosses for such terms, but `english_gloss_candidates.md` lists it. Keep it or drop it.
3. „Fluchttendenz“ (Ch. 5 and 7): plausible, but I found no German source that uses the noun. Alternative: „Entweichtendenz“.
4. L1 depends on the German string module of 7.4, which does not exist yet. Should the build check refuse a German PDF
   that still prints English word values?
5. L41: one word book-wide for "least work": „Mindestarbeit“, as in 7.2, which I propose.

## English-source issues

None found. The English Chapter 7 has no errors that I could see; I agree with `english_issues.md`.

## Counts

| Severity | Count |
| --- | --- |
| error | 10 |
| should-fix | 21 |
| suggestion | 19 |
| **total** | **50** |
