# Fluency flags, Chapter 0 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, the role file, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/checks/ch10/fluency_sample_os.md`;
  `translations/de/spec/termbase_de_book.md` sections A, B (Chapter 0), F, G and H in full, the other sections
  searched for every word a proposal introduces
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch00_opener.tex`,
  `ch00_01.tex`, `ch00_02.tex`, `ch00_03.tex`, `ch00_01_practice.tex` … `ch00_03_practice.tex`,
  `ch00_01_solutions.tex` … `ch00_03_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\term` and math is kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and ambiguous relative or personal pronouns; (D) calques;
  (E) English information order; (F) the same stem twice; (G) nominal style.
- Flags do not overlap; each can be applied on its own, in any order.

## Flags

### ch00_opener.tex

**F1** · Where: ch00_opener.tex:6 · Severity: suggestion · Pattern: B
Now:
```tex
Annahme ergeben einen Film von etwa \SI{\val{s03-fr-dnm}}{\nano\metre} Dicke, eine Abschätzung der
```
Proposed:
```tex
Annahme ergeben einen Film von etwa \SI{\val{s03-fr-dnm}}{\nano\metre} Dicke und damit eine Abschätzung der
```
Reason: the trailing apposition ", eine Abschätzung der Länge" reads as English; "und damit" ties result and meaning.

**F2** · Where: ch00_opener.tex:7–8 · Severity: suggestion · Pattern: B
Now:
```tex
Die physikalische Chemie lebt von solchen Überlegungen, mit Einheiten, die jedes
Ergebnis prüfen, einigen mathematischen Werkzeugen und Abschätzungen der Größenordnung einer Antwort.
```
Proposed:
```tex
Die physikalische Chemie lebt von solchen Überlegungen; sie arbeitet mit Einheiten, die jedes
Ergebnis prüfen, mit einigen mathematischen Werkzeugen und mit Abschätzungen der Größenordnung einer Antwort.
```
Reason: the list hangs after a comma with "mit" said once and a relative clause inside; the reader loses which items belong to "mit".

### ch00_01.tex

**F3** · Where: ch00_01.tex:9 · Severity: suggestion · Pattern: D
Now:
```tex
lang, ein Molekül vollführt eine Schwingung in \val{s01-vib-lo}--\SI{\val{s01-vib-hi}}{\femto\second},
```
Proposed:
```tex
lang, eine Molekülschwingung dauert \val{s01-vib-lo}--\SI{\val{s01-vib-hi}}{\femto\second},
```
Reason: "vollführt eine Schwingung" renders "completes one vibration"; German gives the duration (as in line 58).

**F4** · Where: ch00_01.tex:20–21 · Severity: suggestion · Pattern: F
Now:
```tex
Moleküle sind klein und zahlreich, und deshalb haben die Größen der Chemie selten Zahlenwerte von
alltäglicher Größe.
```
Proposed:
```tex
Moleküle sind klein und zahlreich; deshalb liegen die Zahlenwerte chemischer Größen selten im
alltäglichen Bereich.
```
Reason: "Größen … von alltäglicher Größe" uses the same word for quantity and magnitude in one clause.

**F5** · Where: ch00_01.tex:29 · Severity: suggestion · Pattern: A
Now:
```tex
rückt, und das ergibt eine Zahl unter 1.
```
Proposed:
```tex
rückt. Das ergibt eine Zahl unter 1.
```
Reason: after a long dass-clause, ", und das ergibt" reads as part of that clause.

**F6** · Where: ch00_01.tex:37–38 · Severity: should-fix · Pattern: A
Now:
```tex
Das Dividieren geht ebenso, und fällt die neue
Mantisse unter 1, so
```
Proposed:
```tex
Das Dividieren geht ebenso. Fällt die neue
Mantisse unter 1, so
```
Reason: ", und fällt …, so …, und …" stacks a verb-first condition inside an und-chain; a new sentence resolves it.

**F7** · Where: ch00_01.tex:43 · Severity: suggestion · Pattern: D
Now:
```tex
Ziffern und der Exponent nur die Größe.
```
Proposed:
```tex
Ziffern und der Exponent nur die Größenordnung.
```
Reason: "Größe" means physical quantity throughout this section; the exponent carries the order of magnitude.

**F8** · Where: ch00_01.tex:51–52 · Severity: suggestion · Pattern: F
Now:
```tex
mit einer Zahl von
handlicher Größe schreiben lässt
```
Proposed:
```tex
mit einer handlichen
Zahl schreiben lässt
```
Reason: "eine Größe mit einer Zahl von handlicher Größe" repeats "Größe" in two senses.

**F9** · Where: ch00_01.tex:54–56 · Severity: suggestion · Pattern: A
Now:
```tex
\SI{\val{s01-cc-pm}}{\pico\metre} lang, und
wenn wir das Komma um \val{s01-cc-shift-word} Stellen nach links rücken und zugleich
\val{s01-cc-shift-word} zum Exponenten addieren, erhalten wir dieselbe Länge als
```
Proposed:
```tex
\SI{\val{s01-cc-pm}}{\pico\metre} lang. Rücken
wir das Komma um \val{s01-cc-shift-word} Stellen nach links und addieren zugleich
\val{s01-cc-shift-word} zum Exponenten, so erhalten wir dieselbe Länge als
```
Reason: a statement and a procedure joined by ", und wenn"; German starts the procedure as its own sentence.

**F10** · Where: ch00_01.tex:61–62 · Severity: suggestion · Pattern: B
Now:
```tex
um einem Molekül beim Zerfallen zuzusehen, etwa ICN, das innerhalb von
\SI{\val{s01-icn-fs}}{\femto\second} in I und CN zerbricht.
```
Proposed:
```tex
um einem Molekül beim Zerfallen zuzusehen; ICN etwa zerbricht innerhalb von
\SI{\val{s01-icn-fs}}{\femto\second} in I und CN.
```
Reason: ", etwa ICN, das …" reaches back across the infinitive to "Molekül".

**F11** · Where: ch00_01.tex:97–99 · Severity: should-fix · Pattern: D
Now:
```tex
Das Kilogramm, die einzige Basiseinheit, deren Name schon ein Präfix enthält,
bildet seine Vielfachen und Teile vom Gramm aus; ein Millionstel Gramm ist also ein Mikrogramm und
kein Nanokilogramm.
```
Proposed:
```tex
Das Kilogramm ist die einzige Basiseinheit, deren Name schon ein Präfix enthält; seine
Vielfachen und Teile werden vom Gramm aus gebildet. Ein Millionstel Gramm ist also ein Mikrogramm und
kein Nanokilogramm.
```
Reason: "bildet … vom Gramm aus" reads first as "ausbilden"; the apposition delays the verb.

**F12** · Where: ch00_01.tex:118–119 · Severity: should-fix · Pattern: A
Now:
```tex
Eine Einheit ist nur nützlich, wenn sich Laboratorien überall auf ihre Größe einigen, und während des
größten Teils
```
Proposed:
```tex
Eine Einheit ist nur nützlich, wenn sich Laboratorien überall auf ihre Größe einigen. Während des
größten Teils
```
Reason: ", und während" is first read as a conjunction ("while"), not a preposition; the two statements are separate.

**F13** · Where: ch00_01.tex:124–125 · Severity: should-fix · Pattern: B
Now:
```tex
Kopien des Kilogramms und der Prototyp auseinandergedriftet waren, im Median um etwa
\SI{\val{s01-drift-ug}}{\micro\gram}.
```
Proposed:
```tex
Kopien des Kilogramms und der Prototyp im Median um etwa
\SI{\val{s01-drift-ug}}{\micro\gram} auseinandergedriftet waren.
```
Reason: the value stands after the verb (§3c); the challenge item C0.1 already uses the German order.

**F14** · Where: ch00_01.tex:135–136 · Severity: should-fix · Pattern: B
Now:
```tex
Perioden der Strahlung eines Übergangs im Caesium-133-Atom, mit der Frequenz
$\Delta\nu_\mathrm{Cs}$.
```
Proposed:
```tex
Perioden der Strahlung eines Übergangs im Caesium-133-Atom; diese Strahlung hat die Frequenz
$\Delta\nu_\mathrm{Cs}$.
```
Reason: ", mit der Frequenz Δν_Cs" trails after "Atom" and could name the atom's frequency; the symbol belongs to the radiation.

**F15** · Where: ch00_01.tex:136–138 · Severity: suggestion · Pattern: C
Now:
```tex
so legt die Lichtgeschwindigkeit $c$ das Meter
fest, das seit \val{s01-yr-m} die Strecke ist, die Licht im Vakuum in 1/\val{s01-c-c-c} Sekunde
zurücklegt.
```
Proposed:
```tex
so legt die Lichtgeschwindigkeit $c$ das Meter
fest: Seit \val{s01-yr-m} ist es die Strecke, die Licht im Vakuum in 1/\val{s01-c-c-c} Sekunde
zurücklegt.
```
Reason: two stacked relative clauses ("das … die …") after the separable verb.

**F16** · Where: ch00_01.tex:163–165 · Severity: should-fix · Pattern: C
Now:
```tex
Die Einheiten, die diese Konstanten definieren, sind die sieben Basiseinheiten des SI, Sekunde, Meter,
Kilogramm, Ampere, Kelvin, Mol und Candela, und jede andere SI-Einheit ist ein Produkt ihrer
Potenzen.
```
Proposed:
```tex
Die von diesen Konstanten definierten Einheiten sind die sieben Basiseinheiten des SI: Sekunde, Meter,
Kilogramm, Ampere, Kelvin, Mol und Candela. Jede andere SI-Einheit ist ein Produkt von Potenzen dieser
Basiseinheiten.
```
Reason: "die Einheiten, die diese Konstanten definieren" can be read either way (units define constants); "ihrer" could point to Candela.

**F17** · Where: ch00_01.tex:165–167 · Severity: should-fix · Pattern: B
Now:
```tex
Das Newton ist gleich $\mathrm{kg\,m\,s^{-2}}$, die Kraft, die einem Kilogramm eine
Beschleunigung von einem Meter pro Quadratsekunde erteilt, und das Joule ist ein Newtonmeter,
$\mathrm{kg\,m^2\,s^{-2}}$.
```
Proposed:
```tex
Das Newton ($\mathrm{kg\,m\,s^{-2}}$) ist die Kraft, die einem Kilogramm eine
Beschleunigung von einem Meter pro Quadratsekunde erteilt. Das Joule ist ein Newtonmeter, also
$\mathrm{kg\,m^2\,s^{-2}}$.
```
Reason: the definition trails as an apposition after the formula, and a second statement follows with ", und".

**F18** · Where: ch00_01.tex:175 · Severity: suggestion · Pattern: D
Now:
```tex
mit der Masse des Prototyps innerhalb einer relativen Standardunsicherheit von
```
Proposed:
```tex
mit der Masse des Prototyps bis auf eine relative Standardunsicherheit von
```
Reason: "innerhalb" calques "within" (term base G: "bis auf"); line 188 already says "bis auf".

**F19** · Where: ch00_01.tex:202–203 · Severity: should-fix · Pattern: C
Now:
```tex
von den beiden Schreibweisen des Faktors ist deshalb diejenige die richtige, die
die Einheit wegkürzt, die wir loswerden wollen.
```
Proposed:
```tex
von den beiden Schreibweisen des Faktors ist deshalb diejenige richtig,
mit der sich die Einheit wegkürzt, die wir loswerden wollen.
```
Reason: "die richtige, die die Einheit …, die wir …" stacks "die die" and two relative clauses.

**F20** · Where: ch00_01.tex:210–212 · Severity: suggestion · Pattern: B
Now:
```tex
die
Konstante ändert die Größe selbst, von einer Energie pro Photon zu einer Energie pro Mol, und ihre
Einheit $\mathrm{mol^{-1}}$ macht aus J die Einheit $\mathrm{J\,mol^{-1}}$,
```
Proposed:
```tex
die
Konstante macht aus einer Energie pro Photon eine Energie pro Mol und ändert damit die Größe selbst. Ihre
Einheit $\mathrm{mol^{-1}}$ verwandelt J in $\mathrm{J\,mol^{-1}}$,
```
Reason: the trailing ", von … zu …" and the ", und" chain make a 40-word sentence before the display.

**F21** · Where: ch00_01.tex:219–220 · Severity: suggestion · Pattern: B
Now:
```tex
wobei der letzte Schritt mit dem Faktor $(\SI{1}{\kilo\joule})/(10^{\val{s01-k-exp}}\ \mathrm{J})$
multipliziert, der gleich eins ist.
```
Proposed:
```tex
wobei wir im letzten Schritt mit dem Faktor eins in der Form $(\SI{1}{\kilo\joule})/(10^{\val{s01-k-exp}}\ \mathrm{J})$
multiplizieren.
```
Reason: the relative clause "der gleich eins ist" trails after the verb; "der Schritt multipliziert" is English.

**F22** · Where: ch00_01.tex:245–246 · Severity: should-fix · Pattern: C
Now:
```tex
liefert $\val{s01-cb-kcal}\ \mathrm{kcal}$, und zwei Faktoren, die gleich eins sind, nacheinander
angewandt, rechnen dies in Megajoule um,
```
Proposed:
```tex
liefert $\val{s01-cb-kcal}\ \mathrm{kcal}$. Zwei nacheinander angewandte Faktoren, die gleich eins sind,
rechnen dies in Megajoule um,
```
Reason: relative clause plus participle insertion ("…, die gleich eins sind, nacheinander angewandt,") before the verb.

**F23** · Where: ch00_01.tex:253–254 · Severity: should-fix · Pattern: B
Now:
```tex
Die Referenzmenge, auf die Nährwertangaben ihre Tageswerte beziehen, \val{s01-rdi}~Kalorien pro Tag,
entspricht
```
Proposed:
```tex
Die Referenzmenge von \val{s01-rdi}~Kalorien pro Tag, auf die Nährwertangaben ihre Tageswerte beziehen,
entspricht
```
Reason: the value is separated from its noun by the relative clause (§3c).

**F24** · Where: ch00_01.tex:268–271 · Severity: should-fix · Pattern: A
Now:
```tex
besagt, dass jeder Eintrag gleich \SI{\val{s01-k}}{\kelvin},
geteilt durch die Temperatur, ist; die Temperatur $T=\SI{\val{s01-T0}}{\kelvin}$ erscheint also als
$\SI{\val{s01-k}}{\kelvin}/\SI{\val{s01-T0}}{\kelvin}=\val{s01-inv-T}$, und zu jedem Eintrag gehört
die Temperatur \SI{\val{s01-k}}{\kelvin}, geteilt durch diesen Eintrag.
```
Proposed:
```tex
besagt, dass jeder Eintrag der Quotient aus \SI{\val{s01-k}}{\kelvin}
und der Temperatur ist. Die Temperatur $T=\SI{\val{s01-T0}}{\kelvin}$ erscheint also als
$\SI{\val{s01-k}}{\kelvin}/\SI{\val{s01-T0}}{\kelvin}=\val{s01-inv-T}$; umgekehrt gehört zu jedem Eintrag
die Temperatur \SI{\val{s01-k}}{\kelvin}, geteilt durch diesen Eintrag.
```
Reason: "gleich X, geteilt durch die Temperatur, ist" strands the verb; three statements in one sentence.

**F25** · Where: ch00_01.tex:279–280 · Severity: suggestion · Pattern: C
Now:
```tex
weil der Eintrag, mit der Einheit im Kopf
multipliziert, wieder zu einer Größe wird.
```
Proposed:
```tex
weil der Eintrag wieder zu einer Größe wird,
wenn wir ihn mit der Einheit im Kopf multiplizieren.
```
Reason: participle insertion between subject and verb.

**F26** · Where: ch00_01.tex:326–329 · Severity: should-fix · Pattern: B
Now:
```tex
so ergibt sich
$\val{s01-red-kJ}/(\val{s01-R4}\times\val{s01-T0})=\val{s01-red-RT-wrong}$, um den Faktor
\val{s01-k} zu klein, und die übrig gebliebene Einheit $\mathrm{kJ\,J^{-1}}$ im Verhältnis ist das
Warnsignal.
```
Proposed:
```tex
so ergibt sich
$\val{s01-red-kJ}/(\val{s01-R4}\times\val{s01-T0})=\val{s01-red-RT-wrong}$; das ist um den Faktor
\val{s01-k} zu klein. Das Warnsignal ist die übrig gebliebene Einheit $\mathrm{kJ\,J^{-1}}$ im
Verhältnis.
```
Reason: ", um den Faktor 1000 zu klein, und …" is an English trailing adjective phrase plus chain.

**F27** · Where: ch00_01.tex:337 · Severity: suggestion · Pattern: B
Now:
```tex
Kilojoule mit Joule, ein Fehler, den kein späterer Schritt beheben kann.
```
Proposed:
```tex
Kilojoule mit Joule. Diesen Fehler kann kein späterer Schritt beheben.
```
Reason: trailing apposition ", ein Fehler, den …".

**F28** · Where: ch00_01.tex:344–345 · Severity: should-fix · Pattern: B
Now:
```tex
stellen wir diesen Vergleich für sechs Energien an, auf einer
logarithmischen Achse, auf der jeder beschriftete Teilstrich das Zehnfache des darunterliegenden ist.
```
Proposed:
```tex
stellen wir diesen Vergleich für sechs Energien auf einer
logarithmischen Achse an; jeder beschriftete Teilstrich ist dort das Zehnfache des darunterliegenden.
```
Reason: the place phrase trails after the verb particle "an" and carries its own relative clause.

**F29** · Where: ch00_01.tex:362 · Severity: suggestion · Pattern: B
Now:
```tex
nur \SI{\val{s01-D0}}{\kilo\joule\per\mole} aufbrechen, also mit \val{s01-D0-RT}~$RT$, während
```
Proposed:
```tex
nur \SI{\val{s01-D0}}{\kilo\joule\per\mole}, also mit \val{s01-D0-RT}~$RT$, aufbrechen, während
```
Reason: the value in units of RT belongs next to the energy, not after the verb (§3c).

**F30** · Where: ch00_01.tex:365 · Severity: should-fix · Pattern: C
Now:
```tex
$RT$, die Wasserstoffbrücken aufbrechen, leicht auf,
```
Proposed:
```tex
$RT$, die zum Aufbrechen von Wasserstoffbrücken nötig sind, leicht auf,
```
Reason: "die wenigen RT, die Wasserstoffbrücken aufbrechen" can be read with the bridges as subject (both plural).

**F31** · Where: ch00_01.tex:370–371 · Severity: suggestion · Pattern: C
Now:
```tex
die Energien, die die Wärmebewegung leicht aufbringt, von denen, die sie
selten sammelt.
```
Proposed:
```tex
die Energien, welche die Wärmebewegung leicht aufbringt, von denen, die sie
selten sammelt.
```
Reason: "die die" at the end of a long sentence; "welche die" is the usual German remedy.

**F32** · Where: ch00_01.tex:411 · Severity: suggestion · Pattern: C
Now:
```tex
\val{s01-ex-frac}\,\% der Energie, die die Bindung braucht, und
```
Proposed:
```tex
\val{s01-ex-frac}\,\% der Energie, die zum Spalten der Bindung nötig ist, und
```
Reason: "der Energie, die die Bindung braucht" has two singular feminine nouns around "die die" (subject or object).

### ch00_01_practice.tex

**F33** · Where: ch00_01_practice.tex:18–20 · Severity: should-fix · Pattern: E
Now:
```tex
(a) Welcher der beiden Ausdrücke $\ln V$ und
$\ln(V_\mathrm{f}/V_\mathrm{i})$, wobei $V$, $V_\mathrm{i}$ und $V_\mathrm{f}$ Volumina sind, hat
einen Wert,
```
Proposed:
```tex
(a) $V$, $V_\mathrm{i}$ und $V_\mathrm{f}$ seien Volumina. Welcher der beiden Ausdrücke $\ln V$ und
$\ln(V_\mathrm{f}/V_\mathrm{i})$ hat
einen Wert,
```
Reason: the wobei-clause splits the question between subject and verb; German states the premise first.

**F34** · Where: ch00_01_practice.tex:39–40 · Severity: suggestion · Pattern: D
Now:
```tex
stimmte das neue Kilogramm mit dem Prototyp innerhalb
einer relativen Standardunsicherheit von
```
Proposed:
```tex
stimmte das neue Kilogramm mit dem Prototyp bis auf
eine relative Standardunsicherheit von
```
Reason: as F18.

### ch00_01_solutions.tex

**F35** · Where: ch00_01_solutions.tex:99 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s01-c2-n4}}{\mole}$, für den nächsten Schritt mit einer vierten Stelle angegeben, wobei
```
Proposed:
```tex
${}=\SI{\val{s01-c2-n4}}{\mole}$ (für den nächsten Schritt mit einer vierten Stelle angegeben), wobei
```
Reason: a trailing participle and a wobei-clause in a row; the parenthesis marks the aside.

