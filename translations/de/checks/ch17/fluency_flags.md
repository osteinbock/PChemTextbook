# Fluency flags, Chapter 17 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, `translations/de/checks/ch10/fluency_sample_os.md`; format model
  `translations/de/checks/ch10/fluency_flags.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch17_opener.tex`,
  `ch17_01.tex`, `ch17_02.tex`, `ch17_03.tex`, `ch17_01_practice.tex` … `ch17_03_practice.tex`,
  `ch17_01_solutions.tex` … `ch17_03_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\label`, `\term` and all math are kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested or ambiguous relative clauses ("die die", a pronoun readable as subject or object, a
  relative pronoun after a formula) and participle insertions; (D) calques; (E) English information order;
  (F) the same stem twice; (G) nominal style.
- Pronoun rule (v0.2): no rewrite leaves a relative pronoun that can point to two nouns or be read as subject or
  object. Where the present text has such a pronoun, the flag says so in its Reason.

## Flags

### ch17_opener.tex

**F1** · Where: ch17_opener.tex:7–9 · Severity: suggestion · Pattern: B
Now:
```tex
Die Orbitale dieser Lösung, mit
ihren Größen, ihren Formen und ihrem Spin, sind das Alphabet, in dem Chemiker jedes andere Atom und
jede Bindung beschreiben.
```
Proposed:
```tex
Die Orbitale dieser Lösung sind mit
ihren Größen, ihren Formen und ihrem Spin das Alphabet, in dem Chemiker jedes andere Atom und
jede Bindung beschreiben.
```
Reason: the inserted "mit …" phrase separates subject and verb, as in the English.

### ch17_01.tex

**F2** · Where: ch17_01.tex:5–7 · Severity: should-fix · Pattern: B
Now:
```tex
\keyidea{Die Coulomb-Anziehung gibt einem Einelektronenatom Energien, die von einer einzigen
ganzen Zahl abhängen, $E_n\propto-Z^2/n^2$, und jede Linie seines Spektrums ist die Differenz
zweier solcher Niveaus.}
```
Proposed:
```tex
\keyidea{Die Coulomb-Anziehung gibt einem Einelektronenatom Energien $E_n\propto-Z^2/n^2$, die von
einer einzigen ganzen Zahl abhängen. Jede Linie seines Spektrums ist die Differenz
zweier solcher Niveaus.}
```
Reason: the formula trails after the relative clause, and ", und jede Linie" opens a second main clause.

**F3** · Where: ch17_01.tex:9–10 · Severity: suggestion · Pattern: B
Now:
```tex
In ihr ist die Wellenzahl jeder Linie eine
Differenz zweier Terme, $1/2^2-1/n^2$, multipliziert mit einer Konstante
```
Proposed:
```tex
In ihr ist die Wellenzahl jeder Linie die
Differenz $1/2^2-1/n^2$ zweier Terme, multipliziert mit einer Konstante
```
Reason: §3c, OS's model "dem Umfang 2πr eines Rings": the formula belongs right after "Differenz".

**F4** · Where: ch17_01.tex:13–14 · Severity: suggestion · Pattern: A
Now:
```tex
Atom eine Leiter von Energien, die von einer einzigen ganzen Zahl $n$ abhängen, und jede Linie des
Spektrums ist die Differenz
```
Proposed:
```tex
Atom eine Leiter von Energien, die von einer einzigen ganzen Zahl $n$ abhängen. Jede Linie des
Spektrums ist die Differenz
```
Reason: a relative clause followed by ", und" and a new subject; two sentences read more easily.

**F5** · Where: ch17_01.tex:36–37 · Severity: suggestion · Pattern: D
Now:
```tex
Den Nullpunkt dieser Energie bildet das Elektron weit
vom Kern entfernt, und die Energie sinkt unbegrenzt, wenn sich beide nähern.
```
Proposed:
```tex
Diese Energie ist null, wenn das Elektron weit
vom Kern entfernt ist, und sie sinkt unbegrenzt, wenn sich beide nähern.
```
Reason: "the zero of this energy is the electron" rendered literally; an electron does not "form" a zero point.

**F6** · Where: ch17_01.tex:37–40 · Severity: should-fix · Pattern: B
Now:
```tex
Die Herleitung
dieses Abschnitts findet die natürliche Länge des Atoms, den Bohrschen Radius
$a_0=\SI{\val{s171-a0-pm}}{\pico\metre}$, etwa den Radius eines Wasserstoffatoms in seinem
Grundzustand; in diesem Abstand
```
Proposed:
```tex
Die Herleitung
dieses Abschnitts liefert die natürliche Länge des Atoms, den Bohrschen Radius
$a_0=\SI{\val{s171-a0-pm}}{\pico\metre}$. Das ist etwa der Radius eines Wasserstoffatoms in seinem
Grundzustand; in diesem Abstand
```
Reason: two stacked accusative appositions after the verb; "die Herleitung findet" is a calque of "finds".

**F7** · Where: ch17_01.tex:43–45 · Severity: suggestion · Pattern: D
Now:
```tex
und schreiben die Masse des
Elektrons, das sich um ihn bewegt, als $\mu$; bei festgehaltenem Kern ist sie gleich
$m_\mathrm{e}$. Ein frei beweglicher Kern verkleinert $\mu$ nur wenig, beim Wasserstoff auf die reduzierte Masse $\val{s171-muH}\,m_\mathrm{e}$, und ändert keine Gleichung,
```
Proposed:
```tex
und bezeichnen die Masse des
Elektrons, das sich um ihn bewegt, mit $\mu$; bei festgehaltenem Kern ist sie gleich
$m_\mathrm{e}$. Ein frei beweglicher Kern verkleinert $\mu$ nur wenig (beim Wasserstoff auf die reduzierte Masse $\val{s171-muH}\,m_\mathrm{e}$) und ändert keine Gleichung,
```
Reason: "schreiben … als μ" renders "write … as"; the inserted value phrase splits the two verbs of "Kern".

**F8** · Where: ch17_01.tex:52–53 · Severity: suggestion · Pattern: E
Now:
```tex
wobei $\nabla^2=\partial^2/\partial x^2+\partial^2/\partial y^2+\partial^2/\partial z^2$ ist und
der erste Term der Operator der kinetischen Energie in drei Dimensionen.
```
Proposed:
```tex
wobei $\nabla^2=\partial^2/\partial x^2+\partial^2/\partial y^2+\partial^2/\partial z^2$ ist; der erste Term
ist der Operator der kinetischen Energie in drei Dimensionen.
```
Reason: the second "wobei" clause lacks its final verb; the reader waits for it.

**F9** · Where: ch17_01.tex:75–76 · Severity: suggestion · Pattern: D
Now:
```tex
Das Umschreiben von $\nabla^2$ in Kugelkoordinaten ist eine lange Übung in der
Kettenregel, und wir geben nur das Ergebnis an; für eine Funktion
```
Proposed:
```tex
Das Umschreiben von $\nabla^2$ in Kugelkoordinaten erfordert eine lange Rechnung mit der
Kettenregel; wir geben nur das Ergebnis an. Für eine Funktion
```
Reason: "eine lange Übung in der Kettenregel" is a calque of "a long exercise in the chain rule".

**F10** · Where: ch17_01.tex:81–85 · Severity: suggestion · Pattern: A
Now:
```tex
In einem Atom mit einem zweiten
Elektron hängt die Abstoßung zwischen den beiden davon ab, wo sich beide befinden, und eine exakte
Lösung der Schrödinger-Gleichung ist nicht bekannt. Wasserstoff und die Einelektronenionen sind
daher die einzigen Atome, deren Energien exakt aus der Gleichung folgen, und ihre Lösungen sind das
Muster,
```
Proposed:
```tex
In einem Atom mit einem zweiten
Elektron hängt die Abstoßung zwischen den beiden davon ab, wo sich beide befinden; eine exakte
Lösung der Schrödinger-Gleichung ist nicht bekannt. Wasserstoff und die Einelektronenionen sind
daher die einzigen Atome, deren Energien exakt aus der Gleichung folgen. Die Lösungen dieser Atome sind das
Muster,
```
Reason: two ", und" chains in a row; "Die Lösungen dieser Atome" avoids a sentence-initial "Ihre".

**F11** · Where: ch17_01.tex:90–91 · Severity: suggestion · Pattern: D
Now:
```tex
Hamilton-Operator ein, und um sie kümmern sich die Kugelflächenfunktionen
$Y_l^{m_l}(\theta,\varphi)$ aus Abschnitt~\ref{sec-ch16-rotor}.
```
Proposed:
```tex
Hamilton-Operator ein; die Winkelabhängigkeit beschreiben die Kugelflächenfunktionen
$Y_l^{m_l}(\theta,\varphi)$ aus Abschnitt~\ref{sec-ch16-rotor}.
```
Reason: "um sie kümmern sich" renders "take care of them" and is colloquial in a textbook.

**F12** · Where: ch17_01.tex:98–99 · Severity: should-fix · Pattern: C
Now:
```tex
wobei $R_{nl}(r)$ die radiale Wellenfunktion ist, eine Funktion allein des Abstands. Sie ist nicht
die Gaskonstante, und ihre Indizes sind die beiden ganzen Zahlen, die sie kennzeichnen.
```
Proposed:
```tex
wobei $R_{nl}(r)$ die radiale Wellenfunktion ist, die allein vom Abstand abhängt. Sie ist nicht
die Gaskonstante; ihre Indizes sind die beiden ganzen Zahlen, durch die sie gekennzeichnet ist.
```
Reason: in "die sie kennzeichnen" both pronouns can be subject (numbers label it, or indices label them); plus a trailing apposition.

**F13** · Where: ch17_01.tex:102–103 · Severity: suggestion · Pattern: D
Now:
```tex
Jeder Term trägt dann denselben Faktor
$Y_l^{m_l}$, der sich wegkürzt, und übrig bleibt die \term{Radialgleichung},
```
Proposed:
```tex
Jeder Term enthält dann denselben Faktor
$Y_l^{m_l}$, der sich wegkürzt. Übrig bleibt die \term{Radialgleichung},
```
Reason: a term "enthält" a factor; "trägt" renders "carries".

**F14** · Where: ch17_01.tex:119 · Severity: should-fix · Pattern: C
Now:
```tex
positiv und steigt wie $1/r^2$, das bei kleiner werdendem $r$ schneller wächst als $1/r$.
```
Proposed:
```tex
positiv und steigt wie $1/r^2$; bei kleiner werdendem $r$ wächst dieser Term schneller als $1/r$.
```
Reason: a neuter relative pronoun pointing to a formula; the reader first looks for a neuter noun.

**F15** · Where: ch17_01.tex:125–126 · Severity: should-fix · Pattern: E
Now:
```tex
beschreibt demnach ein Teilchen, das sich entlang einer einzigen
Koordinate $r$ bewegt, in der potentiellen Energie $V_\mathrm{eff}(r)$.
```
Proposed:
```tex
beschreibt demnach ein Teilchen, das sich in der potentiellen Energie $V_\mathrm{eff}(r)$ entlang einer einzigen
Koordinate $r$ bewegt.
```
Reason: the phrase "in der potentiellen Energie …" hangs after the closed relative clause.

**F16** · Where: ch17_01.tex:127 · Severity: suggestion · Pattern: F
Now:
```tex
Schrödinger-Gleichung mit genau diesem Potential.
```
Proposed:
```tex
Schrödinger-Gleichung mit eben diesem Potential.
```
Reason: "Genau genommen … mit genau diesem" repeats the word in one sentence.

**F17** · Where: ch17_01.tex:141–142 · Severity: suggestion · Pattern: D
Now:
```tex
gegen
  den Abstand in Einheiten des Bohrschen Radius $a_0$.
```
Proposed:
```tex
aufgetragen gegen
  den Abstand in Einheiten des Bohrschen Radius $a_0$.
```
Reason: bare "gegen den Abstand" renders "versus distance"; the term base has "aufgetragen gegen".

**F18** · Where: ch17_01.tex:149–151 · Severity: should-fix · Pattern: B
Now:
```tex
$l=1$ erhält die Mulde nahe am Kern eine Wand und hat ihr Minimum,
\SI{\val{s171-f1-min1}}{\electronvolt}, bei $r=2a_0$, während das Minimum für $l=2$ flacher ist,
\SI{\val{s171-f1-min2}}{\electronvolt}, und noch weiter außen liegt.
```
Proposed:
```tex
$l=1$ erhält die Mulde nahe am Kern eine Wand; ihr Minimum von
\SI{\val{s171-f1-min1}}{\electronvolt} liegt bei $r=2a_0$. Für $l=2$ ist das Minimum mit
\SI{\val{s171-f1-min2}}{\electronvolt} flacher und liegt noch weiter außen.
```
Reason: two values in commas, the second after "flacher ist", where German expects the next verb.

