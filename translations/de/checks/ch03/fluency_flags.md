# Fluency flags, Chapter 3 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md` (sections A, B, F–I in full; C in part; D and E not relevant here), and OS's judgment of the Chapter 10
  pilot flags, `translations/de/checks/ch10/fluency_sample_os.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch03_opener.tex`,
  `ch03_01.tex` … `ch03_03.tex`, `ch03_01_practice.tex` … `ch03_03_practice.tex`, `ch03_01_solutions.tex` …
  `ch03_03_solutions.tex` (working-tree state of 2026-11-24, including the uncommitted change to `ch03_02.tex`);
  English counterparts in `book/src/`
- Format: **Now** and **Proposed** are code blocks; line breaks inside them are the file's own line breaks (Now) or
  the intended ones (Proposed). Every **Now** is an exact substring that occurs once in its file, and no two flags
  overlap, so the flags can be applied in any order (checked by script). Every `\val`, `\SI`, `\ref`, `\label`,
  `\term`, `\engl` and every math delimiter is kept (counted by script); no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions, formulas or values misplaced (§3c, §3a); (C) nested relatives, participle insertions and chains; (D) calques; (E) English information order; (F) same stem twice, redundant words; (G) nominal style; (H) ambiguous pronoun (role 0.2 rule).
- Pronoun rule (role 0.2): no proposal introduces a relative pronoun that can point to two nouns or be read as
  subject and object. Pattern H flags remove such pronouns that are already in the text.

## Flags

### ch03_opener.tex

**F1** · Where: ch03_opener.tex:4–5 · Severity: suggestion · Pattern: A
Now:
```tex
{Ein Gramm Fett setzt \val{s32-fat-sugar}-mal so viel Energie frei wie ein Gramm Zucker, und eine
Anlage, die am Tag
```
Proposed:
```tex
{Ein Gramm Fett setzt \val{s32-fat-sugar}-mal so viel Energie frei wie ein Gramm Zucker. Eine
Anlage, die am Tag
```
Reason: two unrelated facts in one sentence; German starts the second as its own sentence.

**F2** · Where: ch03_opener.tex:11 · Severity: suggestion · Pattern: H
Now:
```tex
die Wärmekapazität als ihre Steigung gegen die Temperatur
```
Proposed:
```tex
die Wärmekapazität als Steigung der Enthalpie gegen die Temperatur
```
Reason: "ihre" can point to "Wärme" as well as "Enthalpie"; naming the noun removes the doubt.

### ch03_01.tex

**F3** · Where: ch03_01.tex:8–11 · Severity: should-fix · Pattern: D
Now:
```tex
Ein Mol flüssiges Wasser von \SI{\val{s31-lead-T}}{\kelvin} bis zu seinem
Normalsiedepunkt, \SI{\val{s31-w-Tb}}{\kelvin}, zu erwärmen, erfordert \SI{\val{s31-lead-warm}}{\kilo\joule}
Wärme; dasselbe Mol am Siedepunkt in Dampf zu verwandeln, erfordert weitere
\SI{\val{s31-w-dvap}}{\kilo\joule}, \val{s31-lead-ratio}-mal so viel.
```
Proposed:
```tex
Um ein Mol flüssiges Wasser von \SI{\val{s31-lead-T}}{\kelvin} auf seinen
Normalsiedepunkt von \SI{\val{s31-w-Tb}}{\kelvin} zu erwärmen, sind \SI{\val{s31-lead-warm}}{\kilo\joule}
Wärme nötig; um dasselbe Mol am Siedepunkt in Dampf zu verwandeln, sind weitere
\SI{\val{s31-w-dvap}}{\kilo\joule} nötig, \val{s31-lead-ratio}-mal so viel.
```
Reason: English gerund subjects ("Warming a mole ... takes") rendered as "zu erwärmen, erfordert"; the reader waits for the verb.

**F4** · Where: ch03_01.tex:14–15 · Severity: suggestion · Pattern: A
Now:
```tex
Tabellen solcher Enthalpieänderungen beziehen sich auf vereinbarte
Standardbedingungen, und weil die Enthalpie
```
Proposed:
```tex
Tabellen solcher Enthalpieänderungen beziehen sich auf vereinbarte
Standardbedingungen. Weil die Enthalpie
```
Reason: ", und weil" joins two separate statements; two sentences read more easily.

**F5** · Where: ch03_01.tex:35 · Severity: suggestion · Pattern: F
Now:
```tex
Die meisten Tabellen nennen ihre Werte für \SI{\val{s31-T0}}{\kelvin}, genau \SI{\val{s31-T0-c}}{\celsius}, und diese vereinbarte Temperatur ist so verbreitet, dass sie oft nicht eigens genannt wird.
```
Proposed:
```tex
Die meisten Tabellen geben ihre Werte für \SI{\val{s31-T0}}{\kelvin} an (genau \SI{\val{s31-T0-c}}{\celsius}); diese vereinbarte Temperatur ist so verbreitet, dass sie oft nicht eigens genannt wird.
```
Reason: "nennen" three times in two sentences, and the Celsius value trails as an apposition.

**F6** · Where: ch03_01.tex:36–38 · Severity: should-fix · Pattern: B
Now:
```tex
Die IUPAC lässt
ein zweites Zeichen als gleichwertig zu, das Plimsoll-Zeichen (ein kleiner Kreis, durchkreuzt von
einem waagerechten Strich, der über ihn hinausragt), und viele andere Bücher verwenden es.
```
Proposed:
```tex
Die IUPAC lässt
ein zweites Zeichen als gleichwertig zu: das Plimsoll-Zeichen (ein kleiner Kreis, durchkreuzt von
einem waagerechten Strich, der über ihn hinausragt). Viele andere Bücher verwenden es.
```
Reason: the name stands after the separable verb as an English apposition, and ", und viele" then attaches to the parenthesis.

**F7** · Where: ch03_01.tex:50–52 · Severity: should-fix · Pattern: B
Now:
```tex
Eine Standardenthalpieänderung $\Delta H^\circ$ ist die Enthalpieänderung, wenn sich die
Ausgangsstoffe, jeder rein und in seinem Standardzustand, in die Endstoffe umwandeln, jeder rein und
in seinem Standardzustand, alles bei einer einzigen Temperatur.
```
Proposed:
```tex
Eine Standardenthalpieänderung $\Delta H^\circ$ ist die Enthalpieänderung, wenn sich die
Ausgangsstoffe in die Endstoffe umwandeln, wobei jeder Stoff rein und in seinem Standardzustand
vorliegt und alles bei einer einzigen Temperatur abläuft.
```
Reason: three English absolute phrases ("each pure and in its standard state", twice, "all at one temperature") split the clause.

**F8** · Where: ch03_01.tex:55–57 · Severity: suggestion · Pattern: A
Now:
```tex
Eine Standardenthalpieänderung
ist eine Eigenschaft der Stoffe allein, frei von den Einzelheiten eines bestimmten Experiments, und
gerade das macht es lohnend, sie zu tabellieren.
```
Proposed:
```tex
Eine Standardenthalpieänderung
ist eine Eigenschaft der Stoffe allein und hängt nicht von den Einzelheiten eines bestimmten Experiments ab.
Gerade deshalb lohnt es sich, sie zu tabellieren.
```
Reason: apposition "frei von ..." plus ", und gerade das" chain; the conclusion reads better as its own sentence.

**F9** · Where: ch03_01.tex:65–68 · Severity: suggestion · Pattern: B
Now:
```tex
Die \term{Verdampfungsenthalpie} (oft Verdampfungswärme genannt) ist
$\Delta_\mathrm{vap}H=H_\mathrm{m}(\mathrm{g})-H_\mathrm{m}(\mathrm{l})$ (vap von engl.
\engl{\textit{vaporization}}), die Differenz der molaren Enthalpien von Dampf und Flüssigkeit bei derselben
Temperatur und demselben Druck.
```
Proposed:
```tex
Die \term{Verdampfungsenthalpie} (oft Verdampfungswärme genannt) ist die Differenz der molaren
Enthalpien von Dampf und Flüssigkeit bei derselben Temperatur und demselben Druck,
$\Delta_\mathrm{vap}H=H_\mathrm{m}(\mathrm{g})-H_\mathrm{m}(\mathrm{l})$ (vap von engl.
\engl{\textit{vaporization}}).
```
Reason: the definition in words trails after formula and gloss as an apposition; German states the definition, then the formula.

**F10** · Where: ch03_01.tex:70–71 · Severity: suggestion · Pattern: B
Now:
```tex
\term{Sublimationsenthalpie}, für den Übergang vom Festkörper in
den Dampf, ist
```
Proposed:
```tex
\term{Sublimationsenthalpie} für den Übergang vom Festkörper in
den Dampf ist
```
Reason: the commas copy the English parenthetical; in German the phrase belongs to the noun.

**F11** · Where: ch03_01.tex:77–79 · Severity: suggestion · Pattern: B
Now:
```tex
Am Tripelpunkt des Wassers, \SI{\val{s31-tp-T}}{\kelvin}, ist die
Verdampfungsenthalpie, \SI{\val{s31-tp-vap}}{\kilo\joule\per\mole}, demnach
\val{s31-tp-ratio}-mal so groß wie die Schmelzenthalpie, \SI{\val{s31-tp-fus}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
Am Tripelpunkt des Wassers (\SI{\val{s31-tp-T}}{\kelvin}) ist die
Verdampfungsenthalpie mit \SI{\val{s31-tp-vap}}{\kilo\joule\per\mole} demnach
\val{s31-tp-ratio}-mal so groß wie die Schmelzenthalpie mit \SI{\val{s31-tp-fus}}{\kilo\joule\per\mole}.
```
Reason: three comma-enclosed values in one sentence read as English appositions.