### ch00_02.tex

**F36** · Where: ch00_02.tex:18 · Severity: suggestion · Pattern: C
Now:
```tex
Iod-131 ist ein radioaktives Isotop des Iods, das in der Medizin eingesetzt wird.
```
Proposed:
```tex
Das radioaktive Iodisotop Iod-131 wird in der Medizin eingesetzt.
```
Reason: "das" can point to "Isotop" or "Iod" (both neuter).

**F37** · Where: ch00_02.tex:47–48 · Severity: suggestion · Pattern: A
Now:
```tex
$kt$ hat also keine Einheit, und ist $k$
in reziproken Tagen angegeben, so ist $t$ in Tagen einzusetzen.
```
Proposed:
```tex
$kt$ hat also keine Einheit: Ist $k$
in reziproken Tagen angegeben, so ist $t$ in Tagen einzusetzen.
```
Reason: ", und ist …, so ist …" hides the conditional inside an und-chain.

**F38** · Where: ch00_02.tex:63–64 · Severity: suggestion · Pattern: B
Now:
```tex
Die erste Regel fasst die beiden Faktoren zu
$\mathrm{e}^{-k(t_1+t_2)}$ zusammen, dem Faktor für die ganze Zeit.
```
Proposed:
```tex
Nach der ersten Regel ergeben die beiden Faktoren zusammen
den Faktor $\mathrm{e}^{-k(t_1+t_2)}$ für die ganze Zeit.
```
Reason: the apposition "dem Faktor für die ganze Zeit" trails after the verb particle; the formula belongs next to "Faktor".

