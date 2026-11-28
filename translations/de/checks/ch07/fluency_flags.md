# Fluency flags, Chapter 7 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, version 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md` (sections A, B with Chapters 0–9, F, G, H, I),
  `translations/de/checks/ch10/fluency_sample_os.md` (pronoun rule), CLAUDE.md rules 1–3
- Files read (German first, in the working copy of 2026-11-24 including today's uncommitted edits; English only
  afterward to confirm meaning): `translations/de/src/ch07_opener.tex`, `ch07_01.tex` … `ch07_05.tex`,
  `ch07_01_practice.tex` … `ch07_05_practice.tex`, `ch07_01_solutions.tex` … `ch07_05_solutions.tex`;
  English counterparts in `book/src/ch07*.tex`
- Format: **Now** and **Proposed** are code blocks; line breaks inside them are the file's own line breaks.
  **Checked by script:** every **Now** is an exact substring that occurs exactly once in its file, and the
  line numbers under **Where** were computed from it. The same script checked that each **Proposed** keeps
  every `\val`, `\SI` argument, `\ref`, `\term`, `\index` and every inline math segment of its **Now**
  unchanged and types no digit that the **Now** does not already contain.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c, §3a); (C) nested relative clauses, participle chains and pronouns that can point two ways;
  (D) calques; (E) English information order; (F) the same stem twice; (G) nominal style.
- No rewrite leaves a relative pronoun that can point to two nouns or be read as subject and object
  (OS, `checks/ch10/fluency_sample_os.md`); several flags (C) remove such pronouns from the current text.

## Flags

### ch07_01.tex

**F1** · Where: ch07_01.tex:12–14 · Severity: should-fix · Pattern: B
Now:
```tex
Es ist aber eine Summe von Anteilen,
einem für jede Komponente, und dieser Abschnitt definiert diese Anteile als Steigungen, die partiellen
molaren Größen.
```
Proposed:
```tex
Es ist aber eine Summe von Anteilen,
je einem für jede Komponente. Dieser Abschnitt definiert diese Anteile, die partiellen
molaren Größen, als Steigungen.
```
Reason: two trailing appositions and an ", und" chain; the name belongs next to "Anteile".

**F2** · Where: ch07_01.tex:14–15 · Severity: should-fix · Pattern: B
Now:
```tex
Der Anteil an der freien Enthalpie ist das chemische Potential jeder Komponente, die
Größe, auf der die Thermodynamik jeder Mischung in diesem Kapitel beruht.
```
Proposed:
```tex
Der Anteil an der freien Enthalpie ist das chemische Potential jeder Komponente.
Auf dieser Größe beruht die Thermodynamik jeder Mischung in diesem Kapitel.
```
Reason: ", die Größe, auf der" first reads as a relative clause on "Komponente" (role-file example).

**F3** · Where: ch07_01.tex:23–24 · Severity: suggestion · Pattern: C
Now:
```tex
In einen Tank
mit reinem Ethanol gegossen, würde dasselbe Mol genau sein eigenes molares Volumen hinzufügen.
```
Proposed:
```tex
In einem Tank
mit reinem Ethanol fügte dasselbe Mol genau sein eigenes molares Volumen hinzu.
```
Reason: fronted participle clause ("Poured into ...") is an English construction.

**F4** · Where: ch07_01.tex:36–39 · Severity: suggestion · Pattern: B
Now:
```tex
Beide haben die Einheit eines
molaren Volumens, $\mathrm{cm^3\,mol^{-1}}$. Die Zusammensetzung beschreibt der Stoffmengenanteil
$x_\mathrm{B}=n_\mathrm{B}/(n_\mathrm{A}+n_\mathrm{B})$, dasselbe Verhältnis wie für ein Gas in
Abschnitt~\ref{sec-ch01-ideal}.
```
Proposed:
```tex
Beide haben die Einheit eines
molaren Volumens ($\mathrm{cm^3\,mol^{-1}}$). Die Zusammensetzung beschreibt der Stoffmengenanteil
$x_\mathrm{B}=n_\mathrm{B}/(n_\mathrm{A}+n_\mathrm{B})$; er ist dasselbe Verhältnis wie für ein Gas in
Abschnitt~\ref{sec-ch01-ideal}.
```
Reason: two comma appositions in a row (unit, then "dasselbe Verhältnis").

**F5** · Where: ch07_01.tex:44–45 · Severity: suggestion · Pattern: B
Now:
```tex
muss der Index daher drei
Variablen nennen, $T$, $p$ und $n_\mathrm{A}$.
```
Proposed:
```tex
muss der Index daher drei
Variablen nennen: $T$, $p$ und $n_\mathrm{A}$.
```
Reason: the list after the verb needs a colon to be read as the three variables.

**F6** · Where: ch07_01.tex:47–49 · Severity: suggestion · Pattern: D
Now:
```tex
Eine Änderung „bei konstanter
Zusammensetzung“ ist eine, bei der sich beide Stoffmengen in festem Verhältnis ändern, sodass jeder
Stoffmengenanteil gleich bleibt.
```
Proposed:
```tex
Bei einer Änderung „bei konstanter
Zusammensetzung“ ändern sich beide Stoffmengen in festem Verhältnis, sodass jeder
Stoffmengenanteil gleich bleibt.
```
Reason: "ist eine, bei der" renders "is one in which".

**F7** · Where: ch07_01.tex:65–67 · Severity: suggestion · Pattern: G
Now:
```tex
Die
Schritte $\mathrm{d}V$ aufzusummieren gleicht dann dem Aufsummieren der Kosten gleicher Artikel zu
einem festen Preis.
```
Proposed:
```tex
Wir
summieren die Schritte $\mathrm{d}V$ dann so auf, wie man die Kosten gleicher Artikel zu
einem festen Preis addiert.
```
Reason: infinitive subject compared with a nominalized "Aufsummieren"; a verb reads better.

**F8** · Where: ch07_01.tex:86–87 · Severity: suggestion · Pattern: B
Now:
```tex
das molare Volumen des reinen Stoffs B, $V_{\mathrm{m,B}}^*$, wobei der Stern wie in Kapitel~6
einen reinen Stoff kennzeichnet.
```
Proposed:
```tex
das molare Volumen $V_{\mathrm{m,B}}^*$ des reinen Stoffs B; der Stern kennzeichnet wie in Kapitel~6
einen reinen Stoff.
```
Reason: §3c: the symbol names "das molare Volumen" and belongs right after it.

**F9** · Where: ch07_01.tex:90–91 · Severity: suggestion · Pattern: E
Now:
```tex
Ethanol und Wasser weichen von diesem Vergleichsfall ab,
im einleitenden Beispiel um \SI{\val{s71-lead-dV}}{\milli\litre}.
```
Proposed:
```tex
Ethanol und Wasser weichen von diesem Vergleichsfall ab;
im einleitenden Beispiel beträgt die Abweichung \SI{\val{s71-lead-dV}}{\milli\litre}.
```
Reason: the amount trails after the verb particle as an English afterthought.

**F10** · Where: ch07_01.tex:104–105 · Severity: should-fix · Pattern: C
Now:
```tex
Ein zweiter Weg geht vom molaren Volumen der Mischung aus, $\Vm=V/n$ mit
$n=n_\mathrm{A}+n_\mathrm{B}$, das eine Dichte für jede Zusammensetzung unmittelbar liefert.
```
Proposed:
```tex
Ein zweiter Weg geht vom molaren Volumen $\Vm=V/n$ der Mischung aus, mit
$n=n_\mathrm{A}+n_\mathrm{B}$. Eine Dichtemessung liefert es für jede Zusammensetzung unmittelbar.
```
Reason: "das eine Dichte ... liefert" can be read with "das" as subject or object (OS pronoun rule); formula after the particle.

**F11** · Where: ch07_01.tex:121–122 · Severity: suggestion · Pattern: D
Now:
```tex
und bei
$x_\mathrm{B}=0$, um $x_\mathrm{B}$ zurück, den Wert
```
Proposed:
```tex
und bei
$x_\mathrm{B}=0$, im Abstand $x_\mathrm{B}$ in der Gegenrichtung, den Wert
```
Reason: "um x_B zurück" renders "a distance x_B back".

**F12** · Where: ch07_01.tex:139–141 · Severity: suggestion · Pattern: E
Now:
```tex
Beide partiellen molaren Volumina von Ethanol und Wasser bei \SI{\val{s71-T-C}}{\degreeCelsius},
berechnet aus einer Anpassung an gemessene Dichten, sind in Abbildung~\ref{fig-ch07-pmq-vpartial}
aufgetragen.
```
Proposed:
```tex
Abbildung~\ref{fig-ch07-pmq-vpartial} zeigt die partiellen molaren Volumina von Ethanol und Wasser bei \SI{\val{s71-T-C}}{\degreeCelsius},
berechnet aus einer Anpassung an gemessene Dichten.
```
Reason: "Beide ... von Ethanol und Wasser" plus a participle insertion before a passive verb.

**F13** · Where: ch07_01.tex:148 · Severity: suggestion · Pattern: B
Now:
```tex
Wasserkurve ein flaches Maximum, $\val{s71-fig-VAmax}\ \mathrm{cm^3\,mol^{-1}}$, knapp über dem Wert
```
Proposed:
```tex
Wasserkurve ein flaches Maximum von $\val{s71-fig-VAmax}\ \mathrm{cm^3\,mol^{-1}}$, knapp über dem Wert
```
Reason: comma apposition of a value (OS P3, R_H example).

**F14** · Where: ch07_01.tex:154 · Severity: should-fix · Pattern: B
Now:
```tex
den seine Moleküle in der Mischung einnehmen, eine Größe, die nie negativ sein könnte.}
```
Proposed:
```tex
den seine Moleküle in der Mischung einnehmen. Eine solche Größe könnte nie negativ sein.}
```
Reason: ", eine Größe, die" is the trailing apposition the role file names.

**F15** · Where: ch07_01.tex:162–163 · Severity: should-fix · Pattern: B
Now:
```tex
sondern die Änderung des Volumens der ganzen Mischung, der eigene Anteil des gelösten Stoffs und seine
Wirkung auf das Lösungsmittel zusammen.
```
Proposed:
```tex
sondern die Änderung des Volumens der ganzen Mischung. Diese Änderung umfasst beides: den eigenen Anteil des gelösten Stoffs und seine
Wirkung auf das Lösungsmittel.
```
Reason: a verbless nominative apposition closes the box; the reader looks for its verb.

**F16** · Where: ch07_01.tex:166–168 · Severity: should-fix · Pattern: B
Now:
```tex
Die Steigung der
Enthalpie, $H_\mathrm{B}=(\partial H/\partial n_\mathrm{B})_{T,p,n_{\mathrm{J}\ne\mathrm{B}}}$, oder
jeder anderen extensiven Größe, etwa der Entropie, ist die \term{partielle molare Größe} von B.
```
Proposed:
```tex
Die Steigung der
Enthalpie oder jeder anderen extensiven Größe, etwa der Entropie, ist die \term{partielle molare Größe} von B;
für die Enthalpie ist das $H_\mathrm{B}=(\partial H/\partial n_\mathrm{B})_{T,p,n_{\mathrm{J}\ne\mathrm{B}}}$.
```
Reason: the formula splits "der Enthalpie ... oder jeder anderen extensiven Größe" and the subject from its verb.

**F17** · Where: ch07_01.tex:171–173 · Severity: should-fix · Pattern: A
Now:
```tex
Das Argument vom Füllen gilt unverändert und ergibt
$H=\sum_\mathrm{J}n_\mathrm{J}H_\mathrm{J}$, wobei die Summe über jede Komponente J läuft, und eine
Summe derselben Form für jede andere extensive Größe.
```
Proposed:
```tex
Das Argument vom Füllen gilt unverändert und ergibt für jede extensive Größe eine Summe derselben
Form, für die Enthalpie etwa $H=\sum_\mathrm{J}n_\mathrm{J}H_\mathrm{J}$, wobei die Summe über jede Komponente J läuft.
```
Reason: after the "wobei" clause, "und eine Summe" no longer finds "ergibt".

**F18** · Where: ch07_01.tex:203–204 · Severity: suggestion · Pattern: B
Now:
```tex
Die Spüllösung ist um \SI{\val{s71-ex-dV}}{\milli\litre}
kleiner, eine Kontraktion um \val{s71-ex-pct}\,\%.
```
Proposed:
```tex
Die Spüllösung ist um \SI{\val{s71-ex-dV}}{\milli\litre}
kleiner; das ist eine Kontraktion um \val{s71-ex-pct}\,\%.
```
Reason: trailing apposition after the verb.

**F19** · Where: ch07_01.tex:228–230 · Severity: suggestion · Pattern: B
Now:
```tex
ihre
\emph{partielle molare freie Enthalpie}, die freie Enthalpie, um die ein großer Tank der Mischung pro
zugegebenem Mol B zunimmt.
```
Proposed:
```tex
ihre
\emph{partielle molare freie Enthalpie}, also die Zunahme der freien Enthalpie eines großen Tanks der Mischung pro
zugegebenem Mol B.
```
Reason: apposition plus relative clause in which the tank, not its Gibbs energy, "nimmt zu".

**F20** · Where: ch07_01.tex:251–252 · Severity: should-fix · Pattern: B
Now:
```tex
Die freie Enthalpie einer Mischung ist also eine Summe von Anteilen, jeder das Produkt aus der
Stoffmenge einer Komponente und ihrem chemischen Potential.
```
Proposed:
```tex
Die freie Enthalpie einer Mischung ist also eine Summe von Anteilen; jeder ist das Produkt aus der
Stoffmenge einer Komponente und ihrem chemischen Potential.
```
Reason: English absolute construction ("each the product of") has no verb in German.

**F21** · Where: ch07_01.tex:265 · Severity: suggestion · Pattern: B
Now:
```tex
Die Fundamentalgleichung, Gl.~\ref{eq-ch07-pmq-dg}, verknüpft auch
```
Proposed:
```tex
Die Fundamentalgleichung (Gl.~\ref{eq-ch07-pmq-dg}) verknüpft auch
```
Reason: equation number as comma apposition between subject and verb; German puts it in parentheses.

**F22** · Where: ch07_01.tex:288 · Severity: suggestion · Pattern: B
Now:
```tex
Die Fundamentalgleichung und die Summe, Gl.~\ref{eq-ch07-pmq-dg} und~\ref{eq-ch07-pmq-gsum}, liefern
```
Proposed:
```tex
Die Fundamentalgleichung und die Summe (Gl.~\ref{eq-ch07-pmq-dg} und~\ref{eq-ch07-pmq-gsum}) liefern
```
Reason: as F21.

