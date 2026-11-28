# Language and science flags: German pilot, Section 10.4

Checker: German science-and-language checker (fresh reviewer, Claude Opus 5.5, model ID claude-opus-5-5), 2026-11-22.
Read: `translations/de/spec/stil_de.md`, `translations/de/spec/termbase_de.md`, `spec/voice_textbook.md`,
`spec/style_guide.md`, CLAUDE.md rules 1, 3, 4. Compared paragraph by paragraph: `book/src/ch10_04*.tex`,
`book/src/ch10_opener.tex` against `translations/de/src/` (same names); `translations/de/strings_de.py` and
`translations/de/build/compute/out/ch10_04_de.tex`; printed text from `translations/de/de_print.pdf` (build of
2026-11-22 09:29, readable).

Mechanical checks passed: every `\val` key of the English is in the German, at the corresponding place (two
keys move by one position because of German word order: `s104-m-hot`, `s104-c-Thigh`; correct). Every
`\ref` matches. No "du", no "Sie" in running text, no rhetorical questions, no quotation marks or dashes
that break the rules. Box names follow stil_de.md §5; nothing from the German Atkins, Wedler/Freund or
Engel/Reid editions was found.

Line numbers refer to the German files in `translations/de/src/` unless another file is named. Severity:
**error** (wrong, or reads as wrong math or physics), **should-fix** (a native editor would change it),
**suggestion** (a clear improvement, editor's choice).

## Flags

### L1
- **Where:** ch10_04_solutions.tex:12–13 (Ü10.24 a)
- **Severity:** error
- **Now:** „Weil die Achse $\val{s104-fig-xs}\ \mathrm{K}/T$ zeigt, ist die Steigung gegen $1/T$ $\val{s104-sl-sl}\times\SI{…}{\kelvin}$"
- **Proposed:** „…, ist die Steigung gegen $1/T$ gleich $\val{s104-sl-sl}\times\SI{\val{s104-fig-xs}}{\kelvin}$"
- **Reason:** German verb-second order puts the two formulas side by side, and the print reads „1/T −1,706 × 1000 K", that is, a subtraction.

### L2
- **Where:** ch10_04.tex:143–144 (second Math note)
- **Severity:** error
- **Now:** „Die Ableitung … ist die Steigung der Arrhenius-Auftragung und beträgt für Gl.~\ref{eq-ch10-arr-lin} $-E_\mathrm{a}/R$."
- **Proposed:** „Die Ableitung … ist die Steigung der Arrhenius-Auftragung; für Gl.~\ref{eq-ch10-arr-lin} ist sie gleich $-E_\mathrm{a}/R$."
- **Reason:** The print reads „Gl. 10.19 −Ea/R", the equation number followed by a minus sign, which looks like 10.19 − Ea/R.

### L3
- **Where:** ch10_04.tex:390–392
- **Severity:** error
- **Now:** „legt Gl.~\ref{eq-ch10-arr-diff} die Barriere der Rückreaktion auf $E_\mathrm{a,r}=…\approx\SI{\val{s104-o-Ear}}{…}$."
- **Proposed:** „ergibt Gl.~\ref{eq-ch10-arr-diff} für die Barriere der Rückreaktion $E_\mathrm{a,r}=…\approx\SI{\val{s104-o-Ear}}{…}$."
- **Reason:** „auf etwas legen" without „fest" is not German for "puts at"; the verb is incomplete.

### L4
- **Where:** ch10_04_solutions.tex:93 (Ü10.30 a)
- **Severity:** error
- **Now:** „$\ln k=\text{konstant}+(\SI{\val{s104-t-EoR}}{\kelvin})/T$"
- **Proposed:** „$\ln k=\text{Konstante}+(\SI{\val{s104-t-EoR}}{\kelvin})/T$"
- **Reason:** A summand must be a noun; the adjective "konstant" is ungrammatical in a sum (the English has the noun "constant").

### L5
- **Where:** ch10_04_solutions.tex:88–90 (Ü10.29 b)
- **Severity:** should-fix
- **Now:** „und mit $RT=…$ sagt Gl.~\ref{eq-ch10-arr-diff} $\SI{\val{s104-n5-dH}}{…}-\SI{\val{s104-RT298}}{…}={}…$ voraus."
- **Proposed:** „und mit $RT=…$ ergibt sich aus Gl.~\ref{eq-ch10-arr-diff} der Wert $\SI{\val{s104-n5-dH}}{…}-\SI{\val{s104-RT298}}{…}={}…$."
- **Reason:** The print puts two numbers side by side, „Gl. 10.22 95,6 kJ mol−1"; the separable verb also spans the whole formula.

### L6
- **Where:** ch10_04.tex:419–421
- **Severity:** should-fix
- **Now:** „und erreicht bei \SI{\val{s104-c-Thigh}}{\kelvin} $\val{s104-c-k3p}\times10^{…}\ \kcm$"
- **Proposed:** „und erreicht bei \SI{\val{s104-c-Thigh}}{\kelvin} den Wert $\val{s104-c-k3p}\times10^{…}\ \kcm$"
- **Reason:** As printed, two numbers meet: „bei 1234 K 4,34 × 10−12".

### L7
- **Where:** ch10_04.tex:173–177 (Example 10.4, statement)
- **Severity:** should-fix
- **Now:** „Mit Methan aus Behälter A betrug die Geschwindigkeitskonstante von $\mathrm{OH}+\mathrm{CH_4}$ $\val{s104-w-k1}\times…$ bei $T_1=…$ und $\val{s104-w-k2}\times…$ bei $T_2=…$, dem kältesten und dem wärmsten Punkt dieses Behälters."
- **Proposed:** „Mit Methan aus Behälter A ergab sich für $\mathrm{OH}+\mathrm{CH_4}$ bei $T_1=\SI{\val{s104-w-T1}}{\kelvin}$ eine Geschwindigkeitskonstante von $\val{s104-w-k1}\times…$ und bei $T_2=\SI{\val{s104-w-T2}}{\kelvin}$ eine von $\val{s104-w-k2}\times…$; das sind der kälteste und der wärmste Punkt dieses Behälters."
- **Reason:** As printed, the formula runs into the value, „OH+CH4 0,50×10−14", which reads as one expression.

### L8
- **Where:** ch10_04_practice.tex:43–49 (Ü10.29)
- **Severity:** should-fix
- **Now:** „lauten die empfohlenen Geschwindigkeitskonstanten von $\mathrm{N_2O_5}\rightleftharpoons\mathrm{NO_2}+\mathrm{NO_3}$ $k_\mathrm{f}=…$ für die Dissoziation und $k_\mathrm{r}=…$ für die Assoziation."
- **Proposed:** „lauten die empfohlenen Geschwindigkeitskonstanten von $\mathrm{N_2O_5}\rightleftharpoons\mathrm{NO_2}+\mathrm{NO_3}$ für die Dissoziation $k_\mathrm{f}=…$ und für die Assoziation $k_\mathrm{r}=…$."
- **Reason:** The reaction equation and $k_\mathrm{f}=$ meet with no word between them („NO2 + NO3 kf = 9,7 …").

### L9
- **Where:** ch10_04.tex:80–83; also strings_de.py:101 (fig1-long)
- **Severity:** should-fix
- **Now:** „Ihre \val{s104-b-n} Messungen wurden bei \val{s104-b-nT} nominellen Temperaturen jeweils mit Methan aus zwei Behältern durchgeführt, und gepaarte Punkte unterscheiden sich in der Temperatur um höchstens …"
- **Proposed:** „Ihre \val{s104-b-n} Messungen wurden bei \val{s104-b-nT} Solltemperaturen durchgeführt, jeweils mit Methan aus jedem der beiden Behälter, und die beiden Punkte eines Paares unterscheiden sich in der Temperatur um höchstens …" (in fig1-long: „bei sieben Solltemperaturen")
- **Reason:** „jeweils mit Methan aus zwei Behältern" reads as one measurement with methane from two canisters, that is, a mixture. „gepaarte Punkte" and „nominelle Temperaturen" are calques; a German lab says „Solltemperatur".

### L10
- **Where:** ch10_04.tex:40 and 49
- **Severity:** should-fix
- **Now:** „Die Exponentialfunktion ist eine reine Zahl, also trägt $A$ die Einheit von $k$." / „die Exponentialfunktion gegen 1"
- **Proposed:** „Der Exponentialfaktor ist eine reine Zahl, also trägt $A$ die Einheit von $k$." / „der Exponentialfaktor gegen 1"
- **Reason:** A function is not a number. Line 393 already uses „Exponentialfaktor" for the same thing.

### L11
- **Where:** ch10_04.tex:56 and 235
- **Severity:** should-fix
- **Now:** „Der natürliche Logarithmus beider Seiten von Gl.~\ref{eq-ch10-arr-arrhenius} ergibt" / „Die Exponentialfunktion beider Seiten, die den Logarithmus rückgängig macht, zeigt, dass …"
- **Proposed:** „Logarithmieren beider Seiten von Gl.~\ref{eq-ch10-arr-arrhenius} ergibt" / „Wenden wir auf beide Seiten die Exponentialfunktion an, die den Logarithmus rückgängig macht, so zeigt sich, dass …"
- **Reason:** These are calques of "taking the logarithm/exponential of both sides". In German one names the operation („logarithmieren", „die Exponentialfunktion anwenden"), not its result.

### L12
- **Where:** ch10_04.tex:88–90
- **Severity:** should-fix
- **Now:** „Mit der Exponentialfunktion, die den Logarithmus rückgängig macht, und mit der in Gl.~\ref{eq-ch10-arr-lin} entfernten Einheit wird $A=…$"
- **Proposed:** „Wenden wir die Exponentialfunktion an, die den Logarithmus rückgängig macht, und fügen die in Gl.~\ref{eq-ch10-arr-lin} entfernte Einheit wieder an, so erhalten wir $A=…$"
- **Reason:** Fidelity. "Restoring the unit" is lost; „mit der entfernten Einheit" does not say that the unit is put back.

### L13
- **Where:** ch10_04.tex:67–68
- **Severity:** should-fix
- **Now:** „steht $\ln k$ für den Logarithmus von $k$, geteilt durch seine Einheit, hier …"
- **Proposed:** „steht $\ln k$ für den Logarithmus des Quotienten aus $k$ und seiner Einheit, hier …"
- **Reason:** With the comma, „geteilt durch seine Einheit" attaches to „Logarithmus", which says (ln k)/unit, the opposite of what is meant.

### L14
- **Where:** ch10_04.tex:79
- **Severity:** should-fix
- **Now:** „Eine Auftragung von $\ln k$ gegen $1/T$ heißt \term{Arrhenius-Auftragung}, und …"
- **Proposed:** „Eine Auftragung von $\ln k$ gegen $1/T$ heißt \term{Arrhenius-Auftragung} (Arrhenius-Diagramm), und …"
- **Reason:** The term base (B, "Arrhenius plot") requires the alternative once at the definition, as the translation already does for „Frequenzfaktor".

### L15
- **Where:** ch10_04.tex:444–446
- **Severity:** should-fix
- **Now:** „Ihre Auftragung krümmt sich nicht, weil mehrere Schritte beteiligt sind, sondern weil der präexponentielle Faktor selbst mit der Temperatur wächst, …"
- **Proposed:** „Ihre Auftragung krümmt sich nicht deshalb, weil mehrere Schritte beteiligt sind, sondern weil der präexponentielle Faktor selbst mit der Temperatur wächst, …"
- **Reason:** Read in order, „krümmt sich nicht, weil …" first says that the plot does not bend; „nicht deshalb, weil" puts the negation on the cause, as the English does.

### L16
- **Where:** ch10_04.tex:264–266
- **Severity:** should-fix
- **Now:** „Wir skizzieren dies in Abbildung~\ref{fig-ch10-arr-profile} als \term{Energieprofil}, die Energie der reagierenden Moleküle aufgetragen gegen den Fortschritt der Reaktion."
- **Proposed:** „Wir skizzieren dies in Abbildung~\ref{fig-ch10-arr-profile} als \term{Energieprofil}, also als Auftragung der Energie der reagierenden Moleküle gegen den Reaktionsfortschritt."
- **Reason:** The apposition does not agree with „Energieprofil" (feminine noun phrase against a neuter one, with a dangling participle). The term base and the figure label use „Reaktionsfortschritt".

### L17
- **Where:** ch10_04.tex:270–272
- **Severity:** should-fix
- **Now:** „Die Fassung dieses Diagramms aus der allgemeinen Chemie bezeichnet diese Differenz mit $\Delta_\mathrm{r}H$, und …"
- **Proposed:** „In der allgemeinen Chemie wird diese Differenz im selben Diagramm mit $\Delta_\mathrm{r}H$ bezeichnet, und …"
- **Reason:** „Fassung eines Diagramms" is a calque of "version"; it is also odd to make a diagram the subject that names something.

### L18
- **Where:** ch10_04.tex:361–369
- **Severity:** should-fix
- **Now:** „…, sagt Gl.~\ref{eq-ch10-arr-diff} bei \SI{\val{s104-T298}}{\kelvin} [Gleichung abgesetzt] voraus."
- **Proposed:** „…, ergibt sich aus Gl.~\ref{eq-ch10-arr-diff} für \SI{\val{s104-T298}}{\kelvin} [Gleichung abgesetzt]" (drop „voraus")
- **Reason:** A separable verb split by a displayed equation leaves „voraus." stranded on its own after the display.