**F39** · Where: ch00_02.tex:101 · Severity: should-fix · Pattern: C
Now:
```tex
ist also die Summe der Exponenten, die seine Faktoren ergeben.
```
Proposed:
```tex
ist also die Summe der Exponenten, aus denen sich seine Faktoren ergeben.
```
Reason: "Exponenten, die seine Faktoren ergeben" reads either way (exponents give factors or factors give exponents).

**F40** · Where: ch00_02.tex:116–117 · Severity: suggestion · Pattern: B
Now:
```tex
ist $k=\SI{\val{s02-b-k}}{\per\hour}$, für die folgenden Schritte mit einer
dritten Stelle angegeben.
```
Proposed:
```tex
ist $k=\SI{\val{s02-b-k}}{\per\hour}$; für die folgenden Schritte geben wir
eine dritte Stelle an.
```
Reason: trailing participle phrase after the value.

**F41** · Where: ch00_02.tex:126–127 · Severity: suggestion · Pattern: B
Now:
```tex
Die beiden Formen des Gesetzes sind daher eine einzige
Funktion, in zwei Basen geschrieben, und jede Basis
```
Proposed:
```tex
Die beiden Formen des Gesetzes beschreiben daher dieselbe
Funktion, nur mit zwei verschiedenen Basen geschrieben. Jede Basis
```
Reason: participle tail plus ", und" chain; "in zwei Basen" is a calque of "in two bases".

