# Fluency flags, Chapter 2 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, the role file, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/spec/termbase_de_book.md` (sections A, B
  Kapitel 0–2, F, G, H, I), `translations/de/checks/ch10/fluency_sample_os.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch02_opener.tex`,
  `ch02_01.tex` … `ch02_05.tex`, `ch02_01_practice.tex` … `ch02_05_practice.tex`, `ch02_01_solutions.tex` …
  `ch02_05_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are code blocks; line breaks inside them are the file's own line breaks, so each
  **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`,
  `\label`, `\term` and all math are kept; no number is typed. The flags in "For OS" at the end are not for the fixer.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and ambiguous pronouns; (D) calques; (E) English
  information order; (F) the same stem twice; (G) nominal style.
- Pronoun rule (0.2): no proposal leaves a relative pronoun that can point to two nouns or be read as subject and
  object. Several flags exist mainly to remove such a pronoun or a subject–object ambiguity from the current text
  (F8, F11, F12, F13, F23, F28, F29, F36, F37, F51, F61, F66, F74).
- Every proposal was checked against `book/src/ch02_*.tex` afterward; each keeps all statements, conditions, signs and
  numbers. Connectives added for clarity where the English carries the link by word order: "Entsprechend" (F49),
  "nämlich" (F44, replacing "denn"), "also" (F42, F59), "positiv" (F9, which the English "counts" implies).

## Flags

### ch02_opener.tex

**F1** · Where: ch02_opener.tex:4–5 · Severity: suggestion · Pattern: E
Now:
```tex
Regel: Energie geht als Wärme und als
Arbeit zwischen einem System und seiner Umgebung über, und nichts davon entsteht oder geht verloren.
```
Proposed:
```tex
Regel: Zwischen einem System und seiner Umgebung geht Energie als Wärme
und als Arbeit über; dabei wird keine Energie erzeugt, und keine geht verloren.
```
Reason: "nichts davon entsteht" renders "none of it is created"; German says it of the energy itself.

### ch02_01.tex

**F2** · Where: ch02_01.tex:7–9 · Severity: suggestion · Pattern: A
Now:
```tex
Eine Heizplatte unter dem
Becherglas etwa überträgt Energie auf das Wasser, weil die Platte heißer ist, und ein Rührer, den
ein Motor antreibt, überträgt Energie,
```
Proposed:
```tex
Eine Heizplatte unter dem
Becherglas etwa überträgt Energie auf das Wasser, weil die Platte heißer ist. Ein Rührer, den
ein Motor antreibt, überträgt Energie,
```
Reason: two complete examples in one 35-word chain; each reads better as its own sentence.

**F3** · Where: ch02_01.tex:14–15 · Severity: suggestion · Pattern: A
Now:
```tex
Systems und die Energie, die als Wärme oder Arbeit über seine Grenze geht, und der erste Hauptsatz
der Thermodynamik verknüpft beides.
```
Proposed:
```tex
Systems und die Energie, die als Wärme oder Arbeit über seine Grenze geht. Der erste Hauptsatz
der Thermodynamik verknüpft beides.
```
Reason: after a relative clause the ", und der erste Hauptsatz" first reads as a third object of "verfolgt".

**F4** · Where: ch02_01.tex:23–24 · Severity: suggestion · Pattern: E
Now:
```tex
Sie kann eine wirkliche Wand sein oder
eine gedachte Fläche, und jede Energieübertragung in diesem Kapitel wird dort gezählt, wo sie über diese Grenze tritt.
```
Proposed:
```tex
Sie kann eine wirkliche Wand oder
eine gedachte Fläche sein. Jede Energieübertragung in diesem Kapitel wird dort gezählt, wo sie über diese Grenze tritt.
```
Reason: "eine gedachte Fläche" stands outside the verb bracket as in English, and the next statement is chained on.

**F5** · Where: ch02_01.tex:36–38 · Severity: suggestion · Pattern: B
Now:
```tex
Eine
Wand, die Energie durchlässt, sobald die Temperaturen auf ihren beiden Seiten verschieden sind,
etwa das dünne Glas eines Becherglases, heißt \term{diatherm}.
```
Proposed:
```tex
Eine
Wand, die Energie durchlässt, sobald die Temperaturen auf ihren beiden Seiten verschieden sind,
heißt \term{diatherm}; ein Beispiel ist das dünne Glas eines Becherglases.
```
Reason: the example wedged between relative clause and verb pushes "heißt" past 20 words.

**F6** · Where: ch02_01.tex:45–46 · Severity: suggestion · Pattern: B
Now:
```tex
Energie gelangt auf nur zwei Arten über die Grenze eines geschlossenen Systems, als Arbeit und als
Wärme.
```
Proposed:
```tex
Energie gelangt nur auf zwei Arten über die Grenze eines geschlossenen Systems: als Arbeit und als
Wärme.
```
Reason: trailing comma apposition; German announces the two kinds with a colon, and "nur" belongs before "auf".

**F7** · Where: ch02_01.tex:50–51 · Severity: suggestion · Pattern: A
Now:
```tex
ist die häufigste Art in diesem Buch, und Abschnitt~\ref{sec-ch02-work} zeigt, wie man sie
berechnet.
```
Proposed:
```tex
ist die häufigste Art in diesem Buch; wie man sie berechnet, zeigt Abschnitt~\ref{sec-ch02-work}.
```
Reason: ", und Abschnitt … zeigt" chain; the semicolon and theme-first order tie the pointer to the work just named.

**F8** · Where: ch02_01.tex:55–56 · Severity: suggestion · Pattern: C
Now:
```tex
ob die Bewegung, die sie
antreiben, gleichgerichtet oder ungeordnet ist.
```
Proposed:
```tex
ob sie eine gleichgerichtete
oder eine ungeordnete Bewegung antreiben.
```
Reason: "die Bewegung, die sie antreiben" leaves "die" and "sie" open as subject or object until the plural verb.

