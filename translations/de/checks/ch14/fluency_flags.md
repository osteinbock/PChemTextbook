# Fluency flags, Chapter 14 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md`,
  `translations/de/checks/ch10/fluency_sample_os.md`; format model `translations/de/checks/ch10/fluency_flags.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch14_opener.tex`,
  `ch14_01.tex` … `ch14_04.tex`, `ch14_01_practice.tex` … `ch14_04_practice.tex`, `ch14_01_solutions.tex` …
  `ch14_04_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\label`, `\term` and all math are kept; no number is typed.
- Pronoun rule (role 0.2): no proposal leaves a relative pronoun that can point to two nouns or be read as subject or
  object. Where the kept text had such a pronoun, or a personal pronoun the rewrite would leave pointing two ways,
  the proposal removes it as well (F3, F15, F27, F46, F66, F84, F91).
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains, and relative pronouns that can point two ways;
  (D) calques; (E) English information order (including a pronoun or phrase that attaches to the wrong word);
  (F) the same stem twice; (G) nominal style.

## Flags

### ch14_opener.tex

**F1** · Where: ch14_opener.tex:5–9 · Severity: should-fix · Pattern: A
Now:
```tex
{Die Quantenmechanik erklärt die Energien der Photonen, die Atome aussenden, etwa die
\SI{\val{s143-na-d2}}{\electronvolt} und \SI{\val{s143-na-d1}}{\electronvolt} der beiden gelben
Linien des Natriums, und doch sagt sie für ein einzelnes Atom nur die Wahrscheinlichkeiten der
möglichen Ergebnisse voraus. Ihre Regeln passen in eine Tabelle mit fünf Zeilen, und dieses Kapitel
formuliert sie, zeigt, wie man sie anwendet, und sagt, was sie bedeuten.}%
```
Proposed:
```tex
{Die Quantenmechanik erklärt die Energien der von Atomen ausgesandten Photonen, etwa die
\SI{\val{s143-na-d2}}{\electronvolt} und \SI{\val{s143-na-d1}}{\electronvolt} der beiden gelben
Linien des Natriums. Für ein einzelnes Atom sagt sie dennoch nur die Wahrscheinlichkeiten der
möglichen Ergebnisse voraus. Ihre Regeln passen in eine Tabelle mit fünf Zeilen; dieses Kapitel
formuliert sie, zeigt, wie man sie anwendet, und sagt, was sie bedeuten.}%
```
Reason: "Photonen, die Atome aussenden" can be read with "die" as subject, and the first sentence of the book's chapter runs to 40 words through ", und doch".

**F2** · Where: ch14_opener.tex:16–17 · Severity: suggestion · Pattern: B
Now:
```tex
Komplexe Zahlen werden dort eingeführt, wo sie zuerst
auftreten, in Abschnitt~\ref{sec-ch14-schrodinger}.}
```
Proposed:
```tex
Komplexe Zahlen führen wir in Abschnitt~\ref{sec-ch14-schrodinger}
ein, wo sie zuerst auftreten.}
```
Reason: the section number trails as an English apposition after the "wo" clause.

### ch14_01.tex

**F3** · Where: ch14_01.tex:31–35 · Severity: suggestion · Pattern: A
Now:
```tex
(Abschnitt~\ref{sec-ch13-waves}). Eine stehende Welle ist die Summe zweier Wellen, die in
entgegengesetzte Richtungen laufen, und für ein Teilchen gibt die De-Broglie-Beziehung $p=\hbar k$
(Abschnitt~\ref{sec-ch13-matterwaves}) den Betrag des Impulses an, der zu jeder von ihnen gehört. Um
eine Gleichung aufzustellen, brauchen wir einen Weg, $k$ an der Funktion selbst abzulesen, ohne eine
Wellenlänge zu messen, und zwei Ableitungen leisten das.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch13-waves}). Eine stehende Welle ist die Summe zweier Wellen, die in
entgegengesetzte Richtungen laufen. Für ein Teilchen gibt die De-Broglie-Beziehung $p=\hbar k$
(Abschnitt~\ref{sec-ch13-matterwaves}) den Impulsbetrag an, der zu jeder von ihnen gehört. Um
eine Gleichung aufzustellen, brauchen wir einen Weg, $k$ an der Funktion selbst abzulesen, ohne eine
Wellenlänge zu messen; das leisten zwei Ableitungen.
```
Reason: two ", und" chains join unrelated facts; "der" after "Betrag des Impulses" can point to either noun.

**F4** · Where: ch14_01.tex:75–76 · Severity: should-fix · Pattern: C
Now:
```tex
und mit ihr die
Krümmung, die die Gleichung von $\psi$ verlangt.
```
Proposed:
```tex
und mit ihr die
von der Gleichung verlangte Krümmung von $\psi$.
```
Reason: "die die Gleichung … verlangt" can be read with the curvature demanding the equation.

**F5** · Where: ch14_01.tex:78–79 · Severity: suggestion · Pattern: A
Now:
```tex
nähert, gewinnt zum Beispiel kinetische Energie, während seine potentielle Energie sinkt, und seine
Welle wird kürzer, je näher es dem Ion kommt.
```
Proposed:
```tex
nähert, gewinnt zum Beispiel kinetische Energie, während seine potentielle Energie sinkt; seine
Welle wird kürzer, je näher es dem Ion kommt.
```
Reason: after a "während" clause, ", und seine Welle" first reads as part of that clause.

**F6** · Where: ch14_01.tex:79–81 · Severity: should-fix · Pattern: A
Now:
```tex
Die Gleichung beschreibt daher Wellen, deren
Wellenlänge sich von Ort zu Ort ändert, was kein einzelner Sinus kann, und gerade das erlaubt ihr,
Elektronen in Atomen und Molekülen zu beschreiben.
```
Proposed:
```tex
Die Gleichung beschreibt daher Wellen, deren
Wellenlänge sich von Ort zu Ort ändert; das kann kein einzelner Sinus. Gerade deshalb kann sie
Elektronen in Atomen und Molekülen beschreiben.
```
Reason: a "was"-clause and ", und gerade das erlaubt ihr" stack three statements; "erlaubt ihr, … zu" is English ("lets it").

**F7** · Where: ch14_01.tex:86–89 · Severity: should-fix · Pattern: B
Now:
```tex
Jene Gleichung ist das Postulat, ein
Ausgangspunkt, den wir annehmen, weil das, was aus ihm folgt, mit dem Experiment übereinstimmt; die
Energieniveaus, die Gl.~\ref{eq-ch14-sch-tise} für das Wasserstoffatom liefert, geben zum Beispiel
die Balmer-Linien aus Abschnitt~\ref{sec-ch13-discrete} wieder.
```
Proposed:
```tex
Jene Gleichung ist das Postulat: ein
Ausgangspunkt, den wir annehmen, weil seine Folgerungen mit dem Experiment übereinstimmen. Die
Energieniveaus, die Gl.~\ref{eq-ch14-sch-tise} für das Wasserstoffatom liefert, geben zum Beispiel
die Balmer-Linien aus Abschnitt~\ref{sec-ch13-discrete} wieder.
```
Reason: comma apposition, "weil das, was aus ihm folgt," and a semicolon chain make a 45-word sentence.

**F8** · Where: ch14_01.tex:105–106 · Severity: should-fix · Pattern: D
Now:
```tex
so gibt es zulässige Lösungen nur für bestimmte Werte von $E$, und diese Werte zu finden ist der Weg,
auf dem die Quantenmechanik Energieniveaus vorhersagt.
```
Proposed:
```tex
so gibt es zulässige Lösungen nur für bestimmte Werte von $E$. Indem sie diese Werte findet,
sagt die Quantenmechanik Energieniveaus voraus.
```
Reason: "diese Werte zu finden ist der Weg, auf dem" renders "finding those values is how".

**F9** · Where: ch14_01.tex:171–172 · Severity: should-fix · Pattern: B
Now:
```tex
Eine Art komplexer Zahl ist in der Quantenmechanik wichtiger als jede andere, die Exponentialfunktion
einer imaginären Zahl.
```
Proposed:
```tex
Eine Art komplexer Zahl ist in der Quantenmechanik wichtiger als jede andere: die Exponentialfunktion
einer imaginären Zahl.
```
Reason: after "jede andere," the reader takes "die" for a relative pronoun and waits for its verb.

**F10** · Where: ch14_01.tex:186–190 · Severity: should-fix · Pattern: A
Now:
```tex
Das ist die Gleichung
des exponentiellen Zerfalls aus Abschnitt~\ref{sec-ch00-calculus}, mit $\mathrm{i}$ anstelle von
$-k$ (Gl.~\ref{eq-ch00-clc-exp}), und ihre Lösung, die bei 1 beginnt, ist
$\mathrm{e}^{\mathrm{i}\theta}$; deren Ableitung ist nach der Kettenregel
(Gl.~\ref{eq-ch00-clc-chain}) gleich $\mathrm{i}\,\mathrm{e}^{\mathrm{i}\theta}$.
```
Proposed:
```tex
Das ist die Gleichung
des exponentiellen Zerfalls aus Abschnitt~\ref{sec-ch00-calculus}, mit $\mathrm{i}$ anstelle von
$-k$ (Gl.~\ref{eq-ch00-clc-exp}). Ihre Lösung, die bei 1 beginnt, ist
$\mathrm{e}^{\mathrm{i}\theta}$; nach der Kettenregel
(Gl.~\ref{eq-ch00-clc-chain}) hat diese Funktion die Ableitung $\mathrm{i}\,\mathrm{e}^{\mathrm{i}\theta}$.
```
Reason: ", und ihre Lösung" plus "deren Ableitung" (Lösung or Gleichung?) in one 50-word chain.