**F19** · Where: ch17_01.tex:160–162 · Severity: should-fix · Pattern: C
Now:
```tex
${}=\mathrm{d}^2R/\mathrm{d}r^2+(2/r)\,\mathrm{d}R/\mathrm{d}r$, dessen zweiter Teil ebenfalls
abklingt, und die Radialgleichung nähert sich
$-(\hbar^2/(2\mu))\,\mathrm{d}^2R/\mathrm{d}r^2=ER$.
```
Proposed:
```tex
${}=\mathrm{d}^2R/\mathrm{d}r^2+(2/r)\,\mathrm{d}R/\mathrm{d}r$. Auch der zweite Teil dieses Ausdrucks
klingt ab, und die Radialgleichung nähert sich der Form
$-(\hbar^2/(2\mu))\,\mathrm{d}^2R/\mathrm{d}r^2=ER$.
```
Reason: "dessen" after a formula has no visible noun; "nähert sich [Gleichung]" needs "der Form".

**F20** · Where: ch17_01.tex:169–170 · Severity: should-fix · Pattern: E
Now:
```tex
Wir setzen das Coulomb-Potential von Gl.~\ref{eq-ch17-hyd-coulomb} voraus, ein Teilchen der Masse
$\mu$ und $l=0$, sodass
```
Proposed:
```tex
Wir setzen das Coulomb-Potential von Gl.~\ref{eq-ch17-hyd-coulomb}, ein Teilchen der Masse
$\mu$ und $l=0$ voraus, sodass
```
Reason: two of the three objects of "voraussetzen" stand after the verb particle, English order.

**F21** · Where: ch17_01.tex:182–183 · Severity: suggestion · Pattern: D
Now:
```tex
Die Produktregel aus Abschnitt~\ref{sec-ch00-calculus} leitet nacheinander den Faktor $-r^2/a$ und
die Exponentialfunktion ab und addiert die beiden Ergebnisse,
```
Proposed:
```tex
Nach der Produktregel aus Abschnitt~\ref{sec-ch00-calculus} leiten wir nacheinander den Faktor $-r^2/a$ und
die Exponentialfunktion ab und addieren die beiden Ergebnisse,
```
Reason: a rule does not differentiate; "the product rule differentiates" is English personification.

**F22** · Where: ch17_01.tex:216–217 · Severity: suggestion · Pattern: D
Now:
```tex
und $e^2/(\varepsilon_0a)$ ergibt sich in
$\mathrm{C^2}/(\mathrm{C^2\,J^{-1}\,m^{-1}}\times\mathrm{m})=\mathrm{J}$, einer Energie.
```
Proposed:
```tex
und $e^2/(\varepsilon_0a)$ hat die Einheit
$\mathrm{C^2}/(\mathrm{C^2\,J^{-1}\,m^{-1}}\times\mathrm{m})=\mathrm{J}$, also die einer Energie.
```
Reason: "ergibt sich in [Einheit]" renders "comes out in"; the dative apposition dangles.

**F23** · Where: ch17_01.tex:235 · Severity: suggestion · Pattern: D
Now:
```tex
wobei der letzte Schritt mit $hc$ multipliziert und durch $hc$ teilt.
```
Proposed:
```tex
wobei wir im letzten Schritt mit $hc$ multipliziert und durch $hc$ geteilt haben.
```
Reason: "the last step multiplies" is English personification.

**F24** · Where: ch17_01.tex:240–243 · Severity: should-fix · Pattern: B
Now:
```tex
ist eine Wellenzahl, \val{s171-Rinf-cm}~$\mathrm{cm^{-1}}$. Der Grundzustand des Wasserstoffs mit
festgehaltenem Kern liegt demnach bei $-hcR_\infty=\SI{\val{s171-E1-fixed}}{\electronvolt}$, einer
Energie, die aus nichts als der Masse und der Ladung des Elektrons, der Planck-Konstante, der
elektrischen Feldkonstante und der Lichtgeschwindigkeit besteht.
```
Proposed:
```tex
ist eine Wellenzahl; sie beträgt \val{s171-Rinf-cm}~$\mathrm{cm^{-1}}$. Der Grundzustand des Wasserstoffs mit
festgehaltenem Kern liegt demnach bei $-hcR_\infty=\SI{\val{s171-E1-fixed}}{\electronvolt}$. Diese
Energie besteht aus nichts als der Masse und der Ladung des Elektrons, der Planck-Konstante, der
elektrischen Feldkonstante und der Lichtgeschwindigkeit.
```
Reason: a value apposition and ", einer Energie, die …" (the pattern OS marked at the Rydberg constant).

**F25** · Where: ch17_01.tex:258–259 · Severity: should-fix · Pattern: C
Now:
```tex
sodass
$a=4\pi\varepsilon_0\hbar^2/(\mu Ze^2)$ ist, die Länge, die auch die Herleitung gefunden hat.
```
Proposed:
```tex
sodass
$a=4\pi\varepsilon_0\hbar^2/(\mu Ze^2)$ ist. Das ist dieselbe Länge wie in der Herleitung.
```
Reason: "die Länge, die auch die Herleitung gefunden hat": "die" can be subject or object (both feminine); trailing apposition.

**F26** · Where: ch17_01.tex:264–265 · Severity: should-fix · Pattern: C
Now:
```tex
Über den Grundzustand hinaus findet eine vollständige Behandlung der Radialgleichung, die wir nicht
wiedergeben, annehmbare Lösungen nur für die Energien
```
Proposed:
```tex
Eine vollständige Behandlung der Radialgleichung (hier nicht wiedergegeben) ergibt über den Grundzustand
hinaus annehmbare Lösungen nur für die Energien
```
Reason: "die wir nicht wiedergeben" can point to "Behandlung" or "Radialgleichung"; "findet" renders "finds".

**F27** · Where: ch17_01.tex:279–281 · Severity: suggestion · Pattern: D
Now:
```tex
Das ist eine besondere
Eigenschaft des $1/r$-Potentials, und sie erlaubt es mehreren Winkelzuständen, sich jeden Wert von
$n$ zu teilen, wie Abschnitt~\ref{sec-ch17-orbitals} abzählt.
```
Proposed:
```tex
Das ist eine besondere
Eigenschaft des $1/r$-Potentials. Durch sie gehören zu jedem Wert von $n$ mehrere
Winkelzustände; Abschnitt~\ref{sec-ch17-orbitals} zählt diese Zustände ab.
```
Reason: "sich jeden Wert von n teilen" and "wie Abschnitt … abzählt" render "share" and "as Section … counts".

**F28** · Where: ch17_01.tex:290–296 · Severity: should-fix · Pattern: B
Now:
```tex
Der Betrag der Coulomb-Energie im Abstand $a_0$ ist eine natürliche Energieeinheit für Elektronen in
Atomen, das \term{Hartree},
\begin{eqchain*}
  E_\mathrm{h}&=\frac{e^2}{4\pi\varepsilon_0a_0}=2hcR_\infty\eqbreak
  &=\SI{\val{s171-Eh-eV}}{\electronvolt},
\end{eqchain*}
doppelt so groß wie der Betrag der Grundzustandsenergie
```
Proposed:
```tex
Der Betrag der Coulomb-Energie im Abstand $a_0$ ist eine natürliche Energieeinheit für Elektronen in
Atomen. Diese Einheit heißt \term{Hartree},
\begin{eqchain*}
  E_\mathrm{h}&=\frac{e^2}{4\pi\varepsilon_0a_0}=2hcR_\infty\eqbreak
  &=\SI{\val{s171-Eh-eV}}{\electronvolt},
\end{eqchain*}
und ist doppelt so groß wie der Betrag der Grundzustandsenergie
```
Reason: after the displayed equation "doppelt so groß wie …" has no verb and no visible subject.

**F29** · Where: ch17_01.tex:303 · Severity: should-fix · Pattern: C
Now:
```tex
zeigt also, was die Rydberg-Konstante festlegt,
```
Proposed:
```tex
zeigt also, wodurch die Rydberg-Konstante festgelegt ist,
```
Reason: "was die Rydberg-Konstante festlegt" reads as "what the Rydberg constant determines"; the English says what sets it.

**F30** · Where: ch17_01.tex:306–307 · Severity: should-fix · Pattern: C
Now:
```tex
ist die kleinste Energie, die ein Elektron aus seinem
Grundzustand entfernt und es in Ruhe weit entfernt zurücklässt.
```
Proposed:
```tex
ist die kleinste Energie, die nötig ist, um ein Elektron aus seinem
Grundzustand zu entfernen und es in Ruhe weit entfernt zurückzulassen.
```
Reason: in "die ein Elektron … entfernt" the electron can be read as subject; an energy also does not "leave" anything.

**F31** · Where: ch17_01.tex:313–315 · Severity: should-fix · Pattern: C
Now:
```tex
das \val{s171-IE-DHH}-Fache der
\SI{\val{s171-DHH}}{\kilo\joule\per\mole}, die die Bindung eines Wasserstoffmoleküls spalten
(Abschnitt~\ref{sec-ch00-units}).
```
Proposed:
```tex
das \val{s171-IE-DHH}-Fache der Energie von
\SI{\val{s171-DHH}}{\kilo\joule\per\mole}, die nötig ist, um die Bindung eines Wasserstoffmoleküls zu spalten
(Abschnitt~\ref{sec-ch00-units}).
```
Reason: "die die" with a value as antecedent (OS P3); the relative clause has no noun to attach to.

**F32** · Where: ch17_01.tex:321–322 · Severity: should-fix · Pattern: B
Now:
```tex
Der Energienullpunkt ist eine Wahl, das ruhende Elektron weit vom Kern entfernt, und ein gebundenes
Elektron hat weniger Energie als dieses.
```
Proposed:
```tex
Der Energienullpunkt ist eine Wahl: das ruhende Elektron weit vom Kern. Ein gebundenes
Elektron hat weniger Energie als dieses.
```
Reason: the nominative apposition between commas, then ", und", reads like an English list.

**F33** · Where: ch17_01.tex:346–347 · Severity: suggestion · Pattern: B
Now:
```tex
$\lambda=36/(5R_\mathrm{H})=\SI{\val{s171-ha-f3}}{\nano\metre}$, der Wert, mit dem dieser Abschnitt
begann.
```
Proposed:
```tex
$\lambda=36/(5R_\mathrm{H})=\SI{\val{s171-ha-f3}}{\nano\metre}$. Mit diesem Wert hat der Abschnitt
begonnen.
```
Reason: trailing ", der Wert, mit dem …" apposition.

**F34** · Where: ch17_01.tex:351–353 · Severity: should-fix · Pattern: A
Now:
```tex
Innerhalb jeder Serie drängen sich die Linien mit wachsendem $n_2$ zusammen,
weil die oberen Niveaus nach null hin zusammenrücken, und sie nähern sich der Seriengrenze aus
Abschnitt~\ref{sec-ch13-discrete}.
```
Proposed:
```tex
Innerhalb jeder Serie drängen sich die Linien mit wachsendem $n_2$ zusammen,
weil die oberen Niveaus nach null hin zusammenrücken. Dabei nähern sich die Linien der Seriengrenze aus
Abschnitt~\ref{sec-ch13-discrete}.
```
Reason: after the "weil" clause, "und sie nähern sich" first points to the levels; the English means the lines.

**F35** · Where: ch17_01.tex:358–360 · Severity: suggestion · Pattern: B
Now:
```tex
und enden im Vakuum bei
\SI{\val{s171-lim-ba1}}{\nano\metre}, und die ersten \val{s171-f2-nvis-w} von ihnen liegen im
sichtbaren Bereich, \val{s171-vis-lo}--\SI{\val{s171-vis-hi}}{\nano\metre}.
```
Proposed:
```tex
und enden im Vakuum bei
\SI{\val{s171-lim-ba1}}{\nano\metre}. Die ersten \val{s171-f2-nvis-w} von ihnen liegen im
sichtbaren Bereich (\val{s171-vis-lo}--\SI{\val{s171-vis-hi}}{\nano\metre}).
```
Reason: a ", und" chain that ends in a value apposition.

**F36** · Where: ch17_01.tex:365–366 · Severity: suggestion · Pattern: B
Now:
```tex
weil der erste Schritt,
\SI{\val{s171-E2-E1}}{\electronvolt}, etwa das \val{s171-E21-kT}-Fache der thermischen Energie
```
Proposed:
```tex
weil der erste Schritt mit
\SI{\val{s171-E2-E1}}{\electronvolt} etwa das \val{s171-E21-kT}-Fache der thermischen Energie
```
Reason: value apposition between subject and its long predicate.