**F9** · Where: ch02_01.tex:86–87 · Severity: suggestion · Pattern: A
Now:
```tex
Die Physik ist in beiden Konventionen dieselbe, und dieses Buch zählt, wie die IUPAC, stets die am
System verrichtete Arbeit.
```
Proposed:
```tex
Die Physik ist in beiden Konventionen dieselbe. Dieses Buch zählt, wie die IUPAC, stets die am
System verrichtete Arbeit positiv.
```
Reason: German "zählt die Arbeit" without "positiv" reads as "tallies"; the English "counts" carries "as positive"
from the sentence before, which German does not.

**F10** · Where: ch02_01.tex:91–92 · Severity: should-fix · Pattern: E
Now:
```tex
Die Energie, die Wärme und Arbeit verändern, ist die \term{innere Energie} $U$ des Systems, die
gesamte Energie seiner Moleküle.
```
Proposed:
```tex
Wärme und Arbeit verändern die \term{innere Energie} $U$ des Systems: die
gesamte Energie seiner Moleküle.
```
Reason: "Die Energie, die Wärme und Arbeit verändern" first reads as "energy that changes heat and work"; plus a
trailing apposition.

**F11** · Where: ch02_01.tex:94 · Severity: suggestion · Pattern: C
Now:
```tex
Elektronen und Kerne in den Molekülen, die sich ändert, wenn
```
Proposed:
```tex
Elektronen und Kerne in den Molekülen; sie ändert sich, wenn
```
Reason: "Molekülen, die" is read as plural until the singular "ändert" corrects it.

**F12** · Where: ch02_01.tex:96 · Severity: suggestion · Pattern: C
Now:
```tex
Gefäßes, das jemand durch den Raum trägt, und seine potentielle Energie im Schwerefeld der Erde.
```
Proposed:
```tex
Gefäßes, das jemand durch den Raum trägt, und die potentielle Energie des Systems im Schwerefeld der Erde.
```
Reason: "seine" now points to the nearer "Gefäß" rather than to the system.

**F13** · Where: ch02_01.tex:97–98 · Severity: should-fix · Pattern: E
Now:
```tex
Die Thermodynamik verwendet nur
Änderungen von $U$, und genau die messen Wärme und Arbeit.
```
Proposed:
```tex
Die Thermodynamik verwendet nur
Änderungen von $U$; Wärme und Arbeit messen genau diese Änderungen.
```
Reason: "genau die messen Wärme und Arbeit" reads first as "exactly those measure heat and work".

**F14** · Where: ch02_01.tex:123–126 · Severity: suggestion · Pattern: D
Now:
```tex
so erhalten wir deshalb stets dasselbe $\Delta U$, geschrieben
$\int_\mathrm{i}^\mathrm{f}\mathrm{d}U=U_\mathrm{f}-U_\mathrm{i}$. Entlang eines geschlossenen
Wegs, der das System in seinen Anfangszustand zurückbringt, ist die Summe null, geschrieben
$\oint\mathrm{d}U=0$,
```
Proposed:
```tex
so erhalten wir deshalb stets dasselbe $\Delta U$, in Formeln
$\int_\mathrm{i}^\mathrm{f}\mathrm{d}U=U_\mathrm{f}-U_\mathrm{i}$. Entlang eines geschlossenen
Wegs, der das System in seinen Anfangszustand zurückbringt, ist die Summe null, kurz
$\oint\mathrm{d}U=0$,
```
Reason: the postposed participle "geschrieben" renders English "written"; German says "in Formeln" or "kurz".

**F15** · Where: ch02_01.tex:139 · Severity: suggestion · Pattern: A
Now:
```tex
dass Energie erzeugt oder vernichtet wird, und er gilt für jeden Vorgang in
```
Proposed:
```tex
dass Energie erzeugt oder vernichtet wird. Er gilt für jeden Vorgang in
```
Reason: a 45-word sentence; the scope of the law is a new statement.

**F16** · Where: ch02_01.tex:149 · Severity: suggestion · Pattern: B
Now:
```tex
aus dem Eingangsbeispiel ist ein solches System, mit $\Delta U=w$
```
Proposed:
```tex
aus dem Eingangsbeispiel ist ein solches System; hier ist $\Delta U=w$
```
Reason: the "mit …" tail after the predicate is an English construction.

**F17** · Where: ch02_01.tex:150–151 · Severity: should-fix · Pattern: C
Now:
```tex
James Prescott Joule führte dieses Experiment mit
fallenden Gewichten durch, die Schaufeln in einem Wassergefäß drehten, und er stellte fest, dass der Temperaturanstieg der Arbeit, die die Gewichte verrichtet hatten, direkt proportional war
```
Proposed:
```tex
James Prescott Joule führte dieses Experiment durch:
Fallende Gewichte drehten Schaufeln in einem Wassergefäß. Er stellte fest, dass der Temperaturanstieg der von den Gewichten verrichteten Arbeit direkt proportional war
```
Reason: OS's P3 case: "die die" inside a dative object, a relative clause whose "die Schaufeln" reads as a noun
phrase, and a ", und er" chain.

**F18** · Where: ch02_01.tex:182 · Severity: suggestion · Pattern: A
Now:
```tex
Arbeit abgeben, ohne dass ihr Energie zugeführt wird, und eine Maschine,
```
Proposed:
```tex
Arbeit abgeben, ohne dass ihr Energie zugeführt wird. Eine Maschine,
```
Reason: the impossibility of the perpetual motion machine is the paragraph's conclusion and deserves its own sentence.

**F19** · Where: ch02_01.tex:187–188 · Severity: suggestion · Pattern: D
Now:
```tex
Die beiden Wasserproben vom Anfang des Abschnitts, gezeichnet in
Abbildung~\ref{fig-ch02-sys-paths}, zeigen das unmittelbar.
```
Proposed:
```tex
Die beiden Wasserproben vom Anfang des Abschnitts
(Abbildung~\ref{fig-ch02-sys-paths}) zeigen das unmittelbar.
```
Reason: "gezeichnet in" renders "drawn in"; German puts the figure in parentheses.