**F11** · Where: ch14_01.tex:250–252 · Severity: suggestion · Pattern: C
Now:
```tex
Nach dem
Prinzip der Überlagerung aus Abschnitt~\ref{sec-ch13-waves} ist jede Summe von Lösungen mit demselben
$k$, deren Glieder jeweils mit einer Konstanten multipliziert sind, ebenfalls eine Lösung.
```
Proposed:
```tex
Nach dem
Prinzip der Überlagerung aus Abschnitt~\ref{sec-ch13-waves} ist auch jede Summe von Lösungen mit demselben
$k$ eine Lösung, wobei jedes Glied mit einer Konstanten multipliziert sein darf.
```
Reason: "deren" can point to "Summe" or "Lösungen", and the relative clause holds the verb back.

**F12** · Where: ch14_01.tex:255–257 · Severity: should-fix · Pattern: B
Now:
```tex
Weil die Gleichung eine zweite Ableitung enthält, hat ihre allgemeine Lösung für einen Wert von $k$
zwei freie Konstanten, die komplex sein dürfen, $A\sin kx+B\cos kx$, so wie zwei Integrationen zwei
Integrationskonstanten liefern.
```
Proposed:
```tex
Weil die Gleichung eine zweite Ableitung enthält, hat ihre allgemeine Lösung $A\sin kx+B\cos kx$ für
einen Wert von $k$ zwei freie Konstanten, die komplex sein dürfen, so wie zwei Integrationen zwei
Integrationskonstanten liefern.
```
Reason: the formula names the general solution but trails after "Konstanten, die komplex sein dürfen" (§3c).

**F13** · Where: ch14_01.tex:278–279 · Severity: suggestion · Pattern: A
Now:
```tex
Summe aus $\mathrm{e}^{\mathrm{i}kx}$ und $\mathrm{e}^{-\mathrm{i}kx}$, und zu
einer stehenden Welle, wenn der ganze Strahl reflektiert wird.
```
Proposed:
```tex
Summe aus $\mathrm{e}^{\mathrm{i}kx}$ und $\mathrm{e}^{-\mathrm{i}kx}$,
bei vollständiger Reflexion des Strahls zu einer stehenden Welle.
```
Reason: ", und zu einer stehenden Welle, wenn" is the English elliptic "and a standing wave if".

**F14** · Where: ch14_01.tex:280–281 · Severity: should-fix · Pattern: E
Now:
```tex
die Wahl unter ihnen trifft also nicht die Gleichung, sondern die
physikalische Situation an den Rändern des Bereichs.
```
Proposed:
```tex
welche davon vorliegt, entscheidet also nicht die Gleichung, sondern die
physikalische Situation an den Rändern des Bereichs.
```
Reason: "die Wahl … trifft … nicht die Gleichung" reads first as "the choice does not hit the equation"; subject and object are both feminine.

**F15** · Where: ch14_01.tex:362–364 · Severity: should-fix · Pattern: B
Now:
```tex
und $\partial\Psi/\partial t$ die Änderungsrate von $\Psi$ an einem festen
Ort, eine partielle Ableitung (Abschnitt~\ref{sec-ch02-dependence}), gelesen wie in
Abschnitt~\ref{sec-ch12-liquids}. Ausgeschrieben lautet sie
```
Proposed:
```tex
und $\partial\Psi/\partial t$ die Änderungsrate von $\Psi$ an einem festen
Ort. Diese partielle Ableitung (Abschnitt~\ref{sec-ch02-dependence}) lesen wir wie in
Abschnitt~\ref{sec-ch12-liquids}. Ausgeschrieben lautet die Gleichung
```
Reason: two trailing appositions ("eine partielle Ableitung …, gelesen wie in …") end a 50-word "wobei" sentence; "sie" would then point to the derivative, so the next sentence names the equation.

**F16** · Where: ch14_01.tex:371–373 · Severity: suggestion · Pattern: A
Now:
```tex
genügt $\Psi$ zu einem Zeitpunkt, um $\Psi$ zu jedem späteren Zeitpunkt
festzulegen, während die Newtonschen Gesetze den Ort und die Geschwindigkeit einer Kugel brauchen,
um ihre Bahn festzulegen.
```
Proposed:
```tex
genügt $\Psi$ zu einem Zeitpunkt, um $\Psi$ zu jedem späteren Zeitpunkt
festzulegen. Die Newtonschen Gesetze brauchen dagegen den Ort und die Geschwindigkeit einer Kugel,
um ihre Bahn festzulegen.
```
Reason: the contrast with Newton is a separate statement; as a "während" tail it makes a 45-word sentence.

**F17** · Where: ch14_01.tex:388–389 · Severity: suggestion · Pattern: B
Now:
```tex
derselben Krümmung eine Änderung im rechten Winkel in der komplexen Ebene, eine Vierteldrehung,
sodass sich eine sinusförmige Wellenfunktion dreht, statt abzuklingen.
```
Proposed:
```tex
derselben Krümmung eine Änderung im rechten Winkel in der komplexen Ebene (eine Vierteldrehung);
eine sinusförmige Wellenfunktion dreht sich daher, statt abzuklingen.
```
Reason: comma apposition followed by "sodass" makes "Vierteldrehung" look like the antecedent of the consequence.

**F18** · Where: ch14_01.tex:450 · Severity: suggestion · Pattern: D
Now:
```tex
wir versuchen also $f=\mathrm{e}^{-\mathrm{i}Et/\hbar}$.
```
Proposed:
```tex
wir machen also den Ansatz $f=\mathrm{e}^{-\mathrm{i}Et/\hbar}$.
```
Reason: "wir versuchen" renders "we try"; German mathematics says "Ansatz".

**F19** · Where: ch14_01.tex:499–500 · Severity: suggestion · Pattern: B
Now:
```tex
Eine stehende Welle zeigt beides zugleich, eine Wellenfunktion, die sich dreht, und eine Dichte, die
stillsteht
```
Proposed:
```tex
Eine stehende Welle zeigt beides zugleich: eine Wellenfunktion, die sich dreht, und eine Dichte, die
stillsteht
```
Reason: after "beides zugleich," the comma lets "eine Wellenfunktion" read as a new subject; a colon announces the pair.

**F20** · Where: ch14_01.tex:514–515 · Severity: should-fix · Pattern: C
Now:
```tex
(\SI{\val{s141-ex-E}}{\electronvolt}), dessen Wellenlänge \SI{\val{s141-ex-lam}}{\nano\metre}
  beträgt, bei
```
Proposed:
```tex
(\SI{\val{s141-ex-E}}{\electronvolt}) und der Wellenlänge \SI{\val{s141-ex-lam}}{\nano\metre},
  bei
```
Reason: in the caption "dessen" can point to "Beispiel" (neuter, nearest) or "Elektron".

**F21** · Where: ch14_01.tex:525–526 · Severity: suggestion · Pattern: B
Now:
```tex
hat den Realteil $\cos(kx-\omega t)$, die laufende Welle aus Abschnitt~\ref{sec-ch13-waves}, deren
Wellenberge sich mit der Geschwindigkeit $\omega/k$ in Richtung $+x$ bewegen.
```
Proposed:
```tex
hat den Realteil $\cos(kx-\omega t)$. Das ist die laufende Welle aus Abschnitt~\ref{sec-ch13-waves}, deren
Wellenberge sich mit der Geschwindigkeit $\omega/k$ in Richtung $+x$ bewegen.
```
Reason: a nominative apposition ("die laufende Welle") after an accusative object, with a relative clause hanging on it.

**F22** · Where: ch14_01.tex:541–542 · Severity: suggestion · Pattern: F
Now:
```tex
in Bewegung bleibt, während das
Strömungsbild gleich bleibt.
```
Proposed:
```tex
in Bewegung bleibt, während sich das
Strömungsbild nicht ändert.
```
Reason: "bleibt … bleibt" in one clause pair blurs the contrast the sentence draws.

### ch14_02.tex

**F23** · Where: ch14_02.tex:8–9 · Severity: should-fix · Pattern: C
Now:
```tex
hinterlässt
ein Rätsel, das das Wellenbild allein nicht lösen kann.
```
Proposed:
```tex
hinterlässt
ein Rätsel, an dem das Wellenbild allein scheitert.
```
Reason: "das das Wellenbild" (both neuter): the puzzle that cannot solve the wave picture, or the reverse.

**F24** · Where: ch14_02.tex:11–12 · Severity: suggestion · Pattern: B
Now:
```tex
Die Welle kann also nicht das Elektron selbst
sein, über den Schirm verschmiert, und das Experiment allein sagt nicht, was sie sonst sein könnte.
```
Proposed:
```tex
Die Welle kann also nicht das über den Schirm
verschmierte Elektron selbst sein, und was sie sonst sein könnte, sagt das Experiment allein nicht.
```
Reason: the participle trails after the verb as in English ("the electron itself, smeared out").

**F25** · Where: ch14_02.tex:30–31 · Severity: should-fix · Pattern: E
Now:
```tex
(Abschnitt~\ref{sec-ch14-schrodinger}), das reell und nie negativ ist, auch
wenn $\psi$ komplex ist, wie es eine Wahrscheinlichkeit verlangt.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch14-schrodinger}); es ist reell und nie negativ, wie es eine
Wahrscheinlichkeit verlangt, auch wenn $\psi$ komplex ist.
```
Reason: in this order "wie es eine Wahrscheinlichkeit verlangt" attaches to "$\psi$ komplex ist", the opposite of the meaning.

