# Fluency flags, Chapter 18 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, CLAUDE.md rules 1–3; also `translations/de/checks/ch10/fluency_sample_os.md`
  (OS's judgment of the Chapter 10 pilot) and `translations/de/checks/ch10/fluency_flags.md` (format model)
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch18_opener.tex`,
  `ch18_01.tex` … `ch18_04.tex`, `ch18_01_practice.tex` … `ch18_04_practice.tex`, `ch18_01_solutions.tex` …
  `ch18_04_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks,
  so each **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\label`, `\term` and all math are kept; no number is typed.
- Pronoun rule (role file 0.2): no **Proposed** leaves a relative pronoun that can point to two nouns or be read as
  subject and object. Where the German now has such a pronoun, the flag says so.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains, ambiguous relative pronouns; (D) calques; (E) English
  information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch18_01.tex

**F1** · Where: ch18_01.tex:5–6 · Severity: suggestion · Pattern: A
Now:
```tex
\keyidea{Jede Testfunktion liefert eine Energie, die bei oder über der Grundzustandsenergie liegt,
und ein kleiner zusätzlicher Term verschiebt
```
Proposed:
```tex
\keyidea{Jede Testfunktion liefert eine Energie, die bei oder über der Grundzustandsenergie liegt.
Ein kleiner zusätzlicher Term verschiebt
```
Reason: the two independent statements of the key idea read better as two sentences.

**F2** · Where: ch18_01.tex:13–14 · Severity: suggestion · Pattern: B
Now:
```tex
Diese einseitige Garantie ist das Variationsprinzip, die erste der beiden Näherungsmethoden,
die dieser Abschnitt entwickelt.
```
Proposed:
```tex
Diese einseitige Garantie ist das Variationsprinzip. Es ist die erste der beiden Näherungsmethoden,
die dieser Abschnitt entwickelt.
```
Reason: trailing apposition (", die erste der …") followed by a relative clause, the English shape.

**F3** · Where: ch18_01.tex:20–21 · Severity: suggestion · Pattern: A
Now:
```tex
in den die Koordinaten beider
eingehen, und deshalb lässt sich die Schrödinger-Gleichung nicht mehr separieren.
```
Proposed:
```tex
in den die Koordinaten beider
eingehen. Deshalb lässt sich die Schrödinger-Gleichung nicht mehr separieren.
```
Reason: "hängt … ab, in den …, und deshalb …" chains three clauses; the conclusion stands better alone.

**F4** · Where: ch18_01.tex:24–25 · Severity: should-fix · Pattern: C
Now:
```tex
Das Variationsprinzip liefert eine Energie, die nur zu hoch sein kann; jede Änderung der
Funktion, die sie senkt, ist daher eine Verbesserung.
```
Proposed:
```tex
Das Variationsprinzip liefert eine Energie, die nur zu hoch sein kann. Senkt eine Änderung der
Funktion diese Energie, so ist die Änderung daher eine Verbesserung.
```
Reason: "die sie senkt": "die" can point to Änderung or Funktion, and "die"/"sie" can each be subject or object.

**F5** · Where: ch18_01.tex:41–42 · Severity: suggestion · Pattern: B
Now:
```tex
wobei beide Integrale über alle Orte des Teilchens laufen, mit dem Volumenelement
$\mathrm{d}\tau$, in einer Dimension $\mathrm{d}x$.
```
Proposed:
```tex
wobei beide Integrale mit dem Volumenelement $\mathrm{d}\tau$ (in einer Dimension
$\mathrm{d}x$) über alle Orte des Teilchens laufen.
```
Reason: two trailing phrases after the verb; the volume element belongs with the integrals.

**F6** · Where: ch18_01.tex:70–71 · Severity: suggestion · Pattern: F
Now:
```tex
und weil die zweite Ableitung von $Lx-x^2$
gleich $-2$ ist, ist das Ergebnis $\hat{H}\psi_\mathrm{T}=\hbar^2/m$ eine Konstante.
```
Proposed:
```tex
und weil die zweite Ableitung von $Lx-x^2$
gleich $-2$ ist, erhalten wir als Ergebnis die Konstante $\hat{H}\psi_\mathrm{T}=\hbar^2/m$.
```
Reason: "ist, ist" at the clause boundary makes the reader stop.

**F7** · Where: ch18_01.tex:73–74 · Severity: should-fix · Pattern: B
Now:
```tex
(Abschnitt~\ref{sec-ch00-calculus}) wertet sie gliedweise aus, sobald das Quadrat im zweiten
ausmultipliziert ist, $x^2(L-x)^2$ ${}=L^2x^2-2Lx^3+x^4$:
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch00-calculus}) wertet sie gliedweise aus, sobald im zweiten Integral das Quadrat
$x^2(L-x)^2$ ${}=L^2x^2-2Lx^3+x^4$ ausmultipliziert ist:
```
Reason: §3c (P4): the formula names "das Quadrat" and stands after the verb; it belongs right after its noun.

**F8** · Where: ch18_01.tex:91–92 · Severity: should-fix · Pattern: B
Now:
```tex
Wir setzen zwei Ergebnisse aus Abschnitt~\ref{sec-ch14-operators} für den Hamilton-Operator
voraus, einen hermiteschen Operator.
```
Proposed:
```tex
Für den Hamilton-Operator, einen hermiteschen Operator, setzen wir zwei Ergebnisse aus
Abschnitt~\ref{sec-ch14-operators} voraus.
```
Reason: the apposition trails after the verb particle "voraus", far from "Hamilton-Operator" (P3, P4).

**F9** · Where: ch18_01.tex:100–101 · Severity: suggestion · Pattern: B
Now:
```tex
wobei die $c_n$ Entwicklungskoeffizienten sind, Zahlen, die komplex sein dürfen. (Sie spielen die
Rolle, die $c_1$ und $c_2$ später in diesem Abschnitt spielen.)
```
Proposed:
```tex
wobei die $c_n$ Entwicklungskoeffizienten sind; diese Zahlen dürfen komplex sein. (Sie übernehmen die
Rolle, die $c_1$ und $c_2$ später in diesem Abschnitt spielen.)
```
Reason: trailing apposition ", Zahlen, die …"; and "spielen die Rolle, die … spielen" repeats the verb.

**F10** · Where: ch18_01.tex:103–104 · Severity: suggestion · Pattern: A
Now:
```tex
ausgewertet hat, und die Schritte dort setzen keine normierte
Funktion voraus.
```
Proposed:
```tex
ausgewertet hat. Die Schritte dort setzen keine normierte
Funktion voraus.
```
Reason: after the relative clause, ", und die Schritte" first reads as a second object of "ausgewertet".

**F11** · Where: ch18_01.tex:127–128 · Severity: should-fix · Pattern: C
Now:
```tex
Der tiefste Wert ist daher die beste Schätzung, die die Schar zulässt, und ihn
zu finden heißt, eine Funktion einer Variablen zu minimieren.
```
Proposed:
```tex
Der tiefste Wert ist daher die beste Schätzung, die mit dieser Schar möglich ist. Ihn
zu finden heißt, eine Funktion einer Variablen zu minimieren.
```
Reason: "die die Schar zulässt": the relative "die" can be subject or object (P3 "die die").

**F12** · Where: ch18_01.tex:137–138 · Severity: should-fix · Pattern: E
Now:
```tex
bestätigt, dass der Punkt ein Minimum ist, an dem die Energie
nach beiden Seiten ansteigt, und kein Maximum (Abschnitt~\ref{sec-ch01-vdw}).
```
Proposed:
```tex
bestätigt, dass der Punkt ein Minimum und kein Maximum ist
(Abschnitt~\ref{sec-ch01-vdw}): Die Energie steigt dort nach beiden Seiten an.
```
Reason: "und kein Maximum" dangles after the relative clause and no longer finds "ist".

**F13** · Where: ch18_01.tex:188 · Severity: suggestion · Pattern: B
Now:
```tex
$\val{s181-g-diff}\,E_\mathrm{h}$ über der exakten Energie, ein Fehler von \val{s181-g-pct}\,\%.
```
Proposed:
```tex
$\val{s181-g-diff}\,E_\mathrm{h}$ über der exakten Energie; das ist ein Fehler von \val{s181-g-pct}\,\%.
```
Reason: trailing apposition ", ein Fehler von …" after the verb (P3).

**F14** · Where: ch18_01.tex:211–212 · Severity: should-fix · Pattern: B
Now:
```tex
Die gestrichelte Linie ist die
  exakte Grundzustandsenergie eines Atoms mit festgehaltenem Kern, $-E_\mathrm{h}/2$.}