**F23** · Where: ch07_01.tex:325–328 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Messung eines chemischen
Potentials über den ganzen Bereich der Zusammensetzung legt daher das andere fest, sobald dessen Wert
bei einer Zusammensetzung bekannt ist, und
Abschnitt~\ref{sec-ch07-activities} nutzt das,
```
Proposed:
```tex
Misst man ein chemisches
Potential über den ganzen Bereich der Zusammensetzung und kennt man das andere bei einer
Zusammensetzung, so liegt das andere daher fest.
Abschnitt~\ref{sec-ch07-activities} nutzt das,
```
Reason: "dessen" can point to either potential; nominal subject; ", und Abschnitt" chain.

**F24** · Where: ch07_01.tex:358–359 · Severity: suggestion · Pattern: B
Now:
```tex
ergibt die Summe
$V_\mathrm{A}=\val{s71-gdi-VA}\ \mathrm{cm^3\,mol^{-1}}$, den Wert der Wasserkurve an dieser Stelle.
```
Proposed:
```tex
ergibt die Summe
$V_\mathrm{A}=\val{s71-gdi-VA}\ \mathrm{cm^3\,mol^{-1}}$; das ist der Wert der Wasserkurve an dieser Stelle.
```
Reason: trailing accusative apposition after a formula.

**F25** · Where: ch07_01.tex:364–367 · Severity: should-fix · Pattern: E
Now:
```tex
Spirituosen in den Vereinigten Staaten geben ihren Alkoholgehalt in Volumenprozent an, und
Bundesvorschriften definieren den Wert in Proof, bei \SI{\val{s71-ip-Ctemp}}{\degreeCelsius}
(\SI{\val{s71-ip-Ktemp}}{\kelvin}; \val{s71-ip-Ftemp}~\textdegree F), als das Doppelte dieser
Prozentzahl.
```
Proposed:
```tex
Spirituosen in den Vereinigten Staaten geben ihren Alkoholgehalt in Volumenprozent an.
Bundesvorschriften definieren den Wert in Proof als das Doppelte dieser Prozentzahl, bezogen auf
\SI{\val{s71-ip-Ctemp}}{\degreeCelsius} (\SI{\val{s71-ip-Ktemp}}{\kelvin}; \val{s71-ip-Ftemp}~\textdegree F).
```
Reason: three temperatures inserted between object and "als das Doppelte"; the definition is lost.

**F26** · Where: ch07_01.tex:370–373 · Severity: should-fix · Pattern: E
Now:
```tex
Das Wasser in denselben
\SI{\val{s71-ip-Vb}}{\milli\litre} füllte für sich allein \SI{\val{s71-ip-VW}}{\milli\litre}, nach der
Anpassung hinter Abbildung~\ref{fig-ch07-pmq-vpartial}, bei \SI{\val{s71-ip-Ctemp}}{\degreeCelsius}
ausgewertet.
```
Proposed:
```tex
Nach der Anpassung hinter Abbildung~\ref{fig-ch07-pmq-vpartial}, bei
\SI{\val{s71-ip-Ctemp}}{\degreeCelsius} ausgewertet, füllte das Wasser in denselben
\SI{\val{s71-ip-Vb}}{\milli\litre} für sich allein \SI{\val{s71-ip-VW}}{\milli\litre}.
```
Reason: two source tails after the result; German names the source first.

**F27** · Where: ch07_01.tex:376–378 · Severity: suggestion · Pattern: C
Now:
```tex
Man bestimmt ihn stattdessen aus der Dichte, die mit einem Aräometer
und einem Thermometer abgelesen und mit amtlichen Tabellen umgerechnet wird, die auf Messungen an
Mischungen beruhen.
```
Proposed:
```tex
Man bestimmt ihn stattdessen aus der Dichte: Man liest sie mit einem Aräometer
und einem Thermometer ab und rechnet sie mit amtlichen Tabellen um, die auf Messungen an
Mischungen beruhen.
```
Reason: two stacked relative clauses, the first a double passive.

### ch07_01_practice.tex

**F28** · Where: ch07_01_practice.tex:9–10 · Severity: suggestion · Pattern: E
Now:
```tex
(b) Um wie viel ist es kleiner als die Volumina der beiden reinen
Flüssigkeiten, mit den Dichten aus Beispiel~\ref{ex-ch07-pmq-rinse}?}
```
Proposed:
```tex
(b) Um wie viel ist es kleiner als die Volumina der beiden reinen
Flüssigkeiten? Verwenden Sie die Dichten aus Beispiel~\ref{ex-ch07-pmq-rinse}.}
```
Reason: the data source trails after the question.

**F29** · Where: ch07_01_practice.tex:30–31 · Severity: suggestion · Pattern: E
Now:
```tex
die Änderung des partiellen molaren Volumens des Ethanols über denselben Schritt
ab, mit den Stoffmengenanteilen in der Mitte des Schritts, und geben Sie an, ob es steigt oder fällt.}
```
Proposed:
```tex
die Änderung des partiellen molaren Volumens des Ethanols über denselben Schritt
ab; setzen Sie dabei die Stoffmengenanteile in der Mitte des Schritts ein. Geben Sie an, ob dieses Volumen steigt oder fällt.}
```
Reason: a "mit" tail after the verb particle, then a far-off "es".

**F30** · Where: ch07_01_practice.tex:59–61 · Severity: suggestion · Pattern: B
Now:
```tex
wenn sich die Volumina der reinen Flüssigkeiten addierten,
mit $V_{\mathrm{m,A}}^*=\val{s71-VAstar}\ \mathrm{cm^3\,mol^{-1}}$ und
$V_{\mathrm{m,B}}^*=\val{s71-VBstar}\ \mathrm{cm^3\,mol^{-1}}$.}
```
Proposed:
```tex
wenn sich die Volumina der reinen Flüssigkeiten addierten;
verwenden Sie $V_{\mathrm{m,A}}^*=\val{s71-VAstar}\ \mathrm{cm^3\,mol^{-1}}$ und
$V_{\mathrm{m,B}}^*=\val{s71-VBstar}\ \mathrm{cm^3\,mol^{-1}}$.}
```
Reason: the "mit" tail attaches to the "wenn" clause ("vergleichen ... mit ... mit").

### ch07_01_solutions.tex

**F31** · Where: ch07_01_solutions.tex:23–24 · Severity: suggestion · Pattern: B
Now:
```tex
Steigung in der Mitte des Schritts am nächsten, hier einer Mischung aus \SI{\val{s71-e2-mA}}{\gram}
Wasser mit der mittleren Masse Ethanol, $x_\mathrm{B}=\val{s71-e2-xB}$.
```
Proposed:
```tex
Steigung in der Mitte des Schritts am nächsten; hier ist das eine Mischung aus \SI{\val{s71-e2-mA}}{\gram}
Wasser mit der mittleren Masse Ethanol ($x_\mathrm{B}=\val{s71-e2-xB}$).
```
Reason: two trailing appositions after "am nächsten".

**F32** · Where: ch07_01_solutions.tex:36–38 · Severity: suggestion · Pattern: B
Now:
```tex
mit den
Stoffmengenanteilen in seiner Mitte, $x_\mathrm{B}=\val{s71-e4-xm}$ und
$x_\mathrm{A}=\val{s71-e4-xAm}$.
```
Proposed:
```tex
mit den
Stoffmengenanteilen $x_\mathrm{B}=\val{s71-e4-xm}$ und
$x_\mathrm{A}=\val{s71-e4-xAm}$ in seiner Mitte.
```
Reason: §3c: the values name "den Stoffmengenanteilen".

**F33** · Where: ch07_01_solutions.tex:41–42 · Severity: suggestion · Pattern: E
Now:
```tex
Das partielle molare Volumen des Ethanols steigt, um
weniger als halb so viel, wie das des Wassers fällt,
```
Proposed:
```tex
Das partielle molare Volumen des Ethanols steigt um
weniger als halb so viel, wie das des Wassers fällt,
```
Reason: the comma turns the amount into an afterthought.

**F34** · Where: ch07_01_solutions.tex:65–66 · Severity: suggestion · Pattern: B
Now:
```tex
${}=-\SI{\val{s71-e6-dGmove}}{\joule}$, negativ, wie es
eine spontane Zustandsänderung bei konstanter Temperatur und konstantem Druck verlangt.}
```
Proposed:
```tex
${}=-\SI{\val{s71-e6-dGmove}}{\joule}$. Der Wert ist negativ, wie es
eine spontane Zustandsänderung bei konstanter Temperatur und konstantem Druck verlangt.}
```
Reason: a bare adjective ", negativ," after a value.

**F35** · Where: ch07_01_solutions.tex:100–102 · Severity: suggestion · Pattern: D
Now:
```tex
Reines
Ethanol, mit $V_{\mathrm{m,B}}^*=\val{s71-VBstar}\ \mathrm{cm^3\,mol^{-1}}$, gewinnt
\SI{\val{s71-p2-dmupure}}{\joule\per\mole}.
```
Proposed:
```tex
Für reines
Ethanol mit $V_{\mathrm{m,B}}^*=\val{s71-VBstar}\ \mathrm{cm^3\,mol^{-1}}$ steigt das chemische Potential um
\SI{\val{s71-p2-dmupure}}{\joule\per\mole}.
```
Reason: "Ethanol ... gewinnt X J/mol" renders "gains"; the "mit" insertion is English.

### ch07_02.tex

**F36** · Where: ch07_02.tex:39–42 · Severity: suggestion · Pattern: B
Now:
```tex
liegt das chemische Potential des
Stickstoffs, mit $x_\mathrm{N_2}=\val{s72-y-n2}$, um \SI{\val{s72-mu-n2}}{\kilo\joule\per\mole}
unter dem von reinem Stickstoff beim selben Druck. Das des Argons, mit $x_\mathrm{Ar}=\val{s72-y-ar}$,
liegt
```
Proposed:
```tex
liegt das chemische Potential des
Stickstoffs ($x_\mathrm{N_2}=\val{s72-y-n2}$) um \SI{\val{s72-mu-n2}}{\kilo\joule\per\mole}
unter dem von reinem Stickstoff beim selben Druck. Das des Argons ($x_\mathrm{Ar}=\val{s72-y-ar}$)
liegt
```
Reason: comma insertions "mit x = ..." between subject and verb, twice.

**F37** · Where: ch07_02.tex:81–82 · Severity: suggestion · Pattern: B
Now:
```tex
also hat $\Delta_\mathrm{mix}G$ die Einheit von $nRT$, Joule, und
$\Delta_\mathrm{mix}S$ die von $nR$, Joule pro Kelvin.
```
Proposed:
```tex
also hat $\Delta_\mathrm{mix}G$ die Einheit von $nRT$ (Joule) und
$\Delta_\mathrm{mix}S$ die von $nR$ (Joule pro Kelvin).
```
Reason: "Joule, und" reads as a list item.

**F38** · Where: ch07_02.tex:103 · Severity: suggestion · Pattern: B
Now:
```tex
An den Enden des Bereichs geht das Produkt gegen null, bei $x=1$, weil
```
Proposed:
```tex
An den Enden des Bereichs geht das Produkt gegen null: bei $x=1$, weil
```
Reason: the two cases after the verb need a colon.

**F39** · Where: ch07_02.tex:111–113 · Severity: should-fix · Pattern: E
Now:
```tex
Die Mischungsentropie,
Gl.~\ref{eq-ch07-idl-smix}, folgt auch ohne chemische Potentiale aus
Abschnitt~\ref{sec-ch04-entropy}.
```
Proposed:
```tex
Die Mischungsentropie
(Gl.~\ref{eq-ch07-idl-smix}) folgt auch aus Abschnitt~\ref{sec-ch04-entropy}, ganz ohne chemische
Potentiale.
```
Reason: "ohne chemische Potentiale aus Abschnitt 4.x" reads as "without the chemical potentials of Section 4.x".

**F40** · Where: ch07_02.tex:141–144 · Severity: should-fix · Pattern: D
Now:
```tex
Bei
\SI{\val{s72-T-r}}{\kelvin} hat eine Komponente mit dem Stoffmengenanteil \val{s72-trace-y} gegenüber
dem reinen Stoff das chemische Potential $RT\ln x_\mathrm{B}=-\SI{\val{s72-trace-mu}}{\kilo\joule\per\mole}$,
verglichen mit $-\SI{\val{s72-half-mu}}{\kilo\joule\per\mole}$ bei gleichen Stoffmengen beider Komponenten.
```
Proposed:
```tex
Bei
\SI{\val{s72-T-r}}{\kelvin} beträgt das chemische Potential einer Komponente mit dem Stoffmengenanteil \val{s72-trace-y}, gemessen am
reinen Stoff, $RT\ln x_\mathrm{B}=-\SI{\val{s72-trace-mu}}{\kilo\joule\per\mole}$;
bei gleichen Stoffmengen beider Komponenten beträgt es dagegen $-\SI{\val{s72-half-mu}}{\kilo\joule\per\mole}$.
```
Reason: "verglichen mit" tail (role-file calque); "hat ... gegenüber dem reinen Stoff das chemische Potential" is stiff.

**F41** · Where: ch07_02.tex:150–152 · Severity: suggestion · Pattern: B
Now:
```tex
$\Delta_\mathrm{mix}G=-\SI{\val{s72-air-dg}}{\kilo\joule\per\mole}$, die Zahl aus dem ersten
Absatz, und $\Delta_\mathrm{mix}S=\SI{\val{s72-air-ds}}{\joule\per\kelvin\per\mole}$. Argon, nur
\val{s72-air-ar-y-pct}\,\% der Luft, liefert \val{s72-air-ar-pct}\,\% der Summe,
```
Proposed:
```tex
$\Delta_\mathrm{mix}G=-\SI{\val{s72-air-dg}}{\kilo\joule\per\mole}$ (die Zahl aus dem ersten
Absatz) und $\Delta_\mathrm{mix}S=\SI{\val{s72-air-ds}}{\joule\per\kelvin\per\mole}$. Argon macht nur
\val{s72-air-ar-y-pct}\,\% der Luft aus, liefert aber \val{s72-air-ar-pct}\,\% der Summe,
```
Reason: apposition between two formulas; "Argon, nur … % der Luft, liefert" is an English apposition.

**F42** · Where: ch07_02.tex:155–156 · Severity: suggestion · Pattern: B
Now:
```tex
Entmischen ist die Umkehrung
des Mischens, mit $\Delta G=-\Delta_\mathrm{mix}G>0$, und
```
Proposed:
```tex
Entmischen ist die Umkehrung
des Mischens ($\Delta G=-\Delta_\mathrm{mix}G>0$), und
```
Reason: "mit"-formula tail inside an ", und" chain.

**F43** · Where: ch07_02.tex:163–165 · Severity: should-fix · Pattern: E
Now:
```tex
Wird eine kleine Menge aus einer großen Mischung entfernt, so
steigt ihr chemisches Potential vom Wert in der Mischung auf den des reinen Gases beim selben Druck,
um $-RT\ln x_\mathrm{CO_2}$ pro Mol (Gl.~\ref{eq-ch07-idl-mugas}).
```
Proposed:
```tex
Wird eine kleine Menge aus einer großen Mischung entfernt, so
steigt das chemische Potential dieser Menge um $-RT\ln x_\mathrm{CO_2}$ pro Mol (Gl.~\ref{eq-ch07-idl-mugas}),
vom Wert in der Mischung auf den des reinen Gases beim selben Druck.
```
Reason: "ihr" can point to "Menge" or "Mischung"; the key quantity trails after a long phrase.

**F44** · Where: ch07_02.tex:168–169 · Severity: suggestion · Pattern: B
Now:
```tex
Für Kohlenstoffdioxid, das direkt aus der Atmosphäre entnommen wird, mit seinem heutigen
Stoffmengenanteil von \val{s72-ip-yair}, beträgt
```
Proposed:
```tex
Für Kohlenstoffdioxid, das direkt aus der Atmosphäre entnommen wird (heutiger
Stoffmengenanteil \val{s72-ip-yair}), beträgt
```
Reason: a "mit" phrase after the relative clause, before the verb.

**F45** · Where: ch07_02.tex:178 · Severity: suggestion · Pattern: B
Now:
```tex
der Abscheidung in einem Kohlekraftwerk, eine Folge allein des Logarithmus.
```
Proposed:
```tex
der Abscheidung in einem Kohlekraftwerk; das ist allein eine Folge des Logarithmus.
```
Reason: trailing nominative apposition without a reference noun.

**F46** · Where: ch07_02.tex:269–272 · Severity: suggestion · Pattern: A
Now:
```tex
Ihre
Mischungsenthalpie und ihr Mischungsvolumen sind null, und eine äquimolare Benzol-Toluol-Lösung bei
\SI{\val{s72-bt-T}}{\kelvin} hat $\Delta_\mathrm{mix}G=-\SI{\val{s72-mc-dg}}{\kilo\joule\per\mole}$,
den Wert für jede äquimolare ideale Mischung bei dieser Temperatur.
```
Proposed:
```tex
Ihre
Mischungsenthalpie und ihr Mischungsvolumen sind null. Eine äquimolare Benzol-Toluol-Lösung bei
\SI{\val{s72-bt-T}}{\kelvin} hat $\Delta_\mathrm{mix}G=-\SI{\val{s72-mc-dg}}{\kilo\joule\per\mole}$;
das ist der Wert für jede äquimolare ideale Mischung bei dieser Temperatur.
```
Reason: ", und" joins a new example, which then ends in an apposition.

**F47** · Where: ch07_02.tex:277–279 · Severity: suggestion · Pattern: B
Now:
```tex
Die
Zahl solcher Anordnungen ist der Binomialkoeffizient aus Gl.~\ref{eq-ch04-spo-binom},
$W=N!/(N_\mathrm{A}!\,N_\mathrm{B}!)$, während
```
Proposed:
```tex
Die
Zahl solcher Anordnungen ist der Binomialkoeffizient $W=N!/(N_\mathrm{A}!\,N_\mathrm{B}!)$
aus Gl.~\ref{eq-ch04-spo-binom}, während
```
Reason: §3a: equation number and formula side by side; §3c: the formula names the coefficient.

**F48** · Where: ch07_02.tex:291–293 · Severity: suggestion · Pattern: D
Now:
```tex
Die
Stirling-Formel für jede der drei Fakultäten bringt die Terme $-N$, $+N_\mathrm{A}$ und
$+N_\mathrm{B}$ herein, die sich
```
Proposed:
```tex
Wenden wir die
Stirling-Formel auf jede der drei Fakultäten an, so entstehen die Terme $-N$, $+N_\mathrm{A}$ und
$+N_\mathrm{B}$, die sich
```
Reason: "bringt ... herein" renders "brings in".

**F49** · Where: ch07_02.tex:295–297 · Severity: suggestion · Pattern: A
Now:
```tex
so ergibt sich die zweite Zeile, und die
Verhältnisse $N_\mathrm{A}/N=x_\mathrm{A}$ und $N_\mathrm{B}/N=x_\mathrm{B}$, mit
$N_\mathrm{A}=x_\mathrm{A}N$ und $N_\mathrm{B}=x_\mathrm{B}N$, ergeben die dritte,
```
Proposed:
```tex
so ergibt sich die zweite Zeile. Die
Verhältnisse $N_\mathrm{A}/N=x_\mathrm{A}$ und $N_\mathrm{B}/N=x_\mathrm{B}$ (mit
$N_\mathrm{A}=x_\mathrm{A}N$ und $N_\mathrm{B}=x_\mathrm{B}N$) ergeben die dritte,
```
Reason: four formulas between ", und die" and its verb.

**F50** · Where: ch07_02.tex:306–309 · Severity: should-fix · Pattern: A
Now:
```tex
und die Avogadro-Konstante mal
$k_\mathrm{B}$ ist $R$, also ist $Nk_\mathrm{B}=nR$, und die Mischungsentropie beträgt
$-nR\,(x_\mathrm{A}\ln x_\mathrm{A}+x_\mathrm{B}\ln x_\mathrm{B})$, also
Gl.~\ref{eq-ch07-idl-smix} für die Flüssigkeit.
```
Proposed:
```tex
und die Avogadro-Konstante mal
$k_\mathrm{B}$ ist $R$. Also ist $Nk_\mathrm{B}=nR$, und die Mischungsentropie beträgt
$-nR\,(x_\mathrm{A}\ln x_\mathrm{A}+x_\mathrm{B}\ln x_\mathrm{B})$; das ist
Gl.~\ref{eq-ch07-idl-smix} für die Flüssigkeit.
```
Reason: one sentence with ", und ... also ..., und ..., also"; the result gets lost.

**F51** · Where: ch07_02.tex:314–315 · Severity: suggestion · Pattern: D
Now:
```tex
\textit{Man meint leicht, eine ideale Lösung sei eine, deren Moleküle nicht wechselwirken, wie die
Moleküle eines idealen Gases.}
```
Proposed:
```tex
\textit{Man meint leicht, in einer idealen Lösung wechselwirkten die Moleküle nicht, wie die
Moleküle eines idealen Gases.}
```
Reason: "sei eine, deren" renders "is one whose".

**F52** · Where: ch07_02.tex:316–318 · Severity: suggestion · Pattern: B
Now:
```tex
Ihre Verdampfungsenthalpien
messen diese Anziehung, \SI{\val{s72-mc-hb}}{\kilo\joule\per\mole} für Benzol und
\SI{\val{s72-mc-ht}}{\kilo\joule\per\mole} für Toluol.
```
Proposed:
```tex
Ihre Verdampfungsenthalpien
(\SI{\val{s72-mc-hb}}{\kilo\joule\per\mole} für Benzol und
\SI{\val{s72-mc-ht}}{\kilo\joule\per\mole} für Toluol) messen diese Anziehung.
```
Reason: §3c: the values belong to "Verdampfungsenthalpien", not after the verb.

**F53** · Where: ch07_02.tex:340–341 · Severity: suggestion · Pattern: C
Now:
```tex
wobei $K_\mathrm{H}$, das die Einheit eines Drucks hat, die Henry-Konstante von B im gegebenen
Lösungsmittel bei der gegebenen Temperatur ist.
```
Proposed:
```tex
wobei $K_\mathrm{H}$ die Henry-Konstante von B im gegebenen
Lösungsmittel bei der gegebenen Temperatur ist; sie hat die Einheit eines Drucks.
```
Reason: relative clause between symbol and predicate, with an odd neuter "das" for the constant.

**F54** · Where: ch07_02.tex:346–347 · Severity: suggestion · Pattern: B
Now:
```tex
weil die Gibbs-Duhem-Gleichung,
Gl.~\ref{eq-ch07-pmq-gd}, die Änderung
```
Proposed:
```tex
weil die Gibbs-Duhem-Gleichung
(Gl.~\ref{eq-ch07-pmq-gd}) die Änderung
```
Reason: as F21.

**F55** · Where: ch07_02.tex:386–389 · Severity: should-fix · Pattern: B
Now:
```tex
Tabellen der
Gaslöslichkeit geben dieselbe Information in verschiedenen Formen an, oft als Kehrwert, als gelöste
Konzentration pro Einheit des Partialdrucks, und wir rechnen jeden solchen Wert in $K_\mathrm{H}$ in
bar um.
```
Proposed:
```tex
Tabellen der
Gaslöslichkeit geben dieselbe Information in verschiedenen Formen an, oft als Kehrwert, also als gelöste
Konzentration pro Einheit des Partialdrucks. Wir rechnen jeden solchen Wert in $K_\mathrm{H}$ in
bar um.
```
Reason: "als Kehrwert, als gelöste Konzentration" reads as two different forms; then ", und wir".

**F56** · Where: ch07_02.tex:393–394 · Severity: suggestion · Pattern: B
Now:
```tex
Oberhalb seiner kritischen Temperatur,
\SI{\val{s72-o2-tc}}{\kelvin}, bildet
```
Proposed:
```tex
Oberhalb seiner kritischen Temperatur von
\SI{\val{s72-o2-tc}}{\kelvin} bildet
```
Reason: comma apposition of a value (OS P3).

**F57** · Where: ch07_02.tex:410–412 · Severity: should-fix · Pattern: B
Now:
```tex
Die
Luft ist mit Wasserdampf gesättigt, dessen Partialdruck der Dampfdruck des Wassers ist,
\SI{\val{s72-ex-pw}}{\bar}, und der Stoffmengenanteil
```
Proposed:
```tex
Die
Luft ist mit Wasserdampf gesättigt, dessen Partialdruck gleich dem Dampfdruck
\SI{\val{s72-ex-pw}}{\bar} des Wassers ist; der Stoffmengenanteil
```
Reason: §3c: the value stands after the verb of the relative clause; ", und der" then seems to continue it.

**F58** · Where: ch07_02.tex:413–415 · Severity: should-fix · Pattern: G
Now:
```tex
Gesucht sind eine Abschätzung des Stoffmengenanteils des Sauerstoffs im Wasser und
seiner Konzentration in Milligramm pro Liter, der Einheit für natürliche Gewässer, und ihr Vergleich
mit der gemessenen Löslichkeit, \SI{\val{s72-ex-meas}}{\milli\gram\per\litre}.
```
Proposed:
```tex
Abzuschätzen sind der Stoffmengenanteil des Sauerstoffs im Wasser und
seine Konzentration in Milligramm pro Liter (der Einheit für natürliche Gewässer); die Abschätzung ist
mit der gemessenen Löslichkeit von \SI{\val{s72-ex-meas}}{\milli\gram\per\litre} zu vergleichen.
```
Reason: nominal chain "eine Abschätzung des ... und seiner ..., der Einheit ..., und ihr Vergleich".

**F59** · Where: ch07_02.tex:419–420 · Severity: should-fix · Pattern: B
Now:
```tex
Das Henry-Gesetz, Gl.~\ref{eq-ch07-idl-henry}, mit
$K_\mathrm{H}$ aus Tabelle~\ref{tab-ch07-idl-henry}, liefert den Stoffmengenanteil.
```
Proposed:
```tex
Das Henry-Gesetz (Gl.~\ref{eq-ch07-idl-henry}) liefert mit
$K_\mathrm{H}$ aus Tabelle~\ref{tab-ch07-idl-henry} den Stoffmengenanteil.
```
Reason: two appositions separate subject and verb.

**F60** · Where: ch07_02.tex:436–437 · Severity: suggestion · Pattern: B
Now:
```tex
Mit der
molaren Masse des Sauerstoffs, \SI{\val{s72-mo2}}{\gram\per\mole}, sind das
```
Proposed:
```tex
Mit der
molaren Masse \SI{\val{s72-mo2}}{\gram\per\mole} des Sauerstoffs sind das
```
Reason: §3c: the value names "der molaren Masse".

**F61** · Where: ch07_02.tex:456–459 · Severity: should-fix · Pattern: B
Now:
```tex
Ethanol und Wasser sind ein Beispiel (Abbildung~\ref{fig-ch07-idl-deviation}),
gemessen bei einem konstanten Druck von
\val{s72-atm}~atm, wobei sich die Temperatur, bei der die Mischung siedet, mit der Zusammensetzung
zwischen \val{s72-ew-Tmin} und \SI{\val{s72-ew-Tmax}}{\kelvin} ändert.
```
Proposed:
```tex
Ein Beispiel sind Ethanol und Wasser, gemessen bei einem konstanten Druck von
\val{s72-atm}~atm (Abbildung~\ref{fig-ch07-idl-deviation}). Die Temperatur, bei der die Mischung siedet, ändert sich dabei mit der Zusammensetzung
zwischen \val{s72-ew-Tmin} und \SI{\val{s72-ew-Tmax}}{\kelvin}.
```
Reason: participle tail after the reference, then "wobei" with a nested relative clause.

**F62** · Where: ch07_02.tex:463–465 · Severity: suggestion · Pattern: B
Now:
```tex
und das Henry-Gesetz lautet, durch $p_\mathrm{J}^*$ geteilt,
$p_\mathrm{J}/p_\mathrm{J}^*=(K_\mathrm{H}/p_\mathrm{J}^*)\,x_\mathrm{J}$, eine Gerade von null aus mit
der Steigung $K_\mathrm{H}/p_\mathrm{J}^*$.
```
Proposed:
```tex
und das Henry-Gesetz lautet, durch $p_\mathrm{J}^*$ geteilt,
$p_\mathrm{J}/p_\mathrm{J}^*=(K_\mathrm{H}/p_\mathrm{J}^*)\,x_\mathrm{J}$; das ist eine Gerade von null aus mit
der Steigung $K_\mathrm{H}/p_\mathrm{J}^*$.
```
Reason: trailing apposition after a formula.

**F63** · Where: ch07_02.tex:481–483 · Severity: should-fix · Pattern: E
Now:
```tex
Beide Komponenten liegen über ihren Raoult-Geraden, bei einem Stoffmengenanteil des Ethanols von
\val{s72-ew-mid-x} das Ethanol um \val{s72-ew-mid-e-pct}\,\% und das Wasser um
\val{s72-ew-mid-w-pct}\,\%.
```
Proposed:
```tex
Beide Komponenten liegen über ihren Raoult-Geraden; bei einem Stoffmengenanteil des Ethanols von
\val{s72-ew-mid-x} liegt das Ethanol um \val{s72-ew-mid-e-pct}\,\% darüber und das Wasser um
\val{s72-ew-mid-w-pct}\,\%.
```
Reason: verbless elliptical tail; English order with the condition in the middle.

**F64** · Where: ch07_02.tex:488–491 · Severity: should-fix · Pattern: B
Now:
```tex
Alle Punkte des Wassers mit Stoffmengenanteilen des Wassers bis
\val{s72-ew-xw-max} haben relative Partialdrücke, die \val{s72-ew-rw-lo}- bis
\val{s72-ew-rw-hi}-mal so groß sind wie ihr Stoffmengenanteil, nahe an einer einzigen Henry-Geraden
mit einer Steigung von etwa \val{s72-ew-kslope-w}.
```
Proposed:
```tex
Alle Punkte des Wassers mit Stoffmengenanteilen des Wassers bis
\val{s72-ew-xw-max} liegen nahe an einer einzigen Henry-Geraden mit einer Steigung von etwa
\val{s72-ew-kslope-w}; ihre relativen Partialdrücke sind \val{s72-ew-rw-lo}- bis
\val{s72-ew-rw-hi}-mal so groß wie ihr Stoffmengenanteil.
```
Reason: the main point ("nahe an einer Henry-Geraden") is a verbless tail after a relative clause.

**F65** · Where: ch07_02.tex:494–495 · Severity: suggestion · Pattern: B
Now:
```tex
Diese Gerade hat eine Steigung von etwa
\val{s72-ew-kslope-e}, unsicher um etwa \val{s72-ew-kslope-e-unc-pct}\,\%, weil die Zusammensetzung
```
Proposed:
```tex
Diese Gerade hat eine Steigung von etwa
\val{s72-ew-kslope-e}; dieser Wert ist um etwa \val{s72-ew-kslope-e-unc-pct}\,\% unsicher, weil die Zusammensetzung
```
Reason: participle tail "unsicher um etwa" after a value.

**F66** · Where: ch07_02.tex:505–507 · Severity: should-fix · Pattern: B
Now:
```tex
bildet sich zwischen dem
Wasserstoffatom des Chloroforms und dem Sauerstoffatom des Acetons eine Wasserstoffbrücke, eine
Bindung, die keine der beiden reinen Flüssigkeiten hat.
```
Proposed:
```tex
bildet sich zwischen dem
Wasserstoffatom des Chloroforms und dem Sauerstoffatom des Acetons eine Wasserstoffbrücke. Keine
der beiden reinen Flüssigkeiten hat eine solche Bindung.
```
Reason: ", eine Bindung, die" apposition; "die keine der beiden ... hat" can be read with "die" as subject (OS pronoun rule).

### ch07_02_practice.tex

**F67** · Where: ch07_02_practice.tex:32–33 · Severity: should-fix · Pattern: C
Now:
```tex
nach der US-Standardatmosphäre, einem Referenzmodell, dessen
übrige Stoffmengenanteile Tabelle~\ref{tab-ch01-ide-air} verwendet, und (b)
```
Proposed:
```tex
nach der US-Standardatmosphäre, einem Referenzmodell, aus dem auch die
übrigen Stoffmengenanteile in Tabelle~\ref{tab-ch01-ide-air} stammen, und (b)
```
Reason: "dessen übrige Stoffmengenanteile Tabelle ... verwendet": the reader takes the table for the object.

**F68** · Where: ch07_02_practice.tex:48–53 · Severity: should-fix · Pattern: A
Now:
```tex
Behandeln Sie jede kleine Menge Sauerstoff so, als
würde sie aus einer großen Menge Luft bei gleicher Temperatur und gleichem Druck in reinen Sauerstoff
überführt, berechnen Sie die Mindestarbeit pro Mol Sauerstoff, die jedes solche Gerät bei
\SI{\val{s72-T}}{\kelvin} braucht, mit einem Stoffmengenanteil des Sauerstoffs in Luft von
\val{s72-ex-yo2}, und vergleichen Sie sie mit der Mindestarbeit pro Mol Kohlenstoffdioxid, das aus
Luft abgeschieden wird, aus dem Kasten „Aus der Praxis“ in Abschnitt~\ref{sec-ch07-ideal}.}
```
Proposed:
```tex
Behandeln Sie jede kleine Menge Sauerstoff so, als
würde sie aus einer großen Menge Luft bei gleicher Temperatur und gleichem Druck in reinen Sauerstoff
überführt. Berechnen Sie mit einem Stoffmengenanteil des Sauerstoffs in Luft von \val{s72-ex-yo2} die
Mindestarbeit pro Mol Sauerstoff, die jedes solche Gerät bei \SI{\val{s72-T}}{\kelvin} braucht.
Vergleichen Sie sie mit der Mindestarbeit pro Mol aus Luft abgeschiedenem Kohlenstoffdioxid aus dem
Kasten „Aus der Praxis“ in Abschnitt~\ref{sec-ch07-ideal}.}
```
Reason: one 70-word sentence with three imperatives, a "mit" tail and an "aus dem Kasten" tail.

**F69** · Where: ch07_02_practice.tex:60–61 · Severity: suggestion · Pattern: A
Now:
```tex
dass der Partialdruck von B
proportional zu $x_\mathrm{B}$ ist, und das ist das Henry-Gesetz.
```
Proposed:
```tex
dass der Partialdruck von B
proportional zu $x_\mathrm{B}$ ist; das ist das Henry-Gesetz.
```
Reason: ", und das ist" seems to belong to what is to be shown.

**F70** · Where: ch07_02_practice.tex:64 · Severity: suggestion · Pattern: B
Now:
```tex
Mischungsenthalpie einer binären idealen Mischung, Gl.~\ref{eq-ch07-idl-gmix}, bei gleichen
```
Proposed:
```tex
Mischungsenthalpie einer binären idealen Mischung (Gl.~\ref{eq-ch07-idl-gmix}) bei gleichen
```
Reason: as F21.

**F71** · Where: ch07_02_practice.tex:75–79 · Severity: should-fix · Pattern: E
Now:
```tex
(a) Schätzen Sie mit Tabelle~\ref{tab-ch07-idl-henry} für den Wert bei \SI{\val{s72-T}}{\kelvin} die
Konzentration des Sauerstoffs in $\mathrm{mg\,L^{-1}}$ in Wasser ab, das bei einem Gesamtdruck von
\val{s72-atm}~atm (\SI{\val{s72-ex-patm}}{\bar}) mit Luft im Gleichgewicht steht, bei
\SI{\val{s72-p3-t10}}{\degreeCelsius} (\SI{\val{s72-p3-T10}}{\kelvin}) und bei
\SI{\val{s72-p3-t30}}{\degreeCelsius} (\SI{\val{s72-p3-T30}}{\kelvin}).
```
Proposed:
```tex
(a) Schätzen Sie bei
\SI{\val{s72-p3-t10}}{\degreeCelsius} (\SI{\val{s72-p3-T10}}{\kelvin}) und bei
\SI{\val{s72-p3-t30}}{\degreeCelsius} (\SI{\val{s72-p3-T30}}{\kelvin}) die Konzentration des Sauerstoffs in
$\mathrm{mg\,L^{-1}}$ in Wasser ab, das bei einem Gesamtdruck von \val{s72-atm}~atm
(\SI{\val{s72-ex-patm}}{\bar}) mit Luft im Gleichgewicht steht. Den Wert bei \SI{\val{s72-T}}{\kelvin}
entnehmen Sie Tabelle~\ref{tab-ch07-idl-henry}.
```
Reason: "mit Tabelle ... für den Wert bei … K" is opaque; the two temperatures trail after the relative clause.

**F72** · Where: ch07_02_practice.tex:82–83 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Vergleichen Sie Ihre Abschätzungen mit den gemessenen Löslichkeiten,
\SI{\val{s72-p3-meas10}}{\milli\gram\per\litre} und
```
Proposed:
```tex
(b) Vergleichen Sie Ihre Abschätzungen mit den gemessenen Löslichkeiten von
\SI{\val{s72-p3-meas10}}{\milli\gram\per\litre} und
```
Reason: comma apposition of values.