**F12** · Where: ch03_01.tex:87–88 · Severity: suggestion · Pattern: B
Now:
```tex
und braucht doch mehr Enthalpie zum Verdampfen, \SI{\val{s31-tab-meoh-dvap}}{\kilo\joule\per\mole}
gegenüber \SI{\val{s31-tab-bz-dvap}}{\kilo\joule\per\mole}, weil
```
Proposed:
```tex
und braucht zum Verdampfen doch mehr Enthalpie (\SI{\val{s31-tab-meoh-dvap}}{\kilo\joule\per\mole}
gegenüber \SI{\val{s31-tab-bz-dvap}}{\kilo\joule\per\mole}), weil
```
Reason: the two values hang after the verb phrase; in parentheses they stay with "Enthalpie".

**F13** · Where: ch03_01.tex:121–122 · Severity: suggestion · Pattern: B
Now:
```tex
Beide übertreffen den
Wert am Siedepunkt, \SI{\val{s31-w-dvap}}{\kilo\joule\per\mole}, denn
```
Proposed:
```tex
Beide übertreffen den
Wert von \SI{\val{s31-w-dvap}}{\kilo\joule\per\mole} am Siedepunkt, denn
```
Reason: value as trailing apposition (§3c); it belongs to "Wert".

**F14** · Where: ch03_01.tex:139–141 · Severity: suggestion · Pattern: A
Now:
```tex
Ein Festkörper kann unmittelbar in den
Dampf übergehen, oder er kann erst schmelzen und dann verdampfen, und bei gegebener Temperatur führen
beide Wege
```
Proposed:
```tex
Ein Festkörper kann unmittelbar in den
Dampf übergehen oder erst schmelzen und dann verdampfen. Bei gegebener Temperatur führen
beide Wege
```
Reason: three main clauses joined by ", oder" and ", und".

**F15** · Where: ch03_01.tex:151–152 · Severity: should-fix · Pattern: C
Now:
```tex
Die Schmelzenthalpie am Schmelzpunkt, zur Verdampfungsenthalpie am Siedepunkt addiert,
ergibt die Sublimationsenthalpie bei keiner der beiden Temperaturen.
```
Proposed:
```tex
Addieren wir die Schmelzenthalpie am Schmelzpunkt zur Verdampfungsenthalpie am Siedepunkt,
so erhalten wir die Sublimationsenthalpie bei keiner der beiden Temperaturen.
```
Reason: participle insertion ("..., zur ... addiert,") copies "added to"; the reader must reparse the subject.

**F16** · Where: ch03_01.tex:164–165 · Severity: suggestion · Pattern: B
Now:
```tex
nicht, sondern sublimiert, bei etwa
\SI{\val{s31-co2-T}}{\kelvin}
```
Proposed:
```tex
nicht, sondern sublimiert bei etwa
\SI{\val{s31-co2-T}}{\kelvin}
```
Reason: the comma copies the English; the temperature belongs to "sublimiert".

**F17** · Where: ch03_01.tex:165–168 · Severity: should-fix · Pattern: B
Now:
```tex
Seine Sublimationsenthalpie
dort, \SI{\val{s31-co2-sub}}{\kilo\joule\per\mole}, entspricht \SI{\val{s31-co2-kg}}{\kilo\joule} pro
Kilogramm, \val{s31-co2-ice-ratio}-mal so viel wie die \SI{\val{s31-ice-fus-kg}}{\kilo\joule}, die ein
Kilogramm Eis beim Schmelzen aufnimmt.
```
Proposed:
```tex
Seine Sublimationsenthalpie
bei dieser Temperatur beträgt \SI{\val{s31-co2-sub}}{\kilo\joule\per\mole}, also \SI{\val{s31-co2-kg}}{\kilo\joule} pro
Kilogramm; das ist \val{s31-co2-ice-ratio}-mal so viel wie die \SI{\val{s31-ice-fus-kg}}{\kilo\joule}, die ein
Kilogramm Eis beim Schmelzen aufnimmt.
```
Reason: "dort" plus a value apposition before the verb, then a trailing comparison: three English appositions in a row.

**F18** · Where: ch03_01.tex:183–186 · Severity: should-fix · Pattern: B
Now:
```tex
Dieser Wert ist die
\term{Standardverbrennungsenthalpie} von Methan, $\Delta_\mathrm{c}H^\circ$ (c hier von engl.
\engl{\textit{combustion}}, Verbrennung), die Enthalpieänderung, wenn ein Mol eines Stoffes in Sauerstoff vollständig verbrennt, mit jeder Spezies in ihrem Standardzustand, hier zu gasförmigem
Kohlenstoffdioxid und flüssigem Wasser bei \SI{\val{s31-T0}}{\kelvin}.
```
Proposed:
```tex
Dieser Wert ist die
\term{Standardverbrennungsenthalpie} $\Delta_\mathrm{c}H^\circ$ von Methan (c hier von engl.
\engl{\textit{combustion}}, Verbrennung). Die Standardverbrennungsenthalpie ist die Enthalpieänderung, wenn ein Mol eines Stoffes in Sauerstoff vollständig verbrennt und jede Spezies in ihrem Standardzustand vorliegt; Methan verbrennt hier zu gasförmigem
Kohlenstoffdioxid und flüssigem Wasser bei \SI{\val{s31-T0}}{\kelvin}.
```
Reason: symbol after the wrong noun (§3c) and a chain of three trailing appositions; "hier zu gasförmigem ..." has no verb to attach to.

**F19** · Where: ch03_01.tex:193–194 · Severity: suggestion · Pattern: B
Now:
```tex
$\nu_\mathrm{B}$, ihren Koeffizienten in
der Gleichung mit Vorzeichen, negativ
```
Proposed:
```tex
$\nu_\mathrm{B}$: ihren Koeffizienten in
der Gleichung, versehen mit einem Vorzeichen, negativ
```
Reason: "einen ... Koeffizienten ν_B, ihren Koeffizienten" reads as a repetition; the colon marks the definition.

**F20** · Where: ch03_01.tex:198–199 · Severity: suggestion · Pattern: D
Now:
```tex
$\xi$, in Mol,
misst,
```
Proposed:
```tex
$\xi$ (in Mol)
misst,
```
Reason: ", in Mol," copies the English commas and splits subject and verb.

**F21** · Where: ch03_01.tex:220–223 · Severity: should-fix · Pattern: D
Now:
```tex
Eine
Gleichung umzukehren vertauscht Reaktanten und Produkte; das kehrt das Vorzeichen jedes $\nu_\mathrm{B}$
um und damit das der ganzen Summe. Eine Gleichung mit einem Faktor zu multiplizieren multipliziert
jedes $\nu_\mathrm{B}$ und damit die ganze Summe mit diesem Faktor.
```
Proposed:
```tex
Kehren wir
eine Gleichung um, so vertauschen sich Reaktanten und Produkte; das kehrt das Vorzeichen jedes $\nu_\mathrm{B}$
um und damit das der ganzen Summe. Multiplizieren wir eine Gleichung mit einem Faktor, so werden
jedes $\nu_\mathrm{B}$ und damit die ganze Summe mit diesem Faktor multipliziert.
```
Reason: English gerund subjects ("Reversing an equation exchanges"); "zu multiplizieren multipliziert" stumbles.

**F22** · Where: ch03_01.tex:242–243 · Severity: suggestion · Pattern: H
Now:
```tex
denn Wasser, das als Dampf
entsteht, nimmt die Verdampfungsenthalpie mit, die flüssiges Wasser freigesetzt hätte.
```
Proposed:
```tex
denn Wasser, das als Dampf
entsteht, nimmt die Verdampfungsenthalpie mit, die bei der Bildung von flüssigem Wasser freigesetzt worden wäre.
```
Reason: "die flüssiges Wasser freigesetzt hätte": "die" can be read as subject or object.

**F23** · Where: ch03_01.tex:253–254 · Severity: suggestion · Pattern: H
Now:
```tex
und
das beschreibt die Thermodynamik nicht.
```
Proposed:
```tex
und
darüber sagt die Thermodynamik nichts.
```
Reason: "das beschreibt die Thermodynamik nicht" can first be read with "das" as subject.

**F24** · Where: ch03_01.tex:261–262 · Severity: should-fix · Pattern: E
Now:
```tex
Eine Reaktion, die in mehreren Schritten abläuft oder die wir uns nur als Folge von Schritten denken,
hat eine Reaktionsenthalpie, die gleich der Summe der Reaktionsenthalpien der Schritte ist.
```
Proposed:
```tex
Läuft eine Reaktion in mehreren Schritten ab oder denken wir sie uns nur als Folge von Schritten,
so ist ihre Reaktionsenthalpie gleich der Summe der Reaktionsenthalpien der Schritte.
```
Reason: two relative clauses before the verb and "hat eine Reaktionsenthalpie, die gleich ... ist" ("has a reaction enthalpy equal to").

**F25** · Where: ch03_01.tex:263–264 · Severity: suggestion · Pattern: D
Now:
```tex
sondern eine
Folge des ersten Hauptsatzes, vermittelt durch die Eigenschaft der Enthalpie, eine Zustandsfunktion zu sein (der Mathe-Hinweis zu
```
Proposed:
```tex
sondern eine
Folge des ersten Hauptsatzes, weil die Enthalpie eine Zustandsfunktion ist (der Mathe-Hinweis zu
```
Reason: "vermittelt durch die Eigenschaft ..., ... zu sein" is a calque of "through the state-function property".

**F26** · Where: ch03_01.tex:281–286 · Severity: should-fix · Pattern: E
Now:
```tex
Hefe wandelt Glucose in Ethanol und Kohlenstoffdioxid um,
\begin{eqchain*}
  &\mathrm{C_6H_{12}O_6(s)}\eqbreak
  &\quad\rightarrow2\,\mathrm{C_2H_5OH(l)}+2\,\mathrm{CO_2(g)},
\end{eqchain*}
in einer langsamen Reaktion, deren Wärme in einer verdünnten Gärlösung schwer direkt zu messen ist.
```
Proposed:
```tex
Hefe wandelt Glucose in einer langsamen Reaktion in Ethanol und Kohlenstoffdioxid um,
\begin{eqchain*}
  &\mathrm{C_6H_{12}O_6(s)}\eqbreak
  &\quad\rightarrow2\,\mathrm{C_2H_5OH(l)}+2\,\mathrm{CO_2(g)}.
\end{eqchain*}
Die Wärme dieser Reaktion ist in einer verdünnten Gärlösung schwer direkt zu messen.
```
Reason: "in einer langsamen Reaktion, deren ..." trails after the closed verb "um" and a displayed equation.

