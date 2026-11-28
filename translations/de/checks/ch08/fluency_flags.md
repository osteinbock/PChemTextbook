# Fluency flags, Chapter 8 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, `translations/de/checks/ch10/fluency_sample_os.md`, CLAUDE.md rules 1–3
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch08_opener.tex`,
  `ch08_01.tex` … `ch08_04.tex`, `ch08_01_practice.tex` … `ch08_04_practice.tex`, `ch08_01_solutions.tex` …
  `ch08_04_solutions.tex`, in the working copy of 2026-11-24 (including the uncommitted edit to `ch08_03.tex`);
  English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks.
  Each **Now** was checked by script to be an exact substring that occurs exactly once in its file; the line numbers
  in **Where** come from the same script. Every macro, `\val`, `\SI`, `\ref`, `\label`, `\term` and math is kept;
  no number is typed. A few proposals repeat a symbol already in the sentence (noted in the reason).
- Pronoun rule (v0.2): no proposal leaves a relative pronoun that can point to two nouns or be read as subject or
  object. Several flags (C) remove such pronouns from the present text ("die die", "das jedes Gas", "das Beispiel").
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains, ambiguous relative pronouns; (D) calques;
  (E) English information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch08_opener.tex

No flags. The opener reads naturally.

### ch08_01.tex

**F1** · Where: ch08_01.tex:8 · Severity: suggestion · Pattern: B
Now:
```tex
Standardreaktionsenthalpie die Gleichgewichtskonstante fest, $K=\exp(-\Delta_\mathrm{r}G^\circ/(RT))$.}
```
Proposed:
```tex
Standardreaktionsenthalpie die Gleichgewichtskonstante $K=\exp(-\Delta_\mathrm{r}G^\circ/(RT))$ fest.}
```
Reason: the formula names the constant and belongs next to it, not after "fest" (§3c).

**F2** · Where: ch08_01.tex:10–12 · Severity: should-fix · Pattern: B
Now:
```tex
Dissoziation in braunes Stickstoffdioxid, $\mathrm{N_2O_4(g)}\rightarrow2\,\mathrm{NO_2(g)}$, hat
eine positive freie Standardreaktionsenthalpie, $+\SI{\val{s81-n-G}}{\kilo\joule\per\mole}$ bei
\SI{\val{s81-T}}{\kelvin}, und doch stellt sich das Gas bei \SI{\val{s81-p}}{\bar} auf einen
```
Proposed:
```tex
Dissoziation in braunes Stickstoffdioxid ($\mathrm{N_2O_4(g)}\rightarrow2\,\mathrm{NO_2(g)}$) hat
bei \SI{\val{s81-T}}{\kelvin} eine positive freie Standardreaktionsenthalpie von
$+\SI{\val{s81-n-G}}{\kilo\joule\per\mole}$, und doch stellt sich das Gas bei \SI{\val{s81-p}}{\bar} auf einen
```
Reason: two English appositions in one clause; the value with its temperature trails the noun.

**F3** · Where: ch08_01.tex:13–15 · Severity: suggestion · Pattern: A
Now:
```tex
Der Standardwert vergleicht
reine Reaktanten mit reinen Produkten, wie schon Abschnitt~\ref{sec-ch05-gibbs} betont hat, und
entscheidet daher allein nicht darüber, wie weit eine Reaktion abläuft.
```
Proposed:
```tex
Wie schon Abschnitt~\ref{sec-ch05-gibbs} betont hat, vergleicht
der Standardwert reine Reaktanten mit reinen Produkten und
entscheidet daher allein nicht darüber, wie weit eine Reaktion abläuft.
```
Reason: the inserted "wie"-clause separates the two verbs of one subject.

**F4** · Where: ch08_01.tex:15–17 · Severity: should-fix · Pattern: A
Now:
```tex
Darüber entscheidet die
freie Enthalpie des tatsächlichen Gemischs, und während die Reaktion abläuft, durchläuft sie
irgendwo zwischen reinem Reaktanten und reinem Produkt ein Minimum.
```
Proposed:
```tex
Darüber entscheidet die
freie Enthalpie des tatsächlichen Gemischs. Sie durchläuft, während die Reaktion fortschreitet,
irgendwo zwischen reinem Reaktanten und reinem Produkt ein Minimum.
```
Reason: after "während die Reaktion abläuft" the "sie" first points to the reaction, not to the free enthalpy.

**F5** · Where: ch08_01.tex:20–21 · Severity: suggestion · Pattern: C
Now:
```tex
erfüllt dieselbe, durch die dimensionslose Zahl \(K\)
ausgedrückte Gleichgewichtsbedingung.
```
Proposed:
```tex
erfüllt dieselbe Gleichgewichtsbedingung,
ausgedrückt durch die dimensionslose Zahl \(K\).
```
Reason: participle phrase piled up before the noun.

**F6** · Where: ch08_01.tex:27–28 · Severity: suggestion · Pattern: A
Now:
```tex
höchstens bis
\SI{\val{s81-n0}}{\mole}, und die Stoffmengen sind
```
Proposed:
```tex
höchstens bis
\SI{\val{s81-n0}}{\mole}. Die Stoffmengen sind dann
```
Reason: a 50-word chain of four clauses; the amounts start a new thought.

**F7** · Where: ch08_01.tex:57 · Severity: suggestion · Pattern: B
Now:
```tex
Die Klammer ist die freie Standardreaktionsenthalpie $\Delta_\mathrm{r}G^\circ$, die Änderung der
```
Proposed:
```tex
Die Klammer ist die freie Standardreaktionsenthalpie $\Delta_\mathrm{r}G^\circ$: die Änderung der
```
Reason: ", die Änderung" first reads as a relative clause.

**F8** · Where: ch08_01.tex:70 · Severity: suggestion · Pattern: C
Now:
```tex
das ist die freie Enthalpie, die die beiden Gase hätten, wenn sie in
```
Proposed:
```tex
das ist die freie Enthalpie, welche die beiden Gase hätten, wenn sie in
```
Reason: "die die"; "welche" keeps the clause and removes the stumble.

**F9** · Where: ch08_01.tex:71–72 · Severity: suggestion · Pattern: B
Now:
```tex
Der zweite, die beiden
logarithmischen Terme zusammen, ist die freie Mischungsenthalpie aus Abschnitt~\ref{sec-ch07-ideal}.
```
Proposed:
```tex
Der zweite Teil besteht aus den beiden
logarithmischen Termen und ist die freie Mischungsenthalpie aus Abschnitt~\ref{sec-ch07-ideal}.
```
Reason: an apposition between subject and verb, taken over from English.

**F10** · Where: ch08_01.tex:75–77 · Severity: should-fix · Pattern: B
Now:
```tex
Die Kurve fällt auf ein Minimum, das
\SI{\val{s81-fig-Gmin}}{\kilo\joule} unter dem reinen Distickstofftetroxid liegt, bei
$\xi=\SI{\val{s81-fig-xi}}{\mole}$, obwohl die Gerade auf ganzer Länge ansteigt.
```
Proposed:
```tex
Die Kurve fällt bei $\xi=\SI{\val{s81-fig-xi}}{\mole}$ auf ein Minimum, das
\SI{\val{s81-fig-Gmin}}{\kilo\joule} unter dem reinen Distickstofftetroxid liegt,
obwohl die Gerade auf ganzer Länge ansteigt.
```
Reason: "bei ξ = …" trails behind the relative clause and seems to belong to "Distickstofftetroxid".

**F11** · Where: ch08_01.tex:84 · Severity: suggestion · Pattern: A
Now:
```tex
getrennt bleiben, und der Mischungsterm ist das $-T$-Fache dieser Mischungsentropie
```
Proposed:
```tex
getrennt bleiben. Der Mischungsterm ist das $-T$-Fache dieser Mischungsentropie
```
Reason: the link to the mixing term is a new statement after a long comparison.

**F12** · Where: ch08_01.tex:98–99 · Severity: suggestion · Pattern: D
Now:
```tex
(b) Ihre Steigung, die freie Reaktionsenthalpie
  (durchgezogen), verglichen mit dem konstanten Standardwert (gestrichelt).
```
Proposed:
```tex
(b) Ihre Steigung, die freie Reaktionsenthalpie
  (durchgezogen), und zum Vergleich der konstante Standardwert (gestrichelt).