**F42** · Where: ch00_02.tex:132–134 · Severity: suggestion · Pattern: C
Now:
```tex
bis seine
Aktivität, die der Zahl der Kerne proportional ist, auf \val{s02-ex-pct}\,\% ihres Anfangswerts
gefallen ist.
```
Proposed:
```tex
bis seine
Aktivität auf \val{s02-ex-pct}\,\% ihres Anfangswerts gefallen ist. Die Aktivität ist der Zahl
der Kerne proportional.
```
Reason: two relative clauses nested inside the "bis"-clause of a problem statement.

**F43** · Where: ch00_02.tex:184–186 · Severity: should-fix · Pattern: B
Now:
```tex
und Gl.~\ref{eq-ch00-clc-ln10} liefert
ihren natürlichen Logarithmus,
$\ln\{[\mathrm{H^+}]/(\mathrm{mol\,L^{-1}})\}=-\val{s02-ln10}\,\mathrm{pH}$.
```
Proposed:
```tex
und nach Gl.~\ref{eq-ch00-clc-ln10} ist
der natürliche Logarithmus dieser Konzentration
$\ln\{[\mathrm{H^+}]/(\mathrm{mol\,L^{-1}})\}=-\val{s02-ln10}\,\mathrm{pH}$.
```
Reason: "ihren" can point to "die Definition"; the formula trails after the object.

**F44** · Where: ch00_02.tex:187 · Severity: suggestion · Pattern: A
Now:
```tex
Wasserstoffionenkonzentration, und nach der Regel
```
Proposed:
```tex
Wasserstoffionenkonzentration. Nach der Regel
```
Reason: a 50-word chain; the second statement stands on its own.

**F45** · Where: ch00_02.tex:198–199 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Abfall des pH-Werts um \val{s02-bl-fall}, \val{s02-bl-fallx} Mal so
viel wie die Breite des Bereichs, multipliziert
```
Proposed:
```tex
Ein Abfall des pH-Werts um \val{s02-bl-fall} (\val{s02-bl-fallx} Mal so
viel wie die Breite des Bereichs) multipliziert
```
Reason: the comparison inserted between subject and verb reads as a second subject; parentheses mark it.

**F46** · Where: ch00_02.tex:209–211 · Severity: should-fix · Pattern: C
Now:
```tex
ergäbe sich eine Gerade, und die Strecke $\Delta x$, die er in einer beliebigen Zeit $\Delta t$
zurücklegt, geteilt durch diese Zeit, ergäbe dieselbe Geschwindigkeit, gleichgültig, welche zwei
Augenblicke wir wählten.
```
Proposed:
```tex
ergäbe sich eine Gerade. Teilten wir die Strecke $\Delta x$, die er in einer beliebigen Zeit $\Delta t$
zurücklegt, durch diese Zeit, so ergäbe sich dieselbe Geschwindigkeit, gleichgültig, welche zwei
Augenblicke wir wählten.
```
Reason: relative clause and participle insertion stack before the verb of the second half of an und-chain.

**F47** · Where: ch00_02.tex:220–221 · Severity: suggestion · Pattern: B
Now:
```tex
ist auf dieselbe
Weise definiert, als Steigung der Tangente an die Kurve im Punkt $x$.
```
Proposed:
```tex
ist auf dieselbe
Weise als Steigung der Tangente an die Kurve im Punkt $x$ definiert.
```
Reason: the definition trails after the participle "definiert".

**F48** · Where: ch00_02.tex:235–236 · Severity: suggestion · Pattern: D
Now:
```tex
das Negative der Geschwindigkeit, mit der die
  relative Konzentration fällt.
```
Proposed:
```tex
also die Geschwindigkeit, mit der die
  relative Konzentration fällt, mit negativem Vorzeichen.