### L19
- **Where:** ch10_04.tex:477–478
- **Severity:** should-fix
- **Now:** „wie ein schnelles Gleichgewicht vor dem langsamen Schritt sie hervorbringt."
- **Proposed:** „wie ein dem langsamen Schritt vorgelagertes schnelles Gleichgewicht sie hervorbringt."
- **Reason:** The term base locks „vorgelagertes schnelles Gleichgewicht", and „vor dem Schritt" is a literal rendering of "ahead of".

### L20
- **Where:** ch10_04.tex:491–493 (In practice box)
- **Severity:** should-fix
- **Now:** „Sie führen $k$ als Funktion der Temperatur, entnommen aus …, und wenden es bei der Temperatur jedes einzelnen Luftpakets an."
- **Proposed:** „Sie rechnen mit $k$ als Funktion der Temperatur, entnommen aus …, und werten es bei der Temperatur jedes einzelnen Luftpakets aus."
- **Reason:** „k führen" is a calque of "carry k"; one says „mit k rechnen". A function is evaluated („auswerten"), not applied.

### L21
- **Where:** ch10_04_solutions.tex:62–63 (Ü10.27 b)
- **Severity:** should-fix
- **Now:** „Auf einem gemeinsamen Nenner ist $1/T_1-1/T_2=(T_2-T_1)/(T_1T_2)$."
- **Proposed:** „Auf den gemeinsamen Nenner gebracht, ist $1/T_1-1/T_2=(T_2-T_1)/(T_1T_2)$."
- **Reason:** A calque of "over a common denominator". The German idiom is „auf den (einen) gemeinsamen Nenner bringen", as the practice item itself says.

### L22
- **Where:** ch10_04_solutions.tex:146–148 (V10.11 c)
- **Severity:** should-fix
- **Now:** „Die Endpunkte von Beispiel~\ref{ex-ch10-arr-two} umspannen den ganzen Bereich, wo dieselben Fehler weit weniger ausmachen, …"
- **Proposed:** „Die Endpunkte von Beispiel~\ref{ex-ch10-arr-two} umspannen den ganzen Bereich, sodass dieselben Fehler weit weniger ausmachen, …"
- **Reason:** Meaning. „wo" makes it a place inside the range; the English "where" means "in which case": the errors matter less *because* the span is wide.

### L23
- **Where:** ch10_04_solutions.tex:128–130 (V10.10 c)
- **Severity:** should-fix
- **Now:** „Bei Flammentemperaturen unterschätzt die von nahe Raumtemperatur extrapolierte Gerade die Geschwindigkeitskonstante um diesen Faktor, während der Drei-Parameter-Ausdruck innerhalb von \val{s104-p1-agree}\,\% der Messungen bleibt."
- **Proposed:** „Bei Flammentemperaturen unterschätzt die von Raumtemperatur aus extrapolierte Gerade die Geschwindigkeitskonstante um diesen Faktor, während der Drei-Parameter-Ausdruck höchstens um \val{s104-p1-agree}\,\% von den Messungen abweicht."
- **Reason:** „innerhalb von 12 % der Messungen" also reads as "within 12 percent of the measurements", meaning a subset of them; „von nahe Raumtemperatur" is ungrammatical.

## Suggestions

### L24
- **Where:** ch10_04.tex:16–18
- **Severity:** suggestion
- **Now:** „folgt diese Abhängigkeit einem einzigen Gesetz, das die Geschwindigkeitskonstante an eine einzige Energie bindet"
- **Proposed:** „folgt diese Abhängigkeit einem Gesetz, das die Geschwindigkeitskonstante an eine einzige Energie knüpft"
- **Reason:** „einzigen … einzige" sits in one clause; the English has "one law … a single energy". „knüpfen an" is the usual verb.

### L25
- **Where:** ch10_04.tex:44–45
- **Severity:** suggestion
- **Now:** „dass $k$ der Faktor $A$ multipliziert mit einer Zahl zwischen 0 und 1 ist"
- **Proposed:** „dass $k$ das Produkt aus dem Faktor $A$ und einer Zahl zwischen 0 und 1 ist"
- **Reason:** A participle tacked onto a predicate noun is an English construction.

### L26
- **Where:** ch10_04.tex:97–98
- **Severity:** suggestion
- **Now:** „mit der inversen Varianz von $\ln k$ gewichtet, dem inversen Quadrat der relativen Unsicherheit von $k$"
- **Proposed:** „mit dem Kehrwert der Varianz von $\ln k$ gewichtet, also dem Kehrwert des Quadrats der relativen Unsicherheit von $k$"
- **Reason:** „inverses Quadrat" is a calque; German says „Kehrwert".

### L27
- **Where:** ch10_04.tex:168–169 and 258
- **Severity:** suggestion
- **Now:** „mit $E_\mathrm{a}$ an der Stelle von $\Delta_\mathrm{r}H^\circ$"
- **Proposed:** „mit $E_\mathrm{a}$ anstelle von $\Delta_\mathrm{r}H^\circ$"
- **Reason:** „anstelle von" is the plain idiom; „an der Stelle von" sounds like a position in a list.

### L28
- **Where:** ch10_04.tex:177–179 (Example 10.4, statement)
- **Severity:** suggestion
- **Now:** „Gesucht sind $E_\mathrm{a}$ und $A$ allein aus diesen beiden Punkten, im Vergleich mit der Anpassung in Abbildung~\ref{fig-ch10-arr-plot}."
- **Proposed:** „Gesucht sind $E_\mathrm{a}$ und $A$ allein aus diesen beiden Punkten und ihr Vergleich mit der Anpassung in Abbildung~\ref{fig-ch10-arr-plot}."
- **Reason:** The English sets two tasks (find, compare); „im Vergleich mit" turns the second into a loose phrase.

### L29
- **Where:** ch10_04.tex:181
- **Severity:** suggestion
- **Now:** „\step{Vorgehen} Gl.~\ref{eq-ch10-arr-two} nach $E_\mathrm{a}/R$ auflösen, …"
- **Proposed:** „\step{Vorgehen} Gleichung~\ref{eq-ch10-arr-two} nach $E_\mathrm{a}/R$ auflösen, …"
- **Reason:** German typesetting writes out abbreviations at the start of a sentence; the step label makes „Gl." look like a sentence start.

### L30
- **Where:** ch10_04.tex:253–255
- **Severity:** suggestion
- **Now:** „weil ein Schritt von \SI{\val{s104-m-step}}{\kelvin} den Wert von $1/T$ bei höherer Temperatur weniger ändert, ungefähr wie $1/T^2$."
- **Proposed:** „weil eine Erwärmung um \SI{\val{s104-m-step}}{\kelvin} den Wert von $1/T$ bei höherer Temperatur weniger ändert, ungefähr proportional zu $1/T^2$."
- **Reason:** In this section „Schritt" means an elementary step; „ungefähr wie $1/T^2$" leaves the relation unstated.

### L31
- **Where:** ch10_04.tex:153 and 386
- **Severity:** suggestion
- **Now:** „Zwei Geschwindigkeitskonstanten genügen, um eine Gerade festzulegen." (7 words) and „Ein exothermer Schritt zeigt die andere Seite von Abbildung~\ref{fig-ch10-arr-profile}." (9 words)
- **Proposed:** Keep the first. Change the second to „Ein exothermer Schritt zeigt die andere Seite des Energieprofils in Abbildung~\ref{fig-ch10-arr-profile}."
- **Reason:** In German, two paragraphs now open with sentences under 10 words, against voice_textbook.md §6.1 (at most one per section). The English stays at 10 words each.

### L32
- **Where:** ch10_04.tex:309–310
- **Severity:** suggestion
- **Now:** „Fassen wir den zweiten Faktor aller Gase zusammen, so erhalten wir"
- **Proposed:** „Fassen wir die zweiten Faktoren aller Gase zusammen, so erhalten wir"
- **Reason:** Each gas has its own factor; „den zweiten Faktor aller Gase" in the singular reads oddly.

### L33
- **Where:** ch10_04.tex:401 and 458
- **Severity:** suggestion
- **Now:** „über einen weiteren Bereich aber nicht" / „weil Messungen über einen weiteren Bereich gekrümmt verlaufen"
- **Proposed:** „über einen größeren Bereich aber nicht" / „weil Messungen über einen größeren Bereich gekrümmt verlaufen"
- **Reason:** „einen weiteren Bereich" is first read as "one more range", not "a wider range".

### L34
- **Where:** ch10_04.tex:410–411
- **Severity:** suggestion
- **Now:** „etwa \val{s104-c-over}-mal so viel."
- **Proposed:** „etwa \val{s104-c-over}-mal so groß."
- **Reason:** Rate constants are „groß" elsewhere in the section (line 13); „so viel" fits amounts.

### L35
- **Where:** ch10_04.tex:443–444
- **Severity:** suggestion
- **Now:** „in dem das Hydroxylradikal dem Methan ein Wasserstoffatom entreißt."
- **Proposed:** „in dem das Hydroxylradikal vom Methan ein Wasserstoffatom abstrahiert."
- **Reason:** „entreißen" (snatch) is livelier than "pulls off" and edges toward anthropomorphism (style_guide.md §2). „abstrahieren" is the word German chemists use.

### L36
- **Where:** ch10_04.tex:452–453
- **Severity:** suggestion
- **Now:** „Auch eine Folge von Schritten kann eine Auftragung krümmen, und die Auftragung allein unterscheidet diese Fälle nicht."
- **Proposed:** „Auch eine Folge von Schritten kann eine Auftragung krümmen, und anhand der Auftragung allein lassen sich diese Fälle nicht unterscheiden."
- **Reason:** A plot does not "distinguish"; one distinguishes cases by means of it.

### L37
- **Where:** ch10_04.tex:481
- **Severity:** suggestion
- **Now:** „Luft einige Kilometer über dem Boden ist weit kälter als am Boden, und …"
- **Proposed:** „Die Luft in einigen Kilometern Höhe ist weit kälter als am Boden, und …"
- **Reason:** „Boden … Boden" is repeated, and the article is missing at the start of the box.

### L38
- **Where:** ch10_04_practice.tex:9–11 (Ü10.24)
- **Severity:** suggestion
- **Now:** „durch die sieben Messungen von $\mathrm{OH}+\mathrm{CH_4}$ mit Behälter B, in die Achsen von Abbildung~\ref{fig-ch10-arr-plot} gezeichnet,"
- **Proposed:** „durch die sieben Messungen von $\mathrm{OH}+\mathrm{CH_4}$ mit Methan aus Behälter B, in das Diagramm von Abbildung~\ref{fig-ch10-arr-plot} eingezeichnet,"
- **Reason:** „in die Achsen gezeichnet" is literal; one draws a line into a diagram („einzeichnen"). „mit Methan aus Behälter B" matches the example.