**F20** · Where: ch02_01.tex:244–245 · Severity: suggestion · Pattern: A
Now:
```tex
wie die beiden Proben von Abbildung~\ref{fig-ch02-sys-paths} zeigen,
und „die Wärme in einem Körper“ hat keine Bedeutung.
```
Proposed:
```tex
wie die beiden Proben in Abbildung~\ref{fig-ch02-sys-paths} zeigen.
„Die Wärme in einem Körper“ hat keine Bedeutung.
```
Reason: the conclusion is chained onto a "wie"-clause; "Proben von Abbildung" is a calque of "of Figure".

### ch02_01_solutions.tex

**F21** · Where: ch02_01_solutions.tex:73 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s21-p2-wby}}{\kilo\joule} Arbeit ab, einen Anteil von
```
Proposed:
```tex
\SI{\val{s21-p2-wby}}{\kilo\joule} Arbeit ab. Das ist ein Anteil von
```
Reason: the accusative apposition "einen Anteil von …" after the verb is an English trailing apposition.

### ch02_02.tex

**F22** · Where: ch02_02.tex:6 · Severity: suggestion · Pattern: F
Now:
```tex
Ein Gas, das gegen einen Gegendruck expandiert,
```
Proposed:
```tex
Ein Gas, das gegen einen äußeren Druck expandiert,
```
Reason: "gegen einen Gegendruck", the stem twice (OS's P5 "gegen eine Gegenkraft").

**F23** · Where: ch02_02.tex:14–16 · Severity: suggestion · Pattern: A
Now:
```tex
Dieser Grenzweg, der reversible, liefert von allen
isothermen Expansionen zwischen den beiden Zuständen die größte Arbeit, und das ideale Gasgesetz
und ein Integral ergeben ihren Wert.
```
Proposed:
```tex
Dieser Grenzfall, der reversible Weg, liefert von allen
isothermen Expansionen zwischen den beiden Zuständen die größte Arbeit. Den Wert dieser Arbeit ergeben das ideale Gasgesetz
und ein Integral.
```
Reason: the elliptic apposition "der reversible," and the ", und" chain; "ihren Wert" could point to the expansions.

**F24** · Where: ch02_02.tex:24 · Severity: suggestion · Pattern: A
Now:
```tex
auf den Kolben mal die Strecke, um die er sich bewegt, und das ist gleich $p_\mathrm{ex}$ mal dem
```
Proposed:
```tex
auf den Kolben mal die Strecke, um die er sich bewegt. Das ist gleich $p_\mathrm{ex}$ mal dem
```
Reason: the paragraph runs in two 40-word chains; this one splits cleanly.

**F25** · Where: ch02_02.tex:27–28 · Severity: suggestion · Pattern: A
Now:
```tex
Schritt die Arbeit $-p_\mathrm{ex}\,\mathrm{d}V$, und wenn wir die kleinen Schritte vom
Anfangsvolumen $V_\mathrm{i}$ bis zum Endvolumen $V_\mathrm{f}$ aufsummieren, wird aus der Summe das
```
Proposed:
```tex
Schritt die Arbeit $-p_\mathrm{ex}\,\mathrm{d}V$. Summieren wir die kleinen Schritte vom
Anfangsvolumen $V_\mathrm{i}$ bis zum Endvolumen $V_\mathrm{f}$ auf, so wird aus der Summe das
```
Reason: ", und wenn …, wird" chain after a "Weil"-sentence; German starts a new conditional sentence.

**F26** · Where: ch02_02.tex:113–114 · Severity: suggestion · Pattern: B
Now:
```tex
die nicht schraffierte Fläche unter der gestrichelten Linie in
Abbildung~\ref{fig-ch02-work-area}(a).
```
Proposed:
```tex
das ist die nicht schraffierte Fläche unter der gestrichelten Linie in
Abbildung~\ref{fig-ch02-work-area}(a).
```
Reason: an apposition hanging after a displayed equation has no visible noun to attach to.

**F27** · Where: ch02_02.tex:137–138 · Severity: should-fix · Pattern: C
Now:
```tex
bringt die Treppe näher an die Isotherme, die Kurve $p=nRT/V$, der der Gasdruck folgt, wenn das Gas
im Gleichgewicht ist.
```
Proposed:
```tex
bringt die Treppe näher an die Isotherme $p=nRT/V$. Dieser Kurve folgt der Gasdruck, wenn das Gas
im Gleichgewicht ist.
```
Reason: apposition plus "der der" relative; the reader has to sort out which "der" is which.

**F28** · Where: ch02_02.tex:143–144 · Severity: suggestion · Pattern: C
Now:
```tex
kehrt seine Richtung
um.
```
Proposed:
```tex
kehrt die Richtung des Vorgangs
um.
```
Reason: "seine" can point to "Vorgang" or to "System".

**F29** · Where: ch02_02.tex:147–148 · Severity: suggestion · Pattern: C
Now:
```tex
Variable die Temperatur der Umgebung, die sich bei einer reversiblen Übertragung von der des
Systems nur um einen infinitesimalen Betrag unterscheidet.
```
Proposed:
```tex
Variable die Temperatur der Umgebung; bei einer reversiblen Übertragung unterscheidet sich diese Temperatur von der des
Systems nur um einen infinitesimalen Betrag.
```
Reason: "die" can point to "Temperatur" or "Umgebung" (pronoun rule).

**F30** · Where: ch02_02.tex:214 · Severity: suggestion · Pattern: E
Now:
```tex
folgen drei Dinge, zuerst das Vorzeichen der Arbeit.
```
Proposed:
```tex
folgen drei Dinge. Das erste betrifft das Vorzeichen der Arbeit.
```
Reason: the verbless tail "zuerst das Vorzeichen" renders "beginning with"; the next points start "Zweitens", "Drittens".

**F31** · Where: ch02_02.tex:235–236 · Severity: should-fix · Pattern: B
Now:
```tex
einstufige Expansion zwischen denselben beiden Zuständen, den schraffierten Bereich in
Abbildung~\ref{fig-ch02-work-area}(a).
```
Proposed:
```tex
einstufige Expansion zwischen denselben beiden Zuständen; das ist der schraffierte Bereich in
Abbildung~\ref{fig-ch02-work-area}(a).
```
Reason: the accusative "den schraffierten Bereich" has no clear antecedent; it seems to be what the expansion
yields.

**F32** · Where: ch02_02.tex:263 · Severity: suggestion · Pattern: A
Now:
```tex
die reversible Arbeit von Gl.~\ref{eq-ch02-wrev} ist, und dasselbe gilt
```
Proposed:
```tex
die reversible Arbeit von Gl.~\ref{eq-ch02-wrev} ist. Dasselbe gilt
```
Reason: a main clause chained onto a "wobei"-clause after a displayed inequality.

**F33** · Where: ch02_02.tex:275 · Severity: suggestion · Pattern: A
Now:
```tex
der reversible Weg braucht jetzt also die geringste Arbeit, und
```
Proposed:
```tex
der reversible Weg braucht jetzt also die geringste Arbeit.
```
Reason: the pointer to the example is a new sentence ("Beispiel … zeigt" follows on the next line).

**F34** · Where: ch02_02.tex:306 · Severity: suggestion · Pattern: D
Now:
```tex
kostet \val{w22-ex-factor}-mal so viel wie die reversible Arbeit,
```
Proposed:
```tex
kostet \val{w22-ex-factor}-mal so viel Arbeit wie die reversible,
```
Reason: a compression does not cost "so viel wie die Arbeit"; German compares the work of the two compressions.

**F35** · Where: ch02_02.tex:317 · Severity: suggestion · Pattern: A
Now:
```tex
Kompression, und je näher ein realer Vorgang am Gleichgewicht bleibt,
```
Proposed:
```tex
Kompression. Je näher ein realer Vorgang am Gleichgewicht bleibt,
```
Reason: three statements in one chain; the closing "je … desto" is the section's last word and reads better alone.

### ch02_02_practice.tex

**F36** · Where: ch02_02_practice.tex:14–15 · Severity: should-fix · Pattern: C
Now:
```tex
Kohlenstoffdioxid, das eine Reaktion in einem offenen Becherglas
freisetzt,
```
Proposed:
```tex
Kohlenstoffdioxid, das bei einer Reaktion in einem offenen Becherglas
frei wird,
```
Reason: "das eine Reaktion … freisetzt" reads both ways ("which a reaction releases" or "which releases a reaction").

### ch02_03.tex

**F37** · Where: ch02_03.tex:43–44 · Severity: should-fix · Pattern: B
Now:
```tex
die \term{Wärmekapazität} $C$ der Probe, die Wärme, die sie pro Kelvin Temperaturanstieg aufnimmt,
sodass für einen kleinen Anstieg $\Delta T$ gilt: $q=C\Delta T$.
```
Proposed:
```tex
die \term{Wärmekapazität} $C$ der Probe: die pro Kelvin Temperaturanstieg aufgenommene Wärme.
Für einen kleinen Anstieg $\Delta T$ gilt also $q=C\Delta T$.
```
Reason: a definition as trailing apposition, "die Wärme, die sie" (subject and object both feminine), and a "sodass"
chain.

**F38** · Where: ch02_03.tex:60–61 · Severity: should-fix · Pattern: B
Now:
```tex
und die Ableitung ist sein Grenzwert, wenn $\Delta x$ gegen null geht, die
Steigung der Tangente in einem Punkt.
```
Proposed:
```tex
und die Ableitung ist sein Grenzwert, wenn $\Delta x$ gegen null geht: die
Steigung der Tangente in einem Punkt.
```
Reason: after the "wenn"-clause, ", die Steigung" reads as the start of a new clause; a colon shows it renames the limit.

**F39** · Where: ch02_03.tex:128 · Severity: should-fix · Pattern: E
Now:
```tex
Dieses Ergebnis ist das Gegenstück zu Gl.~\ref{eq-ch02-cap-qv} bei konstantem Druck.
```
Proposed:
```tex
Dieses Ergebnis ist bei konstantem Druck das Gegenstück zu Gl.~\ref{eq-ch02-cap-qv}.
```
Reason: as written, "bei konstantem Druck" attaches to Gl. 2.x, which is the constant-volume result.

**F40** · Where: ch02_03.tex:130 · Severity: suggestion · Pattern: A
Now:
```tex
zugeführt wird, $\Delta U$ misst, und deshalb tabellieren Chemiker
```
Proposed:
```tex
zugeführt wird, $\Delta U$ misst. Deshalb tabellieren Chemiker
```
Reason: four clauses in one sentence; the consequence reads better as its own sentence.

**F41** · Where: ch02_03.tex:135–136 · Severity: suggestion · Pattern: A
Now:
```tex
Die Enthalpie zählt diese Arbeit zusammen mit der inneren
Energie, und Wärme, die bei konstantem Druck zugeführt wird,
```
Proposed:
```tex
Die Enthalpie zählt diese Arbeit zusammen mit der inneren
Energie. Wärme, die bei konstantem Druck zugeführt wird,
```
Reason: ", und Wärme, die …" chain with a relative clause before its verb.

**F42** · Where: ch02_03.tex:191 · Severity: suggestion · Pattern: B
Now:
```tex
$p\Delta V=nR\Delta T$, \SI{\val{s23-R}}{\joule} für jedes Mol und jedes Kelvin.
```
Proposed:
```tex
$p\Delta V=nR\Delta T$, also \SI{\val{s23-R}}{\joule} für jedes Mol und jedes Kelvin.
```
Reason: formula and value side by side after the verb; "also" marks the value as the same work per mole and kelvin.

**F43** · Where: ch02_03.tex:198–199 · Severity: should-fix · Pattern: B
Now:
```tex
${}=\SI{\val{s23-cpm-mono}}{\joule\per\kelvin\per\mole}$, die
Steigung der Enthalpiegeraden in Abbildung~\ref{fig-ch02-cap-uh}.
```
Proposed:
```tex
${}=\SI{\val{s23-cpm-mono}}{\joule\per\kelvin\per\mole}$; das ist die
Steigung der Enthalpiegeraden in Abbildung~\ref{fig-ch02-cap-uh}.
```
Reason: "den Wert …, die Steigung" does not even agree in case; the trailing apposition after the value (§3c).

**F44** · Where: ch02_03.tex:204–205 · Severity: should-fix · Pattern: A
Now:
```tex
$\frac{7}{2}R=\SI{\val{s23-cpm-lin}}{\joule\per\kelvin\per\mole}$, denn ein lineares Molekül
speichert Energie auch in der Rotation
```
Proposed:
```tex
$\frac{7}{2}R=\SI{\val{s23-cpm-lin}}{\joule\per\kelvin\per\mole}$. Ein lineares Molekül
speichert nämlich Energie auch in der Rotation
```
Reason: a 60-word sentence (value, value, "denn", ", und"); "nämlich" keeps the causal link.

**F45** · Where: ch02_03.tex:277–278 · Severity: suggestion · Pattern: A
Now:
```tex
$C_p\,\mathrm{d}T$ (Gl.~\ref{eq-ch02-cap-cp}), und wenn wir die Schritte von $T_\mathrm{i}$ bis
$T_\mathrm{f}$ aufsummieren, wird aus der Summe ein Integral,
```
Proposed:
```tex
$C_p\,\mathrm{d}T$ (Gl.~\ref{eq-ch02-cap-cp}). Summieren wir die Schritte von $T_\mathrm{i}$ bis
$T_\mathrm{f}$ auf, so wird aus der Summe ein Integral,
```
Reason: same ", und wenn …, wird" chain as F25.

**F46** · Where: ch02_03.tex:318–321 · Severity: should-fix · Pattern: C
Now:
```tex
ist, ist
die Zahl, die die rechte Seite mit den Koeffizienten von Tabelle~\ref{tab-ch02-cap-coeffs} in
$\mathrm{J\,K^{-1}\,mol^{-1}}$ liefert, der Wert von $\Delta H_\mathrm{m}$ in
$\mathrm{kJ\,mol^{-1}}$.
```
Proposed:
```tex
ist, liefert
die rechte Seite mit den Koeffizienten von Tabelle~\ref{tab-ch02-cap-coeffs} in
$\mathrm{J\,K^{-1}\,mol^{-1}}$ den Zahlenwert von $\Delta H_\mathrm{m}$ in
$\mathrm{kJ\,mol^{-1}}$.
```
Reason: "ist, ist", then "die Zahl, die die rechte Seite … liefert" with the predicate 20 words later.

**F47** · Where: ch02_03.tex:360–363 · Severity: suggestion · Pattern: E
Now:
```tex
\step{Jetzt Sie} Berechnen Sie die Wärme, die nötig ist, um \SI{\val{s23-yt-n}}{\mole} Stickstoff
bei konstantem Druck von \SI{\val{s23-yt-Ti}}{\kelvin} auf \SI{\val{s23-yt-Tf}}{\kelvin} zu
erwärmen, mit dem Koeffizientensatz für Stickstoff bei niedriger Temperatur aus
Tabelle~\ref{tab-ch02-cap-coeffs}.
```
Proposed:
```tex
\step{Jetzt Sie} Berechnen Sie mit dem Koeffizientensatz für Stickstoff bei niedriger Temperatur aus
Tabelle~\ref{tab-ch02-cap-coeffs} die Wärme, die nötig ist, um \SI{\val{s23-yt-n}}{\mole} Stickstoff
bei konstantem Druck von \SI{\val{s23-yt-Ti}}{\kelvin} auf \SI{\val{s23-yt-Tf}}{\kelvin} zu
erwärmen.
```
Reason: the "mit"-phrase trails after the infinitive clause in English order; German puts the tool in the middle field.

### ch02_04.tex

**F48** · Where: ch02_04.tex:9–11 · Severity: should-fix · Pattern: A
Now:
```tex
Er verdichtet die Luft in seinen Zylindern auf etwa
$1/\val{s24-ds-r}$ ihres Volumens, so schnell, dass wenig Wärme durch die Wände entweicht, und die
Kompressionsarbeit bringt die Luft auf rund \SI{\val{s24-ds-Tf}}{\kelvin}.
```
Proposed:
```tex
Er verdichtet die Luft in seinen Zylindern so schnell auf etwa
$1/\val{s24-ds-r}$ ihres Volumens, dass wenig Wärme durch die Wände entweicht. Die
Kompressionsarbeit bringt die Luft auf rund \SI{\val{s24-ds-Tf}}{\kelvin}.
```
Reason: ", so schnell, dass" is an English afterthought, and ", und die Kompressionsarbeit" chains a new subject.

**F49** · Where: ch02_04.tex:20–21 · Severity: suggestion · Pattern: A
Now:
```tex
genannt, und ein Vorgang, bei dem keine Wärme über die Grenze des Systems gelangt, ist eine
\term{adiabatische Zustandsänderung}.
```
Proposed:
```tex
genannt. Entsprechend ist ein Vorgang, bei dem keine Wärme über die Grenze des Systems gelangt, eine
\term{adiabatische Zustandsänderung}.
```
Reason: after "haben wir … genannt", ", und ein Vorgang" briefly reads as a second object; the definition deserves its
own sentence.

**F50** · Where: ch02_04.tex:38 · Severity: suggestion · Pattern: F
Now:
```tex
eine Expansion gegen einen Gegendruck ($w<0$)
```
Proposed:
```tex
eine Expansion gegen einen äußeren Druck ($w<0$)
```
Reason: "gegen einen Gegendruck", the stem twice (P5), as in F22.

**F51** · Where: ch02_04.tex:46–47 · Severity: suggestion · Pattern: C
Now:
```tex
Es fließt keine Wärme, aber Arbeit wird nach wie vor über die Grenze übertragen, und Gl.~\ref{eq-ch02-adi-w}
zeigt, dass sie $U$ und damit $T$ ändert.
```
Proposed:
```tex
Es fließt keine Wärme, aber Arbeit wird nach wie vor über die Grenze übertragen. Nach Gl.~\ref{eq-ch02-adi-w}
ändert diese Arbeit $U$ und damit $T$.
```
Reason: "sie" can point to "Arbeit" or "Grenze"; the chain also buries the point.

**F52** · Where: ch02_04.tex:51–53 · Severity: should-fix · Pattern: E
Now:
```tex
kennzeichnet eine isotherme Zustandsänderung, bei der Wärme aus der Umgebung die als Arbeit
abgegebene Energie ersetzt (Abschnitt~\ref{sec-ch02-work}), nicht eine adiabatische, bei der Arbeit
im Spiel ist.
```
Proposed:
```tex
kennzeichnet nicht eine adiabatische Zustandsänderung, die mit Arbeit verbunden ist, sondern eine
isotherme, bei der Wärme aus der Umgebung die als Arbeit abgegebene Energie ersetzt
(Abschnitt~\ref{sec-ch02-work}).
```
Reason: "bei der Arbeit im Spiel ist" reads as "bei der Arbeit" (at work); the trailing "nicht eine adiabatische"
is English order (stil_de §3: "nicht …, sondern …").

**F53** · Where: ch02_04.tex:142–143 · Severity: suggestion · Pattern: B
Now:
```tex
Ein lineares Molekül,
dessen Schwingungen bei etwa Raumtemperatur keine Energie aufnehmen, etwa Stickstoff, speichert Energie
```
Proposed:
```tex
Ein lineares Molekül wie Stickstoff,
dessen Schwingungen bei etwa Raumtemperatur keine Energie aufnehmen, speichert Energie
```
Reason: the example "etwa Stickstoff" stands after the relative clause, between it and the verb.

**F54** · Where: ch02_04.tex:156 · Severity: suggestion · Pattern: B
Now:
```tex
in Gl.~\ref{eq-ch02-adi-tv} gegen null, $T_\mathrm{f}=T_\mathrm{i}$, und die reversible adiabatische
```
Proposed:
```tex
in Gl.~\ref{eq-ch02-adi-tv} gegen null; dann ist $T_\mathrm{f}=T_\mathrm{i}$, und die reversible adiabatische
```
Reason: a bare formula between commas stands in for a clause; German needs a verb.

**F55** · Where: ch02_04.tex:202–203 · Severity: should-fix · Pattern: E
Now:
```tex
V_\mathrm{i})$, und mit dem Exponenten $\gamma-1$, wenn wir die Potenz des Quotienten als Quotienten
der Potenzen schreiben,
```
Proposed:
```tex
V_\mathrm{i})$. Mit dem Exponenten $\gamma-1$ wird daraus, wenn wir die Potenz des Quotienten als Quotienten
der Potenzen schreiben,
```
Reason: ", und mit dem Exponenten …, wenn …," has no verb; the reader cannot tell what produces the displayed equation.

**F56** · Where: ch02_04.tex:217–219 · Severity: suggestion · Pattern: B
Now:
```tex
Auf dieselbe Weise können wir das Volumen eliminieren, mit
$V_\mathrm{i}/V_\mathrm{f}=(T_\mathrm{i}/T_\mathrm{f})(p_\mathrm{f}/p_\mathrm{i})$ aus dem idealen
Gasgesetz.
```
Proposed:
```tex
Auf dieselbe Weise eliminieren wir mit
$V_\mathrm{i}/V_\mathrm{f}=(T_\mathrm{i}/T_\mathrm{f})(p_\mathrm{f}/p_\mathrm{i})$ aus dem idealen
Gasgesetz das Volumen.
```
Reason: the "mit …" tool trails after the infinitive in English order.

**F57** · Where: ch02_04.tex:296–298 · Severity: should-fix · Pattern: B
Now:
```tex
reversibel, weil sich der Kolben langsam bewegt im Vergleich zu der Geschwindigkeit, mit der sich
der Druck im Gas ausgleicht, der Schallgeschwindigkeit, die in Luft bei
\SI{\val{s24-ds-Ti}}{\kelvin} etwa \SI{\val{s24-sound}}{\metre\per\second} beträgt.
```
Proposed:
```tex
reversibel, weil sich der Kolben langsam bewegt, gemessen an der Geschwindigkeit, mit der sich
der Druck im Gas ausgleicht. Das ist die Schallgeschwindigkeit; sie beträgt in Luft bei
\SI{\val{s24-ds-Ti}}{\kelvin} etwa \SI{\val{s24-sound}}{\metre\per\second}.
```
Reason: "bewegt im Vergleich zu" outside the bracket, then a trailing apposition with its own relative clause.

**F58** · Where: ch02_04.tex:308–309 · Severity: suggestion · Pattern: B
Now:
```tex
Temperatur mit dem Bereich der Selbstentzündungstemperaturen von Dieselkraftstoff,
\SI{\val{s24-ai-lo}}{\kelvin} bis \SI{\val{s24-ai-hi}}{\kelvin}.
```
Proposed:
```tex
Temperatur mit dem Bereich der Selbstentzündungstemperaturen von Dieselkraftstoff
(\SI{\val{s24-ai-lo}}{\kelvin} bis \SI{\val{s24-ai-hi}}{\kelvin}).
```
Reason: the range is an apposition to "Bereich"; in parentheses it sits with its noun (§3c).

**F59** · Where: ch02_04.tex:347–348 · Severity: should-fix · Pattern: B
Now:
```tex
so führt dieselbe Verdichtung auf \SI{\val{s24-ds-Tf-var}}{\kelvin},
\SI{\val{s24-ds-var-diff}}{\kelvin} tiefer.
```
Proposed:
```tex
so führt dieselbe Verdichtung auf \SI{\val{s24-ds-Tf-var}}{\kelvin},
also auf eine um \SI{\val{s24-ds-var-diff}}{\kelvin} tiefere Temperatur.
```
Reason: two values side by side with only a comma between them (stil_de §3a); the second reads as a correction of the
first.

**F60** · Where: ch02_04.tex:358 · Severity: should-fix · Pattern: B
Now:
```tex
\SI{\val{s24-qe-alt}}{\kilo\metre}, ein Verhältnis von \val{s24-qe-ratio}.
```
Proposed:
```tex
\SI{\val{s24-qe-alt}}{\kilo\metre}; das Verhältnis beträgt \val{s24-qe-ratio}.
```
Reason: "ein Verhältnis von …" trails after a value that is not a ratio (OS's Rydberg-constant case, P3).

**F61** · Where: ch02_04.tex:375–377 · Severity: should-fix · Pattern: A
Now:
```tex
verrichtet die Arbeit $-w=p_\mathrm{ex}\Delta V$ (Gl.~\ref{eq-ch02-wconst}),
und setzen wir diese Arbeit gleich $-nC_{V,\mathrm{m}}\Delta T$, mit $V=nRT/p$ an beiden Enden, so
erhalten wir eine Gleichung für die Endtemperatur, die in \ref{chl-ch02-adi-irrev} am Ende des Kapitels hergeleitet wird.
```
Proposed:
```tex
verrichtet die Arbeit $-w=p_\mathrm{ex}\Delta V$ (Gl.~\ref{eq-ch02-wconst}).
Setzen wir diese Arbeit gleich $-nC_{V,\mathrm{m}}\Delta T$, mit $V=nRT/p$ an beiden Enden, so
erhalten wir eine Gleichung für die Endtemperatur; diese Gleichung wird in \ref{chl-ch02-adi-irrev} am Ende des Kapitels hergeleitet.
```
Reason: ", und setzen wir …, so" mixes a main clause with a conditional; "die … hergeleitet wird" can point to
"Gleichung" or "Endtemperatur".

### ch02_04_solutions.tex

**F62** · Where: ch02_04_solutions.tex:81 · Severity: suggestion · Pattern: A
Now:
```tex
verliert weniger innere Energie als auf dem reversiblen Weg, und ist am Ende wärmer.
```
Proposed:
```tex
verliert weniger innere Energie als auf dem reversiblen Weg und ist am Ende wärmer.
```
Reason: the comma before "und" with the same subject is English punctuation and splits the predicate.

### ch02_05.tex

**F63** · Where: ch02_05.tex:12–13 · Severity: suggestion · Pattern: E
Now:
```tex
Raumtemperatur kühlt sich für jedes bar, um das sein Druck sinkt, um \SI{\val{s25-n2-mu}}{\kelvin}
ab,
```
Proposed:
```tex
Raumtemperatur kühlt sich pro bar Druckabfall um \SI{\val{s25-n2-mu}}{\kelvin}
ab,
```
Reason: "für jedes bar, um das … um" renders "for every bar it loses"; the section itself later says "pro bar
Druckabfall".

**F64** · Where: ch02_05.tex:43–44 · Severity: suggestion · Pattern: B
Now:
```tex
hängt die Höhe von zwei Kartenkoordinaten ab,
Ost und Nord.
```
Proposed:
```tex
hängt die Höhe von den beiden Kartenkoordinaten
Ost und Nord ab.
```
Reason: the names of the coordinates trail after the separable verb as an English apposition.

**F65** · Where: ch02_05.tex:47 · Severity: suggestion · Pattern: D
Now:
```tex
eine beliebige Funktion $f(x,y)$ geschrieben, lautet diese Summe
```
Proposed:
```tex
eine beliebige Funktion $f(x,y)$ lautet diese Summe
```
Reason: "Für … geschrieben" renders "Written for"; "lautet" already says it.

**F66** · Where: ch02_05.tex:63–64 · Severity: suggestion · Pattern: C
Now:
```tex
Der Binnendruck misst, wie sich die potentielle Energie der Kräfte zwischen den Molekülen ändert,
wenn sie sich voneinander entfernen.
```
Proposed:
```tex
Der Binnendruck misst, wie sich die potentielle Energie der zwischenmolekularen Kräfte ändert,
wenn die Moleküle sich voneinander entfernen.
```
Reason: "sie" can point to "Kräfte" or "Molekülen"; "zwischenmolekulare Kräfte" is the locked term.

**F67** · Where: ch02_05.tex:111–113 · Severity: suggestion · Pattern: B
Now:
```tex
Flüssigkeiten lassen sich weit schwerer zusammendrücken, und ein ideales Gas bei gleicher Temperatur und gleichem Druck ist
\val{s25-k-ratio}-mal so kompressibel wie Wasser (Tabelle~\ref{tab-ch02-dep-liquids}), das
$\kappa_T=\SI{\val{s25-w-kappa}}{\per\bar}$ hat.
```
Proposed:
```tex
Flüssigkeiten lassen sich weit schwerer zusammendrücken: Ein ideales Gas bei gleicher Temperatur und gleichem Druck ist
\val{s25-k-ratio}-mal so kompressibel wie Wasser mit
$\kappa_T=\SI{\val{s25-w-kappa}}{\per\bar}$ (Tabelle~\ref{tab-ch02-dep-liquids}).
```
Reason: the value of water trails in a relative clause after the table reference; the colon replaces a loose ", und".

**F68** · Where: ch02_05.tex:179 · Severity: suggestion · Pattern: A
Now:
```tex
also um \val{s25-ex-frac-pct}\,\%, und dieser Druck ist nötig,
```
Proposed:
```tex
also um \val{s25-ex-frac-pct}\,\%. Dieser Druck ist nötig,
```
Reason: the explanation of the pressure is a new statement, not a continuation of the "Könnte"-sentence.

**F69** · Where: ch02_05.tex:212 · Severity: suggestion · Pattern: B
Now:
```tex
ein Gas, in dem die Anziehung überwiegt, etwa Stickstoff, ist die Steigung
```
Proposed:
```tex
ein Gas wie Stickstoff, in dem die Anziehung überwiegt, ist die Steigung
```
Reason: as F53, the example stands between relative clause and verb.

**F70** · Where: ch02_05.tex:221–222 · Severity: suggestion · Pattern: C
Now:
```tex
benennen die beiden Aufgaben, die die zusätzliche Wärme bei
konstantem Druck erfüllt:
```
Proposed:
```tex
benennen die beiden Aufgaben der zusätzlichen Wärme bei
konstantem Druck:
```
Reason: "die die" relative clause where a genitive says the same.

**F71** · Where: ch02_05.tex:231–232 · Severity: suggestion · Pattern: B
Now:
```tex
Kohlenstoffdioxid beträgt die Differenz \SI{\val{s25-co2-cpcv}}{\joule\per\kelvin\per\mole},
\val{s25-co2-excess-pct}\,\% über $R$.
```
Proposed:
```tex
Kohlenstoffdioxid beträgt die Differenz \SI{\val{s25-co2-cpcv}}{\joule\per\kelvin\per\mole}
und liegt \val{s25-co2-excess-pct}\,\% über $R$.
```
Reason: two values separated only by a comma (stil_de §3a); the verb matches the nitrogen sentence before it.

**F72** · Where: ch02_05.tex:254–256 · Severity: should-fix · Pattern: E
Now:
```tex
Die
Arbeit, die am Gas verrichtet wird, wenn es in den Pfropfen hineingeschoben wird, minus die Arbeit,
die das Gas beim Austreten verrichtet, ist gleich der Änderung seiner inneren Energie;
```
Proposed:
```tex
Die
Änderung der inneren Energie des Gases ist gleich der Arbeit, die an ihm verrichtet wird, wenn es in den Pfropfen
hineingeschoben wird, minus der Arbeit, die es beim Austreten verrichtet;
```
Reason: a 26-word subject with three subordinate clauses before the verb (stil_de §3, Satzklammer).

**F73** · Where: ch02_05.tex:391–392 · Severity: suggestion · Pattern: B
Now:
```tex
liegen deren Inversionstemperaturen unter Raumtemperatur, bei \SI{\val{s25-h2-Tinv}}{\kelvin}
und \SI{\val{s25-he-Tinv}}{\kelvin};
```
Proposed:
```tex
liegen deren Inversionstemperaturen mit \SI{\val{s25-h2-Tinv}}{\kelvin}
und \SI{\val{s25-he-Tinv}}{\kelvin} unter Raumtemperatur;
```
Reason: the values trail after the predicate in English order (§3c).

**F74** · Where: ch02_05.tex:420 · Severity: should-fix · Pattern: C
Now:
```tex
Stufe, gekühlt durch die schwache Anziehung, die die Enthalpie des Gases vom Druck abhängig macht.
```
Proposed:
```tex
Stufe. Die Kühlung stammt von der schwachen Anziehung, durch die die Enthalpie des Gases vom Druck abhängt.
```
Reason: the trailing participle "gekühlt durch" attaches to "Stufe", and "die die Enthalpie … macht" reads both
ways (pronoun rule); the chapter's last sentence should land cleanly.

### ch02_05_solutions.tex

**F75** · Where: ch02_05_solutions.tex:24 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s25-e3-Vf}}{\litre}, eine Änderung um \SI{\val{s25-e3-exact}}{\litre}.
```
Proposed:
```tex
\SI{\val{s25-e3-Vf}}{\litre}; das ist eine Änderung um \SI{\val{s25-e3-exact}}{\litre}.
```
Reason: two values joined by a trailing apposition (stil_de §3a).

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 3 | 19 | 22 |
| B trailing appositions, formulas or values misplaced (§3c) | 7 | 16 | 23 |
| C nested relatives, participle chains, ambiguous pronouns | 5 | 8 | 13 |
| D calques | 0 | 4 | 4 |
| E English information order | 6 | 5 | 11 |
| F same stem twice | 0 | 2 | 2 |
| G nominal style | 0 | 0 | 0 |
| **Total** | **21** | **54** | **75** |