**F27** · Where: ch03_01.tex:317–318 · Severity: suggestion · Pattern: H
Now:
```tex
der Enthalpie frei, die die
Verbrennung der Glucose freisetzen würde.
```
Proposed:
```tex
der Enthalpie frei, die bei der
Verbrennung der Glucose freigesetzt würde.
```
Reason: "die die Verbrennung ... freisetzen würde": the relative "die" can be read as subject.

**F28** · Where: ch03_01.tex:330–332 · Severity: should-fix · Pattern: A
Now:
```tex
Eine Folge von Schritten, die zu den
Stoffen zurückführt, von denen sie ausging, bildet einen Kreisprozess, und die
Reaktionsenthalpien eines solchen Kreisprozesses müssen sich zu null addieren,
```
Proposed:
```tex
Führt eine Folge von Schritten zu den
Stoffen zurück, von denen sie ausging, so bildet sie einen Kreisprozess. Die
Reaktionsenthalpien eines solchen Kreisprozesses müssen sich zu null addieren,
```
Reason: two nested relative clauses before the verb, then ", und" into a second long statement.

**F29** · Where: ch03_01.tex:338–340 · Severity: should-fix · Pattern: H
Now:
```tex
Die beiden
Änderungen unterscheiden sich um die Volumenarbeit gegen die Umgebung, die in der Enthalpie enthalten
ist, in der inneren Energie aber nicht.
```
Proposed:
```tex
Die beiden
Änderungen unterscheiden sich um die Volumenarbeit gegen die Umgebung; diese Arbeit ist in der Enthalpie enthalten,
in der inneren Energie aber nicht.
```
Reason: "die" refers to "Volumenarbeit" but first attaches to the nearer "Umgebung".

**F30** · Where: ch03_01.tex:348–349 · Severity: should-fix · Pattern: D
Now:
```tex
(Gl.~\ref{eq-ch01-ide-law}), und das Volumen der
Flüssigkeit zu vernachlässigen ändert diese Arbeit nur um \val{s31-w-Vl-pct}\,\%.
```
Proposed:
```tex
(Gl.~\ref{eq-ch01-ide-law}). Vernachlässigen wir das Volumen der
Flüssigkeit, so ändert sich diese Arbeit nur um \val{s31-w-Vl-pct}\,\%.
```
Reason: gerund subject ("neglecting the volume ... changes") rendered as an infinitive subject after ", und".

**F31** · Where: ch03_01.tex:364 · Severity: suggestion · Pattern: D
Now:
```tex
Mit dieser Zahl sind Reaktionsenthalpie und Reaktionsenergie verknüpft durch
```
Proposed:
```tex
Mit dieser Zahl gilt für Reaktionsenthalpie und Reaktionsenergie
```
Reason: "verknüpft durch [Gleichung]" is the "related by" calque; "gilt" introduces the equation naturally.

**F32** · Where: ch03_01.tex:402–404 · Severity: suggestion · Pattern: H
Now:
```tex
Bei
konstantem Druck drückt die Umgebung dann nach, während das Gas schrumpft, und die Arbeit, die sie am
System verrichtet, verlässt es wieder als zusätzliche Wärme.
```
Proposed:
```tex
Bei
konstantem Druck drückt die Umgebung dann nach, während das Gas schrumpft. Sie verrichtet dabei Arbeit am
System, und diese Arbeit verlässt das System wieder als zusätzliche Wärme.
```
Reason: "die sie" (Arbeit, Umgebung: both feminine) and "es" for the system in one ", und" chain.

### ch03_02.tex

**F33** · Where: ch03_02.tex:7–9 · Severity: should-fix · Pattern: C
Now:
```tex
Ein Gramm Wasserstoff, zu flüssigem Wasser verbrannt, setzt \SI{\val{s32-perg-h2}}{\kilo\joule} frei,
ein Gramm Octan \SI{\val{s32-perg-c8h18}}{\kilo\joule} und ein Gramm Glucose, der Zucker, der unsere
Zellen mit Energie versorgt, nur \SI{\val{s32-perg-gluc}}{\kilo\joule}.
```
Proposed:
```tex
Verbrennt ein Gramm Wasserstoff zu flüssigem Wasser, so setzt es \SI{\val{s32-perg-h2}}{\kilo\joule} frei;
ein Gramm Octan setzt \SI{\val{s32-perg-c8h18}}{\kilo\joule} frei, ein Gramm Glucose nur \SI{\val{s32-perg-gluc}}{\kilo\joule}.
Glucose ist der Zucker, der unsere Zellen mit Energie versorgt.
```
Reason: participle insertion in the subject and an apposition with "der Zucker, der" before the last value; the section opens on a stumble.

**F34** · Where: ch03_02.tex:11–12 · Severity: suggestion · Pattern: A
Now:
```tex
wenn die Verbindung aus ihren
Elementen entsteht, und weil die Enthalpie
```
Proposed:
```tex
wenn die Verbindung aus ihren
Elementen entsteht. Weil die Enthalpie
```
Reason: ", und weil" chain of 45 words.

**F35** · Where: ch03_02.tex:19–20 · Severity: should-fix · Pattern: B
Now:
```tex
Die \term{Standardbildungsenthalpie} einer Verbindung, $\Delta_\mathrm{f}H^\circ$ (f von engl.
\engl{\textit{formation}}, Bildung), oft Bildungswärme genannt, ist die Standardreaktionsenthalpie
```
Proposed:
```tex
Die \term{Standardbildungsenthalpie} $\Delta_\mathrm{f}H^\circ$ einer Verbindung (f von engl.
\engl{\textit{formation}}, Bildung; oft Bildungswärme genannt) ist die Standardreaktionsenthalpie
```
Reason: symbol after the wrong noun (§3c) and two insertions before the verb.

**F36** · Where: ch03_02.tex:32–33 · Severity: suggestion · Pattern: D
Now:
```tex
Verbindung, und die Koeffizienten der Elemente
sind so, wie es dafür nötig ist, hier $\tfrac{1}{2}$ für Sauerstoff.
```
Proposed:
```tex
Verbindung; die Koeffizienten der Elemente
richten sich danach, hier $\tfrac{1}{2}$ für Sauerstoff.
```
Reason: "sind so, wie es dafür nötig ist" renders "are whatever that requires" word for word.

**F37** · Where: ch03_02.tex:41–42 · Severity: suggestion · Pattern: A
Now:
```tex
Messen lassen sich nur Enthalpieänderungen, und da eine
chemische Reaktion
```
Proposed:
```tex
Messen lassen sich nur Enthalpieänderungen. Da eine
chemische Reaktion
```
Reason: ", und da" chain; two sentences.

**F38** · Where: ch03_02.tex:47–48 · Severity: suggestion · Pattern: B
Now:
```tex
$\Delta_\mathrm{f}H^\circ(\mathrm{H,g})=\SI{\val{s32-tab-H}}{\kilo\joule\per\mole}$,
die Enthalpie, die nötig ist,
```
Proposed:
```tex
$\Delta_\mathrm{f}H^\circ(\mathrm{H,g})=\SI{\val{s32-tab-H}}{\kilo\joule\per\mole}$;
das ist die Enthalpie, die nötig ist,
```
Reason: trailing apposition after the equation ("…, die Enthalpie, die …").

**F39** · Where: ch03_02.tex:104–105 · Severity: suggestion · Pattern: A
Now:
```tex
Einige Werte sind positiv, \SI{\val{s32-tab-c2h2}}{\kilo\joule\per\mole}
für Ethin (Acetylen) und \SI{\val{s32-tab-no}}{\kilo\joule\per\mole} für Stickstoffmonoxid, und die Herstellung
```
Proposed:
```tex
Einige Werte sind positiv: \SI{\val{s32-tab-c2h2}}{\kilo\joule\per\mole}
für Ethin (Acetylen) und \SI{\val{s32-tab-no}}{\kilo\joule\per\mole} für Stickstoffmonoxid. Die Herstellung
```
Reason: values trail after the predicate, then ", und" adds a new statement.

**F40** · Where: ch03_02.tex:108–111 · Severity: should-fix · Pattern: B
Now:
```tex
Flüssiges Wasser
liegt \SI{\val{s32-dvap-h2o}}{\kilo\joule\per\mole} unter Wasserdampf, ein Abstand, der gleich der
Verdampfungsenthalpie von Wasser bei \SI{\val{s32-T}}{\kelvin} ist
(Abschnitt~\ref{sec-ch03-transitions}); eine Formel
```
Proposed:
```tex
Flüssiges Wasser
liegt \SI{\val{s32-dvap-h2o}}{\kilo\joule\per\mole} unter Wasserdampf; dieser Abstand ist gleich der
Verdampfungsenthalpie von Wasser bei \SI{\val{s32-T}}{\kelvin}
(Abschnitt~\ref{sec-ch03-transitions}). Eine Formel
```
Reason: ", ein Abstand, der ..." is the trailing apposition the role names; three statements in one sentence.

**F41** · Where: ch03_02.tex:135–136 · Severity: suggestion · Pattern: F
Now:
```tex
bei ein und derselben Temperatur, die für
alle Spezies gilt, in seinem Standardzustand
```
Proposed:
```tex
bei ein und derselben Temperatur
in seinem Standardzustand
```
Reason: "ein und derselben" already says "the same for all species"; the relative clause repeats it.

**F42** · Where: ch03_02.tex:158–159 · Severity: suggestion · Pattern: B
Now:
```tex
sodass jeder Term die Einheit von $\Delta_\mathrm{f}H^\circ$
trägt, $\mathrm{kJ\,mol^{-1}}$, jetzt pro Mol Formelumsatz.
```
Proposed:
```tex
sodass jeder Term die Einheit $\mathrm{kJ\,mol^{-1}}$ von $\Delta_\mathrm{f}H^\circ$
trägt, jetzt pro Mol Formelumsatz.
```
Reason: the unit trails after the verb (§3c); it belongs to "Einheit".