### ch07_02_solutions.tex

**F73** · Where: ch07_02_solutions.tex:17–18 · Severity: suggestion · Pattern: B
Now:
```tex
und die Summe,
\SI{\val{s72-e1-ds}}{\joule\per\kelvin}, ist die Mischungsentropie aus Teil (a).}
```
Proposed:
```tex
und die Summe von
\SI{\val{s72-e1-ds}}{\joule\per\kelvin} ist die Mischungsentropie aus Teil (a).}
```
Reason: comma apposition of a value between subject and verb.

**F74** · Where: ch07_02_solutions.tex:37–39 · Severity: suggestion · Pattern: B
Now:
```tex
(c) Nach
Gl.~\ref{eq-ch07-idl-mu}, mit $\ln\val{s72-e3-x}=\val{s72-e3-lnb}$ und
$RT=\SI{\val{s72-RT}}{\kilo\joule\per\mole}$, liegt das chemische Potential des Benzols um
```
Proposed:
```tex
(c) Mit $\ln\val{s72-e3-x}=\val{s72-e3-lnb}$ und
$RT=\SI{\val{s72-RT}}{\kilo\joule\per\mole}$ liegt das chemische Potential des Benzols nach
Gl.~\ref{eq-ch07-idl-mu} um
```
Reason: a comma-bracketed "mit" phrase between "Nach Gl." and the verb.