```
Reason: "das Negative der" calques "minus the"; German says "mit negativem Vorzeichen".

**F49** · Where: ch00_02.tex:242–243 · Severity: should-fix · Pattern: D
Now:
```tex
zeigt die Serumkonzentration von Ibuprofen, $c_\mathrm{ibu}$,
geteilt durch ihren Maximalwert $c_{\mathrm{ibu},0}$, mit der Zeit ab dem Maximum gezählt.
```
Proposed:
```tex
zeigt die Serumkonzentration $c_\mathrm{ibu}$ von Ibuprofen,
geteilt durch ihren Maximalwert $c_{\mathrm{ibu},0}$, gegen die vom Maximum an gezählte Zeit.
```
Reason: "mit der Zeit" means "gradually" in German; the symbol belongs next to "Serumkonzentration" (§3c, P4).

**F50** · Where: ch00_02.tex:272–273 · Severity: suggestion · Pattern: C
Now:
```tex
die Potenzregel, mit $t$ als
Variable angewandt, ergibt also seine Geschwindigkeit zu $v=\tfrac12g\times2t=gt$.
```
Proposed:
```tex
wenden wir also die Potenzregel mit $t$ als
Variable an, so ergibt sich seine Geschwindigkeit zu $v=\tfrac12g\times2t=gt$.
```
Reason: participle insertion between subject and verb.

**F51** · Where: ch00_02.tex:292 · Severity: suggestion · Pattern: B
Now:
```tex
ist also $k$ mal die vorhandene Zahl, bei Iod-131 das Produkt aus \SI{\val{s02-i-k}}{\per\day} und dieser Zahl.
```
Proposed:
```tex
ist also $k$ mal die vorhandene Zahl; bei Iod-131 ist das \SI{\val{s02-i-k}}{\per\day} mal diese Zahl.
```
Reason: trailing elliptical apposition after the predicate.

**F52** · Where: ch00_02.tex:295–296 · Severity: suggestion · Pattern: B
Now:
```tex
=-\SI{\val{s02-tan-slope}}{\per\hour}$, die
Steigung der in der Abbildung eingezeichneten Tangente.
```
Proposed:
```tex
=-\SI{\val{s02-tan-slope}}{\per\hour}$; das ist die
Steigung der in der Abbildung eingezeichneten Tangente.
```
Reason: trailing apposition after the formula.

**F53** · Where: ch00_02.tex:311–312 · Severity: should-fix · Pattern: C
Now:
```tex
$, die die Kettenregel
weiter unten liefert, ergibt sich
```
Proposed:
```tex
$, die weiter unten aus der
Kettenregel folgt, ergibt sich
```
Reason: "Ableitung …, die die Kettenregel liefert": both nouns singular feminine, so subject and object can swap.

**F54** · Where: ch00_02.tex:336–338 · Severity: should-fix · Pattern: C
Now:
```tex
Die quadratisch gemittelte Geschwindigkeit seiner
Moleküle, $v_\mathrm{rms}$ (Index rms von engl. \engl{\textit{root mean square}}), nach der allgemeinen
Chemie gleich $(3RT/M)^{1/2}$ mit der molaren Masse $M$, steigt mit der Temperatur.
```
Proposed:
```tex
Die quadratisch gemittelte Geschwindigkeit $v_\mathrm{rms}$ seiner
Moleküle (Index rms von engl. \engl{\textit{root mean square}}) steigt mit der Temperatur. Nach der allgemeinen
Chemie ist $v_\mathrm{rms}$ gleich $(3RT/M)^{1/2}$ mit der molaren Masse $M$.
```
Reason: the verb comes after 25 words of insertion (§3); the symbol belongs next to its noun (§3c).

**F55** · Where: ch00_02.tex:390 · Severity: suggestion · Pattern: D
Now:
```tex
ist ein gestrecktes S, für Summe, und
```
Proposed:
```tex
ist ein gestrecktes S (für „Summe“), und
```
Reason: ", für Summe," calques "for sum"; German marks the gloss.

**F56** · Where: ch00_02.tex:410–413 · Severity: should-fix · Pattern: B
Now:
```tex
Die Fläche liegt daher zwischen den Rechtecken der Breite
\SI{\val{s02-ar-dV}}{\litre} unter dem niedrigeren und unter dem höheren Druck,
\SI{\val{s02-ar-rlo}}{\kilo\joule} und \SI{\val{s02-ar-rhi}}{\kilo\joule}, weil
\SI{1}{\bar\litre} gleich \SI{\val{s02-ar-barL}}{\joule} ist.
```
Proposed:
```tex
Die Fläche liegt daher zwischen
\SI{\val{s02-ar-rlo}}{\kilo\joule} und \SI{\val{s02-ar-rhi}}{\kilo\joule}, den Flächen der Rechtecke der Breite
\SI{\val{s02-ar-dV}}{\litre} unter dem niedrigeren und unter dem höheren Druck, denn
\SI{1}{\bar\litre} ist gleich \SI{\val{s02-ar-barL}}{\joule}.
```
Reason: the two values trail after "Druck" and read as pressures; they are the bounds the sentence states.

**F57** · Where: ch00_02.tex:438–439 · Severity: suggestion · Pattern: D
Now:
```tex
dass die Fläche unter zwei addierten Kurven die Summe ihrer einzelnen Flächen ist, und
dass die Fläche
```
Proposed:
```tex
dass die Fläche unter der Summe zweier Kurven die Summe ihrer einzelnen Flächen ist und
dass die Fläche
```
Reason: "zwei addierte Kurven" calques "two curves added together" (also no comma before "und dass").

**F58** · Where: ch00_02.tex:490–491 · Severity: suggestion · Pattern: B
Now:
```tex
Die Fläche unter der gesamten Konzentrationskurve, ab der
Dosis, nehmen wir
```
Proposed:
```tex
Die Fläche unter der gesamten Konzentrationskurve ab der
Dosis nehmen wir
```
Reason: the commas set off "ab der Dosis" as an English-style insertion.

**F59** · Where: ch00_02.tex:505 · Severity: suggestion · Pattern: B
Now:
```tex
hängt von zwei Variablen ab, ihrer Temperatur und ihrem Volumen.
```
Proposed:
```tex
hängt von zwei Variablen ab: ihrer Temperatur und ihrem Volumen.
```
Reason: trailing apposition after the verb particle; the colon makes the list explicit.

**F60** · Where: ch00_02.tex:529–530 · Severity: suggestion · Pattern: C
Now:
```tex
spiegelt die Kräfte zwischen den Molekülen wider, die das ideale Gas
vernachlässigt.
```
Proposed:
```tex
spiegelt die zwischenmolekularen Kräfte wider, die das ideale Gas
vernachlässigt.
```
Reason: "die" can point to "Kräfte" or "Molekülen"; "zwischenmolekulare Kräfte" is the term-base form (B, Kap. 1).

**F61** · Where: ch00_02.tex:542–543 · Severity: suggestion · Pattern: B
Now:
```tex
Eine solche Auftragung, mit dem Logarithmus einer Größe gegen eine
Variable auf einer gewöhnlichen linearen Achse, heißt
```
Proposed:
```tex
Eine solche Auftragung des Logarithmus einer Größe gegen eine
Variable auf einer gewöhnlichen linearen Achse heißt
```
Reason: ", mit dem Logarithmus …," is an English "with" insertion between subject and verb.

**F62** · Where: ch00_02.tex:547 · Severity: suggestion · Pattern: D
Now:
```tex
gekrümmte Kurve zeigt, dass er es nicht tut.
```
Proposed:
```tex
gekrümmte Kurve zeigt, dass er ihr nicht folgt.
```
Reason: "dass er es nicht tut" calques "that it is not" / "does not".

**F63** · Where: ch00_02.tex:558 · Severity: suggestion · Pattern: D
Now:
```tex
Ein Faktor zehn dauert demnach
```
Proposed:
```tex
Ein Abfall um den Faktor zehn dauert demnach
```
Reason: a factor does not last; "One factor of ten takes" needs its noun in German.

### ch00_02_practice.tex

**F64** · Where: ch00_02_practice.tex:30–31 · Severity: suggestion · Pattern: B
Now:
```tex
dehnt sich bei konstanter Temperatur von \SI{\val{s02-p4-V1}}{\litre}
auf \SI{\val{s02-p4-V2}}{\litre} aus, so langsam, dass ihr Druck
```
Proposed:
```tex
dehnt sich bei konstanter Temperatur so langsam von \SI{\val{s02-p4-V1}}{\litre}
auf \SI{\val{s02-p4-V2}}{\litre} aus, dass ihr Druck
```
Reason: ", so langsam, dass" trails after the verb particle.

**F65** · Where: ch00_02_practice.tex:44–47 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Bestimmen Sie mit der
Potenzregel für Integrale die Arbeit, die nötig ist, um sie auf einen sehr großen Abstand
auseinanderzuziehen, als Fläche unter der Kraftkurve von \SI{\val{s02-p6-r}}{\pico\metre} bis
unendlich.
```
Proposed:
```tex
(a) Bestimmen Sie mit der
Potenzregel für Integrale als Fläche unter der Kraftkurve von \SI{\val{s02-p6-r}}{\pico\metre} bis
unendlich die Arbeit, die nötig ist, um sie auf einen sehr großen Abstand
auseinanderzuziehen.
```
Reason: "als Fläche …" trails after the infinitive clause and seems to attach to "auseinanderzuziehen".

**F66** · Where: ch00_02_practice.tex:52 · Severity: suggestion · Pattern: B
Now:
```tex
$, mit $t$ ab dem Maximum gezählt.
```
Proposed:
```tex
$, wobei $t$ ab dem Maximum gezählt wird.
```
Reason: absolute participle construction "mit t … gezählt" is English.

### ch00_02_solutions.tex