```
Proposed:
```tex
Die gestrichelte Linie ist die
  exakte Grundzustandsenergie $-E_\mathrm{h}/2$ eines Atoms mit festgehaltenem Kern.}
```
Reason: §3c: the value names the energy but follows "Kern"; the example text (line 148) already has the right order.

**F15** · Where: ch18_01.tex:223–224 · Severity: suggestion · Pattern: C
Now:
```tex
$\mathrm{e}^{-r/a}$ aus Abschnitt~\ref{sec-ch17-hydrogen}, die die exakte Funktion enthalten, oder
eine Summe
```
Proposed:
```tex
$\mathrm{e}^{-r/a}$ aus Abschnitt~\ref{sec-ch17-hydrogen} (unter ihnen ist die exakte Funktion) oder
eine Summe
```
Reason: "die die" plus the relative clause separates the two alternatives joined by "oder".

**F16** · Where: ch18_01.tex:234–235 · Severity: should-fix · Pattern: C
Now:
```tex
doch die
Wahrscheinlichkeitsdichte, die sie am Kern liefert, beträgt nur das \val{s181-g-dens}-Fache des wahren Werts.
```
Proposed:
```tex
doch am Kern
liefert sie nur das \val{s181-g-dens}-Fache der wahren Wahrscheinlichkeitsdichte.
```
Reason: "die sie … liefert": both pronouns are feminine and either can be subject (Dichte or Gauß-Funktion).

**F17** · Where: ch18_01.tex:261–262 · Severity: should-fix · Pattern: D
Now:
```tex
Die Energie hängt nun von zwei Variablen ab, und in ihrem Minimum ist die Steigung bezüglich jeder
der beiden, bei festgehaltener anderer, gleich null, also
```
Proposed:
```tex
Die Energie hängt nun von zwei Variablen ab. In ihrem Minimum ist die Steigung nach jeder
der beiden gleich null, wenn die andere festgehalten wird, also
```
Reason: "bei festgehaltener anderer" is a calque of "with the other held fixed" and splits the predicate.

**F18** · Where: ch18_01.tex:274–277 · Severity: should-fix · Pattern: A
Now:
```tex
Eine Lösung mit
Koeffizienten ungleich null gibt es nur für bestimmte Werte von $E$, und weil beide Gleichungen
gültig bleiben, wenn $c_1$ und $c_2$ mit demselben Faktor multipliziert werden, legen sie nur das
Verhältnis $c_2/c_1$ fest; die Normierung bestimmt die Größe.
```
Proposed:
```tex
Eine Lösung mit
Koeffizienten ungleich null gibt es nur für bestimmte Werte von $E$. Beide Gleichungen bleiben
gültig, wenn $c_1$ und $c_2$ mit demselben Faktor multipliziert werden; deshalb legen die Gleichungen nur das
Verhältnis $c_2/c_1$ fest, und die Normierung bestimmt die Größe.
```
Reason: ", und weil …, wenn …, legen sie" stacks three clauses, and "sie" can mean the equations or $c_1$, $c_2$.

**F19** · Where: ch18_01.tex:283–284 · Severity: suggestion · Pattern: F
Now:
```tex
und Multiplizieren mit $H_{12}$, mit $E-H_{11}=-(H_{11}-E)$, lässt eine Bedingung für $E$ allein
übrig,
```
Proposed:
```tex
und wenn wir mit $H_{12}$ multiplizieren und $E-H_{11}=-(H_{11}-E)$ verwenden, bleibt eine
Bedingung für $E$ allein übrig,
```
Reason: "mit …, mit …," two different "mit" in a row; the nominal "Multiplizieren … lässt … übrig" is stiff.

**F20** · Where: ch18_01.tex:303 · Severity: should-fix · Pattern: C
Now:
```tex
bei der tiefsten Energie $E_-$, die die Kombination erreichen kann, und
```
Proposed:
```tex
bei der tiefsten Energie $E_-$, die mit der Kombination erreichbar ist, und
```
Reason: "die die Kombination erreichen kann": the relative "die" can be subject or object.

**F21** · Where: ch18_01.tex:311 · Severity: suggestion · Pattern: E
Now:
```tex
Zwei Grenzfälle zeigen, was die Nullstellen bedeuten, für die Energien wie für die Mischung.
```
Proposed:
```tex
Zwei Grenzfälle zeigen, was die Nullstellen für die Energien wie für die Mischung bedeuten.
```
Reason: the trailing phrase belongs inside the indirect question, before its verb.

**F22** · Where: ch18_01.tex:327–328 · Severity: suggestion · Pattern: E
Now:
```tex
also bezüglich der Mitte ungerade, und seine beiden Hälften heben sich auf, nach der Regel für
gerade und ungerade Funktionen aus Abschnitt~\ref{sec-ch15-oscillator}.
```
Proposed:
```tex
also bezüglich der Mitte ungerade, und nach der Regel für gerade und ungerade Funktionen aus
Abschnitt~\ref{sec-ch15-oscillator} heben sich seine beiden Hälften auf.
```
Reason: the rule trails after the verb in English order; German puts the known rule first.

**F23** · Where: ch18_01.tex:360–362 · Severity: should-fix · Pattern: G
Now:
```tex
Eine Energie als $E_n^{(0)}$ plus eine Korrektur proportional zur Größe der Störung, plus eine
kleinere proportional zu ihrem Quadrat und so fort zu schreiben, ist eine Entwicklung nach einer
kleinen Größe. Nur die erste Korrektur beizubehalten ist die lineare Näherung von
```
Proposed:
```tex
Schreiben wir eine Energie als $E_n^{(0)}$ plus eine Korrektur proportional zur Größe der Störung
plus eine kleinere proportional zu ihrem Quadrat und so fort, so ist das eine Entwicklung nach einer
kleinen Größe. Behalten wir nur die erste Korrektur, so ist das die lineare Näherung von
```
Reason: a 25-word infinitive group as subject; the reader waits for the verb "ist" (stil_de §3).

**F24** · Where: ch18_01.tex:367–368 · Severity: should-fix · Pattern: C
Now:
```tex
Für ein nicht entartetes Niveau, also eines, dessen Energie kein anderes ungestörtes Niveau teilt,
wie jedes Niveau des Kastens und des Oszillators, ist die \term{Korrektur erster Ordnung} der
```
Proposed:
```tex
Ein Niveau ist nicht entartet, wenn kein anderes ungestörtes Niveau dieselbe Energie hat; so ist es
bei jedem Niveau des Kastens und des Oszillators. Für ein solches Niveau ist die \term{Korrektur erster Ordnung} der
```
Reason: in "dessen Energie kein anderes … Niveau teilt" either noun phrase can be the subject; the verb comes after 30 words.

**F25** · Where: ch18_01.tex:377–378 · Severity: suggestion · Pattern: D
Now:
```tex
eine Testenergie im Sinne von
Gl.~\ref{eq-ch18-app-trial};
```
Proposed:
```tex
eine Testenergie nach
Gl.~\ref{eq-ch18-app-trial};
```
Reason: "im Sinne von" is one of the calques the role file names.

**F26** · Where: ch18_01.tex:383–384 · Severity: should-fix · Pattern: C
Now:
```tex
Die Energie eines Übergangs zwischen zwei Niveaus und mit ihr das Licht, das
das Teilchen absorbiert, ändern sich folglich nicht.
```
Proposed:
```tex
Die Energie eines Übergangs zwischen zwei Niveaus und mit ihr das vom Teilchen
absorbierte Licht ändern sich folglich nicht.
```
Reason: "das Licht, das das Teilchen absorbiert": light absorbs the particle or the reverse; both readings are grammatical.

**F27** · Where: ch18_01.tex:387–388 · Severity: should-fix · Pattern: C
Now:
```tex
also von der Wirkung, die die lineare
Testfunktion gezeigt hat.
```
Proposed:
```tex
also von der Wirkung, die wir an der linearen
Testfunktion gesehen haben.
```
Reason: "die die lineare Testfunktion gezeigt hat": subject and object can be swapped.

**F28** · Where: ch18_01.tex:390–391 · Severity: suggestion · Pattern: D
Now:
```tex
Genau das wird aus der unteren
Nullstelle
```
Proposed:
```tex
Zu genau diesem Ausdruck wird die untere
Nullstelle
```
Reason: "Genau das wird aus der Nullstelle" renders "which is what the lower root becomes" and reads first as "that is what comes of it"; the root as subject makes the step plain.

**F29** · Where: ch18_01.tex:393–394 · Severity: should-fix · Pattern: C
Now:
```tex
Das stimmt fast mit den $\val{s181-sl-drop}\,E_1$ überein, um die $E_-$
unter den Wert erster Ordnung, $\val{s181-sl-h11}\,E_1$, gefallen war.
```
Proposed:
```tex
Das stimmt fast mit dem Betrag $\val{s181-sl-drop}\,E_1$ überein, um den der Wert $E_-$
unter den Wert erster Ordnung $\val{s181-sl-h11}\,E_1$ gefallen ist.
```
Reason: "um die $E_-$" reads as article plus noun; the relative pronoun is found only on rereading.

**F30** · Where: ch18_01.tex:397–400 · Severity: should-fix · Pattern: D
Now:
```tex
Verglichen mit den exakten Energien liegt die
erste Ordnung für $\Delta V=E_1$ um $\val{s181-lim-err1}\,E_1$ zu hoch und für
$\Delta V=\val{s181-sl-dv}\,E_1$ um $\val{s181-lim-err2}\,E_1$, bei doppelter Neigung also
\val{s181-lim-ratio}-mal so viel, nahe am Faktor
```
Proposed:
```tex
Gegenüber den exakten Energien liegt die
erste Ordnung für $\Delta V=E_1$ um $\val{s181-lim-err1}\,E_1$ zu hoch und für
$\Delta V=\val{s181-sl-dv}\,E_1$ um $\val{s181-lim-err2}\,E_1$. Bei doppelter Neigung ist der Fehler also
\val{s181-lim-ratio}-mal so groß, nahe am Faktor
```
Reason: "Verglichen mit" calque, and four comparisons in one sentence; the ratio is a new statement.

**F31** · Where: ch18_01.tex:401–402 · Severity: suggestion · Pattern: C
Now:
```tex
Klein heißt hier klein gegenüber dem Abstand der Niveaus, die die Störung
mischt;
```
Proposed:
```tex
Klein heißt hier klein gegenüber dem Abstand der von der Störung gemischten
Niveaus;
```
Reason: "die die Störung mischt": only the singular verb tells subject from object.

**F32** · Where: ch18_01.tex:403–405 · Severity: should-fix · Pattern: E
Now:
```tex
Wird $|H_{12}|$ zu einem beträchtlichen Anteil dieses Abstands, wie für
$\Delta V=\val{s181-c3b-dv}\,E_1$ in \ref{chl-ch18-app-tilt}, wo das Verhältnis von $|H_{12}|$ zum
Abstand \val{s181-c3b-gap} beträgt, so ist die erste Ordnung nicht mehr brauchbar.
```
Proposed:
```tex
Wird $|H_{12}|$ zu einem beträchtlichen Anteil dieses Abstands, so ist die erste Ordnung nicht mehr
brauchbar. Das ist für $\Delta V=\val{s181-c3b-dv}\,E_1$ in \ref{chl-ch18-app-tilt} der Fall, wo das
Verhältnis von $|H_{12}|$ zum Abstand \val{s181-c3b-gap} beträgt.
```
Reason: the "so" of the condition comes after a 25-word insertion with "wie …, wo …".

**F33** · Where: ch18_01.tex:416–417 · Severity: suggestion · Pattern: F
Now:
```tex
Mit demselben Argument, mit $x$ anstelle von
$x^3$, war in Abschnitt~\ref{sec-ch15-oscillator} die mittlere Auslenkung des Oszillators null.
```
Proposed:
```tex
Dasselbe Argument, mit $x$ anstelle von
$x^3$, hat in Abschnitt~\ref{sec-ch15-oscillator} gezeigt, dass die mittlere Auslenkung des Oszillators null ist.
```
Reason: "Mit …, mit …" and "war … null" (a quantity "was zero with an argument") read stiffly.

### ch18_01_practice.tex

**F34** · Where: ch18_01_practice.tex:5–7 · Severity: suggestion · Pattern: C
Now:
```tex
Ein kleiner Term proportional zu $x^3$, zur
potentiellen Energie eines harmonischen Oszillators addiert, lässt jedes Niveau in erster Ordnung
unverschoben,
```
Proposed:
```tex
Addiert man zur
potentiellen Energie eines harmonischen Oszillators einen kleinen Term proportional zu $x^3$, so bleibt jedes Niveau in erster Ordnung
unverschoben,
```
Reason: participle insertion between subject and verb, in English order.

**F35** · Where: ch18_01_practice.tex:10–11 · Severity: suggestion · Pattern: B
Now:
```tex
wird durch den harmonischen Oszillator aus Abschnitt~\ref{sec-ch15-oscillator} beschrieben, mit der
reduzierten Masse $\mu$, der Kraftkonstante $k_\mathrm{f}$ und $\omega=(k_\mathrm{f}/\mu)^{1/2}$.
```
Proposed:
```tex
wird durch den harmonischen Oszillator aus Abschnitt~\ref{sec-ch15-oscillator} mit der
reduzierten Masse $\mu$, der Kraftkonstante $k_\mathrm{f}$ und $\omega=(k_\mathrm{f}/\mu)^{1/2}$ beschrieben.
```
Reason: the symbols belong to the oscillator but trail after the verb.

**F36** · Where: ch18_01_practice.tex:34–36 · Severity: should-fix · Pattern: B
Now:
```tex
(c) Schätzen Sie die Absenkung des Grundzustands in zweiter Ordnung mit
$\psi_2$ als einzigem anderen Niveau, $-(\val{s181-x12}\,\Delta V)^2/(E_2-E_1)$, in
Millielektronvolt ab.}
```
Proposed:
```tex
(c) Schätzen Sie die Absenkung $-(\val{s181-x12}\,\Delta V)^2/(E_2-E_1)$ des Grundzustands in zweiter Ordnung,
mit $\psi_2$ als einzigem anderen Niveau, in
Millielektronvolt ab.}
```
Reason: §3c (P4): the formula names "die Absenkung" but follows "Niveau".

**F37** · Where: ch18_01_practice.tex:40–42 · Severity: suggestion · Pattern: B
Now:
```tex
$\mathrm{e}^{-r/a}$ mit $a=\val{s181-p4-a}a_0$, eine Funktion mit einem Knick am Kern wie die wahre,
aber doppelt so breit (ihre Energie folgt aus den beiden Energien aus
Abschnitt~\ref{sec-ch17-hydrogen}, $E/E_\mathrm{h}=\tfrac{1}{2}(a_0/a)^2-a_0/a$).
```
Proposed:
```tex
$\mathrm{e}^{-r/a}$ mit $a=\val{s181-p4-a}a_0$. Diese Funktion hat wie die wahre einen Knick am Kern,
ist aber doppelt so breit; ihre Energie folgt aus den beiden Energien aus
Abschnitt~\ref{sec-ch17-hydrogen}, $E/E_\mathrm{h}=\tfrac{1}{2}(a_0/a)^2-a_0/a$.
```
Reason: a trailing apposition and a parenthesis stretch the problem's first sentence to 60 words.

**F38** · Where: ch18_01_practice.tex:64–66 · Severity: suggestion · Pattern: C
Now:
```tex
Die Bindung eines polaren zweiatomigen Moleküls,
beschrieben als Oszillator aus Abschnitt~\ref{sec-ch15-oscillator} mit der Kraftkonstante
$k_\mathrm{f}$, befindet sich in einem homogenen elektrischen Feld.
```
Proposed:
```tex
Die Bindung eines polaren zweiatomigen Moleküls
befindet sich in einem homogenen elektrischen Feld; sie wird als Oszillator aus
Abschnitt~\ref{sec-ch15-oscillator} mit der Kraftkonstante $k_\mathrm{f}$ beschrieben.
```
Reason: the participle phrase separates subject and verb by 15 words.

### ch18_01_solutions.tex

**F39** · Where: ch18_01_solutions.tex:49 · Severity: suggestion · Pattern: B
Now:
```tex
mit der richtigen Form, dem Knick und dem exponentiellen Ausläufer, aber der falschen Breite.
```
Proposed:
```tex
mit der richtigen Form (Knick und exponentieller Ausläufer), aber der falschen Breite.
```
Reason: the dative appositions read as a list of four features instead of one feature explained.

### ch18_02.tex

**F40** · Where: ch18_02.tex:8–9 · Severity: should-fix · Pattern: B
Now:
```tex
Beide Elektronen von einem Heliumatom abzulösen kostet \SI{\val{s182-exp-eV1}}{\electronvolt}, die
Summe seiner beiden Ionisierungsenergien.
```
Proposed:
```tex
Beide Elektronen von einem Heliumatom abzulösen kostet \SI{\val{s182-exp-eV1}}{\electronvolt}; das ist die
Summe seiner beiden Ionisierungsenergien.
```
Reason: the trailing ", die Summe …" apposition is the pattern OS marked on p. 365 (P3); the section's first sentence.

**F41** · Where: ch18_02.tex:12 · Severity: suggestion · Pattern: B
Now:
```tex
also \SI{\val{s182-repworth-eV}}{\electronvolt}, mehr als ein Drittel von allem, was das Atom
```
Proposed:
```tex
also \SI{\val{s182-repworth-eV}}{\electronvolt} und damit mehr als ein Drittel von allem, was das Atom
```
Reason: trailing apposition after the value; "und damit" ties the comparison to it.

**F42** · Where: ch18_02.tex:25 · Severity: suggestion · Pattern: B
Now:
```tex
Ein Heliumatom besteht aus einem Kern der Ladung $Ze$, mit $Z=\val{s182-Z}$, und zwei Elektronen.
```
Proposed:
```tex
Ein Heliumatom besteht aus einem Kern der Ladung $Ze$ ($Z=\val{s182-Z}$) und zwei Elektronen.
```
Reason: the comma insertion "mit Z = 2" splits the pair "aus einem Kern … und zwei Elektronen".

**F43** · Where: ch18_02.tex:40–43 · Severity: should-fix · Pattern: C
Now:
```tex
Die Schrödinger-Gleichung zerfiele dann in eine Gleichung pro Elektron,
mit einer Wellenfunktion, die ein Produkt zweier Funktionen ist, und einer Energie, die die Summe
ihrer beiden Energien ist, wie bei der Separation der Variablen in
Abschnitt~\ref{sec-ch15-tunneling}.
```
Proposed:
```tex
Die Schrödinger-Gleichung zerfiele dann wie bei der Separation der Variablen in
Abschnitt~\ref{sec-ch15-tunneling} in eine Gleichung pro Elektron. Die Wellenfunktion wäre ein Produkt
zweier Funktionen und die Energie die Summe ihrer beiden Energien.
```
Reason: two "mit"-attributes with relative clauses ("die die Summe") and a trailing "wie bei …" in one 40-word sentence.

**F44** · Where: ch18_02.tex:66–67 · Severity: should-fix · Pattern: C
Now:
```tex
Die gemessene Energie enthält die Bewegung des Kerns, die sie
um etwa \val{s182-mu-pct}\,\% ändert.
```
Proposed:
```tex
Die Bewegung des Kerns ist in der gemessenen Energie enthalten und ändert sie
um etwa \val{s182-mu-pct}\,\%.
```
Reason: "die sie … ändert": both feminine, so the motion changes the energy or the energy the motion.

**F45** · Where: ch18_02.tex:82–84 · Severity: suggestion · Pattern: E
Now:
```tex
Die beiden
Elektronen können sich das 1s-Orbital teilen, weil ihre Spins entgegengesetzt sind, nach der Regel
aus der allgemeinen Chemie; Abschnitt~\ref{sec-ch18-pauli} erklärt, warum.
```
Proposed:
```tex
Nach der Regel
aus der allgemeinen Chemie können sich die beiden Elektronen das 1s-Orbital teilen, weil ihre Spins
entgegengesetzt sind; Abschnitt~\ref{sec-ch18-pauli} erklärt, warum.
```
Reason: the source of the rule trails after the "weil" clause; German names the known rule first.

**F46** · Where: ch18_02.tex:86–89 · Severity: should-fix · Pattern: C
Now:
```tex
Ihr
Quadrat, $|\psi(1,2)|^2=|\psi_\mathrm{1s}(1)|^2\,|\psi_\mathrm{1s}(2)|^2$, gibt die
Wahrscheinlichkeitsdichte, die Elektronen an zwei Orten anzutreffen, als Produkt zweier getrennter
Dichten an.
```
Proposed:
```tex
Ihr
Quadrat ist die Wahrscheinlichkeitsdichte dafür, die Elektronen an zwei Orten anzutreffen, und
zerfällt in ein Produkt zweier getrennter Dichten:
$|\psi(1,2)|^2=|\psi_\mathrm{1s}(1)|^2\,|\psi_\mathrm{1s}(2)|^2$.
```
Reason: "die Wahrscheinlichkeitsdichte, die Elektronen …" first reads "die" as a relative pronoun; "gibt … an" spans 25 words.

**F47** · Where: ch18_02.tex:102–103 · Severity: suggestion · Pattern: E
Now:
```tex
Die Schätzung liegt weit unter der gemessenen Energie,
und wir brauchen ein Maß für die Abweichung, für diese und für jede spätere Schätzung.
```
Proposed:
```tex
Die Schätzung liegt weit unter der gemessenen Energie.
Für diese und für jede spätere Schätzung brauchen wir ein Maß für die Abweichung.
```
Reason: the trailing "für diese und für jede spätere" is English order.

**F48** · Where: ch18_02.tex:106–107 · Severity: suggestion · Pattern: B
Now:
```tex
Die prozentuale Abweichung einer Schätzung vom Experiment ist
$100\times(E_\mathrm{ber}-E_\mathrm{exp})/|E_\mathrm{exp}|$, der Fehler bezogen auf den Messwert;
```
Proposed:
```tex
Die prozentuale Abweichung einer Schätzung vom Experiment ist der Fehler bezogen auf den Messwert,
$100\times(E_\mathrm{ber}-E_\mathrm{exp})/|E_\mathrm{exp}|$;
```
Reason: the verbal definition trails after the formula; German defines in words first.

**F49** · Where: ch18_02.tex:110–111 · Severity: suggestion · Pattern: B
Now:
```tex
dass die Schätzung über der gemessenen Energie liegt,
näher an null, und die Elektronen zu schwach bindet.
```
Proposed:
```tex
dass die Schätzung über der gemessenen Energie und damit
näher an null liegt und die Elektronen zu schwach bindet.
```
Reason: ", näher an null," hangs between the two verbs of the "dass" clause.

**F50** · Where: ch18_02.tex:129–130 · Severity: suggestion · Pattern: C
Now:
```tex
Abschnitt~\ref{sec-ch18-approx}, die wir hier für alle wiederholen, die ihn zunächst übersprungen
haben.
```
Proposed:
```tex
Abschnitt~\ref{sec-ch18-approx}. Wir wiederholen sie hier für alle, die jenen Abschnitt zunächst übersprungen
haben.
```
Reason: two relative clauses in a row ("die wir …, die ihn …") with different antecedents.

**F51** · Where: ch18_02.tex:138–139 · Severity: should-fix · Pattern: C
Now:
```tex
die mittlere Abstoßung zwischen zwei Elektronen, die beide 1s-Orbitale der Ladung $Z$ besetzen, und
um sie zu berechnen, brauchen wir
```
Proposed:
```tex
die mittlere Abstoßung zwischen zwei Elektronen, die sich beide in 1s-Orbitalen der Ladung $Z$ befinden.
Um sie zu berechnen, brauchen wir
```
Reason: "die beide 1s-Orbitale … besetzen" reads first as "who occupy both 1s orbitals"; then a ", und um" chain.

**F52** · Where: ch18_02.tex:145–147 · Severity: should-fix · Pattern: B
Now:
```tex
Bei zwei Elektronen zählt jedes Paar von Orten,
einer für jedes Elektron, gewichtet mit $|\psi_\mathrm{1s}(1)|^2|\psi_\mathrm{1s}(2)|^2$, der
Wahrscheinlichkeitsdichte dafür, Elektron 1 am ersten und Elektron 2 am zweiten Ort anzutreffen.
```
Proposed:
```tex
Bei zwei Elektronen zählt jedes Paar von Orten,
einer für jedes Elektron. Gewichtet wird jedes Paar mit der Wahrscheinlichkeitsdichte
$|\psi_\mathrm{1s}(1)|^2|\psi_\mathrm{1s}(2)|^2$ dafür, Elektron 1 am ersten und Elektron 2 am zweiten Ort anzutreffen.
```
Reason: apposition, participle and a second apposition after the formula pile up after the verb (§3c).

**F53** · Where: ch18_02.tex:206 · Severity: suggestion · Pattern: B
Now:
```tex
aber die Ladung $Z$ in jedem Orbital, $\mathrm{e}^{-Zr/a_0}$, durch einen einstellbaren Parameter
```
Proposed:
```tex
aber in jedem Orbital $\mathrm{e}^{-Zr/a_0}$ die Ladung $Z$ durch einen einstellbaren Parameter
```
Reason: the comma-set formula separates "die Ladung" from "durch"; it reads better directly after "Orbital".

**F54** · Where: ch18_02.tex:223–224 · Severity: should-fix · Pattern: B
Now:
```tex
Größe, und die Abstoßung, Gl.~\ref{eq-ch18-hel-repulsion} mit $Z_\mathrm{eff}$ anstelle von $Z$, wie
der Kehrwert der Größe allein.
```
Proposed:
```tex
Größe, die Abstoßung (Gl.~\ref{eq-ch18-hel-repulsion} mit $Z_\mathrm{eff}$ anstelle von $Z$) wie
der Kehrwert der Größe allein.
```
Reason: in an elliptical clause without verb, the comma apposition makes "Gl. … wie der Kehrwert" read as one phrase.

**F55** · Where: ch18_02.tex:272 · Severity: suggestion · Pattern: C
Now:
```tex
kaum, während sie die Abstoßung proportional senkt.
```
Proposed:
```tex
kaum, senkt aber die Abstoßung proportional.
```
Reason: "während sie" can point to Ausdehnung or Summe.

**F56** · Where: ch18_02.tex:341–342 · Severity: suggestion · Pattern: A
Now:
```tex
jedes Orbital in eine einzige Exponentialfunktion gezwängt wird, und ein Orbitalprodukt mit einem
besser geformten Orbital gewinnt ihn zurück.
```
Proposed:
```tex
jedes Orbital in eine einzige Exponentialfunktion gezwängt wird; ein Orbitalprodukt mit einem
besser geformten Orbital gewinnt diesen Teil zurück.
```
Reason: ", und … gewinnt ihn zurück": "ihn" must reach back over the "dass" clause to "Teil".

**F57** · Where: ch18_02.tex:344–346 · Severity: should-fix · Pattern: A
Now:
```tex
Reale Elektronen halten mehr Abstand voneinander, als
ein gemeinsames Orbital zulässt, was ihre Abstoßung weiter senkt, und um diesen Teil zu beschreiben,
braucht man
```
Proposed:
```tex
Reale Elektronen halten mehr Abstand voneinander, als
ein gemeinsames Orbital zulässt, und senken so ihre Abstoßung weiter. Um diesen Teil zu beschreiben,
braucht man
```
Reason: "als …, was …, und um … zu beschreiben, braucht man" chains four clauses.

**F58** · Where: ch18_02.tex:371–373 · Severity: should-fix · Pattern: C
Now:
```tex
Multiplizieren beider Seiten mit $n^2/(hcR_\infty)$ und Ziehen
der Quadratwurzel machen aus der Energie $E_\mathrm{b}$, die nötig ist, um ein äußeres Elektron aus
seinem Orbital zu entfernen, eine effektive Ladung,
```
Proposed:
```tex
Dabei ist $E_\mathrm{b}$ die Energie, die nötig ist, um ein äußeres Elektron aus seinem Orbital zu
entfernen. Multiplizieren beider Seiten mit $n^2/(hcR_\infty)$ und Ziehen der Quadratwurzel machen
aus dieser Energie eine effektive Ladung,
```
Reason: "machen aus … eine effektive Ladung" encloses a relative clause and an infinitive group (20 words).

**F59** · Where: ch18_02.tex:380–382 · Severity: suggestion · Pattern: E
Now:
```tex
Sie ist die
Ladung, die mit der wasserstoffähnlichen Formel eine gemessene Energie wiedergeben würde, kein
Parameter eines optimierten Orbitals.
```
Proposed:
```tex
Sie ist kein
Parameter eines optimierten Orbitals, sondern die Ladung, mit der die wasserstoffähnliche Formel
eine gemessene Energie wiedergeben würde.
```
Reason: "…, kein Parameter" trails; "nicht …, sondern" (stil_de §3). The proposal also removes "die … eine gemessene Energie", where "die" could be subject or object.

**F60** · Where: ch18_02.tex:405–406 · Severity: should-fix · Pattern: B
Now:
```tex
Rumpfelektronen enthält, etwa \val{s182-f2-ratio}-mal so lange wie das 2p-Elektron mit seinen
\val{s182-f2-f2p}\,\%.
```
Proposed:
```tex
Rumpfelektronen enthält. Das ist etwa \val{s182-f2-ratio}-mal so lange wie das 2p-Elektron mit seinen
\val{s182-f2-f2p}\,\%.
```
Reason: the comparison trails after the separable verb "hält … auf" and a relative clause; it attaches to "Rumpfelektronen".

**F61** · Where: ch18_02.tex:414–415 · Severity: suggestion · Pattern: B
Now:
```tex
außen als das der 2p-Kurve, im Modell bei $\val{s182-f2-outer2s}\,a_0$ gegenüber
$\val{s182-f2-max2p}\,a_0$, und doch
```
Proposed:
```tex
außen als das der 2p-Kurve (im Modell bei $\val{s182-f2-outer2s}\,a_0$ gegenüber
$\val{s182-f2-max2p}\,a_0$), und doch
```
Reason: the values interrupt the contrast "weiter außen …, und doch"; parentheses keep it readable.

**F62** · Where: ch18_02.tex:434–435 · Severity: suggestion · Pattern: C
Now:
```tex
jedem äußeren Elektron des Lithiums die Ladung 1, die nur das 3d-Elektron außerhalb des Rumpfs
tatsächlich zeigt;
```
Proposed:
```tex
jedem äußeren Elektron des Lithiums die Ladung 1; tatsächlich zeigt nur das 3d-Elektron außerhalb
des Rumpfs diesen Wert;
```
Reason: "die nur das 3d-Elektron … zeigt": "die" and "das 3d-Elektron" can each be subject.

### ch18_02_practice.tex

**F63** · Where: ch18_02_practice.tex:22 · Severity: suggestion · Pattern: D
Now:
```tex
lässt stattdessen $n$ sich ändern.
```
Proposed:
```tex
lässt stattdessen $n$ variieren.
```
Reason: "lässt n sich ändern" is a literal "lets n change"; the reflexive in this position reads clumsily.

### ch18_02_solutions.tex

**F64** · Where: ch18_02_solutions.tex:8–9 · Severity: suggestion · Pattern: C
Now:
```tex
Das erste Elektron wird durch das zweite
vom Kern abgeschirmt und von ihm abgestoßen, also ist es viel weniger fest gebunden.
```
Proposed:
```tex
Das zweite Elektron schirmt das erste
vom Kern ab und stößt es ab; deshalb ist das erste viel weniger fest gebunden.
```
Reason: "von ihm abgestoßen" can point to the nearer "Kern"; the active voice removes the doubt.

### ch18_03.tex

**F65** · Where: ch18_03.tex:17–18 · Severity: suggestion · Pattern: A
Now:
```tex
Die Regel, die das bewirkt, folgt daraus, dass Elektronen nicht unterscheidbar sind, und sie
begrenzt jedes Orbital auf zwei Elektronen.
```
Proposed:
```tex
Die Regel, die das bewirkt, folgt daraus, dass Elektronen nicht unterscheidbar sind. Sie
begrenzt jedes Orbital auf zwei Elektronen.
```
Reason: after "Elektronen … sind, und sie" the reader first takes "sie" for the electrons.

**F66** · Where: ch18_03.tex:31 · Severity: suggestion · Pattern: A
Now:
```tex
tragen Elektronen keine Nummern, und das Vertauschen zweier Elektronen erzeugt
```
Proposed:
```tex
tragen Elektronen keine Nummern. Das Vertauschen zweier Elektronen erzeugt
```
Reason: a 45-word sentence; the second statement stands better alone.

**F67** · Where: ch18_03.tex:64–65 · Severity: should-fix · Pattern: A
Now:
```tex
uns, wo Elektron 1 wahrscheinlich anzutreffen ist, und auch die $z$-Komponente seines Spins, und wir
kürzen es als $1\mathrm{s}\alpha(1)$ ab.
```
Proposed:
```tex
uns, wo Elektron 1 wahrscheinlich anzutreffen ist und welche $z$-Komponente sein Spin hat. Wir
kürzen es als $1\mathrm{s}\alpha(1)$ ab.
```
Reason: "sagt uns, wo …, und auch die z-Komponente" joins a clause and a noun as objects, then ", und wir" follows.

**F68** · Where: ch18_03.tex:72–73 · Severity: suggestion · Pattern: C
Now:
```tex
für den Grundzustand $1\mathrm{s}\alpha(1)\,1\mathrm{s}\beta(2)$ nahe, der Elektron 1 in
$1\mathrm{s}\alpha$ und Elektron 2 in $1\mathrm{s}\beta$ setzt.
```
Proposed:
```tex
für den Grundzustand $1\mathrm{s}\alpha(1)\,1\mathrm{s}\beta(2)$ nahe. Dieser Ansatz setzt Elektron 1 in
$1\mathrm{s}\alpha$ und Elektron 2 in $1\mathrm{s}\beta$.
```
Reason: the relative "der" after "nahe" can point to "Ansatz" or "Grundzustand".

**F69** · Where: ch18_03.tex:89–90 · Severity: suggestion · Pattern: E
Now:
```tex
Sind die beiden Zeilen gleich oder
die beiden Spalten, so heben sich
```
Proposed:
```tex
Sind die beiden Zeilen oder
die beiden Spalten gleich, so heben sich
```
Reason: "gleich oder die beiden Spalten" copies the English afterthought "or the two columns".

**F70** · Where: ch18_03.tex:181–182 · Severity: suggestion · Pattern: B
Now:
```tex
und das dritte muss in die Schale mit $n=2$, weiter außen und durch das
1s-Paar abgeschirmt (Abschnitt~\ref{sec-ch18-helium}).
```
Proposed:
```tex
und das dritte muss in die Schale mit $n=2$. Dort sitzt es weiter außen und ist durch das
1s-Paar abgeschirmt (Abschnitt~\ref{sec-ch18-helium}).
```
Reason: the trailing participles read as describing the shell, not the electron.

**F71** · Where: ch18_03.tex:191–193 · Severity: should-fix · Pattern: E
Now:
```tex
Dasselbe gilt für $\beta(1)\beta(2)$ und
für $[\alpha(1)\beta(2)+\beta(1)\alpha(2)]/\sqrt{2}$, für Letzteres, obwohl jeder seiner Terme
entgegengesetzte Werte von $m_s$ hat.
```
Proposed:
```tex
Dasselbe gilt für $\beta(1)\beta(2)$ und
auch für $[\alpha(1)\beta(2)+\beta(1)\alpha(2)]/\sqrt{2}$, obwohl in dieser Kombination jeder Term
entgegengesetzte Werte von $m_s$ hat.
```
Reason: "für …, für Letzteres, obwohl" renders "the second although"; the reader stops at the repeated "für".

**F72** · Where: ch18_03.tex:201 · Severity: suggestion · Pattern: D
Now:
```tex
Folge von Gl.~\ref{eq-ch18-pau-anti} für die schon vorhandenen elektrischen Kräfte.
```
Proposed:
```tex
Auswirkung von Gl.~\ref{eq-ch18-pau-anti} auf die schon vorhandenen elektrischen Kräfte.
```
Reason: "Folge von Gl. … für die Kräfte" first reads as "the equation for the forces".

**F73** · Where: ch18_03.tex:217–218 · Severity: should-fix · Pattern: B
Now:
```tex
Das Ergebnis ist eine \term{Elektronenkonfiguration}, eine Liste der besetzten
Unterschalen mit der Zahl der Elektronen in jeder, hochgestellt geschrieben.
```
Proposed:
```tex
Das Ergebnis ist eine \term{Elektronenkonfiguration}: eine Liste der besetzten
Unterschalen, in der die Zahl der Elektronen jeder Unterschale hochgestellt steht.
```
Reason: the trailing participle "hochgestellt geschrieben" has no clear noun.

**F74** · Where: ch18_03.tex:221–222 · Severity: suggestion · Pattern: F
Now:
```tex
folgt aus der Durchdringung aus
Abschnitt~\ref{sec-ch18-helium}.
```
Proposed:
```tex
folgt aus der in
Abschnitt~\ref{sec-ch18-helium} besprochenen Durchdringung.
```
Reason: "aus der Durchdringung aus Abschnitt" uses "aus" twice in two senses.

**F75** · Where: ch18_03.tex:239–240 · Severity: suggestion · Pattern: C
Now:
```tex
Das ist die Hundsche Regel der allgemeinen Chemie, die
Abschnitt~\ref{sec-ch18-terms} mit Termsymbolen erklärt.
```
Proposed:
```tex
Das ist die Hundsche Regel der allgemeinen Chemie;
Abschnitt~\ref{sec-ch18-terms} erklärt diese Regel mit Termsymbolen.
```
Reason: "die" can point to "Regel" or "Chemie", and with an article-less "Abschnitt" it can be subject or object.

**F76** · Where: ch18_03.tex:295 · Severity: suggestion · Pattern: B
Now:
```tex
beginnen, weiter außen und durch die zehn Elektronen innerhalb davon abgeschirmt.
```
Proposed:
```tex
beginnen; es sitzt weiter außen und ist durch die zehn Elektronen innerhalb davon abgeschirmt.
```
Reason: as in F70, the trailing participles attach to the shell rather than the electron.

**F77** · Where: ch18_03.tex:303–305 · Severity: suggestion · Pattern: F
Now:
```tex
gefüllte Quadrate markieren die Edelgase, offene Dreiecke
  die Alkalimetalle, und die grauen Beschriftungen markieren die Einbrüche bei Bor, Sauerstoff,
  Aluminium, Schwefel und Gallium; eine Klammer markiert die 3d-Metalle, Scandium bis Zink.}
