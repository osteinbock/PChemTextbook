# Fluency flags, Chapter 1 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md` (sections A, B (Chapters 0–2), F, G, H, I; later chapters skimmed),
  `translations/de/checks/ch10/fluency_sample_os.md`, `translations/de/agents/decisions_brief_2026-11-24.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch01_opener.tex`,
  `ch01_01.tex` … `ch01_04.tex`, `ch01_01_practice.tex` … `ch01_04_practice.tex`, `ch01_01_solutions.tex` …
  `ch01_04_solutions.tex`; English counterparts in `book/src/`
- Decisions agent: its log shows no edit to `src/ch01*.tex` (Fig. 1.6 is in `strings/ch01_03.py` and was already
  done). No flag touches a passage the decisions settle ("Gasflasche"/"Stahlflasche" are now allowed by decision 2 and
  are not flagged).
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\term` and formula is kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c, §3a); (C) nested relative clauses and participle chains; (D) calques; (E) English information order;
  (F) the same stem or word twice; (G) nominal style; (H) ambiguous pronoun or possessive (role file 0.2).

## Flags

### ch01_opener.tex

**F1** · Where: ch01_opener.tex:4 · Severity: suggestion · Pattern: A
Now:
```tex
wann das ideale Gasgesetz gilt und wann es versagt; Kohlenstoffdioxid bei \SI{\val{s13-co2-T}}{\kelvin} und \SI{\val{s13-co2-pmin}}{\bar} etwa nimmt nur
```
Proposed:
```tex
wann das ideale Gasgesetz gilt und wann es versagt. Kohlenstoffdioxid etwa nimmt bei \SI{\val{s13-co2-T}}{\kelvin} und \SI{\val{s13-co2-pmin}}{\bar} nur
```
Reason: a 50-word sentence; the example reads better as its own sentence, with "etwa" after the subject.

### ch01_01.tex

**F2** · Where: ch01_01.tex:14 · Severity: suggestion · Pattern: A
Now:
```tex
gezählt wird, und sie lässt sich auf Gemische erweitern
```
Proposed:
```tex
gezählt wird. Außerdem lässt sie sich auf Gemische erweitern
```
Reason: two separate statements joined by ", und" into a 40-word sentence.

**F3** · Where: ch01_01.tex:21–22 · Severity: suggestion · Pattern: E
Now:
```tex
verschieden, aber jedes Gas bei niedrigem Druck gehorcht
derselben; sie heißt
```
Proposed:
```tex
verschieden. Bei niedrigem Druck aber gehorcht jedes Gas
derselben Zustandsgleichung; sie heißt
```
Reason: "jedes Gas bei niedrigem Druck gehorcht derselben;" keeps English order and leaves "derselben" without a noun.

**F4** · Where: ch01_01.tex:47 · Severity: suggestion · Pattern: B
Now:
```tex
eine Messgröße, nur so genau bekannt,
```
Proposed:
```tex
eine Messgröße und nur so genau bekannt,
```
Reason: trailing participle apposition; German joins the two predicates.

**F5** · Where: ch01_01.tex:49–50 · Severity: should-fix · Pattern: B
Now:
```tex
Definition fest, und seitdem ist auch $R$ exakt, auf zehn signifikante Stellen
$R=\SI{\val{s11-R-full}}{\joule\per\kelvin\per\mole}$.
```
Proposed:
```tex
Definition fest. Seitdem ist auch $R$ exakt; auf zehn signifikante Stellen ist
$R=\SI{\val{s11-R-full}}{\joule\per\kelvin\per\mole}$.
```
Reason: the value hangs after "exakt," without a verb; a German reader stumbles at "Stellen R=".

**F6** · Where: ch01_01.tex:73–74 · Severity: should-fix · Pattern: B
Now:
```tex
Zwei Größen sind proportional, wenn ihr Verhältnis konstant bleibt, geschrieben $V\propto T$, wobei
man das Zeichen $\propto$ als „ist proportional zu“ liest.
```
Proposed:
```tex
Zwei Größen sind proportional, wenn ihr Verhältnis konstant bleibt; man schreibt $V\propto T$ und
liest das Zeichen $\propto$ als „ist proportional zu“.
```
Reason: ", geschrieben V∝T, wobei" renders the English participle "written"; German says "man schreibt".

**F7** · Where: ch01_01.tex:75 · Severity: suggestion · Pattern: A
Now:
```tex
durch den Ursprung; die doppelte Temperatur ergibt
```
Proposed:
```tex
durch den Ursprung. Die doppelte Temperatur ergibt
```
Reason: four clauses in one sentence; the consequences start a new one.

**F8** · Where: ch01_01.tex:94 · Severity: suggestion · Pattern: H
Now:
```tex
kennzeichnet. Es hängt nur von
```
Proposed:
```tex
kennzeichnet. Dieses molare Volumen hängt nur von
```
Reason: "Es" can point to "des idealen Gases", the nearest neuter noun, instead of the molar volume.

**F9** · Where: ch01_01.tex:110 · Severity: suggestion · Pattern: B
Now:
```tex
Helium enthält, alle drei als Schutzgase beim Schweißen gebräuchlich.
```
Proposed:
```tex
Helium enthält; alle drei sind als Schutzgase beim Schweißen gebräuchlich.
```
Reason: verbless trailing apposition from English.

**F10** · Where: ch01_01.tex:135 · Severity: should-fix · Pattern: B
Now:
```tex
über der molaren Masse von Argon, ein Unterschied, der daher rührt, dass Argon
```
Proposed:
```tex
über der molaren Masse von Argon. Der Unterschied rührt daher, dass Argon
```
Reason: the ", ein Unterschied, der …" apposition the role file names.

**F11** · Where: ch01_01.tex:146 · Severity: suggestion · Pattern: A
Now:
```tex
die es berührt, und die Kraft auf ein Stück Wand
```
Proposed:
```tex
die es berührt. Die Kraft auf ein Stück Wand
```
Reason: an observation and a definition joined by ", und"; the definition deserves its own sentence.

**F12** · Where: ch01_01.tex:150 · Severity: should-fix · Pattern: B
Now:
```tex
($1\ \mathrm{Pa}=1\ \mathrm{N\,m^{-2}}$), eine kleine Einheit für Gasdrücke; dieses Buch verwendet
```
Proposed:
```tex
($1\ \mathrm{Pa}=1\ \mathrm{N\,m^{-2}}$). Für Gasdrücke ist das eine kleine Einheit; dieses Buch verwendet
```
Reason: two stacked appositions after "Pascal"; the second is a judgment and needs a verb.

**F13** · Where: ch01_01.tex:152 · Severity: suggestion · Pattern: D
Now:
```tex
Druck, und auch die Temperatur, aus der Bewegung
```
Proposed:
```tex
Druck und auch die Temperatur aus der Bewegung
```
Reason: the English commas around "and temperature too" break the German object.

**F14** · Where: ch01_01.tex:156 · Severity: suggestion · Pattern: B
Now:
```tex
\val{s11-atm-pa}~Pa definiert ist, also \SI{\val{s11-atm-bar}}{\bar}.
```
Proposed:
```tex
\val{s11-atm-pa}~Pa (also \SI{\val{s11-atm-bar}}{\bar}) definiert ist.
```
Reason: the bar value belongs to the definition, not after the verb (§3c).

**F15** · Where: ch01_01.tex:157–158 · Severity: should-fix · Pattern: B
Now:
```tex
über jedem Quadratmeter Boden, einer Masse von
\val{s11-air-column}~Tonnen.
```
Proposed:
```tex
über jedem Quadratmeter Boden; diese Luft hat eine Masse von
\val{s11-air-column}~Tonnen.
```
Reason: the dative apposition "einer Masse von" after "Boden" makes a weight equal a mass and reads as translated.

**F16** · Where: ch01_01.tex:182 · Severity: suggestion · Pattern: E
Now:
```tex
Eine Flüssigkeitssäule drückt auf dieselbe Weise, durch ihr Gewicht, auf ihre Grundfläche.
```
Proposed:
```tex
Ebenso drückt eine Flüssigkeitssäule durch ihr Gewicht auf ihre Grundfläche.
```
Reason: English comma insertion ", by its weight," splits the German verb phrase.

**F17** · Where: ch01_01.tex:192 · Severity: suggestion · Pattern: A
Now:
```tex
steht umgekehrt in einer Schale mit Quecksilber, und das Quecksilber sinkt, bis
```
Proposed:
```tex
steht umgekehrt in einer Schale mit Quecksilber. Das Quecksilber im Rohr sinkt, bis
```
Reason: setup and process in one 50-word sentence; "im Rohr" says which mercury sinks.

**F18** · Where: ch01_01.tex:196–197 · Severity: suggestion · Pattern: D
Now:
```tex
während Wasser, mit
\SI{\val{s11-w-rho}}{\kilo\gram\per\cubic\metre}, ein Rohr von
```
Proposed:
```tex
während Wasser mit seiner Dichte von
\SI{\val{s11-w-rho}}{\kilo\gram\per\cubic\metre} ein Rohr von
```
Reason: ", mit 997 kg m⁻³," renders English "at"; German names the quantity.

**F19** · Where: ch01_01.tex:198–199 · Severity: suggestion · Pattern: F
Now:
```tex
als Höhen einer Quecksilbersäule angegeben, in
Millimetern Quecksilbersäule (mmHg), der Einheit der Blutdruckmessung.
```
Proposed:
```tex
als Höhe einer Quecksilbersäule angegeben, in
Millimetern (mmHg); in dieser Einheit wird der Blutdruck gemessen.
```
Reason: "Quecksilbersäule" twice in one clause, then a trailing apposition.

**F20** · Where: ch01_01.tex:201 · Severity: suggestion · Pattern: B
Now:
```tex
1~Torr gleich \val{s11-torr-pa}~Pa ist, nahe an 1~mmHg.
```
Proposed:
```tex
1~Torr gleich \val{s11-torr-pa}~Pa ist und damit nahezu 1~mmHg entspricht.
```
Reason: ", nahe an 1 mmHg" is a verbless English tail.

**F21** · Where: ch01_01.tex:209–213 · Severity: suggestion · Pattern: E
Now:
```tex
Ihre drei
gebräuchlichen Werte, \SI{\val{s11-R}}{\joule\per\kelvin\per\mole};
\SI{\val{s11-R-lbar}}{\litre\bar\per\kelvin\per\mole} und
$\val{s11-R-latm}\ \mathrm{L\,atm\,K^{-1}\,mol^{-1}}$, sind eine Konstante in verschiedenen
Einheiten.
```
Proposed:
```tex
Ihre drei
gebräuchlichen Werte sind eine Konstante in verschiedenen Einheiten:
\SI{\val{s11-R}}{\joule\per\kelvin\per\mole};
\SI{\val{s11-R-lbar}}{\litre\bar\per\kelvin\per\mole} und
$\val{s11-R-latm}\ \mathrm{L\,atm\,K^{-1}\,mol^{-1}}$.
```
Reason: the verb waits behind three values with units; statement first, list after the colon.

**F22** · Where: ch01_01.tex:227 · Severity: suggestion · Pattern: A
Now:
```tex
Temperatur reagieren, und sie zeigen auch, wo
```
Proposed:
```tex
Temperatur reagieren. Außerdem zeigen sie, wo
```
Reason: two separate claims in one sentence.

**F23** · Where: ch01_01.tex:228–230 · Severity: should-fix · Pattern: E
Now:
```tex
von Stickstoff bei drei festen
Drücken zwischen \SI{\val{s11-fig-thmin}}{\degreeCelsius} und
\SI{\val{s11-fig-thmax}}{\degreeCelsius}.
```
Proposed:
```tex
von Stickstoff zwischen
\SI{\val{s11-fig-thmin}}{\degreeCelsius} und
\SI{\val{s11-fig-thmax}}{\degreeCelsius} bei drei festen Drücken.
```
Reason: "Drücken zwischen … °C und … °C" reads as pressures between two temperatures.

**F24** · Where: ch01_01.tex:254–255 · Severity: should-fix · Pattern: A
Now:
```tex
gemessen, und auf dieser Skala liegt der Tripelpunkt des Wassers, an dem Eis, flüssiges Wasser und
Wasserdampf nebeneinander bestehen, bei \SI{\val{s11-Ttp}}{\kelvin}.
```
Proposed:
```tex
gemessen. Auf dieser Skala liegt der Tripelpunkt des Wassers bei \SI{\val{s11-Ttp}}{\kelvin}; an ihm bestehen Eis,
flüssiges Wasser und Wasserdampf nebeneinander.
```
Reason: ", und" chain plus a relative clause that pushes the value to the end, after its noun.

**F25** · Where: ch01_01.tex:265 · Severity: suggestion · Pattern: B
Now:
```tex
die am Ursprung vorbeigeht, linear, aber nicht proportional.
```
Proposed:
```tex
die am Ursprung vorbeigeht: Der Zusammenhang ist linear, aber nicht proportional.
```
Reason: verbless trailing adjectives after a relative clause.

**F26** · Where: ch01_01.tex:273 · Severity: suggestion · Pattern: A
Now:
```tex
um den Faktor \val{s11-mc-ratio}, das Volumen wächst also nur um
```
Proposed:
```tex
also um den Faktor \val{s11-mc-ratio}; das Volumen wächst daher nur um
```
Reason: comma splice with a dangling "um den Faktor"; "also" moves to tie the factor to the temperatures.

**F27** · Where: ch01_01.tex:274 · Severity: should-fix · Pattern: B
Now:
```tex
muss sich $T$ verdoppeln, auf \SI{\val{s11-mc-T1x2}}{\kelvin}, das sind
```
Proposed:
```tex
muss sich $T$ auf \SI{\val{s11-mc-T1x2}}{\kelvin} verdoppeln, das sind
```
Reason: the target value is pushed after the verb (§3c).

**F28** · Where: ch01_01.tex:289 · Severity: suggestion · Pattern: H
Now:
```tex
der seinem Stoffmengenanteil entspricht,
```
Proposed:
```tex
der dem Stoffmengenanteil von B entspricht,
```
Reason: "seinem" can point to "Partialdruck" or "Gesamtdrucks" (masculine) instead of the component B.

**F29** · Where: ch01_01.tex:294 · Severity: suggestion · Pattern: F
Now:
```tex
Weil die Stoffmengenanteile zusammen 1 ergeben, ergeben die Partialdrücke
```
Proposed:
```tex
Weil sich die Stoffmengenanteile zu 1 addieren, ergeben die Partialdrücke
```
Reason: "ergeben, ergeben" back to back.

**F30** · Where: ch01_01.tex:317 · Severity: should-fix · Pattern: H
Now:
```tex
\val{s11-air-no-pct}\,\% ihrer Stoffmenge und damit auch ihres Drucks aus.
```
Proposed:
```tex
\val{s11-air-no-pct}\,\% der Stoffmenge und damit auch des Drucks der Atmosphäre aus.
```
Reason: with the plural subject "Stickstoff und Sauerstoff", "ihrer Stoffmenge" reads as their own amount.

**F31** · Where: ch01_01.tex:319–320 · Severity: should-fix · Pattern: D
Now:
```tex
bei, und es ist der Sauerstoffpartialdruck, nicht der
Gesamtdruck, der den Sauerstoff aus der Lunge ins Blut treibt.
```
Proposed:
```tex
bei. Den Sauerstoff aus der Lunge ins Blut treibt der Sauerstoffpartialdruck, nicht der
Gesamtdruck.
```
Reason: the English cleft "it is … that" plus ", und" chain; German puts the known first and the new last.

**F32** · Where: ch01_01.tex:351–352 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s11-ev-po2}}{\bar}$, nur
\val{s11-ev-pct}\,\% der
```
Proposed:
```tex
${}=\SI{\val{s11-ev-po2}}{\bar}$. Das sind nur
\val{s11-ev-pct}\,\% der
```
Reason: a verbless comparison appended to a result.