**F26** · Where: ch14_02.tex:39–41 · Severity: suggestion · Pattern: B
Now:
```tex
Das Integral ist die
Fläche unter der Kurve von $\lvert\psi\rvert^2$ zwischen $a$ und $b$, der schattierte Bereich in
Abbildung~\ref{fig-ch14-bor-density}.
```
Proposed:
```tex
Das Integral ist die
Fläche unter der Kurve von $\lvert\psi\rvert^2$ zwischen $a$ und $b$ (der schattierte Bereich in
Abbildung~\ref{fig-ch14-bor-density}).
```
Reason: trailing apposition in a different case from "die Fläche"; parentheses make it a pointer.

**F27** · Where: ch14_02.tex:58–59 · Severity: should-fix · Pattern: A
Now:
```tex
dass die Gesamtwahrscheinlichkeit 1 beträgt, und fehlt sie einem Ergebnis für ein solches $\psi$, so
enthält es einen Fehler.
```
Proposed:
```tex
dass die Gesamtwahrscheinlichkeit 1 beträgt. Fehlt sie einem Ergebnis für ein solches $\psi$, so
enthält dieses Ergebnis einen Fehler.
```
Reason: a conditional "fehlt sie …, so" joined by ", und" to a relative clause; "es" can point to $\psi$ or the result.

**F28** · Where: ch14_02.tex:64–66 · Severity: should-fix · Pattern: B
Now:
```tex
gehört zu einem Elektron, das durch die
gaußförmige Wellenfunktion aus Gl.~\ref{eq-ch14-bor-gauss} weiter unten beschrieben wird, mit
$\sigma=\SI{\val{s142-sig}}{\nano\metre}$.
```
Proposed:
```tex
gehört zu einem Elektron, das durch die
gaußförmige Wellenfunktion aus Gl.~\ref{eq-ch14-bor-gauss} (weiter unten) mit
$\sigma=\SI{\val{s142-sig}}{\nano\metre}$ beschrieben wird.
```
Reason: the value belongs to the wavefunction but trails after the verb (§3c).

**F29** · Where: ch14_02.tex:68–69 · Severity: suggestion · Pattern: E
Now:
```tex
Der wahrscheinlichste Ort, an dem dieses Elektron
anzutreffen ist, ist das Maximum bei $x=0$.
```
Proposed:
```tex
Am wahrscheinlichsten ist dieses Elektron
am Maximum bei $x=0$ anzutreffen.
```
Reason: "…, an dem … anzutreffen ist, ist" is English subject-first order with "ist, ist".

**F30** · Where: ch14_02.tex:70–71 · Severity: suggestion · Pattern: A
Now:
```tex
weil ein Streifen der Breite null keine
Fläche hat, und nur Bereiche endlicher Breite tragen Wahrscheinlichkeiten.
```
Proposed:
```tex
weil ein Streifen der Breite null keine
Fläche hat; nur Bereiche endlicher Breite tragen Wahrscheinlichkeiten.
```
Reason: ", und" after a "weil" clause switches to main-clause order mid-stream.

**F31** · Where: ch14_02.tex:97–99 · Severity: should-fix · Pattern: B
Now:
```tex
Für einen Zustand,
dessen Dichte sich ändert, etwa die in demselben Abschnitt behandelte Summe zweier stationärer Zustände verschiedener Energie, ändern sich die Wahrscheinlichkeiten mit der Dichte
(\ref{chl-ch14-bor-mix}).
```
Proposed:
```tex
Ändert sich die
Dichte eines Zustands, wie bei der in demselben Abschnitt behandelten Summe zweier stationärer Zustände verschiedener Energie, so ändern sich die Wahrscheinlichkeiten mit der Dichte
(\ref{chl-ch14-bor-mix}).
```
Reason: the example "etwa die … Summe" follows "Dichte" and reads as an example of a density, not of a state.

**F32** · Where: ch14_02.tex:140 · Severity: suggestion · Pattern: D
Now:
```tex
die Konstante ist die \term{Normierungskonstante}, geschrieben $N$.
```
Proposed:
```tex
die Konstante ist die \term{Normierungskonstante} $N$.
```
Reason: ", geschrieben $N$" renders "written N"; German puts the symbol after its noun.

**F33** · Where: ch14_02.tex:147–148 · Severity: suggestion · Pattern: B
Now:
```tex
gleich $\sigma(2\pi)^{1/2}$, ein Ergebnis
der Analysis, das wir ohne Beweis angeben.
```
Proposed:
```tex
gleich $\sigma(2\pi)^{1/2}$; dieses Ergebnis
der Analysis geben wir ohne Beweis an.
```
Reason: trailing apposition ", ein Ergebnis …, das" after the result.

**F34** · Where: ch14_02.tex:151–152 · Severity: should-fix · Pattern: B
Now:
```tex
Dieses Kapitel verwendet eine Wellenfunktion als Standardbeispiel, die Gauß-Funktion
$\exp(-x^2/(4\sigma^2))$ vor der Normierung.
```
Proposed:
```tex
Als Standardbeispiel für eine Wellenfunktion verwendet dieses Kapitel die Gauß-Funktion
$\exp(-x^2/(4\sigma^2))$, zunächst ohne Normierung.
```
Reason: after "Standardbeispiel," the reader takes "die" for a relative pronoun; the example is named only at the end.

**F35** · Where: ch14_02.tex:177–178 · Severity: suggestion · Pattern: D
Now:
```tex
wie im
Mathe-Hinweis von Abschnitt~\ref{sec-ch12-liquids}, was auch immer $N$ ist.
```
Proposed:
```tex
wie im
Mathe-Hinweis von Abschnitt~\ref{sec-ch12-liquids}, und zwar für jedes $N$.
```
Reason: "was auch immer $N$ ist" renders "whatever N is".

**F36** · Where: ch14_02.tex:191–193 · Severity: should-fix · Pattern: B
Now:
```tex
Ein Elektron, das sich längs $x$ bewegt, wird durch die gaußförmige Wellenfunktion aus
Gl.~\ref{eq-ch14-bor-gauss} mit $\sigma=\SI{\val{s142-sig}}{\nano\metre}$ beschrieben, einer Breite,
die wir vergleichbar mit der Größe eines Atoms wählen.
```
Proposed:
```tex
Ein Elektron, das sich längs $x$ bewegt, wird durch die gaußförmige Wellenfunktion aus
Gl.~\ref{eq-ch14-bor-gauss} mit $\sigma=\SI{\val{s142-sig}}{\nano\metre}$ beschrieben; diese Breite
wählen wir vergleichbar mit der Größe eines Atoms.
```
Reason: the dative apposition "einer Breite" trails after the verb, far from $\sigma$.

**F37** · Where: ch14_02.tex:237–239 · Severity: should-fix · Pattern: A
Now:
```tex
Vier Bedingungen entscheiden, welche Lösungen der Schrödinger-Gleichung ein Teilchen beschreiben
können, jede aus einem physikalischen Grund, und die ersten beiden folgen aus der Bornschen
Deutung.
```
Proposed:
```tex
Vier Bedingungen, jede mit einem physikalischen Grund, entscheiden, welche Lösungen der
Schrödinger-Gleichung ein Teilchen beschreiben können. Die ersten beiden folgen aus der Bornschen
Deutung.
```
Reason: "jede aus einem physikalischen Grund" trails after the indirect question and seems to refer to the solutions.

**F38** · Where: ch14_02.tex:270–272 · Severity: should-fix · Pattern: C
Now:
```tex
Wir betrachten sie am besten als idealisiertes \term{Wellenpaket}, also als
Welle mit nahezu einer Wellenlänge, die durch eine Einhüllende auf einen endlichen Bereich begrenzt
ist.
```
Proposed:
```tex
Wir betrachten sie am besten als idealisiertes \term{Wellenpaket}. Ein solches Paket ist eine
Welle mit nahezu einer Wellenlänge, und eine Einhüllende begrenzt es auf einen endlichen Bereich.
```
Reason: "die" can point to "Welle" or "Wellenlänge" (both feminine). See also "For OS", item 1.

**F39** · Where: ch14_02.tex:301–303 · Severity: suggestion · Pattern: A
Now:
```tex
Eine
zu einem Zeitpunkt beobachtete Dichte enthält daher nicht alles, was die Wellenfunktion enthält, und
deshalb arbeitet die Quantenmechanik mit $\psi$ statt nur mit $\lvert\psi\rvert^2$.
```
Proposed:
```tex
Eine
zu einem Zeitpunkt beobachtete Dichte enthält daher nicht alles, was die Wellenfunktion enthält.
Deshalb arbeitet die Quantenmechanik mit $\psi$ statt nur mit $\lvert\psi\rvert^2$.
```
Reason: "daher …, und deshalb" stacks two consequences in one sentence.

**F40** · Where: ch14_02.tex:331 · Severity: suggestion · Pattern: C
Now:
```tex
nie einen Bruchteil eines Elektrons, der über die Streifen verteilt ist.
```
Proposed:
```tex
nie einen über die Streifen verteilten Bruchteil eines Elektrons.
```
Reason: "der" can point to "Punkt" or "Bruchteil" (both masculine).