```
Proposed:
```tex
gefüllte Quadrate markieren die Edelgase, offene Dreiecke
  die Alkalimetalle, graue Beschriftungen die Einbrüche bei Bor, Sauerstoff,
  Aluminium, Schwefel und Gallium; eine Klammer kennzeichnet die 3d-Metalle von Scandium bis Zink.}
```
Reason: "markieren" three times in one sentence; the second can be elided as the first already is.

**F78** · Where: ch18_03.tex:335–336 · Severity: suggestion · Pattern: B
Now:
```tex
gängiges Maß der Größe ist die halbe Bindungslänge eines Moleküls $\mathrm{X_2}$ mit Einfachbindung,
aufgeführt in Tabelle~\ref{tab-ch18-pau-size} für die Gruppen 1 und 17.
```
Proposed:
```tex
gängiges Maß der Größe ist die halbe Bindungslänge eines Moleküls $\mathrm{X_2}$ mit Einfachbindung;
Tabelle~\ref{tab-ch18-pau-size} führt diese Werte für die Gruppen 1 und 17 auf.
```
Reason: trailing participle "aufgeführt in …" after "Einfachbindung".

**F79** · Where: ch18_03.tex:376–380 · Severity: should-fix · Pattern: E
Now:
```tex
In den schweren Atomen der sechsten Periode wächst die quadratisch gemittelte Geschwindigkeit eines
1s-Elektrons, im Wasserstoff gleich $c/\val{s183-inv-alpha}$ (Abschnitt~\ref{sec-ch17-spin}), mit
der Kernladung auf eine typische Geschwindigkeit von etwa $v/c\approx Z/\val{s183-inv-alpha}$, im
Quecksilber mehr als die halbe Lichtgeschwindigkeit ($Z=\val{s183-z-hg}$,
$v/c\approx\val{s183-vc-hg-text}$).
```
Proposed:
```tex
Im Wasserstoff ist die quadratisch gemittelte Geschwindigkeit eines 1s-Elektrons gleich
$c/\val{s183-inv-alpha}$ (Abschnitt~\ref{sec-ch17-spin}). In den schweren Atomen der sechsten Periode
wächst sie mit der Kernladung auf eine typische Geschwindigkeit von etwa
$v/c\approx Z/\val{s183-inv-alpha}$; im Quecksilber ($Z=\val{s183-z-hg}$,
$v/c\approx\val{s183-vc-hg-text}$) ist das mehr als die halbe Lichtgeschwindigkeit.
```
Reason: two inserted appositions in a 50-word sentence; the known hydrogen value comes first in German order.

### ch18_03_practice.tex

**F80** · Where: ch18_03_practice.tex:6–7 · Severity: suggestion · Pattern: C
Now:
```tex
eine abstoßende Kraft zwischen ihnen vor, die
Elektronen mit entgegengesetzten Spins nicht spüren.
```
Proposed:
```tex
eine abstoßende Kraft zwischen ihnen vor, von der
Elektronen mit entgegengesetzten Spins nichts spüren.
```
Reason: "die Elektronen" first reads as article plus noun, not as relative pronoun plus subject.

### ch18_03_solutions.tex

**F81** · Where: ch18_03_solutions.tex:9–10 · Severity: suggestion · Pattern: E
Now:
```tex
Die Form der erlaubten Wellenfunktion
hält sie auseinander, keine abstoßende Kraft.}
```
Proposed:
```tex
Nicht eine abstoßende Kraft hält sie
auseinander, sondern die Form der erlaubten Wellenfunktion.}
```
Reason: the trailing ", keine abstoßende Kraft" renders "not a push"; German uses "nicht …, sondern" (stil_de §3).

**F82** · Where: ch18_03_solutions.tex:16–17 · Severity: suggestion · Pattern: B
Now:
```tex
Es ähnelt Kupfer, $\val{s183-cfg-cu}$, dem Element darüber, mit einer vollen
3d-Unterschale und einem einzelnen 4s-Elektron.
```
Proposed:
```tex
Es ähnelt Kupfer, dem Element darüber: Dessen Konfiguration
$\val{s183-cfg-cu}$ hat eine volle 3d-Unterschale und ein einzelnes 4s-Elektron.
```
Reason: three appositions in a row, and the "mit" phrase attaches to "Element" rather than to the configuration.

**F83** · Where: ch18_03_solutions.tex:110–111 · Severity: suggestion · Pattern: C
Now:
```tex
enthalten mehr Ladung, die
es erreichen kann.
```
Proposed:
```tex
enthalten mehr Ladung in seiner
Reichweite.
```
Reason: "Ladung, die es erreichen kann": "die" and "es" can each be the subject.

### ch18_04.tex

**F84** · Where: ch18_04.tex:15–16 · Severity: suggestion · Pattern: E
Now:
```tex
Um alle fünf zu bezeichnen, addieren wir die Drehimpulse der Elektronen, mit dem
Vektormodell aus Abschnitt~\ref{sec-ch16-angmom} und dem Spin aus Abschnitt~\ref{sec-ch17-spin}.
```
Proposed:
```tex
Um alle fünf zu bezeichnen, addieren wir die Drehimpulse der Elektronen mithilfe des
Vektormodells aus Abschnitt~\ref{sec-ch16-angmom} und des Spins aus Abschnitt~\ref{sec-ch17-spin}.
```
Reason: ", mit dem Vektormodell … und dem Spin" trails as an afterthought ("using …").

**F85** · Where: ch18_04.tex:30–31 · Severity: suggestion · Pattern: B
Now:
```tex
drei tiefsten Niveaus über nur \SI{\val{s184-c-p2}}{\per\centi\metre}, einen um etwa den Faktor
\val{s184-c-ratio} kleineren Bereich.
```
Proposed:
```tex
drei tiefsten Niveaus über einen Bereich von nur \SI{\val{s184-c-p2}}{\per\centi\metre}, der um etwa den Faktor
\val{s184-c-ratio} kleiner ist.
```
Reason: trailing apposition with a participle chain before its noun ("einen um … kleineren Bereich").

**F86** · Where: ch18_04.tex:67–68 · Severity: should-fix · Pattern: D
Now:
```tex
Eine gefüllte Unterschale kann ihre Elektronen nur auf eine Weise unterbringen, mit jedem Wert von
$m_l$ einmal mit jedem Spin besetzt;
```
Proposed:
```tex
Eine gefüllte Unterschale kann ihre Elektronen nur auf eine Weise unterbringen: Jeder Wert von
$m_l$ ist einmal mit jedem Spin besetzt;
```
Reason: "mit jedem Wert … einmal mit jedem Spin besetzt" is an English absolute construction with no German subject.

**F87** · Where: ch18_04.tex:97–98 · Severity: suggestion · Pattern: A
Now:
```tex
das Pauli-Prinzip muss also einige davon entfernen, und
um zu sehen, welche, zählen wir
```
Proposed:
```tex
das Pauli-Prinzip muss also einige davon entfernen.
Um zu sehen, welche, zählen wir
```
Reason: ", und um zu sehen, welche," piles a third clause onto a semicolon sentence.

**F88** · Where: ch18_04.tex:108–109 · Severity: should-fix · Pattern: B
Now:
```tex
Objekten auszuwählen ist die Abzählung von Gl.~\ref{eq-ch04-spo-binom}, mit sechs Spinorbitalen,
von denen zwei ausgewählt werden, anstelle der Moleküle:
```
Proposed:
```tex
Objekten auszuwählen ist die Abzählung von Gl.~\ref{eq-ch04-spo-binom}; an die Stelle der Moleküle
treten sechs Spinorbitale, von denen zwei ausgewählt werden:
```
Reason: "mit sechs Spinorbitalen, von denen …, anstelle der Moleküle" splits "mit … anstelle" around a relative clause.

**F89** · Where: ch18_04.tex:177–178 · Severity: suggestion · Pattern: B
Now:
```tex
Der eine Mikrozustand, der in der Zählung übrig
bleibt, mit $M_L=0$ und $M_S=0$, steht für einen ${}^{1}\mathrm{S}$-Term.
```
Proposed:
```tex
Der eine Mikrozustand mit $M_L=0$ und $M_S=0$, der in der Zählung übrig
bleibt, steht für einen ${}^{1}\mathrm{S}$-Term.
```
Reason: §3c: the values identify the microstate and belong right after it, not after the relative clause.

**F90** · Where: ch18_04.tex:193 · Severity: suggestion · Pattern: F
Now:
```tex
(Abschnitt~\ref{sec-ch18-pauli}), aus der das Pauli-Prinzip folgt.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch18-pauli}), aus der das Pauli-Prinzip hervorgeht.
```
Reason: "Folge … folgt" in one sentence.

**F91** · Where: ch18_04.tex:242–243 · Severity: suggestion · Pattern: C
Now:
```tex
Die erste Regel beruht auf dem Austausch, der Folge der antisymmetrischen Wellenfunktion, die
Abschnitt~\ref{sec-ch18-pauli} beschreibt.
```
Proposed:
```tex
Die erste Regel beruht auf dem Austausch (Abschnitt~\ref{sec-ch18-pauli}), der Folge der
antisymmetrischen Wellenfunktion.
```
Reason: "die Abschnitt … beschreibt": "die" can point to "Folge" or "Wellenfunktion" and be subject or object.

**F92** · Where: ch18_04.tex:253 · Severity: suggestion · Pattern: C
Now:
```tex
\SI{\val{s184-mag-r}}{\pico\metre}, einem als typische Atomgröße gewählten Abstand.
```
Proposed:
```tex
\SI{\val{s184-mag-r}}{\pico\metre}; diesen Abstand wählen wir als typische Atomgröße.
```
Reason: trailing apposition with a participle chain before the noun.

**F93** · Where: ch18_04.tex:275 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s184-c-int10}}{\per\centi\metre}, ein Verhältnis von \val{s184-c-intratio}.
```
Proposed:
```tex
\SI{\val{s184-c-int10}}{\per\centi\metre}; ihr Verhältnis ist \val{s184-c-intratio}.
```
Reason: trailing apposition ", ein Verhältnis von …" (P3).

