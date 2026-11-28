# Language and science flags: German Chapter 11 (Stöße, Katalysatoren und Rückkopplung)

Checker: German science-and-language checker (fresh reviewer, not the translator), Claude Opus 5.5, model ID
`claude-opus-5-5`, high effort, 2026-11-22. Role file: `translations/de/agents/checker_lang_de.md` (version 1).

Read in full: `translations/de/spec/stil_de.md`, `translations/de/agents/translator_de.md` (including the provisional
v1.1 rules), `translations/de/checks/lang_flags.md` (pilot), `translations/de/checks/os_items_full.md`, CLAUDE.md rules
1–4, and `translations/de/spec/termbase_de_book.md` sections A, B, C, F, G, H, I (sections D and E, quantum mechanics and
spectroscopy, were scanned only for terms that occur in Chapter 11), plus the Chapter 11 rows of
`translations/de/termwork/english_gloss_candidates.md`. Compared paragraph by paragraph: `book/src/ch11_opener.tex`,
`ch11_01.tex` … `ch11_03.tex` with `_practice` and `_solutions`, against the same files in `translations/de/src/`, and
`translations/de/macros/ch11.tex`. Printed text: `translations/de/de_ch11.pdf` (build of 2026-11-22 15:03), read with
`pdftotext`; math italics come out as unreadable glyphs there, so the word-order check used the PDF for the text
around formulas and the LaTeX source for the formulas. Translator's notes judged: `checks/ch11/notes.md`,
`terms_new.md`, `titles.md`. Figure strings are out of scope (the modules `strings/ch11_0*.py` do not exist yet).