**F37** · Where: ch17_01.tex:368–369 · Severity: should-fix · Pattern: B
Now:
```tex
absorbiert demnach nur die Linien, die bei $n=1$ beginnen, die ultravioletten Lyman-Linien, und
lässt sichtbares Licht durch.
```
Proposed:
```tex
absorbiert demnach nur die ultravioletten Lyman-Linien, die bei $n=1$ beginnen, und
lässt sichtbares Licht durch.
```
Reason: apposition after the relative clause; "und lässt" then has to find its subject three phrases back.

**F38** · Where: ch17_01.tex:393–394 · Severity: should-fix · Pattern: C
Now:
```tex
Außerdem liegt die additive Konstante, die die Niveaus jenes Abschnitts
offenließen, nun bei null fest, der Energie des ruhenden Elektrons weit vom Kern.
```
Proposed:
```tex
Außerdem liegt die additive Konstante, die bei den Niveaus jenes Abschnitts
offenblieb, nun fest: bei null, der Energie des ruhenden Elektrons weit vom Kern.
```
Reason: "die die" (OS P3); the reader resolves it only at the plural verb "offenließen".

**F39** · Where: ch17_01.tex:425–426 · Severity: should-fix · Pattern: B
Now:
```tex
Jede berechnete Wellenlänge ist länger als die gemessene, um
\val{s171-tab-dmin} bis \val{s171-tab-dmax} Hunderttausendstel;
```
Proposed:
```tex
Jede berechnete Wellenlänge ist um
\val{s171-tab-dmin} bis \val{s171-tab-dmax} Hunderttausendstel länger als die gemessene;
```
Reason: the amount "um …" trails after the comparison, English order.

**F40** · Where: ch17_01.tex:427–428 · Severity: should-fix · Pattern: D
Now:
```tex
Die Ionisierungsenergie, verglichen in
Wellenzahlen, für die mehr Stellen verfügbar sind, zeigt denselben kleinen Überschuss.
```
Proposed:
```tex
Vergleicht man die Ionisierungsenergie in
Wellenzahlen, für die mehr Stellen verfügbar sind, so zeigt sie denselben kleinen Überschuss.
```
Reason: "verglichen in" tail plus a relative clause between subject and verb.

**F41** · Where: ch17_01.tex:429–431 · Severity: suggestion · Pattern: B
Now:
```tex
und der Wert
von NIST ist \val{s171-IE-H-cm}~$\mathrm{cm^{-1}}$, um \val{s171-IE-excess5} Hunderttausendstel
größer.
```
Proposed:
```tex
und der Wert
von NIST ist mit \val{s171-IE-H-cm}~$\mathrm{cm^{-1}}$ um \val{s171-IE-excess5} Hunderttausendstel
größer.
```
Reason: ", um … größer" trails after the value like an English afterthought.

**F42** · Where: ch17_01.tex:431–433 · Severity: should-fix · Pattern: C
Now:
```tex
Die Schrödinger-Gleichung dieses Abschnitts lässt relativistische Effekte und den Spin des Elektrons
außer Acht, die das Grundniveau zusammen um \val{s171-rel5} Hunderttausendstel absenken würden, etwas
mehr als beobachtet;
```
Proposed:
```tex
Die Schrödinger-Gleichung dieses Abschnitts lässt relativistische Effekte und den Spin des Elektrons
außer Acht. Zusammen würden diese das Grundniveau um \val{s171-rel5} Hunderttausendstel absenken, etwas
mehr als beobachtet;
```
Reason: the relative "die" follows the verb particle "außer Acht", far from its two antecedents.

**F43** · Where: ch17_01.tex:440–441 · Severity: suggestion · Pattern: B
Now:
```tex
Ihre Vakuumwellenlänge, aus den
gemessenen Energieniveaus, beträgt \SI{\val{s171-ex-lam}}{\nano\metre}.
```
Proposed:
```tex
Ihre aus den
gemessenen Energieniveaus berechnete Vakuumwellenlänge beträgt \SI{\val{s171-ex-lam}}{\nano\metre}.
```
Reason: ", aus den gemessenen Energieniveaus," is an English parenthetical without a verb.

**F44** · Where: ch17_01.tex:444–445 · Severity: suggestion · Pattern: B
Now:
```tex
weil schon die energieärmste
Lyman-Linie, \SI{\val{s171-ex-lya-eV}}{\electronvolt}, im Ultravioletten liegt.
```
Proposed:
```tex
weil schon die energieärmste
Lyman-Linie mit \SI{\val{s171-ex-lya-eV}}{\electronvolt} im Ultravioletten liegt.
```
Reason: value apposition between subject and verb.

**F45** · Where: ch17_01.tex:476–477 · Severity: should-fix · Pattern: E
Now:
```tex
Ein wasserstoffähnliches Ion hat ein einziges Elektron um einen Kern der Ladung $Ze$, wie
$\mathrm{He^+}$, $\mathrm{Li^{2+}}$ und $\mathrm{Be^{3+}}$.
```
Proposed:
```tex
Ein wasserstoffähnliches Ion wie
$\mathrm{He^+}$, $\mathrm{Li^{2+}}$ oder $\mathrm{Be^{3+}}$ hat ein einziges Elektron um einen Kern der Ladung $Ze$.
```
Reason: placed after "Ladung Ze", the examples read as examples of a nucleus.

**F46** · Where: ch17_01.tex:502–503 · Severity: suggestion · Pattern: C
Now:
```tex
Das ist die Masse, die jede Gleichung des Abschnitts
von Anfang an enthalten hat.
```
Proposed:
```tex
Diese Masse steht von Anfang an in jeder Gleichung des
Abschnitts.
```
Reason: "die jede Gleichung … enthalten hat": "die" and "jede Gleichung" can each be subject.

**F47** · Where: ch17_01.tex:528–529 · Severity: suggestion · Pattern: B
Now:
```tex
auf der blauen Seite der Linie des
Wasserstoffs, ein kleiner, aber deutlicher Unterschied zwischen zwei Isotopen eines Elements.
```
Proposed:
```tex
auf der blauen Seite der Linie des
Wasserstoffs. Das ist ein kleiner, aber deutlicher Unterschied zwischen zwei Isotopen eines Elements.
```
Reason: trailing nominative apposition to a whole clause.

**F48** · Where: ch17_01.tex:532–533 · Severity: should-fix · Pattern: E
Now:
```tex
während $Z^2$ mit
den beiden reduzierten Massen \val{s171-pred-he} vorhersagt.
```
Proposed:
```tex
während $Z^2$ mit
den beiden reduzierten Massen den Wert \val{s171-pred-he} vorhersagt.
```
Reason: "den beiden reduzierten Massen 3,99…" reads as a value of the masses (§3a: a word between noun and number).

**F49** · Where: ch17_01.tex:536–537 · Severity: suggestion · Pattern: A
Now:
```tex
Relativistische Effekte würden ein solches Wachstum hervorrufen, da sich ein Elektron, das von einer größeren
Ladung gehalten wird, schneller bewegt, und sie sind wahrscheinlich die Hauptursache des Rests.
```
Proposed:
```tex
Relativistische Effekte würden ein solches Wachstum hervorrufen, da sich ein Elektron, das von einer größeren
Ladung gehalten wird, schneller bewegt. Diese Effekte sind wahrscheinlich die Hauptursache des Rests.
```
Reason: after the nested "da … das" clauses, "und sie sind" must reach back to the subject of the main clause.

### ch17_01_practice.tex