**F67** · Where: ch00_02_solutions.tex:9–10 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s02-p1-k4}}{\per\day}$, für die
folgenden Schritte mit einer vierten Stelle angegeben.
```
Proposed:
```tex
${}=\SI{\val{s02-p1-k4}}{\per\day}$ (für die
folgenden Schritte mit einer vierten Stelle angegeben).
```
Reason: as F35.

**F68** · Where: ch00_02_solutions.tex:30 · Severity: suggestion · Pattern: D
Now:
```tex
der pH-Wert, das Negative dieses Logarithmus, steigt um
```
Proposed:
```tex
der pH-Wert, also dieser Logarithmus mit umgekehrtem Vorzeichen, steigt um
```
Reason: as F48.

**F69** · Where: ch00_02_solutions.tex:31–32 · Severity: suggestion · Pattern: B
Now:
```tex
Der Druck hängt von der Temperatur ab, $p=nRT/V$, und die
Temperatur von der Zeit;
```
Proposed:
```tex
Der Druck hängt nach $p=nRT/V$ von der Temperatur ab und die
Temperatur von der Zeit;
```
Reason: the formula trails after the verb particle and splits the parallel "und die Temperatur von der Zeit".

**F70** · Where: ch00_02_solutions.tex:34–39 · Severity: should-fix · Pattern: C
Now:
```tex
die partielle Ableitung $(\partial p/\partial T)_V=nR/V$, die für
$n=\SI{\val{s02-p3-n}}{\mole}$,
$R=\SI{\val{s02-R}}{\joule\per\kelvin\per\mole}$ und
$V=\val{s02-p3-V}\times10^{-3}\ \mathrm{m^3}$ den Wert
$\val{s02-p3-slopePa-m}\times10^{\val{s02-p3-slopePa-e}}\ \mathrm{Pa\,K^{-1}}$
${}=\SI{\val{s02-p3-slope}}{\bar\per\kelvin}$ hat.
```
Proposed:
```tex
die partielle Ableitung $(\partial p/\partial T)_V=nR/V$. Für
$n=\SI{\val{s02-p3-n}}{\mole}$,
$R=\SI{\val{s02-R}}{\joule\per\kelvin\per\mole}$ und
$V=\val{s02-p3-V}\times10^{-3}\ \mathrm{m^3}$ hat sie den Wert
$\val{s02-p3-slopePa-m}\times10^{\val{s02-p3-slopePa-e}}\ \mathrm{Pa\,K^{-1}}$
${}=\SI{\val{s02-p3-slope}}{\bar\per\kelvin}$.
```
Reason: the relative clause's verb "hat" comes after three formulas and a value chain.

**F71** · Where: ch00_02_solutions.tex:101–102 · Severity: suggestion · Pattern: B
Now:
```tex
Die längere Halbwertszeit
ergibt \val{s02-c1-pct}\,\% mehr Fläche, denselben Prozentsatz, um den sie die kürzere übersteigt;
```
Proposed:
```tex
Die längere Halbwertszeit
übersteigt die kürzere um \val{s02-c1-pct}\,\% und ergibt um denselben Prozentsatz mehr Fläche;
```
Reason: trailing apposition ", denselben Prozentsatz, um den …".

### ch00_03.tex

**F72** · Where: ch00_03.tex:9 · Severity: suggestion · Pattern: F
Now:
```tex
bevor sie sie berechnet.
```
Proposed:
```tex
bevor sie diese berechnet.
```
Reason: "sie sie" stumbles.

**F73** · Where: ch00_03.tex:11–13 · Severity: suggestion · Pattern: E
Now:
```tex
Diese Bedingung anzugeben, jede Annahme einer Abschätzung im Blick zu behalten und
zu wissen, wie weit man einer Tangente trauen kann, sind Gewohnheiten, auf die sich die physikalische
Chemie durchgehend stützt.
```
Proposed:
```tex
Die physikalische Chemie stützt sich durchgehend auf einige Gewohnheiten: diese Bedingung anzugeben,
jede Annahme einer Abschätzung im Blick zu behalten und
zu wissen, wie weit man einer Tangente trauen kann.
```
Reason: three infinitive subjects before the verb; German puts the known theme first and the list last.

**F74** · Where: ch00_03.tex:24 · Severity: should-fix · Pattern: A
Now:
```tex
die das Verhalten eines gelösten Stoffs bestimmen, und sie gelten, wenn
```
Proposed:
```tex
die das Verhalten eines gelösten Stoffs bestimmen. Diese Gesetze gelten, wenn
```
Reason: after "Konzentrationen" the second "sie" can mean the concentrations, not the laws.

**F75** · Where: ch00_03.tex:30 · Severity: should-fix · Pattern: C
Now:
```tex
weil die exakten Behandlungen, die sie ersetzen, Informationen
```
Proposed:
```tex
weil die exakten Behandlungen, an deren Stelle sie treten, Informationen
```
Reason: "die Behandlungen, die sie ersetzen" reads either way (models replace treatments or the reverse).

**F76** · Where: ch00_03.tex:31–33 · Severity: should-fix · Pattern: E
Now:
```tex
Die exakte Behandlung eines realen Gases braucht die Kräfte
zwischen seinen Molekülen, die einer realen Lösung Messungen an jeder Mischung und die einer Reaktion
die Konzentration jeder Spezies, das Zwischenprodukt eingeschlossen, zu jedem Zeitpunkt.
```
Proposed:
```tex
Für ein reales Gas braucht die exakte Behandlung die Kräfte
zwischen seinen Molekülen, für eine reale Lösung Messungen an jeder Mischung und für eine Reaktion
die Konzentration jeder Spezies zu jedem Zeitpunkt, das Zwischenprodukt eingeschlossen.
```
Reason: the English gapping "die einer realen Lösung …" is first read as a relative clause.

**F77** · Where: ch00_03.tex:37–39 · Severity: should-fix · Pattern: C
Now:
```tex
Ein molares Volumen aus dem
idealen Gasgesetz, angegeben ohne den Druck, bei dem es gilt, lässt sich nicht prüfen. Mit ihm
angegeben,
```
Proposed:
```tex
Ein molares Volumen aus dem
idealen Gasgesetz lässt sich ohne den Druck, bei dem es gilt, nicht prüfen. Mit dem Druck
angegeben,
```
Reason: participle insertion before the verb, then "Mit ihm" can mean the volume or the pressure.

**F78** · Where: ch00_03.tex:42–43 · Severity: suggestion · Pattern: B
Now:
```tex
\textit{Eine verbreitete Lesart einer Näherung ist, dass sie ein Fehler sei, etwas, das eine
hinreichend sorgfältige Rechnung beseitigen würde.}
```
Proposed:
```tex
\textit{Eine verbreitete Lesart hält eine Näherung für einen Fehler, den eine
hinreichend sorgfältige Rechnung beseitigen würde.}
```
Reason: trailing apposition ", etwas, das …".

**F79** · Where: ch00_03.tex:59–60 · Severity: should-fix · Pattern: D
Now:
```tex
Umrechnungen von Einheiten und Zehnerpotenzen
(Abschnitt~\ref{sec-ch00-units}) sind alle Werkzeuge, die das nächste Beispiel braucht.
```
Proposed:
```tex
Für das nächste Beispiel genügen
Umrechnungen von Einheiten und Zehnerpotenzen (Abschnitt~\ref{sec-ch00-units}).
```
Reason: "sind alle Werkzeuge" reads as "all are tools"; it calques "are all the tools".

**F80** · Where: ch00_03.tex:98–99 · Severity: suggestion · Pattern: B
Now:
```tex
Rayleighs spätere Messung ergab \SI{\val{s03-ra-dnm}}{\nano\metre}, eine gute Übereinstimmung für eine
Abschätzung, die auf zwei Schätzungen beruht.
```
Proposed:
```tex
Rayleighs spätere Messung ergab \SI{\val{s03-ra-dnm}}{\nano\metre}; für eine
Abschätzung, die auf zwei Schätzungen beruht, ist das eine gute Übereinstimmung.
```
Reason: trailing apposition ", eine gute Übereinstimmung für …".

**F81** · Where: ch00_03.tex:114–115 · Severity: should-fix · Pattern: B
Now:
```tex
deren Dicke andere zu
\SI{\val{s03-ra-soap}}{\nano\metre} gemessen hatten, also \val{s03-ra-soapratio}-mal so dick.
```
Proposed:
```tex
deren Dicke andere zu
\SI{\val{s03-ra-soap}}{\nano\metre} gemessen hatten; diese Stellen sind also \val{s03-ra-soapratio}-mal so dick wie sein Ölfilm.
```
Reason: ", also 7-mal so dick" dangles without a subject or a comparison; the English means the soap films against his film.

**F82** · Where: ch00_03.tex:118–119 · Severity: suggestion · Pattern: E
Now:
```tex
Bald darauf erhielt Rayleigh einen Brief aus Braunschweig, datiert vom \val{s03-po-date}, von Agnes
Pockels.
```
Proposed:
```tex
Bald darauf erhielt Rayleigh einen Brief von Agnes Pockels aus Braunschweig, datiert vom
\val{s03-po-date}.
```
Reason: English order; German names the sender with the letter and puts the date last.

**F83** · Where: ch00_03.tex:131–132 · Severity: suggestion · Pattern: B
Now:
```tex
wenn wir sie zuerst eingrenzen, mit einem Wert, der
sicher zu niedrig, und einem, der sicher zu hoch ist.
```
Proposed:
```tex
wenn wir sie zuerst eingrenzen: mit einem Wert, der
sicher zu niedrig ist, und einem, der sicher zu hoch ist.
```
Reason: the trailing "mit"-phrase after the verb needs a colon to read as the explanation.

**F84** · Where: ch00_03.tex:136–137 · Severity: suggestion · Pattern: D
Now:
```tex
Ein Molekül vollführt eine
Schwingung in \val{s03-gm-lo}--\SI{\val{s03-gm-hi}}{\femto\second} (Abschnitt~\ref{sec-ch00-units}).
```
Proposed:
```tex
Eine Molekülschwingung
dauert \val{s03-gm-lo}--\SI{\val{s03-gm-hi}}{\femto\second} (Abschnitt~\ref{sec-ch00-units}).
```
Reason: as F3.

**F85** · Where: ch00_03.tex:149 · Severity: suggestion · Pattern: B
Now:
```tex
Tonnen TNT, \val{s03-fe-pct}\,\% der offiziellen
```
Proposed:
```tex
Tonnen TNT; das sind \val{s03-fe-pct}\,\% der offiziellen
```
Reason: trailing value apposition after the result.

**F86** · Where: ch00_03.tex:155–156 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Summe wird oft von einem oder zwei ihrer Terme beherrscht, und eine Abschätzung behält diese und
lässt die übrigen weg, sobald sie geprüft hat, dass sie klein sind.
```
Proposed:
```tex
Eine Summe wird oft von einem oder zwei ihrer Terme beherrscht. Eine Abschätzung behält diese Terme;
die übrigen lässt sie weg, sobald geprüft ist, dass sie klein sind.
```
Reason: "sobald sie geprüft hat, dass sie klein sind" uses "sie" for two referents in one clause.