**F41** · Where: ch14_02.tex:343–344 · Severity: suggestion · Pattern: B
Now:
```tex
und der Durchlauf ergab \val{s142-qe-k2}, einen Anteil von \val{s142-qe-f2}, näher
an $P$ als die \val{s142-qe-f1} der ersten \val{s142-qe-n1}.
```
Proposed:
```tex
und der Durchlauf ergab \val{s142-qe-k2}. Das ist ein Anteil von \val{s142-qe-f2}, näher
an $P$ als die \val{s142-qe-f1} der ersten \val{s142-qe-n1}.
```
Reason: a count and a fraction follow each other in apposition, which reads like a list of numbers.

**F42** · Where: ch14_02.tex:361–362 · Severity: suggestion · Pattern: B
Now:
```tex
zeigen dieselbe Art von
Größe, eine über alle Elektronen eines Moleküls addierte Wahrscheinlichkeitsdichte.
```
Proposed:
```tex
zeigen dieselbe Art von
Größe: eine über alle Elektronen eines Moleküls addierte Wahrscheinlichkeitsdichte.
```
Reason: the comma apposition after "Größe" is English; a colon introduces the explanation.

### ch14_03.tex

**F43** · Where: ch14_03.tex:10–12 · Severity: should-fix · Pattern: B
Now:
```tex
wenn
es von einem der beiden oberen Niveaus der D-Linien, 3p genannt, auf sein tiefstes Niveau fällt, 3s
genannt.
```
Proposed:
```tex
wenn
es von einem der beiden oberen Niveaus der D-Linien (3p) auf sein tiefstes Niveau (3s) fällt.
```
Reason: "3s genannt" trails after the verb, the §3c pattern; both labels belong right after their nouns.

**F44** · Where: ch14_03.tex:12 · Severity: should-fix · Pattern: C
Now:
```tex
Jede Messung dieser Energie, die über das Licht erfolgt, liefert daher einen Eintrag aus
```
Proposed:
```tex
Jede Messung dieser Energie am Licht liefert daher einen Eintrag aus
```
Reason: "die" can point to "Messung" or "Energie" (both feminine).

**F45** · Where: ch14_03.tex:17–18 · Severity: suggestion · Pattern: A
Now:
```tex
eine Anweisung, die auf die Wellenfunktion wirkt, und der
Operator allein legt
```
Proposed:
```tex
eine Anweisung, die auf die Wellenfunktion wirkt. Der
Operator allein legt
```
Reason: apposition, relative clause and a second main clause in one chain.

**F46** · Where: ch14_03.tex:32–33 · Severity: suggestion · Pattern: A
Now:
```tex
ist eine \term{Observable} (messbare Größe), und zu jeder Observablen gehört ein
\term{Operator}, eine Regel, die eine Funktion in eine andere verwandelt.
```
Proposed:
```tex
ist eine \term{Observable} (messbare Größe). Zu jeder Observablen gehört ein
\term{Operator}, eine Regel, die aus einer Funktion eine andere macht.
```
Reason: a definition and a second definition joined by ", und"; "die eine Funktion … verwandelt" can be read with the function as subject.

**F47** · Where: ch14_03.tex:66–68 · Severity: suggestion · Pattern: D
Now:
```tex
Die meisten Funktionen kommen aus einem Operator mit veränderter Form heraus, so wie $x^2$ unter
$\mathrm{d}/\mathrm{d}x$ zu $2x$ wurde. Einige wenige kommen bis auf einen konstanten Faktor
unverändert zurück, und sie tragen die Physik.
```
Proposed:
```tex
Die meisten Funktionen ändern unter einem Operator ihre Form, so wie $x^2$ unter
$\mathrm{d}/\mathrm{d}x$ zu $2x$ wurde. Einige wenige bleiben bis auf einen konstanten Faktor
unverändert, und sie tragen die Physik.
```
Reason: "kommen aus einem Operator … heraus" and "kommen … zurück" render "come out of an operator".

**F48** · Where: ch14_03.tex:75 · Severity: suggestion · Pattern: B
Now:
```tex
zählt hier nur die Eigenfunktionen eines Operators ab, $\psi_1$, $\psi_2$ und so weiter;
```
Proposed:
```tex
zählt hier nur die Eigenfunktionen eines Operators ab ($\psi_1$, $\psi_2$ und so weiter);
```
Reason: the list trails after the separable verb "ab"; in parentheses it reads as a pointer.

**F49** · Where: ch14_03.tex:91–92 · Severity: suggestion · Pattern: C
Now:
```tex
etwa die Niveaus,
die die Natriumlampe zeigt.
```
Proposed:
```tex
etwa die Niveaus,
die sich im Licht der Natriumlampe zeigen.
```
Reason: "die die" (P3); the verb's number decides the reading only at the end.

**F50** · Where: ch14_03.tex:93–95 · Severity: should-fix · Pattern: B
Now:
```tex
lassen sich nicht über alle $x$ normieren, und wir behandeln sie
durchweg so, wie Abschnitt~\ref{sec-ch14-born} ebene Wellen behandelt, als Idealisierungen, die über
jede endliche Strecke zulässig sind.
```
Proposed:
```tex
lassen sich nicht über alle $x$ normieren. Wir behandeln sie
durchweg wie Abschnitt~\ref{sec-ch14-born} die ebenen Wellen: als Idealisierungen, die über
jede endliche Strecke zulässig sind.
```
Reason: "als Idealisierungen" trails after the "wie" clause and seems to describe how that section treats plane waves.

**F51** · Where: ch14_03.tex:129–130 · Severity: suggestion · Pattern: E
Now:
```tex
mit der partiellen Ableitung aus
Abschnitt~\ref{sec-ch00-calculus}, und ebenso für $y$ und $z$.
```
Proposed:
```tex
mit der partiellen Ableitung aus
Abschnitt~\ref{sec-ch00-calculus}; für $y$ und $z$ gilt Entsprechendes.
```
Reason: ", und ebenso für $y$ und $z$" is the English verbless tail "and likewise for y and z".

**F52** · Where: ch14_03.tex:154–155 · Severity: suggestion · Pattern: F
Now:
```tex
Auf $x^2$ angewandt,
wendet das Produkt $\hat{x}\hat{p}$ zuerst $\hat{p}$ an
```
Proposed:
```tex
Auf $x^2$ angewandt,
lässt das Produkt $\hat{x}\hat{p}$ zuerst $\hat{p}$ wirken
```
Reason: "angewandt, wendet … an" repeats the stem.

**F53** · Where: ch14_03.tex:183–185 · Severity: should-fix · Pattern: A
Now:
```tex
obwohl der
Beweis eine partielle Integration erfordert (\ref{chl-ch14-ope-hermitian}), und der Hamilton-Operator,
aus $\hat{p}^2$ und der reellen Funktion $V(x)$ gebaut, erbt diese Eigenschaft.
```
Proposed:
```tex
obwohl der
Beweis eine partielle Integration erfordert (\ref{chl-ch14-ope-hermitian}). Der Hamilton-Operator,
aus $\hat{p}^2$ und der reellen Funktion $V(x)$ gebaut, erbt diese Eigenschaft.
```
Reason: after an "obwohl" clause, ", und der Hamilton-Operator" reads as part of the concession until "erbt".

**F54** · Where: ch14_03.tex:185–186 · Severity: suggestion · Pattern: C
Now:
```tex
Hermitesche Operatoren
haben zwei Folgen, die die folgende Herleitung beweist.
```
Proposed:
```tex
Aus der Bedingung für hermitesche Operatoren
folgen zwei Aussagen, die wir in der folgenden Herleitung beweisen.
```
Reason: "die die" (P3), and "Operatoren haben zwei Folgen" renders "have two consequences".

**F55** · Where: ch14_03.tex:220–221 · Severity: should-fix · Pattern: C
Now:
```tex
Als Nächstes nehmen wir zwei Eigenfunktionen mit verschiedenen Eigenwerten, $a_m\neq a_n$, von denen
wir nun wissen, dass sie reell sind.
```
Proposed:
```tex
Als Nächstes nehmen wir zwei Eigenfunktionen mit verschiedenen Eigenwerten $a_m\neq a_n$; diese
Eigenwerte sind, wie wir nun wissen, reell.
```
Reason: "von denen" can point to the eigenfunctions or the eigenvalues; only the eigenvalues are known to be real.

**F56** · Where: ch14_03.tex:233–235 · Severity: should-fix · Pattern: B
Now:
```tex
Zwei Eigenfunktionen
eines hermiteschen Operators, die zu verschiedenen Eigenwerten gehören, $a_m\neq a_n$, sind
\term{orthogonal}:
```
Proposed:
```tex
Zwei Eigenfunktionen
eines hermiteschen Operators, die zu verschiedenen Eigenwerten $a_m\neq a_n$ gehören, sind
\term{orthogonal}:
```
Reason: the formula identifies "Eigenwerten" but stands after the relative clause's verb, between "gehören" and "sind" (§3c).

**F57** · Where: ch14_03.tex:271–273 · Severity: should-fix · Pattern: B
Now:
```tex
Sie lassen sich nicht über alle $x$ normieren, aber das Produkt der einen, komplex
konjugiert, mit der anderen, $\mathrm{e}^{-2\mathrm{i}kx}$, schwingt wie das Produkt in
Abbildung~\ref{fig-ch14-ope-orth}, und sein Integral
```
Proposed:
```tex
Sie lassen sich nicht über alle $x$ normieren, aber das Produkt
$\mathrm{e}^{-2\mathrm{i}kx}$ aus der konjugiert komplexen einen und der anderen schwingt wie das Produkt in
Abbildung~\ref{fig-ch14-ope-orth}, und sein Integral
```
Reason: three comma insertions ("der einen, komplex konjugiert, mit der anderen, $\mathrm{e}^{…}$,") before the verb.