### L39
- **Where:** ch10_04_practice.tex:25–28 (Ü10.26)
- **Severity:** suggestion
- **Now:** „bestimmen Sie den Faktor, um den ihre Geschwindigkeitskonstante bei \SI{\val{s104-T298}}{\kelvin} die bei \SI{\val{s104-e2-T1}}{\kelvin} übertrifft, der Temperatur eines Eisbads im Labor."
- **Proposed:** „bestimmen Sie, um welchen Faktor ihre Geschwindigkeitskonstante bei \SI{\val{s104-T298}}{\kelvin} größer ist als bei \SI{\val{s104-e2-T1}}{\kelvin}, der Temperatur eines Eisbads im Labor."
- **Reason:** „X übertrifft die bei 273 K um den Faktor" is stilted, and the apposition then has to reach back across the verb.

### L40
- **Where:** ch10_04_practice.tex:50–51 (Ü10.29); ch10_04_solutions.tex:57–59 (Ü10.27 a)
- **Severity:** suggestion
- **Now:** „ergibt Gl.~\ref{eq-ch10-arr-ea} $E_\mathrm{a}=R(D+nT)$" / „ergibt Gl.~\ref{eq-ch10-arr-two} $E_\mathrm{a}=R\ln2/…$"
- **Proposed:** „folgt aus Gl.~\ref{eq-ch10-arr-ea} die Aktivierungsenergie $E_\mathrm{a}=R(D+nT)$" / „folgt aus Gl.~\ref{eq-ch10-arr-two} die Beziehung $E_\mathrm{a}=R\ln2/…$"
- **Reason:** The same collision as in L2 and L5, milder here: „Gl. 10.20 Ea = …".