Line numbers refer to the German files in `translations/de/src/`. "Now" quotes the source with line breaks joined;
"Proposed" is the replacement for exactly that string. Severity: **error** (wrong, or reads as wrong math or physics),
**should-fix** (a native editor would change it), **suggestion** (a clear improvement, editor's choice).

## Mechanical results

- `\label`, `\ref`/`\eqref`, `\begin{…}` environments, `\term` (44), `\practiceitem` (23), `\challengeitem` (9),
  `\solution`/`\step`/`\section`/`\subsection` (63), `\keyidea` (3), `\figimage` (7), `\figphoto` (1), `\caption` (11),
  `\SI` and display equations: identical counts in every file; labels and references identical and in the same order.
- `\val`: the same keys with the same multiplicities in every file. The order differs only by local swaps from German
  word order (11.1: 2 places; 11.2: 3; 11.2 practice: 1; 11.3: 1; 11.3 solutions: one block where "bei $t=…$" moved
  forward). All correct.
- One `\index` entry (11.2: „doppelt-reziproke Auftragung"), as in the English.
- No typed decimal point in German text or math (only in the file-header comments). No "du", no "Sie" in running text,
  no straight or English quotation marks, no em dashes, no rhetorical questions.
- Table 11.3: the column heads "Rate of X / Rate of Y" became $\mathrm{d}[\mathrm{X}]/\mathrm{d}t$,
  $\mathrm{d}[\mathrm{Y}]/\mathrm{d}t$ (translator's fix for overfull lines; same meaning; see "for OS").
- **One English word in the print:** „bei seven Saccharosekonzentrationen" (L1).
- Term base: no forbidden form found (Arrhenius-Auftragung, Edukt, Reaktionsfortschritt, Gipfel, Kollision, Rate,
  Intermediat, Umsatzzahl, Fit/Plot, Kohlendioxid were searched). Locked terms used as locked, with three exceptions:
  „Ordnung bezüglich" (L9), "encounter-limited" (L8) and "Säurekonstante" for the acid-catalysis rate constant (L2).
- §3b English glosses present for Stoßtheorie, Potentialfläche, Bedeckungsgrad, Wechselzahl; missing for positive
  Rückkopplung (L10). §4a: A_Stoß, k_unkat, k_eff, v_hin/v_rück, ⟨v⟩, [Br⁻]_krit applied; cat and ads/des explained once.

## Free sources for doubtful wording

Three searches (absence in a search is weak evidence):

1. "encounter limit" for enzymes: the German Chemie.de-Lexikon entry „Katalytische Perfektion" says the reaction is
   „nur noch durch die Diffusionsgeschwindigkeit begrenzt"; no source found that writes „Obergrenze der
   Zusammentreffen". Supports L8.
2. "contour map" of a potential-energy surface: Ulm exercise sheets (Modellierung und Simulation) write
   „Höhenlinienansicht", an RPTU document „Konturplot". „Höhenlinienkarte" with the hiking-map comparison is fine.
3. Carbonic anhydrase near the diffusion limit: only English and lexicon sources; no German phrase beyond
   „diffusionskontrolliert".

## Flags

### L1
- **Where:** ch11_02.tex:417 (print: „bei seven Saccharosekonzentrationen")
- **Severity:** error
- **Now:** the word value `\val{s112-sim-nw}` prints the English "seven"
- **Proposed:** in `translations/de/strings/ch11_02.py` (when created), word value `"s112-sim-nw": "sieben"`; the source
  text stays „bei \val{s112-sim-nw} Saccharosekonzentrationen"
- **Reason:** an English word in the German running text; the word-value fallback does not reach it while the module is missing.

### L2
- **Where:** ch11_02.tex:57–58
- **Severity:** error
- **Now:** „bringen wir die Säurekonstante mit der Form der Arrhenius-Gleichung"
- **Proposed:** „bringen wir die Geschwindigkeitskonstante $k_\mathrm{H^+}$ der Säurekatalyse mit der Form der Arrhenius-Gleichung"
- **Reason:** „Säurekonstante" is the locked German term for K_a (term base B, Kap. 8); the reader takes the acid dissociation constant for the quantity being converted.

### L3
- **Where:** ch11_03.tex:300–303 (print: „Änderungsgeschwindigkeit von X 1 − 4 + 1 = −2,0000 und die von Y 3 − 1 = 2,0000")
- **Severity:** error
- **Now:** „Zu Beginn beträgt die Änderungsgeschwindigkeit von X $\val{s113-bA}-\val{s113-eu-term-b1}+\val{s113-eu-term-x2y}=\val{s113-eu-fx0}$ und die von Y $\val{s113-eu-term-bx}-\val{s113-eu-term-x2y}=\val{s113-eu-fy0}$."
- **Proposed:** „Zu Beginn ist die Änderungsgeschwindigkeit von X gleich $\val{s113-bA}-\val{s113-eu-term-b1}+\val{s113-eu-term-x2y}=\val{s113-eu-fx0}$ und die von Y gleich $\val{s113-eu-term-bx}-\val{s113-eu-term-x2y}=\val{s113-eu-fy0}$."
- **Reason:** the word-order trap: the species label runs into the arithmetic, „X 1 − 4 + 1", „Y 3 − 1".

### L4
- **Where:** ch11_03_solutions.tex:62 (Ü11.20; print: „und die von Y 3 × 0,90000 − 0,89100")
- **Severity:** error
- **Now:** „und die von Y $\val{s113-bB}\times\val{s113-pe-x1}-\val{s113-pe-x1sqy}$"
- **Proposed:** „und die von Y gleich $\val{s113-bB}\times\val{s113-pe-x1}-\val{s113-pe-x1sqy}$"
- **Reason:** same trap as L3: „Y 3 × 0,9…" reads as one expression.

### L5
- **Where:** ch11_02_practice.tex:19–23 (Ü11.11; print: „auf dem Zeolith H-Y b = 1,88 × 10−3 bar−1 für Stickstoff")
- **Severity:** error
- **Now:** „betragen die Langmuir-Konstanten auf dem Zeolith H-Y $b={\val{s112-bn2-m}\times10^{\val{s112-bn2-e}}}\ \mathrm{bar^{-1}}$ für Stickstoff, ${\val{s112-bh2-m}\times10^{\val{s112-bh2-e}}}\ \mathrm{bar^{-1}}$ für Wasserstoff und \SI{\val{s112-bco2}}{\per\bar} für Kohlenstoffdioxid."
- **Proposed:** „betragen die Langmuir-Konstanten auf dem Zeolith H-Y für Stickstoff $b={\val{s112-bn2-m}\times10^{\val{s112-bn2-e}}}\ \mathrm{bar^{-1}}$, für Wasserstoff ${\val{s112-bh2-m}\times10^{\val{s112-bh2-e}}}\ \mathrm{bar^{-1}}$ und für Kohlenstoffdioxid \SI{\val{s112-bco2}}{\per\bar}."
- **Reason:** the material label and the formula meet, „H-Y b = …", which reads as one symbol.

### L6
- **Where:** ch11_03.tex:103–104
- **Severity:** error
- **Now:** „sodass das System in beiden Richtungen über seinen Gleichgewichtspunkt hinausschwingt."
- **Proposed:** „sodass das System in beiden Richtungen über den stationären Zustand hinausschwingt."
- **Reason:** the English says "balance point"; this section's message is that the oscillation is far from chemical equilibrium, and „Gleichgewichtspunkt" says the system swings around its equilibrium.

### L7
- **Where:** ch11_02.tex:478–480
- **Severity:** error
- **Now:** „hat einen \val{s112-lb-stretch}-mal so großen Kehrwert wie die bei der höchsten und einen ebenso viel längeren Fehlerbalken."
- **Proposed:** „hat einen \val{s112-lb-stretch}-mal so großen Kehrwert wie die bei der höchsten und einen um denselben Faktor längeren Fehlerbalken."
- **Reason:** "as many times longer" is a factor of 9.3; „ebenso viel länger" says longer by the same amount.

### L8
- **Where:** ch11_01.tex:596–597; ch11_02.tex:358 (title of Beispiel 11.2), 366–368, 386; ch11_02_practice.tex:82–83 (V11)
- **Severity:** should-fix
- **Now / Proposed:**
  - „ist durch die Zusammentreffen begrenzt." → „ist ebenfalls diffusionskontrolliert." (and drop „Auch" at the sentence start: „Die Rekombination … ist ebenfalls diffusionskontrolliert.")
  - „Carboanhydrase und die Obergrenze der Zusammentreffen" → „Carboanhydrase und die diffusionskontrollierte Obergrenze"
  - „mit der Obergrenze von ${\val{s112-kd-m}\times10^{\val{s112-kd-e}}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$, die die Zusammentreffen in Wasser bei \SI{\val{s112-kd-T}}{\kelvin} setzen" → „mit der diffusionskontrollierten Obergrenze von ${\val{s112-kd-m}\times10^{\val{s112-kd-e}}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ in Wasser bei \SI{\val{s112-kd-T}}{\kelvin}"
  - „die Obergrenze der Zusammentreffen ist etwa" → „die diffusionskontrollierte Obergrenze ist etwa"
  - „mit der Obergrenze der Zusammentreffen," → „mit der diffusionskontrollierten Obergrenze,"
- **Reason:** the term base locks "encounter-limited" as „diffusionskontrolliert" („keinen neuen Begriff erfinden"); „Obergrenze der Zusammentreffen" is a calque no German source uses, and encounters do not "set" a limit. „Zusammentreffen" stays where encounters are counted (V11 c, solutions).

### L9
- **Where:** ch11_02.tex:45–46, 205, 265–267; ch11_03.tex:488
- **Severity:** should-fix
- **Now / Proposed:** „pseudo-erster Ordnung in der Saccharose" → „pseudo-erster Ordnung bezüglich Saccharose"; „erster Ordnung im Gas" → „erster Ordnung bezüglich des Gases"; „erster Ordnung im Substrat" → „erster Ordnung bezüglich des Substrats"; „nullter Ordnung im Substrat" → „nullter Ordnung bezüglich des Substrats"; „erster Ordnung in jeder Spezies" → „erster Ordnung bezüglich jeder Spezies"
- **Reason:** the term base gives „Ordnung bezüglich A", and Chapter 10 uses it throughout; "first order in X" is a calque.

### L10
- **Where:** ch11_03.tex:96
- **Severity:** should-fix
- **Now:** „\term{positive Rückkopplung}, bei der"
- **Proposed:** „\term{positive Rückkopplung} (engl. \textit{positive feedback}), bei der"
- **Reason:** the gloss list (§3b, `english_gloss_candidates.md`, 11.03) requires the English term once at the definition.

### L11
- **Where:** ch11_01.tex:155
- **Severity:** should-fix
- **Now:** „ist jede Linie gerade, mit einer Steilheit, die $1/(RT)$ festlegt;"
- **Proposed:** „ist jede Linie eine Gerade, deren Steilheit durch $1/(RT)$ festgelegt ist;"
- **Reason:** „die $1/(RT)$ festlegt" also reads "a steepness that fixes 1/(RT)"; and "straight line" is „Gerade" (term base G).

### L12
- **Where:** ch11_01.tex:385–386
- **Severity:** should-fix
- **Now:** „hebt der Vergleich den Angreifer hervor."
- **Proposed:** „zeigt der Vergleich allein den Einfluss des Angreifers."
- **Reason:** "isolates the attacker" means only the attacker differs; „hervorheben" (emphasize) loses that.

### L13
- **Where:** ch11_01.tex:452–453
- **Severity:** should-fix
- **Now:** „stiege auf das hohe Plateau oben rechts in der Karte, um die volle Energie der B--C-Bindung über das Tal der Reaktanten."
- **Proposed:** „stiege auf das hohe Plateau oben rechts in der Karte, das um die volle Energie der B--C-Bindung über dem Tal der Reaktanten liegt."
- **Reason:** the phrase has no verb and first reads as „um … zu" (in order to); the accusative „über das Tal" says motion, not height.

### L14
- **Where:** ch11_01.tex:477–478
- **Severity:** should-fix
- **Now:** „Die Theorie des Übergangszustands fasst das genau."
- **Proposed:** „Die Theorie des Übergangszustands macht daraus eine quantitative Aussage."
- **Reason:** „etwas genau fassen" means to grasp something exactly; "makes this precise" is lost.

### L15
- **Where:** ch11_01.tex:537
- **Severity:** should-fix
- **Now:** „während der Entropiefaktor seine Breite enthält"
- **Proposed:** „während der Entropiefaktor die Breite des Passes enthält"
- **Reason:** „seine" attaches to the nearest masculine noun, „der Entropiefaktor", not to the pass.

### L16
- **Where:** ch11_01.tex:552–554
- **Severity:** should-fix
- **Now:** „statt der $\mathrm{e}\,k_\mathrm{B}T/h=\val{s111-q-ekTh-m}\times10^{\val{s111-q-ekTh-e}}\ \mathrm{s^{-1}}$ eines Passes ohne Entropiekosten."
- **Proposed:** „statt des Werts $\mathrm{e}\,k_\mathrm{B}T/h=\val{s111-q-ekTh-m}\times10^{\val{s111-q-ekTh-e}}\ \mathrm{s^{-1}}$ für einen Pass ohne Entropiekosten."
- **Reason:** the article „der" has no noun; a formula cannot carry the case.

### L17
- **Where:** ch11_01.tex:581–582
- **Severity:** should-fix
- **Now:** „Zwei Reaktantmoleküle, die nebeneinander diffundiert sind,"
- **Proposed:** „Zwei Reaktantmoleküle, die durch Diffusion zueinander gelangt sind,"
- **Reason:** „nebeneinander diffundieren" means diffusing side by side; the English means they diffused until they met.

### L18
- **Where:** ch11_01.tex:584–585
- **Severity:** should-fix
- **Now:** „Eine solche Begegnung in einer Flüssigkeit, die aus vielen Stößen besteht, heißt \term{Zusammentreffen}."
- **Proposed:** „Eine solche Begegnung mit ihren vielen Stößen heißt in einer Flüssigkeit \term{Zusammentreffen}."
- **Reason:** the relative clause attaches to „Flüssigkeit": a liquid that consists of many collisions.

### L19
- **Where:** ch11_02.tex:17–18
- **Severity:** should-fix
- **Now:** „indem er mit dem Substrat um dessen Bindungsstelle konkurriert."
- **Proposed:** „indem er mit dem Substrat um die Bindungsstelle des Enzyms konkurriert."
- **Reason:** „dessen" refers to the last noun, the substrate; the binding site is the enzyme's.

### L20
- **Where:** ch11_02.tex:503–506
- **Severity:** should-fix
- **Now:** „$\mathrm{E}+\mathrm{I}\rightleftharpoons\mathrm{EI}$, das die \term{Inhibitorkonstante} $K_\mathrm{i}=[\mathrm{E}][\mathrm{I}]/[\mathrm{EI}]$ kennzeichnet, die Dissoziationskonstante von EI."
- **Proposed:** „$\mathrm{E}+\mathrm{I}\rightleftharpoons\mathrm{EI}$, das durch die \term{Inhibitorkonstante} $K_\mathrm{i}=[\mathrm{E}][\mathrm{I}]/[\mathrm{EI}]$ gekennzeichnet ist, die Dissoziationskonstante von EI."
- **Reason:** subject and object of „kennzeichnet" cannot be told apart; the active reading says the equilibrium characterizes K_i.

### L21
- **Where:** ch11_02.tex:522–523
- **Severity:** should-fix
- **Now:** „konkurriert mit pABA um ihr aktives Zentrum."
- **Proposed:** „konkurriert mit pABA um das aktive Zentrum des Enzyms."
- **Reason:** between DHPS and „ihr" stand the feminine nouns „Aminobenzoesäure" and „Folsäure", so „ihr" attaches to an acid.

### L22
- **Where:** ch11_02.tex:573–574 (Aus der Praxis)
- **Severity:** should-fix
- **Now:** „Die Spezifitätskonstanten von Sul1 für ihr Substrat und für den Wirkstoff erzählen dieselbe Geschichte."
- **Proposed:** „Die Spezifitätskonstanten von Sul1 für sein Substrat und für den Wirkstoff zeigen dasselbe Bild."
- **Reason:** Sul1 is neuter two lines later („bevorzugt es sein Substrat", „seine volle Geschwindigkeit"); "tell the same story" is a calque.

### L23
- **Where:** ch11_03.tex:37–38
- **Severity:** should-fix
- **Now:** „Oszillationen brauchen daher ein Gemisch, das \term{fern vom Gleichgewicht} gehalten wird, in dem die Geschwindigkeiten"
- **Proposed:** „Oszillationen brauchen daher ein \term{fern vom Gleichgewicht} gehaltenes Gemisch, in dem die Geschwindigkeiten"
- **Reason:** „in dem" attaches to „Gleichgewicht", and an equilibrium in which forward rates exceed reverse rates is a contradiction.

### L24
- **Where:** ch11_03.tex:263–264
- **Severity:** should-fix
- **Now:** „zeigt, dass er Oszillationen Platz macht, wenn"
- **Proposed:** „zeigt, dass der stationäre Zustand Oszillationen Platz macht, wenn"
- **Reason:** the nearest masculine noun is „Rahmen" (des Buchs), not the steady state.

### L25
- **Where:** ch11_03.tex:387
- **Severity:** should-fix
- **Now:** „obwohl dort Bromid die Autokatalyse blockiert, wo Y sie speist."
- **Proposed:** „obwohl dort Bromid die Autokatalyse blockiert, während Y sie im Brüsselator speist."
- **Reason:** „dort … wo" makes it one place in which bromide blocks and Y feeds; the English contrasts the two models.

### L26
- **Where:** ch11_03.tex:175
- **Severity:** should-fix
- **Now:** „bei $[\mathrm{X}]=\val{s113-lv-x1}$, \val{s113-lv-x2} und \val{s113-lv-x3}, ergeben"
- **Proposed:** „bei $[\mathrm{X}]=\val{s113-lv-x1}$; \val{s113-lv-x2} und \val{s113-lv-x3} ergeben"
- **Reason:** prints „1,5, 2,2 und 3,2"; provisional rule v1.1 (OS item 7) asks for semicolons in lists of decimals, as the translator did elsewhere.

### L27
- **Where:** ch11_02_practice.tex:14; ch11_02_solutions.tex:14
- **Severity:** should-fix
- **Now:** „und warum ist die Antwort nur genähert?" / „Die Antwort ist aus drei Gründen nur genähert."
- **Proposed:** „und warum gilt die Antwort nur näherungsweise?" / „Die Antwort gilt aus drei Gründen nur näherungsweise."
- **Reason:** „genähert" as a predicate adjective is not idiomatic.

## Suggestions

### L28
- **Where:** ch11_01.tex:93 and 98
- **Severity:** suggestion
- **Now:** „gleich der Exponentialfunktion" / „Für genau diese Zählung ist die Exponentialfunktion exakt."
- **Proposed:** „gleich dem Exponentialfaktor" / „Für genau diese Zählung ist der Exponentialfaktor exakt."
- **Reason:** a fraction equals a number, not a function (pilot L10; term base C "Exponentialfaktor").

### L29
- **Where:** ch11_01.tex:111 (Mathe-Hinweis)
- **Severity:** suggestion
- **Now:** „teilen je \val{s111-ln10}\,$RT$ den Anteil durch zehn."
- **Proposed:** „sinkt der Anteil mit je \val{s111-ln10}\,$RT$ mehr an benötigter Energie auf ein Zehntel."
- **Reason:** „je 2,3 RT" as a plural subject is clumsy.

### L30
- **Where:** ch11_01.tex:132–133
- **Severity:** suggestion
- **Now:** „Der Anteil trägt also den steilen Anstieg, den Abschnitt~\ref{sec-ch10-arrhenius} gemessen hat."
- **Proposed:** „Der steile Anstieg, den Abschnitt~\ref{sec-ch10-arrhenius} gemessen hat, geht also auf den Anteil zurück."
- **Reason:** „einen Anstieg tragen" is a calque of "carries the climb".

### L31
- **Where:** ch11_01.tex:346–347
- **Severity:** suggestion
- **Now:** „während die bei \SI{\val{s111-T}}{\kelvin} gemessene, in derselben Datenbewertung, $\val{s111-k-oh-m}\times10^{\val{s111-k-oh-e}}\ \kcm$ beträgt"
- **Proposed:** „während die bei \SI{\val{s111-T}}{\kelvin} gemessene nach derselben Datenbewertung den Wert $\val{s111-k-oh-m}\times10^{\val{s111-k-oh-e}}\ \kcm$ hat"
- **Reason:** the inserted phrase between commas breaks the clause.

### L32
- **Where:** ch11_01.tex:450; ch11_01_solutions.tex:62–63
- **Severity:** suggestion
- **Now:** „beginnt sich der Abstand B--C schon zu dehnen" / „Der Abstand B--C beginnt sich früh zu dehnen"
- **Proposed:** „beginnt der Abstand B--C schon zu wachsen" / „Der Abstand B--C beginnt früh zu wachsen"
- **Reason:** a bond stretches, a distance grows.

### L33
- **Where:** ch11_01.tex:475–476
- **Severity:** suggestion
- **Now:** „nahe seiner Höhe"
- **Proposed:** „nahe der Passhöhe"
- **Reason:** „Höhe" also means height; the English means the top.

### L34
- **Where:** ch11_01.tex:497–499
- **Severity:** suggestion
- **Now:** „zerfällt die freie Aktivierungsenthalpie in die \term{Aktivierungsenthalpie} und die \term{Aktivierungsentropie}, $\Delta^\ddagger G=\Delta^\ddagger H-T\Delta^\ddagger S$."
- **Proposed:** „lässt sich die freie Aktivierungsenthalpie in die \term{Aktivierungsenthalpie} und die \term{Aktivierungsentropie} zerlegen, $\Delta^\ddagger G=\Delta^\ddagger H-T\Delta^\ddagger S$."
- **Reason:** in a kinetics chapter „zerfallen" first reads as decay.

### L35
- **Where:** ch11_01.tex:554–555
- **Severity:** suggestion
- **Now:** „Wassermoleküle in einer geordneten Anordnung um die reagierende Stelle festgehalten"
- **Proposed:** „Wassermoleküle geordnet um die reagierende Stelle festgehalten"
- **Reason:** „geordnete Anordnung" repeats itself.

### L36
- **Where:** ch11_01.tex:586
- **Severity:** suggestion
- **Now:** „Ihre Geschwindigkeitskonstante hängt dann"
- **Proposed:** „Die Geschwindigkeitskonstante einer solchen Reaktion hängt dann"
- **Reason:** after „die meisten Zusammentreffen … ihrer vielen Stöße", „Ihre" first reads as plural.

### L37
- **Where:** ch11_01.tex:600–601
- **Severity:** suggestion
- **Now:** „nahe der Obergrenze sagt daher, dass"
- **Proposed:** „nahe der Obergrenze zeigt daher, dass"
- **Reason:** a measured constant shows, it does not say.

### L38
- **Where:** ch11_02.tex:40–41
- **Severity:** suggestion
- **Now:** „ein Wert, den seine Autoren aus früheren Messungen ausgewertet haben."
- **Proposed:** „ein Wert, den seine Autoren durch Auswertung früherer Messungen gewonnen haben."
- **Reason:** one evaluates measurements, not a value from them.

### L39
- **Where:** ch11_02.tex:108–110
- **Severity:** suggestion
- **Now:** „denn $k_\mathrm{eff}$ wächst mit jeder Einheit, um die der pH-Wert fällt, um den Faktor zehn, und die Absenkung mit jeder Einheit um $RT\ln10$."
- **Proposed:** „denn mit jeder pH-Einheit weniger wächst $k_\mathrm{eff}$ um den Faktor zehn und die Absenkung um $RT\ln10$."
- **Reason:** „um die … um den Faktor" puts two „um" in one clause.

### L40
- **Where:** ch11_02.tex:155–156
- **Severity:** suggestion
- **Now:** „und Kürzen von Zähler und Nenner durch $k_\mathrm{des}$ ergibt"
- **Proposed:** „und Kürzen des Bruchs mit $k_\mathrm{des}$ ergibt"
- **Reason:** the German idiom is „mit … kürzen".

### L41
- **Where:** ch11_02.tex:180–181
- **Severity:** suggestion
- **Now:** „etwa \val{s112-bratio}-mal so klein"
- **Proposed:** „etwa um den Faktor \val{s112-bratio} kleiner"
- **Reason:** „240-mal so klein" is awkward German.

### L42
- **Where:** ch11_02.tex:272
- **Severity:** suggestion
- **Now:** „Sie wird oft als Dissoziationskonstante von ES gelesen,"
- **Proposed:** „Sie wird oft als Dissoziationskonstante von ES aufgefasst,"
- **Reason:** „gelesen" is a calque of "read as" (the following „Diese Lesart" can stay).

### L43
- **Where:** ch11_02.tex:276
- **Severity:** suggestion
- **Now:** „Gemessene Werte überspannen einen weiten Bereich,"
- **Proposed:** „Gemessene Werte reichen über einen weiten Bereich,"
- **Reason:** „überspannen" is a calque of "span".

### L44
- **Where:** ch11_02.tex:327
- **Severity:** suggestion
- **Now:** „Invertase spaltet Saccharose, die Reaktion von $\dechelfkunkat$;"
- **Proposed:** „Invertase spaltet Saccharose, also die Reaktion, zu der $\dechelfkunkat$ gehört;"
- **Reason:** „die Reaktion von k_unkat" is a calque of "the reaction of k_non".

### L45
- **Where:** ch11_02.tex:333–334
- **Severity:** suggestion
- **Now:** „diese Absenkung nimmt daher an, dass beide Konstanten nahe der Raumtemperatur gelten."
- **Proposed:** „für diese Absenkung nehmen wir daher an, dass beide Konstanten nahe der Raumtemperatur gelten."
- **Reason:** a lowering cannot assume anything.

### L46
- **Where:** ch11_02.tex:381–382 (Beispiel 11.2)
- **Severity:** suggestion
- **Now:** „und arbeitet dabei nur mit dem Anteil \val{s112-ca-frac} seiner Höchstgeschwindigkeit."
- **Proposed:** „und arbeitet dabei nur mit dem \val{s112-ca-frac}-Fachen seiner Höchstgeschwindigkeit."
- **Reason:** „mit dem Anteil 0,097" is stiff.

### L47
- **Where:** ch11_02.tex:437–438
- **Severity:** suggestion
- **Now:** „formte das übliche Verfahren Gl.~\ref{eq-ch11-cat-mm} in eine Gerade um."
- **Proposed:** „brachte das übliche Verfahren Gl.~\ref{eq-ch11-cat-mm} in die Form einer Geradengleichung."
- **Reason:** an equation is not formed into a line.

### L48
- **Where:** ch11_02.tex:492–494
- **Severity:** suggestion
- **Now:** „mit einer Standardabweichung von \SI{\val{s112-mc-sdwl}}{\milli\mole\per\litre} und Fehltreffern in \val{s112-mc-out-wl}\,\% der Läufe."
- **Proposed:** „mit einer Standardabweichung von \SI{\val{s112-mc-sdwl}}{\milli\mole\per\litre}, und sie verfehlt das wahre $K_\mathrm{M}$ in \val{s112-mc-out-wl}\,\% der Läufe."
- **Reason:** „Fehltreffer" is not a usual word; the sentence before already uses „verfehlt".

### L49
- **Where:** ch11_02_practice.tex:26–27; ch11_02_solutions.tex:37–38
- **Severity:** suggestion
- **Now:** „wie viel hält die Oberfläche dann pro Kilogramm, wenn eine voll bedeckte Oberfläche \SI{\val{s112-nsat}}{\mole\per\kilo\gram} hält?" / „Die Oberfläche hält dann"
- **Proposed:** „wie viel Kohlenstoffdioxid adsorbiert der Zeolith dann pro Kilogramm, wenn eine voll bedeckte Oberfläche \SI{\val{s112-nsat}}{\mole\per\kilo\gram} aufnimmt?" / „Der Zeolith adsorbiert dann"
- **Reason:** „halten" for an adsorbed amount is a calque of "hold"; "per kilogram" belongs to the zeolite.

### L50
- **Where:** ch11_02_solutions.tex:81–82
- **Severity:** suggestion
- **Now:** „trägt daher den längsten, $\val{s112-p5-q1}/\val{s112-p5-q5}=\val{s112-p5-bar}$-mal so lang wie der des Punkts bei"
- **Proposed:** „trägt daher den längsten, einen $\val{s112-p5-q1}/\val{s112-p5-q5}=\val{s112-p5-bar}$-mal so langen wie den des Punkts bei"
- **Reason:** the predicative „so lang wie der" does not agree with the accusative object.

### L51
- **Where:** ch11_01_solutions.tex:97–98
- **Severity:** suggestion
- **Now:** „nimmt den größten Teil des Vorsprungs wieder zurück, aber nicht alles."
- **Proposed:** „nimmt den größten Teil des Vorsprungs wieder zurück, aber nicht den ganzen."
- **Reason:** „alles" does not refer back to „Vorsprung".

### L52
- **Where:** ch11_03.tex:33
- **Severity:** suggestion
- **Now:** „relaxiert glatt dorthin"
- **Proposed:** „relaxiert ohne Schwingungen dorthin"
- **Reason:** „glatt" means smooth in the mathematical sense; the point is the absence of oscillations.

### L53
- **Where:** ch11_03.tex:58–59 (Häufiger Irrtum)
- **Severity:** suggestion
- **Now:** „etwa dem ${\val{s113-ratio-bro3-m}\times10^{\val{s113-ratio-bro3-e}}}$-Fachen, und"
- **Proposed:** „etwa dem ${\val{s113-ratio-bro3-m}\times10^{\val{s113-ratio-bro3-e}}}$-Fachen der Bromidkonzentration, und"
- **Reason:** the reference of „-Fachen" is left implicit, and the last-named quantity is the bromate itself.

### L54
- **Where:** ch11_03.tex:160 (Mathe-Hinweis)
- **Severity:** suggestion
- **Now:** „ein Zyklus, der sich unendlich wiederholt"
- **Proposed:** „ein Zyklus, der sich ohne Ende wiederholt"
- **Reason:** „sich unendlich wiederholen" is not idiomatic.

### L55
- **Where:** ch11_03.tex:240
- **Severity:** suggestion
- **Now:** „wandern in die Konzentrationen der Vorräte."
- **Proposed:** „wandern in die konstant gehaltenen Konzentrationen $[\mathrm{A}]$ und $[\mathrm{B}]$."
- **Reason:** „Vorräte" (terms_new) is not used for reservoir species in German kinetics; the plain description is clearer.

### L56
- **Where:** ch11_03.tex:380–381
- **Severity:** suggestion
- **Now:** „Die Form der Schleife erzählt den zeitlichen Verlauf aus Abbildung~\ref{fig-ch11-osc-euler}a noch einmal."
- **Proposed:** „Die Form der Schleife spiegelt den zeitlichen Verlauf aus Abbildung~\ref{fig-ch11-osc-euler}a wider."
- **Reason:** "retells" is a calque.

### L57
- **Where:** ch11_03.tex:399–400
- **Severity:** suggestion
- **Now:** „die Reaktion gehört daher in einen Abzug, mit Schutzbrille."
- **Proposed:** „man arbeitet daher im Abzug und mit Schutzbrille."
- **Reason:** the tacked-on „mit Schutzbrille" belongs to the person, not the reaction.

### L58
- **Where:** ch11_03.tex:413 and 425 (table caption)
- **Severity:** suggestion
- **Now:** „in Umrissen"
- **Proposed:** „in Grundzügen"
- **Reason:** the usual German phrase for "in outline".

### L59
- **Where:** ch11_03.tex:420
- **Severity:** suggestion
- **Now:** „der Mechanismus zerfällt in drei Prozesse."
- **Proposed:** „der Mechanismus gliedert sich in drei Prozesse."
- **Reason:** as L34: „zerfallen" reads as decomposition in a chemistry text.

### L60
- **Where:** ch11_03.tex:515–516 (Beispiel 11.3)
- **Severity:** suggestion
- **Now:** „Die gleichen Geschwindigkeiten markieren einen Umschaltpunkt"
- **Proposed:** „Die Gleichheit der beiden Geschwindigkeiten markiert einen Umschaltpunkt"
- **Reason:** "the equal rates" means the condition of equality; „die gleichen Geschwindigkeiten" reads as "the same rates".

### L61
- **Where:** ch11_03.tex:519
- **Severity:** suggestion
- **Now:** „stirbt es ab"
- **Proposed:** „verschwindet es"
- **Reason:** „absterben" is biological.

### L62
- **Where:** titles (`checks/ch11/titles.md`; ch11_02.tex:20, 136, 212, 281)
- **Severity:** suggestion
- **Now / Proposed:** „Ein schnellerer Weg zum selben Ziel" → „Katalysator und Gleichgewicht"; „Moleküle auf einer Oberfläche" → „Adsorption und Langmuir-Isotherme"; „Die Stickstoff-Dreifachbindung am Eisen" → „Ammoniaksynthese am Eisen"; Herleitung 11.2 „Geschwindigkeit einer Enzymreaktion mit Sättigung" → „Die Michaelis-Menten-Gleichung"
- **Reason:** §5a: these four are close translations of the English; standard terms make shorter titles like those of German lecture notes. The other 25 titles are good (see below).

## Judgment of the translator's notes (`notes.md`)

1. Übergangszustand with „(aktivierter Komplex, eine ältere Bezeichnung)": **accept** (term base).
2. Zusammentreffen as the `\term`: **accept**. "encounter ceiling/limit" as „Obergrenze der Zusammentreffen": **proposal**: „diffusionskontrollierte Obergrenze" (L8).
3. A_Stoß, k_unkat, Δ‡G_unkat, [Br⁻]_krit, v_hin/v_rück, k_Fructose, „1 Jahr": **accept** (§4a).
4. cat and ads/des explained once: **accept**. „app von engl. *apparent*": **accept**; app should be added to the §4a list (for OS 1).
5. „katalytische Proficiency (von engl. *proficiency*, Leistungsfähigkeit)": **accept** as the locked term; the third English hint in 11.2 is mandated by the term base (for OS 3).
6. „(nach Field, Kőrös und Noyes)": **accept**; the term base asks to spell out FKN once, and the names are correct.
7. Semicolons in decimal lists: **accept**, consistent with provisional rule v1.1; one list was missed (L26).
8. Example titles as noun phrases and sober subsection titles in 11.3: **accept**; four 11.2 titles could be plainer (L62).
9. Höhenlinienkarte/Höhenlinie: **accept** (free sources write „Höhenlinienansicht", „Konturplot"; the hiking-map comparison makes „Höhenlinie" right). The figure strings should use the same words.

Tool notes in `notes.md` (numbers_de.py false alarm on `p{0.38\textwidth}`, wrong file name in `strings/README.md`): correct observations; not language matters.

## Judgment of the new terms (`terms_new.md`, 30 rows)

Accepted as proposed (28 rows): Höhenlinienkarte/Höhenlinie; Pass, Passhöhe, Sattelpunkt, Tal, Kamm, Plateau;
kollineare Atomübertragung; Stoßdurchmesser des Paares; Stoßparameter; streifender Stoß; Geschwindigkeitskonstante
der Stöße; Boltzmann-Faktor (the English names it; for OS 5); scheinbare Michaelis-Konstante; Massenbilanz;
Invertzuckersirup; Carboanhydrase II; Dihydropteroat-Synthase (DHPS); para-Aminobenzoesäure (pABA), Folsäure;
Sulfonamide; Zeolith H-Y, Alumosilicat; Reaktor; Durchflussreaktor, geschlossener Ansatz; Trajektorie,
Erhaltungsgröße; Schritt, Schrittweite; Spitze; bromige Säure, hypobromige Säure, Disproportionierung; Ferroin,
Ferriin, Cer-Ionen; Prozess A, B, C; Abzug, Schutzbrille; Petrischale; Teilbild; Messverfahren.

Proposals (2 rows): "reservoir concentrations" → describe as „die konstant gehaltenen Konzentrationen [A] und [B]"
instead of „Konzentrationen der Vorräte" (L55). "rate enhancement" → „Beschleunigung" is acceptable in running text;
where it names the ratio k_cat/k_unkat (Ü11 trehalase, its solution) „Beschleunigungsfaktor" would be clearer
(editor's choice, no separate flag).

## Titles (§5a)

Good as they stand: the chapter title, 11.1 and all its subsections, Herleitung 11.1, Beispiel 11.1, Section 11.2,
„Enzymkinetik und Sättigung", „Konstanten aus Anfangsgeschwindigkeiten", „Wirkstoff und Substrat in Konkurrenz",
„Sulfonamide und resistente Enzyme", Section 11.3 and all its subsections and Beispiel 11.3. Beispiel 11.2 changes with
L8; four 11.2 titles have suggestions (L62).

## Counts

| Severity | Count |
| --- | --- |
| error | 7 |
| should-fix | 20 |
| suggestion | 35 |
| **total** | **62** |

## Verdict

The physics of Chapter 11 is carried over faithfully: signs, limits, inequalities, the direction of the cycles and every
number key match the English, and the prose reads mostly like a German chemist's textbook, with the term base and the
wir/Sie register kept. The seven errors are local and easy to fix: one English word value in the print, three places
where a species label or material name runs into the arithmetic, a term clash („Säurekonstante" for k_H⁺), „Gleichgewichtspunkt"
in a section whose point is that the oscillation is far from equilibrium, and an additive „ebenso viel länger" for a
factor. Beyond these, the recurring defect is again pronouns and relative clauses that attach to the wrong noun
(L15, L18, L19, L21–L24); once errors and should-fix items are applied, the chapter is ready for OS.

## For OS (unsure, at most 5)

1. Subscript **app** in K_M,app: the translator explains it once („app von engl. *apparent*"); add app to the §4a list of
   explained English subscripts? (recommend yes)
2. **t_c** (duration of one cycle, V11 on Lotka-Volterra averages): c abbreviates English "cycle"; keep (like i, f, D16)
   or write t_Z? (recommend keep: one challenge only)
3. **katalytische Proficiency**: locked with a weak source; keep with the word explanation, or use „katalytische
   Leistungsfähigkeit" with the English once?
4. **Table 11.3 column heads**: the translator replaced "Rate of X/Y" by $\mathrm{d}[\mathrm{X}]/\mathrm{d}t$ to avoid
   overfull lines; same meaning, but a change of form from the English. Accept?
5. **Boltzmann-Faktor** in the 11.1 Mathe-Hinweis: the term base forbids it for the exponential factor of the Arrhenius
   equation, but here the English itself says "is a Boltzmann factor". Keep (recommend yes)?

## English-source issues

- `book/src/ch11_01.tex:161` (Derivation 11.1): "In the molar relative energy $E=N_\mathrm{A}\mu v^2/2$, the exponent is
  $E/(RT)$": the exponent of $\exp(-\mu v^2/(2k_\mathrm{B}T))$ is $-E/(RT)$. Loose, not wrong in context; the German
  copies it.
- No other error found; the translator's `english_issues.md` (no errors) is confirmed.