**F33** · Where: ch01_01.tex:361 · Severity: suggestion · Pattern: B
Now:
```tex
auf die es für die Chemie ankommt, den Partialdruck
```
Proposed:
```tex
auf die es für die Chemie ankommt: den Partialdruck
```
Reason: trailing accusative apposition after a relative clause; a colon announces it.

### ch01_02.tex

**F34** · Where: ch01_02.tex:20 · Severity: suggestion · Pattern: A
Now:
```tex
zusammenstoßen, und die Zahlen sind verblüffend.
```
Proposed:
```tex
zusammenstoßen. Die Zahlen sind verblüffend.
```
Reason: the short verdict reads better on its own (voice: short sentences as a turn).

**F35** · Where: ch01_02.tex:24–25 · Severity: suggestion · Pattern: B
Now:
```tex
zurück, rund
\val{s12-n2-lam-over-d} Moleküldurchmesser.
```
Proposed:
```tex
zurück, das sind rund
\val{s12-n2-lam-over-d} Moleküldurchmesser.
```
Reason: value after the separable verb particle without a verb of its own.

**F36** · Where: ch01_02.tex:45 · Severity: suggestion · Pattern: D
Now:
```tex
außer während der Stöße, die kurz sind.
```
Proposed:
```tex
außer während der kurzen Stöße.
```
Reason: the relative clause renders English "which are brief"; German uses the adjective.