**F94** · Where: ch18_04.tex:304 · Severity: suggestion · Pattern: C
Now:
```tex
nämlich die eine Einheit des Drehimpulses, die das Photon trägt.
```
Proposed:
```tex
nämlich die eine Einheit des Drehimpulses, die vom Photon getragen wird.
```
Reason: "die das Photon trägt": "die" and "das Photon" can each be the subject.

**F95** · Where: ch18_04.tex:356 · Severity: should-fix · Pattern: C
Now:
```tex
keine Linie zum Grundniveau, welche die Regel für $J$ erlaubt.
```
Proposed:
```tex
keine Linie zum Grundniveau, die nach der Regel für $J$ erlaubt wäre.
```
Reason: "welche die Regel … erlaubt": both feminine, so the line could allow the rule.

**F96** · Where: ch18_04.tex:361–362 · Severity: should-fix · Pattern: C
Now:
```tex
also emittiert fast jedes Atom, das es in der Entladung erreicht, schließlich ein Photon dieser
Wellenlänge, und die langsamere Emission verzögert das nur.
```
Proposed:
```tex
also emittiert fast jedes Atom, das in der Entladung auf dieses Niveau gelangt, schließlich ein Photon dieser
Wellenlänge; die langsamere Emission verzögert das nur.
```
Reason: "das es … erreicht": atom and level are both neuter, so either reaches the other.