**F50** · Where: ch17_01_practice.tex:16–18 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Berechnen Sie den Bohrschen Radius aus Gl.~\ref{eq-ch17-hyd-a0}, in
Pikometern. (b) Berechnen Sie die Rydberg-Konstante aus Gl.~\ref{eq-ch17-hyd-rinf}, in
$\mathrm{cm^{-1}}$.
```
Proposed:
```tex
(a) Berechnen Sie den Bohrschen Radius in Pikometern aus
Gl.~\ref{eq-ch17-hyd-a0}. (b) Berechnen Sie die Rydberg-Konstante in $\mathrm{cm^{-1}}$ aus
Gl.~\ref{eq-ch17-hyd-rinf}.
```
Reason: ", in Pikometern" after the reference is an English tail.

**F51** · Where: ch17_01_practice.tex:24–25 · Severity: should-fix · Pattern: E
Now:
```tex
warum Wasserstoffatome in ihrem Grundzustand Licht jeder Wellenlänge absorbieren, die kürzer ist als
diese Grenze, und nicht nur bei den Wellenlängen der Lyman-Linien.
```
Proposed:
```tex
warum Wasserstoffatome in ihrem Grundzustand Licht jeder Wellenlänge unterhalb
dieser Grenze absorbieren und nicht nur bei den Wellenlängen der Lyman-Linien.
```
Reason: the relative clause follows the verb and is separated from "Wellenlänge".

**F52** · Where: ch17_01_practice.tex:28–29 · Severity: should-fix · Pattern: C
Now:
```tex
Welche Wellenlänge hat das langwelligste Licht, das das Atom
aus diesem Niveau ionisieren kann?
```
Proposed:
```tex
Welche Wellenlänge hat das langwelligste Licht, mit dem sich das Atom
aus diesem Niveau ionisieren lässt?
```
Reason: "das das": both neuter, so the atom can be read as the subject that ionizes the light.

**F53** · Where: ch17_01_practice.tex:30–33 · Severity: should-fix · Pattern: E
Now:
```tex
(a) Sagen Sie die Ionisierungsenergie des wasserstoffähnlichen
Ions $\mathrm{Li^{2+}}$ aus dem Wert von NIST für Wasserstoff, \SI{\val{s171-IE-H}}{\electronvolt},
und der $Z^2$-Skalierung von Gl.~\ref{eq-ch17-hyd-energy} voraus, und vergleichen Sie sie mit dem
von NIST empfohlenen Wert, \SI{\val{s171-p3-ie}}{\electronvolt}.
```
Proposed:
```tex
(a) Sagen Sie die Ionisierungsenergie des wasserstoffähnlichen
Ions $\mathrm{Li^{2+}}$ voraus, aus dem Wert von NIST für Wasserstoff (\SI{\val{s171-IE-H}}{\electronvolt})
und der $Z^2$-Skalierung von Gl.~\ref{eq-ch17-hyd-energy}, und vergleichen Sie sie mit dem
von NIST empfohlenen Wert von \SI{\val{s171-p3-ie}}{\electronvolt}.
```
Reason: "Sagen Sie … voraus" spans two lines and a value apposition (§2 stil_de: long Satzklammer).

**F54** · Where: ch17_01_practice.tex:34–36 · Severity: should-fix · Pattern: C
Now:
```tex
(b) Wiederholen Sie die Vorhersage für einen unendlich schweren Lithiumkern,
die größte Korrektur, die die reduzierte Masse bewirken kann, und vergleichen Sie sie mit dem Wert
von NIST.
```
Proposed:
```tex
(b) Wiederholen Sie die Vorhersage für einen unendlich schweren Lithiumkern,
also mit der größten Korrektur, die durch die reduzierte Masse möglich ist, und vergleichen Sie das Ergebnis mit dem Wert
von NIST.
```
Reason: apposition plus "die die" (both feminine; either can be subject); "sie" then has three candidates.

**F55** · Where: ch17_01_practice.tex:37–38 · Severity: suggestion · Pattern: C
Now:
```tex
Das Heliumion $\mathrm{He^+}$ hat einen Kern der Ladung
$2e$, das Alphateilchen, für das $\mu/m_\mathrm{e}=\val{s171-muHe}$ ist.
```
Proposed:
```tex
Das Heliumion $\mathrm{He^+}$ hat als Kern das Alphateilchen mit der Ladung
$2e$; für dieses Ion ist $\mu/m_\mathrm{e}=\val{s171-muHe}$.
```
Reason: "das Alphateilchen" first reads as apposition to "Ladung 2e"; "für das" can point to the ion or the particle (see "For OS").

**F56** · Where: ch17_01_practice.tex:45–46 · Severity: suggestion · Pattern: F
Now:
```tex
dass der Übergang von
$\mathrm{He^+}$ von $n=6$ nach $n=4$
```
Proposed:
```tex
dass der Übergang des Heliumions
$\mathrm{He^+}$ von $n=6$ nach $n=4$
```
Reason: "von He⁺ von n=6" puts two different "von" side by side.

**F57** · Where: ch17_01_practice.tex:47–49 · Severity: should-fix · Pattern: E
Now:
```tex
(b) Berechnen Sie beide Vakuumwellenlängen, mit
$(\mu/m_\mathrm{e})R_\infty=\text{\val{s171-RHe-cm}}~\mathrm{cm^{-1}}$ für $\mathrm{He^+}$ und
$R_\mathrm{H}=\text{\val{s171-RH-cm}}~\mathrm{cm^{-1}}$, und ihre Differenz.}
```
Proposed:
```tex
(b) Berechnen Sie mit
$(\mu/m_\mathrm{e})R_\infty=\text{\val{s171-RHe-cm}}~\mathrm{cm^{-1}}$ für $\mathrm{He^+}$ und
$R_\mathrm{H}=\text{\val{s171-RH-cm}}~\mathrm{cm^{-1}}$ beide Vakuumwellenlängen und ihre Differenz.}
```
Reason: the second object "und ihre Differenz" dangles after the "mit" phrase.

**F58** · Where: ch17_01_practice.tex:51–53 · Severity: should-fix · Pattern: E
Now:
```tex
den Abstand, bei dem das effektive Potential von
Gl.~\ref{eq-ch17-hyd-radial} sein Minimum hat, indem Sie seine Ableitung nach $r$ gleich null
setzen, und den Wert von $V_\mathrm{eff}$ dort.
```
Proposed:
```tex
den Abstand, bei dem das effektive Potential von
Gl.~\ref{eq-ch17-hyd-radial} sein Minimum hat, und den Wert von $V_\mathrm{eff}$ dort. Setzen Sie dazu die Ableitung des Potentials nach $r$ gleich
null.
```
Reason: the second object follows the "indem" clause and no longer finds "Bestimmen Sie".

**F59** · Where: ch17_01_practice.tex:72 · Severity: suggestion · Pattern: C
Now:
```tex
und bestimmen Sie aus ihrem Verhältnis und Gl.~\ref{eq-ch17-hyd-mu} das Verhältnis
```
Proposed:
```tex
und bestimmen Sie aus dem Verhältnis der beiden Ionisierungsenergien und Gl.~\ref{eq-ch17-hyd-mu} das Verhältnis
```
Reason: "ihrem" can point to "die doppelte Masse" in the same sentence; the English means the two ionization energies.

### ch17_01_solutions.tex

**F60** · Where: ch17_01_solutions.tex:7–8 · Severity: should-fix · Pattern: C
Now:
```tex
Balmer-Absorption braucht Atome in $n=2$, und die liefern Stöße in einem kalten Gas
praktisch nie.}
```
Proposed:
```tex
Balmer-Absorption braucht Atome in $n=2$, und Stöße bringen in einem kalten Gas
praktisch nie ein Atom dorthin.}
```
Reason: "die liefern Stöße" first reads as "those (atoms) supply collisions".

**F61** · Where: ch17_01_solutions.tex:21–22 · Severity: should-fix · Pattern: C
Now:
```tex
den Wert des
Textes in den vier Stellen, die Eingaben mit fünf Stellen tragen.
```
Proposed:
```tex
den Wert des
Textes in den vier Stellen, die bei Eingaben mit fünf Stellen gesichert sind.
```
Reason: "die Eingaben … tragen": "die" (digits) and "Eingaben" are both plural, so either can be subject.

**F62** · Where: ch17_01_solutions.tex:32–33 · Severity: should-fix · Pattern: C
Now:
```tex
(b) Ein Photon an der Grenze trägt $hcR_\mathrm{H}=\SI{\val{s171-p1-eV}}{\electronvolt}$, die
Energie, die das Elektron von $n=1$ auf null bringt, in Ruhe weit vom Kern entfernt.
```
Proposed:
```tex
(b) Ein Photon an der Grenze trägt $hcR_\mathrm{H}=\SI{\val{s171-p1-eV}}{\electronvolt}$. Mit
dieser Energie wird das Elektron von $n=1$ auf null gehoben, in Ruhe weit vom Kern entfernt.
```
Reason: trailing apposition; in "die das Elektron … bringt" either noun can be subject.

**F63** · Where: ch17_01_solutions.tex:47–48 · Severity: suggestion · Pattern: B
Now:
```tex
(c) Die größte Wellenlänge gehört zu einem Photon, das gerade diese Energie trägt,
$hc/\lambda=hcR_\mathrm{H}/4$; also ist
```
Proposed:
```tex
(c) Die größte Wellenlänge gehört zu einem Photon, das gerade diese Energie
$hc/\lambda=hcR_\mathrm{H}/4$ trägt; also ist
```
Reason: §3c: the formula names "diese Energie" and belongs next to it.

**F64** · Where: ch17_01_solutions.tex:62–64 · Severity: suggestion · Pattern: B
Now:
```tex
kommt bis auf
\SI{\val{s171-p3-gap}}{\electronvolt} an den Wert von NIST heran,
\SI{\val{s171-p3-ie4}}{\electronvolt}.
```
Proposed:
```tex
kommt bis auf
\SI{\val{s171-p3-gap}}{\electronvolt} an den Wert von NIST
(\SI{\val{s171-p3-ie4}}{\electronvolt}) heran.
```
Reason: the value follows the verb particle "heran" instead of its noun.

**F65** · Where: ch17_01_solutions.tex:73–75 · Severity: suggestion · Pattern: B
Now:
```tex
bei einer
Wellenlänge, die um den Faktor \val{s171-p4-ratio} kürzer ist als die der Lyman-α-Linie des
Wasserstoffs, nahezu $Z^2=4$;
```
Proposed:
```tex
bei einer
Wellenlänge, die um den Faktor \val{s171-p4-ratio} (nahezu $Z^2=4$) kürzer ist als die der Lyman-α-Linie des
Wasserstoffs;
```
Reason: "nahezu Z²=4" belongs to "Faktor", not to "Wasserstoffs".

**F66** · Where: ch17_01_solutions.tex:94–95 · Severity: suggestion · Pattern: F
Now:
```tex
$r^3$ ergibt $e^2r/(4\pi\varepsilon_0)-2\hbar^2/m_\mathrm{e}=0$, also ergibt sich mit
Gl.~\ref{eq-ch17-hyd-a0} der Abstand
```
Proposed:
```tex
$r^3$ ergibt $e^2r/(4\pi\varepsilon_0)-2\hbar^2/m_\mathrm{e}=0$; mit
Gl.~\ref{eq-ch17-hyd-a0} folgt also der Abstand
```
Reason: "ergibt …, also ergibt sich" in one sentence.

**F67** · Where: ch17_01_solutions.tex:107–108 · Severity: suggestion · Pattern: D
Now:
```tex
(b) Die Produktregel leitet nacheinander die drei Faktoren $x$, $1/r$
und $f'$ ab.
```
Proposed:
```tex
(b) Nach der Produktregel leiten wir nacheinander die drei Faktoren $x$, $1/r$
und $f'$ ab.
```
Reason: as F21; a rule does not differentiate.

**F68** · Where: ch17_01_solutions.tex:118–119 · Severity: should-fix · Pattern: C
Now:
```tex
das ist
derselbe Ausdruck, den Abschnitt~\ref{sec-ch17-hydrogen} weit vom Kern entfernt verwendet.}
```
Proposed:
```tex
das ist
derselbe Ausdruck, der in Abschnitt~\ref{sec-ch17-hydrogen} weit vom Kern entfernt verwendet wird.}
```
Reason: "den Abschnitt 17.1" reads first as article plus noun, a garden path (also F84, F104).

**F69** · Where: ch17_01_solutions.tex:165–170 · Severity: should-fix · Pattern: B
Now:
```tex
(c) Die längste
Lyman-Linie, \SI{\val{s171-c3-first1}}{\nano\metre}, ist kürzer als die Grenze der Balmer-Serie,
\SI{\val{s171-c3-lim2}}{\nano\metre}; diese beiden Serien überlappen sich also nicht. Die Grenze der
Serie, die auf $n_1=4$ endet, \SI{\val{s171-c3-lim4}}{\nano\metre}, ist kürzer als die erste Linie
der Serie, die auf $n_1=3$ endet, \SI{\val{s171-c3-first3}}{\nano\metre}; diese beiden Serien
überlappen sich also.
```
Proposed:
```tex
(c) Die längste
Lyman-Linie (\SI{\val{s171-c3-first1}}{\nano\metre}) ist kürzer als die Grenze der Balmer-Serie
(\SI{\val{s171-c3-lim2}}{\nano\metre}); diese beiden Serien überlappen sich also nicht. Die Grenze der
auf $n_1=4$ endenden Serie (\SI{\val{s171-c3-lim4}}{\nano\metre}) ist kürzer als die erste Linie
der auf $n_1=3$ endenden Serie (\SI{\val{s171-c3-first3}}{\nano\metre}); diese beiden Serien
überlappen sich also.
```
Reason: values in commas after relative clauses ("endet, 2279 nm, ist") make the reader hunt for the verb.

### ch17_02.tex

**F70** · Where: ch17_02.tex:8–10 · Severity: should-fix · Pattern: B
Now:
```tex
Trotzdem ist der Abstand zwischen Elektron und Kern, den eine Messung am häufigsten
findet, \SI{\val{s172-a0-pm}}{\pico\metre}, der Bohrsche Radius $a_0$ aus
Abschnitt~\ref{sec-ch17-hydrogen}.
```
Proposed:
```tex
Trotzdem ist der Abstand zwischen Elektron und Kern, den eine Messung am häufigsten
findet, der Bohrsche Radius $a_0$ aus
Abschnitt~\ref{sec-ch17-hydrogen} (\SI{\val{s172-a0-pm}}{\pico\metre}).
```
Reason: value and name stacked as two appositions after the relative clause.

**F71** · Where: ch17_02.tex:15–19 · Severity: should-fix · Pattern: C
Now:
```tex
Die Größen wachsen
mit dem Quadrat der Quantenzahl $n$, die die Energieniveaus aus Abschnitt~\ref{sec-ch17-hydrogen}
kennzeichnet, sodass ein Wasserstoffatom bei $n=\val{s172-n-ryd}$ einen Durchmesser von
\SI{\val{s172-ryd-d-um}}{\micro\metre} hat, etwa die halbe Länge eines Bakteriums der Art
\textit{Escherichia coli}.
```
Proposed:
```tex
Die Größen wachsen
mit dem Quadrat der Quantenzahl $n$, mit der die Energieniveaus aus Abschnitt~\ref{sec-ch17-hydrogen}
gekennzeichnet sind. Ein Wasserstoffatom hat deshalb bei $n=\val{s172-n-ryd}$ einen Durchmesser von
\SI{\val{s172-ryd-d-um}}{\micro\metre}, etwa die halbe Länge eines Bakteriums der Art
\textit{Escherichia coli}.
```
Reason: "die die" (OS P3) in a 45-word sentence with a "sodass" chain.

**F72** · Where: ch17_02.tex:20–21 · Severity: suggestion · Pattern: A
Now:
```tex
stammen dagegen aus dem Winkelteil der Wellenfunktion, und sie beschreiben, wo das Elektron
angetroffen werden kann, nicht eine Bahn, die es durchläuft.
```
Proposed:
```tex
stammen dagegen aus dem Winkelteil der Wellenfunktion. Diese Formen beschreiben, wo das Elektron
angetroffen werden kann, nicht eine Bahn, die es durchläuft.
```
Reason: after the apposition in the subject, ", und sie" has two plural candidates (Formen, Keulen).

**F73** · Where: ch17_02.tex:25–26 · Severity: suggestion · Pattern: C
Now:
```tex
Die Wellenfunktion des Grundzustands aus Abschnitt~\ref{sec-ch17-hydrogen}, normiert, wie es
Abschnitt~\ref{sec-ch14-born} verlangt, lautet
```
Proposed:
```tex
Normiert, wie es Abschnitt~\ref{sec-ch14-born} verlangt, lautet die Wellenfunktion des
Grundzustands aus Abschnitt~\ref{sec-ch17-hydrogen}
```
Reason: a participle clause between subject and verb.

**F74** · Where: ch17_02.tex:44–45 · Severity: should-fix · Pattern: B
Now:
```tex
ist eine Lage mit der Fläche der
Kugel, $4\pi r^2$, und mit dieser Dicke;
```
Proposed:
```tex
ist eine Lage mit der Fläche $4\pi r^2$ der
Kugel und mit dieser Dicke;
```
Reason: §3c, exactly OS's model "dem Umfang 2πr eines Rings".

**F75** · Where: ch17_02.tex:52–56 · Severity: should-fix · Pattern: E
Now:
```tex
Die Wahrscheinlichkeit pro Längeneinheit ist die \term{radiale Verteilungsfunktion}, die für 1s
\[
  P(r)=4\pi r^2|\psi_\mathrm{1s}|^2=\frac{4Z^3}{a_0^3}\,r^2\,\mathrm{e}^{-2Zr/a_0}
\]
lautet, sodass
```
Proposed:
```tex
Die Wahrscheinlichkeit pro Längeneinheit ist die \term{radiale Verteilungsfunktion}. Für 1s lautet sie
\[
  P(r)=4\pi r^2|\psi_\mathrm{1s}|^2=\frac{4Z^3}{a_0^3}\,r^2\,\mathrm{e}^{-2Zr/a_0},
\]
sodass
```
Reason: the verb of the relative clause stands alone after the display (§3a: no verb spanned over a display).

**F76** · Where: ch17_02.tex:58–59 · Severity: suggestion · Pattern: B
Now:
```tex
Ihre Einheit, die von
$Z^3r^2/a_0^3$, ist eine reziproke Länge,
```
Proposed:
```tex
Ihre Einheit ist wie die von
$Z^3r^2/a_0^3$ eine reziproke Länge,
```
Reason: the elliptic apposition ", die von …," reads as the start of a relative clause.

**F77** · Where: ch17_02.tex:79 · Severity: suggestion · Pattern: D
Now:
```tex
Eine Ableitung gleich null zu setzen findet jeden Punkt mit waagerechter Tangente,
```
Proposed:
```tex
Setzt man eine Ableitung gleich null, so findet man jeden Punkt mit waagerechter Tangente,
```
Reason: an infinitive as the subject of "findet" renders "setting … finds".

**F78** · Where: ch17_02.tex:86–88 · Severity: should-fix · Pattern: B
Now:
```tex
Für Wasserstoff ist der wahrscheinlichste Abstand der Bohrsche Radius,
\SI{\val{s172-a0-pm}}{\pico\metre}, und für $\mathrm{He^+}$, dessen doppelte Kernladung das Elektron
heranzieht, ist er halb so groß, \SI{\val{s172-he-rmp-pm}}{\pico\metre}.
```
Proposed:
```tex
Für Wasserstoff ist der wahrscheinlichste Abstand der Bohrsche Radius
(\SI{\val{s172-a0-pm}}{\pico\metre}). Für $\mathrm{He^+}$, dessen doppelte Kernladung das Elektron
heranzieht, ist er mit \SI{\val{s172-he-rmp-pm}}{\pico\metre} halb so groß.
```
Reason: two value appositions, the second after "halb so groß".

**F79** · Where: ch17_02.tex:90–91 · Severity: suggestion · Pattern: D
Now:
```tex
Könnten wir das Elektron in jedem von vielen
Wasserstoffatomen im Grundzustand orten,
```
Proposed:
```tex
Könnten wir das Elektron in vielen
Wasserstoffatomen im Grundzustand jeweils orten,
```
Reason: "in jedem von vielen" renders "in each of many".

**F80** · Where: ch17_02.tex:108–109 · Severity: suggestion · Pattern: B
Now:
```tex
Eine Schale der Dicke \SI{\val{s172-qe-d}}{\pico\metre} bei $r=a_0$, mit
$\Delta r=\val{s172-qe-ratio-d}\,a_0$, enthält
```
Proposed:
```tex
Eine Schale der Dicke \SI{\val{s172-qe-d}}{\pico\metre}
($\Delta r=\val{s172-qe-ratio-d}\,a_0$) bei $r=a_0$ enthält
```
Reason: ", mit Δr = …," belongs to the thickness, not after the position.

**F81** · Where: ch17_02.tex:133–135 · Severity: should-fix · Pattern: B
Now:
```tex
Die Zahl $l$ legt den Betrag des
Bahndrehimpulses fest, $[l(l+1)]^{1/2}\hbar$, und $m_l$ seine Komponente entlang der $z$-Achse,
$m_l\hbar$ (Abschnitt~\ref{sec-ch16-angmom}).
```
Proposed:
```tex
Die Zahl $l$ legt den Betrag $[l(l+1)]^{1/2}\hbar$ des
Bahndrehimpulses fest und $m_l$ seine Komponente $m_l\hbar$ entlang der $z$-Achse
(Abschnitt~\ref{sec-ch16-angmom}).
```
Reason: §3c: both formulas trail after the verb particle "fest" and after "z-Achse".

**F82** · Where: ch17_02.tex:149–150 · Severity: should-fix · Pattern: B
Now:
```tex
und insgesamt sind es
$n^2$, die Summe der ersten $n$ ungeraden Zahlen, $1+3+5+\cdots+(2n-1)$.
```
Proposed:
```tex
und insgesamt sind es
$n^2$: die Summe $1+3+5+\cdots+(2n-1)$ der ersten $n$ ungeraden Zahlen.
```
Reason: a double apposition ending in a formula; §3c places the sum next to "Summe".

**F83** · Where: ch17_02.tex:153 · Severity: suggestion · Pattern: B
Now:
```tex
ein viertes Kennzeichen, für den Spin des Elektrons, folgt in
```
Proposed:
```tex
ein viertes Kennzeichen für den Spin des Elektrons folgt in
```
Reason: the commas make "für den Spin" an English-style parenthetical.

**F84** · Where: ch17_02.tex:175–176 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Unterschale wird nach ihrem Wert von $n$ und dem Buchstaben für $l$
benannt, den Abschnitt~\ref{sec-ch16-angmom} verwendet hat, s, p, d und f für $l=0$ bis 3;
```
Proposed:
```tex
Eine Unterschale wird nach ihrem Wert von $n$ und dem Buchstaben für $l$
aus Abschnitt~\ref{sec-ch16-angmom} benannt: s, p, d und f für $l=0$ bis 3;
```
Reason: "den Abschnitt 16.2" reads as article plus noun; the letters then trail as an apposition.