**F37** · Where: ch01_02.tex:101 · Severity: suggestion · Pattern: A
Now:
```tex
Gl.~\ref{eq-ch01-spd-pressure} drückt ihn durch die Molekülbewegung aus.
```
Proposed:
```tex
Gl.~\ref{eq-ch01-spd-pressure} dagegen durch die Molekülbewegung.
```
Reason: comma splice of two full main clauses with the same verb; German contrasts with "dagegen".

**F38** · Where: ch01_02.tex:132 · Severity: suggestion · Pattern: A
Now:
```tex
$\langle v^2\rangle=3k_\mathrm{B}T/m$, und multiplizieren wir
```
Proposed:
```tex
$\langle v^2\rangle=3k_\mathrm{B}T/m$. Multiplizieren wir
```
Reason: a statement and a conditional "multiplizieren wir …, so" in one 45-word sentence.

**F39** · Where: ch01_02.tex:149 · Severity: should-fix · Pattern: H
Now:
```tex
der mittleren Geschwindigkeit seiner Moleküle proportional, und die Proportionalität
```
Proposed:
```tex
der mittleren Geschwindigkeit der Gasmoleküle proportional. Die Proportionalität
```
Reason: "seiner" has no masculine or neuter antecedent except "Loch" ("die Gasmenge" is feminine); plus a long ", und" chain.

**F40** · Where: ch01_02.tex:184–186 · Severity: should-fix · Pattern: B
Now:
```tex
Ein Mittelwert gewichtet jede
Geschwindigkeit mit dem Anteil der Moleküle, die sie haben,
$\langle v\rangle=\int_0^\infty vf(v)\,\mathrm{d}v$, so wie
```
Proposed:
```tex
Ein Mittelwert wie
$\langle v\rangle=\int_0^\infty vf(v)\,\mathrm{d}v$ gewichtet jede
Geschwindigkeit mit dem Anteil der Moleküle, die sie haben, so wie
```
Reason: the formula identifies the mean but stands after the verb of the relative clause (§3c).

**F41** · Where: ch01_02.tex:204 · Severity: suggestion · Pattern: B
Now:
```tex
deren Fläche, $4\pi v^2$, mit
```
Proposed:
```tex
deren Fläche $4\pi v^2$ mit
```
Reason: the English commas around the formula; German sets it directly after its noun (§3c).