**F58** · Where: ch14_03.tex:305–307 · Severity: should-fix · Pattern: B
Now:
```tex
Jeder Koeffizient ist also die Überlappung von
$\psi$ mit einer Eigenfunktion, $c_m=\int\psi_m^{*}\psi\,\mathrm{d}x$, ein Maß dafür, wie viel von
dieser Eigenfunktion der Zustand enthält.
```
Proposed:
```tex
Jeder Koeffizient $c_m=\int\psi_m^{*}\psi\,\mathrm{d}x$ ist also die Überlappung von
$\psi$ mit einer Eigenfunktion, ein Maß dafür, wie viel von
dieser Eigenfunktion der Zustand enthält.
```
Reason: the formula defines the coefficient but follows "Eigenfunktion", the wrong noun (§3c).

**F59** · Where: ch14_03.tex:330–331 · Severity: should-fix · Pattern: B
Now:
```tex
und die Messung liefert diesen Eigenwert mit Sicherheit, den scharfen Wert der vorigen
Unterabschnitte.
```
Proposed:
```tex
und die Messung liefert mit Sicherheit diesen Eigenwert, den scharfen Wert der vorigen
Unterabschnitte.
```
Reason: the apposition belongs directly after "diesen Eigenwert", not after the adverbial.

**F60** · Where: ch14_03.tex:331–333 · Severity: suggestion · Pattern: E
Now:
```tex
Die Regel aus Gl.~\ref{eq-ch14-ope-prob} macht aus der Aussage von
Abschnitt~\ref{sec-ch14-born}, dass eine Messung ein Ergebnis liefert, eine Vorschrift für die
Wahrscheinlichkeiten.
```
Proposed:
```tex
Abschnitt~\ref{sec-ch14-born} hat festgestellt, dass eine Messung ein Ergebnis liefert; die Regel
aus Gl.~\ref{eq-ch14-ope-prob} macht daraus eine Vorschrift für die
Wahrscheinlichkeiten.
```
Reason: "macht aus …, dass …, eine Vorschrift" holds the object behind a "dass" clause; known first, new last.

**F61** · Where: ch14_03.tex:392–394 · Severity: should-fix · Pattern: B
Now:
```tex
und jede Energiemessung liefert
\SI{\val{s143-ex-E}}{\electronvolt}, mit der Wahrscheinlichkeit $\val{s143-ex-Pp}+\val{s143-ex-Pm}=1$
der beiden Terme, die diesen Wert gemeinsam haben.
```
Proposed:
```tex
und jede Energiemessung liefert
\SI{\val{s143-ex-E}}{\electronvolt}: Beide Terme haben diesen Wert, und ihre Wahrscheinlichkeiten
ergeben zusammen $\val{s143-ex-Pp}+\val{s143-ex-Pm}=1$.
```
Reason: a genitive "der beiden Terme" after a formula, and the sum trails after the verb.

**F62** · Where: ch14_03.tex:397–398 · Severity: should-fix · Pattern: B
Now:
```tex
und der Zustand legt nur die Wahrscheinlichkeiten fest, \val{s143-ex-Pp} und
\val{s143-ex-Pm} (Abbildung~\ref{fig-ch14-ope-outcomes}).
```
Proposed:
```tex
und der Zustand legt nur die Wahrscheinlichkeiten \val{s143-ex-Pp} und
\val{s143-ex-Pm} fest (Abbildung~\ref{fig-ch14-ope-outcomes}).
```
Reason: the values name the probabilities but stand after the separable verb "fest" (§3c, P4).

**F63** · Where: ch14_03.tex:409–410 · Severity: suggestion · Pattern: B
Now:
```tex
hat sie als Differenz der beiden
laufenden Wellen geschrieben, geteilt durch $2\mathrm{i}$;
```
Proposed:
```tex
hat sie als durch $2\mathrm{i}$ geteilte
Differenz der beiden laufenden Wellen geschrieben;
```
Reason: ", geteilt durch $2\mathrm{i}$" trails after the participle "geschrieben".

**F64** · Where: ch14_03.tex:443 · Severity: suggestion · Pattern: C
Now:
```tex
Molekülgeschwindigkeit mit dem Anteil der Moleküle gewichtet hat, die sie haben.
```
Proposed:
```tex
Molekülgeschwindigkeit mit dem Anteil der Moleküle gewichtet hat, die diese Geschwindigkeit haben.
```
Reason: "die sie haben": both pronouns can be plural, so subject and object can swap.

### ch14_04.tex

**F65** · Where: ch14_04.tex:10–11 · Severity: suggestion · Pattern: D
Now:
```tex
festlegen lässt, was auch immer
wir mit ihm tun.
```
Proposed:
```tex
festlegen lässt, gleichgültig, was
wir mit ihm tun.
```
Reason: "was auch immer wir mit ihm tun" renders "whatever we do to it".

**F66** · Where: ch14_04.tex:19–20 · Severity: suggestion · Pattern: A
Now:
```tex
passen in eine Tabelle, und ein
großer Teil der weiteren Literatur schreibt sie in einer eigenen Kurzschrift.
```
Proposed:
```tex
passen in eine Tabelle. Ein
großer Teil der weiteren Literatur schreibt diese Regeln in einer eigenen Kurzschrift.
```
Reason: a 45-word sentence closes with an unrelated ", und" clause; "sie" can point to the table or the rules.

**F67** · Where: ch14_04.tex:50–51 · Severity: suggestion · Pattern: D
Now:
```tex
${}=\mathrm{i}\hbar f$, was auch
immer $f$ ist,
```
Proposed:
```tex
${}=\mathrm{i}\hbar f$ für jedes
$f$,
```
Reason: "was auch immer $f$ ist" renders "whatever f is".

**F68** · Where: ch14_04.tex:69–70 · Severity: should-fix · Pattern: A
Now:
```tex
Kommutierende Operatoren haben einen vollständigen Satz gemeinsamer Eigenfunktionen, was wir ohne
Beweis angeben, und in einer gemeinsamen Eigenfunktion liefert
```
Proposed:
```tex
Kommutierende Operatoren haben, wie wir ohne Beweis angeben, einen vollständigen Satz gemeinsamer
Eigenfunktionen. In einer gemeinsamen Eigenfunktion liefert
```
Reason: a "was" clause and a second main clause hang on one statement.

**F69** · Where: ch14_04.tex:102–103 · Severity: suggestion · Pattern: B
Now:
```tex
Die Unschärfen beschreiben nicht eine einzelne Messung, sondern viele, an identischen Kopien eines
Systems vorgenommen.
```
Proposed:
```tex
Die Unschärfen beschreiben nicht eine einzelne Messung, sondern viele Messungen an identischen Kopien eines
Systems.
```
Reason: the trailing participle ", … vorgenommen" is English ("many, made on").

**F70** · Where: ch14_04.tex:108–109 · Severity: suggestion · Pattern: B
Now:
```tex
die Ortsunschärfe der quadratisch gemittelte Abstand von der Mitte, $\Delta x=\langle x^2\rangle^{1/2}$,
dasselbe Breitenmaß,
```
Proposed:
```tex
die Ortsunschärfe der quadratisch gemittelte Abstand $\Delta x=\langle x^2\rangle^{1/2}$ von der Mitte,
also dasselbe Breitenmaß,
```
Reason: two appositions in a row; the formula belongs to "Abstand".

**F71** · Where: ch14_04.tex:134–135 · Severity: suggestion · Pattern: C
Now:
```tex
$\psi(x)=(2\pi\sigma^2)^{-1/4}\exp(-x^2/(4\sigma^2))$, die die
Abschnitte~\ref{sec-ch14-born} und~\ref{sec-ch14-operators} verwendet haben, liegt genau an der Schranke.
```
Proposed:
```tex
$\psi(x)=(2\pi\sigma^2)^{-1/4}\exp(-x^2/(4\sigma^2))$ aus den
Abschnitten~\ref{sec-ch14-born} und~\ref{sec-ch14-operators} liegt genau an der Schranke.
```
Reason: "die die" (P3) after a formula.

**F72** · Where: ch14_04.tex:174–176 · Severity: should-fix · Pattern: B
Now:
```tex
Im anderen Extrem braucht ein Paket, das auf
einen Punkt zusammengedrückt wird, $\Delta x\rightarrow0$, ebene Wellen aller Wellenlängen, und seine
Impulsunschärfe wächst über alle Grenzen.
```
Proposed:
```tex
Im anderen Extrem braucht ein Paket, das auf
einen Punkt zusammengedrückt wird ($\Delta x\rightarrow0$), ebene Wellen aller Wellenlängen, und seine
Impulsunschärfe wächst über alle Grenzen.
```
Reason: the formula stands between the relative clause's verb and the main verb's object; in parentheses it reads as a gloss.