**F75** · Where: ch07_02_solutions.tex:73–75 · Severity: suggestion · Pattern: B
Now:
```tex
und die Konzentration beträgt
$\val{s72-e5-c-d}\ \mathrm{mmol\,L^{-1}}$, größer um das Verhältnis der Drücke,
\val{s72-e5-ratio}.
```
Proposed:
```tex
und die Konzentration beträgt
$\val{s72-e5-c-d}\ \mathrm{mmol\,L^{-1}}$; sie ist um das Verhältnis \val{s72-e5-ratio} der Drücke
größer.
```
Reason: adjective tail plus value apposition after the result.

### ch07_03.tex

**F76** · Where: ch07_03.tex:31–32 · Severity: suggestion · Pattern: B
Now:
```tex
Die Dampfdruckerniedrigung,
$p_\mathrm{A}^*-p_\mathrm{A}=x_\mathrm{B}p_\mathrm{A}^*$, ist demnach
```
Proposed:
```tex
Die Dampfdruckerniedrigung
$p_\mathrm{A}^*-p_\mathrm{A}=x_\mathrm{B}p_\mathrm{A}^*$ ist demnach
```
Reason: the formula at its noun needs no commas (§3c).

**F77** · Where: ch07_03.tex:40–42 · Severity: should-fix · Pattern: C
Now:
```tex
Jede Phase des reinen Lösungsmittels hat dort ihre eigene Linie,
die mit einer Steigung fällt, die gleich minus ihrer molaren Entropie ist, und ein Phasenübergang findet
dort statt, wo sich zwei Linien schneiden.
```
Proposed:
```tex
Jede Phase des reinen Lösungsmittels hat dort ihre eigene fallende Linie,
deren Steigung gleich minus der molaren Entropie der Phase ist. Ein Phasenübergang findet
dort statt, wo sich zwei Linien schneiden.
```
Reason: "die ..., die ..., und" stacks two relative clauses ("ihrer" then points to the line).

**F78** · Where: ch07_03.tex:52–56 · Severity: should-fix · Pattern: B
Now:
```tex
Die Steigungen der Linien
von Flüssigkeit und Feststoff unterscheiden sich um die Schmelzentropie,
\SI{\val{s73-dfusS}}{\joule\per\kelvin\per\mole}, sodass sich der Schnittpunkt um etwa
\SI{\val{s73-pic-dropf}}{\joule\per\mole}, geteilt durch
\SI{\val{s73-dfusS}}{\joule\per\kelvin\per\mole}, verschiebt, also um \SI{\val{s73-pic-dTf}}{\kelvin}.
```
Proposed:
```tex
Die Steigungen der Linien
von Flüssigkeit und Feststoff unterscheiden sich um die Schmelzentropie von
\SI{\val{s73-dfusS}}{\joule\per\kelvin\per\mole}. Der Schnittpunkt verschiebt sich daher um etwa
\SI{\val{s73-pic-dropf}}{\joule\per\mole}, geteilt durch
\SI{\val{s73-dfusS}}{\joule\per\kelvin\per\mole}, also um \SI{\val{s73-pic-dTf}}{\kelvin}.
```
Reason: value apposition, then a "sodass" clause whose verb comes only after a quotient of two values.

**F79** · Where: ch07_03.tex:59–60 · Severity: suggestion · Pattern: B
Now:
```tex
um die Verdampfungsentropie, \SI{\val{s73-dvapS}}{\joule\per\kelvin\per\mole},
und der Schnittpunkt
```
Proposed:
```tex
um die Verdampfungsentropie von \SI{\val{s73-dvapS}}{\joule\per\kelvin\per\mole},
und der Schnittpunkt
```
Reason: as F78, comma apposition of a value.

**F80** · Where: ch07_03.tex:68–69 · Severity: should-fix · Pattern: E
Now:
```tex
und zählt in der idealen Zählung also doppelt; diese Zahl nennt die
allgemeine Chemie den Van-’t-Hoff-Faktor\index{Van-’t-Hoff-Faktor}.
```
Proposed:
```tex
und zählt in der idealen Zählung also doppelt; in der
allgemeinen Chemie heißt diese Zahl Van-’t-Hoff-Faktor\index{Van-’t-Hoff-Faktor}.
```
Reason: "diese Zahl nennt die allgemeine Chemie": subject and object are both "die"-feminine; first reading is wrong.

**F81** · Where: ch07_03.tex:83–84 · Severity: suggestion · Pattern: B
Now:
```tex
Wir nehmen an, dass das Lösungsmittel dem Raoultschen Gesetz gehorcht,
$p_\mathrm{A}=x_\mathrm{A}p_\mathrm{A}^*(T)$ (Abschnitt~\ref{sec-ch07-ideal}), und dass sein Dampf
```
Proposed:
```tex
Wir nehmen an, dass das Lösungsmittel dem Raoultschen Gesetz
$p_\mathrm{A}=x_\mathrm{A}p_\mathrm{A}^*(T)$ (Abschnitt~\ref{sec-ch07-ideal}) gehorcht und dass sein Dampf
```
Reason: §3c: the formula names the law and stands after the verb.

**F82** · Where: ch07_03.tex:94–95 · Severity: suggestion · Pattern: D
Now:
```tex
Clausius-Clapeyron-Gleichung aus Abschnitt~\ref{sec-ch06-boundaries}, von $T_\mathrm{A}^*$ bis $T$
genommen, ergibt
```
Proposed:
```tex
Clausius-Clapeyron-Gleichung aus Abschnitt~\ref{sec-ch06-boundaries}, zwischen $T_\mathrm{A}^*$ und $T$
angewandt, ergibt
```
Reason: "genommen" renders "taken from ... to".