### L41
- **Where:** ch10_04_solutions.tex:5–6 (Ü10.23 a)
- **Severity:** suggestion
- **Now:** „also ändert dieselbe kleine Änderung von $1/T$ den Wert von $\ln k$ umso stärker, …"
- **Proposed:** „also verschiebt dieselbe kleine Änderung von $1/T$ den Wert von $\ln k$ umso stärker, …"
- **Reason:** „ändert … Änderung" is an avoidable repetition.

### L42
- **Where:** ch10_04_solutions.tex:48–50 (Ü10.26)
- **Severity:** suggestion
- **Now:** „Mit den Kilojoule in Joule umgerechnet, ergibt die Division von … den Wert …"
- **Proposed:** „Nach Umrechnung der Kilojoule in Joule ergibt die Division von … den Wert …"
- **Reason:** The participle phrase dangles; its implied subject, the kilojoules, is not the subject of the main clause.

### L43
- **Where:** strings_de.py:103–105 (s104-fig1-long, last sentence)
- **Severity:** suggestion
- **Now:** „Die Punkte streuen um etwa {13} Prozent in k um die Gerade."
- **Proposed:** „Die Punkte streuen in k um etwa {13} Prozent um die Gerade." or, better, „Die Streuung der Punkte um die Gerade beträgt in k etwa {13} Prozent."
- **Reason:** „um … um" in one clause; the first „um" (by) and the second (around) are hard to tell apart when the text is read aloud.