**F97** · Where: ch18_04.tex:366–367 · Severity: suggestion · Pattern: C
Now:
```tex
welche Paare
davon seine Linien verbinden;
```
Proposed:
```tex
welche Paare
davon durch seine Linien verbunden sind;
```
Reason: "welche Paare seine Linien verbinden": both plural, so pairs and lines can swap roles.

**F98** · Where: ch18_04.tex:388–389 · Severity: suggestion · Pattern: B
Now:
```tex
folgt aus dem Boltzmann-Faktor aus Abschnitt~\ref{sec-ch11-collisions},
pro Atom geschrieben, mit $k_\mathrm{B}T$ anstelle von $RT$
```
Proposed:
```tex
folgt aus dem Boltzmann-Faktor aus Abschnitt~\ref{sec-ch11-collisions},
wenn wir diesen Faktor pro Atom schreiben, also mit $k_\mathrm{B}T$ anstelle von $RT$
```
Reason: two trailing participle phrases after the reference; the second clause makes clear what is written per atom.

### ch18_04_practice.tex

**F99** · Where: ch18_04_practice.tex:9 · Severity: suggestion · Pattern: E
Now:
```tex
Grundniveau, mit seinem Wert von $J$, für Bor
```
Proposed:
```tex
Grundniveau einschließlich seines Werts von $J$ für Bor
```
Reason: the comma insertion is the English "with its value of J"; German integrates it.