**F83** · Where: ch07_03.tex:158–160 · Severity: suggestion · Pattern: C
Now:
```tex
Die
Reihenentwicklung von $\ln(1-x)$, von der Art, die Abschnitt~\ref{sec-ch00-estimates} eingeführt hat,
geht
```
Proposed:
```tex
Die
Reihenentwicklung von $\ln(1-x)$ (eine Entwicklung der Art aus Abschnitt~\ref{sec-ch00-estimates})
geht
```
Reason: "die Abschnitt ... eingeführt hat" can be read with "die" as subject.

**F84** · Where: ch07_03.tex:186 · Severity: suggestion · Pattern: B
Now:
```tex
in $\mathrm{mol\,kg^{-1}}$, die Stoffmenge des gelösten Stoffs pro Kilogramm Lösungsmittel.
```
Proposed:
```tex
in $\mathrm{mol\,kg^{-1}}$; sie ist die Stoffmenge des gelösten Stoffs pro Kilogramm Lösungsmittel.
```
Reason: unit and definition trail after the display as appositions.

**F85** · Where: ch07_03.tex:216 · Severity: suggestion · Pattern: B
Now:
```tex
des Lösungsmittels, die Konstanten der Formeln aus der allgemeinen Chemie.
```
Proposed:
```tex
des Lösungsmittels; es sind die Konstanten der Formeln aus der allgemeinen Chemie.
```
Reason: trailing apposition after two defined terms.

**F86** · Where: ch07_03.tex:221–223 · Severity: suggestion · Pattern: E
Now:
```tex
Für Wasser, mit $T_\mathrm{A}^*=\SI{\val{s73-Tf-w}}{\kelvin}$,
$M_\mathrm{A}=\SI{\val{s73-MA-kg}}{\kilo\gram\per\mole}$ und
$\Delta_\mathrm{fus}H=\SI{\val{s73-dfusH}}{\kilo\joule\per\mole}$, ergibt Gl.~\ref{eq-ch07-col-k} die
```
Proposed:
```tex
Für Wasser ergibt Gl.~\ref{eq-ch07-col-k} mit $T_\mathrm{A}^*=\SI{\val{s73-Tf-w}}{\kelvin}$,
$M_\mathrm{A}=\SI{\val{s73-MA-kg}}{\kilo\gram\per\mole}$ und
$\Delta_\mathrm{fus}H=\SI{\val{s73-dfusH}}{\kilo\joule\per\mole}$ die
```
Reason: three values in a comma insertion before the verb.

**F87** · Where: ch07_03.tex:224–225 · Severity: suggestion · Pattern: B
Now:
```tex
Am Normalsiedepunkt,
\SI{\val{s73-Tb-w}}{\kelvin}, ergibt sie
```
Proposed:
```tex
Am Normalsiedepunkt von
\SI{\val{s73-Tb-w}}{\kelvin} ergibt sie
```
Reason: comma apposition of a value.

**F88** · Where: ch07_03.tex:253–254 · Severity: suggestion · Pattern: G
Now:
```tex
Gesucht ist der Gefrierpunkt dieses Meerwassers bei Atmosphärendruck und sein Vergleich mit
dem Messwert, \SI{-\val{s73-we-tmeas}}{\degreeCelsius}.
```
Proposed:
```tex
Zu berechnen ist der Gefrierpunkt dieses Meerwassers bei Atmosphärendruck; er ist mit
dem Messwert von \SI{-\val{s73-we-tmeas}}{\degreeCelsius} zu vergleichen.
```
Reason: "sein Vergleich" makes the freezing point compare itself; nominal style.

**F89** · Where: ch07_03.tex:256–258 · Severity: should-fix · Pattern: B
Now:
```tex
, also ist die
gesamte Molalität der Teilchen, $b_\mathrm{B}=\SI{\val{s73-we-b}}{\mole\per\kilo\gram}$, die
gesuchte Molalität, gleich aus welchen Ionen sie sich zusammensetzt.
```
Proposed:
```tex
; die gesuchte Molalität ist also die
gesamte Molalität $b_\mathrm{B}=\SI{\val{s73-we-b}}{\mole\per\kilo\gram}$ der Teilchen,
gleich aus welchen Ionen sie sich zusammensetzt.
```
Reason: formula and predicate as two comma appositions; the reader cannot tell subject from predicate.

**F90** · Where: ch07_03.tex:268–269 · Severity: suggestion · Pattern: B
Now:
```tex
Der gemessene
Gefrierpunkt, \SI{-\val{s73-we-tmeas}}{\degreeCelsius} (\SI{\val{s73-we-Tmeas}}{\kelvin}), liegt
```
Proposed:
```tex
Der gemessene
Gefrierpunkt von \SI{-\val{s73-we-tmeas}}{\degreeCelsius} (\SI{\val{s73-we-Tmeas}}{\kelvin}) liegt
```
Reason: comma apposition of a value between subject and verb.

**F91** · Where: ch07_03.tex:275–277 · Severity: suggestion · Pattern: E
Now:
```tex
Schätzen Sie den Siedepunkt desselben Meerwassers bei \val{s73-atm}~atm ab, mit
$K_\mathrm{b}=\SI{\val{s73-Kb-w}}{\kelvin\kilo\gram\per\mole}$ und dem Normalsiedepunkt von Wasser,
\SI{\val{s73-Tb-w}}{\kelvin}.
```
Proposed:
```tex
Schätzen Sie mit
$K_\mathrm{b}=\SI{\val{s73-Kb-w}}{\kelvin\kilo\gram\per\mole}$ und dem Normalsiedepunkt
\SI{\val{s73-Tb-w}}{\kelvin} von Wasser den Siedepunkt desselben Meerwassers bei \val{s73-atm}~atm ab.
```
Reason: the data trail after the verb particle; the value is an apposition.

**F92** · Where: ch07_03.tex:282–285 · Severity: should-fix · Pattern: C
Now:
```tex
Sie vergleicht Gl.~\ref{eq-ch07-col-fp}, einmal für ein Teilchen pro Formeleinheit und einmal
für zwei gezeichnet, mit den Gefrierpunktserniedrigungen zweier Zucker, die aus Anpassungen an
gemessene Gefrierpunkte stammen, und mit einer Abschätzung für Natriumchlorid, die auf Messungen an
seinen Lösungen bei \SI{\val{s73-hw-TC}}{\degreeCelsius} beruht, nicht am Gefrierpunkt.
```
Proposed:
```tex
Die Abbildung vergleicht Gl.~\ref{eq-ch07-col-fp}, einmal für ein Teilchen pro Formeleinheit und einmal
für zwei gezeichnet, mit den Gefrierpunktserniedrigungen zweier Zucker aus Anpassungen an
gemessene Gefrierpunkte und mit einer Abschätzung für Natriumchlorid. Diese Abschätzung beruht auf Messungen an
Natriumchloridlösungen bei \SI{\val{s73-hw-TC}}{\degreeCelsius}, nicht am Gefrierpunkt.
```
Reason: 60 words, two relative clauses and a "nicht"-tail; "Sie" can point to several feminine nouns.

**F93** · Where: ch07_03.tex:297–299 · Severity: suggestion · Pattern: C
Now:
```tex
berechnet
  aus Messungen an seinen Lösungen bei \SI{\val{s73-hw-TC}}{\degreeCelsius}, die als am Gefrierpunkt
  unverändert angenommen sind.
```
Proposed:
```tex
berechnet
  aus Messungen an seinen Lösungen bei \SI{\val{s73-hw-TC}}{\degreeCelsius}; diese Messwerte sind als am Gefrierpunkt
  unverändert angenommen.
```
Reason: "die" can point to "Messungen" or "Lösungen" (OS pronoun rule).

**F94** · Where: ch07_03.tex:309–311 · Severity: suggestion · Pattern: B
Now:
```tex
unter
dem Gefrierpunkt reinen Wassers, nur
\val{s73-mc-diff}\,\% mehr, obwohl
```
Proposed:
```tex
unter
dem Gefrierpunkt reinen Wassers. Das ist nur
\val{s73-mc-diff}\,\% mehr, obwohl
```
Reason: verbless elliptical tail with its own "obwohl" clause.

**F95** · Where: ch07_03.tex:311–313 · Severity: suggestion · Pattern: E
Now:
```tex
Die
beiden Lösungen enthalten gleich viele Moleküle des gelösten Stoffs, mit \val{s73-mc-gglu}~g Glucose
bzw. \val{s73-mc-gsuc}~g Saccharose pro Kilogramm Wasser.
```
Proposed:
```tex
Die
beiden Lösungen enthalten mit \val{s73-mc-gglu}~g Glucose bzw. \val{s73-mc-gsuc}~g Saccharose pro Kilogramm
Wasser gleich viele Moleküle des gelösten Stoffs.
```
Reason: the masses trail after the main statement; known before new.

**F96** · Where: ch07_03.tex:335–336 · Severity: suggestion · Pattern: B
Now:
```tex
setzen wir das chemische Potential des Lösungsmittels auf beiden Seiten gleich,
das des reinen Lösungsmittels bei $p$ und das der Lösung bei $p+\Pi$,
```
Proposed:
```tex
setzen wir das chemische Potential des Lösungsmittels auf beiden Seiten gleich:
das des reinen Lösungsmittels bei $p$ und das der Lösung bei $p+\Pi$,
```
Reason: the trailing apposition after the verb needs a colon.

**F97** · Where: ch07_03.tex:340–342 · Severity: suggestion · Pattern: B
Now:
```tex
Das chemische Potential der reinen Flüssigkeit ist ihre molare freie Enthalpie, die linear mit dem
Druck steigt (Gl.~\ref{eq-ch05-gtp-cond}),
$\mu_\mathrm{A}^*(p+\Pi)=\mu_\mathrm{A}^*(p)+V_{\mathrm{m,A}}^*\Pi$, wobei
```
Proposed:
```tex
Das chemische Potential der reinen Flüssigkeit ist ihre molare freie Enthalpie, die linear mit dem
Druck steigt:
$\mu_\mathrm{A}^*(p+\Pi)=\mu_\mathrm{A}^*(p)+V_{\mathrm{m,A}}^*\Pi$ (Gl.~\ref{eq-ch05-gtp-cond}), wobei
```
Reason: §3a: equation number and formula side by side, the formula as a trailing apposition.

**F98** · Where: ch07_03.tex:366–367 · Severity: suggestion · Pattern: A
Now:
```tex
Der Raum zwischen den
gelösten Teilchen ist mit Lösungsmittel gefüllt, nicht leer, und die beiden Gesetze stimmen überein,
```
Proposed:
```tex
Der Raum zwischen den
gelösten Teilchen ist mit Lösungsmittel gefüllt, nicht leer. Die beiden Gesetze stimmen überein,
```
Reason: two separate statements joined by ", und".

**F99** · Where: ch07_03.tex:377–380 · Severity: should-fix · Pattern: B
Now:
```tex
Seine gemessene
Osmolalität, die Stoffmenge gelöster Teilchen pro Kilogramm Wasser, gezählt nach ihrer tatsächlichen
Wirkung, liegt zwischen \val{s73-bl-lo} und \SI{\val{s73-bl-hi}}{\milli\mole\per\kilo\gram}, und wir
nehmen
```
Proposed:
```tex
Seine gemessene
Osmolalität liegt zwischen \val{s73-bl-lo} und \SI{\val{s73-bl-hi}}{\milli\mole\per\kilo\gram}; das ist die Stoffmenge gelöster Teilchen pro Kilogramm Wasser, gezählt nach ihrer tatsächlichen
Wirkung. Wir
nehmen
```
Reason: a 15-word apposition with participle separates subject and verb, then ", und wir".

**F100** · Where: ch07_03.tex:381–382 · Severity: suggestion · Pattern: B
Now:
```tex
und mit der Dichte von Wasser
bei Körpertemperatur, $\rho=\SI{\val{s73-rho-body}}{\kilo\gram\per\litre}$, beträgt
```
Proposed:
```tex
und mit der Dichte $\rho=\SI{\val{s73-rho-body}}{\kilo\gram\per\litre}$ von Wasser
bei Körpertemperatur beträgt
```
Reason: §3c: the value names "der Dichte".

**F101** · Where: ch07_03.tex:389–390 · Severity: suggestion · Pattern: B
Now:
```tex
Bei Körpertemperatur,
\SI{\val{s73-bl-TC}}{\degreeCelsius} (\SI{\val{s73-bl-T}}{\kelvin}), ist
```
Proposed:
```tex
Bei der Körpertemperatur von
\SI{\val{s73-bl-TC}}{\degreeCelsius} (\SI{\val{s73-bl-T}}{\kelvin}) ist
```
Reason: comma apposition of a value.

**F102** · Where: ch07_03.tex:400–401 · Severity: suggestion · Pattern: C
Now:
```tex
Ein rotes Blutkörperchen in reinem Wasser nimmt Wasser durch seine Membran auf, die Wasser weit
schneller durchlässt als die gelösten Ionen und Proteine, und schwillt an, bis die Membran reißt.
```
Proposed:
```tex
Ein rotes Blutkörperchen in reinem Wasser nimmt Wasser durch seine Membran auf und schwillt an, bis die
Membran reißt; die Membran lässt Wasser weit schneller durch als die gelösten Ionen und Proteine.
```
Reason: a relative clause splits "nimmt ... auf" from "und schwillt an".

**F103** · Where: ch07_03.tex:402–403 · Severity: suggestion · Pattern: C
Now:
```tex
das ist sie, wenn die gelösten Stoffe,
die die Zellmembran nicht durchqueren können,
```
Proposed:
```tex
das ist sie, wenn die gelösten Stoffe,
welche die Zellmembran nicht durchqueren können,
```
Reason: "die die" inside a "wenn" clause (OS, P3).

**F104** · Where: ch07_03.tex:404–406 · Severity: suggestion · Pattern: B
Now:
```tex
enthält
\SI{\val{s73-e5-rho}}{\gram\per\litre} Natriumchlorid, als Ionen gezählt
\SI{\val{s73-e5-osm}}{\milli\mole\per\litre}, nahe an der Osmolalität des Plasmas
```
Proposed:
```tex
enthält
\SI{\val{s73-e5-rho}}{\gram\per\litre} Natriumchlorid; als Ionen gezählt sind das
\SI{\val{s73-e5-osm}}{\milli\mole\per\litre}, nahe an der Osmolalität des Plasmas
```
Reason: two values joined only by a participle phrase.

