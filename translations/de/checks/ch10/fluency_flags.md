# Fluency flags, Chapter 10 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.1, pilot)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md` (sections A and C, kinetics rows), CLAUDE.md rules 1–3
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch10_opener.tex`,
  `ch10_01.tex` … `ch10_05.tex`, `ch10_01_practice.tex` … `ch10_05_practice.tex`, `ch10_01_solutions.tex` …
  `ch10_05_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\ref`, `\term`
  and math is kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses and participle chains; (D) calques; (E) English information order;
  (F) the same stem twice; (G) nominal style.

## Flags

### ch10_opener.tex

**F1** · Where: ch10_opener.tex:4–7 · Severity: suggestion · Pattern: A
Now:
```tex
abzunehmen, und eine Erwärmung um \SI{\val{s104-b-dT}}{\kelvin} macht die Reaktion, die Methan aus
```
Proposed:
```tex
abzunehmen. Eine Erwärmung um \SI{\val{s104-b-dT}}{\kelvin} macht die Reaktion, die Methan aus
```
Reason: three facts in one 45-word sentence; the third reads better as its own sentence.

**F2** · Where: ch10_opener.tex:13 · Severity: suggestion · Pattern: D
Now:
```tex
die Trennung der Variablen und die Gerade eines Logarithmus
```
Proposed:
```tex
die Trennung der Variablen und die lineare Auftragung eines Logarithmus
```
Reason: "die Gerade eines Logarithmus gegen 1/T" renders "the straight line of a logarithm"; German names the plot.

### ch10_01.tex

**F3** · Where: ch10_01.tex:5–8 · Severity: should-fix · Pattern: B
Now:
```tex
\keyidea{Bei konstantem Volumen hat eine Reaktion eine einzige Geschwindigkeit, die
Änderungsrate einer beliebigen Konzentration geteilt durch ihren stöchiometrischen
Koeffizienten, und ihr Geschwindigkeitsgesetz mit Ordnungen und einer Geschwindigkeitskonstante wird
experimentell bestimmt.}
```
Proposed:
```tex
\keyidea{Bei konstantem Volumen hat eine Reaktion eine einzige Geschwindigkeit: die
Änderungsrate einer beliebigen Konzentration, geteilt durch ihren stöchiometrischen
Koeffizienten. Ihr Geschwindigkeitsgesetz mit Ordnungen und einer Geschwindigkeitskonstante wird
experimentell bestimmt.}
```
Reason: the apposition and the ", und ihr" chain make the reader look for the verb of a second subject.

**F4** · Where: ch10_01.tex:9–11 · Severity: should-fix · Pattern: B
Now:
```tex
Stickstoffmonoxid, aus Kupfer und verdünnter Salpetersäure hergestellt, ist ein farbloses Gas, wird
aber an der Mündung des Reagenzglases, wo es auf Luft trifft, braun, weil Sauerstoff es in
Stickstoffdioxid umwandelt, $2\,\mathrm{NO}+\mathrm{O_2}\rightarrow2\,\mathrm{NO_2}$. Wie schnell
```
Proposed:
```tex
Stickstoffmonoxid, aus Kupfer und verdünnter Salpetersäure hergestellt, ist ein farbloses Gas. An
der Mündung des Reagenzglases, wo es auf Luft trifft, wird es jedoch braun, weil Sauerstoff es in
Stickstoffdioxid umwandelt ($2\,\mathrm{NO}+\mathrm{O_2}\rightarrow2\,\mathrm{NO_2}$). Wie schnell
```
Reason: "wird … braun" spans a relative clause, and the equation trails after the verb.

**F5** · Where: ch10_01.tex:16–19 · Severity: should-fix · Pattern: A
Now:
```tex
immer langsamer. Die Thermodynamik legt fest, wo eine Reaktion endet
(Abschnitt~\ref{sec-ch08-constant}), aber nicht, wie schnell sie dorthin gelangt, wie schon
Abschnitt~\ref{sec-ch05-gibbs} betont hat, und die Geschwindigkeit ist eine eigene Größe mit eigenen
Gesetzen.
```
Proposed:
```tex
immer langsamer. Die Thermodynamik legt fest, wo eine Reaktion endet
(Abschnitt~\ref{sec-ch08-constant}), aber nicht, wie schnell sie dorthin gelangt; das hat schon
Abschnitt~\ref{sec-ch05-gibbs} betont. Die Geschwindigkeit ist eine eigene Größe mit eigenen
Gesetzen.
```
Reason: "wie schnell …, wie schon …, und die Geschwindigkeit" stacks two "wie" clauses and a new main clause.

**F6** · Where: ch10_01.tex:96 · Severity: suggestion · Pattern: E
Now:
```tex
\caption{Die Reaktionsgeschwindigkeit ist die Steigung der Tangente an die Sauerstoffkurve mit umgekehrtem Vorzeichen, und sie fällt,
```
Proposed:
```tex
\caption{Die Reaktionsgeschwindigkeit ist die Steigung der Tangente an die Sauerstoffkurve, mit umgekehrtem Vorzeichen genommen; sie fällt,
```
Reason: "Sauerstoffkurve mit umgekehrtem Vorzeichen" first reads as a property of the curve.

**F7** · Where: ch10_01.tex:107–108 · Severity: suggestion · Pattern: B
Now:
```tex
Bei vielen Reaktionen folgen die gemessenen Geschwindigkeiten einem einfachen Muster, einem Produkt
der Konzentrationen, jede mit einem eigenen Exponenten potenziert,
```
Proposed:
```tex
Bei vielen Reaktionen folgen die gemessenen Geschwindigkeiten einem einfachen Muster: Sie sind ein
Produkt der Konzentrationen, jede mit einem eigenen Exponenten potenziert,
```
Reason: double dative apposition ("einem Muster, einem Produkt") is an English trailing apposition.

**F8** · Where: ch10_01.tex:117 · Severity: should-fix · Pattern: B
Now:
```tex
Der Exponent $\alpha$ ist die \term{Reaktionsordnung} bezüglich A, ihre partielle Ordnung, und die
```
Proposed:
```tex
Der Exponent $\alpha$ ist die \term{Reaktionsordnung} bezüglich A (die partielle Ordnung), und die
```
Reason: "…, ihre partielle Ordnung, und" reads as a third item; "ihre" has no clear referent.

**F9** · Where: ch10_01.tex:124 · Severity: suggestion · Pattern: B
Now:
```tex
zweiter Ordnung bezüglich Stickstoffmonoxid, erster Ordnung bezüglich Sauerstoff und insgesamt
```
Proposed:
```tex
ein Gesetz zweiter Ordnung bezüglich Stickstoffmonoxid, erster Ordnung bezüglich Sauerstoff und insgesamt
```
Reason: after the display the genitive fragment has no noun to attach to.

**F10** · Where: ch10_01.tex:142–146 · Severity: should-fix · Pattern: G
Now:
```tex
$\molekuel\,\mathrm{cm^{-3}}$ und Geschwindigkeiten in $\molekuel\,\mathrm{cm^{-3}\,s^{-1}}$. Eine
Konzentration in diesen Einheiten wird durch Multiplikation mit
$(\SI{\val{s101-cm3L}}{\centi\metre\cubed\per\litre})/N_\mathrm{A}$ zu einer in
$\mathrm{mol\,L^{-1}}$, mit der Avogadro-Konstante $N_\mathrm{A}$ in
$\molekuel\,\mathrm{mol^{-1}}$.
```
Proposed:
```tex
$\molekuel\,\mathrm{cm^{-3}}$ und Geschwindigkeiten in $\molekuel\,\mathrm{cm^{-3}\,s^{-1}}$.
Multiplizieren wir eine Konzentration in diesen Einheiten mit
$(\SI{\val{s101-cm3L}}{\centi\metre\cubed\per\litre})/N_\mathrm{A}$, so erhalten wir sie in
$\mathrm{mol\,L^{-1}}$; dabei ist $N_\mathrm{A}$ die Avogadro-Konstante in
$\molekuel\,\mathrm{mol^{-1}}$.
```
Reason: "wird durch Multiplikation … zu einer in …, mit der …" is nominal and ends on a dangling "mit" tail.

**F11** · Where: ch10_01.tex:150–152 · Severity: should-fix · Pattern: C
Now:
```tex
den Faktor daher links einmal und rechts in der Potenz der Gesamtordnung. Teilen wir einmal durch
ihn, so ist die Geschwindigkeitskonstante in molaren Einheiten gleich der in Moleküleinheiten,
multipliziert mit dem Faktor, potenziert mit der Gesamtordnung minus eins. Bei einer Reaktion zweiter Ordnung
```
Proposed:
```tex
den Faktor daher links einmal und rechts in der Potenz der Gesamtordnung. Teilen wir einmal durch
ihn, so bleibt der Faktor in der Potenz der Gesamtordnung minus eins übrig: Die
Geschwindigkeitskonstante in molaren Einheiten ist gleich der in Moleküleinheiten, multipliziert mit
dieser Potenz des Faktors. Bei einer Reaktion zweiter Ordnung
```
Reason: in "multipliziert mit dem Faktor, potenziert mit …" the reader cannot tell what is raised to the power.

**F12** · Where: ch10_01.tex:154 · Severity: suggestion · Pattern: E
Now:
```tex
Ordnung, bei \SI{\val{s101-T}}{\kelvin} im Quadrat,
```
Proposed:
```tex
Ordnung, im Quadrat; bei \SI{\val{s101-T}}{\kelvin} gilt
```
Reason: "bei 298 K im Quadrat" ties the temperature to the squaring; it belongs to the calculation that follows.

**F13** · Where: ch10_01.tex:181–182 · Severity: suggestion · Pattern: D
Now:
```tex
Reaktion zusammensetzt, und Abschnitt~\ref{sec-ch10-mechanisms} arbeitet sie aus.
```
Proposed:
```tex
Reaktion zusammensetzt; Abschnitt~\ref{sec-ch10-mechanisms} leitet sie her.
```
Reason: "arbeitet sie aus" renders "works it out"; a German text derives an order.

**F14** · Where: ch10_01.tex:205–208 · Severity: suggestion · Pattern: B
Now:
```tex
Kubikmeter. Anfangs fällt der Druck mit der Geschwindigkeit
$RT\,v_0$ ${}=\SI{\val{s101-f-dpdt}}{\pascal\per\second}$, mit
$v_0=\SI{\val{s101-f-v0}}{\mole\per\metre\cubed\per\second}$, also um \val{s101-f-dppct}\,\% des
Anfangsdrucks pro Sekunde, was ein gewöhnliches Manometer mühelos verfolgt.
```
Proposed:
```tex
Kubikmeter. Bei $v_0=\SI{\val{s101-f-v0}}{\mole\per\metre\cubed\per\second}$ fällt der Druck
anfangs mit der Geschwindigkeit $RT\,v_0$ ${}=\SI{\val{s101-f-dpdt}}{\pascal\per\second}$, also um
\val{s101-f-dppct}\,\% des Anfangsdrucks pro Sekunde. Das verfolgt ein gewöhnliches Manometer mühelos.
```
Reason: three tails (", mit …, also …, was …") after the main statement; the known value belongs in front.

**F15** · Where: ch10_01.tex:223–225 · Severity: should-fix · Pattern: B
Now:
```tex
Unsere Mischung erfüllt diese Bedingung nicht, denn bei diesen Konzentrationen dimerisiert Stickstoffdioxid zu farblosem Distickstofftetroxid,
$2\,\mathrm{NO_2}\rightleftharpoons\mathrm{N_2O_4}$, in einem Gleichgewicht, das sich weit schneller
einstellt als die Oxidation abläuft.
```
Proposed:
```tex
Unsere Mischung erfüllt diese Bedingung nicht, denn bei diesen Konzentrationen dimerisiert Stickstoffdioxid zu farblosem Distickstofftetroxid
($2\,\mathrm{NO_2}\rightleftharpoons\mathrm{N_2O_4}$). Dieses Gleichgewicht stellt sich weit schneller
ein, als die Oxidation abläuft.
```
Reason: equation and "in einem Gleichgewicht, das" trail after the verb; the comparative clause also needs its comma.

**F16** · Where: ch10_01.tex:226 · Severity: suggestion · Pattern: D
Now:
```tex
Eine Anzeige auf halbem Weg zwischen Anfang und Ende kommt dann bei etwa
```
Proposed:
```tex
Die Anzeige erreicht die Mitte zwischen Anfangs- und Endwert dann bei etwa
```
Reason: "eine Anzeige … kommt bei" renders "a reading … comes at".

**F17** · Where: ch10_01.tex:247–249 · Severity: should-fix · Pattern: B
Now:
```tex
Geschwindigkeit beeinflussen können. Die \term{Methode der Anfangsgeschwindigkeiten} umgeht beides,
indem sie nur $v_0$ misst, bei Konzentrationen, die wir einstellen, in einer Reihe von Versuchen, die
sich jeweils nur in einer Anfangskonzentration unterscheiden.
```
Proposed:
```tex
Geschwindigkeit beeinflussen können. Die \term{Methode der Anfangsgeschwindigkeiten} umgeht beides:
Sie misst nur $v_0$, bei Konzentrationen, die wir einstellen, und zwar in einer Reihe von
Versuchen, die sich jeweils nur in einer Anfangskonzentration unterscheiden.
```
Reason: two prepositional tails hang on "indem sie misst" without connection.

**F18** · Where: ch10_01.tex:256–257 · Severity: should-fix · Pattern: E
Now:
```tex
Versuch 3 ist die Geschwindigkeit, wenn \val{s101-f-pct5}\,\% des Sauerstoffs reagiert haben, nur
\SI{\val{s101-f-t5}}{\second} nach dem Mischen, bereits um \val{s101-f-drop5}\,\% gefallen, weil sie
```
Proposed:
```tex
Versuch 3 haben nur \SI{\val{s101-f-t5}}{\second} nach dem Mischen \val{s101-f-pct5}\,\% des
Sauerstoffs reagiert, und die Geschwindigkeit ist bereits um \val{s101-f-drop5}\,\% gefallen, weil sie
```
Reason: "ist … gefallen" brackets a clause and an apposition of 15 words.

**F19** · Where: ch10_01.tex:296 · Severity: suggestion · Pattern: B
Now:
```tex
Zwei Logarithmenregeln ergeben diese Form, $\ln(xy)=\ln x+\ln y$ für ein Produkt und
```
Proposed:
```tex
Diese Form ergibt sich aus zwei Logarithmenregeln: $\ln(xy)=\ln x+\ln y$ für ein Produkt und
```
Reason: the formulas name the rules but stand after the verb (§3c); the colon puts known before new.

**F20** · Where: ch10_01.tex:321–323 · Severity: should-fix · Pattern: E
Now:
```tex
Gesucht sind, aus den Anfangsgeschwindigkeiten in Tabelle~\ref{tab-ch10-rat-initial}, die
Ordnungen von $2\,\mathrm{NO}+\mathrm{O_2}\rightarrow2\,\mathrm{NO_2}$ bezüglich Stickstoffmonoxid und
bezüglich Sauerstoff sowie die Geschwindigkeitskonstante bei \SI{\val{s101-T}}{\kelvin}.
```
Proposed:
```tex
Aus den Anfangsgeschwindigkeiten in Tabelle~\ref{tab-ch10-rat-initial} sind die
Ordnungen von $2\,\mathrm{NO}+\mathrm{O_2}\rightarrow2\,\mathrm{NO_2}$ bezüglich Stickstoffmonoxid und
bezüglich Sauerstoff sowie die Geschwindigkeitskonstante bei \SI{\val{s101-T}}{\kelvin} zu bestimmen.
```
Reason: the inserted "aus …" between "Gesucht sind" and its subject is not German word order.

**F21** · Where: ch10_01.tex:352–354 · Severity: suggestion · Pattern: B
Now:
```tex
Das ist die Geschwindigkeitskonstante, aus der die Tabelle berechnet wurde, auf zwei signifikante
Stellen ${\val{s101-k-m}\times10^{\val{s101-k-e}}}\ \mathrm{L^2\,mol^{-2}\,s^{-1}}$, und jeder andere
Versuch liefert sie ebenfalls,
```
Proposed:
```tex
Das ist die Geschwindigkeitskonstante, aus der die Tabelle berechnet wurde (auf zwei signifikante
Stellen ${\val{s101-k-m}\times10^{\val{s101-k-e}}}\ \mathrm{L^2\,mol^{-2}\,s^{-1}}$). Jeder andere
Versuch liefert sie ebenfalls,
```
Reason: the value trails after the relative clause and runs into a new main clause.

**F22** · Where: ch10_01.tex:365–367 · Severity: suggestion · Pattern: B
Now:
```tex
Dieselbe Auswertung lässt sich aus einem Diagramm ablesen, wie in
Abbildung~\ref{fig-ch10-rat-loglog}, wo jede Reihe der Tabelle auf einer eigenen Geraden liegt, mit
der Steigung \val{s101-g-sa} für Stickstoffmonoxid und \val{s101-g-sb} für Sauerstoff.
```
Proposed:
```tex
Dieselbe Auswertung lässt sich aus einem Diagramm ablesen. In
Abbildung~\ref{fig-ch10-rat-loglog} liegt jede Reihe der Tabelle auf einer eigenen Geraden, die für
Stickstoffmonoxid die Steigung \val{s101-g-sa} hat und die für Sauerstoff die Steigung \val{s101-g-sb}.
```
Reason: "wie in …, wo …, mit der Steigung" is a chain of English tails.

**F23** · Where: ch10_01.tex:402–404 · Severity: should-fix · Pattern: B
Now:
```tex
Die Reaktion ist dann \term{pseudo-erster Ordnung} bezüglich A, in ihrem Verhalten erster Ordnung,
obwohl ihr Geschwindigkeitsgesetz zweiter Ordnung ist, und $k_\mathrm{eff}$ ist die effektive
Geschwindigkeitskonstante, die das Experiment beobachtet.
```
Proposed:
```tex
Die Reaktion ist dann \term{pseudo-erster Ordnung} bezüglich A: Sie verhält sich wie eine Reaktion
erster Ordnung, obwohl ihr Geschwindigkeitsgesetz zweiter Ordnung ist. Die Größe $k_\mathrm{eff}$ ist die effektive
Geschwindigkeitskonstante, die das Experiment beobachtet.
```
Reason: the verbless apposition "in ihrem Verhalten erster Ordnung" and the ", und $k$ ist" chain.

**F24** · Where: ch10_01.tex:410–412 · Severity: should-fix · Pattern: C
Now:
```tex
$[\mathrm{A}]$ ab. Tangentensteigungen, zu mehreren Zeitpunkten eines Versuchs abgelesen und nach dem
Muster von Gl.~\ref{eq-ch10-rat-log} als $\ln v$ gegen $\ln([\mathrm{A}])$ aufgetragen, liefern
daher die Ordnung bezüglich A, und eine Steigung von 1 bestätigt die Form erster Ordnung von
```
Proposed:
```tex
$[\mathrm{A}]$ ab. Lesen wir Tangentensteigungen zu mehreren Zeitpunkten eines Versuchs ab und tragen
sie nach dem Muster von Gl.~\ref{eq-ch10-rat-log} als $\ln v$ gegen $\ln([\mathrm{A}])$ auf, so
erhalten wir daher die Ordnung bezüglich A; eine Steigung von 1 bestätigt die Form erster Ordnung von
```
Reason: a 25-word participle insertion separates subject and verb.

**F25** · Where: ch10_01.tex:415–417 · Severity: should-fix · Pattern: B
Now:
```tex
verschiebt eine solche Auftragung, ohne ihre Steigung zu ändern, und im Anteil von A, der pro
Zeiteinheit verloren geht, $-(1/[\mathrm{A}])\,\mathrm{d}[\mathrm{A}]/\mathrm{d}t=k_\mathrm{eff}$,
kürzt sich der Faktor ganz weg.
```
Proposed:
```tex
verschiebt eine solche Auftragung, ohne ihre Steigung zu ändern. Im Anteil von A, der pro
Zeiteinheit verloren geht ($-(1/[\mathrm{A}])\,\mathrm{d}[\mathrm{A}]/\mathrm{d}t=k_\mathrm{eff}$),
kürzt sich der Faktor ganz weg.
```
Reason: the formula stands between relative clause and verb, inside an ", und" chain.

**F26** · Where: ch10_01.tex:430–433 · Severity: should-fix · Pattern: B
Now:
```tex
proportional zur OH-Konzentration, und dieser Faktor kürzt sich in der gemessenen Größe weg,
$-(1/[\mathrm{OH}])\,\mathrm{d}[\mathrm{OH}]/\mathrm{d}t$, dem Anteil des OH, der pro Zeiteinheit
verloren geht.
```
Proposed:
```tex
proportional zur OH-Konzentration. Dieser Faktor kürzt sich in der gemessenen Größe
$-(1/[\mathrm{OH}])\,\mathrm{d}[\mathrm{OH}]/\mathrm{d}t$ weg, dem Anteil des OH, der pro Zeiteinheit
verloren geht.
```
Reason: §3c: the formula names "der gemessenen Größe" and belongs before "weg", not after it.

### ch10_01_practice.tex

**F27** · Where: ch10_01_practice.tex:42–45 · Severity: should-fix · Pattern: B
Now:
```tex
wird, ist mit der Mischung von Versuch 1 aus Tabelle~\ref{tab-ch10-rat-initial} gefüllt,
\SI{\val{s101-r1-NO}}{\milli\mole\per\litre} Stickstoffmonoxid und
\SI{\val{s101-r1-O2}}{\milli\mole\per\litre} Sauerstoff, deren Anfangsgeschwindigkeit
\SI{\val{s101-r1-v}}{\micro\mole\per\litre\per\second} beträgt.
```
Proposed:
```tex
wird, ist mit der Mischung von Versuch 1 aus Tabelle~\ref{tab-ch10-rat-initial} gefüllt
(\SI{\val{s101-r1-NO}}{\milli\mole\per\litre} Stickstoffmonoxid und
\SI{\val{s101-r1-O2}}{\milli\mole\per\litre} Sauerstoff); ihre Anfangsgeschwindigkeit beträgt
\SI{\val{s101-r1-v}}{\micro\mole\per\litre\per\second}.
```
Reason: the apposition after the verb, then "deren" that seems to refer to the oxygen.

**F28** · Where: ch10_01_practice.tex:75–76 · Severity: should-fix · Pattern: B
Now:
```tex
mit ihrer Einheit. (b) Bestimmen Sie den Anteil des Stickstoffmonoxids, der zu Beginn pro Sekunde
oxidiert wird, $-(1/[\mathrm{NO}])\,\mathrm{d}[\mathrm{NO}]/\mathrm{d}t$, für ein
```
Proposed:
```tex
mit ihrer Einheit. (b) Bestimmen Sie den Anteil $-(1/[\mathrm{NO}])\,\mathrm{d}[\mathrm{NO}]/\mathrm{d}t$
des Stickstoffmonoxids, der zu Beginn pro Sekunde oxidiert wird, für ein
```
Reason: OS's P4 case: the formula belongs right after "den Anteil".

**F29** · Where: ch10_01_practice.tex:88–90 · Severity: suggestion · Pattern: B
Now:
```tex
\challengeitem{chl-ch10-rat-isolate}{Sie wollen die Ordnung von
$2\,\mathrm{NO}+\mathrm{O_2}\rightarrow2\,\mathrm{NO_2}$ allein bezüglich Stickstoffmonoxid messen,
durch Isolation in überschüssigem Sauerstoff bei \SI{\val{s101-T}}{\kelvin}.
```
Proposed:
```tex
\challengeitem{chl-ch10-rat-isolate}{Sie wollen die Ordnung von
$2\,\mathrm{NO}+\mathrm{O_2}\rightarrow2\,\mathrm{NO_2}$ allein bezüglich Stickstoffmonoxid durch
Isolation in überschüssigem Sauerstoff bei \SI{\val{s101-T}}{\kelvin} messen.
```
Reason: the means trails after the verb, as in the English.

### ch10_02.tex

**F30** · Where: ch10_02.tex:5 · Severity: suggestion · Pattern: A
Now:
```tex
der Halbwertszeit $\ln 2/k$, und die Auftragung, die über mehrere Halbwertszeiten linear bleibt, gibt die Ordnung an.}
```
Proposed:
```tex
der Halbwertszeit $\ln 2/k$. Die Auftragung, die über mehrere Halbwertszeiten linear bleibt, gibt die Ordnung an.}
```
Reason: a third, unrelated statement is chained to the apposition with ", und".

**F31** · Where: ch10_02.tex:13 · Severity: suggestion · Pattern: D
Now:
```tex
ihrer eigenen Art von Auftragung zu einer Geraden.
```
Proposed:
```tex
einer eigenen Auftragung zu einer Geraden.
```
Reason: "ihrer eigenen Art von Auftragung" renders "its own kind of plot".

**F32** · Where: ch10_02.tex:19 · Severity: suggestion · Pattern: B
Now:
```tex
anderen reagiert, mit derselben Wahrscheinlichkeit pro Zeiteinheit.
```
Proposed:
```tex
anderen und mit derselben Wahrscheinlichkeit pro Zeiteinheit reagiert.
```
Reason: the second condition trails after the verb.

**F33** · Where: ch10_02.tex:55–57 · Severity: suggestion · Pattern: G
Now:
```tex
Das Anwenden der Exponentialfunktion auf beide Seiten macht den Logarithmus rückgängig
(Abschnitt~\ref{sec-ch08-constant}), und die Multiplikation mit $[\mathrm{A}]_0$ ergibt die
Konzentration zu jeder Zeit,
```
Proposed:
```tex
Wenden wir auf beide Seiten die Exponentialfunktion an, so machen wir den Logarithmus rückgängig
(Abschnitt~\ref{sec-ch08-constant}); multiplizieren wir dann mit $[\mathrm{A}]_0$, so erhalten wir die
Konzentration zu jeder Zeit,
```
Reason: two nominalized operations as subjects; stil_de §3a asks for the verb ("wenden wir … an").

**F34** · Where: ch10_02.tex:98–99 · Severity: should-fix · Pattern: A
Now:
```tex
Exponentialfunktion nahe an ihrer Tangente bei $t=0$, $\mathrm{e}^{-kt}\approx1-kt$, und die Konzentration fällt nahezu linear mit der Steigung $-k[\mathrm{A}]_0$, deren Betrag
$k[\mathrm{A}]_0$ die Anfangsgeschwindigkeit aus Abschnitt~\ref{sec-ch10-rates} ist.
```
Proposed:
```tex
Exponentialfunktion nahe an ihrer Tangente bei $t=0$ ($\mathrm{e}^{-kt}\approx1-kt$). Die Konzentration fällt dann nahezu linear mit der Steigung $-k[\mathrm{A}]_0$; deren Betrag
$k[\mathrm{A}]_0$ ist die Anfangsgeschwindigkeit aus Abschnitt~\ref{sec-ch10-rates}.
```
Reason: a 50-word sentence with formula apposition, ", und" and a relative clause holding the main point.

**F35** · Where: ch10_02.tex:105–106 · Severity: should-fix · Pattern: B
Now:
```tex
$\Delta t$, das kurz gegenüber $1/k$ ist, liegt der Anteil von A, der reagiert,
$1-\mathrm{e}^{-k\Delta t}$, nahe bei $k\Delta t$;
```
Proposed:
```tex
$\Delta t$, das kurz gegenüber $1/k$ ist, liegt der Anteil $1-\mathrm{e}^{-k\Delta t}$ von A,
der reagiert, nahe bei $k\Delta t$;
```
Reason: §3c and OS's "dem Umfang 2πr eines Rings": the formula goes right after "der Anteil".

**F36** · Where: ch10_02.tex:123–124 · Severity: should-fix · Pattern: B
Now:
```tex
Die Zahl der Kerne, die pro Sekunde zerfallen,
$-\mathrm{d}N/\mathrm{d}t$, ist die Aktivität der Probe.
```
Proposed:
```tex
Die Zahl $-\mathrm{d}N/\mathrm{d}t$ der Kerne, die pro Sekunde
zerfallen, ist die Aktivität der Probe.
```
Reason: same P4 pattern; the formula names "die Zahl".

**F37** · Where: ch10_02.tex:161 · Severity: suggestion · Pattern: B
Now:
```tex
berechnet aus der Eliminationshalbwertszeit bei Erwachsenen, \SI{\val{s102-amx-th}}{\minute}, unter der
```
Proposed:
```tex
berechnet aus der Eliminationshalbwertszeit von \SI{\val{s102-amx-th}}{\minute} bei Erwachsenen, unter der
```
Reason: comma apposition of a value, as in OS's R_H example; "von X min" at the noun reads naturally.

**F38** · Where: ch10_02.tex:176 · Severity: suggestion · Pattern: B
Now:
```tex
Urin, und seine Eliminationshalbwertszeit bei Erwachsenen, \SI{\val{s102-amx-th}}{\minute}, ergibt
```
Proposed:
```tex
Urin, und seine Eliminationshalbwertszeit von \SI{\val{s102-amx-th}}{\minute} bei Erwachsenen ergibt
```
Reason: as F37.

**F39** · Where: ch10_02.tex:184–186 · Severity: suggestion · Pattern: A
Now:
```tex
ergibt also dasselbe $k$. Auf einer dekadischen Achse liegt es nahe, stattdessen Dekaden zu zählen,
und ein Abfall um eine Dekade ist ein Verhältnis von zehn, also ist $k$ gleich $\ln 10$ geteilt durch
die Zeit pro Dekade.
```
Proposed:
```tex
ergibt also dasselbe $k$. Auf einer dekadischen Achse liegt es nahe, stattdessen Dekaden zu zählen.
Ein Abfall um eine Dekade ist ein Verhältnis von zehn; $k$ ist also gleich $\ln 10$, geteilt durch
die Zeit pro Dekade.
```
Reason: suggestion, fact and conclusion in one ", und … also" chain.

**F40** · Where: ch10_02.tex:313 · Severity: suggestion · Pattern: B
Now:
```tex
Konzentration fällt nur proportional zu $1/t$, ein langer Ausläufer statt eines exponentiellen Abfalls.
```
Proposed:
```tex
Konzentration fällt nur proportional zu $1/t$: Statt eines exponentiellen Abfalls entsteht ein langer Ausläufer.
```
Reason: trailing nominative apposition without a reference noun.

**F41** · Where: ch10_02.tex:327–330 · Severity: should-fix · Pattern: B
Now:
```tex
Stickstoffmonoxid aus dem Straßenverkehr reagiert mit Ozon,
$\mathrm{NO}+\mathrm{O_3}\rightarrow\mathrm{NO_2}+\mathrm{O_2}$, mit
$k=\val{s102-no-kmc-m}\times10^{\val{s102-no-kmc-e}}\ \kcm$ bei
\SI{\val{s102-T}}{\kelvin}, also
```
Proposed:
```tex
Stickstoffmonoxid aus dem Straßenverkehr reagiert mit Ozon
($\mathrm{NO}+\mathrm{O_3}\rightarrow\mathrm{NO_2}+\mathrm{O_2}$). Bei \SI{\val{s102-T}}{\kelvin}
ist $k=\val{s102-no-kmc-m}\times10^{\val{s102-no-kmc-e}}\ \kcm$, also
```
Reason: equation, "mit k" and "also" all trail after "reagiert"; "mit Ozon, …, mit k" also repeats "mit".

**F42** · Where: ch10_02.tex:348–351 · Severity: should-fix · Pattern: B
Now:
```tex
Ordnung ergibt $[\mathrm{A}]=[\mathrm{A}]_0\exp(-k_\mathrm{eff}t)$, einen exponentiellen Zerfall von
A, dessen Halbwertszeit, $\ln 2/(k[\mathrm{B}]_0)$, von der Konzentration des Partners im Überschuss
bestimmt wird (\ref{prc-ch10-tim-excess}).
```
Proposed:
```tex
Ordnung ergibt $[\mathrm{A}]=[\mathrm{A}]_0\exp(-k_\mathrm{eff}t)$, einen exponentiellen Zerfall von
A. Seine Halbwertszeit $\ln 2/(k[\mathrm{B}]_0)$ wird von der Konzentration des Partners im Überschuss
bestimmt (\ref{prc-ch10-tim-excess}).
```
Reason: the main point sits in a relative clause after an apposition, with a formula in commas inside it.

**F43** · Where: ch10_02.tex:387–388 · Severity: suggestion · Pattern: B
Now:
```tex
Die Halbwertszeit,
$[\mathrm{A}]_0/(2k)$, ist proportional
```
Proposed:
```tex
Die Halbwertszeit
$[\mathrm{A}]_0/(2k)$ ist proportional
```
Reason: the comma apposition of a formula reads as English; at the noun it needs no commas.

**F44** · Where: ch10_02.tex:423 · Severity: suggestion · Pattern: B
Now:
```tex
Geraden, wenn die richtige Größe gegen die Zeit aufgetragen wird, $[\mathrm{A}]$ bei nullter Ordnung,
```
Proposed:
```tex
Geraden, wenn die richtige Größe gegen die Zeit aufgetragen wird: $[\mathrm{A}]$ bei nullter Ordnung,
```
Reason: the list after the verb needs a colon to be read as the answer.

**F45** · Where: ch10_02.tex:462–463 · Severity: should-fix · Pattern: B
Now:
```tex
\val{s102-f2-inv0} auf $\val{s102-f2-inv1}\ \mathrm{L\,nmol^{-1}}$, eine Steigung von
$\val{s102-f2-slope}\ \mathrm{L\,nmol^{-1}\,s^{-1}}$, also
```
Proposed:
```tex
\val{s102-f2-inv0} auf $\val{s102-f2-inv1}\ \mathrm{L\,nmol^{-1}}$. Das ist eine Steigung von
$\val{s102-f2-slope}\ \mathrm{L\,nmol^{-1}\,s^{-1}}$, also
```
Reason: four values in a chain of appositions after one verb; the first break makes it readable.

**F46** · Where: ch10_02.tex:491–492 · Severity: should-fix · Pattern: B
Now:
```tex
\val{s102-f2-devs}\,\% der Konzentration, eine Abweichung, die Messungen mit einer Streuung von
einigen Prozent verdecken würden.
```
Proposed:
```tex
\val{s102-f2-devs}\,\% der Konzentration. Eine solche Abweichung würden Messungen mit einer Streuung von
einigen Prozent verdecken.
```
Reason: the role file's own example: ", eine Abweichung, die" is an English trailing apposition.

### ch10_02_practice.tex

**F47** · Where: ch10_02_practice.tex:27–29 · Severity: should-fix · Pattern: C
Now:
```tex
\practiceitem{prc-ch10-tim-excess}{Nachts gibt das Abgas eines Autos eine kleine Menge
Stickstoffmonoxid in Luft bei \SI{\val{s102-T}}{\kelvin} und \SI{\val{s102-p}}{\bar} ab, die
\val{s102-p4-ppb}~ppb Ozon enthält, weit mehr als NO.
```
Proposed:
```tex
\practiceitem{prc-ch10-tim-excess}{Nachts gibt das Abgas eines Autos eine kleine Menge
Stickstoffmonoxid in Luft bei \SI{\val{s102-T}}{\kelvin} und \SI{\val{s102-p}}{\bar} ab. Die Luft
enthält \val{s102-p4-ppb}~ppb Ozon, weit mehr als NO.
```
Reason: the verb particle "ab" separates "Luft" from its relative clause "die … enthält".

**F48** · Where: ch10_02_practice.tex:65–67 · Severity: should-fix · Pattern: B
Now:
```tex
(b) Nachts werden \val{s102-c1-no}~ppb Stickstoffmonoxid
in Stadtluft gegeben, die \val{s102-c1-o3}~ppb Ozon enthält, einen zehnfachen Überschuss, bei
\SI{\val{s102-T}}{\kelvin} und \SI{\val{s102-p}}{\bar}, wobei
```
Proposed:
```tex
(b) Nachts gelangen \val{s102-c1-no}~ppb Stickstoffmonoxid
in Stadtluft bei \SI{\val{s102-T}}{\kelvin} und \SI{\val{s102-p}}{\bar}, die \val{s102-c1-o3}~ppb
Ozon enthält (einen zehnfachen Überschuss), wobei
```
Reason: relative clause, accusative apposition and "bei …" pile up after "gegeben" (itself a calque of "is added").

### ch10_02_solutions.tex

**F49** · Where: ch10_02_solutions.tex:65–67 · Severity: should-fix · Pattern: E
Now:
```tex
\val{s102-p6-cd1} und im letzten nur um \val{s102-p6-cd4}, und der Kehrwert, \val{s102-p6-inv0}; \val{s102-p6-inv1}; \val{s102-p6-inv2}; \val{s102-p6-inv3} und \val{s102-p6-inv4} (in
$10^{4}\ \mathrm{L\,mol^{-1}}$), steigt im ersten Schritt um \val{s102-p6-d1} und im letzten um
\val{s102-p6-d4}.
```
Proposed:
```tex
\val{s102-p6-cd1} und im letzten nur um \val{s102-p6-cd4}. Der Kehrwert nimmt die Werte \val{s102-p6-inv0}; \val{s102-p6-inv1}; \val{s102-p6-inv2}; \val{s102-p6-inv3} und \val{s102-p6-inv4} an (in
$10^{4}\ \mathrm{L\,mol^{-1}}$) und steigt im ersten Schritt um \val{s102-p6-d1}, im letzten um
\val{s102-p6-d4}.
```
Reason: five values and a unit stand between subject and verb.

**F50** · Where: ch10_02_solutions.tex:71–72 · Severity: suggestion · Pattern: B
Now:
```tex
$k=\val{s102-p6-k-m}\times10^{\val{s102-p6-k-e}}\ \mathrm{s^{-1}}$, die Geschwindigkeitskonstante,
```
Proposed:
```tex
$k=\val{s102-p6-k-m}\times10^{\val{s102-p6-k-e}}\ \mathrm{s^{-1}}$; das ist die Geschwindigkeitskonstante,
```
Reason: trailing apposition ", die Geschwindigkeitskonstante, mit der".

**F51** · Where: ch10_02_solutions.tex:101–102 · Severity: suggestion · Pattern: D
Now:
```tex
die Hälfte von
\val{s102-c1-r} seines Anfangswerts
```
Proposed:
```tex
die Hälfte des
\val{s102-c1-r}-Fachen seines Anfangswerts
```
Reason: "die Hälfte von 0,1 seines Anfangswerts" renders "half of 0.1 of its initial value".

### ch10_03.tex

**F52** · Where: ch10_03.tex:6 · Severity: suggestion · Pattern: A
Now:
```tex
bestimmt wird; deren Verhältnis ist die Gleichgewichtskonstante $K_\mathrm{c}$; in einer Kette von Schritten erster
```
Proposed:
```tex
bestimmt wird. Deren Verhältnis ist die Gleichgewichtskonstante $K_\mathrm{c}$. In einer Kette von Schritten erster
```
Reason: three statements joined by two semicolons in a key idea.

**F53** · Where: ch10_03.tex:9–10 · Severity: should-fix · Pattern: B
Now:
```tex
in $\beta$-Lactose über, eine Form, die sich nur in der Richtung unterscheidet, in die eine
Hydroxygruppe zeigt.
```
Proposed:
```tex
in $\beta$-Lactose über. Diese Form unterscheidet sich nur in der Richtung, in die eine
Hydroxygruppe zeigt.
```
Reason: ", eine Form, die" is the trailing apposition the role file names.

**F54** · Where: ch10_03.tex:18–20 · Severity: should-fix · Pattern: A
Now:
```tex
Reaktionen laufen auch hintereinander ab, über einen Stoff, den ein Schritt bildet und der nächste
verbraucht, und ein solcher Stoff steigt an und erreicht ein Maximum, bevor er wieder abnimmt, wie das
Technetium für die medizinische Bildgebung im Generator eines Krankenhauses.
```
Proposed:
```tex
Reaktionen laufen auch hintereinander ab, über einen Stoff, den ein Schritt bildet und der nächste
verbraucht. Ein solcher Stoff steigt an und erreicht ein Maximum, bevor er wieder abnimmt; so verhält
sich das Technetium für die medizinische Bildgebung im Generator eines Krankenhauses.
```
Reason: 45 words with ", und", "bevor" and a trailing "wie das Technetium".

**F55** · Where: ch10_03.tex:60–61 · Severity: suggestion · Pattern: B
Now:
```tex
sie mit einem Exponentialansatz, einem Verfahren, das auch für die Folgereaktionen später in diesem
Abschnitt taugt.
```
Proposed:
```tex
sie mit einem Exponentialansatz; dieses Verfahren taugt auch für die Folgereaktionen später in diesem
Abschnitt.
```
Reason: trailing apposition ", einem Verfahren, das".

**F56** · Where: ch10_03.tex:68–70 · Severity: suggestion · Pattern: E
Now:
```tex
natürliche Ansatz, weil ihre Ableitung dieselbe Exponentialfunktion, multipliziert mit einer
Konstante, ist
(Abschnitt~\ref{sec-ch10-time}).
```
Proposed:
```tex
natürliche Ansatz, weil ihre Ableitung dieselbe Exponentialfunktion ist, multipliziert mit
einer Konstante (Abschnitt~\ref{sec-ch10-time}).
```
Reason: the final "ist" is left alone after the participle insertion.

**F57** · Where: ch10_03.tex:163–165 · Severity: should-fix · Pattern: B
Now:
```tex
Für Lactose liefern die Messungen zwei Zahlen, das Gleichgewichtsverhältnis \val{s103-lac-K} und die
Geschwindigkeitskonstante der Relaxation, $\khin+\krueck=\val{s103-lac-ksum}\ \mathrm{h^{-1}}$, und
erst Gl.~\ref{eq-ch10-seq-k} macht daraus die beiden einzelnen Geschwindigkeitskonstanten
```
Proposed:
```tex
Für Lactose liefern die Messungen zwei Zahlen: das Gleichgewichtsverhältnis \val{s103-lac-K} und die
Geschwindigkeitskonstante $\khin+\krueck=\val{s103-lac-ksum}\ \mathrm{h^{-1}}$ der Relaxation. Erst
Gl.~\ref{eq-ch10-seq-k} macht daraus die beiden einzelnen Geschwindigkeitskonstanten
```
Reason: nested appositions with a formula, then ", und erst" starts the real point.

**F58** · Where: ch10_03.tex:173–175 · Severity: should-fix · Pattern: B
Now:
```tex
seine Rekombination sind beide schnell, und Relaxationsexperimente der im nächsten Unterabschnitt
beschriebenen Art messen, wie schnell eine gestörte Mischung der beiden Gase ins Gleichgewicht
zurückkehrt, eine Geschwindigkeit, die von beiden Geschwindigkeitskonstanten abhängt.
```
Proposed:
```tex
seine Rekombination sind beide schnell. Relaxationsexperimente der im nächsten Unterabschnitt
beschriebenen Art messen, wie schnell eine gestörte Mischung der beiden Gase ins Gleichgewicht
zurückkehrt; diese Geschwindigkeit hängt von beiden Geschwindigkeitskonstanten ab.
```
Reason: ", eine Geschwindigkeit, die" trails after an indirect question inside an ", und" chain.

**F59** · Where: ch10_03.tex:206 · Severity: suggestion · Pattern: C
Now:
```tex
liegt innerhalb der Zuverlässigkeit, die die Datenbewertung für die Geschwindigkeitskonstanten angibt:
```
Proposed:
```tex
liegt innerhalb der Zuverlässigkeit, mit der die Datenbewertung die Geschwindigkeitskonstanten angibt:
```
Reason: "die die" in a long clause (OS, P3).

**F60** · Where: ch10_03.tex:211–213 · Severity: suggestion · Pattern: B
Now:
```tex
Nehmen wir eine
Lactoselösung mit einer Gesamtkonzentration von \SI{\val{s103-mis-c}}{\mole\per\litre}, zur
Veranschaulichung gewählt.
```
Proposed:
```tex
Nehmen wir als
Beispiel eine Lactoselösung mit einer Gesamtkonzentration von \SI{\val{s103-mis-c}}{\mole\per\litre}.
```
Reason: the trailing participle "zur Veranschaulichung gewählt" is an English afterthought.

**F61** · Where: ch10_03.tex:219 · Severity: suggestion · Pattern: A
Now:
```tex
Konzentrationen bleiben nur deshalb konstant, weil sich die beiden Ströme aufheben, und Moleküle, die
```
Proposed:
```tex
Konzentrationen bleiben nur deshalb konstant, weil sich die beiden Ströme aufheben. Moleküle, die
```
Reason: the labeling thought experiment is a new statement, not a continuation.

**F62** · Where: ch10_03.tex:280–283 · Severity: should-fix · Pattern: B
Now:
```tex
Auch Wasser selbst relaxiert so, über die Rekombination seiner Ionen,
$\mathrm{H^+}+\mathrm{OH^-}\rightarrow\mathrm{H_2O}$, die zu den schnellsten Reaktionen in Wasser
gehört, mit $k={\val{s103-w-k-m}\times10^{\val{s103-w-k-e}}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ bei
\SI{\val{s103-w-tC}}{\degreeCelsius}.
```
Proposed:
```tex
Auch Wasser selbst relaxiert so, und zwar über die Rekombination seiner Ionen
($\mathrm{H^+}+\mathrm{OH^-}\rightarrow\mathrm{H_2O}$). Sie gehört mit
$k={\val{s103-w-k-m}\times10^{\val{s103-w-k-e}}}\ \mathrm{L\,mol^{-1}\,s^{-1}}$ bei
\SI{\val{s103-w-tC}}{\degreeCelsius} zu den schnellsten Reaktionen in Wasser.
```
Reason: "die" after the equation seems to refer to it, and "mit k" trails after the relative clause.

**F63** · Where: ch10_03.tex:303–304 · Severity: should-fix · Pattern: A
Now:
```tex
Viele Reaktionen laufen in Schritten ab, und ein radioaktives Nuklid, das in ein anderes radioaktives
Nuklid zerfällt, ist der sauberste Fall, weil jeder Zerfall erster Ordnung ist, mit einer Geschwindigkeitskonstante, auf die kaum eine äußere Bedingung Einfluss hat.
```
Proposed:
```tex
Viele Reaktionen laufen in Schritten ab. Der sauberste Fall ist ein radioaktives Nuklid, das in ein
anderes radioaktives Nuklid zerfällt, weil jeder Zerfall erster Ordnung ist und auf seine Geschwindigkeitskonstante kaum eine äußere Bedingung Einfluss hat.
```
Reason: ", und", relative clause, "weil" and a "mit"-tail with a second relative clause in one sentence.

**F64** · Where: ch10_03.tex:318 · Severity: suggestion · Pattern: G
Now:
```tex
gelöst würde sie von der einzelnen Exponentialfunktion $Q\mathrm{e}^{-k_2t}$, so wie
```
Proposed:
```tex
ihre Lösung wäre die einzelne Exponentialfunktion $Q\mathrm{e}^{-k_2t}$, so wie
```
Reason: the passive "gelöst würde sie von" with fronted participle is stiff.

**F65** · Where: ch10_03.tex:322–323 · Severity: should-fix · Pattern: A
Now:
```tex
ist $-k_1P\mathrm{e}^{-k_1t}-k_2Q\mathrm{e}^{-k_2t}$, und die Addition von $k_2[\mathrm{B}]$ hebt
die beiden Terme mit $Q$ auf, und für die linke Seite ergibt sich
```
Proposed:
```tex
ist $-k_1P\mathrm{e}^{-k_1t}-k_2Q\mathrm{e}^{-k_2t}$. Addieren wir $k_2[\mathrm{B}]$, so heben sich
die beiden Terme mit $Q$ auf, und für die linke Seite ergibt sich
```
Reason: two ", und" in a row, the first with a nominal subject ("die Addition").

**F66** · Where: ch10_03.tex:365–366 · Severity: should-fix · Pattern: E
Now:
```tex
In diesem Augenblick beträgt der Anteil des Technetium-99m, bezogen auf die anfängliche Menge
an Molybdän-99, \val{s103-bmax} (Abbildung~\ref{fig-ch10-seq-chain}a), wenn jeder Zerfall von Molybdän-99 es liefert.
```
Proposed:
```tex
Liefert jeder Zerfall von Molybdän-99 Technetium-99m, so beträgt dessen Anteil in diesem Augenblick,
bezogen auf die anfängliche Menge an Molybdän-99, \val{s103-bmax} (Abbildung~\ref{fig-ch10-seq-chain}a).
```
Reason: the condition comes last, after the value, and its "es" is far from its referent.

**F67** · Where: ch10_03.tex:377–378 · Severity: should-fix · Pattern: B
Now:
```tex
nennen ihn den \term{geschwindigkeitsbestimmenden Schritt} (engl. \engl{\textit{rate-determining step}}),
ein Name, der hier für aufeinanderfolgende irreversible Schritte erster Ordnung gerechtfertigt ist.
```
Proposed:
```tex
nennen ihn den \term{geschwindigkeitsbestimmenden Schritt} (engl. \engl{\textit{rate-determining step}}).
Für aufeinanderfolgende irreversible Schritte erster Ordnung ist dieser Name hier gerechtfertigt.
```
Reason: ", ein Name, der" is a trailing apposition (role file example).

### ch10_03.tex, Aus der Praxis

**F68** · Where: ch10_03.tex:388–390 · Severity: should-fix · Pattern: C
Now:
```tex
aber nicht alle Zerfälle von Molybdän-99 liefern Technetium-99m, das seinerseits zu Technetium-99
zerfällt, dessen Halbwertszeit von ${\val{s103-99-th-m}\times10^{\val{s103-99-th-e}}}$ Jahren es
hier praktisch stabil macht.
```
Proposed:
```tex
aber nicht alle Zerfälle von Molybdän-99 liefern Technetium-99m. Dieses zerfällt seinerseits zu
Technetium-99, das mit einer Halbwertszeit von ${\val{s103-99-th-m}\times10^{\val{s103-99-th-e}}}$ Jahren
hier praktisch stabil ist.
```
Reason: nested "das …, dessen … es" over three nuclides.

**F69** · Where: ch10_03.tex:400–401 · Severity: should-fix · Pattern: B
Now:
```tex
Menge dem langsamen Abfall des Mutternuklids in einem nahezu festen Verhältnis, dem Anteil der
Zerfälle, die es liefern, mal $k_1/(k_2-k_1)=\val{s103-ratio-inf}$, und die beiden Kurven in
```
Proposed:
```tex
Menge dem langsamen Abfall des Mutternuklids in einem nahezu festen Verhältnis. Dieses Verhältnis ist
gleich dem Anteil der Zerfälle, die Technetium-99m liefern, mal $k_1/(k_2-k_1)=\val{s103-ratio-inf}$, und die beiden Kurven in
```
Reason: a dative apposition containing a formula, then ", und"; "es" has no clear referent.

**F70** · Where: ch10_03.tex:499 · Severity: should-fix · Pattern: B
Now:
```tex
Gleichungen ist, hier der Lebensdauer von Technetium-99m, $1/k_2=\SI{\val{s103-eu-inv-k2}}{\hour}$.
```
Proposed:
```tex
Gleichungen ist, hier der Lebensdauer $1/k_2=\SI{\val{s103-eu-inv-k2}}{\hour}$ von Technetium-99m.
```
Reason: OS's P4 pattern: the formula names "der Lebensdauer", not Technetium-99m.

**F71** · Where: ch10_03.tex:510 · Severity: suggestion · Pattern: B
Now:
```tex
ist schon der zweite Wert negativ, $\val{s103-eu-mid2}$, obwohl
```
Proposed:
```tex
ist schon der zweite Wert mit $\val{s103-eu-mid2}$ negativ, obwohl
```
Reason: the value trails after the predicate.

### ch10_03_practice.tex

**F72** · Where: ch10_03_practice.tex:10–12 · Severity: suggestion · Pattern: D
Now:
```tex
reiner $\beta$-Lactose bei \SI{\val{s103-lac-tC}}{\degreeCelsius} angesetzt, wo
$\khin+\krueck=\val{s103-lac-ksum}\ \mathrm{h^{-1}}$ ist und der Gleichgewichtsanteil von $\beta$
bei \val{s103-lac-feq} liegt.
```
Proposed:
```tex
reiner $\beta$-Lactose bei \SI{\val{s103-lac-tC}}{\degreeCelsius} angesetzt. Bei dieser Temperatur ist
$\khin+\krueck=\val{s103-lac-ksum}\ \mathrm{h^{-1}}$, und der Gleichgewichtsanteil von $\beta$
liegt bei \val{s103-lac-feq}.
```
Reason: "bei 25 °C …, wo" renders "at 25 °C, where".

**F73** · Where: ch10_03_practice.tex:52–57 · Severity: should-fix · Pattern: E
Now:
```tex
\challengeitem{chl-ch10-seq-water}{(a) Schreiben Sie für eine Elementarreaktion
$\mathrm{A}\rightleftharpoons\mathrm{B}+\mathrm{C}$, mit der Geschwindigkeit $\khin[\mathrm{A}]$ der
Hinreaktion und der Geschwindigkeit $\krueck[\mathrm{B}][\mathrm{C}]$ der Rückreaktion,
$[\mathrm{A}]=[\mathrm{A}]_\mathrm{eq}+u$, $[\mathrm{B}]=[\mathrm{B}]_\mathrm{eq}-u$ und
```
Proposed:
```tex
\challengeitem{chl-ch10-seq-water}{(a) Eine Elementarreaktion
$\mathrm{A}\rightleftharpoons\mathrm{B}+\mathrm{C}$ habe die Geschwindigkeit $\khin[\mathrm{A}]$ der
Hinreaktion und die Geschwindigkeit $\krueck[\mathrm{B}][\mathrm{C}]$ der Rückreaktion. Schreiben Sie
$[\mathrm{A}]=[\mathrm{A}]_\mathrm{eq}+u$, $[\mathrm{B}]=[\mathrm{B}]_\mathrm{eq}-u$ und
```
Reason: two formulas and a "mit" phrase stand between "Schreiben Sie" and what is to be written.

**F74** · Where: ch10_03_practice.tex:64–66 · Severity: suggestion · Pattern: B
Now:
```tex
$K_\mathrm{w}=10^{-\val{s103-w-pKw}}$ als $[\mathrm{H^+}][\mathrm{OH^-}]$ in
$\mathrm{mol^2\,L^{-2}}$, was eine Näherung ist, bestimmen Sie
```
Proposed:
```tex
$K_\mathrm{w}=10^{-\val{s103-w-pKw}}$ näherungsweise als $[\mathrm{H^+}][\mathrm{OH^-}]$ in
$\mathrm{mol^2\,L^{-2}}$, bestimmen Sie
```
Reason: the trailing comment ", was eine Näherung ist," interrupts the list of instructions.

**F75** · Where: ch10_03_practice.tex:75 · Severity: should-fix · Pattern: B
Now:
```tex
der beide Schritte die Halbwertszeit von Technetium-99m haben, \SI{\val{s103-tc-th}}{\hour}.}
```
Proposed:
```tex
der beide Schritte die Halbwertszeit von Technetium-99m (\SI{\val{s103-tc-th}}{\hour}) haben.}
```
Reason: OS's Ü16.4 case: the value of the half-life stands after the verb.

### ch10_04.tex

**F76** · Where: ch10_04.tex:11–12 · Severity: suggestion · Pattern: A
Now:
```tex
Abschnitt~\ref{sec-ch10-rates} wurden auch bei mehreren Temperaturen durchgeführt, und die
Geschwindigkeitskonstante bei \SI{\val{s104-b-Thi}}{\kelvin} ist
```
Proposed:
```tex
Abschnitt~\ref{sec-ch10-rates} wurden auch bei mehreren Temperaturen durchgeführt. Die
Geschwindigkeitskonstante bei \SI{\val{s104-b-Thi}}{\kelvin} ist
```
Reason: the finding is a new statement with its own "obwohl" clause; one sentence of 55 words.

**F77** · Where: ch10_04.tex:18 · Severity: suggestion · Pattern: B
Now:
```tex
Energie knüpft, die Höhe einer Barriere zwischen Reaktanten und Produkten.
```
Proposed:
```tex
Energie knüpft: die Höhe einer Barriere zwischen Reaktanten und Produkten.
```
Reason: the apposition follows the verb (§3c); a colon shows it as the explanation.

**F78** · Where: ch10_04.tex:37–38 · Severity: suggestion · Pattern: B
Now:
```tex
mit zwei Parametern, der \term{Aktivierungsenergie} $E_\mathrm{a}$, einer Energie pro Mol
Formelumsatz, meist in $\mathrm{kJ\,mol^{-1}}$ angegeben, und dem \term{präexponentiellen Faktor}
```
Proposed:
```tex
mit zwei Parametern: der \term{Aktivierungsenergie} $E_\mathrm{a}$ (einer Energie pro Mol
Formelumsatz, meist in $\mathrm{kJ\,mol^{-1}}$ angegeben) und dem \term{präexponentiellen Faktor}
```
Reason: four stacked dative appositions; the reader loses which is a parameter.

**F79** · Where: ch10_04.tex:49–50 · Severity: should-fix · Pattern: B
Now:
```tex
Exponentialfaktor gegen 1 und $k$ gegen $A$, die Geschwindigkeitskonstante, die die Reaktion
hätte, wenn die Barriere überhaupt keine Rolle spielte.
```
Proposed:
```tex
Exponentialfaktor gegen 1 und $k$ gegen $A$. Das ist die Geschwindigkeitskonstante, welche die Reaktion
hätte, wenn die Barriere überhaupt keine Rolle spielte.
```
Reason: trailing apposition with "die die" at the end of a three-part sentence.

**F80** · Where: ch10_04.tex:105–106 · Severity: suggestion · Pattern: B
Now:
```tex
$\ln k=\val{s104-r-y1}$ bei \val{s104-r-x1} und durch $\val{s104-r-y2}$ bei \val{s104-r-x2}, ein
Abfall um \val{s104-r-dy-mag} auf einer Strecke von \val{s104-r-dx}.
```
Proposed:
```tex
$\ln k=\val{s104-r-y1}$ bei \val{s104-r-x1} und durch $\val{s104-r-y2}$ bei \val{s104-r-x2}; das ist ein
Abfall um \val{s104-r-dy-mag} auf einer Strecke von \val{s104-r-dx}.
```
Reason: ", ein Abfall um" is a trailing apposition after four values.

**F81** · Where: ch10_04.tex:182–185 · Severity: should-fix · Pattern: E
Now:
```tex
\step{Vorgehen} Gleichung~\ref{eq-ch10-arr-two} nach $E_\mathrm{a}/R$ auflösen, dann
Gl.~\ref{eq-ch10-arr-arrhenius} nach $A=k/\exp(-E_\mathrm{a}/(RT))$ ${}=k\exp(E_\mathrm{a}/(RT))$,
denn durch $\mathrm{e}^{-x}$ zu teilen heißt, mit $\mathrm{e}^{x}$ zu multiplizieren, und einen der
beiden Punkte einsetzen.
```
Proposed:
```tex
\step{Vorgehen} Gleichung~\ref{eq-ch10-arr-two} nach $E_\mathrm{a}/R$ auflösen, dann
Gl.~\ref{eq-ch10-arr-arrhenius} nach $A$ auflösen, $A=k/\exp(-E_\mathrm{a}/(RT))$ ${}=k\exp(E_\mathrm{a}/(RT))$
(durch $\mathrm{e}^{-x}$ zu teilen heißt, mit $\mathrm{e}^{x}$ zu multiplizieren), und einen der
beiden Punkte einsetzen.
```
Reason: "nach A = …" without its verb, and the "denn" clause splits the instruction list.

**F82** · Where: ch10_04.tex:206–208 · Severity: suggestion · Pattern: B
Now:
```tex
Unsicherheiten der beiden Geschwindigkeitskonstanten, \val{s104-w-u1}\,\% und \val{s104-w-u2}\,\%,
können
```
Proposed:
```tex
Unsicherheiten von \val{s104-w-u1}\,\% und \val{s104-w-u2}\,\% der beiden Geschwindigkeitskonstanten
können
```
Reason: comma apposition of values (§3c); "von …" at the noun reads directly.

**F83** · Where: ch10_04.tex:268–271 · Severity: should-fix · Pattern: B
Now:
```tex
Barriere zu den Produkten rechts. Die Aktivierungsenergie der Hinreaktion, $\Eahin$, ist
ungefähr die Höhe dieses Maximums über den Reaktanten, pro Mol, und die der Rückreaktion,
$\Earueck$, seine Höhe über den Produkten. Ihre Differenz ist die Energie, um die die Produkte
höher liegen als die Reaktanten, die Reaktionsenergie.
```
Proposed:
```tex
Barriere zu den Produkten rechts. Die Aktivierungsenergie $\Eahin$ der Hinreaktion ist, pro Mol
gerechnet, ungefähr die Höhe dieses Maximums über den Reaktanten, die Aktivierungsenergie
$\Earueck$ der Rückreaktion seine Höhe über den Produkten. Ihre Differenz ist die Reaktionsenergie,
also der Betrag, um den die Produkte höher liegen als die Reaktanten.
```
Reason: symbols after the wrong noun (P4), a dangling "pro Mol", and the term arriving last after "um die die".

**F84** · Where: ch10_04.tex:287–289 · Severity: should-fix · Pattern: D
Now:
```tex
Wir nehmen einen einzelnen umkehrbaren Schritt zwischen idealen Gasen an, beide
Geschwindigkeitskonstanten in Konzentrationseinheiten und jede Aktivierungsenergie durch
Gl.~\ref{eq-ch10-arr-ea} definiert.
```
Proposed:
```tex
Wir nehmen einen einzelnen umkehrbaren Schritt zwischen idealen Gasen an. Beide
Geschwindigkeitskonstanten sind in Konzentrationseinheiten angegeben, und jede Aktivierungsenergie ist durch
Gl.~\ref{eq-ch10-arr-ea} definiert.
```
Reason: the verbless absolute construction copies "with both rate constants in …".

**F85** · Where: ch10_04.tex:446–447 · Severity: suggestion · Pattern: B
Now:
```tex
beteiligt sind, sondern weil der präexponentielle Faktor selbst mit der Temperatur wächst, der Faktor
$T^{\val{s104-c-3p-n}}$ des Ausdrucks.
```
Proposed:
```tex
beteiligt sind, sondern weil der präexponentielle Faktor selbst mit der Temperatur wächst (der Faktor
$T^{\val{s104-c-3p-n}}$ des Ausdrucks).
```
Reason: trailing apposition after the verb of the "weil" clause.

**F86** · Where: ch10_04.tex:450–451 · Severity: suggestion · Pattern: C
Now:
```tex
Geschwindigkeitskonstanten addieren sich dann, und der Weg mit der höheren Barriere, in der Kälte
vernachlässigbar, gewinnt beim Erwärmen schneller an Gewicht
```
Proposed:
```tex
Geschwindigkeitskonstanten addieren sich dann. Der Weg mit der höheren Barriere ist in der Kälte
vernachlässigbar, gewinnt aber beim Erwärmen schneller an Gewicht
```
Reason: participle insertion between subject and verb inside an ", und" chain.

**F87** · Where: ch10_04.tex:459–463 · Severity: should-fix · Pattern: E
Now:
```tex
einen größeren Bereich gekrümmt verlaufen. Eine Studie fand
$E_\mathrm{a}/R=\SI{\val{s104-o-EoR1}}{\kelvin}$ zwischen \SI{\val{s104-o-T1}}{\kelvin} und
\SI{\val{s104-o-T2}}{\kelvin} und \SI{\val{s104-o-EoR2}}{\kelvin} zwischen
\SI{\val{s104-o-T2}}{\kelvin} und \SI{\val{s104-o-T3}}{\kelvin}, lokale Aktivierungsenergien von
```
Proposed:
```tex
einen größeren Bereich gekrümmt verlaufen. Eine Studie fand zwischen \SI{\val{s104-o-T1}}{\kelvin}
und \SI{\val{s104-o-T2}}{\kelvin} den Wert $E_\mathrm{a}/R=\SI{\val{s104-o-EoR1}}{\kelvin}$ und
zwischen \SI{\val{s104-o-T2}}{\kelvin} und \SI{\val{s104-o-T3}}{\kelvin} den Wert
\SI{\val{s104-o-EoR2}}{\kelvin}; das entspricht lokalen Aktivierungsenergien von
```
Reason: "zwischen 220 K und 300 K und 1300 K zwischen …" reads as a list of three temperatures.

**F88** · Where: ch10_04.tex:492–494 · Severity: should-fix · Pattern: C
Now:
```tex
Geschwindigkeitskonstante. Sie rechnen mit $k$ als Funktion der Temperatur, entnommen aus empfohlenen
Ausdrücken wie diesen, in denen andere Messreihen zusammengefasst sind, und werten es bei der
Temperatur jedes einzelnen Luftpakets aus.
```
Proposed:
```tex
Geschwindigkeitskonstante. Sie entnehmen $k$ als Funktion der Temperatur empfohlenen Ausdrücken wie
diesen, in denen andere Messreihen zusammengefasst sind, und werten es bei der Temperatur jedes
einzelnen Luftpakets aus.
```
Reason: a participle tail with a relative clause separates "rechnen mit k" from "werten es aus".

### ch10_04_practice.tex and ch10_04_solutions.tex

**F89** · Where: ch10_04_practice.tex:84–86 · Severity: suggestion · Pattern: B
Now:
```tex
und den Mittelwert der sechs Werte an, und vergleichen Sie sie mit der Anpassung durch alle
\val{s104-b-n} Punkte von Abbildung~\ref{fig-ch10-arr-plot},
\SI{\val{s104-f-Ea}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
und den Mittelwert der sechs Werte an, und vergleichen Sie sie mit den
\SI{\val{s104-f-Ea}}{\kilo\joule\per\mole} der Anpassung durch alle \val{s104-b-n} Punkte von
Abbildung~\ref{fig-ch10-arr-plot}.
```
Reason: the value trails after the figure reference (§3c).

**F90** · Where: ch10_04_solutions.tex:23–26 · Severity: suggestion · Pattern: B
Now:
```tex
Beide Werte stimmen mit der Anpassung durch
alle \val{s104-b-n} Punkte von Abbildung~\ref{fig-ch10-arr-plot} überein,
\SI{\val{s104-f-Ea}}{\kilo\joule\per\mole} und
$\val{s104-f-A}\times10^{\val{s104-f-A-exp}}\ \kcm$.}
```
Proposed:
```tex
Beide Werte stimmen mit der Anpassung durch
alle \val{s104-b-n} Punkte von Abbildung~\ref{fig-ch10-arr-plot} überein
(\SI{\val{s104-f-Ea}}{\kilo\joule\per\mole} und
$\val{s104-f-A}\times10^{\val{s104-f-A-exp}}\ \kcm$).}
```
Reason: the values hang after the separable verb "überein".

**F91** · Where: ch10_04_solutions.tex:48–50 · Severity: suggestion · Pattern: G
Now:
```tex
Nach Umrechnung der Kilojoule in Joule ergibt die Division von
\SI{\val{s104-n5-Eaf}}{\kilo\joule\per\mole} durch $R=\SI{\val{s104-R}}{\joule\per\kelvin\per\mole}$
den Wert
```
Proposed:
```tex
Rechnen wir die Kilojoule in Joule um und teilen
\SI{\val{s104-n5-Eaf}}{\kilo\joule\per\mole} durch $R=\SI{\val{s104-R}}{\joule\per\kelvin\per\mole}$,
so ergibt sich
```
Reason: "Nach Umrechnung … ergibt die Division" is nominal style.

### ch10_05.tex

**F92** · Where: ch10_05.tex:47–48 · Severity: suggestion · Pattern: A
Now:
```tex
wir die Zwischenprodukte beseitigen, deren Konzentrationen selten gemessen werden, und in den meisten
Fällen leisten das zwei Näherungen.
```
Proposed:
```tex
wir die Zwischenprodukte beseitigen, deren Konzentrationen selten gemessen werden. In den meisten
Fällen leisten das zwei Näherungen.
```
Reason: ", und" after a relative clause joins a new main clause.

**F93** · Where: ch10_05.tex:59–60 · Severity: suggestion · Pattern: B
Now:
```tex
Geschwindigkeitskonstante fällt jedoch mit steigender Temperatur, mit einer Aktivierungsenergie von
\SI{\val{s105-no-Ea}}{\kilo\joule\per\mole} (Abschnitt~\ref{sec-ch10-arrhenius}), und ein Mechanismus
```
Proposed:
```tex
Geschwindigkeitskonstante fällt jedoch mit steigender Temperatur; ihre Aktivierungsenergie beträgt
\SI{\val{s105-no-Ea}}{\kilo\joule\per\mole} (Abschnitt~\ref{sec-ch10-arrhenius}). Ein Mechanismus
```
Reason: "mit steigender …, mit einer …" repeats "mit" in an English tail before an ", und" chain.

**F94** · Where: ch10_05.tex:78–81 · Severity: should-fix · Pattern: B
Now:
```tex
$[\mathrm{(NO)_2}]=K_1[\mathrm{NO}]^2$. Dabei ist die Gleichgewichtskonstante $K_1$ von Schritt 1,
mit großem Buchstaben und mit Konzentrationen geschrieben wie in Abschnitt~\ref{sec-ch10-sequence},
gleich $k_1/k_{-1}$, dem Verhältnis der Geschwindigkeitskonstanten von Hin- und Rückreaktion des
```
Proposed:
```tex
$[\mathrm{(NO)_2}]=K_1[\mathrm{NO}]^2$. Die Gleichgewichtskonstante $K_1$ von Schritt 1 (mit großem
Buchstaben und, wie in Abschnitt~\ref{sec-ch10-sequence}, mit Konzentrationen geschrieben) ist dabei
gleich dem Verhältnis $k_1/k_{-1}$ der Geschwindigkeitskonstanten von Hin- und Rückreaktion des
```
Reason: "ist … gleich" spans a participle insertion, and the formula stands before the noun it names.

**F95** · Where: ch10_05.tex:136–137 · Severity: should-fix · Pattern: C
Now:
```tex
Nettoänderungsrate klein ist gegenüber den Geschwindigkeiten, mit denen das
Zwischenprodukt gebildet und zerstört wird und die sich nahezu aufheben.
```
Proposed:
```tex
Nettoänderungsrate klein ist gegenüber den Geschwindigkeiten, mit denen das
Zwischenprodukt gebildet und zerstört wird; diese beiden Geschwindigkeiten heben sich nahezu auf.
```
Reason: two relative clauses in different cases ("mit denen … und die") joined by "und".

**F96** · Where: ch10_05.tex:153–155 · Severity: should-fix · Pattern: G
Now:
```tex
$[\mathrm{I}]$. Bei zwei Zwischenprodukten gibt es zwei solche Gleichungen; ihre Addition, oder das
Auflösen der einen nach einer Unbekannten und Einsetzen des Ergebnisses in die andere, liefert jede
Konzentration.
```
Proposed:
```tex
$[\mathrm{I}]$. Bei zwei Zwischenprodukten gibt es zwei solche Gleichungen. Wir addieren sie, oder wir
lösen die eine nach einer Unbekannten auf und setzen das Ergebnis in die andere ein; so erhalten wir
jede Konzentration.
```
Reason: three nominalized operations as the subject of "liefert".

**F97** · Where: ch10_05.tex:195–196 · Severity: suggestion · Pattern: B
Now:
```tex
In der Reaktion von Wasserstoff mit Brom sind die Zwischenprodukte freie Atome, H und Br, jedes mit
einem ungepaarten Elektron, und in den meisten Schritten erzeugt ein reagierendes Atom ein anderes.
```
Proposed:
```tex
In der Reaktion von Wasserstoff mit Brom sind die Zwischenprodukte freie Atome (H und Br) mit je
einem ungepaarten Elektron. In den meisten Schritten erzeugt ein reagierendes Atom ein anderes.
```
Reason: two appositions and an ", und" chain.

**F98** · Where: ch10_05.tex:198–199 · Severity: suggestion · Pattern: F
Now:
```tex
\term{Kettenträger}. Chloratome zerstören das Ozon in der Stratosphäre über eine Kette dieser Art, in
der Cl und ClO die Kette über
```
Proposed:
```tex
\term{Kettenträger}. Chloratome zerstören das Ozon in der Stratosphäre über eine Kette dieser Art, die
Cl und ClO über
```
Reason: "eine Kette …, in der … die Kette … tragen" says "Kette" twice in one clause.

**F99** · Where: ch10_05.tex:201 · Severity: suggestion · Pattern: B
Now:
```tex
hat fünf Schritte, neu nummeriert, wie jeder Mechanismus in diesem Abschnitt,
```
Proposed:
```tex
hat fünf Schritte; wie in jedem Mechanismus dieses Abschnitts sind sie neu nummeriert:
```
Reason: participle and "wie" tail after the object.

**F100** · Where: ch10_05.tex:223–227 · Severity: should-fix · Pattern: B
Now:
```tex
Gesucht sind das Geschwindigkeitsgesetz von
$\mathrm{H_2}+\mathrm{Br_2}\rightarrow2\,\mathrm{HBr}$,
$v=\tfrac{1}{2}\,\mathrm{d}[\mathrm{HBr}]/\mathrm{d}t$, hergeleitet aus den Schritten 1--5, und seine
Konstanten bei \SI{\val{s105-T}}{\kelvin}. Empfohlene Geschwindigkeitskonstanten ergeben, in
$\kcm$, die Werte
```
Proposed:
```tex
Gesucht sind das aus den Schritten 1--5 hergeleitete Geschwindigkeitsgesetz von
$\mathrm{H_2}+\mathrm{Br_2}\rightarrow2\,\mathrm{HBr}$ mit
$v=\tfrac{1}{2}\,\mathrm{d}[\mathrm{HBr}]/\mathrm{d}t$ und seine
Konstanten bei \SI{\val{s105-T}}{\kelvin}. Die empfohlenen Geschwindigkeitskonstanten haben in
$\kcm$ die Werte
```
Reason: formula and participle appositions split the two things sought; "ergeben, in …, die Werte" is a calque.

**F101** · Where: ch10_05.tex:250–252 · Severity: should-fix · Pattern: B
Now:
```tex
wegkürzt, sodass $[\mathrm{Br}]^2=K_\mathrm{c}[\mathrm{Br_2}]$ mit $K_\mathrm{c}=k_1/k_5$ gilt, der
mit Konzentrationen geschriebenen Dissoziationskonstante von $\mathrm{Br_2}$.
```
Proposed:
```tex
wegkürzt, sodass $[\mathrm{Br}]^2=K_\mathrm{c}[\mathrm{Br_2}]$ gilt; dabei ist $K_\mathrm{c}=k_1/k_5$
die mit Konzentrationen geschriebene Dissoziationskonstante von $\mathrm{Br_2}$.
```
Reason: the dative apposition after "gilt" names a symbol buried before the verb.

**F102** · Where: ch10_05.tex:254–255 · Severity: should-fix · Pattern: E
Now:
```tex
Die H-Gleichung, wie oben die
Dimergleichung nach $[\mathrm{H}]$ aufgelöst, ergibt
```
Proposed:
```tex
Die H-Gleichung, nach $[\mathrm{H}]$
aufgelöst wie oben die Dimergleichung, ergibt
```
Reason: the order says the dimer equation was solved for [H].

**F103** · Where: ch10_05.tex:280–281 · Severity: should-fix · Pattern: B
Now:
```tex
$[\mathrm{Br}]^2/[\mathrm{Br_2}]$ gleich $K$ mal $p^\circ/(k_\mathrm{B}T)$, ein Faktor, weil aus
einem Molekül zwei werden.
```
Proposed:
```tex
$[\mathrm{Br}]^2/[\mathrm{Br_2}]$ gleich $K$ mal $p^\circ/(k_\mathrm{B}T)$; dieser Faktor tritt einmal auf, weil aus
einem Molekül zwei werden.
```
Reason: ", ein Faktor, weil" renders "one factor because"; in German it reads as "a factor".

**F104** · Where: ch10_05.tex:289–290 · Severity: suggestion · Pattern: C
Now:
```tex
$\mathrm{(L\,mol^{-1})^{1/2}\,s^{-1}}$, mit dem Umrechnungsfaktor aus
Abschnitt~\ref{sec-ch10-rates}, potenziert mit der Gesamtordnung minus eins, hier $\tfrac{1}{2}$.
```
Proposed:
```tex
$\mathrm{(L\,mol^{-1})^{1/2}\,s^{-1}}$; der Umrechnungsfaktor aus
Abschnitt~\ref{sec-ch10-rates} geht dabei in der Potenz der Gesamtordnung minus eins ein, hier $\tfrac{1}{2}$.
```
Reason: the same "mit …, potenziert mit …" tail as F11.

**F105** · Where: ch10_05.tex:356–357 · Severity: suggestion · Pattern: F
Now:
```tex
Ein Stoß mit einem Stoßpartner
aktiviert A in Schritt 1,
```
Proposed:
```tex
Ein Stoß mit M
aktiviert A in Schritt 1,
```
Reason: OS's P5 pattern ("gegen eine Gegenkraft"): "Stoß mit einem Stoßpartner".

**F106** · Where: ch10_05.tex:449–450 · Severity: suggestion · Pattern: E
Now:
```tex
ein einziges $k_2$ kann sie daher nicht alle
beschreiben.
```
Proposed:
```tex
ein einziges $k_2$ kann daher nicht alle diese
Moleküle beschreiben.
```
Reason: "sie" first refers back to "Energie", the nearest noun.

**F107** · Where: ch10_05.tex:451 · Severity: suggestion · Pattern: B
Now:
```tex
Verbreiterungsfaktor, \val{s105-n5-F} bei \SI{\val{s105-p1}}{\bar}, und gibt
```
Proposed:
```tex
Verbreiterungsfaktor (\val{s105-n5-F} bei \SI{\val{s105-p1}}{\bar}) und gibt
```
Reason: the comma apposition of a value splits the two verbs.

### ch10_05_practice.tex

**F108** · Where: ch10_05_practice.tex:53–58 · Severity: should-fix · Pattern: E
Now:
```tex
$k_0=\val{s105-p6-fac}\,k_\infty$ ist. Bestimmen Sie mit den Grenzwerten für
$\mathrm{N_2O_5}\rightarrow\mathrm{NO_2}+\mathrm{NO_3}$ in Stickstoff bei
\SI{\val{s105-T298}}{\kelvin},
$k_\infty={\val{s105-n5-kinf-m}\times10^{\val{s105-n5-kinf-e}}}\ \mathrm{s^{-1}}$ und $k_0$ gleich
${\val{s105-n5-c0-m}\times10^{\val{s105-n5-c0-e}}}$ $\kcm$ mal $[\mathrm{N_2}]$, den Stickstoffdruck,
bei dem das eintritt.}
```
Proposed:
```tex
$k_0=\val{s105-p6-fac}\,k_\infty$ ist. Für
$\mathrm{N_2O_5}\rightarrow\mathrm{NO_2}+\mathrm{NO_3}$ in Stickstoff bei
\SI{\val{s105-T298}}{\kelvin} sind die Grenzwerte
$k_\infty={\val{s105-n5-kinf-m}\times10^{\val{s105-n5-kinf-e}}}\ \mathrm{s^{-1}}$ und $k_0$ gleich
${\val{s105-n5-c0-m}\times10^{\val{s105-n5-c0-e}}}$ $\kcm$ mal $[\mathrm{N_2}]$. Bestimmen Sie damit den
Stickstoffdruck, bei dem das eintritt.}
```
Reason: the object of "Bestimmen Sie" arrives after 30 words of data.

**F109** · Where: ch10_05_practice.tex:74–77 · Severity: suggestion · Pattern: E
Now:
```tex
(c) Thermochemische Tabellen geben die Standardreaktionsenthalpie von
$\mathrm{Br_2(g)}\rightarrow2\,\mathrm{Br(g)}$, das Doppelte der Bildungsenthalpie von
$\mathrm{Br(g)}$, mit \SI{\val{s105-c1-dH5}}{\kilo\joule\per\mole} bei \SI{\val{s105-T}}{\kelvin}
```
Proposed:
```tex
(c) Die Standardreaktionsenthalpie von
$\mathrm{Br_2(g)}\rightarrow2\,\mathrm{Br(g)}$ ist das Doppelte der Bildungsenthalpie von
$\mathrm{Br(g)}$; thermochemische Tabellen geben sie mit \SI{\val{s105-c1-dH5}}{\kilo\joule\per\mole} bei \SI{\val{s105-T}}{\kelvin}
```
Reason: "geben … an" spans an apposition and four values.

### ch10_05_solutions.tex

**F110** · Where: ch10_05_solutions.tex:50–54 · Severity: should-fix · Pattern: C
Now:
```tex
(b) Eine Geschwindigkeitskonstante in $\kcm$, multipliziert mit $N_\mathrm{A}$ und geteilt durch die
Zahl der Kubikzentimeter in einem Liter, insgesamt ein Faktor
${\val{s105-conv-m}\times10^{\val{s105-conv-e}}}$, hat die Einheit $\mathrm{L\,mol^{-1}\,s^{-1}}$
(Abschnitt~\ref{sec-ch10-rates}), und die zusammengesetzte Konstante trägt die Quadratwurzel dieses
Faktors, ${\val{s105-sqconv-m}\times10^{\val{s105-sqconv-e}}}$.
```
Proposed:
```tex
(b) Multiplizieren wir eine Geschwindigkeitskonstante in $\kcm$ mit $N_\mathrm{A}$ und teilen durch die
Zahl der Kubikzentimeter in einem Liter, insgesamt also mit dem Faktor
${\val{s105-conv-m}\times10^{\val{s105-conv-e}}}$, so hat sie die Einheit $\mathrm{L\,mol^{-1}\,s^{-1}}$
(Abschnitt~\ref{sec-ch10-rates}). Die zusammengesetzte Konstante trägt die Quadratwurzel
${\val{s105-sqconv-m}\times10^{\val{s105-sqconv-e}}}$ dieses Faktors.
```
Reason: participle chain and apposition between subject and verb, then a value after its noun's verb.

**F111** · Where: ch10_05_solutions.tex:91 · Severity: should-fix · Pattern: E
Now:
```tex
gleich dem \val{s105-p6-fac}-Fachen von ${\val{s105-n5-kinf-m}\times10^{\val{s105-n5-kinf-e}}}\ \mathrm{s^{-1}}$, geteilt durch ${\val{s105-n5-c0-m}\times10^{\val{s105-n5-c0-e}}}$ $\kcm$, ist, also
```
Proposed:
```tex
gleich dem \val{s105-p6-fac}-Fachen des Quotienten aus ${\val{s105-n5-kinf-m}\times10^{\val{s105-n5-kinf-e}}}\ \mathrm{s^{-1}}$ und ${\val{s105-n5-c0-m}\times10^{\val{s105-n5-c0-e}}}$ $\kcm$ ist, also
```
Reason: ", geteilt durch …, ist," strands the verb between commas.

**F112** · Where: ch10_05_solutions.tex:99–102 · Severity: should-fix · Pattern: B
Now:
```tex
\solution{chl-ch10-mec-ea}{(a) Die Zwei-Punkt-Form der Arrhenius-Gleichung für eine Konstante $k$,
$E_\mathrm{a}=R\ln[k(T_2)/k(T_1)]/(1/T_1-1/T_2)$ mit $T_1=\SI{\val{s105-T}}{\kelvin}$ und
$T_2=\SI{\val{s105-T6}}{\kelvin}$, verwendet
```
Proposed:
```tex
\solution{chl-ch10-mec-ea}{(a) Für eine Konstante $k$ lautet die Zwei-Punkt-Form der Arrhenius-Gleichung
$E_\mathrm{a}=R\ln[k(T_2)/k(T_1)]/(1/T_1-1/T_2)$. Mit $T_1=\SI{\val{s105-T}}{\kelvin}$ und
$T_2=\SI{\val{s105-T6}}{\kelvin}$ ist
```
Reason: a formula apposition and a "mit" phrase separate subject and the weak verb "verwendet".

**F113** · Where: ch10_05_solutions.tex:117–119 · Severity: should-fix · Pattern: C
Now:
```tex
Physikalisch braucht jede Kette ein
Br-Atom, das die Hälfte der Energie kostet, die das Spalten eines $\mathrm{Br_2}$-Moleküls erfordert,
und dann die Aktivierungsenergie von Schritt 2.
```
Proposed:
```tex
Physikalisch braucht jede Kette zuerst ein
Br-Atom, das die Hälfte der Energie zum Spalten eines $\mathrm{Br_2}$-Moleküls kostet,
und dann die Aktivierungsenergie von Schritt 2.
```
Reason: after two nested relative clauses "und dann die Aktivierungsenergie" no longer finds "braucht".

**F114** · Where: ch10_05_solutions.tex:155–157 · Severity: should-fix · Pattern: B
Now:
```tex
gut innerhalb der
Zuverlässigkeit, die die Datenbewertungen für die vier Grenzwerte bei \SI{\val{s105-T298}}{\kelvin}
angeben, $\pm\val{s105-as-rello}$ bis $\pm\val{s105-as-relhi}$ in $\log_{10}k$.}
```
Proposed:
```tex
gut innerhalb der
Zuverlässigkeit von $\pm\val{s105-as-rello}$ bis $\pm\val{s105-as-relhi}$ in $\log_{10}k$, mit der die Datenbewertungen die vier Grenzwerte bei \SI{\val{s105-T298}}{\kelvin}
angeben.}
```
Reason: "die die" plus the values after the verb of the relative clause.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 5 | 7 | 12 |
| B trailing appositions, formulas or values misplaced (§3c) | 33 | 29 | 62 |
| C nested relatives, participle chains | 8 | 3 | 11 |
| D calques | 1 | 6 | 7 |
| E English information order | 10 | 5 | 15 |
| F same stem twice | 0 | 2 | 2 |
| G nominal style | 2 | 3 | 5 |
| **Total** | **59** | **55** | **114** |

Paragraphs: 289 units (prose blocks of the five sections, the opener, captions, boxes, and each practice item and
solution counted once; counted by script). 51 contain at least one should-fix: **17.6 %**. With suggestions,
88 units (30.4 %) carry a flag.

Not flagged on purpose: short "die die" relatives that read normally, "linear in" (usual in German physics), the
book's "wir"/"Sie" register, the 10.4 title, locked terms, and the many sentences that are merely phrased
differently from how I would phrase them.

## Verdict

Chapter 10 is correct, terminologically clean German. To a German professor of physical chemistry it still reads
in places like a careful translation, in about one paragraph in six. The dominant fault is English placement of
appositions, formulas and values after the verb or after the wrong noun (§3c, P4): more than half the flags. Long
", und" chains and participle insertions follow. Calques and nominal style are rare. The stiffness clusters in
the number-carrying prose of 10.1–10.3 and in the longer practice statements; the derivations, worked examples
and most solutions read naturally.

## For OS

None. Every proposed rewrite was checked against `book/src/ch10_*.tex`; each keeps all statements, conditions,
signs and numbers. Two rewrites add a single connective for clarity that the English carries by word order:
"zuerst" (F113) and "aber" (F86); "jedoch" in F4 takes the place of the original "aber".