**F85** · Where: ch17_02.tex:211–213 · Severity: should-fix · Pattern: G
Now:
```tex
Für ein Orbital beliebiger Form folgt die Wahrscheinlichkeit, das Elektron zwischen $r$ und
$r+\mathrm{d}r$ anzutreffen, in welcher Richtung auch immer, aus der Integration von
$|\psi|^2=R_{nl}^2|Y_l^{m_l}|^2$ über die Winkel.
```
Proposed:
```tex
Für ein Orbital beliebiger Form erhalten wir die Wahrscheinlichkeit, das Elektron in beliebiger Richtung zwischen $r$ und
$r+\mathrm{d}r$ anzutreffen, indem wir
$|\psi|^2=R_{nl}^2|Y_l^{m_l}|^2$ über die Winkel integrieren.
```
Reason: insertion ", in welcher Richtung auch immer," and the nominal "aus der Integration von".

**F86** · Where: ch17_02.tex:230–231 · Severity: suggestion · Pattern: F
Now:
```tex
Weil $R_{nl}$ wie $\rho^l$ beginnt, beginnt
$P(r)$ nahe am Kern wie $r^{2l+2}$.
```
Proposed:
```tex
Weil $R_{nl}$ wie $\rho^l$ beginnt, verläuft
$P(r)$ nahe am Kern wie $r^{2l+2}$.
```
Reason: "beginnt, beginnt" back to back.

**F87** · Where: ch17_02.tex:232–233 · Severity: suggestion · Pattern: B
Now:
```tex
aus der Umgebung des Kerns ferngehalten, eine Wirkung des Zentrifugalterms im effektiven Potential
aus Abschnitt~\ref{sec-ch17-hydrogen}.
```
Proposed:
```tex
aus der Umgebung des Kerns ferngehalten; das bewirkt der Zentrifugalterm im effektiven Potential
aus Abschnitt~\ref{sec-ch17-hydrogen}.
```
Reason: trailing apposition to a whole clause.

**F88** · Where: ch17_02.tex:237–238 · Severity: suggestion · Pattern: B
Now:
```tex
und wechselt bei $r=2a_0/Z$ das Vorzeichen, für Wasserstoff
\SI{\val{s172-node2s-pm}}{\pico\metre} vom Kern entfernt.
```
Proposed:
```tex
und wechselt bei $r=2a_0/Z$ (für Wasserstoff
\SI{\val{s172-node2s-pm}}{\pico\metre} vom Kern entfernt) das Vorzeichen.
```
Reason: the value for hydrogen belongs to "r = 2a₀/Z", not after the verb phrase.

**F89** · Where: ch17_02.tex:239–241 · Severity: should-fix · Pattern: B
Now:
```tex
Jedes reelle Orbital, etwa die von Abbildung~\ref{fig-ch17-orb-shapes}, verschwindet auf $l$ Ebenen
oder Kegeln durch den Kern, den Winkelknoten aus Abschnitt~\ref{sec-ch16-rotor}, und hat damit
$n-l-1$ Radial- und $l$ Winkelknoten, insgesamt $n-1$.
```
Proposed:
```tex
Jedes reelle Orbital, etwa die von Abbildung~\ref{fig-ch17-orb-shapes}, verschwindet auf $l$ Ebenen
oder Kegeln durch den Kern. Das sind die Winkelknoten aus Abschnitt~\ref{sec-ch16-rotor}; ein reelles Orbital hat damit
$n-l-1$ Radial- und $l$ Winkelknoten, insgesamt $n-1$.
```
Reason: an apposition in the middle and ", und hat" then reaches back past it to the subject.

**F90** · Where: ch17_02.tex:259–261 · Severity: suggestion · Pattern: B
Now:
```tex
Das kleine innere Maximum von 2s, bei
$r=\val{s172-r2s-in}\,a_0/Z$, liegt in dem Bereich, in dem sich 1s konzentriert, während sein
äußeres Maximum, bei $r=\val{s172-r2s-out}\,a_0/Z$, sogar weiter außen liegt als das von 2p.
```
Proposed:
```tex
Das kleine innere Maximum von 2s bei
$r=\val{s172-r2s-in}\,a_0/Z$ liegt in dem Bereich, in dem sich 1s konzentriert, während sein
äußeres Maximum bei $r=\val{s172-r2s-out}\,a_0/Z$ sogar weiter außen liegt als das von 2p.
```
Reason: the commas turn the positions into English parentheticals; German attaches them directly.

**F91** · Where: ch17_02.tex:309–310 · Severity: should-fix · Pattern: B
Now:
```tex
Der wahrscheinlichste Radius wächst von $a_0$ für 1s auf $4a_0$ für 2p und $9a_0$ für 3d, ein
Muster, das für jedes Orbital mit $l=n-1$ gilt.
```
Proposed:
```tex
Der wahrscheinlichste Radius wächst von $a_0$ für 1s auf $4a_0$ für 2p und $9a_0$ für 3d. Dieses
Muster gilt für jedes Orbital mit $l=n-1$.
```
Reason: the listed pattern ", ein Muster, das …" (role file: ", ein Wert, der …").

**F92** · Where: ch17_02.tex:320–323 · Severity: suggestion · Pattern: D
Now:
```tex
Er ist der Erwartungswert
$\langle r\rangle=\int_0^\infty r\,P(r)\,\mathrm{d}r$ im Sinne von
Abschnitt~\ref{sec-ch14-operators}, und
für die wasserstoffähnlichen Orbitale ergibt er sich zu
```
Proposed:
```tex
Er ist der Erwartungswert
$\langle r\rangle=\int_0^\infty r\,P(r)\,\mathrm{d}r$, wie ihn
Abschnitt~\ref{sec-ch14-operators} definiert;
für die wasserstoffähnlichen Orbitale ergibt er sich zu
```
Reason: "im Sinne von" is a listed calque (OS removed "von r" here; the calque remains).

**F93** · Where: ch17_02.tex:335–336 · Severity: suggestion · Pattern: B
Now:
```tex
sodass der mittlere
Radius von 3s, \val{s172-rm-3s}\,$a_0/Z$, das Neunfache desjenigen von 1s ist.
```
Proposed:
```tex
sodass der mittlere
Radius von 3s mit \val{s172-rm-3s}\,$a_0/Z$ das Neunfache desjenigen von 1s ist.
```
Reason: value apposition between subject and predicate.

**F94** · Where: ch17_02.tex:339–340 · Severity: suggestion · Pattern: B
Now:
```tex
Im Mittel ist ein 2s-Elektron weiter vom Kern entfernt als
ein 2p-Elektron, mit \val{s172-rm-2s} gegenüber \val{s172-rm-2p} in Einheiten von $a_0/Z$, obwohl
```
Proposed:
```tex
Im Mittel ist ein 2s-Elektron weiter vom Kern entfernt als
ein 2p-Elektron (\val{s172-rm-2s} gegenüber \val{s172-rm-2p} in Einheiten von $a_0/Z$), obwohl
```
Reason: ", mit … gegenüber …" is an English "with" tail.

**F95** · Where: ch17_02.tex:360–362 · Severity: suggestion · Pattern: B
Now:
```tex
Ein s-Orbital mit demselben $n$ ist
noch größer, mit dem mittleren Radius $3n^2a_0/2=\SI{\val{s172-ryd-s-um}}{\micro\metre}$ aus
Gl.~\ref{eq-ch17-orb-mean} und einem Durchmesser von \SI{\val{s172-ryd-sd-um}}{\micro\metre}.
```
Proposed:
```tex
Ein s-Orbital mit demselben $n$ ist
noch größer: Sein mittlerer Radius aus Gl.~\ref{eq-ch17-orb-mean} beträgt $3n^2a_0/2=\SI{\val{s172-ryd-s-um}}{\micro\metre}$,
sein Durchmesser \SI{\val{s172-ryd-sd-um}}{\micro\metre}.
```
Reason: ", mit dem mittleren Radius … und einem Durchmesser …" renders an English "with" tail.