**F87** · Where: ch00_03.tex:158–160 · Severity: should-fix · Pattern: B
Now:
```tex
Stickstoff und Sauerstoff allein ergeben
\SI{\val{s03-dt-two}}{\gram\per\mole}, \val{s03-dt-twopct}\,\% weniger als die volle Summe, und
mit Argon, dem dritten Term, liegt die Teilsumme nur noch \val{s03-dt-threepct}\,\% darunter.
```
Proposed:
```tex
Stickstoff und Sauerstoff allein ergeben
\SI{\val{s03-dt-two}}{\gram\per\mole} und damit \val{s03-dt-twopct}\,\% weniger als die volle Summe.
Mit Argon, dem dritten Term, liegt die Teilsumme nur noch \val{s03-dt-threepct}\,\% darunter.
```
Reason: two values in a row separated only by a comma, then an und-chain.

**F88** · Where: ch00_03.tex:162–163 · Severity: should-fix · Pattern: A
Now:
```tex
mit denen es
entsteht und weiterreagiert, und diese beiden großen Terme halten sich fast die Waage.
```
Proposed:
```tex
mit denen es
entsteht und weiterreagiert. Diese beiden großen Terme halten sich fast die Waage.
```
Reason: a 45-word sentence with two relative clauses ends in a third statement joined by ", und".

**F89** · Where: ch00_03.tex:171–172 · Severity: suggestion · Pattern: B
Now:
```tex
und die Oberfläche wächst um den Faktor \val{s03-dr-fac}, den
Faktor, um den der Radius schrumpft.
```
Proposed:
```tex
und die Oberfläche wächst um denselben Faktor \val{s03-dr-fac}, um
den der Radius schrumpft.
```
Reason: trailing apposition repeating "Faktor".

**F90** · Where: ch00_03.tex:177 · Severity: suggestion · Pattern: A
Now:
```tex
Der Luftdruck fällt, wenn wir aufsteigen, und wäre die Temperatur in jeder Höhe gleich, so ergäben das
```
Proposed:
```tex
Der Luftdruck fällt, wenn wir aufsteigen. Wäre die Temperatur in jeder Höhe gleich, so ergäben das
```
Reason: ", und wäre …, so …" hides a conditional inside an und-chain.

**F91** · Where: ch00_03.tex:210–212 · Severity: suggestion · Pattern: B
Now:
```tex
Ein
Gas aus schwereren Molekülen oder eine kältere Atmosphäre, mit größerem $M/T$, verliert seinen Druck
mit der Höhe schneller.
```
Proposed:
```tex
In
einem Gas aus schwereren Molekülen oder in einer kälteren Atmosphäre (größeres $M/T$) fällt der Druck
mit der Höhe schneller.
```
Reason: comma insertion ", mit größerem M/T," and "seinen" does not fit "Atmosphäre".

**F92** · Where: ch00_03.tex:246–247 · Severity: suggestion · Pattern: D
Now:
```tex
einen tabellierten Modellwert, in dem sich die Luft mit der Höhe
  abkühlt.
```
Proposed:
```tex
einen tabellierten Modellwert, der die Abkühlung der Luft mit der Höhe
  berücksichtigt.
```
Reason: "ein Modellwert, in dem sich die Luft abkühlt" calques "a model value in which the air cools".

**F93** · Where: ch00_03.tex:260 · Severity: suggestion · Pattern: B
Now:
```tex
wobei $f''$ die zweite Ableitung ist, die Steigung der Steigung, $f'''$ die dritte, und die Auslassungspunkte
```
Proposed:
```tex
wobei $f''$ die zweite Ableitung (die Steigung der Steigung) und $f'''$ die dritte ist und die Auslassungspunkte
```
Reason: the apposition after the verb makes the list "f'' …, die Steigung …, f''' …" hard to parse.

**F94** · Where: ch00_03.tex:283 · Severity: should-fix · Pattern: C
Now:
```tex
Term selbst den Fehler ab, und nehmen wir ihn hinzu, so verbessert sich die Näherung.
```
Proposed:
```tex
Term selbst den Fehler ab. Nehmen wir diesen Term hinzu, so verbessert sich die Näherung.
```
Reason: "ihn" can point to "Term" or "Fehler" (both masculine), and the conditional hides in an und-chain.

**F95** · Where: ch00_03.tex:289–290 · Severity: should-fix · Pattern: A
Now:
```tex
entspricht fast genau der Lücke von \val{s03-qe-gap}, und behalten wir
ihn, $p/p_0\approx1+x+x^2/2=\val{s03-qe-quad}$, so sinkt der Fehler auf \val{s03-qe-quad-pct}\,\%.
```
Proposed:
```tex
entspricht fast genau der Lücke von \val{s03-qe-gap}. Behalten wir
ihn, so ist $p/p_0\approx1+x+x^2/2=\val{s03-qe-quad}$, und der Fehler sinkt auf \val{s03-qe-quad-pct}\,\%.
```
Reason: a formula inserted between the conditional and its "so", inside an und-chain.