**F43** · Where: ch03_02.tex:185–187 · Severity: should-fix · Pattern: C
Now:
```tex
Die in Herleitung~\ref{der-ch03-frm-sum} aus der Tabelle
bestimmte Standardverbrennungsenthalpie von Methan, \SI{\val{s32-dcH-ch4}}{\kilo\joule\per\mole},
stimmt gut mit dem Messwert aus Abschnitt~\ref{sec-ch03-transitions}, \SI{\val{s32-ch4-meas}}{\kilo\joule\per\mole}, überein;
```
Proposed:
```tex
Die Standardverbrennungsenthalpie von Methan, die wir in Herleitung~\ref{der-ch03-frm-sum} aus der Tabelle
bestimmt haben (\SI{\val{s32-dcH-ch4}}{\kilo\joule\per\mole}),
stimmt gut mit dem Messwert \SI{\val{s32-ch4-meas}}{\kilo\joule\per\mole} aus Abschnitt~\ref{sec-ch03-transitions} überein;
```
Reason: participle chain before the noun, then the measured value after a section reference, far from "Messwert".

**F44** · Where: ch03_02.tex:204–205 · Severity: suggestion · Pattern: E
Now:
```tex
die pro Tonne freigesetzte Wärme ist also die darin enthaltene Stoffmenge
Methanol, $n=m/M$ mit $m=\SI{\val{s32-ton}}{\gram}$, mal $-\Delta_\mathrm{r}H^\circ$, weil
```
Proposed:
```tex
die pro Tonne freigesetzte Wärme ist also das Produkt aus der darin enthaltenen Stoffmenge
Methanol, $n=m/M$ mit $m=\SI{\val{s32-ton}}{\gram}$, und $-\Delta_\mathrm{r}H^\circ$, weil
```
Reason: "ist die Stoffmenge ..., mal −Δ" reads as an English formula sentence; "mal" arrives after an inserted equation.

**F45** · Where: ch03_02.tex:228–230 · Severity: should-fix · Pattern: B
Now:
```tex
Methanol lässt sich auch aus Kohlenstoffdioxid und Wasserstoff herstellen, ein Weg,
der ein Abgas in einen Brennstoff verwandelt,
$\mathrm{CO_2(g)}+3\,\mathrm{H_2(g)}$ ${}\rightarrow\mathrm{CH_3OH(g)}+\mathrm{H_2O(g)}$.
```
Proposed:
```tex
Methanol lässt sich auch aus Kohlenstoffdioxid und Wasserstoff herstellen,
$\mathrm{CO_2(g)}+3\,\mathrm{H_2(g)}$ ${}\rightarrow\mathrm{CH_3OH(g)}+\mathrm{H_2O(g)}$;
dieser Weg verwandelt ein Abgas in einen Brennstoff.
```
Reason: trailing apposition with relative clause, and the reaction equation ends up after "Brennstoff verwandelt".

**F46** · Where: ch03_02.tex:238–241 · Severity: should-fix · Pattern: C
Now:
```tex
Für Octan, zu Kohlenstoffdioxid
und flüssigem Wasser verbrannt,
$\mathrm{C_8H_{18}(l)}+\tfrac{25}{2}\,\mathrm{O_2(g)}$
${}\rightarrow8\,\mathrm{CO_2(g)}+9\,\mathrm{H_2O(l)}$, ergibt Gl.~\ref{eq-ch03-frm-sum}
```
Proposed:
```tex
Verbrennt Octan zu Kohlenstoffdioxid
und flüssigem Wasser,
$\mathrm{C_8H_{18}(l)}+\tfrac{25}{2}\,\mathrm{O_2(g)}$
${}\rightarrow8\,\mathrm{CO_2(g)}+9\,\mathrm{H_2O(l)}$, so ergibt Gl.~\ref{eq-ch03-frm-sum}
```
Reason: participle insertion plus an inline equation before the verb; the reader reaches "ergibt" only after both.

**F47** · Where: ch03_02.tex:248–249 · Severity: suggestion · Pattern: B
Now:
```tex
Die Division durch die molare Masse, \SI{\val{s32-M-c8h18}}{\gram\per\mole}, kürzt die Mol weg,
$\mathrm{kJ\,mol^{-1}}/(\mathrm{g\,mol^{-1}})=\mathrm{kJ\,g^{-1}}$, und es bleiben
```
Proposed:
```tex
Die Division durch die molare Masse von \SI{\val{s32-M-c8h18}}{\gram\per\mole} kürzt die Mol weg
($\mathrm{kJ\,mol^{-1}}/(\mathrm{g\,mol^{-1}})=\mathrm{kJ\,g^{-1}}$), und es bleiben
```
Reason: two comma-enclosed appositions (value, unit equation) in one clause.

**F48** · Where: ch03_02.tex:264 · Severity: suggestion · Pattern: D
Now:
```tex
So verglichen (Abbildung~\ref{fig-ch03-frm-fuels}), zeigen Brennstoffe
```
Proposed:
```tex
In diesem Vergleich (Abbildung~\ref{fig-ch03-frm-fuels}) zeigen Brennstoffe
```
Reason: "So verglichen, zeigen ..." is a participle calque of "Compared in this way".

**F49** · Where: ch03_02.tex:275 · Severity: suggestion · Pattern: A
Now:
```tex
\SI{\val{s32-o2-gluc}}{\kilo\joule}, und jeder kohlenstoffhaltige Stoff aus
```
Proposed:
```tex
\SI{\val{s32-o2-gluc}}{\kilo\joule}. Jeder kohlenstoffhaltige Stoff aus
```
Reason: after a list of four values, ", und jeder ..." starts a new statement.

**F50** · Where: ch03_02.tex:288–289 · Severity: suggestion · Pattern: E
Now:
```tex
Er oxidiert Glucose in vielen enzymkatalysierten Schritten zu
Kohlenstoffdioxid und Wasser, bei Körpertemperatur und ohne Flamme.
```
Proposed:
```tex
Er oxidiert Glucose bei Körpertemperatur und ohne Flamme in vielen enzymkatalysierten Schritten zu
Kohlenstoffdioxid und Wasser.
```
Reason: adverbials trail after the verb complement in English order.

**F51** · Where: ch03_02.tex:303–304 · Severity: should-fix · Pattern: B
Now:
```tex
und die Wärme, die der Dampf beim Kondensieren abgäbe,
\SI{\val{s32-dvap-h2o}}{\kilo\joule} pro Mol Wasser, geht mit dem Abgas verloren.
```
Proposed:
```tex
und die Kondensationswärme von
\SI{\val{s32-dvap-h2o}}{\kilo\joule} pro Mol Wasser, die der Dampf abgäbe, geht mit dem Abgas verloren.
```
Reason: the value is separated from "Wärme" by a relative clause and stands as an apposition before the verb.

**F52** · Where: ch03_02.tex:306–307 · Severity: suggestion · Pattern: B
Now:
```tex
also
\SI{\val{s32-perg-c8h18-v}}{\kilo\joule\per\gram}, \val{s32-oct-v-pct}\,\% weniger
```
Proposed:
```tex
also
\SI{\val{s32-perg-c8h18-v}}{\kilo\joule\per\gram} und damit \val{s32-oct-v-pct}\,\% weniger
```
Reason: two values side by side with only a comma (§3a); a word between them.

**F53** · Where: ch03_02.tex:319 · Severity: should-fix · Pattern: B
Now:
```tex
\term{Bindungsdissoziationsenthalpie} der H--H-Bindung, die Standardenthalpieänderung, wenn ein Mol
```
Proposed:
```tex
\term{Bindungsdissoziationsenthalpie} der H--H-Bindung: die Standardenthalpieänderung, wenn ein Mol
```
Reason: "der H--H-Bindung, die ..." is first read as a relative clause on "Bindung"; the colon marks the definition.

**F54** · Where: ch03_02.tex:333–334 · Severity: should-fix · Pattern: B
Now:
```tex
ist die \term{Atomisierungsenthalpie} von Wasserdampf,
$\Delta_\mathrm{at}H^\circ$ (at von engl. \engl{\textit{atomization}}), die Enthalpieänderung
```
Proposed:
```tex
ist die \term{Atomisierungsenthalpie} $\Delta_\mathrm{at}H^\circ$ von Wasserdampf
(at von engl. \engl{\textit{atomization}}): die Enthalpieänderung
```
Reason: symbol after the wrong noun (§3c) and a trailing defining apposition.

**F55** · Where: ch03_02.tex:337 · Severity: should-fix · Pattern: B
Now:
```tex
O--H-Bindung in Wasser, die Atomisierungsenthalpie, gleichmäßig auf die Bindungen einer Art verteilt.
```
Proposed:
```tex
O--H-Bindung in Wasser: die Atomisierungsenthalpie, gleichmäßig auf die Bindungen einer Art verteilt.
```
Reason: "in Wasser, die Atomisierungsenthalpie" reads as a list or a relative clause; the colon marks the definition.

**F56** · Where: ch03_02.tex:345–346 · Severity: suggestion · Pattern: B
Now:
```tex
Zweitens hat Ethan, mit
sechs C--H-Bindungen und einer C--C-Bindung,
```
Proposed:
```tex
Zweitens hat Ethan, das
sechs C--H-Bindungen und eine C--C-Bindung besitzt,
```
Reason: ", mit ...," copies the English parenthetical between verb and object.