**F96** · Where: ch17_02.tex:368–369 · Severity: suggestion · Pattern: B
Now:
```tex
Die Bindungsenergie, $Z^2hcR_\infty/n^2$ für einen schweren Kern
(Abschnitt~\ref{sec-ch17-hydrogen}), fällt ebenso schnell, wie die Größe wächst.
```
Proposed:
```tex
Die Bindungsenergie $Z^2hcR_\infty/n^2$ (für einen schweren Kern;
Abschnitt~\ref{sec-ch17-hydrogen}) fällt ebenso schnell, wie die Größe wächst.
```
Reason: a formula apposition between subject and verb.

**F97** · Where: ch17_02.tex:371–373 · Severity: should-fix · Pattern: B
Now:
```tex
während die thermische
Energie $k_\mathrm{B}T$ bei \SI{\val{s172-T298}}{\kelvin} den Wert
\SI{\val{s172-kT298-meV}}{\milli\electronvolt} hat, das \val{s172-kT-ratio}-Fache.
```
Proposed:
```tex
während die thermische
Energie $k_\mathrm{B}T$ bei \SI{\val{s172-T298}}{\kelvin} den Wert
\SI{\val{s172-kT298-meV}}{\milli\electronvolt} hat und damit \val{s172-kT-ratio}-mal so groß ist.
```
Reason: "das …-Fache" at the end has no reference; the reader must guess "of the binding energy".

**F98** · Where: ch17_02.tex:376–378 · Severity: should-fix · Pattern: A
Now:
```tex
Rydberg-Atome sind daher zerbrechlich, weil schon ein einziger Stoß oder selbst ein schwaches
elektrisches Feld das Elektron abstreift, und sie überdauern nur dort, wo Stöße selten sind, in
einem guten Vakuum oder im dünnen Gas zwischen den Sternen.
```
Proposed:
```tex
Rydberg-Atome sind daher zerbrechlich: Schon ein einziger Stoß oder selbst ein schwaches
elektrisches Feld streift das Elektron ab. Solche Atome überdauern nur dort, wo Stöße selten sind, in
einem guten Vakuum oder im dünnen Gas zwischen den Sternen.
```
Reason: "daher … weil … und sie …" stacks two causes and a new clause in 40 words.

**F99** · Where: ch17_02.tex:380–381 · Severity: suggestion · Pattern: D
Now:
```tex
und der Abstand zwischen Nachbarn schließt sich
schneller, als die Bindungsenergie schrumpft.
```
Proposed:
```tex
und der Abstand zwischen Nachbarn nimmt
schneller ab als die Bindungsenergie.
```
Reason: "der Abstand schließt sich" renders "the gap closes".

**F100** · Where: ch17_02.tex:384–386 · Severity: should-fix · Pattern: B
Now:
```tex
und die Näherung \SI{\val{s172-mw-nu-approx}}{\giga\hertz}, eine
Mikrowellenfrequenz, weit unterhalb des ultravioletten Lichts, das Wasserstoff bei Sprüngen in seinen
Grundzustand aussendet (Abschnitt~\ref{sec-ch17-hydrogen}).
```
Proposed:
```tex
und die Näherung \SI{\val{s172-mw-nu-approx}}{\giga\hertz}. Das ist eine
Mikrowellenfrequenz, weit unterhalb des ultravioletten Lichts, das Wasserstoff bei Sprüngen in seinen
Grundzustand aussendet (Abschnitt~\ref{sec-ch17-hydrogen}).
```
Reason: a chain of appositions and a relative clause after two values.

**F101** · Where: ch17_02.tex:428–430 · Severity: should-fix · Pattern: B
Now:
```tex
Die beiden anderen sind komplex, und ihre
Wahrscheinlichkeitsdichten $|\psi|^2$ enthalten nur $\sin^2\theta$, einen Ring um die $z$-Achse
statt Keulen.
```
Proposed:
```tex
Die beiden anderen sind komplex, und ihre
Wahrscheinlichkeitsdichten $|\psi|^2$ enthalten nur $\sin^2\theta$; das ergibt einen Ring um die $z$-Achse
statt Keulen.
```
Reason: "sin²θ, einen Ring" makes the factor itself a ring.

**F102** · Where: ch17_02.tex:432–433 · Severity: suggestion · Pattern: F
Now:
```tex
Die beiden komplexen Orbitale haben dieselbe Energie, und weil die Schrödinger-Gleichung linear
ist, ist jede Kombination aus ihnen wieder eine Lösung mit dieser Energie
```
Proposed:
```tex
Die beiden komplexen Orbitale haben dieselbe Energie. Weil die Schrödinger-Gleichung linear
ist, ergibt jede Kombination aus ihnen wieder eine Lösung mit dieser Energie
```
Reason: "ist, ist" back to back.

**F103** · Where: ch17_02.tex:450 · Severity: suggestion · Pattern: D
Now:
```tex
Der Faktor $1/\sqrt{2}$ hält jede normiert, weil die beiden komplexen Orbitale orthogonal sind.
```
Proposed:
```tex
Durch den Faktor $1/\sqrt{2}$ bleibt jede normiert, weil die beiden komplexen Orbitale orthogonal sind.
```
Reason: "hält … normiert" renders "keeps … normalized".

**F104** · Where: ch17_02.tex:469–470 · Severity: should-fix · Pattern: C
Now:
```tex
sind die beiden Knoten der Doppelkegel, den Abschnitt~\ref{sec-ch16-rotor} für $Y_2^0$
gefunden hat, unter \SI{\val{s172-cone-deg}}{\degree} zur $z$-Achse;
```
Proposed:
```tex
sind die beiden Knoten der Doppelkegel unter \SI{\val{s172-cone-deg}}{\degree} zur $z$-Achse, der sich in Abschnitt~\ref{sec-ch16-rotor} für $Y_2^0$
ergeben hat;
```
Reason: "den Abschnitt 16.4" reads as article plus noun; the angle then trails after the relative clause.

**F105** · Where: ch17_02.tex:482–483 · Severity: suggestion · Pattern: B
Now:
```tex
die einen
gewählten Anteil der Wahrscheinlichkeit einschließt, oft \val{s172-bs-pct}\,\%, sodass
```
Proposed:
```tex
die einen
gewählten Anteil der Wahrscheinlichkeit einschließt (oft \val{s172-bs-pct}\,\%), sodass
```
Reason: the percentage trails after the verb of the relative clause.

**F106** · Where: ch17_02.tex:486–488 · Severity: suggestion · Pattern: B
Now:
```tex
reicht sie entlang der
Keulenachse \val{s172-bs-2p}\,$a_0$ weit vom Kern, etwa \SI{\val{s172-bs-2p-pm}}{\pico\metre}, mehr
als das Doppelte des wahrscheinlichsten Radius.
```
Proposed:
```tex
reicht sie entlang der
Keulenachse \val{s172-bs-2p}\,$a_0$ (etwa \SI{\val{s172-bs-2p-pm}}{\pico\metre}) weit vom Kern, mehr
als das Doppelte des wahrscheinlichsten Radius.
```
Reason: the conversion to picometers is separated from the value it converts.

**F107** · Where: ch17_02.tex:534–536 · Severity: should-fix · Pattern: C
Now:
```tex
Wie es von einer Keule zur
anderen gelangt, ist keine Frage, die die Quantenmechanik stellen kann, weil sie dem Elektron
zwischen beiden keine Bahn zuordnet.
```
Proposed:
```tex
In der Quantenmechanik lässt sich nicht fragen, wie es von einer Keule zur
anderen gelangt, weil sie dem Elektron
zwischen beiden keine Bahn zuordnet.
```
Reason: "die die Quantenmechanik": both feminine singular, so either can be the subject (OS P3).

### ch17_02_practice.tex

**F108** · Where: ch17_02_practice.tex:46 · Severity: suggestion · Pattern: E
Now:
```tex
$\psi_{2,1,-1}-\psi_{2,1,+1}$ reell ist und eine Konstante mal $x\,\mathrm{e}^{-Zr/(2a_0)}$.
```
Proposed:
```tex
$\psi_{2,1,-1}-\psi_{2,1,+1}$ reell und gleich einer Konstante mal $x\,\mathrm{e}^{-Zr/(2a_0)}$ ist.
```
Reason: the second predicate has no verb ("ist und eine Konstante mal …").

### ch17_02_solutions.tex

**F109** · Where: ch17_02_solutions.tex:21–23 · Severity: suggestion · Pattern: B
Now:
```tex
Beide sind um den Faktor
\val{s172-p3-Z} kleiner als beim Wasserstoff, \SI{\val{s172-a0-pm}}{\pico\metre} und
\SI{\val{s172-rm1s-pm}}{\pico\metre}, weil
```
Proposed:
```tex
Beide sind um den Faktor
\val{s172-p3-Z} kleiner als beim Wasserstoff (\SI{\val{s172-a0-pm}}{\pico\metre} und
\SI{\val{s172-rm1s-pm}}{\pico\metre}), weil
```
Reason: value appositions between the comparison and the "weil" clause.

**F110** · Where: ch17_02_solutions.tex:29–30 · Severity: suggestion · Pattern: B
Now:
```tex
Die Faktoren $\rho$ und $2-\rho$ verschwinden
am Kern und am Knoten, wo $P$ selbst null ist, ein Minimum.
```
Proposed:
```tex
Die Faktoren $\rho$ und $2-\rho$ verschwinden
am Kern und am Knoten, wo $P$ selbst null ist und ein Minimum hat.
```
Reason: ", ein Minimum" at the end has no grammatical link.

**F111** · Where: ch17_02_solutions.tex:38 · Severity: suggestion · Pattern: B
Now:
```tex
das äußere Maximum ist also das höhere, um den Faktor \val{s172-pk-ratio}.
```
Proposed:
```tex
das äußere Maximum ist also um den Faktor \val{s172-pk-ratio} höher.
```
Reason: ", um den Faktor …" trails as an afterthought.

**F112** · Where: ch17_02_solutions.tex:90–92 · Severity: suggestion · Pattern: D
Now:
```tex
das
entlang $+y$ positiv ist, und Teilen jeder Kombination durch $\sqrt{2}$ statt durch 2 hält sie
normiert, wie in Gl.~\ref{eq-ch17-orb-real}.
```
Proposed:
```tex
das
entlang $+y$ positiv ist. Teilt man jede Kombination durch $\sqrt{2}$ statt durch 2, so bleibt sie
normiert, wie in Gl.~\ref{eq-ch17-orb-real}.
```
Reason: as F103, plus a nominal subject "Teilen jeder Kombination".

### ch17_03.tex

**F113** · Where: ch17_03.tex:7–8 · Severity: should-fix · Pattern: B
Now:
```tex
spaltet jedes Niveau mit $l>0$ in zwei Niveaus auf,
$j=l\pm\tfrac{1}{2}$.}
```
Proposed:
```tex
spaltet jedes Niveau mit $l>0$ in zwei Niveaus
mit $j=l\pm\tfrac{1}{2}$ auf.}
```
Reason: §3c: the formula names the two levels and trails after the verb particle.

**F114** · Where: ch17_03.tex:9–11 · Severity: should-fix · Pattern: B
Now:
```tex
Eine Natriumflamme leuchtet gelb, und ein Spektroskop zerlegt ihr Licht in zwei Linien, die
\SI{\val{s173-d-sep1}}{\nano\metre} auseinanderliegen, die doppelte D-Linie aus
Abschnitt~\ref{sec-ch13-discrete}.
```
Proposed:
```tex
Eine Natriumflamme leuchtet gelb. Ein Spektroskop zerlegt ihr Licht in die doppelte D-Linie aus
Abschnitt~\ref{sec-ch13-discrete}: zwei Linien, die
\SI{\val{s173-d-sep1}}{\nano\metre} auseinanderliegen.
```
Reason: the apposition after the relative clause; known (D-Linie) should come before new (the separation).

**F115** · Where: ch17_03.tex:40–41 · Severity: should-fix · Pattern: B
Now:
```tex
Dem Modell fehlt ein viertes Kennzeichen, für den Spin, einen Drehimpuls, den das Elektron
zusätzlich zu seiner Bahnbewegung trägt.
```
Proposed:
```tex
Dem Modell fehlt ein viertes Kennzeichen für den Spin, einen Drehimpuls, den das Elektron
zusätzlich zu seiner Bahnbewegung trägt.
```
Reason: with the first comma "für den Spin" looks parenthetical, and "einen Drehimpuls" loses its anchor.

**F116** · Where: ch17_03.tex:43–44 · Severity: suggestion · Pattern: B
Now:
```tex
jedes p-Niveau in zwei auf, beim Natrium um \SI{\val{s173-na-split3}}{\per\centi\metre} und beim
Wasserstoff um
```
Proposed:
```tex
jedes p-Niveau in zwei auf: beim Natrium um \SI{\val{s173-na-split3}}{\per\centi\metre}, beim
Wasserstoff um
```
Reason: the amounts trail after the verb particle; a colon marks them as the specification.