```
Reason: "verglichen mit" tail (role file, calques).

**F13** · Where: ch08_01.tex:125–126 · Severity: should-fix · Pattern: B
Now:
```tex
Das Symbol $\Delta_\mathrm{r}$ steht hier für eine Ableitung, die Änderung von $G$ pro Mol
Formelumsatz bei fester Zusammensetzung, und nicht für die Differenz
```
Proposed:
```tex
Das Symbol $\Delta_\mathrm{r}$ steht hier für eine Ableitung (die Änderung von $G$ pro Mol
Formelumsatz bei fester Zusammensetzung) und nicht für die Differenz
```
Reason: ", die Änderung" reads as a relative pronoun, and the "nicht für" contrast gets lost.

**F14** · Where: ch08_01.tex:129–130 · Severity: suggestion · Pattern: B
Now:
```tex
Distickstofftetroxid das Gleichgewicht erreicht, ist eine andere Größe,
$\Delta G=-\SI{\val{s81-fig-Gmin}}{\kilo\joule}$, die Tiefe des Minimums in
```
Proposed:
```tex
Distickstofftetroxid das Gleichgewicht erreicht, ist eine andere Größe:
$\Delta G=-\SI{\val{s81-fig-Gmin}}{\kilo\joule}$, die Tiefe des Minimums in
```
Reason: two appositions in a row; the colon announces them.

**F15** · Where: ch08_01.tex:135–137 · Severity: suggestion · Pattern: A
Now:
```tex
Wo $\Delta_\mathrm{r}G>0$ ist, läuft sie rückwärts, und im Minimum, wo die Tangente
waagerecht ist (Abschnitt~\ref{sec-ch01-vdw}), ist $\Delta_\mathrm{r}G=0$, und das Gemisch ist im
Gleichgewicht.
```
Proposed:
```tex
Wo $\Delta_\mathrm{r}G>0$ ist, läuft sie rückwärts. Im Minimum, wo die Tangente
waagerecht ist (Abschnitt~\ref{sec-ch01-vdw}), ist $\Delta_\mathrm{r}G=0$, und das Gemisch ist im
Gleichgewicht.
```
Reason: ", und … , und" chain of three "ist" clauses.

**F16** · Where: ch08_01.tex:138–139 · Severity: suggestion · Pattern: C
Now:
```tex
weil das chemische Potential eines Produkts, das kaum
vorhanden ist, den Term $\ln x_\mathrm{B}$ enthält,
```
Proposed:
```tex
weil das chemische Potential eines kaum
vorhandenen Produkts den Term $\ln x_\mathrm{B}$ enthält,
```
Reason: two nested relative clauses ("das …, der …"); the first is a short attribute.

**F17** · Where: ch08_01.tex:185–186 · Severity: suggestion · Pattern: B
Now:
```tex
Die durchgezogene Kurve in Teilbild (b) ist die gestrichelte Linie,
verschoben um $RT\ln Q$, und sie durchläuft unterwegs jeden Wert.
```
Proposed:
```tex
Die durchgezogene Kurve in Teilbild (b) ist die um $RT\ln Q$
verschobene gestrichelte Linie und durchläuft unterwegs jeden Wert.
```
Reason: trailing participle ("verschoben um") from English word order.

**F18** · Where: ch08_01.tex:229–231 · Severity: should-fix · Pattern: C
Now:
```tex
sie bildet Produkte, bis $Q$ auf $K$ gestiegen ist oder bis ein
Reaktant, der als reiner Feststoff oder reine Flüssigkeit vorliegt, aufgebraucht ist, wie es bei
Kalkstein geschehen kann, der an der Luft erhitzt wird.
```
Proposed:
```tex
sie bildet Produkte, bis $Q$ auf $K$ gestiegen ist oder bis ein
Reaktant aufgebraucht ist, der als reiner Feststoff oder reine Flüssigkeit vorliegt. So kann es
Kalkstein ergehen, der an der Luft erhitzt wird.
```
Reason: a relative clause inside the "bis"-clause, then a "wie"-clause with another relative clause.

**F19** · Where: ch08_01.tex:232–233 · Severity: suggestion · Pattern: B
Now:
```tex
ist die Regel der allgemeinen Chemie, und Gl.~\ref{eq-ch08-rgk-qk} liefert ihren Grund, das
Vorzeichen der Steigung von $G$.
```
Proposed:
```tex
ist die Regel der allgemeinen Chemie, und Gl.~\ref{eq-ch08-rgk-qk} liefert ihren Grund: das
Vorzeichen der Steigung von $G$.
```
Reason: trailing apposition after the verb.

**F20** · Where: ch08_01.tex:250 · Severity: should-fix · Pattern: E
Now:
```tex
In der zweiten Summe ist eine Zahl mal ein Logarithmus der Logarithmus einer Potenz,
```
Proposed:
```tex
In der zweiten Summe ist das Produkt aus einer Zahl und einem Logarithmus der Logarithmus einer Potenz,
```
Reason: "ein Logarithmus der Logarithmus" reads as a genitive; the predicate cannot be found.

**F21** · Where: ch08_01.tex:275–276 · Severity: should-fix · Pattern: C
Now:
```tex
Bezogen auf $K$, das
Beispiel~\ref{ex-ch08-rgk-n2o4} zu \val{s81-n-K} bestimmt, hat dieses Gemisch $Q>K$.
```
Proposed:
```tex
Gemessen an $K$, das nach
Beispiel~\ref{ex-ch08-rgk-n2o4} den Wert \val{s81-n-K} hat, ist bei diesem Gemisch $Q>K$.
```
Reason: "das Beispiel" first reads as article and noun; the relative pronoun is lost. In the proposal "das" can
only be the subject.

**F22** · Where: ch08_01.tex:281–284 · Severity: should-fix · Pattern: B
Now:
```tex
Es kommt auf das Verhältnis $\Delta_\mathrm{r}G^\circ/(RT)$ an, das die freie
Standardreaktionsenthalpie mit $RT$ vergleicht, einer Energie von derselben Größenordnung wie die
kinetische Energie der Translation eines Mols Gasmoleküle, $\tfrac{3}{2}RT$
(Abschnitt~\ref{sec-ch01-speeds}).
```
Proposed:
```tex
Es kommt auf das Verhältnis $\Delta_\mathrm{r}G^\circ/(RT)$ an: Es vergleicht die freie
Standardreaktionsenthalpie mit $RT$. Diese Energie hat dieselbe Größenordnung wie die
kinetische Energie $\tfrac{3}{2}RT$ der Translation eines Mols Gasmoleküle
(Abschnitt~\ref{sec-ch01-speeds}).
```
Reason: dative apposition after the verb, and the formula far from its noun (§3c); "das die" is also ambiguous.

**F23** · Where: ch08_01.tex:361–363 · Severity: should-fix · Pattern: E
Now:
```tex
und die Stoffmengenanteile betragen
\val{s81-fig-xno2} für Stickstoffdioxid, genug, um das Gas braun zu färben, und
\val{s81-fig-xn2o4} für Distickstofftetroxid.
```
Proposed:
```tex
und die Stoffmengenanteile betragen
\val{s81-fig-xno2} für Stickstoffdioxid und
\val{s81-fig-xn2o4} für Distickstofftetroxid. Dieser Anteil Stickstoffdioxid genügt, um das Gas braun zu färben.
```
Reason: the comment "genug, um …" splits the two coordinated values.

**F24** · Where: ch08_01.tex:380–381 · Severity: suggestion · Pattern: B
Now:
```tex
ist die Gleichgewichtskonstante ein Produkt aus zwei Faktoren,
$K=\exp(-\Delta_\mathrm{r}H^\circ/(RT))\,\exp(\Delta_\mathrm{r}S^\circ/R)$, einem für jeden Term.
```
Proposed:
```tex
ist die Gleichgewichtskonstante ein Produkt aus zwei Faktoren, je einem für jeden Term:
$K=\exp(-\Delta_\mathrm{r}H^\circ/(RT))\,\exp(\Delta_\mathrm{r}S^\circ/R)$.
```
Reason: the dative "einem für jeden Term" trails behind the formula.

**F25** · Where: ch08_01.tex:388–391 · Severity: suggestion · Pattern: A
Now:
```tex
Aus vier Mol Gas werden
zwei, und der Entropiefaktor beträgt nur ${\val{s81-a-fS-m}\times10^{\val{s81-a-fS-e}}}$, aber die
Reaktion setzt Wärme frei, und der Enthalpiefaktor von
${\val{s81-a-fH-m}\times10^{\val{s81-a-fH-e}}}$ überwiegt ihn.
```
Proposed:
```tex
Aus vier Mol Gas werden
zwei, und der Entropiefaktor beträgt nur ${\val{s81-a-fS-m}\times10^{\val{s81-a-fS-e}}}$. Die
Reaktion setzt aber Wärme frei, und der Enthalpiefaktor von
${\val{s81-a-fH-m}\times10^{\val{s81-a-fH-e}}}$ überwiegt den Entropiefaktor.
```
Reason: ", und …, aber …, und" chain; "ihn" is far from its noun.

**F26** · Where: ch08_01.tex:393 · Severity: should-fix · Pattern: C
Now:
```tex
freigesetzten Wärme zufließt, und $K$ wägt sie gegen die Entropie des Systems ab.
```
Proposed:
```tex
freigesetzten Wärme zufließt, und $K$ wägt diese Entropie gegen die des Systems ab.
```
Reason: "sie" can point to the entropy, the surroundings or the heat.

**F27** · Where: ch08_01.tex:403–406 · Severity: should-fix · Pattern: B
Now:
```tex
Der Standardwert ist bei gegebener Temperatur eine feste Zahl, die Steigung der Geraden zwischen
reinem Reaktanten und reinem Produkt in ihren Standardzuständen. Für das Distickstofftetroxid aus
Abbildung~\ref{fig-ch08-rgk-gxi} beträgt er bei jeder Zusammensetzung
$+\SI{\val{s81-n-G}}{\kilo\joule\per\mole}$, die gestrichelte Linie in Teilbild (b).
```
Proposed:
```tex
Der Standardwert ist bei gegebener Temperatur eine feste Zahl: die Steigung der Geraden zwischen
reinem Reaktanten und reinem Produkt in ihren Standardzuständen. Für das Distickstofftetroxid aus
Abbildung~\ref{fig-ch08-rgk-gxi} beträgt er bei jeder Zusammensetzung
$+\SI{\val{s81-n-G}}{\kilo\joule\per\mole}$ (die gestrichelte Linie in Teilbild (b)).
```
Reason: "eine feste Zahl, die Steigung" reads as a relative clause; the second apposition trails after a value.

**F28** · Where: ch08_01.tex:407–409 · Severity: should-fix · Pattern: B
Now:
```tex
Gleichgewicht verschwindet die Steigung bei der tatsächlichen Zusammensetzung, $\Delta_\mathrm{r}G$,
die von $-\infty$ beim reinen Reaktanten ansteigt und bei $\xi=\SI{\val{s81-fig-xi}}{\mole}$ durch
null geht.
```
Proposed:
```tex
Gleichgewicht verschwindet die Steigung $\Delta_\mathrm{r}G$ bei der tatsächlichen Zusammensetzung.
Diese Steigung wächst von $-\infty$ beim reinen Reaktanten an und geht bei $\xi=\SI{\val{s81-fig-xi}}{\mole}$ durch
null.
```
Reason: the symbol trails after the wrong noun, and "die" can point to the slope or the composition.

**F29** · Where: ch08_01.tex:416–417 · Severity: should-fix · Pattern: C
Now:
```tex
in die Form über,
die die allgemeine Chemie in $K$ einsetzt.
```
Proposed:
```tex
in die Form über,
die in der allgemeinen Chemie in $K$ eingesetzt wird.
```
Reason: "die die allgemeine Chemie": the relative pronoun can be read as subject or object.

**F30** · Where: ch08_01.tex:433–437 · Severity: should-fix · Pattern: A
Now:
```tex
Sein chemisches Potential
wird von der reinen Flüssigkeit bei derselben Temperatur und demselben Druck aus gemessen,
$\mu_\mathrm{A}=\mu_\mathrm{A}^*+RT\ln a_\mathrm{A}$ (Abschnitt~\ref{sec-ch07-activities}), sodass
das reine Lösungsmittel $a_\mathrm{A}=1$ hat, und in einer idealen Lösung ist seine Aktivität sein
Stoffmengenanteil.
```
Proposed:
```tex
Sein chemisches Potential
$\mu_\mathrm{A}=\mu_\mathrm{A}^*+RT\ln a_\mathrm{A}$ wird von der reinen Flüssigkeit bei derselben
Temperatur und demselben Druck aus gemessen (Abschnitt~\ref{sec-ch07-activities}), sodass
das reine Lösungsmittel $a_\mathrm{A}=1$ hat. In einer idealen Lösung ist seine Aktivität sein
Stoffmengenanteil.
```
Reason: formula after the verb (§3c) and a "sodass …, und" chain.

**F31** · Where: ch08_01.tex:476 · Severity: suggestion · Pattern: A
Now:
```tex
Kalkstein kann sich an der Luft demnach nicht zersetzen, und Branntkalk, der an der Luft liegt,
```
Proposed:
```tex
Kalkstein kann sich an der Luft demnach nicht zersetzen. Branntkalk, der an der Luft liegt,
```
Reason: two subjects, the second with its own relative clause, in one 40-word sentence.

**F32** · Where: ch08_01.tex:488–489 · Severity: suggestion · Pattern: A
Now:
```tex
$\Delta_\mathrm{r}G=\mu_{\mathrm{H_2O(g)}}-\mu_{\mathrm{H_2O(l)}}$, und dass sie im Gleichgewicht
verschwindet, ist die Gleichheit
```
Proposed:
```tex
$\Delta_\mathrm{r}G=\mu_{\mathrm{H_2O(g)}}-\mu_{\mathrm{H_2O(l)}}$. Dass sie im Gleichgewicht
verschwindet, ist genau die Gleichheit
```
Reason: ", und dass …, ist" after a formula; a subject clause needs its own sentence.

**F33** · Where: ch08_01.tex:513–514 · Severity: should-fix · Pattern: C
Now:
```tex
weil ihre Aktivitätskoeffizienten schon bei Konzentrationen, die die meisten Chemiker verdünnt
nennen, unter 1 fallen
```
Proposed:
```tex
weil ihre Aktivitätskoeffizienten schon bei Konzentrationen, die den meisten Chemikern als verdünnt
gelten, unter 1 fallen
```
Reason: "die die meisten Chemiker": both nouns are plural, so subject and object can swap.

**F34** · Where: ch08_01.tex:523 · Severity: suggestion · Pattern: D
Now:
```tex
$K_\mathrm{c}={\val{s81-kc-m}\times10^{\val{s81-kc-e}}}$, verglichen mit $K=\val{s81-n-K}$.
```
Proposed:
```tex
$K_\mathrm{c}={\val{s81-kc-m}\times10^{\val{s81-kc-e}}}$ gegenüber $K=\val{s81-n-K}$.
```
Reason: "verglichen mit" tail.

**F35** · Where: ch08_01.tex:536–537 · Severity: suggestion · Pattern: C
Now:
```tex
Weil sich jede Reaktion als Summe von Bildungsreaktionen schreiben lässt, wobei die der Reaktanten
umgekehrt werden, ist ihre Gleichgewichtskonstante
```
Proposed:
```tex
Jede Reaktion lässt sich als Summe von Bildungsreaktionen schreiben, wobei die Bildungsreaktionen der
Reaktanten umgekehrt werden. Daher ist die Gleichgewichtskonstante der Reaktion
```
Reason: "wobei die der Reaktanten" inside the "weil"-clause; "ihre" could refer to the formation reactions.

### ch08_02.tex

**F36** · Where: ch08_02.tex:11 · Severity: should-fix · Pattern: C
Now:
```tex
liefert die eine Beziehung, die jede solche Antwort bestimmt,
```
Proposed:
```tex
liefert die eine Beziehung, von der jede solche Antwort abhängt,
```
Reason: "die jede solche Antwort bestimmt": two feminine nouns, subject and object can swap.

**F37** · Where: ch08_02.tex:31–32 · Severity: suggestion · Pattern: C
Now:
```tex
wobei die durch
$p^\circ=\SI{\val{s82-p0}}{\bar}$ geteilten Partialdrücke als Aktivitäten dienen
```
Proposed:
```tex
wobei die Partialdrücke, geteilt durch
$p^\circ=\SI{\val{s82-p0}}{\bar}$, als Aktivitäten dienen
```
Reason: a participle phrase with a formula piled up before the noun.

**F38** · Where: ch08_02.tex:42 · Severity: suggestion · Pattern: B
Now:
```tex
${}=+\SI{\val{s82-c-G}}{\kilo\joule\per\mole}$, ein deutlicher Schub in die Rückrichtung.
```
Proposed:
```tex
${}=+\SI{\val{s82-c-G}}{\kilo\joule\per\mole}$. Das ist ein deutlicher Schub in die Rückrichtung.
```
Reason: trailing apposition after a result.

**F39** · Where: ch08_02.tex:47–48 · Severity: should-fix · Pattern: B
Now:
```tex
und im neuen Gleichgewicht muss $p_\mathrm{NO_2}^2$ gleich
$Kp^\circ p_\mathrm{N_2O_4}$ sein, einem größeren Produkt als zuvor;
```
Proposed:
```tex
und im neuen Gleichgewicht muss $p_\mathrm{NO_2}^2$ gleich dem nun
größeren Produkt $Kp^\circ p_\mathrm{N_2O_4}$ sein;
```
Reason: dative apposition after "sein"; the reader has to go back to "gleich".

**F40** · Where: ch08_02.tex:55–57 · Severity: suggestion · Pattern: A
Now:
```tex
So treibt ein
Organiker eine Veresterung voran, indem er das entstehende Wasser abdestilliert, und eine
Ammoniakanlage ihre Synthese, indem sie das Produkt aus dem Gas auskondensiert.
```
Proposed:
```tex
So treibt ein
Organiker eine Veresterung voran, indem er das entstehende Wasser abdestilliert, und so treibt eine
Ammoniakanlage ihre Synthese voran, indem sie das Produkt aus dem Gas auskondensiert.
```
Reason: the English gapping leaves the separable verb "voran" behind; German needs it again.

**F41** · Where: ch08_02.tex:70–72 · Severity: should-fix · Pattern: C
Now:
```tex
Sie wird aus $\Delta_\mathrm{r}G^\circ$
berechnet, das jedes Gas auf den Standarddruck $p^\circ$ bezieht, welchen Druck es auch tatsächlich
hat, und hat daher bei gegebener Temperatur einen einzigen Wert.
```
Proposed:
```tex
Sie wird aus $\Delta_\mathrm{r}G^\circ$
berechnet, und darin ist jedes Gas auf den Standarddruck $p^\circ$ bezogen, welchen Druck es auch tatsächlich
hat. Daher hat sie bei gegebener Temperatur einen einzigen Wert.
```
Reason: "das jedes Gas … bezieht": both neuter, subject and object can swap; "und hat" then has to find "Sie".

**F42** · Where: ch08_02.tex:126 · Severity: suggestion · Pattern: A
Now:
```tex
Hineindrücken kommt stattdessen von der Abkühlung, denn die Verdichtung erwärmt das Gas, und beim
```
Proposed:
```tex
Hineindrücken kommt stattdessen von der Abkühlung: Die Verdichtung erwärmt das Gas, und beim
```
Reason: "denn …, und" chain; the colon introduces the explanation.

**F43** · Where: ch08_02.tex:154–156 · Severity: should-fix · Pattern: B
Now:
```tex
gelösten Stoffen fügt die Verdichtung der freien Reaktionsenthalpie den Term
$\Delta_\mathrm{r}V(p-p^\circ)$ hinzu, das Gegenstück zu Gl.~\ref{eq-ch05-gtp-cond} für eine
Reaktion; dabei ist $\Delta_\mathrm{r}V$ das Reaktionsvolumen, die Volumenänderung, wenn die
```
Proposed:
```tex
gelösten Stoffen fügt die Verdichtung den Term $\Delta_\mathrm{r}V(p-p^\circ)$ zur freien
Reaktionsenthalpie hinzu; er ist das Gegenstück zu Gl.~\ref{eq-ch05-gtp-cond} für eine
Reaktion. Dabei ist $\Delta_\mathrm{r}V$ das Reaktionsvolumen, also die Volumenänderung, wenn die
```
Reason: "die Verdichtung der freien Reaktionsenthalpie" reads as a genitive; two appositions trail.

**F44** · Where: ch08_02.tex:159 · Severity: suggestion · Pattern: B
Now:
```tex
deren Volumen um \SI{\val{s82-v-dV}}{\cubic\centi\metre\per\mole} abnimmt, eine typische Größe,
```
Proposed:
```tex
deren Volumen um \SI{\val{s82-v-dV}}{\cubic\centi\metre\per\mole} abnimmt (eine typische Größe),
```
Reason: an apposition between relative clause and main verb.

**F45** · Where: ch08_02.tex:173–174 · Severity: should-fix · Pattern: A
Now:
```tex
die Ammoniaksynthese in Richtung Ammoniak treibt, und der vorige
Unterabschnitt hat gezeigt, dass nichts geschieht, weil sich kein Partialdruck ändert.
```
Proposed:
```tex
die Ammoniaksynthese in Richtung Ammoniak treibt. Der vorige
Unterabschnitt hat gezeigt, dass nichts geschieht, weil sich kein Partialdruck ändert.
```
Reason: a 50-word sentence; the refutation is a new statement.

**F46** · Where: ch08_02.tex:183 · Severity: suggestion · Pattern: E
Now:
```tex
$x_\mathrm{B}=n_\mathrm{B}/n$ in Gl.~\ref{eq-ch08-shf-qp} ein, mit $n$ als Gesamtstoffmenge, und
```
Proposed:
```tex
$x_\mathrm{B}=n_\mathrm{B}/n$ mit der Gesamtstoffmenge $n$ in Gl.~\ref{eq-ch08-shf-qp} ein und
```
Reason: the definition of n trails behind the separable verb.

**F47** · Where: ch08_02.tex:197 · Severity: suggestion · Pattern: D
Now:
```tex
Gemisch mit \val{s82-mb-N2} Stickstoff senkt
```
Proposed:
```tex
Gemisch mit dem Stoffmengenanteil \val{s82-mb-N2} an Stickstoff senkt
```
Reason: "mit 0,… Stickstoff" reads as an amount without unit; the English ellipsis does not carry over.

**F48** · Where: ch08_02.tex:221–222 · Severity: should-fix · Pattern: E
Now:
```tex
$\Delta_\mathrm{r}G^\circ/T$ gleich $-R\ln K$, und seine Temperaturabhängigkeit beschreibt die
Gibbs-Helmholtz-Gleichung für eine Reaktion, Gl.~\ref{eq-ch05-gtp-ghr}.
```
Proposed:
```tex
$\Delta_\mathrm{r}G^\circ/T$ gleich $-R\ln K$, und die Gibbs-Helmholtz-Gleichung für eine Reaktion
(Gl.~\ref{eq-ch05-gtp-ghr}) beschreibt seine Temperaturabhängigkeit.
```
Reason: object-first order with two feminine nouns; the reader takes "Temperaturabhängigkeit" as subject.

**F49** · Where: ch08_02.tex:223 · Severity: suggestion · Pattern: E
Now:
```tex
Gleichung $-R\ln K$ für $\Delta_\mathrm{r}G^\circ/T$ ein, mit der Konstante $-R$ vor der Ableitung,
```
Proposed:
```tex
Gleichung $-R\ln K$ für $\Delta_\mathrm{r}G^\circ/T$ ein, wobei die Konstante $-R$ vor der Ableitung steht,
```
Reason: a "mit"-phrase trailing after the separable verb.

**F50** · Where: ch08_02.tex:234–235 · Severity: should-fix · Pattern: B
Now:
```tex
Nach van ’t Hoff ist auch das Gesetz des osmotischen Drucks in Abschnitt~\ref{sec-ch07-colligative}
benannt, eine andere Gleichung.
```
Proposed:
```tex
Das Gesetz des osmotischen Drucks in Abschnitt~\ref{sec-ch07-colligative} ist eine andere Gleichung,
die ebenfalls nach van ’t Hoff benannt ist.
```
Reason: "eine andere Gleichung" trails after the verb and reads like an afterthought.

**F51** · Where: ch08_02.tex:237–239 · Severity: should-fix · Pattern: E
Now:
```tex
hat die Einheit $\mathrm{K^{-1}}$,
und rechts ergibt $\mathrm{J\,mol^{-1}}$, geteilt durch das Produkt aus $\mathrm{J\,K^{-1}\,mol^{-1}}$ und
$\mathrm{K^2}$, ebenfalls $\mathrm{K^{-1}}$.
```
Proposed:
```tex
hat die Einheit $\mathrm{K^{-1}}$.
Rechts steht $\mathrm{J\,mol^{-1}}$ geteilt durch das Produkt aus $\mathrm{J\,K^{-1}\,mol^{-1}}$ und
$\mathrm{K^2}$, was ebenfalls $\mathrm{K^{-1}}$ ergibt.
```
Reason: subject and object of "ergibt" are both units; the reader cannot tell which is which.

**F52** · Where: ch08_02.tex:242 · Severity: suggestion · Pattern: B
Now:
```tex
Reaktion, $\Delta_\mathrm{r}H^\circ>0$, hat eine Konstante
```
Proposed:
```tex
Reaktion ($\Delta_\mathrm{r}H^\circ>0$) hat eine Konstante
```
Reason: formula apposition between subject and verb; parentheses (§3c).

**F53** · Where: ch08_02.tex:244–245 · Severity: suggestion · Pattern: F
Now:
```tex
anders als die Druckwirkung
wirkt es aber über $K$
```
Proposed:
```tex
anders als der Druck
wirkt es aber über $K$
```
Reason: "Druckwirkung wirkt".

**F54** · Where: ch08_02.tex:273–274 · Severity: suggestion · Pattern: B
Now:
```tex
hat also die Steigung $-\Delta_\mathrm{r}H^\circ/R$, in
Kelvin, und es ist
```
Proposed:
```tex
hat also die Steigung $-\Delta_\mathrm{r}H^\circ/R$ (in
Kelvin), und es ist
```
Reason: ", in Kelvin," reads as a new item.

**F55** · Where: ch08_02.tex:299 · Severity: suggestion · Pattern: B
Now:
```tex
Höhe, den Wert $\Delta_\mathrm{r}S^\circ/R$, den die Gerade
```
Proposed:
```tex
Höhe: den Wert $\Delta_\mathrm{r}S^\circ/R$, den die Gerade
```
Reason: double accusative apposition; the colon announces it.

**F56** · Where: ch08_02.tex:365–368 · Severity: should-fix · Pattern: B
Now:
```tex
an der Geraden von Gl.~\ref{eq-ch08-shf-vthint}, deren positive Steigung
$-\Delta_\mathrm{r}H^\circ/R=\val{s82-a-slope}\times10^{\val{s82-a-slope-exp}}\ \mathrm{K}$ beträgt,
für die Reaktionsenthalpie bei \SI{\val{s82-T0}}{\kelvin} von
\SI{\val{s82-a-HJ}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
an der Geraden von Gl.~\ref{eq-ch08-shf-vthint}. Mit der Reaktionsenthalpie von
\SI{\val{s82-a-HJ}}{\kilo\joule\per\mole} bei \SI{\val{s82-T0}}{\kelvin} hat die Gerade die positive Steigung
$-\Delta_\mathrm{r}H^\circ/R=\val{s82-a-slope}\times10^{\val{s82-a-slope-exp}}\ \mathrm{K}$.
```
Reason: the condition "für die Reaktionsenthalpie … von …" trails after the verb of the relative clause.

**F57** · Where: ch08_02.tex:374–375 · Severity: suggestion · Pattern: B
Now:
```tex
tabellierte $\Delta_\mathrm{r}G^\circ$ gleich $+\SI{\val{s82-a-GR}}{\kilo\joule\per\mole}$, der
Wert, an dem Beispiel~\ref{ex-ch05-gtp-ammonia} seine Abschätzung geprüft hat. Er entspricht
```
Proposed:
```tex
tabellierte $\Delta_\mathrm{r}G^\circ$ gleich $+\SI{\val{s82-a-GR}}{\kilo\joule\per\mole}$. An
diesem Wert hat Beispiel~\ref{ex-ch05-gtp-ammonia} seine Abschätzung geprüft; er entspricht
```
Reason: a trailing apposition with its own relative clause after a value.

**F58** · Where: ch08_02.tex:397–398 · Severity: suggestion · Pattern: D
Now:
```tex
Die Krümmung
ist die Temperaturabhängigkeit der Reaktionsenthalpie:
```
Proposed:
```tex
Die Krümmung
rührt von der Temperaturabhängigkeit der Reaktionsenthalpie her:
```
Reason: English "is" for a cause; German says where the bend comes from.

### ch08_03.tex

**F59** · Where: ch08_03.tex:6 · Severity: suggestion · Pattern: B
Now:
```tex
aus $\Delta_\mathrm{r}G^\circ=-RT\ln K$, mit Aktivitäten geschrieben; eine Zelle lebt
```
Proposed:
```tex
aus der mit Aktivitäten geschriebenen Beziehung $\Delta_\mathrm{r}G^\circ=-RT\ln K$; eine Zelle lebt
```
Reason: trailing participle after a formula.

**F60** · Where: ch08_03.tex:16–18 · Severity: suggestion · Pattern: F
Now:
```tex
In den Aktivitäten, aus denen sich $K$ zusammensetzt, geht ein
gelöster Stoff B als $a_\mathrm{B}=\gamma_\mathrm{B}b_\mathrm{B}/b^\circ$ ein, während das
Lösungsmittel einer verdünnten Lösung und ein reiner Feststoff jeweils mit der Aktivität 1 eingehen.
```
Proposed:
```tex
In den Aktivitäten, aus denen sich $K$ zusammensetzt, erscheint ein
gelöster Stoff B als $a_\mathrm{B}=\gamma_\mathrm{B}b_\mathrm{B}/b^\circ$, während das
Lösungsmittel einer verdünnten Lösung und ein reiner Feststoff jeweils die Aktivität 1 haben.
```
Reason: "In den Aktivitäten … geht … ein … eingehen": the same verb twice, the first split around a formula.

**F61** · Where: ch08_03.tex:24 · Severity: suggestion · Pattern: B
Now:
```tex
Eine Säure HA gibt in Wasser ein Proton an das Lösungsmittel ab,
```
Proposed:
```tex
Eine Säure HA gibt in Wasser ein Proton an das Lösungsmittel ab:
```
Reason: the reaction equation trails after the separable verb.

**F62** · Where: ch08_03.tex:32–33 · Severity: should-fix · Pattern: B
Now:
```tex
in der die Aktivität des Wassers, in verdünnter Lösung gleich 1 (Abschnitt~\ref{sec-ch08-constant}),
nicht vorkommt.
```
Proposed:
```tex
in der die Aktivität des Wassers nicht vorkommt; in verdünnter Lösung ist sie gleich 1
(Abschnitt~\ref{sec-ch08-constant}).
```
Reason: an apposition with a reference inside the relative clause delays its verb.

**F63** · Where: ch08_03.tex:63–64 · Severity: suggestion · Pattern: A
Now:
```tex
sodass $K_\mathrm{a}=10^{-\val{s83-ac-pKa}}=\val{s83-ac-Ka-m}\times10^{-\val{s83-ac-Ka-e}}$ ist,
und ihre Dissoziation hat demnach
```
Proposed:
```tex
sodass $K_\mathrm{a}=10^{-\val{s83-ac-pKa}}=\val{s83-ac-Ka-m}\times10^{-\val{s83-ac-Ka-e}}$ ist.
Ihre Dissoziation hat demnach
```
Reason: a third clause after "sodass … ist" joined by ", und".

**F64** · Where: ch08_03.tex:67–68 · Severity: should-fix · Pattern: B
Now:
```tex
Bildungswerten das $\Delta_\mathrm{r}G^\circ$ und damit den p$K_\mathrm{a}$-Wert jeder Säure, deren
Teilchen sie aufführen, über
```
Proposed:
```tex
Bildungswerten für jede Säure, deren Teilchen sie aufführen, das $\Delta_\mathrm{r}G^\circ$ und damit
den p$K_\mathrm{a}$-Wert, und zwar über
```
Reason: "über …" follows the relative clause and seems to belong to "aufführen".

**F65** · Where: ch08_03.tex:73–74 · Severity: suggestion · Pattern: A
Now:
```tex
also fügt jede Messung positive und negative Ionen zusammen
hinzu, und messbar sind nur Summen
```
Proposed:
```tex
also fügt jede Messung positive und negative Ionen zusammen
hinzu. Messbar sind nur Summen
```
Reason: "also …, und" chain.

**F66** · Where: ch08_03.tex:79–80 · Severity: should-fix · Pattern: C
Now:
```tex
die Konvention heraus, sodass das $\Delta_\mathrm{r}G^\circ$, das sich ergibt, das messbare ist. Sie
ist ein Grund dafür,
```
Proposed:
```tex
die Konvention heraus, sodass sich das messbare $\Delta_\mathrm{r}G^\circ$ ergibt. Die Konvention
ist ein Grund dafür,
```
Reason: "das …, das …, das" in one clause; the next "Sie" can point to the equation or the convention.

**F67** · Where: ch08_03.tex:84–89 · Severity: suggestion · Pattern: B
Now:
```tex
Die
Bildungsenthalpien, $-\SI{\val{s83-ph-H2PO4-H}}{\kilo\joule\per\mole}$ für
$\mathrm{H_2PO_4^-}$ und $-\SI{\val{s83-ph-HPO4-H}}{\kilo\joule\per\mole}$ für
$\mathrm{HPO_4^{2-}}$, ergeben $\Delta_\mathrm{r}H^\circ=\SI{\val{s83-ph-dH}}{\kilo\joule\per\mole}$,
und die Entropien, $\val{s83-ph-H2PO4-S}$ und $-\val{s83-ph-HPO4-S}\ \mathrm{J\,K^{-1}\,mol^{-1}}$,
ergeben $\Delta_\mathrm{r}S^\circ=\val{s83-ph-dS}\ \mathrm{J\,K^{-1}\,mol^{-1}}$.
```
Proposed:
```tex
Aus den
Bildungsenthalpien von $-\SI{\val{s83-ph-H2PO4-H}}{\kilo\joule\per\mole}$ für
$\mathrm{H_2PO_4^-}$ und $-\SI{\val{s83-ph-HPO4-H}}{\kilo\joule\per\mole}$ für
$\mathrm{HPO_4^{2-}}$ folgt $\Delta_\mathrm{r}H^\circ=\SI{\val{s83-ph-dH}}{\kilo\joule\per\mole}$,
aus den Entropien von $\val{s83-ph-H2PO4-S}$ und $-\val{s83-ph-HPO4-S}\ \mathrm{J\,K^{-1}\,mol^{-1}}$
folgt $\Delta_\mathrm{r}S^\circ=\val{s83-ph-dS}\ \mathrm{J\,K^{-1}\,mol^{-1}}$.
```
Reason: two long value appositions between subject and verb.

**F68** · Where: ch08_03.tex:95–97 · Severity: should-fix · Pattern: C
Now:
```tex
\SI{\val{s83-RTln10}}{\kilo\joule\per\mole}, also macht die Unsicherheit von
\SI{\val{s83-ph-unc}}{\kilo\joule\per\mole}, die die Tabellen für jede dieser Bildungsenthalpien
angeben, bereits \val{s83-ph-unc-pk} Einheiten aus, und einige Kilojoule pro Mol entscheiden darüber,
```
Proposed:
```tex
\SI{\val{s83-RTln10}}{\kilo\joule\per\mole}. Die Unsicherheit von
\SI{\val{s83-ph-unc}}{\kilo\joule\per\mole}, mit der die Tabellen jede dieser Bildungsenthalpien
angeben, macht also bereits \val{s83-ph-unc-pk} Einheiten aus; einige Kilojoule pro Mol entscheiden darüber,
```
Reason: "die die", a split "macht … aus" around a relative clause, then ", und".

**F69** · Where: ch08_03.tex:105 · Severity: suggestion · Pattern: B
Now:
```tex
negativ, $-\SI{\val{s83-ac-dH}}{\kilo\joule\per\mole}$, sodass
```
Proposed:
```tex
negativ ($-\SI{\val{s83-ac-dH}}{\kilo\joule\per\mole}$), sodass
```
Reason: value apposition after the adjective (§3c).

**F70** · Where: ch08_03.tex:122–123 · Severity: suggestion · Pattern: F
Now:
```tex
\end{equation}
nach der Definition der IUPAC.
```
Proposed:
```tex
\end{equation}
so legt es die IUPAC fest.
```
Reason: "definiert, [Gl.], nach der Definition": the same stem twice, the second trailing the display.

**F71** · Where: ch08_03.tex:130 · Severity: suggestion · Pattern: D
Now:
```tex
Ein Aktivitätskoeffizient von 1 versagt allerdings,
```
Proposed:
```tex
Die Annahme eines Aktivitätskoeffizienten von 1 versagt allerdings,
```
Reason: a coefficient does not fail; the assumption does (English metonymy).

**F72** · Where: ch08_03.tex:146–149 · Severity: should-fix · Pattern: B
Now:
```tex
Wasser selbst dissoziiert, $\mathrm{H_2O(l)}$ ${}\rightleftharpoons\mathrm{H^+(aq)}+\mathrm{OH^-(aq)}$,
und die Gleichgewichtskonstante dieser Reaktion ist das \term{Ionenprodukt des Wassers}, auch
Autoprotolysekonstante genannt, $K_\mathrm{w}=a_\mathrm{H^+}a_\mathrm{OH^-}$ (in der Schule meist
$K_\mathrm{W}$), wobei die Aktivität des Wassers wieder gleich 1 gesetzt ist.
```
Proposed:
```tex
Wasser selbst dissoziiert ($\mathrm{H_2O(l)}$ ${}\rightleftharpoons\mathrm{H^+(aq)}+\mathrm{OH^-(aq)}$).
Die Gleichgewichtskonstante dieser Reaktion ist das \term{Ionenprodukt des Wassers}
$K_\mathrm{w}=a_\mathrm{H^+}a_\mathrm{OH^-}$, auch Autoprotolysekonstante genannt (in der Schule meist
$K_\mathrm{W}$); die Aktivität des Wassers ist dabei wieder gleich 1 gesetzt.
```
Reason: four appositions and a "wobei" clause in one sentence; the formula is far from its term.

**F73** · Where: ch08_03.tex:156 · Severity: suggestion · Pattern: B
Now:
```tex
Gleichgewichtskonstante $K_\mathrm{b}$, die Basenkonstante (in der Schule meist $K_\mathrm{B}$).
```
Proposed:
```tex
Basenkonstante $K_\mathrm{b}$ als Gleichgewichtskonstante (in der Schule meist $K_\mathrm{B}$).
```
Reason: the name of the constant trails as an apposition after its symbol.

**F74** · Where: ch08_03.tex:182–183 · Severity: suggestion · Pattern: B
Now:
```tex
$K_\mathrm{a}=x^2/(c_\mathrm{HA}-x)$, alle Konzentrationen in Einheiten von
$c^\circ$.
```
Proposed:
```tex
$K_\mathrm{a}=x^2/(c_\mathrm{HA}-x)$ (alle Konzentrationen in Einheiten von
$c^\circ$).
```
Reason: an absolute phrase after the result, English style.

**F75** · Where: ch08_03.tex:192–193 · Severity: should-fix · Pattern: B
Now:
```tex
${}=\val{s83-wa-x-m}\times10^{-\val{s83-wa-x-e}}\ \mathrm{mol\,L^{-1}}$, nur \val{s83-wa-ratio}\,\%
von $c_\mathrm{HA}$, das Weglassen war also gerechtfertigt.
```
Proposed:
```tex
${}=\val{s83-wa-x-m}\times10^{-\val{s83-wa-x-e}}\ \mathrm{mol\,L^{-1}}$. Das sind nur \val{s83-wa-ratio}\,\%
von $c_\mathrm{HA}$; das Weglassen war also gerechtfertigt.
```
Reason: after "von c_HA," the "das" first reads as a relative pronoun.

**F76** · Where: ch08_03.tex:203 · Severity: suggestion · Pattern: A
Now:
```tex
Konzentration $x$ haben, und dort ergibt das Grenzgesetz
```
Proposed:
```tex
Konzentration $x$ haben. Bei dieser Ionenstärke ergibt das Grenzgesetz
```
Reason: ", und dort" has no place to point to; English "there" means "at that ionic strength".

**F77** · Where: ch08_03.tex:229–230 · Severity: suggestion · Pattern: C
Now:
```tex
Eine starke Säure, in einer Konzentration von
\SI{\val{s83-bf-add}}{\mole\per\litre} zugegeben, wandelt ebenso viel Acetat in Essigsäure um;
```
Proposed:
```tex
Geben wir eine starke Säure in einer Konzentration von
\SI{\val{s83-bf-add}}{\mole\per\litre} zu, so wandelt sie ebenso viel Acetat in Essigsäure um;
```
Reason: participle insertion between subject and verb.

**F78** · Where: ch08_03.tex:258–259 · Severity: suggestion · Pattern: E
Now:
```tex
Die Konstante $\mathrm{p}K'$ ist eine
scheinbare, auf der Konzentrationsskala bei der Ionenstärke des Plasmas, sodass die
```
Proposed:
```tex
Die Konstante $\mathrm{p}K'$ ist
scheinbar: Sie gilt auf der Konzentrationsskala bei der Ionenstärke des Plasmas, sodass die
```
Reason: "eine scheinbare, auf der …" is an elliptic English construction without a verb.

**F79** · Where: ch08_03.tex:274 · Severity: suggestion · Pattern: A
Now:
```tex
Abbildung~\ref{fig-ch08-eqs-fractions}, und der Puffer wirkt trotzdem,
```
Proposed:
```tex
Abbildung~\ref{fig-ch08-eqs-fractions}. Der Puffer wirkt trotzdem,
```
Reason: the surprise ("trotzdem") deserves its own sentence.

**F80** · Where: ch08_03.tex:312–314 · Severity: suggestion · Pattern: A
Now:
```tex
Gleichgewicht nicht teilnehmen, erhöhen dennoch die Ionenstärke, was $\gamma_\pm$ senkt, und die
Molalitäten von $\mathrm{Ag^+}$ und $\mathrm{Cl^-}$ müssen steigen, damit das Produkt in
Gl.~\ref{eq-ch08-eqs-ksp} fest bleibt.
```
Proposed:
```tex
Gleichgewicht nicht teilnehmen, erhöhen dennoch die Ionenstärke, was $\gamma_\pm$ senkt. Damit das
Produkt in Gl.~\ref{eq-ch08-eqs-ksp} fest bleibt, müssen die Molalitäten von $\mathrm{Ag^+}$ und
$\mathrm{Cl^-}$ steigen.
```
Reason: ", was …, und … müssen …, damit" chain; German puts the purpose first.

**F81** · Where: ch08_03.tex:320 · Severity: suggestion · Pattern: A
Now:
```tex
Gl.~\ref{eq-ch08-eqs-ksp} ein, und damit dieses Produkt gleich $K_\mathrm{sp}$ bleibt, fällt die
```
Proposed:
```tex
Gl.~\ref{eq-ch08-eqs-ksp} ein. Damit dieses Produkt gleich $K_\mathrm{sp}$ bleibt, fällt die
```
Reason: a 45-word sentence; the consequence starts a new one.

**F82** · Where: ch08_03.tex:404–405 · Severity: suggestion · Pattern: F
Now:
```tex
Die Beziehung zwischen den beiden Standardwerten erhalten wir aus
$\Delta_\mathrm{r}G=\Delta_\mathrm{r}G^\circ+RT\ln Q$ aus Abschnitt~\ref{sec-ch08-constant}.
```
Proposed:
```tex
Die Beziehung zwischen den beiden Standardwerten folgt aus
$\Delta_\mathrm{r}G=\Delta_\mathrm{r}G^\circ+RT\ln Q$ (Abschnitt~\ref{sec-ch08-constant}).
```
Reason: "aus … aus" in one clause.

**F83** · Where: ch08_03.tex:414 · Severity: suggestion · Pattern: B
Now:
```tex
die ersten beiden Terme sind zusammen eine Konstante, der transformierte Standardwert.
```
Proposed:
```tex
die ersten beiden Terme sind zusammen eine Konstante: der transformierte Standardwert.
```
Reason: trailing apposition.

**F84** · Where: ch08_03.tex:434–436 · Severity: should-fix · Pattern: B
Now:
```tex
IUBMB-IUPAC-Tabellen geben für jeden Reaktionsteilnehmer eine
transformierte freie Bildungsenthalpie $\Delta_\mathrm{f}G'^\circ$ an, einen einzigen Wert, der alle
seine Spezies berücksichtigt. Sie gelten bei
```
Proposed:
```tex
IUBMB-IUPAC-Tabellen geben für jeden Reaktionsteilnehmer einen einzigen Wert an, der alle
seine Spezies berücksichtigt: die transformierte freie Bildungsenthalpie $\Delta_\mathrm{f}G'^\circ$. Die Tabellen gelten bei
```
Reason: the apposition trails after the separable verb; "Sie gelten" then first points to the species.

**F85** · Where: ch08_03.tex:444–447 · Severity: should-fix · Pattern: E
Now:
```tex
$\mathrm{ATP}+\mathrm{H_2O}$ ${}\rightarrow\mathrm{ADP}+\mathrm{P_i}$, wobei $\mathrm{P_i}$
anorganisches Phosphat ist (bei pH \val{s83-prime-ph} überwiegend das Paar $\mathrm{H_2PO_4^-}$ und
$\mathrm{HPO_4^{2-}}$ aus der p$K_\mathrm{a}$-Rechnung oben), ergibt sich, wenn wir die Bildungswerte
von ADP und $\mathrm{P_i}$ addieren und die von ATP und Wasser abziehen, alles in
```
Proposed:
```tex
$\mathrm{ATP}+\mathrm{H_2O}$ ${}\rightarrow\mathrm{ADP}+\mathrm{P_i}$, addieren wir die Bildungswerte
von ADP und $\mathrm{P_i}$ und ziehen die von ATP und Wasser ab. Dabei ist $\mathrm{P_i}$
anorganisches Phosphat (bei pH \val{s83-prime-ph} überwiegend das Paar $\mathrm{H_2PO_4^-}$ und
$\mathrm{HPO_4^{2-}}$ aus der p$K_\mathrm{a}$-Rechnung oben). Es ergibt sich, alles in
```
Reason: the verb "ergibt sich" comes after 40 words of insertion (§3).

**F86** · Where: ch08_03.tex:466–467 · Severity: suggestion · Pattern: F
Now:
```tex
denn die Addition zweier Reaktionsgleichungen addiert ihre freien
Enthalpien und multipliziert ihre Gleichgewichtskonstanten
```
Proposed:
```tex
denn addieren wir zwei Reaktionsgleichungen, so addieren sich ihre freien
Enthalpien, und ihre Gleichgewichtskonstanten multiplizieren sich
```
Reason: "die Addition … addiert": nominal style and the same stem twice.

**F87** · Where: ch08_03.tex:471–474 · Severity: should-fix · Pattern: E
Now:
```tex
$\mathrm{Glc}+\mathrm{P_i}$ ${}\rightarrow\mathrm{Glc6P}+\mathrm{H_2O}$, wobei Glc6P für
Glucose-6-phosphat steht, einen positiven Standardwert,
$\Delta_\mathrm{r}G'^\circ=+\SI{\val{s83-glc-dG}}{\kilo\joule\per\mole}$, und eine scheinbare
Gleichgewichtskonstante von $\val{s83-glc-K-m}\times10^{-\val{s83-glc-K-e}}$.
```
Proposed:
```tex
$\mathrm{Glc}+\mathrm{P_i}$ ${}\rightarrow\mathrm{Glc6P}+\mathrm{H_2O}$, den positiven Standardwert
$\Delta_\mathrm{r}G'^\circ=+\SI{\val{s83-glc-dG}}{\kilo\joule\per\mole}$ und eine scheinbare
Gleichgewichtskonstante von $\val{s83-glc-K-m}\times10^{-\val{s83-glc-K-e}}$; Glc6P steht dabei für
Glucose-6-phosphat.
```
Reason: between "hat" and its object stand an equation and a "wobei" clause; the value is a further apposition.

**F88** · Where: ch08_03.tex:475–477 · Severity: should-fix · Pattern: B
Now:
```tex
Zelle überträgt das Enzym Hexokinase die Phosphatgruppe direkt vom ATP auf die Glucose,
$\mathrm{ATP}+\mathrm{Glc}$ ${}\rightarrow\mathrm{ADP}+\mathrm{Glc6P}$, die Summe der beiden
Reaktionen, in der Phosphat und Wasser herausfallen.
```
Proposed:
```tex
Zelle überträgt das Enzym Hexokinase die Phosphatgruppe direkt vom ATP auf die Glucose
($\mathrm{ATP}+\mathrm{Glc}$ ${}\rightarrow\mathrm{ADP}+\mathrm{Glc6P}$). Das ist die Summe der beiden
Reaktionen, in der Phosphat und Wasser herausfallen.
```
Reason: "die Summe" trails after an equation and first reads as a relative pronoun for "Glucose".

**F89** · Where: ch08_03.tex:481 · Severity: suggestion · Pattern: D
Now:
```tex
speichert in der Zelle Nicht-Volumenarbeit im Sinne von Abschnitt~\ref{sec-ch05-gibbs}, und die
```
Proposed:
```tex
speichert in der Zelle die Nicht-Volumenarbeit aus Abschnitt~\ref{sec-ch05-gibbs}, und die
```
Reason: "im Sinne von" (role file, calques).

**F90** · Where: ch08_03.tex:489–490 · Severity: suggestion · Pattern: D
Now:
```tex
, mit
dem Wasser bei der Aktivität 1; im
```
Proposed:
```tex
, wobei
Wasser die Aktivität 1 hat; im
```
Reason: "mit dem Wasser bei der Aktivität 1" renders "with the water at activity 1" word for word.

**F91** · Where: ch08_03.tex:504–505 · Severity: suggestion · Pattern: C
Now:
```tex
eine Zusammensetzung, die
keine Zelle aufweist.
```
Proposed:
```tex
eine Zusammensetzung, wie
sie in keiner Zelle vorliegt.
```
Reason: "die keine Zelle aufweist": both feminine, subject and object can swap.

**F92** · Where: ch08_03.tex:508 · Severity: suggestion · Pattern: D
Now:
```tex
$\val{s83-mc-Q-m}\times10^{-\val{s83-mc-Q-e}}$, mit dem Wasser bei der Aktivität 1, und sein
```
Proposed:
```tex
$\val{s83-mc-Q-m}\times10^{-\val{s83-mc-Q-e}}$ (Wasser mit der Aktivität 1), und sein
```
Reason: the same calque as F90, here inserted between two clauses.

**F93** · Where: ch08_03.tex:529–530 · Severity: suggestion · Pattern: A
Now:
```tex
weit auf der Seite des ATP, und
dieser Abstand vom Gleichgewicht, nicht der Standardwert, legt
```
Proposed:
```tex
weit auf der Seite des ATP.
Dieser Abstand vom Gleichgewicht, nicht der Standardwert, legt
```
Reason: the closing point of the box is lost at the end of a 45-word chain.

### ch08_04.tex

**F94** · Where: ch08_04.tex:12 · Severity: suggestion · Pattern: G
Now:
```tex
bei einer Behandlung als reales Gasgemisch ist der Anteil etwas größer.
```
Proposed:
```tex
behandelt man sie als reales Gasgemisch, ist der Anteil etwas größer.
```
Reason: nominal style ("bei einer Behandlung als").

**F95** · Where: ch08_04.tex:14–15 · Severity: should-fix · Pattern: C
Now:
```tex
brauchen wir eine Buchführung, die die
Stoffmenge jedes Stoffes durch eine einzige Unbekannte ausdrückt, die Reaktionslaufzahl aus
```
Proposed:
```tex
brauchen wir eine Buchführung, in der sich die
Stoffmenge jedes Stoffes durch eine einzige Unbekannte ausdrücken lässt: die Reaktionslaufzahl aus
```
Reason: "die die Stoffmenge": subject and object can swap; ", die Reaktionslaufzahl" reads as another relative clause.

**F96** · Where: ch08_04.tex:17 · Severity: suggestion · Pattern: B
Now:
```tex
dieser Unbekannten, in einfachen Fällen eine quadratische, im Allgemeinen ein Polynom höheren Grades,
```
Proposed:
```tex
dieser Unbekannten. In einfachen Fällen ist die Gleichung quadratisch, im Allgemeinen ein Polynom höheren Grades,
```
Reason: a chain of appositions with an elliptic "eine quadratische".

**F97** · Where: ch08_04.tex:26 · Severity: suggestion · Pattern: B
Now:
```tex
proportional zu ihrem stöchiometrischen Koeffizienten, $\Delta n_\mathrm{B}=\nu_\mathrm{B}\Delta\xi$
```
Proposed:
```tex
proportional zu ihrem stöchiometrischen Koeffizienten: $\Delta n_\mathrm{B}=\nu_\mathrm{B}\Delta\xi$
```
Reason: the formula is the statement; the colon introduces it.

**F98** · Where: ch08_04.tex:75–76 · Severity: should-fix · Pattern: B
Now:
```tex
ist diese Buchführung eine \term{Umsatztabelle},
die allgemeine Form der Tabelle
```
Proposed:
```tex
ist diese Buchführung eine \term{Umsatztabelle}.
Sie ist die allgemeine Form der Tabelle
```
Reason: ", die allgemeine Form" reads as a relative clause right after a defined term.

**F99** · Where: ch08_04.tex:88–89 · Severity: suggestion · Pattern: F
Now:
```tex
Ammoniak enthält anfangs nur Produkte, seine Laufzahl läuft nach Gl.~\ref{eq-ch08-cmp-limits} also
von $-1$ bis 0, und das Ammoniak zersetzt sich, bis der Quotient $K$ erreicht.
```
Proposed:
```tex
Ammoniak enthält anfangs nur Produkte; seine Laufzahl reicht nach Gl.~\ref{eq-ch08-cmp-limits} also
von $-1$ bis 0. Das Ammoniak zersetzt sich, bis der Quotient $K$ erreicht.
```
Reason: "Laufzahl läuft", and three main clauses joined by comma.

**F100** · Where: ch08_04.tex:114 · Severity: suggestion · Pattern: B
Now:
```tex
Die Gleichgewichtskonstante, $K=\val{s84-n-K}$, ist die aus
```
Proposed:
```tex
Die Gleichgewichtskonstante $K=\val{s84-n-K}$ stammt aus
```
Reason: formula in commas between subject and verb; "ist die aus" is English ("is the one from").

**F101** · Where: ch08_04.tex:117–118 · Severity: suggestion · Pattern: B
Now:
```tex
Die Stoffmengen sind $1-x$ für $\mathrm{N_2O_4}$ und $2x$ für $\mathrm{NO_2}$, in Mol,
mit der Summe $1+x$, also ist
```
Proposed:
```tex
Die Stoffmengen in Mol sind $1-x$ für $\mathrm{N_2O_4}$ und $2x$ für $\mathrm{NO_2}$,
mit der Summe $1+x$; also ist
```
Reason: ", in Mol," trails as a separate item.

**F102** · Where: ch08_04.tex:148–149 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s84-T}}{\kelvin} und \SI{\val{s84-p}}{\bar}, einen typischen Druck im industriellen
Bereich.
```
Proposed:
```tex
\SI{\val{s84-T}}{\kelvin} und \SI{\val{s84-p}}{\bar}; dieser Druck ist typisch für den industriellen
Bereich.
```
Reason: after two values the apposition "einen typischen Druck" is hard to attach.

**F103** · Where: ch08_04.tex:194–195 · Severity: suggestion · Pattern: C
Now:
```tex
Bei einer Reaktion,
die die Gasstoffmenge ändert, legt
```
Proposed:
```tex
Bei einer Reaktion,
bei der sich die Gasstoffmenge ändert, legt
```
Reason: "die die Gasstoffmenge": both feminine, subject and object can swap.

**F104** · Where: ch08_04.tex:207–208 · Severity: suggestion · Pattern: A
Now:
```tex
Solange Ammoniak knapp ist, geht sein Stoffmengenanteil quadratisch in den Quotienten ein, und die
Reaktanten ändern sich kaum, also wächst $x_\mathrm{NH_3}$ proportional zu $p$; bei hohem Druck
```
Proposed:
```tex
Solange Ammoniak knapp ist, geht sein Stoffmengenanteil quadratisch in den Quotienten ein, während
sich die Reaktanten kaum ändern; also wächst $x_\mathrm{NH_3}$ proportional zu $p$. Bei hohem Druck
```
Reason: ", und …, also …;" chain of four clauses.

**F105** · Where: ch08_04.tex:228–229 · Severity: suggestion · Pattern: C
Now:
```tex
Abschnitt~\ref{sec-ch01-vdw} hat eine Nullstelle durch Intervallhalbierung bestimmt, indem ein
Intervall, in dem eine Funktion das Vorzeichen wechselt, immer wieder halbiert wurde.
```
Proposed:
```tex
Abschnitt~\ref{sec-ch01-vdw} hat eine Nullstelle durch Intervallhalbierung bestimmt: Ein
Intervall, in dem eine Funktion das Vorzeichen wechselt, wurde immer wieder halbiert.
```
Reason: a relative clause inside an "indem" clause, verb at the very end.

**F106** · Where: ch08_04.tex:249–250 · Severity: suggestion · Pattern: B
Now:
```tex
\val{s84-q-n} Schritten, einem Faktor von \val{s84-q-2n}, ist das Intervall nur noch
$\val{s84-q-w-mant}\times10^{\val{s84-q-w-exp}}$ breit; damit ist die Nullstelle, $x=\val{s84-q-x}$,
```
Proposed:
```tex
\val{s84-q-n} Schritten (einem Faktor von \val{s84-q-2n}) ist das Intervall nur noch
$\val{s84-q-w-mant}\times10^{\val{s84-q-w-exp}}$ breit; damit ist die Nullstelle $x=\val{s84-q-x}$
```
Reason: two appositions in commas; the formula belongs directly to its noun (§3c).

**F107** · Where: ch08_04.tex:255–256 · Severity: should-fix · Pattern: E
Now:
```tex
$Q=\val{s84-q-back-mant}\times10^{\val{s84-q-back-exp}}$, auf die beiden Stellen, die $K$ trägt,
gleich $K$.
```
Proposed:
```tex
$Q=\val{s84-q-back-mant}\times10^{\val{s84-q-back-exp}}$. Auf die beiden Stellen genau, die $K$ trägt,
ist das gleich $K$.
```
Reason: the qualifier before "gleich K" has no verb; the reader looks for one.

**F108** · Where: ch08_04.tex:293 · Severity: should-fix · Pattern: B
Now:
```tex
Zwei Reaktionen laufen zugleich ab, die
```
Proposed:
```tex
Zwei Reaktionen laufen zugleich ab: die
```
Reason: ", die Reformierung" first reads as a relative clause; the list needs a colon.

**F109** · Where: ch08_04.tex:301–302 · Severity: suggestion · Pattern: B
Now:
```tex
Jede braucht ihre eigene Laufzahl, $\xi_1$ und $\xi_2$, und die
Stoffmenge jedes Stoffes sammelt die Beiträge beider,
```
Proposed:
```tex
Jede braucht ihre eigene Laufzahl ($\xi_1$ und $\xi_2$), und die
Stoffmenge jedes Stoffes sammelt die Beiträge beider:
```
Reason: formula appositions in commas; the second formula is the statement.

**F110** · Where: ch08_04.tex:372 · Severity: should-fix · Pattern: B
Now:
```tex
wir \val{s84-r-Q1} und \val{s84-r-Q2}, die beiden Konstanten auf so viele Stellen genau, wie sie
```
Proposed:
```tex
wir \val{s84-r-Q1} und \val{s84-r-Q2}; das sind die beiden Konstanten, auf so viele Stellen genau, wie sie
```
Reason: ", die beiden Konstanten" first reads as a relative clause after two numbers.

**F111** · Where: ch08_04.tex:381–383 · Severity: should-fix · Pattern: A
Now:
```tex
Shift-Reaktion entfernt Kohlenstoffmonoxid, was den Reformierungsquotienten senkt, sie fügt aber
auch Wasserstoff hinzu, der in dritter Potenz in diesen Quotienten eingeht, und verbraucht
Wasserdampf, der im Nenner dieses Quotienten steht; bei \SI{\val{s84-r-p}}{\bar}, wo fast das ganze
```
Proposed:
```tex
Shift-Reaktion entfernt Kohlenstoffmonoxid, was den Reformierungsquotienten senkt. Sie fügt aber
auch Wasserstoff hinzu, der in dritter Potenz in diesen Quotienten eingeht, und verbraucht
Wasserdampf, der im Nenner dieses Quotienten steht. Bei \SI{\val{s84-r-p}}{\bar}, wo fast das ganze
```
Reason: a 55-word sentence with four relative or "was" clauses.

**F112** · Where: ch08_04.tex:385–386 · Severity: should-fix · Pattern: B
Now:
```tex
treibt die Shift-Reaktion die Reformierung dagegen voran, von
\val{s84-r-alone-left10}\,\% übrigem Methan bei alleiniger Reformierung auf
```
Proposed:
```tex
treibt die Shift-Reaktion die Reformierung dagegen voran: Das übrige Methan sinkt von
\val{s84-r-alone-left10}\,\% bei alleiniger Reformierung auf
```
Reason: "von … auf …" trails after the separable verb and has no verb of its own.

**F113** · Where: ch08_04.tex:393 · Severity: suggestion · Pattern: E
Now:
```tex
Shift-Gleichgewicht verschiebt sich trotzdem mit dem Druck, mittelbar, weil
```
Proposed:
```tex
Shift-Gleichgewicht verschiebt sich trotzdem mittelbar mit dem Druck, weil
```
Reason: ", mittelbar," is an English afterthought.

**F114** · Where: ch08_04.tex:418–419 · Severity: suggestion · Pattern: B
Now:
```tex
weil seine kritische Temperatur,
\SI{\val{s84-nh3-Tc}}{\kelvin} (Abschnitt~\ref{sec-ch01-vdw}), weit über Raumtemperatur liegt.
```
Proposed:
```tex
weil seine kritische Temperatur von
\SI{\val{s84-nh3-Tc}}{\kelvin} (Abschnitt~\ref{sec-ch01-vdw}) weit über Raumtemperatur liegt.
```
Reason: value apposition in commas inside a subordinate clause.

**F115** · Where: ch08_04.tex:422–423 · Severity: suggestion · Pattern: E
Now:
```tex
Entnahme des Produkts hält den Reaktionsquotienten jedes Mal, wenn das Gas in den Reaktor eintritt,
unter $K$, sodass
```
Proposed:
```tex
Entnahme des Produkts hält den Reaktionsquotienten bei jedem Eintritt des Gases in den Reaktor
unter $K$, sodass
```
Reason: the "wenn"-clause splits "hält … unter K".

**F116** · Where: ch08_04.tex:429–430 · Severity: suggestion · Pattern: B
Now:
```tex
Das Verfahren läuft in einem Maßstab, den nur wenige andere erreichen, mit einer Weltproduktion von
\val{s84-prod} Millionen Tonnen Ammoniak im Jahr \val{s84-prod-year}.
```
Proposed:
```tex
Das Verfahren läuft in einem Maßstab, den nur wenige andere erreichen: Die Weltproduktion lag im Jahr
\val{s84-prod-year} bei \val{s84-prod} Millionen Tonnen Ammoniak.
```
Reason: a "mit"-phrase trailing after the relative clause.

**F117** · Where: ch08_04.tex:477–478 · Severity: should-fix · Pattern: A
Now:
```tex
Hauptfehler liegt in den Van-der-Waals-Werten von $B$ selbst, die für jedes Gas grob sind, und das
polare Ammoniak gehört zu den Molekülen,
```
Proposed:
```tex
Hauptfehler liegt in den Van-der-Waals-Werten von $B$ selbst, die für jedes Gas grob sind. Das
polare Ammoniak gehört zudem zu den Molekülen,
```
Reason: a 55-word sentence of four clauses; the second subject starts a new statement.

### ch08_01_practice.tex

**F118** · Where: ch08_01_practice.tex:4–6 · Severity: should-fix · Pattern: E
Now:
```tex
(Konzept) Wie positiv ihr $\Delta_\mathrm{r}G^\circ$ auch sein
mag, eine Reaktion zwischen zwei idealen Gasen, $\mathrm{A(g)}\rightleftharpoons\mathrm{B(g)}$,
bildet bis zum Gleichgewicht immer etwas B.
```
Proposed:
```tex
(Konzept) Eine Reaktion zwischen zwei idealen Gasen, $\mathrm{A(g)}\rightleftharpoons\mathrm{B(g)}$,
bildet bis zum Gleichgewicht immer etwas B, wie positiv ihr $\Delta_\mathrm{r}G^\circ$ auch sein
mag.
```
Reason: "ihr" points forward to a noun not yet named; German puts the concession after its noun.

**F119** · Where: ch08_01_practice.tex:18 · Severity: should-fix · Pattern: C
Now:
```tex
an Stickstoffmonoxid in Luft, die bei Raumtemperatur das Gleichgewicht erreicht hat?}
```
Proposed:
```tex
an Stickstoffmonoxid in Luft im Gleichgewicht bei Raumtemperatur?}
```
Reason: "die" can point to "Menge" or "Luft".

**F120** · Where: ch08_01_practice.tex:54–56 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Bestimmen Sie die Aktivität von Graphit bei
\SI{\val{s81-e5-p}}{\bar} und \SI{\val{s81-T}}{\kelvin}, mit
$\Vm=\SI{\val{s81-gr-V}}{\centi\metre\cubed\per\mole}$, aus Gl.~\ref{eq-ch05-gtp-cond}.
```
Proposed:
```tex
(a) Bestimmen Sie aus Gl.~\ref{eq-ch05-gtp-cond} die Aktivität von Graphit
($\Vm=\SI{\val{s81-gr-V}}{\centi\metre\cubed\per\mole}$) bei
\SI{\val{s81-e5-p}}{\bar} und \SI{\val{s81-T}}{\kelvin}.
```
Reason: two trailing phrases ("mit …", "aus Gl.") after the object.

### ch08_01_solutions.tex

**F121** · Where: ch08_01_solutions.tex:42–43 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s81-e3-G-half}}{\kilo\joule\per\mole}, das $\Delta_\mathrm{f}G^\circ$ von Ammoniak, und
zieht die Wurzel aus $K$, ${\val{s81-e3-half-m}\times10^{\val{s81-e3-half-e}}}$.
```
Proposed:
```tex
\SI{\val{s81-e3-G-half}}{\kilo\joule\per\mole} (das $\Delta_\mathrm{f}G^\circ$ von Ammoniak) und
zieht die Wurzel aus $K$: ${\val{s81-e3-half-m}\times10^{\val{s81-e3-half-e}}}$.
```
Reason: two appositions in commas in one short sentence.

**F122** · Where: ch08_01_solutions.tex:61 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\val{s81-sum-K}$, der Wert aus Beispiel~\ref{ex-ch08-rgk-n2o4}.
```
Proposed:
```tex
${}=\val{s81-sum-K}$; das ist der Wert aus Beispiel~\ref{ex-ch08-rgk-n2o4}.
```
Reason: trailing apposition after a result.

### ch08_02_practice.tex

**F123** · Where: ch08_02_practice.tex:5–6 · Severity: suggestion · Pattern: A
Now:
```tex
Stickstoffdioxid wird bei \SI{\val{s82-T0}}{\kelvin} in einem Gefäß festen Volumens gehalten, und es
wird so viel $\mathrm{N_2O_4}$ eingespritzt,
```
Proposed:
```tex
Stickstoffdioxid wird bei \SI{\val{s82-T0}}{\kelvin} in einem Gefäß festen Volumens gehalten. In das Gefäß
wird so viel $\mathrm{N_2O_4}$ eingespritzt,
```
Reason: two passive main clauses joined by ", und es wird".

**F124** · Where: ch08_02_practice.tex:37–38 · Severity: suggestion · Pattern: C
Now:
```tex
(a) Bestimmen Sie mit einem als konstant angenommenen
$\Delta_\mathrm{r}H^\circ=\SI{\val{s82-e5-H}}{\kilo\joule\per\mole}$ aus der integrierten
```
Proposed:
```tex
(a) Nehmen Sie
$\Delta_\mathrm{r}H^\circ=\SI{\val{s82-e5-H}}{\kilo\joule\per\mole}$ als konstant an, und bestimmen Sie aus der integrierten
```
Reason: a participle phrase with a formula piled up before the noun.

**F125** · Where: ch08_02_practice.tex:47–48 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Zeigen Sie, dass $(\partial\ln Q/\partial n_\mathrm{N_2})$, wenn die beiden
anderen Stoffmengen konstant gehalten werden, genau dann positiv ist,
```
Proposed:
```tex
(a) Halten Sie die beiden anderen Stoffmengen konstant, und zeigen Sie, dass
$(\partial\ln Q/\partial n_\mathrm{N_2})$ genau dann positiv ist,
```
Reason: the condition splits the "dass"-clause between subject and predicate.

### ch08_02_solutions.tex

**F126** · Where: ch08_02_solutions.tex:94–95 · Severity: suggestion · Pattern: G
Now:
```tex
Division durch
$-\Delta_\mathrm{r}H^\circ/R$ und Addition von $1/T_1$ ergeben
```
Proposed:
```tex
teilen wir durch
$-\Delta_\mathrm{r}H^\circ/R$ und addieren $1/T_1$, so ergibt sich
```
Reason: nominal style; the book names operations with verbs (§3a).

**F127** · Where: ch08_02_solutions.tex:110–111 · Severity: should-fix · Pattern: B
Now:
```tex
bis er zu Branntkalk geworden ist, mit einer
Geschwindigkeit, über die die Kinetik entscheidet, nicht diese Rechnung.}
```
Proposed:
```tex
bis er zu Branntkalk geworden ist. Wie
schnell das geschieht, entscheidet die Kinetik, nicht diese Rechnung.}
```
Reason: a trailing "mit einer Geschwindigkeit, über die die …" tail ("die die").

**F128** · Where: ch08_02_solutions.tex:124–125 · Severity: should-fix · Pattern: C
Now:
```tex
die Expansion dagegen über $Q$, das sie im
Augenblick der Expansion halbiert,
```
Proposed:
```tex
die Expansion dagegen über $Q$: Im
Augenblick der Expansion halbiert sich $Q$,
```
Reason: "das sie … halbiert": both pronouns can be subject or object; "Expansion" twice. The proposal repeats
the symbol $Q$.

### ch08_03_practice.tex

**F129** · Where: ch08_03_practice.tex:26–29 · Severity: suggestion · Pattern: E
Now:
```tex
Schätzen Sie ihren pH-Wert bei
\SI{\val{s83-T}}{\kelvin} aus dem $\mathrm{p}K_\mathrm{b}$-Wert von \ref{prc-ch08-eqs-ammonia} ab,
mit Aktivitätskoeffizienten gleich 1 und der Näherung, dass nur wenig Ammoniak reagiert, und prüfen
Sie die Näherung.}
```
Proposed:
```tex
Setzen Sie die Aktivitätskoeffizienten gleich 1, nehmen Sie an, dass nur wenig Ammoniak reagiert,
und schätzen Sie damit den pH-Wert der Lösung bei
\SI{\val{s83-T}}{\kelvin} aus dem $\mathrm{p}K_\mathrm{b}$-Wert von \ref{prc-ch08-eqs-ammonia} ab. Prüfen
Sie die Näherung.}
```
Reason: the conditions trail after the separable verb "ab".

**F130** · Where: ch08_03_practice.tex:30–32 · Severity: should-fix · Pattern: B
Now:
```tex
Wasser dissoziiert mit
$\Delta_\mathrm{r}H^\circ=\SI{\val{s83-e4-dH}}{\kilo\joule\per\mole}$, der Umkehrung der
Neutralisation, die in Abschnitt~\ref{sec-ch03-calorimetry} kalorimetrisch gemessen wurde, und es
```
Proposed:
```tex
Die Dissoziation des Wassers, die Umkehrung der in Abschnitt~\ref{sec-ch03-calorimetry}
kalorimetrisch gemessenen Neutralisation, hat
$\Delta_\mathrm{r}H^\circ=\SI{\val{s83-e4-dH}}{\kilo\joule\per\mole}$, und es
```
Reason: "der Umkehrung" attaches to the value instead of to the reaction.

**F131** · Where: ch08_03_practice.tex:34–36 · Severity: suggestion · Pattern: E
Now:
```tex
Bestimmen Sie mit der Van-’t-Hoff-Gleichung aus
Abschnitt~\ref{sec-ch08-shifting}, wobei Sie $\Delta_\mathrm{r}H^\circ$ als konstant annehmen, den
Wert von $K_\mathrm{w}$ bei Körpertemperatur, \SI{\val{s83-Tbody}}{\kelvin}, und den pH-Wert von
```
Proposed:
```tex
Nehmen Sie $\Delta_\mathrm{r}H^\circ$ als konstant an, und bestimmen Sie mit der Van-’t-Hoff-Gleichung aus
Abschnitt~\ref{sec-ch08-shifting} den
Wert von $K_\mathrm{w}$ bei Körpertemperatur (\SI{\val{s83-Tbody}}{\kelvin}) und den pH-Wert von
```
Reason: a "wobei" clause between verb and object, and a value apposition.

**F132** · Where: ch08_03_practice.tex:44 · Severity: suggestion · Pattern: G
Now:
```tex
unter Vernachlässigung der Komplexbildung,
```
Proposed:
```tex
ohne die Komplexbildung zu berücksichtigen,
```
Reason: nominal style in an already long instruction.

**F133** · Where: ch08_03_practice.tex:56–58 · Severity: suggestion · Pattern: E
Now:
```tex
Wie viele ATP-Moleküle muss die Zelle hydrolysieren, wenn jedes das $\Delta_\mathrm{r}G'$ aus dem
Kasten „Häufiger Irrtum“ in Abschnitt~\ref{sec-ch08-solution} liefert, damit der gekoppelte Schritt
exergon wird?
```
Proposed:
```tex
Jedes ATP-Molekül liefere das $\Delta_\mathrm{r}G'$ aus dem
Kasten „Häufiger Irrtum“ in Abschnitt~\ref{sec-ch08-solution}. Wie viele ATP-Moleküle muss die Zelle hydrolysieren, damit der gekoppelte Schritt
exergon wird?
```
Reason: a "wenn" and a "damit" clause stacked inside one question.

### ch08_03_solutions.tex

**F134** · Where: ch08_03_solutions.tex:80–81 · Severity: suggestion · Pattern: B
Now:
```tex
die Molalität des freien $\mathrm{Ag^+}$, bei
vernachlässigten Komplexen die Löslichkeit, beträgt demnach
```
Proposed:
```tex
die Molalität des freien $\mathrm{Ag^+}$ (bei
vernachlässigten Komplexen die Löslichkeit) beträgt demnach
```
Reason: an apposition between subject and verb.

### ch08_04_practice.tex

**F135** · Where: ch08_04_practice.tex:16–17 · Severity: suggestion · Pattern: E
Now:
```tex
(b) Schreiben Sie, ausgehend von \SI{1}{\mole} reinem Wasserdampf bei einem konstant gehaltenen
Gesamtdruck von \SI{\val{s84-e2-p}}{\bar}, die Gleichgewichtsbedingung
```
Proposed:
```tex
(b) Gehen Sie von \SI{1}{\mole} reinem Wasserdampf bei einem konstant gehaltenen
Gesamtdruck von \SI{\val{s84-e2-p}}{\bar} aus, schreiben Sie die Gleichgewichtsbedingung
```
Reason: a participle phrase between verb and object.

**F136** · Where: ch08_04_practice.tex:33 · Severity: suggestion · Pattern: B
Now:
```tex
Am Katalysator kommen zwei Reaktionen zusammen ins Gleichgewicht,
```
Proposed:
```tex
Am Katalysator kommen zwei Reaktionen zusammen ins Gleichgewicht:
```
Reason: the two equations trail after the verb; a colon introduces them.

### ch08_04_solutions.tex

**F137** · Where: ch08_04_solutions.tex:5 · Severity: suggestion · Pattern: B
Now:
```tex
betragen die Stoffmengen, in Mol, $\val{s84-e1-so2}-2x$
```
Proposed:
```tex
betragen die Stoffmengen in Mol $\val{s84-e1-so2}-2x$
```
Reason: ", in Mol," as a separate item (as F101).

**F138** · Where: ch08_04_solutions.tex:23–24 · Severity: suggestion · Pattern: E
Now:
```tex
, und die exakte Gleichung,
durch Intervallhalbierung gelöst, ändert $x$ nur um \val{s84-e2-dev}\,\%;
```
Proposed:
```tex
; löst man die exakte Gleichung
durch Intervallhalbierung, so ändert sich $x$ nur um \val{s84-e2-dev}\,\%;
```
Reason: an equation does not change x; its solution does. The participle insertion hides this.

**F139** · Where: ch08_04_solutions.tex:96–98 · Severity: should-fix · Pattern: C
Now:
```tex
vernachlässigten höheren Virialterme wachsen noch schneller; und die Regel, dass jedes Gas seinen
Koeffizienten als reines Gas behält, die dem Ammoniak in einem wasserstoffreichen Gas ammoniakartige
Nachbarn gibt, überschätzt seine Anziehung umso stärker, je höher die Dichte ist.}
```
Proposed:
```tex
vernachlässigten höheren Virialterme wachsen noch schneller. Die Regel, dass jedes Gas seinen
Koeffizienten als reines Gas behält, gibt dem Ammoniak in einem wasserstoffreichen Gas ammoniakartige
Nachbarn; sie überschätzt die Anziehung des Ammoniaks umso stärker, je höher die Dichte ist.}
```
Reason: a relative "die" after a "dass"-clause, far from "Regel"; it can also be read as plural object. "seine"
could point to the gas; the proposal names the ammonia.

**F140** · Where: ch08_04_solutions.tex:118 · Severity: suggestion · Pattern: B
Now:
```tex
wie es Hydroxidionen gibt, $a_\mathrm{OH^-}=\val{s84-p3-oh-mant}\times10^{\val{s84-p3-oh-exp}}$.
```
Proposed:
```tex
wie es Hydroxidionen gibt ($a_\mathrm{OH^-}=\val{s84-p3-oh-mant}\times10^{\val{s84-p3-oh-exp}}$).
```
Reason: formula after the verb (§3c).

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 5 | 18 | 23 |
| B trailing appositions, formulas or values misplaced (§3c) | 22 | 35 | 57 |
| C nested relatives, participle chains, ambiguous relative pronouns | 13 | 10 | 23 |
| D calques | 0 | 8 | 8 |
| E English information order | 8 | 12 | 20 |
| F same stem twice | 0 | 6 | 6 |
| G nominal style | 0 | 3 | 3 |
| **Total** | **48** | **92** | **140** |

Paragraphs: 246 units (prose blocks of the four sections and the opener, with each caption, box and table block, and each practice item and solution counted once; counted by script). 41 contain at least one should-fix: **16.7 %**. With suggestions, 102 units (41.5 %) carry a flag.

Not flagged on purpose: short "die die" or "das die" relatives where number or case settles the reading
("Komplexen …, die diese Rechnung vernachlässigt"), formula appositions placed directly after their noun (§3c
allows them), the parallel "Verdoppeln … verdoppelt" in the solutions, locked terms (also "Lösungsformel für
quadratische Gleichungen" next to "quadratische Gleichung"), the "wir"/"Sie" register, and the many sentences that
are merely phrased differently from how I would phrase them.

## Verdict

Chapter 8 is correct German with clean terminology, and the worked examples, derivations and most solutions read
like a German textbook. To a German professor of physical chemistry about one paragraph in six still shows the
English original: appositions, values and reaction equations trail after the verb or after the wrong noun (§3c),
and long ", und" chains carry three or four statements. The new pattern compared with Chapter 10 is the ambiguous
relative pronoun in the present text ("die die", "das jedes Gas", "das Beispiel"), which the C flags remove.

## For OS

None. Every proposed rewrite was checked against `book/src/ch08_*.tex`; each keeps all statements, conditions,
signs and numbers. Small connectives added where the English carries the link by word order: "zudem" (F117),
"dann" (F6), "also" (F43), "dabei" (F72, F87), "so" (F40). In F112 "sinkt" states the direction that the English
"pulls the reforming forward" implies (checked against the stored values). F128 repeats the symbol $Q$.