By file (should-fix / suggestion): opener 0/1; 2.1 3/16; 2.1 solutions 0/1; 2.2 2/12; 2.2 practice 1/0;
2.3 6/5; 2.4 7/7; 2.4 solutions 0/1; 2.5 2/10; 2.5 solutions 0/1; all other practice and solution files 0/0.
For OS: 2 (not counted above).

Paragraphs: 253 units (blank-line blocks of the opener and the five sections, so each figure, table, box and
example step counts once, plus each practice item and solution; counted by script). 19 contain at least one
should-fix: **7.5 %**. With suggestions, 60 units (23.7 %) carry a flag.

Not flagged on purpose: short "die die" and "das das" relatives that read normally ("die die Pumpe verrichtet",
"das das System … verrichtet"), the comma-apposition after a defined term ("eine \term{Zustandsfunktion}, eine
Größe, deren …"), formulas that are themselves the result after a verb ("diese Energie gelangt also als Arbeit
hinein, $w=…$"), the semicolon lists of values in the practice items (kept to avoid confusion with the decimal
comma), the book's "wir"/"Sie" register, locked terms, and sentences that are merely phrased differently from how I
would phrase them.

## Verdict

Chapter 2 is correct, terminologically clean German that reads like a translation in about one unit in thirteen
(7.5 % with a should-fix, against 17.6 % in the Chapter 10 pilot). What remains is English placement of appositions
and values after the verb (§3c), long ", und" chains, and a few pronouns or relatives that point two ways, the worst
being "Die Energie, die Wärme und Arbeit verändern", "bei der Arbeit im Spiel ist" and "das eine Reaktion …
freisetzt". The stiffness clusters in the expository prose of 2.3 and 2.4; the derivations, worked examples, practice
items and solutions read naturally.