### L44
- **Where:** strings_de.py:107–108 (s104-fig2-alt)
- **Severity:** suggestion
- **Now:** „Die empfohlene Kurve biegt nach oben ab, weit über die verlängerte Gerade."
- **Proposed:** „Die empfohlene Kurve biegt nach oben ab und liegt weit über der verlängerten Geraden."
- **Reason:** The trailing accusative phrase has no verb to hang on; the English describes a position ("far above").

### L45
- **Where:** strings_de.py:119–120 (s104-fig2-long, last sentence)
- **Severity:** suggestion
- **Now:** „liegt bei {20}, auf der Kurve und etwa {21}-mal so hoch wie die Gerade."
- **Proposed:** „liegt bei {20}, auf der Kurve; sein k ist etwa {21}-mal so groß wie nach der Geraden."
- **Reason:** On a ln axis the point is not 9,1 times "as high" as the line; its k is. The English ("9.1 times above the line") has the same looseness, so changing it is the editor's call.

### L46
- **Where:** ch10_04.tex:231–233 (Common misconception), term base
- **Severity:** suggestion (term-base question for OS)
- **Now:** „die Regel …, dass sich jede Reaktionsgeschwindigkeit bei einer Temperaturerhöhung um \SI{\val{s104-m-step}}{\kelvin} verdoppelt."
- **Proposed:** No change to the text without OS. Possibly add „(RGT-Regel)" to the term base as the German name of this rule, mentioned once.
- **Reason:** German students know the rule as the „RGT-Regel", usually stated as "doubles to quadruples". A German reader will recognize the misconception at once, but may notice that the textbook name is missing.

## Counts

| Severity | Count |
| --- | --- |
| error | 4 |
| should-fix | 19 |
| suggestion | 23 |
| **total** | **46** |

## Verdict

The German reads like competent textbook prose by a chemist: physics, signs and conditions are carried over correctly, the term base is followed almost everywhere, and the register (wir/Sie) and voice rules hold. Its most frequent real defect comes from German verb-second word order, which puts a formula or equation number directly next to a value (L1, L2, L5–L8), so that the print reads as a subtraction or a run-on number; the other recurring defect is a handful of English calques („Fassung", „führen", „beider Seiten", „auf einem gemeinsamen Nenner"). Once the four errors and the should-fix items are addressed, a German lecturer would accept the section as native writing, and what remains is polish.