**F73** · Where: ch14_04.tex:229–231 · Severity: suggestion · Pattern: G
Now:
```tex
Für ein Mol Elektronen ergibt die Multiplikation der Energie
in Joule mit $N_\mathrm{A}=\val{s144-na-m}\times10^{\val{s144-na-e}}\ \mathrm{mol^{-1}}$ den Wert
\SI{\val{s144-ex-ke-kjmol}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
Für ein Mol Elektronen multiplizieren wir die Energie
in Joule mit $N_\mathrm{A}=\val{s144-na-m}\times10^{\val{s144-na-e}}\ \mathrm{mol^{-1}}$ und erhalten
\SI{\val{s144-ex-ke-kjmol}}{\kilo\joule\per\mole}.
```
Reason: "die Multiplikation der Energie … ergibt" is nominal style; the book's "wir" carries the step.

**F74** · Where: ch14_04.tex:238–239 · Severity: suggestion · Pattern: E
Now:
```tex
kleiner als für das Elektron um den Faktor des Massenverhältnisses $m_\mathrm{p}/m_\mathrm{e}$ von etwa
\val{s144-yt-ratio}.]
```
Proposed:
```tex
um den Faktor des Massenverhältnisses $m_\mathrm{p}/m_\mathrm{e}$ von etwa
\val{s144-yt-ratio} kleiner als für das Elektron.]
```
Reason: German puts "um den Faktor …" before the comparative.

**F75** · Where: ch14_04.tex:242–243 · Severity: suggestion · Pattern: C
Now:
```tex
Das Beispiel liefert keine Geschwindigkeit, die das Elektron hat, sondern eine Streuung der
Geschwindigkeiten.
```
Proposed:
```tex
Das Beispiel liefert keine Geschwindigkeit des Elektrons, sondern eine Streuung der
Geschwindigkeiten.
```
Reason: "die das Elektron hat": "die" can be subject, "das Elektron" object.

**F76** · Where: ch14_04.tex:246 · Severity: suggestion · Pattern: D
Now:
```tex
was auch immer das Elektron tut.
```
Proposed:
```tex
gleichgültig, was das Elektron tut.
```
Reason: "was auch immer das Elektron tut" renders "whatever the electron is doing".

**F77** · Where: ch14_04.tex:250–252 · Severity: suggestion · Pattern: F
Now:
```tex
Da sich die
Energie wie $1/(\Delta x)^2$ ändert, ändert ein doppelt oder halb so großer Bereich sie um den Faktor
vier, und sie bleibt in derselben Größenordnung.
```
Proposed:
```tex
Da die
Energie proportional zu $1/(\Delta x)^2$ ist, ändert ein doppelt oder halb so großer Bereich sie um den Faktor
vier; damit bleibt sie in derselben Größenordnung.
```
Reason: "ändert, ändert" back to back; "sich … wie … ändert" renders "varies as".

**F78** · Where: ch14_04.tex:255–258 · Severity: should-fix · Pattern: B
Now:
```tex
Mit der Masse,
die Abschnitt~\ref{sec-ch13-matterwaves} für den Ball angenommen hat, $m=\SI{\val{s144-bb-m}}{\kilo\gram}$,
und einem auf \SI{\val{s144-bb-dx-um}}{\micro\metre} genau bekannten Ort, einer Genauigkeit, die wir
zur Veranschaulichung wählen, ist seine kleinste Geschwindigkeitsunschärfe
```
Proposed:
```tex
Mit der Masse
$m=\SI{\val{s144-bb-m}}{\kilo\gram}$, die Abschnitt~\ref{sec-ch13-matterwaves} für den Ball angenommen hat,
und einem auf \SI{\val{s144-bb-dx-um}}{\micro\metre} genau bekannten Ort (diese Genauigkeit wählen wir
zur Veranschaulichung) ist seine kleinste Geschwindigkeitsunschärfe
```
Reason: the mass value trails after the relative clause's verb (§3c), and a second apposition delays the main verb to word 40.

**F79** · Where: ch14_04.tex:283–284 · Severity: suggestion · Pattern: A
Now:
```tex
eingeführt, jede dort, wo sie zuerst gebraucht wurde, und Tabelle~\ref{tab-ch14-unc-postulates} fasst
sie zusammen.
```
Proposed:
```tex
eingeführt, jede dort, wo sie zuerst gebraucht wurde. Tabelle~\ref{tab-ch14-unc-postulates} fasst
sie zusammen.
```
Reason: ", und Tabelle … fasst sie zusammen" first reads as part of the "wo" clause.

**F80** · Where: ch14_04.tex:327 · Severity: should-fix · Pattern: C
Now:
```tex
dass die ebene Welle, die die Messung hinterlässt, ein stationärer Zustand
```
Proposed:
```tex
dass die nach der Messung verbleibende ebene Welle ein stationärer Zustand
```
Reason: "die die Messung hinterlässt" (both feminine singular): the wave that leaves the measurement, or the reverse.

**F81** · Where: ch14_04.tex:333–334 · Severity: suggestion · Pattern: F
Now:
```tex
der aus den Operatoren folgt, die Regel 2
Ort und Impuls zuordnet.
```
Proposed:
```tex
der sich aus den Operatoren ergibt, die Regel 2
Ort und Impuls zuordnet.
```
Reason: "eine Folge … der aus den Operatoren folgt" repeats the stem within one sentence.

**F82** · Where: ch14_04.tex:336–337 · Severity: should-fix · Pattern: A
Now:
```tex
da er der Mittelwert der Ergebnisse ist, die Regel 3 vorhersagt, und auch die zeitunabhängige
Schrödinger-Gleichung ist keine, denn sie folgt
```
Proposed:
```tex
da er der Mittelwert der Ergebnisse ist, die Regel 3 vorhersagt. Auch die zeitunabhängige
Schrödinger-Gleichung ist keine eigene Regel, denn sie folgt
```
Reason: after a "da" and a relative clause, ", und auch … ist keine" switches subject; "keine" then lacks its noun.

**F83** · Where: ch14_04.tex:351 · Severity: suggestion · Pattern: B
Now:
```tex
Eine Funktion $\psi(x)$ lässt sich ebenso lesen, als Liste von Werten, einer für jedes $x$.
```
Proposed:
```tex
Eine Funktion $\psi(x)$ lässt sich ebenso als Liste von Werten lesen, einer für jedes $x$.
```
Reason: "als Liste" is the complement of "lesen" and belongs inside the verb bracket.

**F84** · Where: ch14_04.tex:371–373 · Severity: should-fix · Pattern: E
Now:
```tex
Die Notation ändert,
wie die Integrale geschrieben werden, nicht, was sie bedeuten, und dieses Buch schreibt sie weiterhin
aus.
```
Proposed:
```tex
Die Notation ändert
nur die Schreibweise der Integrale, nicht ihre Bedeutung; dieses Buch schreibt die Integrale weiterhin
aus.
```
Reason: "ändert, wie …, nicht, was …" is English parallelism; the reader stumbles at "nicht,"; the final "sie" can point to the notation.

### ch14_01_practice.tex

**F85** · Where: ch14_01_practice.tex:7–8 · Severity: suggestion · Pattern: E
Now:
```tex
Erklären Sie, warum
sie keine Vorhersage darüber ändert, wo das Teilchen angetroffen wird.
```
Proposed:
```tex
Erklären Sie, warum
die Verschiebung keine Vorhersage darüber ändert, wo das Teilchen angetroffen wird.
```
Reason: "sie" can point to the shift, the energy, the rate, or the wavefunction of the previous sentence.

### ch14_01_solutions.tex

**F86** · Where: ch14_01_solutions.tex:25–27 · Severity: suggestion · Pattern: B
Now:
```tex
Der Punkt $\mathrm{e}^{-\mathrm{i}\theta}$ ist die konjugiert
komplexe Zahl zu $\mathrm{e}^{\mathrm{i}\theta}$, ihr Spiegelbild an der reellen Achse, auf demselben
Einheitskreis beim Winkel $-\theta$;
```
Proposed:
```tex
Der Punkt $\mathrm{e}^{-\mathrm{i}\theta}$ ist die konjugiert
komplexe Zahl zu $\mathrm{e}^{\mathrm{i}\theta}$, also ihr Spiegelbild an der reellen Achse; er liegt auf demselben
Einheitskreis beim Winkel $-\theta$;
```
Reason: an apposition and a verbless place phrase follow each other without a verb.

**F87** · Where: ch14_01_solutions.tex:29–31 · Severity: should-fix · Pattern: B
Now:
```tex
(b) Es ist $\mathrm{e}^{-\mathrm{i}\pi/2}=\cos(\pi/2)-\mathrm{i}\sin(\pi/2)=-\mathrm{i}$, der Punkt
eine Vierteldrehung im Uhrzeigersinn von 1 aus, am unteren Rand des Kreises, und
$\mathrm{e}^{-\mathrm{i}\pi}=\cos\pi-\mathrm{i}\sin\pi=-1$, der Punkt nach einer halben Umdrehung.
```
Proposed:
```tex
(b) Es ist $\mathrm{e}^{-\mathrm{i}\pi/2}=\cos(\pi/2)-\mathrm{i}\sin(\pi/2)=-\mathrm{i}$; dieser Punkt
liegt eine Vierteldrehung im Uhrzeigersinn von 1 aus am unteren Rand des Kreises. Ebenso ist
$\mathrm{e}^{-\mathrm{i}\pi}=\cos\pi-\mathrm{i}\sin\pi=-1$, der Punkt nach einer halben Umdrehung.
```
Reason: "der Punkt eine Vierteldrehung … von 1 aus" has no verb; the English verbless apposition does not carry over.