**F96** · Where: ch00_03.tex:293 · Severity: suggestion · Pattern: A
Now:
```tex
womit dieser Fehler verglichen wird, und die drei Näherungen
```
Proposed:
```tex
womit dieser Fehler verglichen wird. Die drei Näherungen
```
Reason: two separate statements joined by ", und".

**F97** · Where: ch00_03.tex:309–312 · Severity: should-fix · Pattern: A
Now:
```tex
Die Exponentialfunktion ist selbst eine Näherung,
weil sich die reale Atmosphäre mit der Höhe abkühlt, und bei \SI{\val{s03-h16}}{\metre} ergibt die
US-Standardatmosphäre, die die Abkühlung berücksichtigt, einen Druck, der um \val{s03-ussa16-pct}\,\%
darunter liegt.
```
Proposed:
```tex
Die Exponentialfunktion ist selbst eine Näherung,
weil sich die reale Atmosphäre mit der Höhe abkühlt. Die US-Standardatmosphäre berücksichtigt diese
Abkühlung und ergibt bei \SI{\val{s03-h16}}{\metre} einen Druck, der um \val{s03-ussa16-pct}\,\%
unter dem der Exponentialfunktion liegt.
```
Reason: "die die", two relative clauses and an und-chain; "darunter" loses its referent at the end.

**F98** · Where: ch00_03.tex:312–314 · Severity: should-fix · Pattern: E
Now:
```tex
Rückwärts gelesen, für eine Höhe aus einem Barometer, taugt dieselbe Gerade weit
weniger, weil sich ihr Fehler dann auf die Höhe bezieht, die bei null beginnt, und nicht auf einen
Druck nahe $p_0$.
```
Proposed:
```tex
Lesen wir dieselbe Gerade rückwärts, um eine Höhe aus einem Barometerstand zu bestimmen, so taugt sie weit
weniger: Ihr Fehler bezieht sich dann auf die Höhe, die bei null beginnt, und nicht auf einen
Druck nahe $p_0$.
```
Reason: ", für eine Höhe aus einem Barometer," is an English insertion between two fronted phrases and the verb.

**F99** · Where: ch00_03.tex:316–317 · Severity: suggestion · Pattern: A
Now:
```tex
je nachdem, nach welcher Größe wir sie fragen, und ohne
ihren Gültigkeitsbereich ist sie nicht vollständig.
```
Proposed:
```tex
je nachdem, nach welcher Größe wir sie fragen. Ohne
ihren Gültigkeitsbereich ist sie nicht vollständig.
```
Reason: the closing statement of the section deserves its own sentence.

### ch00_03_practice.tex

**F100** · Where: ch00_03_practice.tex:11–13 · Severity: suggestion · Pattern: B
Now:
```tex
mit dem US-amerikanischen Teelöffel als Maßeinheit,
\SI{\val{s03-p1-Vus}}{\milli\litre}, und mit dem Teelöffel von \SI{\val{s03-p1-Vlab}}{\milli\litre}
einer Nährwertangabe.
```
Proposed:
```tex
mit dem US-amerikanischen Teelöffel als Maßeinheit
(\SI{\val{s03-p1-Vus}}{\milli\litre}) und mit dem Teelöffel einer Nährwertangabe
(\SI{\val{s03-p1-Vlab}}{\milli\litre}).
```
Reason: the first volume trails as an apposition and the second splits "Teelöffel … einer Nährwertangabe".

**F101** · Where: ch00_03_practice.tex:19–20 · Severity: suggestion · Pattern: E
Now:
```tex
Behalten Sie
drei signifikante Stellen nur, um seine Rechnung
```
Proposed:
```tex
Drei signifikante
Stellen behalten Sie nur, um seine Rechnung
```
Reason: "Behalten Sie … nur, um" reads first as an instruction to keep three figures; German fronts the object.

### ch00_03_solutions.tex

**F102** · Where: ch00_03_solutions.tex:29–30 · Severity: suggestion · Pattern: B
Now:
```tex
und \val{s03-br-rate} Atemzüge pro Minute, die Mitte des
Ruhebereichs von \val{s03-br-lo}--\val{s03-br-hi} pro Minute.
```
Proposed:
```tex
und \val{s03-br-rate} Atemzüge pro Minute (die Mitte des
Ruhebereichs von \val{s03-br-lo}--\val{s03-br-hi} pro Minute).
```
Reason: trailing apposition after a plural that does not agree with "ein ruhiger Atemzug … ist".

**F103** · Where: ch00_03_solutions.tex:33–34 · Severity: should-fix · Pattern: B
Now:
```tex
${}=\SI{\val{s03-br-L}}{\litre}$, wobei sich die Minuten wegkürzen, oder
\SI{\val{s03-br-m3}}{\metre\cubed};
```
Proposed:
```tex
${}=\SI{\val{s03-br-L}}{\litre}$ oder
\SI{\val{s03-br-m3}}{\metre\cubed}, wobei sich die Minuten wegkürzen;
```
Reason: ", oder X m³" after the wobei-clause reads as an alternative to the minutes cancelling.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 7 | 7 | 14 |
| B trailing appositions, formulas or values misplaced (§3c) | 11 | 33 | 44 |
| C nested relatives, participle chains, ambiguous pronouns | 13 | 8 | 21 |
| D calques | 3 | 12 | 15 |
| E English information order | 3 | 3 | 6 |
| F same stem twice | 0 | 3 | 3 |
| G nominal style | 0 | 0 | 0 |
| **Total** | **37** | **66** | **103** |

Paragraphs: 156 units (prose blocks of the three sections, the two opener fields, captions, boxes, worked-example
steps, and each practice item and solution counted once; counted by script). 30 contain at least one should-fix:
**19.2 %**. With suggestions, 80 units (51.3 %) carry a flag.

All 103 **Now** strings were checked by script: each occurs exactly once in its file, the flags do not overlap, and
every `\val`, `\SI`, `\ref`, `\term`, `\engl` and math segment of a **Now** reappears in its **Proposed**; no
proposal adds a digit.

Not flagged on purpose: the rule formulas after the verb in the exponent paragraphs of 0.1 and 0.2 ("addieren sich
ihre Exponenten, $10^a\times10^b=10^{a+b}$"), which follow common German mathematical style; "ist, ist" collisions
across a clause boundary; short "die die" relatives whose verb number settles the reading; "Stahlflasche" (term base:
gas cylinder = Gasflasche, OS 2026-11-24); acre, mile and the US Standard Atmosphere (P1, a separate pass); the
"wir"/"Sie" register; locked terms.

## Verdict

Chapter 0 is correct German with clean terminology. To a German professor of physical chemistry it still reads in
about one paragraph in five like a careful translation. The three main faults are values and formulas placed after
the verb or the wrong noun (§3c), ", und" chains around a hidden conditional, and relative or personal pronouns that
can be read as subject or object ("die Einheiten, die diese Konstanten definieren", "die Behandlungen, die sie
ersetzen"). The stiffness clusters in 0.1 (the SI history, units in tables) and in the closing parts of 0.3; the
worked examples, the quick examples and most solutions read naturally.

## For OS

None. Every proposal was checked against `book/src/ch00_*.tex` after judging the German; each keeps all statements,
conditions, signs and numbers. Five rewrites make explicit what the English leaves to word order, and OS may want to
see them: F81 adds the comparison "wie sein Ölfilm" (the English "7 times as thick" compares the soap films with
Rayleigh's film); F97 replaces "darunter" by "unter dem der Exponentialfunktion" (the English "below it"); F2 renders
"with" as "sie arbeitet mit"; F73 adds "einige" before "Gewohnheiten" to front the list; F42 moves the proportionality
of activity and number of nuclei into its own sentence after the question's condition.