**F57** · Where: ch03_02.tex:357–360 · Severity: should-fix · Pattern: B
Now:
```tex
Dieselbe Buchführung lässt sich auf Mehrfachbindungen ausdehnen: Ethen, mit
$\Delta_\mathrm{at}H^\circ=\SI{\val{s32-at-c2h4}}{\kilo\joule\per\mole}$, behält für seine
Doppelbindung \SI{\val{s32-b-CdC}}{\kilo\joule\per\mole}, wenn die vier C--H-Bindungen der Alkane,
\SI{\val{s32-4CH}}{\kilo\joule\per\mole}, abgezogen sind.
```
Proposed:
```tex
Dieselbe Buchführung lässt sich auf Mehrfachbindungen ausdehnen. Ethen hat
$\Delta_\mathrm{at}H^\circ=\SI{\val{s32-at-c2h4}}{\kilo\joule\per\mole}$; ziehen wir davon die
\SI{\val{s32-4CH}}{\kilo\joule\per\mole} der vier C--H-Bindungen der Alkane ab, so bleiben
\SI{\val{s32-b-CdC}}{\kilo\joule\per\mole} für die Doppelbindung.
```
Reason: two value appositions inside one clause and the result before the condition; the order of the arithmetic is lost.

**F58** · Where: ch03_02.tex:362–363 · Severity: suggestion · Pattern: B
Now:
```tex
schwächer als zwei
C--C-Bindungen, \SI{\val{s32-2CC}}{\kilo\joule\per\mole};
```
Proposed:
```tex
schwächer als zwei
C--C-Bindungen zusammen (\SI{\val{s32-2CC}}{\kilo\joule\per\mole});
```
Reason: trailing value apposition; "zusammen" shows that the value is for both bonds.

**F59** · Where: ch03_02.tex:389–390 · Severity: should-fix · Pattern: C
Now:
```tex
Für Methan, zu Wasserdampf verbrannt, kostet es
\SI{\val{s32-mc-broken}}{\kilo\joule}, ein Mol
```
Proposed:
```tex
Verbrennt Methan zu Wasserdampf, so kostet es
\SI{\val{s32-mc-broken}}{\kilo\joule}, ein Mol
```
Reason: participle insertion ("Für Methan, zu Wasserdampf verbrannt,") copies "For methane burned to".

**F60** · Where: ch03_02.tex:393–394 · Severity: suggestion · Pattern: H
Now:
```tex
ist genau die Verbrennungsenthalpie, die
Tabelle~\ref{tab-ch03-frm-table} mit Wasserdampf als Produkt ergibt.
```
Proposed:
```tex
ist genau die Verbrennungsenthalpie, die sich aus
Tabelle~\ref{tab-ch03-frm-table} mit Wasserdampf als Produkt ergibt.
```
Reason: "die Tabelle … ergibt": the relative "die" can be read as subject.

**F61** · Where: ch03_02.tex:401–402 · Severity: should-fix · Pattern: B
Now:
```tex
C--H- und drei C--C-Bindungen \SI{\val{s32-bu-est}}{\kilo\joule\per\mole}, die Atomisierungsenthalpie
aus der Tabelle bis auf die letzte Stelle, da
```
Proposed:
```tex
C--H- und drei C--C-Bindungen \SI{\val{s32-bu-est}}{\kilo\joule\per\mole}; das ist bis auf die letzte Stelle die Atomisierungsenthalpie
aus der Tabelle, da
```
Reason: trailing apposition after the result; "bis auf die letzte Stelle" floats at its end.

**F62** · Where: ch03_02.tex:421–422 · Severity: should-fix · Pattern: B
Now:
```tex
so wäre die Reaktionsenthalpie dreimal so groß wie der
Wert für Cyclohexen, \SI{\val{s32-bz-3}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
so wäre die Reaktionsenthalpie dreimal so groß wie der
Wert für Cyclohexen, also \SI{\val{s32-bz-3}}{\kilo\joule\per\mole}.
```
Reason: as an apposition the value reads as the cyclohexene value; it is three times that value (s32-bz-3 = 3 × qe-tab).

**F63** · Where: ch03_02.tex:430–432 · Severity: suggestion · Pattern: C
Now:
```tex
Methan, zu flüssigem
Wasser verbrannt, setzt \SI{\val{s32-liq-2}}{\kilo\joule\per\mole} mehr frei als Methan, das zu
Wasserdampf verbrennt, weil
```
Proposed:
```tex
Verbrennt Methan zu flüssigem
Wasser, so setzt es \SI{\val{s32-liq-2}}{\kilo\joule\per\mole} mehr frei als bei der Verbrennung zu
Wasserdampf, weil
```
Reason: participle insertion and "Methan ... als Methan" repetition.

### ch03_03.tex

**F64** · Where: ch03_03.tex:4–5 · Severity: suggestion · Pattern: A
Now:
```tex
\keyidea{Ein Kalorimeter macht aus einem Temperaturanstieg eine Reaktionsenergie, $\Delta U$ bei
konstantem Volumen und $\Delta H$ bei konstantem Druck, und das Kirchhoffsche Gesetz überträgt
```
Proposed:
```tex
\keyidea{Ein Kalorimeter macht aus einem Temperaturanstieg eine Reaktionsenergie: $\Delta U$ bei
konstantem Volumen, $\Delta H$ bei konstantem Druck. Das Kirchhoffsche Gesetz überträgt
```
Reason: apposition plus ", und" makes the key idea one 35-word chain.

**F65** · Where: ch03_03.tex:10–12 · Severity: suggestion · Pattern: E
Now:
```tex
Ein Temperaturanstieg, multipliziert mit einer sorgfältig
kalibrierten Wärmekapazität, steht hinter den meisten Verbrennungs- und Bildungsenthalpien in den
Tabellen von Abschnitt~\ref{sec-ch03-formation}.
```
Proposed:
```tex
Hinter den meisten Verbrennungs- und Bildungsenthalpien in den
Tabellen von Abschnitt~\ref{sec-ch03-formation} steht ein Temperaturanstieg, multipliziert mit einer sorgfältig
kalibrierten Wärmekapazität.
```
Reason: the known (the tables) belongs first, the new (temperature rise times heat capacity) last.

**F66** · Where: ch03_03.tex:12–13 · Severity: should-fix · Pattern: D
Now:
```tex
Ein Kalorimeter, das sein Volumen festhält, misst die
Änderung der inneren Energie, eines, das zur Atmosphäre hin offen ist, die Änderung der Enthalpie.
```
Proposed:
```tex
Ein Kalorimeter mit festem Volumen misst die
Änderung der inneren Energie, ein zur Atmosphäre hin offenes Kalorimeter die Änderung der Enthalpie.
```
Reason: "eines, das ..." copies the English "and one open to"; the elliptic pronoun stumbles.

**F67** · Where: ch03_03.tex:16–18 · Severity: should-fix · Pattern: H
Now:
```tex
Die Wärmekapazitäten der Reaktanten und Produkte entscheiden, wie weit sich eine
Reaktionsenthalpie zwischen beiden verschiebt, und das Kirchhoffsche Gesetz macht aus dieser Aussage
eine Zahl.
```
Proposed:
```tex
Wie weit sich eine Reaktionsenthalpie zwischen diesen beiden Temperaturen verschiebt, entscheiden die
Wärmekapazitäten der Reaktanten und Produkte; das Kirchhoffsche Gesetz macht aus dieser Aussage
eine Zahl.
```
Reason: "zwischen beiden" is read as "Reaktanten und Produkte", not as the two temperatures of the sentence before.

**F68** · Where: ch03_03.tex:26–27 · Severity: suggestion · Pattern: A
Now:
```tex
Thermometer –, und die Energie, die nötig ist,
um all das um ein Kelvin zu erwärmen, ist
```
Proposed:
```tex
Thermometer. Die Energie, die nötig ist,
um all das um ein Kelvin zu erwärmen, ist
```
Reason: dash insertion, then ", und" into a second long definition.

**F69** · Where: ch03_03.tex:33–35 · Severity: suggestion · Pattern: B
Now:
```tex
Zweitens
erwärmen sich die Produkte und das übrige Kalorimeter von der Anfangs- auf die Endtemperatur, um
$\Delta T$, was
```
Proposed:
```tex
Zweitens
erwärmen sich die Produkte und das übrige Kalorimeter um $\Delta T$ von der Anfangs- auf die Endtemperatur,
was
```
Reason: ", um ΔT," trails after the complement as an apposition.

**F70** · Where: ch03_03.tex:43–44 · Severity: should-fix · Pattern: C
Now:
```tex
Das Minuszeichen steht da, weil eine Reaktion, die die innere Energie der reagierenden Stoffe senkt,
$\Delta_\mathrm{c}U<0$, die Temperatur erhöht.
```
Proposed:
```tex
Das Minuszeichen steht da, weil eine Reaktion die Temperatur erhöht, wenn sie die innere Energie der
reagierenden Stoffe senkt ($\Delta_\mathrm{c}U<0$).
```
Reason: "die die" relative clause plus a formula apposition between subject and verb of the weil-clause.

**F71** · Where: ch03_03.tex:45–46 · Severity: suggestion · Pattern: B
Now:
```tex
meist nahe der Raumtemperatur,
\SI{\val{s33-T0-room}}{\kelvin}.
```
Proposed:
```tex
meist nahe der Raumtemperatur von
\SI{\val{s33-T0-room}}{\kelvin}.
```
Reason: trailing value apposition.

**F72** · Where: ch03_03.tex:48–49 · Severity: suggestion · Pattern: E
Now:
```tex
sondern
gemessen, auf einem von zwei Wegen.
```
Proposed:
```tex
sondern
auf einem von zwei Wegen gemessen.
```
Reason: adverbial trails after the participle in English order.

**F73** · Where: ch03_03.tex:53–54 · Severity: suggestion · Pattern: A
Now:
```tex
der sich in hoher Reinheit gewinnen lässt, und unter den Bedingungen ihres Zertifikats setzt
ein Gramm davon
```
Proposed:
```tex
der sich in hoher Reinheit gewinnen lässt. Unter den Bedingungen ihres Zertifikats setzt
ein Gramm davon
```
Reason: apposition, relative clause and ", und" with a new main clause in one sentence.

**F74** · Where: ch03_03.tex:78–80 · Severity: suggestion · Pattern: F
Now:
```tex
ein Zünddraht,
    zwischen zwei Elektroden gespannt, berührt die Probe, und die Elektroden sind mit Zündleitungen
    verbunden, die durch den Deckel und den Deckel des Mantels nach außen führen.
```
Proposed:
```tex
ein zwischen
    zwei Elektroden gespannter Zünddraht berührt die Probe. Die Elektroden sind mit Zündleitungen
    verbunden, die durch den Deckel der Bombe und den des Mantels nach außen führen.
```
Reason: long description: participle insertion, and "den Deckel und den Deckel des Mantels".