**F88** · Where: ch14_01_solutions.tex:46–47 · Severity: should-fix · Pattern: A
Now:
```tex
$\val{s141-p1-thw}-\val{s141-p2-pih}=\val{s141-p2-thw}$, und die Differenz der beiden Winkel, von $z$
nach $w$ gemessen, bleibt
```
Proposed:
```tex
$\val{s141-p1-thw}-\val{s141-p2-pih}=\val{s141-p2-thw}$. Die Differenz der beiden Winkel, von $z$
nach $w$ gemessen, bleibt
```
Reason: ", und die Differenz … bleibt" falls under the preceding "denn" and reads as a second reason.

**F89** · Where: ch14_01_solutions.tex:142–144 · Severity: suggestion · Pattern: E
Now:
```tex
${}=\val{s141-c2-dEJ-m}\times10^{\val{s141-c2-dEJ-e}}\ \mathrm{J}$ oder in Elektronenvolt, nach
Division durch $\val{s141-e-m}\times10^{\val{s141-e-e}}\ \mathrm{J}$ pro Elektronenvolt, der Wert
\SI{\val{s141-c2-dE}}{\electronvolt}.
```
Proposed:
```tex
${}=\val{s141-c2-dEJ-m}\times10^{\val{s141-c2-dEJ-e}}\ \mathrm{J}$; nach
Division durch $\val{s141-e-m}\times10^{\val{s141-e-e}}\ \mathrm{J}$ pro Elektronenvolt sind das
\SI{\val{s141-c2-dE}}{\electronvolt}.
```
Reason: "oder in Elektronenvolt, nach Division …, der Wert" is the English ", or, divided by …," with no verb.

### ch14_02_practice.tex

**F90** · Where: ch14_02_practice.tex:13–14 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Bestimmen Sie die halbe Breite des um $x=0$ zentrierten Bereichs, der
\val{s142-p1-frac}\,\% der Wahrscheinlichkeit enthält, in Einheiten von $\sigma$ und in Nanometern.
```
Proposed:
```tex
(b) Bestimmen Sie in Einheiten von $\sigma$ und in Nanometern die halbe Breite des um $x=0$ zentrierten Bereichs, der
\val{s142-p1-frac}\,\% der Wahrscheinlichkeit enthält.
```
Reason: the units trail after the relative clause and seem to belong to it.

**F91** · Where: ch14_02_practice.tex:25–27 · Severity: should-fix · Pattern: E
Now:
```tex
(c) Welche der Bedingungen an eine
zulässige Wellenfunktion verletzt diese Funktion bei $x=0$, und warum kann sie das Elektron in diesem
Modell trotzdem beschreiben?}
```
Proposed:
```tex
(c) Welche der Bedingungen an eine
zulässige Wellenfunktion ist bei $x=0$ verletzt, und warum kann diese Funktion das Elektron in diesem
Modell trotzdem beschreiben?}
```
Reason: "Welche der Bedingungen … verletzt diese Funktion": subject and object are both feminine singular, so the question reads both ways.

**F92** · Where: ch14_02_practice.tex:28–30 · Severity: suggestion · Pattern: E
Now:
```tex
In einem Modell eines schwingenden zweiatomigen Moleküls hat die
Dehnung $x$ der Bindung gegenüber ihrer Gleichgewichtslänge in einem der Zustände des Moleküls die
normierte Wellenfunktion $\psi(x)=N\,x\exp(-x^2/(4\sigma^2))$.
```
Proposed:
```tex
In einem Modell eines schwingenden zweiatomigen Moleküls sei $x$ die
Dehnung der Bindung gegenüber ihrer Gleichgewichtslänge. In einem der Zustände des Moleküls lautet die
normierte Wellenfunktion $\psi(x)=N\,x\exp(-x^2/(4\sigma^2))$.
```
Reason: "die Dehnung … hat … die Wellenfunktion" is the English subject; German defines the variable first.

**F93** · Where: ch14_02_practice.tex:40–42 · Severity: should-fix · Pattern: E
Now:
```tex
(a) Welche Dichte ergeben die beiden Spalte, bezogen auf die Dichte, die der
stärkere Spalt allein ergibt, an einem Punkt, an dem ihre Beiträge im Gleichtakt sind, und an einem
Punkt, an dem sie gegenphasig sind?
```
Proposed:
```tex
(a) Welche Dichte ergeben die beiden Spalte an einem Punkt, an dem ihre Beiträge im Gleichtakt
sind, und an einem Punkt, an dem sie gegenphasig sind? Geben Sie die Dichte jeweils relativ zu der
Dichte an, die der stärkere Spalt allein ergibt.
```
Reason: four comma phrases hang on one question; the reference density interrupts the place phrases.

**F94** · Where: ch14_02_practice.tex:46–48 · Severity: should-fix · Pattern: B
Now:
```tex
wird durch das Wellenpaket aus
Abbildung~\ref{fig-ch14-bor-packet} beschrieben, mit $\sigma=\SI{\val{s142-sig}}{\nano\metre}$ und
einer mittleren Wellenlänge von \SI{\val{s142-lam}}{\nano\metre}, nahe der des Strahls.
```
Proposed:
```tex
wird durch das Wellenpaket aus
Abbildung~\ref{fig-ch14-bor-packet} mit $\sigma=\SI{\val{s142-sig}}{\nano\metre}$ und
einer mittleren Wellenlänge von \SI{\val{s142-lam}}{\nano\metre} beschrieben; diese liegt nahe bei der des Strahls.
```
Reason: the packet's parameters trail after the verb (§3c), followed by a further apposition.

**F95** · Where: ch14_02_practice.tex:78–83 · Severity: suggestion · Pattern: B
Now:
```tex
Das Elektron wird in einer
Überlagerung der beiden zu gleichen Teilen präpariert,
$\Psi=[\psi_1\mathrm{e}^{-\mathrm{i}E_1t/\hbar}+\psi_2\mathrm{e}^{-\mathrm{i}E_2t/\hbar}]/2^{1/2}$,
deren Dichte nach \ref{chl-ch14-sch-beat} gleich
$\lvert\Psi\rvert^2=\tfrac12\psi_1^2+\tfrac12\psi_2^2$
${}+\psi_1\psi_2\cos[(E_2-E_1)t/\hbar]$ ist.
```
Proposed:
```tex
Das Elektron wird zu gleichen Teilen in einer
Überlagerung der beiden präpariert:
$\Psi=[\psi_1\mathrm{e}^{-\mathrm{i}E_1t/\hbar}+\psi_2\mathrm{e}^{-\mathrm{i}E_2t/\hbar}]/2^{1/2}$.
Nach \ref{chl-ch14-sch-beat} ist ihre Dichte
$\lvert\Psi\rvert^2=\tfrac12\psi_1^2+\tfrac12\psi_2^2$
${}+\psi_1\psi_2\cos[(E_2-E_1)t/\hbar]$.
```
Reason: the state formula trails after the verb, and a relative clause hangs on the formula.

### ch14_02_solutions.tex

**F96** · Where: ch14_02_solutions.tex:10–11 · Severity: suggestion · Pattern: B
Now:
```tex
zwischen den Grenzen, gefunden
durch Addieren von Streifen, die etwa ein Pikometer breit sind.
```
Proposed:
```tex
zwischen den Grenzen; wir
finden sie durch Addieren von Streifen, die etwa ein Pikometer breit sind.
```
Reason: the participle ", gefunden durch …" trails after the main clause as in English.

**F97** · Where: ch14_02_solutions.tex:74–76 · Severity: should-fix · Pattern: E
Now:
```tex
Der Punkt
$x=\SI{\val{s142-p7-x}}{\nano\metre}$ liegt $\val{s142-p7-z}\sigma$ von der Mitte entfernt, wo die
Dichte das $\exp(-\val{s142-p7-z}^2/2)=\val{s142-p7-ratio}$-Fache ihres Maximums beträgt,
```
Proposed:
```tex
Der Punkt
$x=\SI{\val{s142-p7-x}}{\nano\metre}$ liegt $\val{s142-p7-z}\sigma$ von der Mitte entfernt. Dort beträgt die
Dichte das $\exp(-\val{s142-p7-z}^2/2)=\val{s142-p7-ratio}$-Fache ihres Maximums,
```
Reason: "von der Mitte entfernt, wo die Dichte …" attaches "wo" to the center, where the density is largest.

### ch14_03_practice.tex

**F98** · Where: ch14_03_practice.tex:34–35 · Severity: suggestion · Pattern: B
Now:
```tex
präpariert, mit Gewichten,
die für diese Aufgabe gewählt sind.
```
Proposed:
```tex
präpariert; die Gewichte sind
für diese Aufgabe gewählt.
```
Reason: ", mit Gewichten, die …" trails after the verb as an English "with weights chosen".

**F99** · Where: ch14_03_practice.tex:40–42 · Severity: suggestion · Pattern: E
Now:
```tex
Die Funktionen
$\sin x$ und $\cos x$, wobei $x$ ein Winkel ist, der eine volle Umdrehung von 0 bis $2\pi$
durchläuft, beschreiben zwei stehende Wellen, die genau einmal um einen Ring passen.
```
Proposed:
```tex
Es sei $x$ ein Winkel,
der eine volle Umdrehung von 0 bis $2\pi$ durchläuft. Die Funktionen $\sin x$ und $\cos x$
beschreiben dann zwei stehende Wellen, die genau einmal um einen Ring passen.
```
Reason: a "wobei" clause with its own relative clause separates subject and verb.

**F100** · Where: ch14_03_practice.tex:47–50 · Severity: should-fix · Pattern: B
Now:
```tex
Ein Atom in einer Falle wird längs $x$ durch die gaußförmige
Wellenfunktion aus Abschnitt~\ref{sec-ch14-born} beschrieben,
$\psi(x)=(2\pi\sigma^2)^{-1/4}\exp(-x^2/(4\sigma^2))$, mit $\sigma=\SI{\val{s143-p6-s}}{\nano\metre}$,
einer für diese Aufgabe gewählten Breite.
```
Proposed:
```tex
Ein Atom in einer Falle wird längs $x$ durch die gaußförmige
Wellenfunktion $\psi(x)=(2\pi\sigma^2)^{-1/4}\exp(-x^2/(4\sigma^2))$ aus Abschnitt~\ref{sec-ch14-born}
beschrieben; ihre Breite $\sigma=\SI{\val{s143-p6-s}}{\nano\metre}$ ist für diese Aufgabe gewählt.
```
Reason: formula, value and apposition all trail after the verb (§3c, P4).

**F101** · Where: ch14_03_practice.tex:84–85 · Severity: suggestion · Pattern: B
Now:
```tex
beschrieben, mit
$k=\SI{\val{s143-c3-k}}{\per\nano\metre}$, für diese Aufgabe gewählt.
```
Proposed:
```tex
beschrieben;
$k=\SI{\val{s143-c3-k}}{\per\nano\metre}$ ist für diese Aufgabe gewählt.
```
Reason: value and participle trail after the verb.

### ch14_03_solutions.tex

**F102** · Where: ch14_03_solutions.tex:28–29 · Severity: suggestion · Pattern: B
Now:
```tex
${}=(\hbar^2k^2/(2m_\mathrm{e}))\cos kx$, eine
Eigenfunktion mit dem Eigenwert $E=(\hbar k)^2/(2m_\mathrm{e})$.
```
Proposed:
```tex
${}=(\hbar^2k^2/(2m_\mathrm{e}))\cos kx$; die Funktion ist also eine
Eigenfunktion mit dem Eigenwert $E=(\hbar k)^2/(2m_\mathrm{e})$.
```
Reason: the apposition "eine Eigenfunktion" follows an equation, not the function it describes.

**F103** · Where: ch14_03_solutions.tex:76–77 · Severity: should-fix · Pattern: E
Now:
```tex
Das Integral ist positiv, wie für jede Funktion, die nicht überall null
ist, mit sich selbst; $\sin x$ ist also nicht zu sich selbst orthogonal.
```
Proposed:
```tex
Wie das Integral jeder nicht überall verschwindenden Funktion mit sich selbst
ist es positiv; $\sin x$ ist also nicht zu sich selbst orthogonal.
```
Reason: "mit sich selbst" dangles after the relative clause and no longer finds "Integral".

### ch14_04_practice.tex

**F104** · Where: ch14_04_practice.tex:16–17 · Severity: should-fix · Pattern: B
Now:
```tex
wird in einer \SI{\val{s144-p3-L}}{\nano\metre} breiten Pore
eines porösen Feststoffs festgehalten, einer Größe, die wir zur Veranschaulichung wählen.
```
Proposed:
```tex
wird in einer \SI{\val{s144-p3-L}}{\nano\metre} breiten Pore
eines porösen Feststoffs festgehalten; diese Porengröße wählen wir zur Veranschaulichung.
```
Reason: "einer Größe" trails after the verb and reads as an apposition to the solid.

**F105** · Where: ch14_04_practice.tex:22–24 · Severity: should-fix · Pattern: B
Now:
```tex
Ein Elektron ist auf einen \SI{\val{s144-p4-L}}{\nano\metre}
langen Bereich beschränkt, eine Länge, die wir zur Veranschaulichung wählen, sodass seine
Ortsunschärfe höchstens die halbe Länge beträgt.
```
Proposed:
```tex
Ein Elektron ist auf einen \SI{\val{s144-p4-L}}{\nano\metre}
langen Bereich beschränkt (diese Länge wählen wir zur Veranschaulichung); seine
Ortsunschärfe beträgt also höchstens die halbe Länge.
```
Reason: after the apposition, "sodass" attaches to "wählen": the spread seems to follow from our choice.

**F106** · Where: ch14_04_practice.tex:61–62 · Severity: suggestion · Pattern: B
Now:
```tex
Zeigen Sie ebenso, dass $c_1=\langle\psi_1\vert\psi\rangle$
ist, das Gegenstück zum Skalarprodukt in (a).
```
Proposed:
```tex
Zeigen Sie ebenso, dass $c_1=\langle\psi_1\vert\psi\rangle$
ist; das ist das Gegenstück zum Skalarprodukt in (a).
```
Reason: the apposition after "ist" has no noun to attach to.

### ch14_04_solutions.tex

**F107** · Where: ch14_04_solutions.tex:3–4 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Auf $f$ angewandt, ist
$\hat{x}^2\hat{p}f=-\mathrm{i}\hbar x^2\,\mathrm{d}f/\mathrm{d}x$,
```
Proposed:
```tex
(a) Wir lassen beide Produkte auf $f$ wirken. Es ist
$\hat{x}^2\hat{p}f=-\mathrm{i}\hbar x^2\,\mathrm{d}f/\mathrm{d}x$,
```
Reason: "Auf $f$ angewandt, ist" is a participle with no subject in the main clause (English "Acting on f,").