**F105** · Where: ch07_03.tex:431–434 · Severity: should-fix · Pattern: B
Now:
```tex
und gefriert
\SI{\val{s73-e6-dTf}}{\milli\kelvin} unter reinem Wasser, ein schwer messbarer Unterschied. Ihr
osmotischer Druck bei \SI{\val{s73-sw-T}}{\kelvin}, \SI{\val{s73-e6-Pi}}{\kilo\pascal}, ist groß
genug,
```
Proposed:
```tex
und gefriert
\SI{\val{s73-e6-dTf}}{\milli\kelvin} unter reinem Wasser; dieser Unterschied ist schwer messbar. Ihr
osmotischer Druck bei \SI{\val{s73-sw-T}}{\kelvin} beträgt \SI{\val{s73-e6-Pi}}{\kilo\pascal} und ist groß
genug,
```
Reason: §3a: "bei … K, … kPa," puts two values side by side; plus a trailing apposition.

**F106** · Where: ch07_03.tex:441–442 · Severity: suggestion · Pattern: A
Now:
```tex
Die Umkehrosmose trennt Süßwasser aus Meerwasser ab, ohne es zum Sieden zu bringen, und der
osmotische Druck des Meerwassers
```
Proposed:
```tex
Die Umkehrosmose trennt Süßwasser aus Meerwasser ab, ohne es zum Sieden zu bringen. Der
osmotische Druck des Meerwassers
```
Reason: ", und" joins a new point; the following "und mit ihm" then attaches to the relative clause.

**F107** · Where: ch07_03.tex:475–477 · Severity: should-fix · Pattern: D
Now:
```tex
Auf der
anderen Seite fließt eine Dialyseflüssigkeit, die die wichtigsten kleinen Ionen des Bluts in nahezu
ihren Konzentrationen im Blut enthält, aber keinen Harnstoff,
```
Proposed:
```tex
Auf der
anderen Seite fließt eine Dialyseflüssigkeit, welche die wichtigsten kleinen Ionen des Bluts in nahezu
denselben Konzentrationen wie das Blut enthält, aber keinen Harnstoff,
```
Reason: "in nahezu ihren Konzentrationen im Blut" renders "at nearly their concentrations"; "die die".

**F108** · Where: ch07_03.tex:478–479 · Severity: should-fix · Pattern: C
Now:
```tex
Harnstoff, dessen chemisches Potential im Blut höher ist als in der Flüssigkeit, der
er fehlt, diffundiert hinüber und wird abtransportiert.
```
Proposed:
```tex
Im Blut ist das chemische Potential des Harnstoffs höher als in der Flüssigkeit, der
er fehlt; er diffundiert hinüber und wird abtransportiert.
```
Reason: nested "dessen ..., der er fehlt," before the verb.

### ch07_03_practice.tex

**F109** · Where: ch07_03_practice.tex:9–12 · Severity: suggestion · Pattern: E
Now:
```tex
Benzol gefriert bei \SI{\val{s73-e1-Tf}}{\kelvin}, wo seine
Schmelzenthalpie \SI{\val{s73-e1-Hf}}{\kilo\joule\per\mole} beträgt, und siedet unter
\val{s73-atm}~atm bei \SI{\val{s73-e1-Tb}}{\kelvin}, mit einer Verdampfungsenthalpie von
\SI{\val{s73-e1-Hv}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
Benzol gefriert bei \SI{\val{s73-e1-Tf}}{\kelvin} mit einer
Schmelzenthalpie von \SI{\val{s73-e1-Hf}}{\kilo\joule\per\mole} und siedet unter
\val{s73-atm}~atm bei \SI{\val{s73-e1-Tb}}{\kelvin} mit einer Verdampfungsenthalpie von
\SI{\val{s73-e1-Hv}}{\kilo\joule\per\mole}.
```
Reason: "wo" for a temperature and a comma "mit" tail; parallel phrasing reads better.

**F110** · Where: ch07_03_practice.tex:14–16 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Vergleichen Sie sie mit denen von Wasser,
\SI{\val{s73-Kf-w}}{\kelvin\kilo\gram\per\mole} und \SI{\val{s73-Kb-w}}{\kelvin\kilo\gram\per\mole},
und geben
```
Proposed:
```tex
(b) Vergleichen Sie sie mit denen von Wasser
(\SI{\val{s73-Kf-w}}{\kelvin\kilo\gram\per\mole} und \SI{\val{s73-Kb-w}}{\kelvin\kilo\gram\per\mole}),
und geben
```
Reason: comma apposition of two values.

**F111** · Where: ch07_03_practice.tex:39–40 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Bestimmen Sie ihren osmotischen Druck bei
Körpertemperatur, \SI{\val{s73-bl-T}}{\kelvin}, wobei
```
Proposed:
```tex
(a) Bestimmen Sie ihren osmotischen Druck bei der
Körpertemperatur von \SI{\val{s73-bl-T}}{\kelvin}, wobei
```
Reason: comma apposition of a value.

**F112** · Where: ch07_03_practice.tex:41–42 · Severity: suggestion · Pattern: B
Now:
```tex
osmotischen Druck des Blutplasmas,
\SI{\val{s73-bl-Pi}}{\bar}, der auf
```
Proposed:
```tex
osmotischen Druck des Blutplasmas von
\SI{\val{s73-bl-Pi}}{\bar}, der auf
```
Reason: value apposition between the noun and its relative clause.

**F113** · Where: ch07_03_practice.tex:71–72 · Severity: should-fix · Pattern: B
Now:
```tex
mit der Mindestarbeit bei einer Ausbeute von
null, \SI{\val{s73-ro-Emin}}{\kilo\watt\hour\per\cubic\metre}.}
```
Proposed:
```tex
mit der Mindestarbeit von \SI{\val{s73-ro-Emin}}{\kilo\watt\hour\per\cubic\metre} bei einer Ausbeute von
null.}
```
Reason: §3a: "von null, … kWh" reads as a list of two numbers.

**F114** · Where: ch07_03_practice.tex:74–77 · Severity: suggestion · Pattern: B
Now:
```tex
Gehen Sie von der Gleichheit der chemischen Potentiale des
reinen Feststoffs und des Lösungsmittels in der Lösung aus,
$\mu_\mathrm{A}^*(\mathrm{s})=\mu_\mathrm{A}^*(\mathrm{l})+RT\ln x_\mathrm{A}$, teilen Sie durch $T$
und leiten
```
Proposed:
```tex
Gehen Sie von der Gleichheit der chemischen Potentiale des
reinen Feststoffs und des Lösungsmittels in der Lösung aus:
$\mu_\mathrm{A}^*(\mathrm{s})=\mu_\mathrm{A}^*(\mathrm{l})+RT\ln x_\mathrm{A}$. Teilen Sie durch $T$,
und leiten
```
Reason: the formula trails after the verb particle inside a chain of imperatives.

### ch07_03_solutions.tex

**F115** · Where: ch07_03_solutions.tex:76–77 · Severity: suggestion · Pattern: B
Now:
```tex
etwa \val{s73-e5-short}\,\% unter der idealen Zählung, ein
Fehlbetrag ähnlicher Größe, und so haben
```
Proposed:
```tex
etwa \val{s73-e5-short}\,\% unter der idealen Zählung. Dieser
Fehlbetrag hat eine ähnliche Größe, und so haben
```
Reason: ", ein Fehlbetrag ..., und so" is a trailing apposition in a chain.

**F116** · Where: ch07_03_solutions.tex:84–85 · Severity: suggestion · Pattern: B
Now:
```tex
in Übereinstimmung mit dem Wert aus der
Aminosäuresequenz, \SI{\val{s73-e6-Mreg}}{\gram\per\mole}.
```
Proposed:
```tex
in Übereinstimmung mit dem Wert von \SI{\val{s73-e6-Mreg}}{\gram\per\mole} aus der
Aminosäuresequenz.
```
Reason: value apposition at the end.

**F117** · Where: ch07_03_solutions.tex:127–129 · Severity: should-fix · Pattern: B
Now:
```tex
Das ist \val{s73-p2-fac}-mal so viel wie die
Mindestarbeit bei einer Ausbeute von null, \SI{\val{s73-ro-Emin}}{\kilo\watt\hour\per\cubic\metre},
und immer noch
```
Proposed:
```tex
Das ist \val{s73-p2-fac}-mal so viel wie die
Mindestarbeit von \SI{\val{s73-ro-Emin}}{\kilo\watt\hour\per\cubic\metre} bei einer Ausbeute von null
und immer noch
```
Reason: as F113.

### ch07_04.tex

**F118** · Where: ch07_04.tex:20–21 · Severity: suggestion · Pattern: B
Now:
```tex
in der jede Komponente dem
Raoultschen Gesetz gehorcht, Gl.~\ref{eq-ch07-idl-raoult},
```
Proposed:
```tex
in der jede Komponente dem
Raoultschen Gesetz (Gl.~\ref{eq-ch07-idl-raoult}) gehorcht,
```
Reason: equation number after the verb as an apposition.

**F119** · Where: ch07_04.tex:101–103 · Severity: suggestion · Pattern: B
Now:
```tex
Die
Stoffmenge von A im gesamten System, $nz_\mathrm{A}$, ist gleich der Stoffmenge in der Flüssigkeit
plus der im Dampf, $n(\mathrm{l})x_\mathrm{A}+n(\mathrm{g})y_\mathrm{A}$, mit
```
Proposed:
```tex
Die
Stoffmenge $nz_\mathrm{A}$ von A im gesamten System ist gleich der Stoffmenge in der Flüssigkeit
plus der im Dampf, also $n(\mathrm{l})x_\mathrm{A}+n(\mathrm{g})y_\mathrm{A}$, mit
```
Reason: §3c: the first formula names "die Stoffmenge" and sits between subject and verb.

**F120** · Where: ch07_04.tex:134–136 · Severity: suggestion · Pattern: B
Now:
```tex
Beide Kurven verbinden die
Siedepunkte von reinem Benzol, \SI{\val{s74-TbA}}{\kelvin}, und von reinem Toluol,
\SI{\val{s74-TbB}}{\kelvin}.
```
Proposed:
```tex
Beide Kurven verbinden die
Siedepunkte von reinem Benzol (\SI{\val{s74-TbA}}{\kelvin}) und von reinem Toluol
(\SI{\val{s74-TbB}}{\kelvin}).
```
Reason: comma appositions of values.

**F121** · Where: ch07_04.tex:138–139 · Severity: suggestion · Pattern: B
Now:
```tex
Flüssigkeit liegt nun unterhalb der Flüssigkeitskurve und Dampf oberhalb der Dampfkurve, mit dem
Zweiphasengebiet dazwischen, das seiner Form wegen „Linse“ heißt.
```
Proposed:
```tex
Flüssigkeit liegt nun unterhalb der Flüssigkeitskurve und Dampf oberhalb der Dampfkurve;
dazwischen liegt das Zweiphasengebiet, das seiner Form wegen „Linse“ heißt.
```
Reason: "mit dem Zweiphasengebiet dazwischen" renders "with the two-phase region between".

**F122** · Where: ch07_04.tex:151–153 · Severity: suggestion · Pattern: B
Now:
```tex
Es wird auf
\SI{\val{s74-ex-T}}{\kelvin} erwärmt, eine Temperatur zwischen dem Beginn und dem Ende des Siedens
der Mischung.
```
Proposed:
```tex
Es wird auf
\SI{\val{s74-ex-T}}{\kelvin} erwärmt; diese Temperatur liegt zwischen dem Beginn und dem Ende des Siedens
der Mischung.
```
Reason: trailing apposition after the verb.

**F123** · Where: ch07_04.tex:191–193 · Severity: suggestion · Pattern: A
Now:
```tex
Kondensieren wir die erste Dampfblase aus „Jetzt Sie“ in Beispiel~\ref{ex-ch07-bin-heating}, mit
$y_\mathrm{A}=\val{s74-yt-y}$, und bringen sie erneut zum Sieden, so wird sie weiter angereichert,
und durch Wiederholen dieses Schritts steigen wir
```
Proposed:
```tex
Kondensieren wir die erste Dampfblase ($y_\mathrm{A}=\val{s74-yt-y}$) aus „Jetzt Sie“ in
Beispiel~\ref{ex-ch07-bin-heating} und bringen sie erneut zum Sieden, so wird sie weiter angereichert.
Durch Wiederholen dieses Schritts steigen wir
```
Reason: "mit"-insertion and a second ", und" clause in one 45-word sentence.

**F124** · Where: ch07_04.tex:193–196 · Severity: should-fix · Pattern: C
Now:
```tex
Jede Stufe
der Treppe in Abbildung~\ref{fig-ch07-bin-bt}(b) führt waagerecht hinüber zur Dampfkurve, die den
Dampf angibt, den die siedende Flüssigkeit aufsteigen lässt, und dann senkrecht hinunter zur
Flüssigkeitskurve, wo dieser Dampf, einmal kondensiert, wieder siedet.
```
Proposed:
```tex
Jede Stufe
der Treppe in Abbildung~\ref{fig-ch07-bin-bt}(b) führt zuerst waagerecht hinüber zur Dampfkurve, die den
Dampf angibt, den die siedende Flüssigkeit aufsteigen lässt. Dann geht es senkrecht hinunter zur
Flüssigkeitskurve, wo dieser Dampf, einmal kondensiert, wieder siedet.
```
Reason: after "die ..., den ..." the phrase "und dann senkrecht hinunter" no longer finds "führt".

**F125** · Where: ch07_04.tex:198 · Severity: suggestion · Pattern: A
Now:
```tex
\val{s74-dist-y2} ergibt, und \val{s74-dist-n-word} Stufen heben den
```
Proposed:
```tex
\val{s74-dist-y2} ergibt; \val{s74-dist-n-word} Stufen heben den
```
Reason: ", und" after a relative clause; the count of steps is a new statement.

**F126** · Where: ch07_04.tex:201–203 · Severity: suggestion · Pattern: E
Now:
```tex
führt diese Schritte
kontinuierlich aus, in einem einzigen Apparat und ohne dass die Flüssigkeit jeder Stufe von Hand
aufgefangen werden muss.
```
Proposed:
```tex
führt diese Schritte
kontinuierlich in einem einzigen Apparat aus, ohne dass die Flüssigkeit jeder Stufe von Hand
aufgefangen werden muss.
```
Reason: "in einem einzigen Apparat" trails after the verb particle.

**F127** · Where: ch07_04.tex:204–205 · Severity: suggestion · Pattern: A
Now:
```tex
die vom Kondensator am Kopf herabläuft, und auf jeder Höhe
tauschen beide
```
Proposed:
```tex
die vom Kondensator am Kopf herabläuft. Auf jeder Höhe
tauschen beide
```
Reason: ", und" after a relative clause starts a new statement.