**F117** · Where: ch17_03.tex:49–50 · Severity: should-fix · Pattern: E
Now:
```tex
In
einem Magnetfeld der Stärke $B$ entlang der $z$-Achse, gemessen in Tesla (T), beträgt seine Energie
```
Proposed:
```tex
In
einem Magnetfeld der Stärke $B$ (gemessen in Tesla, T) entlang der $z$-Achse beträgt seine Energie
```
Reason: placed after "z-Achse", "gemessen in Tesla" first reads as a property of the axis.

**F118** · Where: ch17_03.tex:55–57 · Severity: suggestion · Pattern: B
Now:
```tex
Die Kraft auf ihn ist die negative Steigung
seiner Energie (Abschnitt~\ref{sec-ch15-oscillator}),
$-\mathrm{d}E/\mathrm{d}z=\mu_z\,\mathrm{d}B/\mathrm{d}z$.
```
Proposed:
```tex
Die Kraft auf ihn ist die negative Steigung
seiner Energie (Abschnitt~\ref{sec-ch15-oscillator}), also
$-\mathrm{d}E/\mathrm{d}z=\mu_z\,\mathrm{d}B/\mathrm{d}z$.
```
Reason: the formula follows a reference without a word that links it.

**F119** · Where: ch17_03.tex:77–78 · Severity: suggestion · Pattern: B
Now:
```tex
nur $2l+1$ Orientierungen annimmt, mit
$m_l=-l,\dots,+l$.
```
Proposed:
```tex
nur $2l+1$ Orientierungen annimmt
($m_l=-l,\dots,+l$).
```
Reason: ", mit m_l = …" after the verb is an English "with" tail.

**F120** · Where: ch17_03.tex:79–81 · Severity: should-fix · Pattern: A
Now:
```tex
Silber
ergab zwei Spuren mit nichts dazwischen (Abbildung~\ref{fig-ch17-spi-sg}b), eine gerade Zahl, und
die leere Mitte schließt den unabgelenkten Strahl aus, den jeder Bahndrehimpuls ergäbe.
```
Proposed:
```tex
Silber
ergab zwei Spuren mit nichts dazwischen (Abbildung~\ref{fig-ch17-spi-sg}b), also eine gerade Zahl.
Die leere Mitte schließt den unabgelenkten Strahl aus, den jeder Bahndrehimpuls ergäbe.
```
Reason: an apposition followed by ", und" with a new subject; the key result gets lost in the chain.

**F121** · Where: ch17_03.tex:137–139 · Severity: suggestion · Pattern: B
Now:
```tex
Heute deutet man die
beiden Spuren als die beiden Orientierungen des Spins des äußersten Elektrons des Silbers, eines
Drehimpulses, den Bohrs Theorie nicht enthielt.
```
Proposed:
```tex
Heute deutet man die
beiden Spuren als die beiden Orientierungen des Spins des äußersten Elektrons des Silbers. Einen
solchen Drehimpuls enthielt Bohrs Theorie nicht.
```
Reason: a fourth genitive as apposition after a chain of three.

**F122** · Where: ch17_03.tex:163 · Severity: suggestion · Pattern: E
Now:
```tex
und diese Bedingung lässt nur ganzzahlige Werte von $m_l$ zu und damit auch von $l$.
```
Proposed:
```tex
und diese Bedingung lässt für $m_l$ und damit auch für $l$ nur ganzzahlige Werte zu.
```
Reason: "und damit auch von l" hangs after the verb particle "zu".

**F123** · Where: ch17_03.tex:171 · Severity: should-fix · Pattern: C
Now:
```tex
Wir gehen von einem klassischen Bild des magnetischen Moments aus, das zu einem Drehimpuls gehört.
```
Proposed:
```tex
Wir betrachten zunächst klassisch das magnetische Moment, das zu einem Drehimpuls gehört.
```
Reason: "das" can point to "Bild" or "Moment" (both neuter), and the relative clause follows the particle "aus".

**F124** · Where: ch17_03.tex:174–175 · Severity: should-fix · Pattern: B
Now:
```tex
Sie ist daher ein Strom, Ladung pro Zeit, von $-ev/(2\pi r)$ um die Fläche
$\pi r^2$.
```
Proposed:
```tex
Sie bildet daher einen Strom (Ladung pro Zeit) von $-ev/(2\pi r)$ um die Fläche
$\pi r^2$.
```
Reason: the apposition "Ladung pro Zeit" splits "ein Strom … von"; a charge "is" no current in German.

**F125** · Where: ch17_03.tex:185 · Severity: suggestion · Pattern: B
Now:
```tex
das \term{Bohrsche Magneton} ist, die natürliche Einheit atomarer magnetischer Momente.
```
Proposed:
```tex
das \term{Bohrsche Magneton} ist. Es ist die natürliche Einheit atomarer magnetischer Momente.
```
Reason: trailing apposition after the verb of a "wobei" clause that spans a display.

**F126** · Where: ch17_03.tex:188–189 · Severity: suggestion · Pattern: B
Now:
```tex
ein Niveau mit der Quantenzahl $l$ spaltet sich
daher in $2l+1$ Niveaus auf, eines für jeden Wert von $m_l$, jeweils im Abstand $\mu_\mathrm{B}B$.
```
Proposed:
```tex
ein Niveau mit der Quantenzahl $l$ spaltet sich
daher in $2l+1$ Niveaus jeweils im Abstand $\mu_\mathrm{B}B$ auf, eines für jeden Wert von $m_l$.
```
Reason: two tails after the verb particle; the spacing belongs to the levels.

**F127** · Where: ch17_03.tex:213–216 · Severity: should-fix · Pattern: A
Now:
```tex
Der Spin des
äußeren Elektrons hat zwei Orientierungen, das Moment entlang des Feldes liegt in der einen nahe bei
$+\mu_\mathrm{B}$ und in der anderen nahe bei $-\mu_\mathrm{B}$, und das inhomogene Feld drückt die
beiden Sorten von Atomen in entgegengesetzte Richtungen.
```
Proposed:
```tex
Der Spin des
äußeren Elektrons hat zwei Orientierungen; in der einen liegt das Moment entlang des Feldes nahe bei
$+\mu_\mathrm{B}$, in der anderen nahe bei $-\mu_\mathrm{B}$. Das inhomogene Feld drückt die
beiden Sorten von Atomen in entgegengesetzte Richtungen.
```
Reason: three main clauses joined by comma and ", und" (an English comma series).

**F128** · Where: ch17_03.tex:250–251 · Severity: suggestion · Pattern: C
Now:
```tex
Ihr Betrag ist klein gegenüber den Energien aus
Abschnitt~\ref{sec-ch17-hydrogen}, aber sie ist die Ursache der Dubletts.
```
Proposed:
```tex
Die Spin-Bahn-Energie ist klein gegenüber den Energien aus
Abschnitt~\ref{sec-ch17-hydrogen}, aber die Kopplung ist die Ursache der Dubletts.
```
Reason: "Ihr" and "sie" can each point to "Energie" or "Wechselwirkung" (see "For OS").

**F129** · Where: ch17_03.tex:253 · Severity: suggestion · Pattern: D
Now:
```tex
Unter der Kopplung sind die $z$-Komponenten
```
Proposed:
```tex
Durch die Kopplung sind die $z$-Komponenten
```
Reason: "Unter der Kopplung" renders "Under the coupling".

**F130** · Where: ch17_03.tex:256–258 · Severity: suggestion · Pattern: E
Now:
```tex
und
ein Zustand wird durch $n$, $l$, $j$ und $m_j$ gekennzeichnet anstelle von $n$, $l$, $m_l$ und
$m_s$.
```
Proposed:
```tex
und
ein Zustand wird statt durch $n$, $l$, $m_l$ und $m_s$ durch $n$, $l$, $j$ und
$m_j$ gekennzeichnet.
```
Reason: "anstelle von …" trails after the participle; German puts the old labels first.

**F131** · Where: ch17_03.tex:311–312 · Severity: suggestion · Pattern: E
Now:
```tex
wobei $\zeta$, die Spin-Bahn-Konstante, eine Wellenzahl in \si{\per\centi\metre} ist wie die
Niveaus, die sie verschiebt, und $hc\zeta$ die zugehörige Energie.
```
Proposed:
```tex
wobei die Spin-Bahn-Konstante $\zeta$ wie die Niveaus, die sie verschiebt, eine Wellenzahl in
\si{\per\centi\metre} ist; $hc\zeta$ ist die zugehörige Energie.
```
Reason: "wie die Niveaus" trails after the verb, and the last clause lacks its verb.

**F132** · Where: ch17_03.tex:336–340 · Severity: should-fix · Pattern: C
Now:
```tex
Nach ihnen liegt 2p\,${}^{2}\mathrm{P}_{3/2}$ um
\SI{\val{s173-h-split4}}{\per\centi\metre} über 2p\,${}^{2}\mathrm{P}_{1/2}$, als Frequenz
\SI{\val{s173-h-ghz}}{\giga\hertz} (Abbildung~\ref{fig-ch17-spi-levels}b), etwa \val{s173-h-ppm}
Millionstel der Energie $|E_2|$, die das Elektron in dieser Schale bindet
(Abschnitt~\ref{sec-ch17-hydrogen}).
```
Proposed:
```tex
Nach ihnen liegt 2p\,${}^{2}\mathrm{P}_{3/2}$ um
\SI{\val{s173-h-split4}}{\per\centi\metre} (als Frequenz \SI{\val{s173-h-ghz}}{\giga\hertz};
Abbildung~\ref{fig-ch17-spi-levels}b) über 2p\,${}^{2}\mathrm{P}_{1/2}$. Das sind etwa \val{s173-h-ppm}
Millionstel der Energie $|E_2|$, mit der das Elektron in dieser Schale gebunden ist
(Abschnitt~\ref{sec-ch17-hydrogen}).
```
Reason: two appositions after the comparison; in "die das Elektron … bindet" either noun can be subject.

**F133** · Where: ch17_03.tex:340–341 · Severity: suggestion · Pattern: C
Now:
```tex
und die eng beieinanderliegenden
Linien, die sie erzeugen, heißen
```
Proposed:
```tex
und die eng beieinanderliegenden
Linien, die durch sie entstehen, heißen
```
Reason: "die sie erzeugen": both plural, so the lines can be read as producing the splittings.

**F134** · Where: ch17_03.tex:345–347 · Severity: should-fix · Pattern: C
Now:
```tex
  \alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}=\frac{1}{\val{s173-alpha-inv}},
\]
eine reine Zahl, die die Stärke der elektromagnetischen Wechselwirkung misst.
```
Proposed:
```tex
  \alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}=\frac{1}{\val{s173-alpha-inv}}.
\]
Diese reine Zahl misst die Stärke der elektromagnetischen Wechselwirkung.
```
Reason: an apposition after the display, then "die die" with two feminine singular nouns.

**F135** · Where: ch17_03.tex:351–352 · Severity: suggestion · Pattern: A
Now:
```tex
her, und die Spin-Bahn-Energie ist am Ende um einen Faktor der Größenordnung $\alpha^2$, etwa
$\val{s173-alpha2-m}\times10^{\val{s173-alpha2-e}}$, kleiner als die Bindungsenergie.
```
Proposed:
```tex
her. Die Spin-Bahn-Energie ist am Ende um einen Faktor der Größenordnung $\alpha^2$ (etwa
$\val{s173-alpha2-m}\times10^{\val{s173-alpha2-e}}$) kleiner als die Bindungsenergie.
```
Reason: a ", und" chain with a value apposition inside the comparison.

**F136** · Where: ch17_03.tex:353–354 · Severity: should-fix · Pattern: C
Now:
```tex
und deshalb kommt die Schrödinger-Gleichung aus Abschnitt~\ref{sec-ch17-hydrogen},
die das Elektron als langsam gegenüber dem Licht behandelt, ohne sie so gut aus.
```
Proposed:
```tex
und deshalb kommt die Schrödinger-Gleichung aus Abschnitt~\ref{sec-ch17-hydrogen},
in der das Elektron als langsam gegenüber dem Licht behandelt wird, so gut ohne sie aus.
```
Reason: in "die das Elektron … behandelt" either noun can be subject; the passive leaves one reading.

**F137** · Where: ch17_03.tex:393–394 · Severity: suggestion · Pattern: B
Now:
```tex
auf (Abbildung~\ref{fig-ch17-spi-levels}a), das
\val{s173-na-h-ratio}-Fache der Aufspaltung von 2p beim Wasserstoff.
```
Proposed:
```tex
auf (Abbildung~\ref{fig-ch17-spi-levels}a); das ist das
\val{s173-na-h-ratio}-Fache der Aufspaltung von 2p beim Wasserstoff.
```
Reason: trailing apposition after the verb particle and a reference.