**F108** · Where: ch14_04_solutions.tex:18 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\hbar k\,\mathrm{e}^{\mathrm{i}kx}$, eine Eigenfunktion mit dem Eigenwert $\hbar k$.
```
Proposed:
```tex
${}=\hbar k\,\mathrm{e}^{\mathrm{i}kx}$; die ebene Welle ist also eine Eigenfunktion mit dem Eigenwert $\hbar k$.
```
Reason: the apposition "eine Eigenfunktion" follows an equation, not the function it describes.

**F109** · Where: ch14_04_solutions.tex:137–138 · Severity: should-fix · Pattern: E
Now:
```tex
also für kinetische Energien weit unter dem Produkt aus
$m_\mathrm{e}$ und ihrem Quadrat;
```
Proposed:
```tex
also für kinetische Energien weit unter dem Produkt aus
$m_\mathrm{e}$ und dem Quadrat der Lichtgeschwindigkeit;
```
Reason: "ihrem Quadrat" points first to "Energien", the nearest feminine plural, not to the speed of light. See "For OS", item 2.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 9 | 10 | 19 |
| B trailing appositions, formulas or values misplaced (§3c) | 23 | 23 | 46 |
| C nested relatives, participle chains, two-way pronouns | 7 | 7 | 14 |
| D calques | 1 | 7 | 8 |
| E English information order | 8 | 9 | 17 |
| F same stem twice | 0 | 4 | 4 |
| G nominal style | 0 | 1 | 1 |
| **Total** | **48** | **61** | **109** |

By file: opener 2; 14.1 20; 14.2 20; 14.3 22; 14.4 20; practice items 14; solutions 11.

Paragraphs: 237 units (prose blocks of the four sections, the two parts of the opener, captions, boxes, the table,
and each practice item and solution counted once; counted by script). 43 contain at least one should-fix:
**18.1 %**. With suggestions, 86 units (36.3 %) carry a flag.

Twelve flags remove a reading that goes two ways (OS's rule of 2026-11-24): a relative pronoun that can point to two
nouns or be subject or object (F1, F4, F20, F23, F38, F44, F55, F64, F75, F80), or a main clause whose subject and
object have the same gender and number (F14, F91). In each, only the verb at the end or the sense decides.

Not flagged on purpose: short "die die" relatives where the verb's number settles the reading at once and the
sentence is short (for example 14.4, "die Regel 3 vorhersagt"); appositions directly after their noun ("den Bohrschen
Radius, \SI{…}"); trailing results after displayed equations, which the §3c exception covers; the book's
"wir"/"Sie" register; locked terms; titles; and sentences I would merely phrase differently.

## Verdict

Chapter 14 is correct German with clean terminology. It still reads like a careful translation in about one paragraph
in five, a little more often than Chapter 10. The main fault is the same: appositions, formulas and values placed
after the verb or after the wrong noun (§3c, P4), most of all in the example and practice statements ("…
beschrieben, mit $\sigma=…$, einer Breite, die …"). The fault more particular to this chapter is a relative
pronoun that can be read two ways ("ein Rätsel, das das Wellenbild …", "die ebene Welle, die die Messung
hinterlässt"), together with a few English calques ("was auch immer $f$ ist", "wir versuchen"). The derivations,
Math notes and most solutions read naturally.

## For OS

1. **F38, a meaning point the flag cannot fix.** The English says the plane wave is best regarded as "the idealization
   of a wave packet". The German "als idealisiertes \term{Wellenpaket}" says it is a wave packet, only idealized.
   Matching the English would need "als Idealisierung eines \term{Wellenpakets}", which changes the `\term`
   argument; the role forbids that, so the flag fixes only the ambiguous "die". Decide whether to change the term
   form.
2. **F109 comes from the English.** `book/src/ch14_04_solutions.tex` line 130 has "far below $m_\mathrm{e}$ times its
   square", where "its" also points first to the energies. The German fix names the speed of light; the same words
   would help in English 2.1.

Every other rewrite was checked against `book/src/ch14_*.tex`; each keeps all statements, conditions, signs and
numbers. Seven add a connective that the English carries by word order or punctuation: "dennoch" (F1), "also" (F86,
F102, F105, F108), "dann" (F99), "damit" (F77).