**F128** · Where: ch07_04.tex:224–226 · Severity: suggestion · Pattern: B
Now:
```tex
nahe einem Stoffmengenanteil des Ethanols von \val{s74-az-x}, bei
\SI{\val{s74-az-T}}{\kelvin} (\SI{\val{s74-az-TC}}{\degreeCelsius}), nur etwa
\SI{\val{s74-az-below}}{\kelvin} unter dem Siedepunkt von reinem Ethanol.
```
Proposed:
```tex
nahe einem Stoffmengenanteil des Ethanols von \val{s74-az-x}, und zwar bei
\SI{\val{s74-az-T}}{\kelvin} (\SI{\val{s74-az-TC}}{\degreeCelsius}); das ist nur etwa
\SI{\val{s74-az-below}}{\kelvin} unter dem Siedepunkt von reinem Ethanol.
```
Reason: §3a: a mole fraction, a temperature and a difference in a row, joined only by commas.

**F129** · Where: ch07_04.tex:279–282 · Severity: should-fix · Pattern: A
Now:
```tex
Die Anlagen leiten den azeotropen Dampf stattdessen über
Molekularsiebe, Zeolithkristalle, deren Poren Wassermoleküle durchlassen, die größeren
Ethanolmoleküle aber nicht, oder sie setzen eine dritte Flüssigkeit zu, die mit Wasser ein neues
Azeotrop bildet und das Wasser abführt.
```
Proposed:
```tex
Die Anlagen leiten den azeotropen Dampf stattdessen über
Molekularsiebe. Das sind Zeolithkristalle, deren Poren Wassermoleküle durchlassen, die größeren
Ethanolmoleküle aber nicht. Alternativ setzen die Anlagen eine dritte Flüssigkeit zu, die mit Wasser ein neues
Azeotrop bildet und das Wasser abführt.
```
Reason: apposition, relative clause, then ", oder sie setzen" whose "sie" could be the crystals or pores.

**F130** · Where: ch07_04.tex:289 · Severity: suggestion · Pattern: B
Now:
```tex
in zwei Schichten, eine heptanreiche Schicht mit
```
Proposed:
```tex
in zwei Schichten: eine heptanreiche Schicht mit
```
Reason: the list after the verb needs a colon.

**F131** · Where: ch07_04.tex:302–304 · Severity: suggestion · Pattern: C
Now:
```tex
es ist dieselbe kritische Opaleszenz, die ein
Fluid nahe seinem kritischen Punkt zwischen Flüssigkeit und Dampf zeigt
(Abschnitt~\ref{sec-ch01-vdw}).
```
Proposed:
```tex
ein Fluid zeigt nahe
seinem kritischen Punkt zwischen Flüssigkeit und Dampf dieselbe kritische Opaleszenz
(Abschnitt~\ref{sec-ch01-vdw}).
```
Reason: "die ein Fluid ... zeigt": both noun phrases can be subject (OS pronoun rule).

**F132** · Where: ch07_04.tex:337–339 · Severity: suggestion · Pattern: A
Now:
```tex
Bei tiefer Temperatur wölbt der
Enthalpieterm die Kurve über einen Bereich von Zusammensetzungen nach oben, die Gerade liegt dort
unterhalb der Kurve, und zwei Schichten
```
Proposed:
```tex
Bei tiefer Temperatur wölbt der
Enthalpieterm die Kurve über einen Bereich von Zusammensetzungen nach oben. Die Gerade liegt dort
unterhalb der Kurve, und zwei Schichten
```
Reason: three main clauses joined by commas, then a long "auch dort" tail.

**F133** · Where: ch07_04.tex:340–342 · Severity: suggestion · Pattern: C
Now:
```tex
Von allen solchen Geraden berührt die tiefste die Kurve in
zwei Punkten, als gemeinsame Tangente, und ihre beiden Berührpunkte geben die Zusammensetzungen der
Schichten an.
```
Proposed:
```tex
Von allen solchen Geraden ist die tiefste eine gemeinsame Tangente:
Sie berührt die Kurve in zwei Punkten, und diese beiden Berührpunkte geben die Zusammensetzungen der
Schichten an.
```
Reason: "berührt die tiefste die Kurve" leaves subject and object open; "als gemeinsame Tangente" trails.

**F134** · Where: ch07_04.tex:359–361 · Severity: suggestion · Pattern: C
Now:
```tex
Für
eine ideale Lösung, mit einer von der Temperatur unabhängigen Schmelzenthalpie
$\Delta_\mathrm{fus}H$, gehorcht sie Gl.~\ref{eq-ch07-col-lnfp},
```
Proposed:
```tex
Für
eine ideale Lösung mit einer von der Temperatur unabhängigen Schmelzenthalpie
$\Delta_\mathrm{fus}H$ gehorcht jede Liquiduslinie Gl.~\ref{eq-ch07-col-lnfp},
```
Reason: "sie" first points to "Lösung", not to the liquidus line of the previous sentence.

**F135** · Where: ch07_04.tex:410 · Severity: suggestion · Pattern: A
Now:
```tex
die von Konoden durchzogen sind, und das eutektische Diagramm hat zudem
```
Proposed:
```tex
die von Konoden durchzogen sind. Das eutektische Diagramm hat zudem
```
Reason: two ", und" joins in one sentence.

**F136** · Where: ch07_04.tex:437 · Severity: suggestion · Pattern: C
Now:
```tex
minus die Zahl der unabhängigen Gleichungen, die sie verknüpfen, so wie
```
Proposed:
```tex
minus die Zahl der unabhängigen Gleichungen zwischen ihnen, so wie
```
Reason: "die sie verknüpfen": both pronouns are plural, subject and object are open.

### ch07_04_practice.tex

**F137** · Where: ch07_04_practice.tex:6 · Severity: suggestion · Pattern: B
Now:
```tex
und schlägt eine höhere Kolonne mit mehr theoretischen Böden vor, betrieben bei Atmosphärendruck.
```
Proposed:
```tex
und schlägt eine höhere, bei Atmosphärendruck betriebene Kolonne mit mehr theoretischen Böden vor.
```
Reason: trailing participle after the verb particle.

**F138** · Where: ch07_04_practice.tex:52–53 · Severity: suggestion · Pattern: E
Now:
```tex
und nehmen Sie das Verhältnis der Dampfdrücke der reinen Flüssigkeiten als konstant an, mit seinem
Wert von \val{s74-ratio1} bei \SI{\val{s74-T1}}{\kelvin}.
```
Proposed:
```tex
und nehmen Sie für das Verhältnis der Dampfdrücke der reinen Flüssigkeiten durchweg seinen
Wert \val{s74-ratio1} bei \SI{\val{s74-T1}}{\kelvin} an.
```
Reason: "mit seinem Wert" tail after the verb particle.

**F139** · Where: ch07_04_practice.tex:65–66 · Severity: suggestion · Pattern: B
Now:
```tex
mit dem gemessenen eutektischen Punkt,
$x_\mathrm{C_6H_6}=\val{s74-eu-x}$ und \SI{\val{s74-eu-T}}{\kelvin}, und geben
```
Proposed:
```tex
mit dem gemessenen eutektischen Punkt
($x_\mathrm{C_6H_6}=\val{s74-eu-x}$ und \SI{\val{s74-eu-T}}{\kelvin}), und geben
```
Reason: comma apposition of values followed by ", und".

### ch07_04_solutions.tex

**F140** · Where: ch07_04_solutions.tex:65–66 · Severity: should-fix · Pattern: B
Now:
```tex
(a) Sole bleibt nur oberhalb der eutektischen Temperatur flüssig,
\SI{\val{s74-salt-T}}{\kelvin}, also \SI{\val{s74-salt-TC}}{\degreeCelsius}; darunter
```
Proposed:
```tex
(a) Sole bleibt nur oberhalb der eutektischen Temperatur von
\SI{\val{s74-salt-T}}{\kelvin} (\SI{\val{s74-salt-TC}}{\degreeCelsius}) flüssig; darunter
```
Reason: OS P4 case: the value belongs to "Temperatur", not after "flüssig".

**F141** · Where: ch07_04_solutions.tex:87–88 · Severity: should-fix · Pattern: D
Now:
```tex
ergibt ebenfalls \val{s74-p1-n-word} Böden, über
$x_\mathrm{A}=\val{s74-p1-y0}$;
```
Proposed:
```tex
ergibt ebenfalls \val{s74-p1-n-word} Böden; dabei durchläuft die Flüssigkeit die Werte
$x_\mathrm{A}=\val{s74-p1-y0}$;
```
Reason: "über x_A = …; …" renders "through" but reads as "above".

**F142** · Where: ch07_04_solutions.tex:102–103 · Severity: suggestion · Pattern: D
Now:
```tex
(b) Intervallhalbierung auf der Differenz der beiden
Temperaturen
```
Proposed:
```tex
(b) Eine Nullstellensuche durch Intervallhalbierung für die Differenz der beiden
Temperaturen
```
Reason: "Intervallhalbierung auf der Differenz" renders "bisection on"; term base G: "Nullstellensuche durch Intervallhalbierung".

### ch07_05.tex

**F143** · Where: ch07_05.tex:12–13 · Severity: suggestion · Pattern: A
Now:
```tex
beschreiben eine solche Lösung nur grob, und Lösungen von Ionen, vom Meerwasser bis zum
Blutplasma, weichen schon bei kleinen Konzentrationen von ihnen ab.
```
Proposed:
```tex
beschreiben eine solche Lösung nur grob. Lösungen von Ionen, vom Meerwasser bis zum
Blutplasma, weichen schon bei kleinen Konzentrationen von diesen Formen ab.
```
Reason: ", und" chain; "von ihnen" is far from "Formen".

**F144** · Where: ch07_05.tex:21–22 · Severity: suggestion · Pattern: B
Now:
```tex
Für eine reale Lösung kehren wir zu der Messung zurück, die hinter dem Raoultschen Gesetz steht, dem
Dampfdruck.
```
Proposed:
```tex
Für eine reale Lösung kehren wir zur Messung des Dampfdrucks zurück, die hinter dem Raoultschen
Gesetz steht.
```
Reason: trailing apposition after the relative clause.

**F145** · Where: ch07_05.tex:28–29 · Severity: suggestion · Pattern: B
Now:
```tex
die \term{Aktivität}
des Lösungsmittels, $a_\mathrm{A}=p_\mathrm{A}/p_\mathrm{A}^*$, und mit ihr gilt
```
Proposed:
```tex
die \term{Aktivität}
$a_\mathrm{A}=p_\mathrm{A}/p_\mathrm{A}^*$ des Lösungsmittels, und mit ihr gilt
```
Reason: §3c: the formula names "die Aktivität".

**F146** · Where: ch07_05.tex:51–52 · Severity: suggestion · Pattern: B
Now:
```tex
Für
$\gamma_\mathrm{A}<1$ wird es zurückgehalten, eine negative Abweichung.
```
Proposed:
```tex
Für
$\gamma_\mathrm{A}<1$ wird es zurückgehalten; das ist eine negative Abweichung.
```
Reason: trailing apposition without a reference noun.

**F147** · Where: ch07_05.tex:62–64 · Severity: should-fix · Pattern: C
Now:
```tex
das sind die Faktoren, um die die Partialdrücke die
Raoult-Geraden übersteigen, die Abbildung~\ref{fig-ch07-idl-deviation} bei dieser Zusammensetzung
zeigt.
```
Proposed:
```tex
das sind die Faktoren, um die die Partialdrücke bei dieser Zusammensetzung über den
Raoult-Geraden in Abbildung~\ref{fig-ch07-idl-deviation} liegen.
```
Reason: "um die die" plus a second relative clause "die Abbildung ... zeigt" with open subject and object.

**F148** · Where: ch07_05.tex:69–71 · Severity: should-fix · Pattern: B
Now:
```tex
Ethanol in der verdünntesten gemessenen Mischung,
$x_\mathrm{Ethanol}=\val{s75-ew-x0}$, weist für $\gamma_\mathrm{C_2H_5OH}$ einen Wert von etwa
\val{s75-ew-gE0} auf, die Henry-Steigung aus Abbildung~\ref{fig-ch07-idl-deviation}.
```
Proposed:
```tex
In der verdünntesten gemessenen Mischung
($x_\mathrm{Ethanol}=\val{s75-ew-x0}$) erreicht $\gamma_\mathrm{C_2H_5OH}$ einen Wert von etwa
\val{s75-ew-gE0}; das ist die Henry-Steigung aus Abbildung~\ref{fig-ch07-idl-deviation}.
```
Reason: formula apposition before the verb and a trailing apposition after it; "weist ... auf" is stiff.

**F149** · Where: ch07_05.tex:107–109 · Severity: should-fix · Pattern: B
Now:
```tex
Frisches Fleisch,
mit \val{s75-ip-meat}, lässt sie alle wachsen, während Konfitüren, mit
\val{s75-ip-jamlo}--\val{s75-ip-jamhi}, unter den Grenzen der meisten Hefen liegen.
```
Proposed:
```tex
Frisches Fleisch
mit einer Wasseraktivität von \val{s75-ip-meat} lässt sie alle wachsen, während Konfitüren mit
\val{s75-ip-jamlo}--\val{s75-ip-jamhi} unter den Grenzen der meisten Hefen liegen.
```
Reason: "Fleisch, mit …, lässt" renders "meat, at …,"; bare numbers in commas.

**F150** · Where: ch07_05.tex:137–139 · Severity: should-fix · Pattern: B
Now:
```tex
wobei $\mu_\mathrm{B}^\circ$ jetzt für die Summe der Konstanten steht, das unten definierte
chemische Standardpotential des gelösten Stoffs, und nicht mehr für das reine Gas aus
Gl.~\ref{eq-ch07-idl-mugas}.
```
Proposed:
```tex
wobei $\mu_\mathrm{B}^\circ$ jetzt für die Summe der Konstanten steht und nicht mehr für das reine Gas aus
Gl.~\ref{eq-ch07-idl-mugas}; diese Summe ist das unten definierte
chemische Standardpotential des gelösten Stoffs.
```
Reason: an apposition splits "steht für ... und nicht mehr für".

**F151** · Where: ch07_05.tex:164 · Severity: suggestion · Pattern: B
Now:
```tex
weil die Gibbs-Duhem-Gleichung, Gl.~\ref{eq-ch07-pmq-gd}, die Änderung des einen
```
Proposed:
```tex
weil die Gibbs-Duhem-Gleichung (Gl.~\ref{eq-ch07-pmq-gd}) die Änderung des einen
```
Reason: as F21.