**F75** · Where: ch03_03.tex:90–92 · Severity: suggestion · Pattern: B
Now:
```tex
Die Tabellen enthalten dagegen $\Delta_\mathrm{c}H^\circ$, und
Gl.~\ref{eq-ch03-trn-hu} verknüpft beide,
$\Delta_\mathrm{c}H=
```
Proposed:
```tex
Die Tabellen enthalten dagegen $\Delta_\mathrm{c}H^\circ$, und
Gl.~\ref{eq-ch03-trn-hu} verknüpft beide:
$\Delta_\mathrm{c}H=
```
Reason: the formula trails after the verb as an apposition; a colon introduces it.

**F76** · Where: ch03_03.tex:94 · Severity: should-fix · Pattern: B
Now:
```tex
hat das Produkt $RT$ den Wert \SI{\val{s33-RT0}}{\kilo\joule\per\mole}, wenig gegenüber einer typischen Verbrennungsenergie, aber
```
Proposed:
```tex
hat das Produkt $RT$ den Wert \SI{\val{s33-RT0}}{\kilo\joule\per\mole}; das ist wenig gegenüber einer typischen Verbrennungsenergie, aber
```
Reason: ", wenig gegenüber ..." is an English predicative apposition with no verb.

**F77** · Where: ch03_03.tex:152–153 · Severity: suggestion · Pattern: G
Now:
```tex
\textit{Eine verbreitete Deutung einer Messung im Bombenkalorimeter lautet, die aufgezeichnete Wärme
sei die Verbrennungsenthalpie.}
```
Proposed:
```tex
\textit{Oft wird die in einem Bombenkalorimeter aufgezeichnete Wärme als
Verbrennungsenthalpie gedeutet.}
```
Reason: nominal chain "Deutung einer Messung im ..." with "lautet"; a verb says it directly.

**F78** · Where: ch03_03.tex:160–161 · Severity: suggestion · Pattern: B
Now:
```tex
beträgt, ein Unterschied
von \val{s33-mc-h2-pct}\,\%.
```
Proposed:
```tex
beträgt; das ist ein Unterschied
von \val{s33-mc-h2-pct}\,\%.
```
Reason: trailing apposition after the verb.

**F79** · Where: ch03_03.tex:166–167 · Severity: suggestion · Pattern: C
Now:
```tex
Die
einfachste Ausführung, aus der allgemeinen Chemie bekannt, ist ein
```
Proposed:
```tex
Die
einfachste, aus der allgemeinen Chemie bekannte Ausführung ist ein
```
Reason: participle insertion copies "familiar from general chemistry".

**F80** · Where: ch03_03.tex:171 · Severity: suggestion · Pattern: D
Now:
```tex
Für $n$ Mol gelösten Stoff, die reagieren oder sich lösen, gilt
```
Proposed:
```tex
Reagieren oder lösen sich $n$ Mol gelöster Stoff, so gilt
```
Reason: "n Mol gelösten Stoff, die reagieren" renders "n moles of solute that react"; the plural relative does not fit "Stoff".

**F81** · Where: ch03_03.tex:176–177 · Severity: should-fix · Pattern: H
Now:
```tex
ergibt \SI{\val{s33-qe-cs}}{\joule\per\kelvin\per\gram}, die spezifische Wärmekapazität, die die
allgemeine Chemie mit der Masse und der Temperaturänderung multipliziert.
```
Proposed:
```tex
ergibt die spezifische Wärmekapazität \SI{\val{s33-qe-cs}}{\joule\per\kelvin\per\gram}.
In der allgemeinen Chemie wird sie mit der Masse und der Temperaturänderung multipliziert.
```
Reason: trailing apposition with "die die": the relative can be read as subject ("die die allgemeine Chemie ... multipliziert").

**F82** · Where: ch03_03.tex:179–180 · Severity: should-fix · Pattern: E
Now:
```tex
Dasselbe Prinzip misst, in kleinen Zellen mit
empfindlichen Temperatursensoren, Mischungs- und Verdünnungswärmen
```
Proposed:
```tex
In kleinen Zellen mit
empfindlichen Temperatursensoren misst dasselbe Prinzip Mischungs- und Verdünnungswärmen
```
Reason: English comma insertion between verb and object.