### ch18_04_solutions.tex

**F100** · Where: ch18_04_solutions.tex:21–23 · Severity: suggestion · Pattern: B
Now:
```tex
Dem Fluor fehlt ein Elektron zur vollen Unterschale, und es verhält sich wie
ein einzelnes Elektron, ein ${}^{2}\mathrm{P}$-Term, nun mit dem größeren $J$ als tiefstem:
${}^{2}\mathrm{P}_{3/2}$.
```
Proposed:
```tex
Dem Fluor fehlt ein Elektron zur vollen Unterschale, und es verhält sich wie
ein einzelnes Elektron: Es hat einen ${}^{2}\mathrm{P}$-Term, nun mit dem größeren $J$ als tiefstem
Niveau, ${}^{2}\mathrm{P}_{3/2}$.
```
Reason: the apposition equates "ein einzelnes Elektron" with "ein Term".

**F101** · Where: ch18_04_solutions.tex:44 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s184-p5-lam}}{\nano\metre}$, im nahen Infrarot, knapp jenseits des roten Endes des
```
Proposed:
```tex
${}=\SI{\val{s184-p5-lam}}{\nano\metre}$; sie liegt im nahen Infrarot, knapp jenseits des roten Endes des
```
Reason: the location of the line trails after the result without a verb.

**F102** · Where: ch18_04_solutions.tex:97–98 · Severity: suggestion · Pattern: C
Now:
```tex
sich die beiden Elektronen einen Satz von Spinorbitalen, und die Mikrozustände, die eines davon
zweimal verwenden würden, wie der, den ${}^{3}\mathrm{D}$ braucht, existieren nicht.}
```
Proposed:
```tex
sich die beiden Elektronen einen Satz von Spinorbitalen. Mikrozustände, die eines davon
zweimal verwenden würden, existieren dort nicht; dazu gehört der Mikrozustand, den ${}^{3}\mathrm{D}$ braucht.}
```
Reason: "die …, wie der, den …," nests three relative pronouns before the verb "existieren".

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 3 | 7 | 10 |
| B trailing appositions, formulas or values misplaced (§3c) | 10 | 23 | 33 |
| C nested relatives, participle chains, ambiguous pronouns | 15 | 17 | 32 |
| D calques | 3 | 4 | 7 |
| E English information order | 4 | 9 | 13 |
| F same stem twice | 0 | 6 | 6 |
| G nominal style | 1 | 0 | 1 |
| **Total** | **36** | **66** | **102** |

By file: 18.1 has 17 should-fix and 16 suggestions, 18.2 has 10 and 13, 18.3 has 4 and 11, 18.4 has 4 and 11; the
practice items and solutions together have 1 should-fix (F36) and 15 suggestions; the opener has none.

Paragraphs: 227 units (prose blocks of the four sections and the opener, figure and table blocks, boxes, and each
practice item and solution counted once; counted by script). 32 contain at least one should-fix: **14.1 %**. With
suggestions, 87 units (38.3 %) carry a flag.

Not flagged on purpose: locked terms; the book's "wir"/"Sie" register; "Ihr"/"Ihre" at the start of a sentence where
the antecedent is the subject of the sentence before; short "die … ist" relatives with a copula, which cannot swap
subject and object; post-display appositions such as "…, die Säkulargleichungen," before an equation (§3c allows
them); the many ", und" sentences that a German author would also write; and sentences I would merely phrase
differently.

## Verdict

Chapter 18 is correct, terminologically clean German, and the worked examples and derivations read well. To a German
professor of physical chemistry it still reads like a careful translation in about one paragraph in seven,
concentrated in 18.1 (half of all should-fix flags) and in the longer explanatory paragraphs of 18.2. The dominant
faults are relative pronouns that can be read as subject or object ("die die Schar zulässt", "das das Teilchen
absorbiert", "die sie senkt", "das es erreicht"), the pattern OS's Chapter 10 judgment singled out, followed by
trailing appositions and values after the verb (§3c). 18.3 and 18.4 and the practice and solution files need only
light touches.

## For OS

None. Every proposed rewrite was checked against `book/src/ch18_*.tex`; each keeps all statements, conditions,
signs and numbers. A few rewrites add a word the English carries by word order or punctuation: "damit" (F41, F49),
"Dabei" (F58), "der Fall" (F32), "aber" (F55), "auch" (F71), "dort" (F102), "besprochenen" (F74, for "of
Section 18.2"), "mithilfe" (F84, for "using"). F33 keeps the German perspective of the original ("mit $x$ anstelle von
$x^3$"), where the English says "with $x^3$ in place of $x$"; the meaning is unchanged.