**F152** · Where: ch07_05.tex:192–193 · Severity: suggestion · Pattern: B
Now:
```tex
mit seiner
eigenen Molalität, $b_+=\nu_+b_\mathrm{B}$ bzw. $b_-=\nu_-b_\mathrm{B}$, und seinem eigenen
```
Proposed:
```tex
mit seiner
eigenen Molalität ($b_+=\nu_+b_\mathrm{B}$ bzw. $b_-=\nu_-b_\mathrm{B}$) und seinem eigenen
```
Reason: formula apposition inside a "mit ... und" pair.

**F153** · Where: ch07_05.tex:217–220 · Severity: should-fix · Pattern: B
Now:
```tex
Auf Gl.~\ref{eq-ch07-act-mean}
angewandt, ergibt er $\ln\gamma_\pm=(\nu_+\ln\gamma_++\nu_-\ln\gamma_-)/\nu$, das mit den
Ionenzahlen gewichtete Mittel der beiden Logarithmen, und in Gl.~\ref{eq-ch07-act-salt} die
Beziehung $\nu_+RT\ln\gamma_++\nu_-RT\ln\gamma_-=\nu RT\ln\gamma_\pm$.
```
Proposed:
```tex
Auf Gl.~\ref{eq-ch07-act-mean}
angewandt, ergibt er $\ln\gamma_\pm=(\nu_+\ln\gamma_++\nu_-\ln\gamma_-)/\nu$; das ist das mit den
Ionenzahlen gewichtete Mittel der beiden Logarithmen. In Gl.~\ref{eq-ch07-act-salt} ergibt er die
Beziehung $\nu_+RT\ln\gamma_++\nu_-RT\ln\gamma_-=\nu RT\ln\gamma_\pm$.
```
Reason: the apposition separates "ergibt er X" from "und in Gl. ... die Beziehung Y".

**F154** · Where: ch07_05.tex:237–238 · Severity: suggestion · Pattern: B
Now:
```tex
seine Ladungszahl, $+1$ für $\mathrm{Na^+}$ und $-2$ für
$\mathrm{SO_4^{2-}}$.
```
Proposed:
```tex
seine Ladungszahl ($+1$ für $\mathrm{Na^+}$ und $-2$ für
$\mathrm{SO_4^{2-}}$).
```
Reason: trailing examples read as further list items.

**F155** · Where: ch07_05.tex:247–249 · Severity: suggestion · Pattern: E
Now:
```tex
, und das $\mathrm{MgSO_4}$ trägt den Wert
$\tfrac12(\val{s75-qe-mg}\times2^2+\val{s75-qe-mg}\times2^2)\ \mathrm{mol\,kg^{-1}}$
${}=\SI{\val{s75-qe-Img}}{\mole\per\kilo\gram}$ bei, also ist
```
Proposed:
```tex
. Der Beitrag des $\mathrm{MgSO_4}$ ist
$\tfrac12(\val{s75-qe-mg}\times2^2+\val{s75-qe-mg}\times2^2)\ \mathrm{mol\,kg^{-1}}$
${}=\SI{\val{s75-qe-Img}}{\mole\per\kilo\gram}$, also ist
```
Reason: the separable verb "trägt ... bei" spans a two-line formula (§3a).

**F156** · Where: ch07_05.tex:255–256 · Severity: suggestion · Pattern: F
Now:
```tex
während die Wärmebewegung alle in
Bewegung und durchmischt hält.
```
Proposed:
```tex
während die Wärmebewegung alle
ständig durchmischt.
```
Reason: "Wärmebewegung ... in Bewegung": the same stem twice.

**F157** · Where: ch07_05.tex:260–262 · Severity: should-fix · Pattern: B
Now:
```tex
Bei diesem Abstand $r$ beträgt die
Coulomb-Energie zweier einfach geladener Ionen in Wasser,
$e^2/(4\pi\varepsilon_0\varepsilon_\mathrm{r}r)$, nur $\val{s75-cb-ratio}\,k_\mathrm{B}T$;
```
Proposed:
```tex
Bei diesem Abstand $r$ beträgt die
Coulomb-Energie $e^2/(4\pi\varepsilon_0\varepsilon_\mathrm{r}r)$ zweier einfach geladener Ionen in Wasser
nur $\val{s75-cb-ratio}\,k_\mathrm{B}T$;
```
Reason: OS P4 case: the formula names "die Coulomb-Energie"; §3a: two formulas side by side.

**F158** · Where: ch07_05.tex:285 · Severity: suggestion · Pattern: B
Now:
```tex
Nach der Gibbs-Duhem-Gleichung, Gl.~\ref{eq-ch07-pmq-gd}, fällt dann
```
Proposed:
```tex
Nach der Gibbs-Duhem-Gleichung (Gl.~\ref{eq-ch07-pmq-gd}) fällt dann
```
Reason: as F21.

**F159** · Where: ch07_05.tex:315–316 · Severity: suggestion · Pattern: E
Now:
```tex
Der Grund ist, dass $\varepsilon_\mathrm{r}$ von \val{s75-eps-lo} auf
\val{s75-eps-hi} fällt, schneller, als $T$ steigt.
```
Proposed:
```tex
Der Grund ist, dass $\varepsilon_\mathrm{r}$ schneller fällt, als $T$ steigt, nämlich von \val{s75-eps-lo} auf
\val{s75-eps-hi}.
```
Reason: the point ("schneller") is an afterthought after the verb.

**F160** · Where: ch07_05.tex:364–367 · Severity: suggestion · Pattern: G
Now:
```tex
Gesucht ist der mittlere Aktivitätskoeffizient von $\mathrm{CaCl_2}$ in Wasser bei
\SI{\val{s75-T}}{\kelvin} nach dem Debye-Hückel-Grenzgesetz, bei
\SI{\val{s75-ex-ba}}{\mole\per\kilo\gram} und bei \SI{\val{s75-ex-bb}}{\mole\per\kilo\gram}, und
der Vergleich der Abschätzungen mit den Messwerten \val{s75-ex-gma} und \val{s75-ex-gmb}.
```
Proposed:
```tex
Abzuschätzen ist der mittlere Aktivitätskoeffizient von $\mathrm{CaCl_2}$ in Wasser bei
\SI{\val{s75-T}}{\kelvin} nach dem Debye-Hückel-Grenzgesetz, und zwar bei
\SI{\val{s75-ex-ba}}{\mole\per\kilo\gram} und bei \SI{\val{s75-ex-bb}}{\mole\per\kilo\gram}; die
Abschätzungen sind mit den Messwerten \val{s75-ex-gma} und \val{s75-ex-gmb} zu vergleichen.
```
Reason: "Gesucht ist ... und der Vergleich" (nominal; same pattern as F58, F88).

**F161** · Where: ch07_05.tex:401–403 · Severity: suggestion · Pattern: A
Now:
```tex
fällt
ungefähr mit der sechsten Potenz ihres Abstands ab, die Moleküle eines verdünnten neutralen
gelösten Stoffs
```
Proposed:
```tex
fällt
ungefähr mit der sechsten Potenz ihres Abstands ab. Die Moleküle eines verdünnten neutralen
gelösten Stoffs
```
Reason: comma splice into an ", also ..., und" chain.

### ch07_05_practice.tex

**F162** · Where: ch07_05_practice.tex:8–9 · Severity: suggestion · Pattern: E
Now:
```tex
Berechnen Sie,
mit dem Dampf als idealem Gas, die Aktivität und den Aktivitätskoeffizienten jeder Komponente.
```
Proposed:
```tex
Behandeln Sie den Dampf
als ideales Gas, und berechnen Sie die Aktivität und den Aktivitätskoeffizienten jeder Komponente.
```
Reason: comma insertion between imperative and object.

**F163** · Where: ch07_05_practice.tex:12–13 · Severity: suggestion · Pattern: B
Now:
```tex
habe bei $b_\mathrm{B}=\SI{\val{s75-es-b}}{\mole\per\kilo\gram}$ den
Wert $\gamma_\mathrm{B}=\val{s75-es-g}$, einen für diese Aufgabe erfundenen Wert.
```
Proposed:
```tex
habe bei $b_\mathrm{B}=\SI{\val{s75-es-b}}{\mole\per\kilo\gram}$ den
für diese Aufgabe erfundenen Wert $\gamma_\mathrm{B}=\val{s75-es-g}$.
```
Reason: "den Wert ..., einen ... Wert" repeats the noun in a trailing apposition.

**F164** · Where: ch07_05_practice.tex:28–30 · Severity: suggestion · Pattern: E
Now:
```tex
Schätzen Sie mit dem Debye-Hückel-Grenzgesetz $\gamma_\pm$ von
NaCl in Wasser bei \SI{\val{s75-T}}{\kelvin} ab, bei \SI{\val{s75-e4-ba}}{\mole\per\kilo\gram} und
bei \SI{\val{s75-e4-bb}}{\mole\per\kilo\gram}.
```
Proposed:
```tex
Schätzen Sie mit dem Debye-Hückel-Grenzgesetz $\gamma_\pm$ von
NaCl in Wasser bei \SI{\val{s75-T}}{\kelvin} für \SI{\val{s75-e4-ba}}{\mole\per\kilo\gram} und
für \SI{\val{s75-e4-bb}}{\mole\per\kilo\gram} ab.
```
Reason: the two molalities trail after the verb particle.

**F165** · Where: ch07_05_practice.tex:45–46 · Severity: should-fix · Pattern: B
Now:
```tex
mit den gemessenen Werten von $\gamma_\pm$,
\val{s75-e6-ca-g} und \val{s75-e6-na-g}.
```
Proposed:
```tex
mit den gemessenen Werten
\val{s75-e6-ca-g} und \val{s75-e6-na-g} für $\gamma_\pm$.
```
Reason: "von γ±, … und …" reads as a list of three items.

**F166** · Where: ch07_05_practice.tex:52 · Severity: suggestion · Pattern: D
Now:
```tex
(b) Schätzen Sie durch lineare Interpolation des Prozentsatzes in der Molalität die Molalität ab,
```
Proposed:
```tex
(b) Interpolieren Sie den Prozentsatz linear zwischen den beiden Molalitäten, und schätzen Sie so die Molalität ab,
```
Reason: "Interpolation des Prozentsatzes in der Molalität" renders "interpolating linearly in molality".

### ch07_05_solutions.tex

**F167** · Where: ch07_05_solutions.tex:12–13 · Severity: suggestion · Pattern: B
Now:
```tex
Beide liegen über 1,
eine positive Abweichung, und Ethanol,
```
Proposed:
```tex
Beide liegen über 1
(eine positive Abweichung), und Ethanol,
```
Reason: trailing apposition inside an ", und" chain.

**F168** · Where: ch07_05_solutions.tex:67–70 · Severity: should-fix · Pattern: A
Now:
```tex
Die gemessenen Werte
\val{s75-ip-jamlo}--\val{s75-ip-jamhi} liegen unter der Grenze der Hefen, eine reale Konfitüre
hält also die meisten Hefen vom Wachstum ab, und sie liegen an oder unter der Grenze der
Schimmelpilze, die meisten Schimmelpilze befinden sich also bestenfalls an der Wachstumsgrenze.
```
Proposed:
```tex
Die gemessenen Werte
\val{s75-ip-jamlo}--\val{s75-ip-jamhi} liegen unter der Grenze der Hefen; eine reale Konfitüre
hält also die meisten Hefen vom Wachstum ab. Die Werte liegen zudem an oder unter der Grenze der
Schimmelpilze; die meisten Schimmelpilze befinden sich also bestenfalls an der Wachstumsgrenze.
```
Reason: four main clauses with commas; "sie liegen" first points to "Konfitüre".

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 5 | 12 | 17 |
| B trailing appositions, formulas or values misplaced (§3c) | 25 | 69 | 94 |
| C nested relatives, participle chains, ambiguous pronouns | 8 | 11 | 19 |
| D calques | 3 | 8 | 11 |
| E English information order | 7 | 15 | 22 |
| F same stem twice | 0 | 1 | 1 |
| G nominal style | 1 | 3 | 4 |
| **Total** | **49** | **119** | **168** |

Paragraphs: 278 units (prose blocks of the five sections and the opener, each figure caption,
box paragraph and derivation paragraph, and each practice item and solution counted once; counted by script).
42 contain at least one should-fix: **15.1 %**. With suggestions, 129 units
(46.4 %) carry a flag.

Not flagged on purpose: the book's "wir"/"Sie" register; locked terms (Konode, Siedediagramm, Dampfdruckdiagramm,
ideale Zählung, Wasseraktivität); short "die die" relatives that read normally ("die die Ionenwolke näher
heranzieht"); appositions that define a term at its first use ("ein \term{Azeotrop}, eine flüssige Mischung, deren
…"); the comma-joined triads that open the chapter and 7.3, which mirror a deliberate rhetorical pattern of the
English; captions and long descriptions written in caption style; and the many sentences I would merely phrase
differently. Equation numbers given as comma appositions ("die Gibbs-Duhem-Gleichung, Gl. 7.x, …") are flagged
where they stand between subject and verb or inside a clause (F21, F22, F54, F59, F70, F118, F151, F158); the same
fix applies wherever else the pattern occurs.

Outside this role (not fluency; for the editor, no flag):
- P1 (US references) remains in three places the English carries: the "Aus der Praxis" box on proof in 7.1
  (`ch07_01.tex:363–379`, US federal rules and °F), the US Standard Atmosphere in Ü7.2 (`ch07_02_practice.tex:32`)
  and the US standard for fuel ethanol in the 7.4 box (`ch07_04.tex:276`). Whether these stay is OS's P1 decision.
- English source: "the chemical potential of benzene lies $RT\ln x$ = (a negative value) below that of the pure liquid"
  (`book/src/ch07_02_solutions.tex:38–39`, German `ch07_02_solutions.tex:39–41`) puts a negative amount "below".
  A candidate for English 2.1.

## Verdict

Chapter 7 is correct, terminologically clean German. To a German professor of physical chemistry it still reads in
places like a careful translation: about one paragraph in seven (15 %) has a sentence a reader stumbles over,
slightly fewer than in Chapter 10. As there, the dominant fault is English placement of appositions, formulas and
values after the verb or between subject and verb (§3c, P4), more than half the flags; ", und" chains, stacked
relative clauses and a handful of pronouns that can point two ways follow, while calques and nominal style are
rare. The stiffness clusters in the number-carrying prose of 7.2 and 7.3 and in the practice statements; the
derivations, the misconception boxes and most solutions read naturally.

## For OS

None. Every proposed rewrite was checked against `book/src/ch07*.tex`; each keeps all statements, conditions,
signs and numbers. A few rewrites add a connective that the English carries by word order or punctuation:
"zuerst" (F124), "daher" (F78, in place of "sodass"), "ganz" (F39, for "any"), "aber" (F41), "dagegen" (F40, for
"against"), "zudem" (F168), "Alternativ" (F129, for "or"), "also" (F55, F119) and "und zwar" (F128, F160).