**F42** · Where: ch01_02.tex:213 · Severity: suggestion · Pattern: B
Now:
```tex
$x$ gegen 0, auf \val{s12-exp1} bei $x=1$ und \val{s12-exp4} bei $x=4$.
```
Proposed:
```tex
$x$ gegen 0: auf \val{s12-exp1} bei $x=1$ und auf \val{s12-exp4} bei $x=4$.
```
Reason: values trail after the verb; a colon and a second "auf" make the list readable.

**F43** · Where: ch01_02.tex:250–251 · Severity: should-fix · Pattern: A
Now:
```tex
\val{s12-fig-ratio}, und Vorgänge, die schnelle Moleküle brauchen, etwa Reaktionen, die nur bei
energiereichen Stößen ablaufen, reagieren stark auf Erwärmung.
```
Proposed:
```tex
\val{s12-fig-ratio}. Vorgänge, die schnelle Moleküle brauchen, reagieren stark auf Erwärmung, etwa
Reaktionen, die nur bei energiereichen Stößen ablaufen.
```
Reason: ", und" chain with two relative clauses and an inserted example before the verb.

**F44** · Where: ch01_02.tex:259–260 · Severity: should-fix · Pattern: B
Now:
```tex
schneller als die mittlere Geschwindigkeit bei
\SI{\val{s12-Thot}}{\kelvin}, \SI{\val{s12-mc-vmean-hot}}{\metre\per\second}.
```
Proposed:
```tex
schneller als die mittlere Geschwindigkeit von
\SI{\val{s12-mc-vmean-hot}}{\metre\per\second} bei \SI{\val{s12-Thot}}{\kelvin}.
```
Reason: two quantities side by side with only a comma ("… K, … m/s"; §3a); the speed belongs to its noun.

**F45** · Where: ch01_02.tex:268 · Severity: suggestion · Pattern: E
Now:
```tex
Geschwindigkeit, und drei typische Geschwindigkeiten sind gebräuchlich.
```
Proposed:
```tex
Geschwindigkeit; gebräuchlich sind drei typische Geschwindigkeiten.
```
Reason: theme–rheme: the new information (three speeds) goes last.

**F46** · Where: ch01_02.tex:291–293 · Severity: should-fix · Pattern: B
Now:
```tex
Die \term{mittlere Geschwindigkeit} $\langle v\rangle$ ist der Mittelwert der Geschwindigkeit über
die Verteilung von Gl.~\ref{eq-ch01-spd-mb}, $\langle v\rangle=\int_0^\infty vf(v)\,\mathrm{d}v$,
und das Integral ergibt
```
Proposed:
```tex
Die \term{mittlere Geschwindigkeit} $\langle v\rangle=\int_0^\infty vf(v)\,\mathrm{d}v$ ist der Mittelwert der Geschwindigkeit über
die Verteilung von Gl.~\ref{eq-ch01-spd-mb}; das Integral ergibt
```
Reason: equation number and formula only a comma apart ("Gl. 1.20, ⟨v⟩=…", §3a); the formula belongs to the term.

**F47** · Where: ch01_02.tex:309 · Severity: suggestion · Pattern: A
Now:
```tex
nach oben zieht, und die quadratisch gemittelte Geschwindigkeit liegt
```
Proposed:
```tex
nach oben zieht. Die quadratisch gemittelte Geschwindigkeit liegt
```
Reason: two "weil" sentences joined by ", und" into 40 words.

**F48** · Where: ch01_02.tex:312–315 · Severity: should-fix · Pattern: B
Now:
```tex
Alle drei sind proportional zu $(T/M)^{1/2}$; die
mittlere Geschwindigkeit von Helium bei \SI{\val{s12-T}}{\kelvin},
\SI{\val{s12-he-vmean}}{\metre\per\second}, übertrifft die von Kohlenstoffdioxid,
\SI{\val{s12-co2-vmean}}{\metre\per\second}, daher um den Faktor \val{s12-he-co2-ratio}.
```
Proposed:
```tex
Alle drei sind proportional zu $(T/M)^{1/2}$; bei \SI{\val{s12-T}}{\kelvin} übertrifft die
mittlere Geschwindigkeit von Helium (\SI{\val{s12-he-vmean}}{\metre\per\second}) die von
Kohlenstoffdioxid (\SI{\val{s12-co2-vmean}}{\metre\per\second}) daher um den Faktor \val{s12-he-co2-ratio}.
```
Reason: two values in comma appositions ("bei 300 K, 475 m/s,"), one of them next to another value.

**F49** · Where: ch01_02.tex:348 · Severity: suggestion · Pattern: H
Now:
```tex
$(N/V)\sigma v_\mathrm{rel}\Delta t$ von ihnen.
```
Proposed:
```tex
$(N/V)\sigma v_\mathrm{rel}\Delta t$ der anderen Moleküle.
```
Reason: "von ihnen" refers back over three sentences to "die anderen".

**F50** · Where: ch01_02.tex:383 · Severity: suggestion · Pattern: B
Now:
```tex
sich im rechten Winkel kreuzen, auf halbem Weg zwischen frontalem Zusammentreffen und Überholen.
```
Proposed:
```tex
sich im rechten Winkel kreuzen; dieser Fall liegt auf halbem Weg zwischen frontalem Zusammentreffen und Überholen.
```
Reason: a verbless phrase dangling after the relative clause.

**F51** · Where: ch01_02.tex:389–391 · Severity: should-fix · Pattern: B
Now:
```tex
Zwischen zwei Stößen fliegt ein Molekül im Mittel während der Zeit $1/z$ mit $\langle v\rangle$;
die mittlere Strecke, die es zurücklegt, die \term{mittlere freie Weglänge}, ist also
$\lambda=\langle v\rangle/z$.
```
Proposed:
```tex
Zwischen zwei Stößen fliegt ein Molekül im Mittel während der Zeit $1/z$ mit der Geschwindigkeit $\langle v\rangle$.
Die mittlere Strecke, die es dabei zurücklegt, heißt \term{mittlere freie Weglänge}; sie ist also
$\lambda=\langle v\rangle/z$.
```
Reason: "mit ⟨v⟩" without a noun, then a relative clause and an apposition before the verb.

**F52** · Where: ch01_02.tex:403 · Severity: suggestion · Pattern: H
Now:
```tex
fliegen. Sie hängen daher von diesem Modell ab
```
Proposed:
```tex
fliegen. Die Durchmesser hängen daher von diesem Modell ab
```
Reason: sentence-initial "Sie" after "seine Moleküle" can point to the molecules (or read as the formal "Sie").