## For OS

Not for the fixer; each needs OS's decision.

**OS1** · Where: ch02_01_solutions.tex:45 · Severity: suggestion · Pattern: C
Now:
```tex
an ein Wasserbad, das seine Temperatur konstant hält.}
```
Proposed:
```tex
an ein Wasserbad, das die Temperatur des Gases konstant hält.}
```
Reason: "seine" can be the bath's own temperature or the gas's. The English ("a water bath that holds its
temperature constant") is ambiguous in the same way; the argument (ΔU = 0 because T is constant) needs the gas's
temperature, so I read it so, but could not confirm it from the English.

**OS2** · Where: ch02_04.tex:257–258 · Severity: suggestion · Pattern: D
Now:
```tex
Durchgezogene Kurve, Adiabate ($pV^\gamma$ konstant); gestrichelte
  Kurve, Isotherme ($pV$ konstant).
```
Proposed:
```tex
Durchgezogene Kurve: Adiabate ($pV^\gamma$ konstant); gestrichelte
  Kurve: Isotherme ($pV$ konstant).
```
Reason: the legend form "Durchgezogene Kurve, Adiabate" copies the English caption convention ("Solid curve,
adiabat"); German captions use a colon. The same form recurs book-wide (for example ch04_03.tex:156), so this is a
convention question for OS rather than a Chapter 2 fix.