**F83** · Where: ch03_03.tex:191–192 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{-\val{s33-qe-dH}}{\kilo\joule\per\mole}$, nahe am Wert bei unendlicher Verdünnung,
\SI{-\val{s33-qe-dH-tab}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
${}=\SI{-\val{s33-qe-dH}}{\kilo\joule\per\mole}$; das liegt nahe am Wert von
\SI{-\val{s33-qe-dH-tab}}{\kilo\joule\per\mole} bei unendlicher Verdünnung.
```
Reason: trailing apposition and the value after the wrong noun ("Verdünnung").

**F84** · Where: ch03_03.tex:229–231 · Severity: should-fix · Pattern: C
Now:
```tex
die die gefaltete Kette zusammenhalten –
Wasserstoffbrücken und die dichte Packung unpolarer Seitenketten –, von denen keiner für sich allein
stark ist.
```
Proposed:
```tex
die die gefaltete Kette zusammenhalten:
Wasserstoffbrücken und die dichte Packung unpolarer Seitenketten. Keiner dieser Kontakte ist für sich allein
stark.
```
Reason: "die die", a dash insertion and then "von denen keiner", whose antecedent is two lines back.

**F85** · Where: ch03_03.tex:238 · Severity: suggestion · Pattern: B
Now:
```tex
Die Entfaltungsenthalpie, $\Delta_\mathrm{entf}H$, ist die Peakfläche.
```
Proposed:
```tex
Die Entfaltungsenthalpie $\Delta_\mathrm{entf}H$ ist die Peakfläche.
```
Reason: symbol set off by commas as an English apposition; German attaches it to the noun.

**F86** · Where: ch03_03.tex:239–240 · Severity: suggestion · Pattern: C
Now:
```tex
$C_p\,\mathrm{d}T$, und die
Schritte über den Übergang hinweg aufsummiert ergeben das Integral
```
Proposed:
```tex
$C_p\,\mathrm{d}T$; summieren wir
diese Schritte über den Übergang hinweg auf, so erhalten wir das Integral
```
Reason: "die Schritte ... aufsummiert ergeben" is a participle calque of "adding up the steps gives".

**F87** · Where: ch03_03.tex:241–242 · Severity: suggestion · Pattern: H
Now:
```tex
dessen Fläche die Wärme ist, die
die Entfaltung selbst aufnimmt;
```
Proposed:
```tex
dessen Fläche die von der Entfaltung selbst
aufgenommene Wärme ist;
```
Reason: "die die Entfaltung selbst aufnimmt": the relative can be read as subject.

**F88** · Where: ch03_03.tex:249–250 · Severity: should-fix · Pattern: B
Now:
```tex
gibt ihn wieder,
\SI{\val{s33-dsc-area}}{\kilo\joule\per\mole}; das bestätigt
```
Proposed:
```tex
gibt ihn mit
\SI{\val{s33-dsc-area}}{\kilo\joule\per\mole} wieder; das bestätigt
```
Reason: the value is pushed after the closed separable verb "gibt ... wieder" (§3c).

**F89** · Where: ch03_03.tex:258–259 · Severity: suggestion · Pattern: B
Now:
```tex
reichten, eine Streuung von
\val{s33-lys-dH-il-spread}\,\% ihres Mittelwerts.
```
Proposed:
```tex
reichten; das ist eine Streuung von
\val{s33-lys-dH-il-spread}\,\% ihres Mittelwerts.
```
Reason: trailing apposition at the end of a 45-word sentence.

**F90** · Where: ch03_03.tex:263–265 · Severity: suggestion · Pattern: B
Now:
```tex
Die Stufe in der Basislinie, für Lysozym
$\Delta_\mathrm{entf}C_p=\SI{\val{s33-lys-dCp}}{\kilo\joule\per\kelvin\per\mole}$, ist ebenso
aufschlussreich wie der Peak.
```
Proposed:
```tex
Die Stufe in der Basislinie (für Lysozym
$\Delta_\mathrm{entf}C_p=\SI{\val{s33-lys-dCp}}{\kilo\joule\per\kelvin\per\mole}$) ist ebenso
aufschlussreich wie der Peak.
```
Reason: comma-enclosed formula between subject and verb; parentheses mark it as an aside.

**F91** · Where: ch03_03.tex:278–280 · Severity: should-fix · Pattern: D
Now:
```tex
also ändern beide Wege sie um denselben Betrag, und nach
Gl.~\ref{eq-ch02-cap-dh-int} trägt jede Erwärmung das Integral der Wärmekapazität dessen bei, was
erwärmt wird.
```
Proposed:
```tex
also ändern beide Wege sie um denselben Betrag. Nach
Gl.~\ref{eq-ch02-cap-dh-int} trägt jede Erwärmung das Integral über die Wärmekapazität der erwärmten
Stoffe bei.
```
Reason: "der Wärmekapazität dessen bei, was erwärmt wird" renders "of whatever is warmed" word for word.

**F92** · Where: ch03_03.tex:303–304 · Severity: should-fix · Pattern: B
Now:
```tex
die \term{Reaktionswärmekapazität} ist, die Wärmekapazität der Produkte minus die der Reaktanten pro
Mol Formelumsatz, gebildet mit
```
Proposed:
```tex
die \term{Reaktionswärmekapazität} ist. Sie ist die Wärmekapazität der Produkte minus die der Reaktanten pro
Mol Formelumsatz, gebildet mit
```
Reason: after "wobei [Gleichung] die ... ist" two more appositions follow the closed clause.

**F93** · Where: ch03_03.tex:366–370 · Severity: should-fix · Pattern: B
Now:
```tex
ändert ihr $\Delta_\mathrm{r}H^\circ$ um
\SI{\val{s33-sens-nh3}}{\kilo\joule\per\mole}, \val{s33-sens-nh3-pct}\,\% von
\SI{-\val{s33-k-dH0}}{\kilo\joule\per\mole}, und die Bildung von Wasserdampf, mit ihrer Enthalpie von
\SI{-\val{s33-sens-w-dH}}{\kilo\joule\per\mole}, ändert sich nur um
\SI{\val{s33-sens-w}}{\kilo\joule\per\mole}, also \val{s33-sens-w-pct}\,\%.
```
Proposed:
```tex
ändert ihr $\Delta_\mathrm{r}H^\circ$ um
\SI{\val{s33-sens-nh3}}{\kilo\joule\per\mole}, also um \val{s33-sens-nh3-pct}\,\% von
\SI{-\val{s33-k-dH0}}{\kilo\joule\per\mole}. Die Bildungsenthalpie von Wasserdampf
(\SI{-\val{s33-sens-w-dH}}{\kilo\joule\per\mole}) ändert sich nur um
\SI{\val{s33-sens-w}}{\kilo\joule\per\mole}, also um \val{s33-sens-w-pct}\,\%.
```
Reason: six values in one ", und" sentence, two of them bare appositions; "die Bildung ... ändert sich" means its enthalpy.

**F94** · Where: ch03_03.tex:373 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s33-sens-lys}}{\kilo\joule\per\mole}, \val{s33-sens-lys-pct}\,\% ihres Werts
```
Proposed:
```tex
\SI{\val{s33-sens-lys}}{\kilo\joule\per\mole}, also um \val{s33-sens-lys-pct}\,\% ihres Werts
```
Reason: two values with only a comma between them (§3a).

**F95** · Where: ch03_03.tex:378 · Severity: suggestion · Pattern: A
Now:
```tex
Faktor vor das Integral, das Integral von $\mathrm{d}T$ von $T_1$ bis $T_2$ ist $T_2-T_1$, und
```
Proposed:
```tex
Faktor vor das Integral. Das Integral von $\mathrm{d}T$ von $T_1$ bis $T_2$ ist $T_2-T_1$, und
```
Reason: comma splice of three main clauses.

**F96** · Where: ch03_03.tex:447–448 · Severity: suggestion · Pattern: B
Now:
```tex
und ergibt
\SI{-\val{s33-k-dHTR-const}}{\kilo\joule\per\mole}, \val{s33-k-const-err-pct}\,\% zu exotherm, weil
```
Proposed:
```tex
und ergibt
\SI{-\val{s33-k-dHTR-const}}{\kilo\joule\per\mole}; das ist \val{s33-k-const-err-pct}\,\% zu exotherm, weil
```
Reason: two values with only a comma between them (§3a) and a verbless trailing judgment.

**F97** · Where: ch03_03.tex:449–451 · Severity: suggestion · Pattern: E
Now:
```tex
Für jedes Mol Ammoniak,
das bei \SI{\val{s33-k-TR}}{\kelvin} entsteht, muss der Reaktor, wenn wir die Gase als ideal
behandeln, \SI{\val{s33-k-perNH3}}{\kilo\joule} Wärme abführen,
```
Proposed:
```tex
Behandeln wir die Gase als ideal,
so muss der Reaktor für jedes Mol Ammoniak, das bei \SI{\val{s33-k-TR}}{\kelvin} entsteht,
\SI{\val{s33-k-perNH3}}{\kilo\joule} Wärme abführen,
```
Reason: a relative clause and a conditional clause between "muss der Reaktor" and its object.

**F98** · Where: ch03_03.tex:461–463 · Severity: suggestion · Pattern: D
Now:
```tex
Für die Ammoniaksynthese verfehlt sie das vollständige Integral bei \SI{\val{s33-k-400}}{\kelvin} nur
um \SI{\val{s33-k-400-err}}{\kilo\joule\per\mole}, bei \SI{\val{s33-k-1000}}{\kelvin} aber um
\SI{\val{s33-k-1000-err}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
Für die Ammoniaksynthese weicht sie bei \SI{\val{s33-k-400}}{\kelvin} nur
um \SI{\val{s33-k-400-err}}{\kilo\joule\per\mole} vom vollständigen Integral ab, bei \SI{\val{s33-k-1000}}{\kelvin} aber um
\SI{\val{s33-k-1000-err}}{\kilo\joule\per\mole}.
```
Reason: "verfehlt ... um" is the "misses by" calque OS rewrote in Chapter 0 as "weicht ... ab" (P3).

**F99** · Where: ch03_03.tex:465–466 · Severity: suggestion · Pattern: B
Now:
```tex
Dasselbe Gesetz überträgt eine Umwandlungsenthalpie von einer Temperatur auf eine andere, mit der
Wärmekapazität der neuen Phase minus der der alten anstelle von $\Delta_\mathrm{r}C_p^\circ$.
```
Proposed:
```tex
Dasselbe Gesetz überträgt eine Umwandlungsenthalpie von einer Temperatur auf eine andere; an die Stelle
von $\Delta_\mathrm{r}C_p^\circ$ tritt dann die Wärmekapazität der neuen Phase minus die der alten.
```
Reason: ", mit ... anstelle von ..." trails after the closed clause.

### ch03_01_practice.tex

**F100** · Where: ch03_01_practice.tex:14–17 · Severity: suggestion · Pattern: B
Now:
```tex
Für
$\mathrm{H_2(g)}+\frac{1}{2}\mathrm{O_2(g)}$ ${}\rightarrow\mathrm{H_2O(l)}$ beträgt die
Standardreaktionsenthalpie bei \SI{\val{s31-T0}}{\kelvin}, die Standardverbrennungsenthalpie von
Wasserstoff, $-\SI{\val{s31-e1-h2c}}{\kilo\joule\per\mole}$.
```
Proposed:
```tex
Die
Standardreaktionsenthalpie von $\mathrm{H_2(g)}+\frac{1}{2}\mathrm{O_2(g)}$ ${}\rightarrow\mathrm{H_2O(l)}$ ist die
Standardverbrennungsenthalpie von Wasserstoff; bei \SI{\val{s31-T0}}{\kelvin} beträgt sie
$-\SI{\val{s31-e1-h2c}}{\kilo\joule\per\mole}$.
```
Reason: an apposition between subject and value; the value trails after it.

**F101** · Where: ch03_01_practice.tex:27–29 · Severity: suggestion · Pattern: B
Now:
```tex
Nehmen Sie die Schmelzenthalpie,
\SI{\val{s31-tp-fus}}{\kilo\joule\per\mole}, und die Verdampfungsenthalpie,
\SI{\val{s31-tp-vap}}{\kilo\joule\per\mole}, des Wassers an seinem Tripelpunkt
```
Proposed:
```tex
Nehmen Sie die Schmelzenthalpie
(\SI{\val{s31-tp-fus}}{\kilo\joule\per\mole}) und die Verdampfungsenthalpie
(\SI{\val{s31-tp-vap}}{\kilo\joule\per\mole}) des Wassers an seinem Tripelpunkt
```
Reason: the genitive "des Wassers" is cut off from its nouns by two comma appositions.

**F102** · Where: ch03_01_practice.tex:38–39 · Severity: suggestion · Pattern: E
Now:
```tex
Wasserdampf mit der Masse \SI{\val{s31-e5-m}}{\gram}, am
Normalsiedepunkt des Wassers, kondensiert auf der Haut,
```
Proposed:
```tex
Wasserdampf mit der Masse \SI{\val{s31-e5-m}}{\gram} und der Temperatur des
Normalsiedepunkts kondensiert auf der Haut,
```
Reason: comma insertion between subject and verb copies the English.

**F103** · Where: ch03_01_practice.tex:46–50 · Severity: should-fix · Pattern: E
Now:
```tex
(a) Berechnen Sie mit dem Satz von Hess aus der
Standardverbrennungsenthalpie von Methan, $-\SI{\val{s31-ch4-c}}{\kilo\joule\per\mole}$, und der
Standardverdampfungsenthalpie von Wasser, \SI{\val{s31-w-dvap-std}}{\kilo\joule\per\mole}, beide bei
\SI{\val{s31-T0}}{\kelvin}, das $\Delta_\mathrm{r}H^\circ$ von
$\mathrm{CH_4(g)}+2\,\mathrm{O_2(g)}$ ${}\rightarrow\mathrm{CO_2(g)}+2\,\mathrm{H_2O(g)}$.
```
Proposed:
```tex
(a) Berechnen Sie mit dem Satz von Hess das $\Delta_\mathrm{r}H^\circ$ von
$\mathrm{CH_4(g)}+2\,\mathrm{O_2(g)}$ ${}\rightarrow\mathrm{CO_2(g)}+2\,\mathrm{H_2O(g)}$, und zwar aus der
Standardverbrennungsenthalpie von Methan ($-\SI{\val{s31-ch4-c}}{\kilo\joule\per\mole}$) und der
Standardverdampfungsenthalpie von Wasser (\SI{\val{s31-w-dvap-std}}{\kilo\joule\per\mole}), beide bei
\SI{\val{s31-T0}}{\kelvin}.
```
Reason: the object of "Berechnen Sie" comes after 30 words of inputs; the student reads the task last.

**F104** · Where: ch03_01_practice.tex:62–64 · Severity: suggestion · Pattern: C
Now:
```tex
Bestimmen Sie $\Delta\nu_\mathrm{g}$ für die Gärung, und berechnen Sie die Arbeit, die das
entweichende Gas, als ideal behandelt, für je \SI{\val{s31-p2-m}}{\kilo\gram} vergorener Glucose an der
Atmosphäre verrichtet.
```
Proposed:
```tex
Bestimmen Sie $\Delta\nu_\mathrm{g}$ für die Gärung. Behandeln Sie das entweichende Gas als ideal, und
berechnen Sie, welche Arbeit es für je \SI{\val{s31-p2-m}}{\kilo\gram} vergorener Glucose an der
Atmosphäre verrichtet.
```
Reason: participle insertion inside a relative clause ("das entweichende Gas, als ideal behandelt,").

### ch03_01_solutions.tex

**F105** · Where: ch03_01_solutions.tex:12 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Ein Standarddruck von \val{s31-atm}~atm, \val{s31-atm-pct}\,\% höher, ändert
```
Proposed:
```tex
(b) Ein um \val{s31-atm-pct}\,\% höherer Standarddruck von \val{s31-atm}~atm ändert
```
Reason: comma apposition "…, 1,3 % höher," between subject and verb.

### ch03_02_practice.tex

**F106** · Where: ch03_02_practice.tex:40–41 · Severity: should-fix · Pattern: E
Now:
```tex
(c) Wievielmal so viel Kohlenstoffdioxid pro Megajoule wie Methan setzt Octan frei, und warum setzt
Methanol,
```
Proposed:
```tex
(c) Wievielmal so viel Kohlenstoffdioxid wie Methan setzt Octan pro Megajoule frei? Warum setzt
Methanol,
```
Reason: "pro Megajoule wie Methan" splits the comparison; two questions joined by ", und warum".

**F107** · Where: ch03_02_practice.tex:44–46 · Severity: suggestion · Pattern: E
Now:
```tex
(b) Schätzen Sie dieselbe Größe aus mittleren
Bindungsenthalpien für einen Ring aus drei C--C-Einfachbindungen, drei C=C-Doppelbindungen und sechs
C--H-Bindungen ab, mit den in Abschnitt~\ref{sec-ch03-formation} gewonnenen Werten (C--C
```
Proposed:
```tex
(b) Schätzen Sie dieselbe Größe für einen Ring aus drei C--C-Einfachbindungen, drei C=C-Doppelbindungen und sechs
C--H-Bindungen ab. Verwenden Sie dazu die mittleren Bindungsenthalpien aus Abschnitt~\ref{sec-ch03-formation} (C--C
```
Reason: ", mit den ... Werten" trails after the closed separable verb "ab".

### ch03_02_solutions.tex

**F108** · Where: ch03_02_solutions.tex:53–54 · Severity: should-fix · Pattern: C
Now:
```tex
Gleichmäßig auf die drei N--H-Bindungen verteilt,
ergibt sich die mittlere N--H-Bindungsenthalpie, \SI{\val{s32-b-NH}}{\kilo\joule\per\mole};
```
Proposed:
```tex
Verteilen wir die Atomisierungsenthalpie gleichmäßig auf die drei N--H-Bindungen,
so ergibt sich die mittlere N--H-Bindungsenthalpie von \SI{\val{s32-b-NH}}{\kilo\joule\per\mole};
```
Reason: dangling participle: nothing in the sentence is "verteilt".

**F109** · Where: ch03_02_solutions.tex:99–100 · Severity: should-fix · Pattern: A
Now:
```tex
trägt und Octan nur etwa zwei, und Wasserstoff
verbrennt zu Wasser, nicht zu Kohlenstoffdioxid.
```
Proposed:
```tex
trägt und Octan nur etwa zwei und weil Wasserstoff
zu Wasser verbrennt, nicht zu Kohlenstoffdioxid.
```
Reason: ", und Wasserstoff verbrennt" leaves the weil-clause; the reader cannot tell whether it is still part of the reason.

**F110** · Where: ch03_02_solutions.tex:118–121 · Severity: should-fix · Pattern: B
Now:
```tex
Der Weg über die Bindungen
ergibt \SI{\val{s32-p2-gap}}{\kilo\joule\per\mole} mehr als der Weg über die Hydrierung im Text, nahe
am Dreifachen des Fehlers der Bindungsschätzung für Cyclohexen im Kurzbeispiel,
\SI{\val{s32-p2-3qe}}{\kilo\joule\per\mole}; der Weg
```
Proposed:
```tex
Der Weg über die Bindungen
ergibt \SI{\val{s32-p2-gap}}{\kilo\joule\per\mole} mehr als der Weg über die Hydrierung im Text. Das liegt nahe
am Dreifachen des Fehlers der Bindungsschätzung für Cyclohexen im Kurzbeispiel, also bei
\SI{\val{s32-p2-3qe}}{\kilo\joule\per\mole}; der Weg
```
Reason: verbless trailing apposition; the final value reads as the error, but it is three times the error (s32-p2-3qe).

### ch03_03_practice.tex

**F111** · Where: ch03_03_practice.tex:23–25 · Severity: should-fix · Pattern: B
Now:
```tex
übersteigt der Wärmestrom in die Probenzelle die Basislinie, die dem Anteil des
entfalteten Proteins folgt (die gestrichelte Kurve in Abbildung~\ref{fig-ch03-cal-dsc}), um
\SI{\val{s33-ed-flow}}{\micro\watt}.
```
Proposed:
```tex
übersteigt der Wärmestrom in die Probenzelle um \SI{\val{s33-ed-flow}}{\micro\watt} die Basislinie,
die dem Anteil des entfalteten Proteins folgt (die gestrichelte Kurve in Abbildung~\ref{fig-ch03-cal-dsc}).
```
Reason: "um [Wert]" arrives after a relative clause and a parenthesis, far from "übersteigt".

### ch03_03_solutions.tex

**F112** · Where: ch03_03_solutions.tex:50 · Severity: suggestion · Pattern: B
Now:
```tex
${}\approx\SI{\val{s33-ed-area}}{\kilo\joule\per\mole}$, weniger als die repräsentativen
```
Proposed:
```tex
${}\approx\SI{\val{s33-ed-area}}{\kilo\joule\per\mole}$. Das ist weniger als die repräsentativen
```
Reason: verbless trailing comparison after the result.

**F113** · Where: ch03_03_solutions.tex:83–84 · Severity: suggestion · Pattern: D
Now:
```tex
${}=\SI{-\val{s33-e5-dH}}{\kilo\joule\per\mole}$, in den angegebenen Stellen gleich dem tabellierten
Wert \SI{-\val{s33-e5-janaf}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
${}=\SI{-\val{s33-e5-dH}}{\kilo\joule\per\mole}$; auf die angegebenen Stellen genau ist das der tabellierte
Wert \SI{-\val{s33-e5-janaf}}{\kilo\joule\per\mole}.
```
Reason: "in den angegebenen Stellen gleich" renders "equal to the figures given"; German says "auf ... Stellen genau".

**F114** · Where: ch03_03_solutions.tex:110 · Severity: suggestion · Pattern: B
Now:
```tex
auf \SI{\val{s33-p2-vap}}{\kilo\joule\per\mole}, \val{s33-p2-err-pct}\,\% über dem gemessenen Wert
```
Proposed:
```tex
auf \SI{\val{s33-p2-vap}}{\kilo\joule\per\mole}; das sind \val{s33-p2-err-pct}\,\% mehr als der gemessene Wert
```
Reason: two values with only a comma between them (§3a) in a verbless apposition.

**F115** · Where: ch03_03_solutions.tex:132–133 · Severity: suggestion · Pattern: B
Now:
```tex
so ergibt sich
\SI{-\val{s33-p3-naive}}{\kilo\joule\per\mole}, die Bildungsenthalpie einer Flüssigkeit,
```
Proposed:
```tex
so ergibt sich
\SI{-\val{s33-p3-naive}}{\kilo\joule\per\mole}. Das ist die Bildungsenthalpie einer Flüssigkeit,
```
Reason: trailing apposition with a relative clause after the result.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 2 | 12 | 14 |
| B trailing appositions, formulas or values misplaced (§3c, §3a) | 20 | 30 | 50 |
| C nested relatives, participle insertions and chains | 8 | 4 | 12 |
| D calques | 5 | 8 | 13 |
| E English information order | 5 | 7 | 12 |
| F same stem twice, redundant words | 0 | 3 | 3 |
| G nominal style | 0 | 1 | 1 |
| H ambiguous pronoun (role 0.2 rule) | 3 | 7 | 10 |
| **Total** | **43** | **72** | **115** |

Paragraphs: 163 units (prose blocks of the three sections and the opener, boxes and captions counted as blocks,
and each practice item and solution counted once; counted by script). 39 contain at least one should-fix:
**23.9 %**. With suggestions, 81 units (49.7 %) carry a flag.

Not flagged on purpose: short relative clauses that read normally ("Bindungen, die die Reaktion überstehen", where
the plural verb settles the subject); values set off by commas directly after their noun where §3c allows it ("bis zu
seinem Normalsiedepunkt, …"); infinitive subjects that are ordinary German ("Ein Mol A zu zerlegen ist …"); the
book's "wir"/"Sie" register; locked terms; titles; and many sentences that are merely phrased differently from how I
would phrase them.

## Verdict

Chapter 3 is correct, terminologically clean German. To a German professor of physical chemistry it still reads like
a careful translation in about one paragraph in four, more often than Chapter 10 (17.6 %). The dominant fault is the
English apposition: values, formulas and definitions set off by commas after the verb or after the wrong noun (50 of
115 flags). Next come participle insertions ("Für Octan, zu Kohlenstoffdioxid … verbrannt, …") and English gerund
subjects rendered as infinitives ("… zu erwärmen, erfordert"). The stiffness clusters in the number-carrying prose of
3.1 and 3.2 (transition enthalpies, fuels, bond enthalpies) and in the DSC and Kirchhoff paragraphs of 3.3. The
derivations, the method and answer steps of the worked examples, and most solutions read naturally.

## For OS

None. Every proposed rewrite was checked against `book/src/ch03_*.tex`; each keeps all statements, conditions, signs
and numbers. Two value keys were checked in `work/ch03/03-02/final/compute/ch03_02.py`, because the German apposition
misattributes them: `s32-bz-3` is three times the cyclohexene value (F62), and `s32-p2-3qe` is three times the
quick-example error (F110).

Note for English 2.1 (not a German flag): the English has the same misleading apposition in both places
(`book/src/ch03_02.tex`, "three times the value for cyclohexene, \SI{\val{s32-bz-3}}…"; `ch03_02_solutions.tex`,
"close to three times the error …, \SI{\val{s32-p2-3qe}}…").