**F53** · Where: ch01_02.tex:404–405 · Severity: suggestion · Pattern: B
Now:
```tex
der Moleküldurchmesser, von etwa \val{s12-tab-lod-min} Durchmessern für Kohlenstoffdioxid bis
\val{s12-tab-lod-max} für Helium.
```
Proposed:
```tex
der Moleküldurchmesser; die Weglänge reicht von etwa \val{s12-tab-lod-min} Durchmessern für Kohlenstoffdioxid bis
zu \val{s12-tab-lod-max} für Helium.
```
Reason: the range hangs after the verb of the "dass" clause.

**F54** · Where: ch01_02.tex:493 · Severity: should-fix · Pattern: B
Now:
```tex
hängen beide von der Teilchendichte ab, $N/V=p/(k_\mathrm{B}T)$.
```
Proposed:
```tex
hängen beide von der Teilchendichte $N/V=p/(k_\mathrm{B}T)$ ab.
```
Reason: the formula identifies the noun and stands after the verb particle (§3c).

**F55** · Where: ch01_02.tex:494 · Severity: suggestion · Pattern: A
Now:
```tex
wie $1/p$, und in einer
```
Proposed:
```tex
wie $1/p$. In einer
```
Reason: a rule and an example with its own relative clause in one 45-word sentence.

**F56** · Where: ch01_02.tex:500 · Severity: suggestion · Pattern: F
Now:
```tex
wächst, also proportional zu $T^{1/2}$.
```
Proposed:
```tex
wächst, das heißt proportional zu $T^{1/2}$.
```
Reason: "also" twice in one sentence with different meanings ("therefore", "that is").

**F57** · Where: ch01_02.tex:501 · Severity: suggestion · Pattern: H
Now:
```tex
sondern weil sie sie früher erreichen.
```
Proposed:
```tex
sondern weil sie diese früher erreichen.
```
Reason: "sie sie" makes the reader sort out subject and object.

### ch01_03.tex

**F58** · Where: ch01_03.tex:11–14 · Severity: should-fix · Pattern: A
Now:
```tex
liefert
er Koeffizienten, die die Wirkung dieser Kräfte enthalten, und der erste dieser Koeffizienten
verschwindet bei einer bestimmten Temperatur, der Boyle-Temperatur, bei der sich Anziehung und
Abstoßung bei niedrigem Druck aufheben.
```
Proposed:
```tex
liefert
er Koeffizienten, in denen die Wirkung dieser Kräfte steckt. Der erste dieser Koeffizienten
verschwindet bei einer bestimmten Temperatur, der Boyle-Temperatur; bei ihr heben sich Anziehung und
Abstoßung bei niedrigem Druck auf.
```
Reason: "die die", a ", und" chain, an apposition and a further relative clause in one 50-word sentence.

**F59** · Where: ch01_03.tex:66 · Severity: should-fix · Pattern: H
Now:
```tex
ihre Energie; sie stammt von den Dispersionskräften
```
Proposed:
```tex
ihre Energie; die Anziehung stammt von den Dispersionskräften
```
Reason: "sie" can be "Energie" or "Anziehung"; the nearer noun is the wrong one.

**F60** · Where: ch01_03.tex:122–124 · Severity: suggestion · Pattern: B
Now:
```tex
Ihre Koeffizienten $B$ und $C$, der zweite und der dritte
\term{Virialkoeffizient} (die führende 1 zählt als erster), hängen vom Gas und von der Temperatur
ab,
```
Proposed:
```tex
Ihre Koeffizienten $B$ und $C$ heißen zweiter und dritter
\term{Virialkoeffizient} (die führende 1 zählt als erster). Beide hängen vom Gas und von der Temperatur
ab,
```
Reason: an apposition with a parenthesis between subject and verb; the definition gets its own verb.

**F61** · Where: ch01_03.tex:133–135 · Severity: should-fix · Pattern: B
Now:
```tex
Für $x=\val{s13-geo-x}$ ist die Funktion gleich
\val{s13-geo-exact}, während zwei Terme \val{s13-geo-two} und drei \val{s13-geo-three} ergeben, mit
Fehlern von \val{s13-geo-err2}\,\% und \val{s13-geo-err3}\,\%.
```
Proposed:
```tex
Für $x=\val{s13-geo-x}$ ist die Funktion gleich
\val{s13-geo-exact}; zwei Terme ergeben \val{s13-geo-two} (Fehler \val{s13-geo-err2}\,\%), drei Terme
\val{s13-geo-three} (Fehler \val{s13-geo-err3}\,\%).
```
Reason: "drei 1,24" reads as a number pair (§3a), and the errors trail after the verb, away from their values.