**F138** · Where: ch17_03.tex:395–396 · Severity: should-fix · Pattern: C
Now:
```tex
nahe an einem Kern der Ladung $+\val{s173-na-Z}e$, und dort
ist das Feld, das es spürt, und mit ihm die Kopplung weit stärker als irgendwo im Wasserstoff.
```
Proposed:
```tex
nahe an einem Kern der Ladung $+\val{s173-na-Z}e$. Dort
spürt es ein weit stärkeres Feld als irgendwo im Wasserstoff, und mit dem Feld ist auch die Kopplung weit stärker.
```
Reason: "das es spürt": both neuter, so the field can be read as feeling the electron; "und mit ihm" interrupts the subject.

**F139** · Where: ch17_03.tex:403–405 · Severity: suggestion · Pattern: E
Now:
```tex
Dieselben beiden Übergänge laufen in den äußeren Schichten
der Sonne in umgekehrter Richtung ab, wo Natriumatome in 3s genau bei diesen beiden Wellenlängen
absorbieren;
```
Proposed:
```tex
In den äußeren Schichten
der Sonne laufen dieselben beiden Übergänge in umgekehrter Richtung ab: Dort absorbieren Natriumatome in 3s genau bei diesen beiden Wellenlängen;
```
Reason: "wo" follows the verb particle "ab" and must reach back to "Schichten der Sonne".

**F140** · Where: ch17_03.tex:411–412 · Severity: suggestion · Pattern: B
Now:
```tex
für D1, ein Verhältnis von
\val{s173-a-ratio}.
```
Proposed:
```tex
für D1; ihr Verhältnis beträgt
\val{s173-a-ratio}.
```
Reason: ", ein Verhältnis von …" is an English trailing apposition.

**F141** · Where: ch17_03.tex:413–414 · Severity: suggestion · Pattern: B
Now:
```tex
und die Aufspaltung, \SI{\val{s173-na-mev3}}{\milli\electronvolt},
liegt weit unter
```
Proposed:
```tex
und die Aufspaltung von \SI{\val{s173-na-mev3}}{\milli\electronvolt}
liegt weit unter
```
Reason: value apposition between subject and verb.

**F142** · Where: ch17_03.tex:468–469 · Severity: should-fix · Pattern: C
Now:
```tex
ergibt ein Bahndrehimpuls mit dem Endwert $l$,
kombiniert mit einer Einheit, die Werte $l+1$, $l$ oder $l-1$;
```
Proposed:
```tex
ergeben ein Bahndrehimpuls mit dem Endwert $l$
und eine Einheit zusammen die Werte $l+1$, $l$ oder $l-1$;
```
Reason: "einer Einheit, die Werte" is first parsed as a relative clause ("eine Einheit, die …").

**F143** · Where: ch17_03.tex:474–476 · Severity: should-fix · Pattern: C
Now:
```tex
Bei einem elektrischen
Dipolübergang, der Art, die die gewöhnlichen starken Linien liefert, verbindet ein einzelnes Photon
nur Orbitale entgegengesetzter Parität, und das schließt einen Sprung ohne Änderung von $l$ aus.
```
Proposed:
```tex
Bei einem elektrischen
Dipolübergang, von dem die gewöhnlichen starken Linien stammen, verbindet ein einzelnes Photon
nur Orbitale entgegengesetzter Parität; das schließt einen Sprung ohne Änderung von $l$ aus.
```
Reason: apposition plus "die die" (OS P3) between the prepositional phrase and the verb.

**F144** · Where: ch17_03.tex:479–480 · Severity: suggestion · Pattern: B
Now:
```tex
ändert sich auch $j$ um höchstens
eins, $\Delta j=0,\pm1$.
```
Proposed:
```tex
ändert sich auch $j$ um höchstens
eins ($\Delta j=0,\pm1$).
```
Reason: the selection rule trails as an apposition to "eins".

**F145** · Where: ch17_03.tex:523–527 · Severity: should-fix · Pattern: A
Now:
```tex
Ein Atom
in 2s könnte 1s nur durch einen Sprung mit $\Delta l=0$ erreichen, den die Regel verbietet, und der
erlaubte Sprung nach 2p\,${}^{2}\mathrm{P}_{1/2}$ überbrückt eine Lücke von nur
\SI{\val{s173-h-lamb}}{\per\centi\metre} (Abbildung~\ref{fig-ch17-spi-levels}b), so klein, dass die
Emission über sie hinweg viel zu langsam ist, um eine Rolle zu spielen.
```
Proposed:
```tex
Ein Atom
in 2s könnte 1s nur durch einen Sprung mit $\Delta l=0$ erreichen, den die Regel verbietet. Der
erlaubte Sprung nach 2p\,${}^{2}\mathrm{P}_{1/2}$ überbrückt eine Lücke von nur
\SI{\val{s173-h-lamb}}{\per\centi\metre} (Abbildung~\ref{fig-ch17-spi-levels}b); sie ist so klein, dass die
Emission über sie hinweg viel zu langsam ist, um eine Rolle zu spielen.
```
Reason: 50 words in one chain, with "so klein, dass" hanging on a value.

### ch17_03_practice.tex

**F146** · Where: ch17_03_practice.tex:11–12 · Severity: suggestion · Pattern: C
Now:
```tex
(b)~wenn es ein Strahl aus
Wasserstoffatomen in ihrem Grundzustand wäre?
```
Proposed:
```tex
(b)~wenn es sich um einen Strahl aus
Wasserstoffatomen in ihrem Grundzustand handelte?
```
Reason: "es" has no neuter antecedent ("der Strahl", "jedes Atom"); the reader first tries "Atom".

**F147** · Where: ch17_03_practice.tex:14–15 · Severity: suggestion · Pattern: D
Now:
```tex
und geben
Sie seine Zahl der Zustände an.
```
Proposed:
```tex
und geben
Sie die Zahl seiner Zustände an.
```
Reason: "seine Zahl der Zustände" renders "its number of states".

**F148** · Where: ch17_03_practice.tex:27 · Severity: suggestion · Pattern: D
Now:
```tex
es hinter dem Verhältnis ihrer Zahlen von Zuständen zurückbleibt.}
```
Proposed:
```tex
es hinter dem Verhältnis der Zahlen ihrer Zustände zurückbleibt.}
```
Reason: "ihrer Zahlen von Zuständen" renders "their numbers of states".

**F149** · Where: ch17_03_practice.tex:58–60 · Severity: suggestion · Pattern: E
Now:
```tex
Stellen Sie sich das Elektron, entgegen den Befunden, als
homogene Kugel der Masse $m_\mathrm{e}$ vor, die sich um eine Achse dreht, mit dem Radius
$r=e^2/(4\pi\varepsilon_0m_\mathrm{e}c^2)$, bei dem die Coulomb-Energie gleich der Ruheenergie ist.
```
Proposed:
```tex
Stellen Sie sich das Elektron, entgegen den Befunden, als
homogene Kugel der Masse $m_\mathrm{e}$ vor, die sich um eine Achse dreht und den Radius
$r=e^2/(4\pi\varepsilon_0m_\mathrm{e}c^2)$ hat, bei dem die Coulomb-Energie gleich der Ruheenergie ist.
```
Reason: "mit dem Radius …" hangs after the relative clause, far from "Kugel".

### ch17_03_solutions.tex

**F150** · Where: ch17_03_solutions.tex:54–56 · Severity: suggestion · Pattern: B
Now:
```tex
obwohl die
$z$-Komponente des Bahndrehimpulses, $\hbar$, doppelt so groß ist wie die des Spins,
$\tfrac{1}{2}\hbar$.
```
Proposed:
```tex
obwohl die
$z$-Komponente $\hbar$ des Bahndrehimpulses doppelt so groß ist wie die $z$-Komponente
$\tfrac{1}{2}\hbar$ des Spins.
```
Reason: §3c: both values are appositions; the second trails at the end.

**F151** · Where: ch17_03_solutions.tex:124–130 · Severity: should-fix · Pattern: C
Now:
```tex
allein würde sie 2s also in den Mittelwert
des 2p-Paares legen, \SI{\val{s173-c3-mean}}{\per\centi\metre}. Das gemessene 2s-Niveau liegt
$\num{\val{s173-c3-mean}}-\num{\val{s173-c3-2s}}$ ${}=\SI{\val{s173-c3-below}}{\per\centi\metre}$
unterhalb dieser Lage, nahe bei 2p\,${}^{2}\mathrm{P}_{1/2}$. Der Text führt diese Verschiebung auf
die weiteren relativistischen Terme zurück, die ganze Niveaus verschieben; die kleine verbleibende
Lücke zwischen 2s und 2p\,${}^{2}\mathrm{P}_{1/2}$, \SI{\val{s173-c3-lamb5}}{\per\centi\metre}, geht
selbst über jene Theorie hinaus.
```
Proposed:
```tex
allein würde sie 2s also in den Mittelwert
des 2p-Paares bei \SI{\val{s173-c3-mean}}{\per\centi\metre} legen. Das gemessene 2s-Niveau liegt
$\num{\val{s173-c3-mean}}-\num{\val{s173-c3-2s}}$ ${}=\SI{\val{s173-c3-below}}{\per\centi\metre}$
unterhalb dieser Lage, nahe bei 2p\,${}^{2}\mathrm{P}_{1/2}$. Der Text führt diese Verschiebung auf
die weiteren relativistischen Terme zurück, durch die ganze Niveaus verschoben werden; die kleine verbleibende
Lücke von \SI{\val{s173-c3-lamb5}}{\per\centi\metre} zwischen 2s und 2p\,${}^{2}\mathrm{P}_{1/2}$ geht
selbst über jene Theorie hinaus.
```
Reason: "die ganze Niveaus verschieben": both plural, so either can be subject; two value appositions after the verb.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 5 | 5 | 10 |
| B trailing appositions, formulas or values misplaced (§3c) | 23 | 39 | 62 |
| C nested or ambiguous relatives, participle insertions | 28 | 7 | 35 |
| D calques | 1 | 20 | 21 |
| E English information order | 10 | 7 | 17 |
| F same stem twice | 0 | 5 | 5 |
| G nominal style | 1 | 0 | 1 |
| **Total** | **68** | **83** | **151** |

Paragraphs: 217 units (prose blocks of the three sections and the opener, captions, boxes, and each practice item
and solution counted once; counted by script). 59 contain at least one should-fix: **27.2 %**. With suggestions,
105 units (48.4 %) carry a flag. The share is higher than in the Chapter 10 pilot (17.6 %) mainly because this run
applies the v0.2 pronoun rule to the existing text as well: 28 of the 68 should-fix flags are pattern C, most of them
a relative pronoun that can be read as subject or object.

Not flagged on purpose: locked terms (Isofläche, Ionenrumpf, Testfunktion), the "wir"/"Sie" register, the titles,
the long figure descriptions, short "die die" relatives that resolve at once by gender, the sentences OS already
corrected (17.1 "ihre Konstante ist damit nun erklärt", "zu dem Zustand ohne Winkelbewegung ($l=0$)", 17.2 "In einem
Wasserstoffatom im Grundzustand …"), and sentences I would merely phrase differently.

Recurring forms worth one book-wide scan by a fixer (string search, not new flags here): "den Abschnitt~\ref" as a
relative pronoun plus reference, which reads as article plus noun (F68, F84, F104); "die die" and "das das"
with two nouns of the same gender and number (F25, F31, F38, F52, F71, F107, F134, F143); personified tools ("die
Produktregel leitet … ab", "der letzte Schritt multipliziert"; F21, F23, F67).

## Verdict

Chapter 17 is correct German with locked terminology and clean mathematics, but it reads more like a translation
than Chapter 10 did. Two habits carry most of the stiffness: values, formulas and names stacked as appositions after
the verb (§3c), and relative clauses whose pronoun a German reader cannot assign at first glance ("die die",
"das es", "den Abschnitt"). Derivations, worked examples and the look-back box read naturally; the stiffness clusters
in the number-carrying prose of 17.1, the Rydberg and boundary-surface paragraphs of 17.2, the spin–orbit and
sodium paragraphs of 17.3, and in the solutions with value comparisons.

## For OS

Every proposal was checked against `book/src/ch17_*.tex` for statements, conditions, signs and numbers. Two rewrites
resolve an ambiguity that the English shares; OS may want to confirm the reading chosen:

1. **F55** (Ü17.6, He⁺): "for which μ/mₑ = …" can point to the ion or to the alpha particle. The rewrite assigns
   μ/mₑ to the ion, which is the physical meaning (the reduced mass of electron and nucleus).
2. **F128** (17.3, spin–orbit coupling): "Its size is small …, but it is the source of the doublets." The rewrite
   reads "its" as the spin–orbit energy and "it" as the coupling.