**F62** · Where: ch01_03.tex:237–238 · Severity: suggestion · Pattern: B
Now:
```tex
mit der nach $B'$ abgebrochenen Druckform der
Virialentwicklung, $Z\approx1+B'p$, und dem zweiten
```
Proposed:
```tex
mit der nach $B'$ abgebrochenen Druckform $Z\approx1+B'p$ der
Virialentwicklung und dem zweiten
```
Reason: the formula names the "Druckform", so it stands after that noun (§3c, OS's "dem Umfang 2πr eines Rings").

**F63** · Where: ch01_03.tex:253 · Severity: suggestion · Pattern: B
Now:
```tex
Realgasfaktor, \val{s13-ex-Zm}, ergibt
```
Proposed:
```tex
Realgasfaktor $Z=\val{s13-ex-Zm}$ ergibt
```
Reason: comma apposition of a bare value; German writes the value with its symbol at the noun.

**F64** · Where: ch01_03.tex:262–264 · Severity: should-fix · Pattern: C
Now:
```tex
Fahrzeuge,
die mit Erdgas, das überwiegend aus Methan besteht, oder mit Wasserstoff für Brennstoffzellen
fahren, speichern ihren Kraftstoff unter hohem Druck, wo das ideale Gasgesetz die Stoffmenge des einen Gases unterschätzt und die des anderen überschätzt.
```
Proposed:
```tex
Fahrzeuge,
die mit Erdgas (überwiegend Methan) oder mit Wasserstoff für Brennstoffzellen
fahren, speichern ihren Kraftstoff unter hohem Druck. Bei solchen Drücken unterschätzt das ideale Gasgesetz die Stoffmenge des einen Gases und überschätzt die des anderen.
```
Reason: a relative clause nested in a relative clause before the main verb, then a "wo" clause; 45 words.

**F65** · Where: ch01_03.tex:300 · Severity: suggestion · Pattern: F
Now:
```tex
bei derselben Temperatur bei \SI{\val{s13-pnear}}{\bar}
```
Proposed:
```tex
bei derselben Temperatur und \SI{\val{s13-pnear}}{\bar}
```
Reason: "bei … bei" back to back.

### ch01_04.tex

**F66** · Where: ch01_04.tex:4 · Severity: suggestion · Pattern: C
Now:
```tex
die Van-der-Waals-Gleichung, die eine kritische Temperatur vorhersagt, oberhalb derer
```
Proposed:
```tex
die Van-der-Waals-Gleichung. Sie sagt eine kritische Temperatur voraus, oberhalb derer
```
Reason: relative clause inside relative clause in the key idea; the prediction is the point and gets a main clause.

**F67** · Where: ch01_04.tex:9–10 · Severity: suggestion · Pattern: B
Now:
```tex
Der Unterschied liegt in der kritischen Temperatur, \SI{\val{s14-co2-Tc}}{\kelvin} für
Kohlenstoffdioxid und \SI{\val{s14-n2-Tc}}{\kelvin} für Stickstoff, denn
```
Proposed:
```tex
Der Unterschied liegt in der kritischen Temperatur (\SI{\val{s14-co2-Tc}}{\kelvin} für
Kohlenstoffdioxid, \SI{\val{s14-n2-Tc}}{\kelvin} für Stickstoff), denn
```
Reason: the values in a comma apposition delay the "denn" clause; parentheses at the noun (§3c).

**F68** · Where: ch01_04.tex:15–16 · Severity: suggestion · Pattern: B
Now:
```tex
die sogar besser gilt als die Gleichung selbst, nämlich dass sich
Gase beim selben Bruchteil ihrer kritischen Temperatur und ihres kritischen Drucks gleich verhalten.
```
Proposed:
```tex
die sogar besser gilt als die Gleichung selbst: Gase verhalten sich
beim selben Bruchteil ihrer kritischen Temperatur und ihres kritischen Drucks gleich.
```
Reason: ", nämlich dass" tail renders "namely that"; the rule reads better as a sentence after a colon.

**F69** · Where: ch01_04.tex:32–34 · Severity: should-fix · Pattern: A
Now:
```tex
Der Zug zurück ins Innere, und mit ihm der Anteil
der zurückgehaltenen Moleküle, wächst proportional zur Stoffmengendichte $n/V$, und ebenso die Zahl
der Moleküle, die sich der Wand nähern.
```
Proposed:
```tex
Der Zug zurück ins Innere wächst proportional zur Stoffmengendichte $n/V$ und mit ihm der Anteil
der zurückgehaltenen Moleküle; ebenso wächst die Zahl
der Moleküle, die sich der Wand nähern.
```
Reason: an English comma insertion between subject and verb, then a verbless ", und ebenso" tail.

**F70** · Where: ch01_04.tex:69–70 · Severity: suggestion · Pattern: H
Now:
```tex
so erhalten wir den Realgasfaktor, und Teilen von Zähler und Nenner des ersten Bruchs
durch $\Vm$ bringt ihn in eine Form, die wir entwickeln können,
```
Proposed:
```tex
so erhalten wir den Realgasfaktor. Teilen wir Zähler und Nenner des ersten Bruchs
durch $\Vm$, so entsteht eine Form, die wir entwickeln können,
```
Reason: "ihn" can be "Realgasfaktor" or "Bruch"; also nominal "Teilen von … bringt".

**F71** · Where: ch01_04.tex:87–88 · Severity: should-fix · Pattern: B
Now:
```tex
Beide halten sich
bei der Boyle-Temperatur die Waage, $T_\mathrm{B}=a/(Rb)$.
```
Proposed:
```tex
Beide halten sich
bei der Boyle-Temperatur $T_\mathrm{B}=a/(Rb)$ die Waage.
```
Reason: the formula identifies the Boyle temperature and stands after the verb phrase (§3c).

**F72** · Where: ch01_04.tex:97–98 · Severity: should-fix · Pattern: A
Now:
```tex
ähnlich wie die Hyperbel eines idealen Gases, aber bei kleinem Volumen steiler, wo der
erste Term über alle Grenzen wächst, wenn sich $\Vm$ dem Wert $b$ nähert.
```
Proposed:
```tex
ähnlich wie die Hyperbel eines idealen Gases. Bei kleinem Volumen fällt er aber steiler; dort
wächst der erste Term über alle Grenzen, wenn sich $\Vm$ dem Wert $b$ nähert.
```
Reason: three trailing additions after the verb ("ähnlich wie …, aber … steiler, wo …, wenn …").

**F73** · Where: ch01_04.tex:121–122 · Severity: should-fix · Pattern: B
Now:
```tex
bis er den gemessenen Dampfdruck erreicht,
\SI{\val{s14-co2-psatlow}}{\bar}, und bleibt
```
Proposed:
```tex
bis er den gemessenen Dampfdruck von
\SI{\val{s14-co2-psatlow}}{\bar} erreicht, und bleibt
```
Reason: the value is pushed after the verb of the "bis" clause (§3c).

**F74** · Where: ch01_04.tex:125–126 · Severity: should-fix · Pattern: B
Now:
```tex
dorthin, wo sie von der Schleife oberhalb und unterhalb gleich große Flächen abschneidet, bei
\SI{\val{s14-loop-peq}}{\bar}, deutlich über dem gemessenen Dampfdruck.
```
Proposed:
```tex
dorthin, wo die Linie von der Schleife oberhalb und unterhalb gleich große Flächen abschneidet: bei
\SI{\val{s14-loop-peq}}{\bar}, deutlich über dem gemessenen Dampfdruck.
```
Reason: "sie" can be "Gleichung" or "Linie"; the location trails after the verb without a link.

**F75** · Where: ch01_04.tex:129–130 · Severity: should-fix · Pattern: C
Now:
```tex
Bei einer bestimmten Temperatur, der der durchgezogenen Kurve in
Abbildung~\ref{fig-ch01-vdw-isotherms}, verschmelzen sie
```
Proposed:
```tex
Bei der Temperatur der durchgezogenen Kurve in
Abbildung~\ref{fig-ch01-vdw-isotherms} verschmelzen sie
```
Reason: "der der" apposition renders "that of"; German names the temperature directly.

**F76** · Where: ch01_04.tex:188 · Severity: should-fix · Pattern: A
Now:
```tex
verflüssigt kein Druck das Helium, und Heike Kamerlingh Onnes verflüssigte es zum ersten Mal 1908
```
Proposed:
```tex
verflüssigt kein Druck das Helium. Heike Kamerlingh Onnes verflüssigte es zum ersten Mal 1908
```
Reason: a physical statement and a historical story joined by ", und" into a 50-word sentence.

**F77** · Where: ch01_04.tex:310–311 · Severity: should-fix · Pattern: H
Now:
```tex
Das kritische Volumen, das bei der Festlegung von $a$ und $b$ keine Rolle spielte, prüft nun die
Gleichung.
```
Proposed:
```tex
Mit dem kritischen Volumen, das bei der Festlegung von $a$ und $b$ keine Rolle spielte, lässt sich
nun die Gleichung prüfen.
```
Reason: "Das kritische Volumen … prüft nun die Gleichung" can be read with either noun as subject.

**F78** · Where: ch01_04.tex:333–334 · Severity: suggestion · Pattern: F
Now:
```tex
so wird aus der
Gleichung eine kubische Gleichung,
```
Proposed:
```tex
so erhalten wir
eine kubische Gleichung,
```
Reason: "aus der Gleichung eine … Gleichung".

**F79** · Where: ch01_04.tex:384–385 · Severity: suggestion · Pattern: B
Now:
```tex
konvergiert gegen $\Vm=\SI{\val{s14-ex-Vm}}{\litre\per\mole}$, die einzige
reelle Nullstelle, weil
```
Proposed:
```tex
konvergiert gegen $\Vm=\SI{\val{s14-ex-Vm}}{\litre\per\mole}$. Das ist die einzige
reelle Nullstelle, weil
```
Reason: an apposition carrying its own "weil" clause after a result.

**F80** · Where: ch01_04.tex:446–447 · Severity: suggestion · Pattern: B
Now:
```tex
denselben Wert $Z_\mathrm{c}$
haben, wie alle Van-der-Waals-Gase.
```
Proposed:
```tex
denselben Wert $Z_\mathrm{c}$
haben; für alle Van-der-Waals-Gase trifft das zu.
```
Reason: ", wie alle Van-der-Waals-Gase" renders "as all van der Waals gases do" and can be read as a comparison.

**F81** · Where: ch01_04.tex:452–454 · Severity: should-fix · Pattern: A
Now:
```tex
Die Prüfung muss aus Messungen kommen, und
Abbildung~\ref{fig-ch01-vdw-corresponding} zeigt die Realgasfaktoren von vier Gasen, aus
Referenz-Zustandsgleichungen, die an Messdaten angepasst sind, bei zwei reduzierten Temperaturen.
```
Proposed:
```tex
Die Prüfung muss aus Messungen kommen.
Abbildung~\ref{fig-ch01-vdw-corresponding} zeigt die Realgasfaktoren von vier Gasen bei zwei reduzierten Temperaturen,
berechnet aus Referenz-Zustandsgleichungen, die an Messdaten angepasst sind.
```
Reason: ", und" chain plus a source phrase inserted between the noun and "bei zwei reduzierten Temperaturen".

**F82** · Where: ch01_04.tex:461–462 · Severity: suggestion · Pattern: B
Now:
```tex
Realgasfaktoren sind nahezu gleich, \val{s14-cs-zc-lo} bis \val{s14-cs-zc-hi}
(Tabelle~\ref{tab-ch01-vdw-critical}).
```
Proposed:
```tex
Realgasfaktoren sind mit \val{s14-cs-zc-lo} bis \val{s14-cs-zc-hi} nahezu gleich
(Tabelle~\ref{tab-ch01-vdw-critical}).
```
Reason: values after the predicate.

**F83** · Where: ch01_04.tex:468 · Severity: suggestion · Pattern: A
Now:
```tex
\val{s14-Zc-max} liegen, und doch folgen reale Gase
```
Proposed:
```tex
\val{s14-Zc-max} liegen. Dennoch folgen reale Gase
```
Reason: "während …, und doch …" packs contrast and counter-contrast into one 45-word sentence.

**F84** · Where: ch01_04.tex:470–472 · Severity: should-fix · Pattern: H
Now:
```tex
gilt so für eine ganze Familie von Gasen, und
mit den kritischen Größen aus Tabelle~\ref{tab-ch01-vdw-critical} liefert sie die Dichte eines Gases
unter Bedingungen, unter denen sie nie gemessen wurde.
```
Proposed:
```tex
gilt so für eine ganze Familie von Gasen.
Mit den kritischen Größen aus Tabelle~\ref{tab-ch01-vdw-critical} liefert sie die Dichte eines Gases
unter Bedingungen, unter denen diese Dichte nie gemessen wurde.
```
Reason: the second "sie" can be "Kurve" or "Dichte"; plus a long ", und" chain at the chapter's last sentence.

### ch01_02_practice.tex

**F85** · Where: ch01_02_practice.tex:9 · Severity: suggestion · Pattern: D
Now:
```tex
in der Lunge, bei \SI{\val{s12-e1-T}}{\kelvin}.
```
Proposed:
```tex
in der Lunge bei \SI{\val{s12-e1-T}}{\kelvin}.
```
Reason: the English comma before "at" splits the German phrase.

### ch01_04_practice.tex

**F86** · Where: ch01_04_practice.tex:41–42 · Severity: suggestion · Pattern: B
Now:
```tex
koexistierenden Flüssigkeit, \SI{\val{s14-p2-Vl}}{\litre\per\mole}, und des Dampfes,
\SI{\val{s14-p2-Vv}}{\litre\per\mole}.}
```
Proposed:
```tex
koexistierenden Flüssigkeit (\SI{\val{s14-p2-Vl}}{\litre\per\mole}) und des Dampfes
(\SI{\val{s14-p2-Vv}}{\litre\per\mole}).}
```
Reason: comma appositions of values; parentheses at the noun (§3c).

**F87** · Where: ch01_04_practice.tex:48–49 · Severity: suggestion · Pattern: B
Now:
```tex
mit der gemessenen Stoffmengendichte,
\SI{\val{s14-p3-rhomeas}}{\mole\per\litre}.}
```
Proposed:
```tex
mit der gemessenen Stoffmengendichte von
\SI{\val{s14-p3-rhomeas}}{\mole\per\litre}.}
```
Reason: comma apposition of a value.

### ch01_01_solutions.tex

**F88** · Where: ch01_01_solutions.tex:74–75 · Severity: suggestion · Pattern: B
Now:
```tex
Aus drei Mol gasförmiger Reaktanten, einem Mol Methan und zwei Mol Sauerstoff, werden drei Mol
gasförmiger Produkte, ein Mol Kohlenstoffdioxid und zwei Mol Wasser.
```
Proposed:
```tex
Aus drei Mol gasförmiger Reaktanten (einem Mol Methan und zwei Mol Sauerstoff) werden drei Mol
gasförmiger Produkte (ein Mol Kohlenstoffdioxid und zwei Mol Wasser).
```
Reason: two comma appositions make the sentence hard to parse; parentheses show they are breakdowns.

### ch01_02_solutions.tex

**F89** · Where: ch01_02_solutions.tex:81–82 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s12-p1-tcross-ms}}{\milli\second}$, die mittlere Zeit zwischen
zwei Stößen.
```
Proposed:
```tex
\SI{\val{s12-p1-tcross-ms}}{\milli\second}$; das ist zugleich die mittlere Zeit zwischen
zwei Stößen.
```
Reason: the apposition carries the point of the answer (crossing time equals time between collisions) and needs a verb.

**F90** · Where: ch01_02_solutions.tex:91–93 · Severity: suggestion · Pattern: B
Now:
```tex
bewegen sich aber schneller, mit
\SI{\val{s12-p2-he-vrms}}{\metre\per\second}, um den Faktor
$(M_\mathrm{Ar}/M_\mathrm{He})^{1/2}=\val{s12-p2-ratio}$.}
```
Proposed:
```tex
bewegen sich aber schneller: Für Helium ist
$v_\mathrm{rms}=\SI{\val{s12-p2-he-vrms}}{\metre\per\second}$ und damit um den Faktor
$(M_\mathrm{Ar}/M_\mathrm{He})^{1/2}=\val{s12-p2-ratio}$ größer.}
```
Reason: two verbless tails (", mit …, um den Faktor …").

### ch01_03_solutions.tex

**F91** · Where: ch01_03_solutions.tex:54–55 · Severity: suggestion · Pattern: B
Now:
```tex
in guter Übereinstimmung mit
$-\val{s13-p1-Bfive}\ \mathrm{cm^3\,mol^{-1}}$, dem Wert aus einer Anpassung an fünf Drücke, die
```
Proposed:
```tex
in guter Übereinstimmung mit dem Wert
$-\val{s13-p1-Bfive}\ \mathrm{cm^3\,mol^{-1}}$ aus einer Anpassung an fünf Drücke, die
```
Reason: value first, its noun after in a comma apposition; §3c puts the value after "Wert".

### ch01_04_solutions.tex

**F92** · Where: ch01_04_solutions.tex:8–9 · Severity: suggestion · Pattern: E
Now:
```tex
ergibt Gl.~\ref{eq-ch01-vdw}, mit
$\Vm-b=\SI{\val{s14-e1-free}}{\litre\per\mole}$, die Terme
```
Proposed:
```tex
ist
$\Vm-b=\SI{\val{s14-e1-free}}{\litre\per\mole}$, und Gl.~\ref{eq-ch01-vdw} ergibt die Terme
```
Reason: a second "mit" phrase wedged between verb and object; the intermediate value becomes its own clause.

**F93** · Where: ch01_04_solutions.tex:42–43 · Severity: suggestion · Pattern: B
Now:
```tex
trägt $+2a/\Vm^3$ zur Steigung bei, den einzigen positiven
Beitrag.
```
Proposed:
```tex
liefert mit $+2a/\Vm^3$ den einzigen positiven
Beitrag zur Steigung.
```
Reason: trailing apposition after the separable verb, with "trägt … bei … Beitrag" (same stem).

**F94** · Where: ch01_04_solutions.tex:51–52 · Severity: suggestion · Pattern: D
Now:
```tex
aber der Betrag ist zu groß im Vergleich mit
\SI{\val{s13-tab-b-ar}}{\centi\metre\cubed\per\mole}.
```
Proposed:
```tex
aber gegenüber
\SI{\val{s13-tab-b-ar}}{\centi\metre\cubed\per\mole} ist der Betrag zu groß.
```
Reason: "im Vergleich mit" tail after the predicate (the role file's "verglichen mit" pattern).

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 7 | 13 | 20 |
| B trailing appositions, formulas or values misplaced (§3c, §3a) | 16 | 27 | 43 |
| C nested relatives, participle chains | 2 | 1 | 3 |
| D calques | 1 | 5 | 6 |
| E English information order | 1 | 5 | 6 |
| F same stem or word twice | 0 | 5 | 5 |
| G nominal style | 0 | 0 | 0 |
| H ambiguous pronoun or possessive | 5 | 6 | 11 |
| **Total** | **32** | **62** | **94** |

By file: opener 1; 1.1 32 (10 should-fix); 1.2 24 (8); 1.3 8 (4); 1.4 19 (10); practice 3 (0); solutions 7 (0).

Paragraphs: 192 units (prose blocks of the opener and the four sections, including figures, tables and boxes, and
each practice item and solution counted once; counted by script). 30 contain at least one should-fix: **15.6 %**. With
suggestions, 66 units (34.4 %) carry a flag. Every **Now** was checked by script to occur exactly once in its file,
and every `\val`, `\SI`, `\si`, `\ref`, `\term` and `\label` in it to reappear unchanged in **Proposed**; no bare digit
is added or removed.

Not flagged on purpose: appositions that stand directly after their noun and read normally ("die Translationsenergie,
3/2 RT pro Mol, die gesamte Energie"; "Otto von Guericke, Bürgermeister von Magdeburg"); formulas that restate the
predicate ("umgekehrt proportional, p∝1/V", which §3c allows); the semicolons between decimal-comma values in lists
(they avoid comma ambiguity); the dash insertion in 1.3 ("rührt nicht von langsameren Molekülen her – … –, sondern");
"Gasflasche"/"Stahlflasche" (decision 2 of 2026-11-24); locked terms; the "wir"/"Sie" register; and the many sentences
I would merely phrase differently.

Outside my remit, noted for the language checker: 1.3 introduces "Dieses ausgeschlossene Volumen (Kovolumen; engl.
*excluded volume*)" and 1.4 uses "das ausgeschlossene Volumen", while the term base (Chapter 1, "excluded volume")
locks "Eigenvolumen" with "einmal: (ausgeschlossenes Volumen)". Not a fluency flag.

## Verdict

Chapter 1 is correct, terminologically clean German that a German professor of physical chemistry reads without
trouble most of the time, but in about one paragraph in six it still shows its English skeleton. The
dominant faults are values and formulas hung after the verb or set off in comma appositions (§3c, §3a), long ", und"
chains, and pronouns and possessives that can point to the wrong noun ("seiner Moleküle" after "Gasmenge … Loch",
"ihrer Stoffmenge" after a plural subject, "Das kritische Volumen … prüft die Gleichung"). The stiffness clusters in
the number-carrying prose of 1.1, 1.2 and 1.4; the derivations, practice items and solutions read naturally (no
should-fix among them).

## For OS

None. Every proposed rewrite was checked against `book/src/ch01_*.tex` and keeps all statements, conditions, signs
and numbers. Three rewrites add a word for clarity that the English carries by context: "im Rohr" (F17), "zugleich"
(F89) and "der anderen Moleküle" for "of them" (F49); F19 drops "Quecksilbersäule" from the unit name after
"Höhe einer Quecksilbersäule", where it repeats.
