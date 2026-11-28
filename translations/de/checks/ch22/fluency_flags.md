# Fluency flags, Chapter 22 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`)
- Date: 2026-11-24
- Rules read in full: `translations/de/spec/stil_de.md`, `translations/de/checks/os_comments_2026-11-23.md`,
  `translations/de/spec/termbase_de_book.md`, CLAUDE.md rules 1–3; OS's judgment of the Chapter 10 pilot
  (`translations/de/checks/ch10/fluency_sample_os.md`, the pronoun rule); format after `checks/ch10/fluency_flags.md`
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch22_opener.tex`,
  `ch22_01.tex` … `ch22_05.tex`, `ch22_01_practice.tex` … `ch22_05_practice.tex`, `ch22_01_solutions.tex` …
  `ch22_05_solutions.tex`; English counterparts in `book/src/`
- Format: **Now** and **Proposed** are given as code blocks; line breaks inside them are the file's own line breaks
  (files read in text mode, so CRLF files match with plain line breaks). Each **Now** is an exact, unique substring of
  its file, and no two **Now** strings of one file overlap (both checked by script on 2026-11-24, against the files as
  they stood then; a decisions agent may edit Chapter 22 the same day). Every `\val`, `\SI`, `\ref`, `\term`,
  `\label` and every digit is kept (checked by script); no number is typed.
- Rewrites leave no relative pronoun that can point to two nouns or be read as subject or object (OS, 2026-11-24).
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains and ambiguous relative pronouns; (D) calques;
  (E) English information order; (F) the same stem twice; (G) nominal style.

## Flags

### ch22_opener.tex

**F1** · Where: ch22_opener.tex:5–7 · Severity: suggestion · Pattern: C
Now:
```tex
{Der Abstand der Mikrowellenlinien von Kohlenstoffmonoxid, die Radioteleskope auch aus Wolken
zwischen den Sternen empfangen, legt die Länge seiner Bindung auf \SI{\val{s222-ex-r0}}{\pico\metre}
fest.
```
Proposed:
```tex
{Radioteleskope empfangen die Mikrowellenlinien von Kohlenstoffmonoxid auch aus Wolken zwischen
den Sternen. Der Abstand dieser Linien legt die Länge der CO-Bindung auf \SI{\val{s222-ex-r0}}{\pico\metre}
fest.
```
Reason: "die Radioteleskope" first reads as article and noun, and "legt … fest" spans the relative clause.

**F2** · Where: ch22_opener.tex:8 · Severity: suggestion · Pattern: A
Now:
```tex
Spur Kohlenstoffdioxid den Planeten erwärmt, und es erlaubt einer Chemikerin, die Gruppen einer
```
Proposed:
```tex
Spur Kohlenstoffdioxid den Planeten erwärmt; zugleich erlaubt es einer Chemikerin, die Gruppen einer
```
Reason: ", und es erlaubt" chains a third statement whose "es" refers back to a whole clause.

### ch22_01.tex

**F3** · Where: ch22_01.tex:11 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s221-rot-cm}}{\per\centi\metre}, der Laborlinie aus Abschnitt~\ref{sec-ch16-rotor},
```
Proposed:
```tex
\SI{\val{s221-rot-cm}}{\per\centi\metre} (der Laborlinie aus Abschnitt~\ref{sec-ch16-rotor}),
```
Reason: A dative apposition inside a list of three absorption regions; parentheses keep the list readable.

**F4** · Where: ch22_01.tex:20–21 · Severity: suggestion · Pattern: C
Now:
```tex
Das ist die Aufteilung der Bereiche des elektromagnetischen Spektrums, die
Abschnitt~\ref{sec-ch13-waves} beschrieben hat.
```
Proposed:
```tex
Das ist die in Abschnitt~\ref{sec-ch13-waves} beschriebene Aufteilung des
elektromagnetischen Spektrums in Bereiche.
```
Reason: "die" can point to "Aufteilung" or to "Bereiche".

**F5** · Where: ch22_01.tex:42–44 · Severity: suggestion · Pattern: C
Now:
```tex
Der elektronische Abstand ist die gemessene Bande, die die tiefsten
  Schwingungsniveaus des Grundzustands und des ersten stark absorbierenden angeregten Zustands
  verbindet.
```
Proposed:
```tex
Der elektronische Abstand ist die gemessene Bande zwischen den tiefsten
  Schwingungsniveaus des Grundzustands und des ersten stark absorbierenden angeregten Zustands.
```
Reason: "die die" with a 14-word object before the verb (OS, P3).

**F6** · Where: ch22_01.tex:51 · Severity: should-fix · Pattern: C
Now:
```tex
ist das Übergangsdipolmoment des Niveaupaars, das die Symmetrie zu null machen kann, die andere die
```
Proposed:
```tex
ist das Übergangsdipolmoment des Niveaupaars; die Symmetrie kann dieses Moment zu null machen. Die andere ist die
```
Reason: "das" can point to "Übergangsdipolmoment" or "Niveaupaar" and can be read as the subject ("das die Symmetrie … machen kann").

**F7** · Where: ch22_01.tex:122–124 · Severity: should-fix · Pattern: C
Now:
```tex
Das Licht, das die
Schicht entfernt, ist daher proportional zum Licht, das sie erreicht, und zur Zahl der absorbierenden
Teilchen in der Schicht.
```
Proposed:
```tex
Das Licht, das in der
Schicht verloren geht, ist daher proportional zum Licht, das auf die Schicht fällt, und zur Zahl der absorbierenden
Teilchen in ihr.
```
Reason: In "das die Schicht entfernt" and "das sie erreicht" subject and object can swap; intransitive verbs remove both readings.

**F8** · Where: ch22_01.tex:138–139 · Severity: suggestion · Pattern: G
Now:
```tex
Den Bruch umzudrehen kehrt das Vorzeichen seines
Logarithmus um, weil $\ln(1/y)=-\ln y$ ist, und daher gilt
```
Proposed:
```tex
Drehen wir den Bruch um, so wechselt sein
Logarithmus das Vorzeichen, weil $\ln(1/y)=-\ln y$ ist; daher gilt
```
Reason: Infinitive as subject; stil_de §3a names the operation with a verb, and the term base has "wechselt das Vorzeichen".

**F9** · Where: ch22_01.tex:158–159 · Severity: suggestion · Pattern: A
Now:
```tex
gestellte Küvetten multiplizieren daher ihre durchgelassenen Anteile und addieren ihre Extinktionen,
und deshalb wächst $A$ proportional zu $L$.
```
Proposed:
```tex
gestellte Küvetten multiplizieren daher ihre durchgelassenen Anteile und addieren ihre Extinktionen.
Deshalb wächst $A$ proportional zu $L$.
```
Reason: "daher …, und deshalb" stacks two conclusions in one sentence.

**F10** · Where: ch22_01.tex:163–164 · Severity: suggestion · Pattern: E
Now:
```tex
Chemiker geben $\varepsilon$ in $\mathrm{L\,mol^{-1}\,cm^{-1}}$ an, mit der Schichtdicke in
Zentimetern und der Konzentration in Mol pro Liter.
```
Proposed:
```tex
Mit der Schichtdicke in Zentimetern und der Konzentration in Mol pro Liter geben Chemiker
$\varepsilon$ in $\mathrm{L\,mol^{-1}\,cm^{-1}}$ an.
```
Reason: The "mit" condition trails after the verb particle "an"; German puts the frame first.

**F11** · Where: ch22_01.tex:166–167 · Severity: suggestion · Pattern: B
Now:
```tex
Der Koeffizient ist eine Eigenschaft des Moleküls,
groß, wo das Molekül stark absorbiert, und null, wo es gar nicht absorbiert.
```
Proposed:
```tex
Der Koeffizient ist eine Eigenschaft des Moleküls:
Er ist groß, wo das Molekül stark absorbiert, und null, wo es gar nicht absorbiert.
```
Reason: Verbless adjectives trail after the predicate noun, as in the English.

**F12** · Where: ch22_01.tex:169 · Severity: should-fix · Pattern: C
Now:
```tex
von der Konzentration und von der Küvette, die eine bestimmte Messung verwendet hat.
```
Proposed:
```tex
von der Konzentration und von der Küvette einer bestimmten Messung.
```
Reason: "die eine" first reads as "the one"; subject and object of "verwendet hat" can swap.

**F13** · Where: ch22_01.tex:173–175 · Severity: suggestion · Pattern: E
Now:
```tex
Der molare Extinktionskoeffizient von
$\beta$-Carotin im Maximum seiner sichtbaren Bande, bei \SI{\val{s221-bc-lam}}{\nano\metre}, beträgt
in Hexan \val{s221-bc-eps}~$\mathrm{L\,mol^{-1}\,cm^{-1}}$.
```
Proposed:
```tex
Im Maximum der sichtbaren Bande bei
\SI{\val{s221-bc-lam}}{\nano\metre} beträgt der molare Extinktionskoeffizient von $\beta$-Carotin
in Hexan \val{s221-bc-eps}~$\mathrm{L\,mol^{-1}\,cm^{-1}}$.
```
Reason: Sixteen words and a comma apposition stand between subject and verb; the known frame goes first.

**F14** · Where: ch22_01.tex:237–238 · Severity: should-fix · Pattern: C
Now:
```tex
denn Licht, das
Teilchen oder Bläschen zur Seite streuen, wird als absorbiert gezählt.
```
Proposed:
```tex
denn Licht, das an
Teilchen oder Bläschen zur Seite gestreut wird, zählt als absorbiert.
```
Reason: "das Teilchen" first reads as article and noun ("the particle").

**F15** · Where: ch22_01.tex:262 · Severity: suggestion · Pattern: A
Now:
```tex
hinreichend, und die zweite Bedingung ergibt sich aus der Art, wie Licht auf Ladungen wirkt.
```
Proposed:
```tex
hinreichend. Die zweite Bedingung ergibt sich aus der Art, wie Licht auf Ladungen wirkt.
```
Reason: The second condition is a new statement, not a continuation of "notwendig, aber nicht hinreichend".

**F16** · Where: ch22_01.tex:269–271 · Severity: suggestion · Pattern: E
Now:
```tex
Ob dieses Schwappen positive und negative Ladung
voneinander trennt, erst in die eine und dann in die andere Richtung, entscheidet darüber, ob das
Licht den Übergang antreiben kann.
```
Proposed:
```tex
Ob dieses Schwappen positive und negative Ladung
erst in die eine und dann in die andere Richtung voneinander trennt, entscheidet darüber, ob das
Licht den Übergang antreiben kann.
```
Reason: The adverbial is appended after the verb of the "ob" clause; inside the clause it reads naturally.

**F17** · Where: ch22_01.tex:287–289 · Severity: suggestion · Pattern: C
Now:
```tex
Die Stärke eines Übergangs, gemessen durch die Fläche unter seiner
Bande in einer Auftragung von $\varepsilon$ gegen die Wellenzahl, ist proportional zur Wellenzahl der
Bande mal $|\vect{\mu}_\mathrm{fi}|^2$.
```
Proposed:
```tex
Die Stärke eines Übergangs messen wir durch die Fläche unter seiner
Bande in einer Auftragung von $\varepsilon$ gegen die Wellenzahl. Diese Stärke ist proportional zur Wellenzahl der
Bande mal $|\vect{\mu}_\mathrm{fi}|^2$.
```
Reason: A 16-word participle insertion separates subject and verb.

**F18** · Where: ch22_01.tex:289–291 · Severity: should-fix · Pattern: C
Now:
```tex
Ist das Übergangsdipolmoment null, so gibt es demnach keine
elektrische Dipolabsorption, also nicht die Art von Absorption, die die gewöhnlichen starken Banden
liefert, wie gut das Photon auch zum Niveauabstand passt.
```
Proposed:
```tex
Ist das Übergangsdipolmoment null, so gibt es demnach keine
elektrische Dipolabsorption, wie gut das Photon auch zum Niveauabstand passt; diese Art von
Absorption liefert die gewöhnlichen starken Banden.
```
Reason: "die die" apposition, then the concessive clause lands after it and seems to belong to the bands.

**F19** · Where: ch22_01.tex:295–296 · Severity: suggestion · Pattern: E
Now:
```tex
(Abschnitt~\ref{sec-ch21-selection}), und ein Atom, dessen Kern ein Inversionszentrum ist, ist der
einfachste Fall dieser Regel.
```
Proposed:
```tex
(Abschnitt~\ref{sec-ch21-selection}). Ein Atom, dessen Kern ein Inversionszentrum ist, ist der
einfachste Fall dieser Regel.
```
Reason: ", und" joins the general rule and its simplest case; the case reads better as its own sentence.

**F20** · Where: ch22_01.tex:322–323 · Severity: suggestion · Pattern: B
Now:
```tex
Auswahlregeln für Moleküle gibt es in zwei Arten, eine über das Molekül und eine über seine
Quantenzahlen.
```
Proposed:
```tex
Für Moleküle gibt es zwei Arten von Auswahlregeln: Die eine betrifft das Molekül, die andere seine
Quantenzahlen.
```
Reason: Trailing apposition, and "eine über" renders "one about".

**F21** · Where: ch22_01.tex:353–354 · Severity: suggestion · Pattern: A
Now:
```tex
im unteren Niveau sind
und Zähler und Nenner des ersten Bruchs die Zahl der Zustände jedes Niveaus.
```
Proposed:
```tex
im unteren Niveau sind;
Zähler und Nenner des ersten Bruchs geben die Zahl der Zustände jedes Niveaus an.
```
Reason: The verb "sind" is gapped across "und Zähler und Nenner"; the reader looks for a second verb.

**F22** · Where: ch22_01.tex:362–363 · Severity: suggestion · Pattern: B
Now:
```tex
$\val{s221-vib-kt}\,k_\mathrm{B}T$, nahe am harmonischen Verhältnis aus
Tabelle~\ref{tab-ch15-osc-molecules}.
```
Proposed:
```tex
$\val{s221-vib-kt}\,k_\mathrm{B}T$; das liegt nahe am harmonischen Verhältnis aus
Tabelle~\ref{tab-ch15-osc-molecules}.
```
Reason: Verbless trailing apposition after a value.

**F23** · Where: ch22_01.tex:365–368 · Severity: should-fix · Pattern: G
Now:
```tex
Der angeregte elektronische Zustand liegt
$\val{s221-uv-kt}\,k_\mathrm{B}T$ höher, wo der Boltzmann-Faktor $\exp(-\val{s221-uv-kt})$ nahe bei
$10^{\val{s221-pop-uv-e}}$ liegt, denn Teilen des Exponenten durch $\ln10$ macht aus einer Potenz von
e eine Zehnerpotenz (Gl.~\ref{eq-ch00-clc-ln10}).
```
Proposed:
```tex
Der angeregte elektronische Zustand liegt
$\val{s221-uv-kt}\,k_\mathrm{B}T$ höher. Sein Boltzmann-Faktor $\exp(-\val{s221-uv-kt})$ liegt nahe bei
$10^{\val{s221-pop-uv-e}}$, denn wenn wir den Exponenten durch $\ln10$ teilen, wird aus einer Potenz von
e eine Zehnerpotenz (Gl.~\ref{eq-ch00-clc-ln10}).
```
Reason: "höher, wo" renders "higher, where", and "Teilen des Exponenten" is a nominal subject (stil_de §3a).

**F24** · Where: ch22_01.tex:381–382 · Severity: suggestion · Pattern: B
Now:
```tex
(Gl.~\ref{eq-ch00-est-exp}), die nur den Wert der Exponentialfunktion bei $u=0$, nämlich 1,
und ihre Steigung dort, $-1$, behält.
```
Proposed:
```tex
(Gl.~\ref{eq-ch00-est-exp}). Diese Näherung behält von der Exponentialfunktion nur den Wert 1 bei $u=0$
und die Steigung $-1$ dort.
```
Reason: Two comma appositions inside a relative clause; the values belong at their nouns (§3c).

**F25** · Where: ch22_01.tex:389–390 · Severity: suggestion · Pattern: B
Now:
```tex
Der eine ist das Quadrat des Übergangsdipolmoments, eine Eigenschaft des Paars von Zuständen,
der andere der Besetzungsüberschuss, der von der Temperatur abhängt.
```
Proposed:
```tex
Der eine, das Quadrat des Übergangsdipolmoments, ist eine Eigenschaft des Paars von Zuständen;
der andere, der Besetzungsüberschuss, hängt von der Temperatur ab.
```
Reason: Apposition plus gapped verb make the second half hard to parse.

**F26** · Where: ch22_01.tex:413–414 · Severity: should-fix · Pattern: B
Now:
```tex
bestimmen zwei Effekte die Breite, die Bewegung der Moleküle und die
endliche Lebensdauer der Niveaus.
```
Proposed:
```tex
bestimmen zwei Effekte die Breite: die Bewegung der Moleküle und die
endliche Lebensdauer der Niveaus.
```
Reason: Reads as a list of three objects ("die Breite, die Bewegung … und die … Lebensdauer").

**F27** · Where: ch22_01.tex:419–420 · Severity: should-fix · Pattern: A
Now:
```tex
unter seiner Resonanz liegt, und ein Molekül, das sich
entfernt, absorbiert darüber.
```
Proposed:
```tex
unter seiner Resonanz liegt. Ein Molekül, das sich
entfernt, absorbiert darüber.
```
Reason: "absorbiert … Licht, dessen …, und ein Molekül" first reads as a second object of "absorbiert".

**F28** · Where: ch22_01.tex:423–424 · Severity: suggestion · Pattern: B
Now:
```tex
Die Linie nimmt dieselbe Gauß-Form an, ein Effekt, den man
\term{Doppler-Verbreiterung} nennt.
```
Proposed:
```tex
Die Linie nimmt dieselbe Gauß-Form an; diesen Effekt nennt man
\term{Doppler-Verbreiterung}.
```
Reason: ", ein Effekt, den" is the trailing apposition the role file names.

**F29** · Where: ch22_01.tex:425–427 · Severity: suggestion · Pattern: A
Now:
```tex
Die Punkte halber
Höhe liegen bei $v_x=\pm(2k_\mathrm{B}T\ln2/m)^{1/2}$, jeder verschiebt die Linie um
$\tilde{\nu}v_x/c$, und die volle Breite umfasst beide; die Halbwertsbreite ist daher
```
Proposed:
```tex
Die Punkte halber
Höhe liegen bei $v_x=\pm(2k_\mathrm{B}T\ln2/m)^{1/2}$. Jeder von ihnen verschiebt die Linie um
$\tilde{\nu}v_x/c$, und die volle Breite umfasst beide; die Halbwertsbreite ist daher
```
Reason: Comma splice of three main clauses before the semicolon.

**F30** · Where: ch22_01.tex:460–462 · Severity: suggestion · Pattern: D
Now:
```tex
braucht eine Streuung der Wellenlängen (Abschnitt~\ref{sec-ch14-uncertainty},
Abbildung~\ref{fig-ch14-unc-packets}). Ebenso braucht eine Welle, die auf eine Zeit $\tau$ beschränkt
ist, eine Streuung der Frequenzen.
```
Proposed:
```tex
braucht eine Unschärfe der Wellenlänge (Abschnitt~\ref{sec-ch14-uncertainty},
Abbildung~\ref{fig-ch14-unc-packets}). Ebenso braucht eine Welle, die auf eine Zeit $\tau$ beschränkt
ist, eine Unschärfe der Frequenz.
```
Reason: "Streuung" renders "spread" but means scattering in this section; the term base has "spread" = Unschärfe.

**F31** · Where: ch22_01.tex:464 · Severity: suggestion · Pattern: B
Now:
```tex
\term{Lebensdauerverbreiterung}, eine Linie mit der Halbwertsbreite
```
Proposed:
```tex
\term{Lebensdauerverbreiterung}: Die Linie erhält die Halbwertsbreite
```
Reason: The apposition calls the broadening "a line".

**F32** · Where: ch22_01.tex:471–472 · Severity: suggestion · Pattern: C
Now:
```tex
dieselbe Breite, mit der Zerfallszeit der
Amplitude geschrieben, hat daher $\pi$ anstelle von $2\pi$ im Nenner.
```
Proposed:
```tex
schreiben wir dieselbe Breite mit der Zerfallszeit der
Amplitude, so steht daher $\pi$ anstelle von $2\pi$ im Nenner.
```
Reason: Participle insertion between subject and verb.

**F33** · Where: ch22_01.tex:482 · Severity: suggestion · Pattern: B
Now:
```tex
also \SI{\val{s221-dw-uv}}{\per\centi\metre}, etwa das \val{s221-lw-ratio}-Fache der Lebensdauerbreite.
```
Proposed:
```tex
also \SI{\val{s221-dw-uv}}{\per\centi\metre}; das ist etwa das \val{s221-lw-ratio}-Fache der Lebensdauerbreite.
```
Reason: Third value in a chain of appositions after one verb.

### ch22_01_practice.tex

**F34** · Where: ch22_01_practice.tex:16–17 · Severity: suggestion · Pattern: B
Now:
```tex
und jede soll wie freies Tryptophan in Wasser absorbieren, mit
$\varepsilon=\val{s221-p2-eps}\ \mathrm{L\,mol^{-1}\,cm^{-1}}$.
```
Proposed:
```tex
und jede soll wie freies Tryptophan in Wasser mit
$\varepsilon=\val{s221-p2-eps}\ \mathrm{L\,mol^{-1}\,cm^{-1}}$ absorbieren.
```
Reason: The value trails after the verb (§3c).

**F35** · Where: ch22_01_practice.tex:25–29 · Severity: suggestion · Pattern: E
Now:
```tex
Bestimmen Sie mit Gl.~\ref{eq-ch22-lig-pop} die Besetzung
des ersten angeregten Niveaus relativ zum tiefsten, für die Rotation und für die Schwingung, (a) bei
\SI{\val{s221-T}}{\kelvin}, wo $k_\mathrm{B}T/(hc)=\SI{\val{s221-kt-cm}}{\per\centi\metre}$ ist, und
(b) in einer Flamme bei \SI{\val{s221-p3-T}}{\kelvin}, einer zur Veranschaulichung gewählten
Temperatur, wo
```
Proposed:
```tex
Bestimmen Sie mit Gl.~\ref{eq-ch22-lig-pop} für die Rotation und für die Schwingung die Besetzung
des ersten angeregten Niveaus relativ zum tiefsten: (a) bei
\SI{\val{s221-T}}{\kelvin}, wo $k_\mathrm{B}T/(hc)=\SI{\val{s221-kt-cm}}{\per\centi\metre}$ ist, und
(b) in einer Flamme bei \SI{\val{s221-p3-T}}{\kelvin} (eine zur Veranschaulichung gewählte
Temperatur), wo
```
Reason: Three comma-separated tails hang on "relativ zum tiefsten"; the colon announces the two cases.

**F36** · Where: ch22_01_practice.tex:38–40 · Severity: suggestion · Pattern: E
Now:
```tex
Um welchen Faktor ist die Doppler-Breite einer HF-Linie, als Bruchteil
$\delta\tilde{\nu}_\mathrm{D}/\tilde{\nu}$ ihrer Wellenzahl, größer als die einer HI-Linie im selben
Gasgemisch?
```
Proposed:
```tex
Um welchen Faktor ist bei einer HF-Linie die Doppler-Breite als Bruchteil
$\delta\tilde{\nu}_\mathrm{D}/\tilde{\nu}$ der Wellenzahl größer als bei einer HI-Linie im selben
Gasgemisch?
```
Reason: Comma insertion between subject and comparative.

**F37** · Where: ch22_01_practice.tex:49–52 · Severity: should-fix · Pattern: B
Now:
```tex
Das Gerät gibt den Prozentsatz des
durchgelassenen Lichts aus, \val{s221-c1-t1}\,\%; \val{s221-c1-t2}\,\%; \val{s221-c1-t3}\,\% und
\val{s221-c1-t4}\,\%, für die Konzentrationen \val{s221-c1-c1}; \val{s221-c1-c2}; \val{s221-c1-c3} und
\SI{\val{s221-c1-c4}}{\micro\mole\per\litre}.
```
Proposed:
```tex
Für die Konzentrationen \val{s221-c1-c1}; \val{s221-c1-c2}; \val{s221-c1-c3} und
\SI{\val{s221-c1-c4}}{\micro\mole\per\litre} gibt das Gerät als Prozentsatz des durchgelassenen Lichts
\val{s221-c1-t1}\,\%; \val{s221-c1-t2}\,\%; \val{s221-c1-t3}\,\% und \val{s221-c1-t4}\,\% aus.
```
Reason: Eight values trail after the verb particle "aus" in two appositions (§3c).

**F38** · Where: ch22_01_practice.tex:58–59 · Severity: should-fix · Pattern: B
Now:
```tex
(a) Welcher Anteil der Absorption auf der Rotationslinie von CO von $J=0$ nach $J=1$,
\SI{\val{s221-rot-cm}}{\per\centi\metre}, bleibt in einer Flamme
```
Proposed:
```tex
(a) Welcher Anteil der Absorption auf der Rotationslinie von CO bei
\SI{\val{s221-rot-cm}}{\per\centi\metre} (von $J=0$ nach $J=1$) bleibt in einer Flamme
```
Reason: "von CO von J=0 nach J=1, X cm⁻¹," piles two "von" and a value before the verb.

### ch22_01_solutions.tex

**F39** · Where: ch22_01_solutions.tex:108–111 · Severity: suggestion · Pattern: C
Now:
```tex
würde auf einen Fehler hinweisen, der nicht
mit der Konzentration skaliert, etwa eine verschmutzte oder anders als die Referenz in den Strahl
gesetzte Küvette, Licht, das den Detektor erreicht, ohne die Probe zu durchqueren, oder einen
zweiten Absorber im Lösungsmittel.
```
Proposed:
```tex
würde auf einen Fehler hinweisen, der nicht
mit der Konzentration skaliert: etwa eine verschmutzte Küvette oder eine, die anders als die Referenz im Strahl
sitzt, Licht, das den Detektor erreicht, ohne die Probe zu durchqueren, oder einen
zweiten Absorber im Lösungsmittel.
```
Reason: An 11-word participle chain before "Küvette"; the reader loses the list.

**F40** · Where: ch22_01_solutions.tex:163–164 · Severity: suggestion · Pattern: B
Now:
```tex
=\val{s221-ip-rde}$, die beiden
Grenzwerte aus dem Kasten „Aus der Praxis“; setzt man
```
Proposed:
```tex
=\val{s221-ip-rde}$. Das sind die beiden
Grenzwerte aus dem Kasten „Aus der Praxis“; setzt man
```
Reason: Plural apposition refers to two clauses, not to a noun.

### ch22_02.tex

**F41** · Where: ch22_02.tex:12–13 · Severity: suggestion · Pattern: A
Now:
```tex
das niemand ins Labor bringen kann, und die Frage ist, welches Molekül sie aussendet und welche
Gestalt es hat.
```
Proposed:
```tex
das niemand ins Labor bringen kann. Die Frage ist, welches Molekül sie aussendet und welche
Gestalt es hat.
```
Reason: The question is a new statement chained with ", und".

**F42** · Where: ch22_02.tex:17–19 · Severity: should-fix · Pattern: B
Now:
```tex
Bei einem linearen Molekül bilden die Linien einen Kamm mit nahezu
gleichmäßigem Abstand, dem Doppelten der Rotationskonstante des Moleküls, und dieser Abstand legt sein
Trägheitsmoment fest und, bei einem zweiatomigen Molekül, die Länge seiner Bindung.
```
Proposed:
```tex
Bei einem linearen Molekül bilden die Linien einen Kamm mit nahezu
gleichmäßigem Abstand. Der Abstand beträgt das Doppelte der Rotationskonstante des Moleküls und legt sein
Trägheitsmoment fest, bei einem zweiatomigen Molekül auch die Länge seiner Bindung.
```
Reason: Apposition, ", und", and "fest und, bei …, die Länge" after the verb particle: three English structures in one sentence.

**F43** · Where: ch22_02.tex:23–24 · Severity: suggestion · Pattern: A
Now:
```tex
den Besetzungen der Niveaus, von denen sie ausgehen, und bei Raumtemperatur ist das am stärksten
besetzte Niveau
```
Proposed:
```tex
den Besetzungen der Niveaus, von denen sie ausgehen. Bei Raumtemperatur ist das am stärksten
besetzte Niveau
```
Reason: New statement chained after a relative clause.

**F44** · Where: ch22_02.tex:50–51 · Severity: should-fix · Pattern: C
Now:
```tex
während Chlorwasserstoff, dessen Trägheitsmoment das
leichte Wasserstoffatom bestimmt,
```
Proposed:
```tex
während Chlorwasserstoff, dessen Trägheitsmoment vom
leichten Wasserstoffatom bestimmt wird,
```
Reason: Subject and object can swap: "whose moment determines the light hydrogen atom".

**F45** · Where: ch22_02.tex:53–54 · Severity: suggestion · Pattern: B
Now:
```tex
entspricht, etwa dem
\val{s222-kt-ratio}-Fachen des $\tilde{B}$ von CO.
```
Proposed:
```tex
entspricht; das ist etwa das
\val{s222-kt-ratio}-Fache des $\tilde{B}$ von CO.
```
Reason: Dative apposition after the verb of a relative clause.

**F46** · Where: ch22_02.tex:56–57 · Severity: suggestion · Pattern: B
Now:
```tex
Mikrowellenspektroskopiker geben die Konstante oft stattdessen in Frequenzeinheiten an, als
$c\tilde{B}$, weil
```
Proposed:
```tex
Mikrowellenspektroskopiker geben die Konstante oft stattdessen als $c\tilde{B}$ in
Frequenzeinheiten an, weil
```
Reason: The formula trails after the verb particle "an" (§3c).

**F47** · Where: ch22_02.tex:60–63 · Severity: suggestion · Pattern: E
Now:
```tex
In
seinem tiefsten Schwingungsniveau tastet das Molekül eine etwas längere mittlere Bindung ab als die am
Boden der Potentialmulde, aus dem Grund, der am Ende von Abschnitt~\ref{sec-ch16-rotor} genannt ist.
Seine Konstante, geschrieben $\tilde{B}_0$, ist demnach
```
Proposed:
```tex
Aus
dem Grund, der am Ende von Abschnitt~\ref{sec-ch16-rotor} genannt ist, tastet das Molekül in seinem
tiefsten Schwingungsniveau eine etwas längere mittlere Bindung ab als die am Boden der Potentialmulde.
Seine Konstante $\tilde{B}_0$ ist demnach
```
Reason: "aus dem Grund, der" trails after the comparison; "geschrieben" renders "written".

**F48** · Where: ch22_02.tex:80–81 · Severity: suggestion · Pattern: D
Now:
```tex
es wiederholt das einzelne Teilchen aus
Abschnitt~\ref{sec-ch16-ring} für jedes Atom
```
Proposed:
```tex
es überträgt den Ausdruck für das einzelne Teilchen aus
Abschnitt~\ref{sec-ch16-ring} auf jedes Atom
```
Reason: "wiederholt das einzelne Teilchen" renders "repeats the single particle"; a formula repeats an expression.

**F49** · Where: ch22_02.tex:83–84 · Severity: should-fix · Pattern: C
Now:
```tex
(die Hauptträgheitsachsen, deren Lage eine Symmetrieachse
festlegt)
```
Proposed:
```tex
(die Hauptträgheitsachsen, deren Lage durch eine Symmetrieachse
festgelegt wird)
```
Reason: Subject and object can swap ("whose position fixes a symmetry axis").

**F50** · Where: ch22_02.tex:89–92 · Severity: should-fix · Pattern: A
Now:
```tex
${}=\val{s222-mn-ico2-upm-m}\times10^{\val{s222-mn-ico2-upm-e}}\ \mathrm{u\,pm^2}$, was mit
$1\ \mathrm{u}=\val{s222-mu4-m}\times10^{\val{s222-mu4-e}}\ \mathrm{kg}$ und
$1\ \mathrm{pm^2}=10^{-24}\ \mathrm{m^2}$ den Wert
$\val{s222-mn-ico2-m}\times10^{\val{s222-mn-ico2-e}}\ \mathrm{kg\,m^2}$ ergibt, und
```
Proposed:
```tex
${}=\val{s222-mn-ico2-upm-m}\times10^{\val{s222-mn-ico2-upm-e}}\ \mathrm{u\,pm^2}$. Mit
$1\ \mathrm{u}=\val{s222-mu4-m}\times10^{\val{s222-mu4-e}}\ \mathrm{kg}$ und
$1\ \mathrm{pm^2}=10^{-24}\ \mathrm{m^2}$ ergibt das den Wert
$\val{s222-mn-ico2-m}\times10^{\val{s222-mn-ico2-e}}\ \mathrm{kg\,m^2}$, und
```
Reason: One sentence of six formulas with "was mit …, und": the "was" clause holds the main result.

**F51** · Where: ch22_02.tex:99–101 · Severity: should-fix · Pattern: A
Now:
```tex
Er hat ein einziges Trägheitsmoment für die Rotation, bei der sich das
Molekül überschlägt, und eine einzige Rotationskonstante, und seine Niveaus sind die aus
Gl.~\ref{eq-ch22-rot-terms}.
```
Proposed:
```tex
Für die Rotation, bei der sich das Molekül überschlägt, hat er ein einziges Trägheitsmoment
und eine einzige Rotationskonstante; seine Niveaus sind die aus
Gl.~\ref{eq-ch22-rot-terms}.
```
Reason: "und eine einzige Rotationskonstante" first attaches to the relative clause; then a second ", und".

**F52** · Where: ch22_02.tex:107–108 · Severity: suggestion · Pattern: A
Now:
```tex
für die Rotation um diese Achse, und seine Niveaus brauchen eine
zweite Quantenzahl. Diese Zahl, $K$, zählt
```
Proposed:
```tex
für die Rotation um diese Achse. Seine Niveaus brauchen eine
zweite Quantenzahl. Diese Zahl $K$ zählt
```
Reason: ", und" after two value appositions; the symbol needs no commas at its noun.

**F53** · Where: ch22_02.tex:122–124 · Severity: suggestion · Pattern: E
Now:
```tex
Wasser, dessen drei Momente alle verschieden sind, ist
ein \term{asymmetrischer Kreisel}, wie die meisten Moleküle, und seine Niveaus folgen keiner
einfachen Formel.
```
Proposed:
```tex
Wasser, dessen drei Momente alle verschieden sind, ist
wie die meisten Moleküle ein \term{asymmetrischer Kreisel}; seine Niveaus folgen keiner
einfachen Formel.
```
Reason: "wie die meisten Moleküle" trails after the predicate.

**F54** · Where: ch22_02.tex:128–129 · Severity: suggestion · Pattern: D
Now:
```tex
wenn das Licht eine Kraft auf es ausüben kann,
die mit der richtigen Frequenz schwingt.
```
Proposed:
```tex
wenn das Licht eine Kraft auf das Molekül ausüben kann,
die mit der richtigen Frequenz schwingt.
```
Reason: "auf es" is not idiomatic German ("on it").

**F55** · Where: ch22_02.tex:140–141 · Severity: suggestion · Pattern: C
Now:
```tex
ist klein, und seine Linien sind etwa um den Faktor \val{s222-dip-ratio} schwächer als die, die HCl mit
\val{s222-dip-hcl}~D bei gleicher Frequenz und Besetzung liefern würde.
```
Proposed:
```tex
ist klein, und seine Linien sind etwa um den Faktor \val{s222-dip-ratio} schwächer, als HCl mit
\val{s222-dip-hcl}~D sie bei gleicher Frequenz und Besetzung liefern würde.
```
Reason: "als die, die HCl" (OS, P3: "die die").

**F56** · Where: ch22_02.tex:167–168 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s222-2b-co-ghz}}{\giga\hertz}, im Mikrowellen- und Millimeterwellenbereich; für HCl beträgt er
$\val{s222-2b-hcl}\ \mathrm{cm^{-1}}$, im fernen Infrarot.
```
Proposed:
```tex
\SI{\val{s222-2b-co-ghz}}{\giga\hertz} und liegt damit im Mikrowellen- und Millimeterwellenbereich; für HCl beträgt er
$\val{s222-2b-hcl}\ \mathrm{cm^{-1}}$ und liegt im fernen Infrarot.
```
Reason: Verbless trailing appositions after values.

**F57** · Where: ch22_02.tex:168–170 · Severity: suggestion · Pattern: C
Now:
```tex
Abbildung~\ref{fig-ch22-rot-co} zeigt den
Kamm von CO, das Rotationsspektrum, das die Mikrowellenspektroskopie im Labor misst und die
Radioastronomie aus dem Weltraum empfängt.
```
Proposed:
```tex
Abbildung~\ref{fig-ch22-rot-co} zeigt den
Kamm von CO. Dieses Rotationsspektrum wird im Labor mit Mikrowellenspektroskopie gemessen und in der
Radioastronomie aus dem Weltraum empfangen.
```
Reason: "das" can point to CO or to "Rotationsspektrum", and subject and object of "misst" can swap.

**F58** · Where: ch22_02.tex:184–187 · Severity: should-fix · Pattern: B
Now:
```tex
Die beiden
Sätze von Frequenzen stimmen bis auf eine kleine Doppler-Verschiebung überein, denselben Effekt, der in
Abschnitt~\ref{sec-ch22-light} Linien verbreitert, hier verursacht durch die Bewegung der Wolke als
Ganzes.
```
Proposed:
```tex
Die beiden
Sätze von Frequenzen stimmen bis auf eine kleine Doppler-Verschiebung überein. Sie beruht auf demselben Effekt, der in
Abschnitt~\ref{sec-ch22-light} Linien verbreitert, wird hier aber durch die Bewegung der Wolke als
Ganzes verursacht.
```
Reason: Accusative apposition and a participle tail after the verb particle "überein".

**F59** · Where: ch22_02.tex:191–192 · Severity: suggestion · Pattern: G
Now:
```tex
Eine Bindungslänge aus einem Spektrum abzulesen kehrt die Kette aus Abschnitt~\ref{sec-ch16-rotor}
um, und am Anfang steht der Abstand der Linien.
```
Proposed:
```tex
Lesen wir eine Bindungslänge aus einem Spektrum ab, so kehren wir die Kette aus Abschnitt~\ref{sec-ch16-rotor}
um; am Anfang steht der Abstand der Linien.
```
Reason: Infinitive group as subject (stil_de §3).

**F60** · Where: ch22_02.tex:193–194 · Severity: suggestion · Pattern: A
Now:
```tex
Der Abstand braucht dieses Wissen nicht, und eine dritte Linie prüft, ob
der Abstand gleich bleibt, was bestätigt, dass die Linien zu einem einzigen Rotor gehören.
```
Proposed:
```tex
Der Abstand braucht dieses Wissen nicht. Eine dritte Linie prüft, ob
der Abstand gleich bleibt, und bestätigt damit, dass die Linien zu einem einzigen Rotor gehören.
```
Reason: ", und …, was bestätigt, dass" chain.

**F61** · Where: ch22_02.tex:256–258 · Severity: suggestion · Pattern: E
Now:
```tex
Die Konstanten
unterscheiden sich um etwa den Faktor \val{s222-tab-span}, von HF, dessen leichtes Wasserstoffatom und
kurze Bindung das größte $\tilde{B}$ liefern, bis zu CO und $\mathrm{N_2}$.
```
Proposed:
```tex
Die Konstanten
unterscheiden sich um etwa den Faktor \val{s222-tab-span}, von HF bis zu CO und $\mathrm{N_2}$; bei HF liefern
das leichte Wasserstoffatom und die kurze Bindung das größte $\tilde{B}$.
```
Reason: A relative clause splits "von HF … bis zu CO".

**F62** · Where: ch22_02.tex:265–266 · Severity: suggestion · Pattern: A
Now:
```tex
wie es das „Jetzt Sie“ oben annimmt, und das Trägheitsmoment
der zweiten Form liefert die zweite Gleichung.
```
Proposed:
```tex
wie es das „Jetzt Sie“ oben annimmt. Das Trägheitsmoment
der zweiten Form liefert die zweite Gleichung.
```
Reason: Third clause chained with ", und" after a conditional and a "wie" clause.

**F63** · Where: ch22_02.tex:288 · Severity: suggestion · Pattern: A
Now:
```tex
länger zieht, und die längere Bindung vergrößert das Trägheitsmoment und senkt das Niveau ab.
```
Proposed:
```tex
länger zieht. Die längere Bindung vergrößert das Trägheitsmoment und senkt das Niveau ab.
```
Reason: The consequence is chained after a comparison with ", und".

**F64** · Where: ch22_02.tex:296 · Severity: suggestion · Pattern: B
Now:
```tex
wobei $\tilde{D}$ die \term{Zentrifugaldehnungskonstante} ist, in $\mathrm{cm^{-1}}$.
```
Proposed:
```tex
wobei $\tilde{D}$ die \term{Zentrifugaldehnungskonstante} in $\mathrm{cm^{-1}}$ ist.
```
Reason: The unit trails after the verb.

**F65** · Where: ch22_02.tex:298–299 · Severity: suggestion · Pattern: G
Now:
```tex
Ausklammern des gemeinsamen Faktors $(J+1)^2$
und Ausmultiplizieren des Quadrats ergibt
```
Proposed:
```tex
Klammern wir den gemeinsamen Faktor $(J+1)^2$ aus
und multiplizieren das Quadrat aus, so ergibt sich
```
Reason: Two nominalized operations as subject (stil_de §3a).

**F66** · Where: ch22_02.tex:309–310 · Severity: suggestion · Pattern: E
Now:
```tex
Der Dehnungsterm sagt \SI{\val{s222-d-term20}}{\giga\hertz}
voraus, in guter Übereinstimmung.
```
Proposed:
```tex
Der Dehnungsterm sagt \SI{\val{s222-d-term20}}{\giga\hertz}
voraus, was gut damit übereinstimmt.
```
Reason: "in guter Übereinstimmung" dangles after the verb particle with nothing to agree with.

**F67** · Where: ch22_02.tex:368–370 · Severity: should-fix · Pattern: G
Now:
```tex
Ziehen der
Quadratwurzel ergibt $2J+1=(2/x)^{1/2}$, und Abziehen von 1 und Teilen durch 2, mit
$(2/x)^{1/2}/2=(1/(2x))^{1/2}$, ergibt
```
Proposed:
```tex
Ziehen der
Quadratwurzel ergibt $2J+1=(2/x)^{1/2}$. Subtrahieren wir 1, teilen durch 2 und verwenden
$(2/x)^{1/2}/2=(1/(2x))^{1/2}$, so erhalten wir
```
Reason: Two nominal subjects joined by "und", a formula insertion, and "ergibt … ergibt".

**F68** · Where: ch22_02.tex:384–385 · Severity: suggestion · Pattern: B
Now:
```tex
Ein dritter Faktor, die Stärke des Rotationsübergangs selbst,
ist für die Linie $J+1\leftarrow J$ proportional zu
```
Proposed:
```tex
Ein dritter Faktor ist die Stärke des Rotationsübergangs selbst.
Sie ist für die Linie $J+1\leftarrow J$ proportional zu
```
Reason: Apposition between subject and verb of a long statement.

**F69** · Where: ch22_02.tex:417 · Severity: suggestion · Pattern: B
Now:
```tex
Natriumchlorid, eine einzelne NaCl-Einheit in der Gasphase und kein Kristall.
```
Proposed:
```tex
Natriumchlorid (eine einzelne NaCl-Einheit in der Gasphase, kein Kristall).
```
Reason: Trailing apposition at the end of a list.

### ch22_02_practice.tex

**F70** · Where: ch22_02_practice.tex:12–14 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Bestimmen
Sie $c\tilde{B}_0$, $\tilde{B}_0$, das Trägheitsmoment und die Bindungslänge $r_0$, mit der
reduzierten Masse aus Beispiel~\ref{ex-ch22-rot-co}.
```
Proposed:
```tex
(b) Bestimmen
Sie mit der reduzierten Masse aus Beispiel~\ref{ex-ch22-rot-co} die Größen $c\tilde{B}_0$ und $\tilde{B}_0$,
das Trägheitsmoment und die Bindungslänge $r_0$.
```
Reason: The means trails after the object list.

**F71** · Where: ch22_02_practice.tex:17–19 · Severity: should-fix · Pattern: E
Now:
```tex
kommt sowohl in kalten interstellaren Wolken vor,
deren Gas eine Temperatur von etwa \SI{\val{s222-p2-tcloud}}{\kelvin} hat, als auch in einer Flamme
bei \SI{\val{s221-p3-T}}{\kelvin}, der Flamme aus \ref{prc-ch22-lig-hcl}.
```
Proposed:
```tex
kommt sowohl in kalten interstellaren Wolken,
deren Gas eine Temperatur von etwa \SI{\val{s222-p2-tcloud}}{\kelvin} hat, als auch in einer Flamme
bei \SI{\val{s221-p3-T}}{\kelvin} vor (die Flamme aus \ref{prc-ch22-lig-hcl}).
```
Reason: The particle "vor" splits "sowohl … als auch"; the second member arrives after the verb is complete.

**F72** · Where: ch22_02_practice.tex:24–26 · Severity: suggestion · Pattern: B
Now:
```tex
Cyanwasserstoff, HCN, ist linear, mit den
Bindungslängen \SI{\val{s222-p3-rch}}{\pico\metre} für C--H und \SI{\val{s222-p3-rcn}}{\pico\metre}
für C$\equiv$N.
```
Proposed:
```tex
Cyanwasserstoff (HCN) ist linear; seine
Bindungslängen betragen \SI{\val{s222-p3-rch}}{\pico\metre} für C--H und \SI{\val{s222-p3-rcn}}{\pico\metre}
für C$\equiv$N.
```
Reason: "mit"-tail with two values after the predicate.

**F73** · Where: ch22_02_practice.tex:30–32 · Severity: suggestion · Pattern: E
Now:
```tex
(c) Berechnen Sie mit
$\tilde{B}=\val{s222-bconst-pm-m}\times10^{\val{s222-bconst-pm-e}}\ \mathrm{cm^{-1}}/(I/\mathrm{u\,pm^2})$,
was aus Gl.~\ref{eq-ch22-rot-B} folgt, den Wert $\tilde{B}$, und vergleichen Sie ihn mit dem
```
Proposed:
```tex
(c) Aus Gl.~\ref{eq-ch22-rot-B} folgt
$\tilde{B}=\val{s222-bconst-pm-m}\times10^{\val{s222-bconst-pm-e}}\ \mathrm{cm^{-1}}/(I/\mathrm{u\,pm^2})$.
Berechnen Sie damit den Wert $\tilde{B}$, und vergleichen Sie ihn mit dem
```
Reason: A "was" clause interrupts instrument and object of "Berechnen Sie".

**F74** · Where: ch22_02_practice.tex:46–47 · Severity: suggestion · Pattern: B
Now:
```tex
Berechnen Sie das Trägheitsmoment um die Achse in
$\mathrm{u\,pm^2}$, mit der relativen Atommasse \val{s222-mh} für $\isotope{1}{H}$.
```
Proposed:
```tex
Berechnen Sie mit der relativen Atommasse \val{s222-mh} für $\isotope{1}{H}$ das
Trägheitsmoment um die Achse in $\mathrm{u\,pm^2}$.
```
Reason: The given value trails after the task.

**F75** · Where: ch22_02_practice.tex:54–55 · Severity: suggestion · Pattern: G
Now:
```tex
(a) Zeigen Sie, dass das Teilen der Linienlage $\nu=2c\tilde{B}(J+1)-4c\tilde{D}(J+1)^3$ durch $J+1$
eine Gerade in $(J+1)^2$ ergibt.
```
Proposed:
```tex
(a) Teilen Sie die Linienlage $\nu=2c\tilde{B}(J+1)-4c\tilde{D}(J+1)^3$ durch $J+1$, und zeigen Sie,
dass sich eine Gerade in $(J+1)^2$ ergibt.
```
Reason: Nominalized operation with a formula inside the subject.

**F76** · Where: ch22_02_practice.tex:72–73 · Severity: suggestion · Pattern: C
Now:
```tex
In einer Gaswolke stehen die Besetzungen der Niveaus $J=2$ und $J=1$ von CO, aus den Stärken
zweier seiner Linien bestimmt, im Verhältnis $N_2/N_1=\val{s222-c3-ratio}$
```
Proposed:
```tex
In einer Gaswolke ergeben die Stärken zweier Linien von CO für die Besetzungen der Niveaus $J=2$
und $J=1$ das Verhältnis $N_2/N_1=\val{s222-c3-ratio}$
```
Reason: Participle insertion between subject and "im Verhältnis".

**F77** · Where: ch22_02_practice.tex:75–76 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Lösen Sie nach $T$ auf, mit $\tilde{B}_0=\val{s222-b0-co}\ \mathrm{cm^{-1}}$ und
$hc/k_\mathrm{B}=\val{s222-c2}\ \mathrm{cm\,K}$.
```
Proposed:
```tex
(b) Lösen Sie mit $\tilde{B}_0=\val{s222-b0-co}\ \mathrm{cm^{-1}}$ und
$hc/k_\mathrm{B}=\val{s222-c2}\ \mathrm{cm\,K}$ nach $T$ auf.
```
Reason: Values trail after the verb particle "auf".

### ch22_02_solutions.tex

**F78** · Where: ch22_02_solutions.tex:23–25 · Severity: should-fix · Pattern: B
Now:
```tex
Damit beträgt $I=h/(8\pi^2c\tilde{B}_0)$, mit
$h=\val{s222-ex-h-m}\times10^{\val{s222-ex-h-e}}\ \mathrm{J\,s}$ und
$c\tilde{B}_0=\val{s222-pl-b}\times10^{9}\ \mathrm{s^{-1}}$, den Wert
```
Proposed:
```tex
Mit
$h=\val{s222-ex-h-m}\times10^{\val{s222-ex-h-e}}\ \mathrm{J\,s}$ und
$c\tilde{B}_0=\val{s222-pl-b}\times10^{9}\ \mathrm{s^{-1}}$ hat $I=h/(8\pi^2c\tilde{B}_0)$ damit den Wert
```
Reason: Two given values are inserted between "beträgt" and its object.

**F79** · Where: ch22_02_solutions.tex:59–60 · Severity: suggestion · Pattern: B
Now:
```tex
${}=\SI{\val{s222-p3-xcm}}{\pico\metre}$, vom
Wasserstoffatom aus gemessen, nahe der Mitte der C$\equiv$N-Bindung.
```
Proposed:
```tex
${}=\SI{\val{s222-p3-xcm}}{\pico\metre}$, vom
Wasserstoffatom aus gemessen; der Schwerpunkt liegt nahe der Mitte der C$\equiv$N-Bindung.
```
Reason: Two verbless tails after the result.

**F80** · Where: ch22_02_solutions.tex:117–119 · Severity: suggestion · Pattern: C
Now:
```tex
(c) Die Gerade sagt für den mittleren Punkt \SI{\val{s222-c1-mid}}{\giga\hertz} voraus, höchstens
\SI{\val{s222-c1-midres}}{\mega\hertz} von den gemessenen \SI{\val{s222-c1-y20}}{\giga\hertz} entfernt;
die kleine Abweichung kommt von noch höheren Termen, die die Formel weglässt.
```
Proposed:
```tex
(c) Die Gerade sagt für den mittleren Punkt \SI{\val{s222-c1-mid}}{\giga\hertz} voraus; das liegt höchstens
\SI{\val{s222-c1-midres}}{\mega\hertz} von den gemessenen \SI{\val{s222-c1-y20}}{\giga\hertz} entfernt.
Die kleine Abweichung kommt von noch höheren Termen, die in der Formel fehlen.
```
Reason: Participle tail after "voraus", then "die die".

**F81** · Where: ch22_02_solutions.tex:147–149 · Severity: should-fix · Pattern: B
Now:
```tex
(c) Die Stärke einer Linie hängt von ihrer Frequenz, von der stimulierten Emission und von der Stärke
des Rotationsübergangs selbst, $(J+1)/(2J+1)$, ab, außerdem von der Besetzung ihres unteren Niveaus
(Abbildung~\ref{fig-ch22-rot-co}), und die beiden Linien unterscheiden sich in allen drei Faktoren.
```
Proposed:
```tex
(c) Die Stärke einer Linie hängt außer von der Besetzung ihres unteren Niveaus
(Abbildung~\ref{fig-ch22-rot-co}) auch von ihrer Frequenz, von der stimulierten Emission und von der Stärke
$(J+1)/(2J+1)$ des Rotationsübergangs selbst ab; die beiden Linien unterscheiden sich in allen drei Faktoren.
```
Reason: Formula apposition before "ab", then a tail after it and an ", und" clause (§3c).

### ch22_03.tex

**F82** · Where: ch22_03.tex:11–13 · Severity: should-fix · Pattern: A
Now:
```tex
\val{s223-air-co2p} ppm (Millionstel, $\si{\micro\mole\per\mole}$), etwa ein Molekül von
\val{s223-air-co2-one}, und doch absorbiert diese Spur das Infrarotlicht, das der Erdboden abstrahlt,
und trägt dazu bei, den Planeten warm zu halten.
```
Proposed:
```tex
\val{s223-air-co2p} ppm (Millionstel, $\si{\micro\mole\per\mole}$), also etwa ein Molekül von
\val{s223-air-co2-one}. Doch diese Spur absorbiert das Infrarotlicht, das der Erdboden abstrahlt,
und trägt dazu bei, den Planeten warm zu halten.
```
Reason: The turn of the paragraph ("und doch") is buried after an apposition in a 45-word sentence.

**F83** · Where: ch22_03.tex:20–21 · Severity: should-fix · Pattern: C
Now:
```tex
liefert eine erste Abschätzung der Steifigkeit der
Bindung, die Abschnitt~\ref{sec-ch15-oscillator} in eine Kraftkonstante umgerechnet hat.
```
Proposed:
```tex
liefert eine erste Abschätzung der Steifigkeit der
Bindung; Abschnitt~\ref{sec-ch15-oscillator} hat diese Steifigkeit in eine Kraftkonstante umgerechnet.
```
Reason: "die" can point to "Abschätzung", "Steifigkeit" or "Bindung".

**F84** · Where: ch22_03.tex:23–25 · Severity: should-fix · Pattern: B
Now:
```tex
Bis zu ihrem oberen Ende
verfolgt, liefert die schrumpfende Leiter allein aus dem Spektrum die Energie, die nötig ist, um die
Bindung zu brechen, die Dissoziationsenergie aus Abschnitt~\ref{sec-ch19-pairbond}.
```
Proposed:
```tex
Bis zu ihrem oberen Ende
verfolgt, liefert die schrumpfende Leiter allein aus dem Spektrum die Dissoziationsenergie aus
Abschnitt~\ref{sec-ch19-pairbond}, also die Energie, die nötig ist, um die Bindung zu brechen.
```
Reason: The apposition after an infinitive clause seems to be a second object of "brechen".

**F85** · Where: ch22_03.tex:38–39 · Severity: suggestion · Pattern: B
Now:
```tex
dass sie den Boden der Potentialmulde
beschreibt, bei der Gleichgewichtsbindungslänge.
```
Proposed:
```tex
dass sie den Boden der Potentialmulde
bei der Gleichgewichtsbindungslänge beschreibt.
```
Reason: The qualifier trails after the verb of the "dass" clause.

**F86** · Where: ch22_03.tex:39–41 · Severity: suggestion · Pattern: C
Now:
```tex
Ein Photon, das das Molekül von einem Niveau zum
nächsten hebt, muss die Differenz der beiden Terme tragen, und diese beträgt in diesem Modell für
jede Stufe $\tilde{\nu}_\mathrm{e}$.
```
Proposed:
```tex
Um das Molekül von einem Niveau zum
nächsten zu heben, muss ein Photon die Differenz der beiden Terme tragen; in diesem Modell beträgt diese Differenz für
jede Stufe $\tilde{\nu}_\mathrm{e}$.
```
Reason: "das das Molekül": both neuter, subject and object can swap.

**F87** · Where: ch22_03.tex:50–51 · Severity: suggestion · Pattern: D
Now:
```tex
und das Spektrum erzählt von
Schritten nach oben aus dem tiefsten Niveau.
```
Proposed:
```tex
und das Spektrum zeigt
Schritte nach oben aus dem tiefsten Niveau.
```
Reason: "erzählt von" renders "tells of".

**F88** · Where: ch22_03.tex:53–54 · Severity: suggestion · Pattern: D
Now:
```tex
weil
die Rotation auf der Schwingung mitläuft.
```
Proposed:
```tex
weil
sich die Rotation der Schwingung überlagert.
```
Reason: "auf der Schwingung mitläuft" renders "rides on the vibration".

**F89** · Where: ch22_03.tex:65–66 · Severity: suggestion · Pattern: C
Now:
```tex
wobei $\psi_\mathrm{i}$ und $\psi_\mathrm{f}$ die Oszillatorwellenfunktionen des Anfangs- und des
Endniveaus sind, die reell sind.
```
Proposed:
```tex
wobei die reellen Funktionen $\psi_\mathrm{i}$ und $\psi_\mathrm{f}$ die Oszillatorwellenfunktionen des Anfangs- und des
Endniveaus sind.
```
Reason: "die reell sind" can point to the wavefunctions or to the levels, and "sind, die … sind" is an afterthought.

**F90** · Where: ch22_03.tex:84–86 · Severity: should-fix · Pattern: B
Now:
```tex
so zerfällt das Integral in zwei Terme,
und der erste, $\vect{\mu}_\mathrm{e}\int\psi_\mathrm{f}\psi_\mathrm{i}\,\mathrm{d}x$, verschwindet
immer dann,
```
Proposed:
```tex
so zerfällt das Integral in zwei Terme.
Der erste Term $\vect{\mu}_\mathrm{e}\int\psi_\mathrm{f}\psi_\mathrm{i}\,\mathrm{d}x$ verschwindet
immer dann,
```
Reason: ", und der erste, [formula], verschwindet" in a 45-word sentence with "wenn" and "weil".

**F91** · Where: ch22_03.tex:115–116 · Severity: suggestion · Pattern: E
Now:
```tex
Weiter oben gilt dasselbe,
wegen einer Eigenschaft der Oszillatorwellenfunktionen, die wir ohne Beweis angeben:
```
Proposed:
```tex
Weiter oben gilt dasselbe.
Der Grund ist eine Eigenschaft der Oszillatorwellenfunktionen; wir geben diese Eigenschaft ohne Beweis an:
```
Reason: The reason trails after the statement as a "wegen" tail.

**F92** · Where: ch22_03.tex:134 · Severity: suggestion · Pattern: A
Now:
```tex
die $\Delta v=\pm1$ verbietet, und sowohl die Verschiebung der
```
Proposed:
```tex
die $\Delta v=\pm1$ verbietet. Sowohl die Verschiebung der
```
Reason: A second statement joined with ", und" to a relative clause.

**F93** · Where: ch22_03.tex:150–151 · Severity: suggestion · Pattern: B
Now:
```tex
wobei $D_\mathrm{e}$ die Potentialtiefe ist, $r_\mathrm{e}$ die Gleichgewichtsbindungslänge, und der
Reichweiteparameter $a$ die Breite der Mulde festlegt;
```
Proposed:
```tex
wobei $D_\mathrm{e}$ die Potentialtiefe und $r_\mathrm{e}$ die Gleichgewichtsbindungslänge ist und der
Reichweiteparameter $a$ die Breite der Mulde festlegt;
```
Reason: English serial-comma list with "ist" before the second member; German puts the list before the verb.

**F94** · Where: ch22_03.tex:177–183 · Severity: suggestion · Pattern: B
Now:
```tex
$\Delta\tilde{G}(v+\frac{1}{2})=\tilde{G}(v+1)-\tilde{G}(v)$,
\begin{eqchain}
  \Delta\tilde{G}(v+\tfrac{1}{2})&=\tilde{\nu}_\mathrm{e}\eqbreak
  &\quad-2(v+1)\,x_\mathrm{e}\tilde{\nu}_\mathrm{e},
  \label{eq-ch22-vib-dg}
\end{eqchain}
bezeichnet nach der Mitte $v+\frac{1}{2}$ seiner beiden Niveaus.
```
Proposed:
```tex
$\Delta\tilde{G}(v+\frac{1}{2})=\tilde{G}(v+1)-\tilde{G}(v)$, den wir nach der Mitte $v+\frac{1}{2}$
seiner beiden Niveaus bezeichnen:
\begin{eqchain}
  \Delta\tilde{G}(v+\tfrac{1}{2})&=\tilde{\nu}_\mathrm{e}\eqbreak
  &\quad-2(v+1)\,x_\mathrm{e}\tilde{\nu}_\mathrm{e}.
  \label{eq-ch22-vib-dg}
\end{eqchain}
```
Reason: The participle "bezeichnet nach …" stands alone after the display.

**F95** · Where: ch22_03.tex:191 · Severity: should-fix · Pattern: B
Now:
```tex
bei jeder Stufe um denselben Betrag ab, $2x_\mathrm{e}\tilde{\nu}_\mathrm{e}$.
```
Proposed:
```tex
bei jeder Stufe um denselben Betrag $2x_\mathrm{e}\tilde{\nu}_\mathrm{e}$ ab.
```
Reason: OS's P4 case: the formula names "denselben Betrag" and stands after the verb particle.

**F96** · Where: ch22_03.tex:227–228 · Severity: should-fix · Pattern: B
Now:
```tex
Die Morse-Form legt die Tiefe der Mulde aus den beiden Konstanten fest, über
$D_\mathrm{e}=hc\tilde{\nu}_\mathrm{e}/(4x_\mathrm{e})$.
```
Proposed:
```tex
Über $D_\mathrm{e}=hc\tilde{\nu}_\mathrm{e}/(4x_\mathrm{e})$ legt die Morse-Form die Tiefe der Mulde
aus den beiden Konstanten fest.
```
Reason: "fest, über [formula]" leaves the formula after the verb particle (§3c).

**F97** · Where: ch22_03.tex:233–236 · Severity: should-fix · Pattern: B
Now:
```tex
Addieren wir die Nullpunktsenergie aus allen
Schwingungskonstanten, \SI{\val{s223-hcl-E0-kJ}}{\kilo\joule\per\mole}, also den anharmonischen Wert
gegenüber den harmonischen \SI{\val{s223-hcl-E0h-kJ}}{\kilo\joule\per\mole} aus
Tabelle~\ref{tab-ch15-osc-molecules}, so ergibt sich
```
Proposed:
```tex
Addieren wir die Nullpunktsenergie von \SI{\val{s223-hcl-E0-kJ}}{\kilo\joule\per\mole} aus allen
Schwingungskonstanten (den anharmonischen Wert, gegenüber den harmonischen
\SI{\val{s223-hcl-E0h-kJ}}{\kilo\joule\per\mole} aus Tabelle~\ref{tab-ch15-osc-molecules}), so ergibt sich
```
Reason: Two appositions with values inside a conditional before its main clause.

**F98** · Where: ch22_03.tex:238–239 · Severity: suggestion · Pattern: B
Now:
```tex
Für HF bleibt dieselbe Abschätzung,
\SI{\val{s223-hf-m-kJ}}{\kilo\joule\per\mole}, um \val{s223-hf-m-under}\,\% hinter den
```
Proposed:
```tex
Für HF liefert dieselbe Abschätzung
\SI{\val{s223-hf-m-kJ}}{\kilo\joule\per\mole} und bleibt damit um \val{s223-hf-m-under}\,\% hinter den
```
Reason: Value apposition between subject and the rest of "bleibt … zurück".

**F99** · Where: ch22_03.tex:240–242 · Severity: suggestion · Pattern: E
Now:
```tex
Das
Morse-Potential trifft daher den Boden einer realen Mulde, wo das Spektrum sie abtastet, und ihr
oberes Ende nur grob, in beiden Richtungen.
```
Proposed:
```tex
Das
Morse-Potential trifft daher den Boden einer realen Mulde, wo das Spektrum sie abtastet, ihr
oberes Ende dagegen nur grob, mit Abweichungen in beide Richtungen.
```
Reason: "nur grob, in beiden Richtungen" is an English tail; it means the error goes either way (HCl too deep, HF too shallow).

**F100** · Where: ch22_03.tex:246–247 · Severity: suggestion · Pattern: B
Now:
```tex
beruht auf zwei Näherungen, einem Dipolmoment, das sich proportional zur
Dehnung ändert,
```
Proposed:
```tex
beruht auf zwei Näherungen: einem Dipolmoment, das sich proportional zur
Dehnung ändert,
```
Reason: Dative apposition after the noun; a colon announces the two items.

**F101** · Where: ch22_03.tex:254–257 · Severity: should-fix · Pattern: C
Now:
```tex
Für HCl liegen sie, mit den
kleinen weiteren Termen seines vollständigen Satzes von Konstanten berechnet, bei
\SI{\val{s223-hcl-O}}{\per\centi\metre}, also bei \SI{\val{s223-hcl-O-um}}{\micro\metre} im nahen
Infrarot, und bei \SI{\val{s223-hcl-O2}}{\per\centi\metre}.
```
Proposed:
```tex
Mit den kleinen weiteren Termen aus dem vollständigen Satz von Konstanten berechnet, liegen
sie für HCl bei
\SI{\val{s223-hcl-O}}{\per\centi\metre} (also bei \SI{\val{s223-hcl-O-um}}{\micro\metre} im nahen
Infrarot) und bei \SI{\val{s223-hcl-O2}}{\per\centi\metre}.
```
Reason: Participle insertion between "liegen sie" and "bei", then an apposition between the two values.

**F102** · Where: ch22_03.tex:268–269 · Severity: suggestion · Pattern: B
Now:
```tex
weil das Besetzungsverhältnis aus Abschnitt~\ref{sec-ch22-light},
$\mathrm{e}^{-\val{s223-hcl-F}/\val{s223-kT}}$ ${}=\mathrm{e}^{-\val{s223-p3-x298}}$, auf jedes
```
Proposed:
```tex
weil das Besetzungsverhältnis
$\mathrm{e}^{-\val{s223-hcl-F}/\val{s223-kT}}$ ${}=\mathrm{e}^{-\val{s223-p3-x298}}$ aus Abschnitt~\ref{sec-ch22-light} auf jedes
```
Reason: Formula apposition after the reference; at the noun it needs no commas (§3c).

**F103** · Where: ch22_03.tex:290–293 · Severity: suggestion · Pattern: G
Now:
```tex
\SI{\val{s223-ex-2F}}{\per\centi\metre}, und
Abziehen der Oberschwingung lässt
$2x_\mathrm{e}\tilde{\nu}_\mathrm{e}=(\val{s223-ex-2F}-\val{s223-hcl-O})\ \mathrm{cm^{-1}}$
${}=\SI{\val{s223-ex-diff}}{\per\centi\metre}$ übrig, also ist
```
Proposed:
```tex
\SI{\val{s223-ex-2F}}{\per\centi\metre}. Ziehen wir die
Oberschwingung ab, so bleibt
$2x_\mathrm{e}\tilde{\nu}_\mathrm{e}=(\val{s223-ex-2F}-\val{s223-hcl-O})\ \mathrm{cm^{-1}}$
${}=\SI{\val{s223-ex-diff}}{\per\centi\metre}$; also ist
```
Reason: "lässt … übrig" spans two lines of formula (stil_de §3a), with a nominal subject.

**F104** · Where: ch22_03.tex:302–303 · Severity: suggestion · Pattern: E
Now:
```tex
\val{s223-ex-dwepct}\,\% darunter, in guter
Übereinstimmung.
```
Proposed:
```tex
\val{s223-ex-dwepct}\,\% darunter; das ist eine gute
Übereinstimmung.
```
Reason: Dangling "in guter Übereinstimmung" after the sentence is complete.

**F105** · Where: ch22_03.tex:325–326 · Severity: suggestion · Pattern: B
Now:
```tex
und $\mathrm{N_2}$, mit $x_\mathrm{e}=\val{s223-tab-hcl-xe}$ für HCl gegenüber \val{s223-tab-co-xe}
für CO.
```
Proposed:
```tex
und $\mathrm{N_2}$: Für HCl ist $x_\mathrm{e}=\val{s223-tab-hcl-xe}$, für CO dagegen \val{s223-tab-co-xe}.
```
Reason: "mit"-tail with two values after the comparison.

**F106** · Where: ch22_03.tex:368–371 · Severity: should-fix · Pattern: C
Now:
```tex
Die Steifigkeit einer Bindung liest
man an ihrer harmonischen Wellenzahl ab, die sich grob aus der Grundschwingung ergibt und die die
Oberschwingungen korrigieren, und ihre Tiefe daran, wie die Abstände schrumpfen, nicht daran, wie
stark eine Bande absorbiert.
```
Proposed:
```tex
Die Steifigkeit einer Bindung liest
man an ihrer harmonischen Wellenzahl ab; diese ergibt sich grob aus der Grundschwingung, und die
Oberschwingungen korrigieren den Wert. Die Tiefe der Bindung liest man daran ab, wie die Abstände schrumpfen, nicht daran, wie
stark eine Bande absorbiert.
```
Reason: Two relative clauses ("die … und die die"), then a gapped "ihre Tiefe daran" whose verb "liest … ab" lies 25 words back.

**F107** · Where: ch22_03.tex:386 · Severity: suggestion · Pattern: D
Now:
```tex
und nimmt die Fläche darunter als $D_0/(hc)$
```
Proposed:
```tex
und setzt die Fläche darunter gleich $D_0/(hc)$
```
Reason: "nimmt … als" renders "takes … as".

**F108** · Where: ch22_03.tex:396–397 · Severity: suggestion · Pattern: E
Now:
```tex
Die Punkte liegen nahe an einer Geraden, biegen
aber bei den höchsten $v$ nach unten ab, rechts in Abbildung~\ref{fig-ch22-vib-birge}.
```
Proposed:
```tex
Die Punkte liegen nahe an einer Geraden, biegen
aber bei den höchsten $v$ (rechts in Abbildung~\ref{fig-ch22-vib-birge}) nach unten ab.
```
Reason: Location tail after the verb particle.

**F109** · Where: ch22_03.tex:433–435 · Severity: suggestion · Pattern: B
Now:
```tex
Die Extrapolation bleibt \val{s223-cl-miss}\,\% dahinter
zurück, eine gute Übereinstimmung für eine Gerade durch Abstände, die nur die untersten
\val{s223-cl-reach}\,\% abdecken.
```
Proposed:
```tex
Die Extrapolation bleibt \val{s223-cl-miss}\,\% dahinter
zurück. Für eine Gerade durch Abstände, die nur die untersten \val{s223-cl-reach}\,\% abdecken, ist
das eine gute Übereinstimmung.
```
Reason: Trailing apposition ", eine gute Übereinstimmung für".

**F110** · Where: ch22_03.tex:435–437 · Severity: suggestion · Pattern: G
Now:
```tex
Addieren der Nullpunktsenergie,
$\tilde{G}(0)=\SI{\val{s223-cl-G0}}{\per\centi\metre}$ oder
\SI{\val{s223-cl-E0-kJ}}{\kilo\joule\per\mole}, ergibt nach Gl.~\ref{eq-ch19-pai-de} die
```
Proposed:
```tex
Addieren wir die Nullpunktsenergie
$\tilde{G}(0)=\SI{\val{s223-cl-G0}}{\per\centi\metre}$ oder
\SI{\val{s223-cl-E0-kJ}}{\kilo\joule\per\mole}, so ergibt sich nach Gl.~\ref{eq-ch19-pai-de} die
```
Reason: Nominal subject with a two-value apposition before "ergibt".

**F111** · Where: ch22_03.tex:441–443 · Severity: should-fix · Pattern: A
Now:
```tex
Die Punkte biegen bei den höchsten $v$, rechts in
Abbildung~\ref{fig-ch22-vib-birge}, nach unten ab, unter die verlängerte Gerade, und gleich hinter dem
letzten von ihnen fallen
```
Proposed:
```tex
Bei den höchsten $v$ (rechts in
Abbildung~\ref{fig-ch22-vib-birge}) biegen die Punkte nach unten ab, unter die verlängerte Gerade. Gleich hinter dem
letzten von ihnen fallen
```
Reason: Insertion inside "biegen … ab", a tail after it, and an ", und" clause in one 50-word sentence.

**F112** · Where: ch22_03.tex:456 · Severity: suggestion · Pattern: F
Now:
```tex
Beim Aufstieg von $v=0$ bis zur Grenze steigt das Molekül
```
Proposed:
```tex
Auf dem Weg von $v=0$ bis zur Grenze steigt das Molekül
```
Reason: "Aufstieg … steigt … hinauf": the same stem twice (OS, P5).

**F113** · Where: ch22_03.tex:469–470 · Severity: suggestion · Pattern: C
Now:
```tex
Für die Morse-Niveaus lautet Gl.~\ref{eq-ch22-vib-dg}, mit $v+1=(v+\frac{1}{2})+\frac{1}{2}$
geschrieben,
```
Proposed:
```tex
Schreiben wir $v+1=(v+\frac{1}{2})+\frac{1}{2}$, so lautet Gl.~\ref{eq-ch22-vib-dg} für die
Morse-Niveaus
```
Reason: Participle insertion between the verb and the formula it introduces.

### ch22_03_practice.tex

**F114** · Where: ch22_03_practice.tex:22–23 · Severity: suggestion · Pattern: E
Now:
```tex
Schätzen Sie die Stärke der heißen Bande als Bruchteil der
Grundschwingung ab, bei \SI{\val{s223-T}}{\kelvin} mit
```
Proposed:
```tex
Schätzen Sie die Stärke der heißen Bande als Bruchteil der
Grundschwingung ab: bei \SI{\val{s223-T}}{\kelvin} mit
```
Reason: Two cases trail after the verb particle; a colon marks them as the two parts of the task.

**F115** · Where: ch22_03_practice.tex:36–37 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{-\val{s223-p5-HBr}}{\kilo\joule\per\mole}, mit den Elementen in ihren Referenzzuständen bei null,
und die Konstanten
```
Proposed:
```tex
\SI{-\val{s223-p5-HBr}}{\kilo\joule\per\mole} (die Elemente in ihren Referenzzuständen bei null),
und die Konstanten
```
Reason: "mit"-tail after the values, before an ", und" clause.

**F116** · Where: ch22_03_practice.tex:40–41 · Severity: should-fix · Pattern: B
Now:
```tex
(c) Berechnen Sie die Tiefe der Morse-Mulde,
$hc\tilde{\nu}_\mathrm{e}/(4x_\mathrm{e})$, pro Mol, und vergleichen Sie.}
```
Proposed:
```tex
(c) Berechnen Sie die Tiefe
$hc\tilde{\nu}_\mathrm{e}/(4x_\mathrm{e})$ der Morse-Mulde pro Mol, und vergleichen Sie.}
```
Reason: OS's P4 pattern ("dem Umfang 2πr eines Rings"): the formula names "die Tiefe".

**F117** · Where: ch22_03_practice.tex:50–52 · Severity: suggestion · Pattern: E
Now:
```tex
betragen \val{s223-c1-d0}; \val{s223-c1-d1}; \val{s223-c1-d2};
\val{s223-c1-d3} und \SI{\val{s223-c1-d4}}{\per\centi\metre}, für $v+\frac{1}{2}=\frac{1}{2}$ bis
$\frac{9}{2}$.
```
Proposed:
```tex
betragen für $v+\frac{1}{2}=\frac{1}{2}$ bis $\frac{9}{2}$ der Reihe nach \val{s223-c1-d0}; \val{s223-c1-d1}; \val{s223-c1-d2};
\val{s223-c1-d3} und \SI{\val{s223-c1-d4}}{\per\centi\metre}.
```
Reason: The assignment of the values trails after them.

**F118** · Where: ch22_03_practice.tex:63–68 · Severity: should-fix · Pattern: E
Now:
```tex
(b) Sagen Sie mit den Massen
\val{s223-c2-mh}~u ($\isotope{1}{H}$), \val{s223-c2-md}~u ($\isotope{2}{H}$) und
\val{s223-c2-mcl}~u ($\isotope{35}{Cl}$) und den Konstanten von $\mathrm{H}\isotope{35}{Cl}$,
$\tilde{\nu}_\mathrm{e}=\SI{\val{s223-hcl-we}}{\per\centi\metre}$ und
$x_\mathrm{e}\tilde{\nu}_\mathrm{e}=\SI{\val{s223-hcl-wxe}}{\per\centi\metre}$, die Grundschwingung und
die erste Oberschwingung von $\mathrm{D}\isotope{35}{Cl}$ voraus.
```
Proposed:
```tex
(b) Die Konstanten von $\mathrm{H}\isotope{35}{Cl}$ sind
$\tilde{\nu}_\mathrm{e}=\SI{\val{s223-hcl-we}}{\per\centi\metre}$ und
$x_\mathrm{e}\tilde{\nu}_\mathrm{e}=\SI{\val{s223-hcl-wxe}}{\per\centi\metre}$. Sagen Sie damit und mit den Massen
\val{s223-c2-mh}~u ($\isotope{1}{H}$), \val{s223-c2-md}~u ($\isotope{2}{H}$) und
\val{s223-c2-mcl}~u ($\isotope{35}{Cl}$) die Grundschwingung und
die erste Oberschwingung von $\mathrm{D}\isotope{35}{Cl}$ voraus.
```
Reason: Five values and an apposition (about 40 words) stand between "Sagen Sie" and "voraus".

### ch22_03_solutions.tex

**F119** · Where: ch22_03_solutions.tex:78 · Severity: suggestion · Pattern: C
Now:
```tex
die Morse-Form setzt sie zu einer Tiefe fort, die die reale Mulde nicht hat.
```
Proposed:
```tex
die Morse-Form setzt sie zu einer Tiefe fort, die der realen Mulde fehlt.
```
Reason: "die die": subject and object of "hat" can swap.

### ch22_04.tex

**F120** · Where: ch22_04.tex:6–8 · Severity: suggestion · Pattern: C
Now:
```tex
\keyidea{Die Rotation, die auf einer Schwingung mitläuft, spaltet die Infrarotbande eines zweiatomigen
Moleküls in einen P- und einen R-Zweig auf; die Raman-Streuung, für die die Polarisierbarkeit
maßgeblich ist, zeigt Rotationen und Schwingungen, die die Absorption nicht zeigen kann.}
```
Proposed:
```tex
\keyidea{Die Rotation, die sich einer Schwingung überlagert, spaltet die Infrarotbande eines zweiatomigen
Moleküls in einen P- und einen R-Zweig auf; die Raman-Streuung hängt von der Polarisierbarkeit ab
und zeigt Rotationen und Schwingungen, die in der Absorption nicht zu sehen sind.}
```
Reason: "mitläuft" renders "rides on"; two "die die" in one key idea.

**F121** · Where: ch22_04.tex:11–12 · Severity: suggestion · Pattern: B
Now:
```tex
Jeder Zahn beider Kämme ist doppelt, eine
hohe Linie
```
Proposed:
```tex
Jeder Zahn beider Kämme ist doppelt: eine
hohe Linie
```
Reason: Nominative apposition after a predicate adjective; a colon reads as the explanation.

**F122** · Where: ch22_04.tex:12–13 · Severity: suggestion · Pattern: D
Now:
```tex
weil
die Rotation auf der Schwingung aus Abschnitt~\ref{sec-ch22-vibration} mitläuft.
```
Proposed:
```tex
weil
sich die Rotation der Schwingung aus Abschnitt~\ref{sec-ch22-vibration} überlagert.
```
Reason: "mitläuft" renders "rides on".

**F123** · Where: ch22_04.tex:35–37 · Severity: should-fix · Pattern: B
Now:
```tex
Die Wellenzahl einer Linie ist die Differenz der beiden Summen, und ihr
Schwingungsanteil, $\tilde{\nu}_0=\tilde{G}(1)-\tilde{G}(0)$, ist der \term{Bandenursprung}, wo eine
Linie läge, wenn sich die Rotation nicht änderte.
```
Proposed:
```tex
Die Wellenzahl einer Linie ist die Differenz der beiden Summen. Ihr
Schwingungsanteil $\tilde{\nu}_0=\tilde{G}(1)-\tilde{G}(0)$ ist der \term{Bandenursprung}; dort läge eine
Linie, wenn sich die Rotation nicht änderte.
```
Reason: ", und", a formula apposition and "Bandenursprung, wo" (renders "where") in the sentence that defines the term.

**F124** · Where: ch22_04.tex:64–67 · Severity: should-fix · Pattern: A
Now:
```tex
Die R-Linien lägen bei $\tilde{\nu}_0+2\tilde{B}(J+1)$, denn es ist
$\tilde{B}(J+1)(J+2)-\tilde{B}J(J+1)$ ${}=2\tilde{B}(J+1)$, und die P-Linien bei
$\tilde{\nu}_0-2\tilde{B}J$, jeder Kamm mit dem Abstand $2\tilde{B}$ eines reinen
Rotationsspektrums.
```
Proposed:
```tex
Die R-Linien lägen bei $\tilde{\nu}_0+2\tilde{B}(J+1)$, denn es ist
$\tilde{B}(J+1)(J+2)-\tilde{B}J(J+1)$ ${}=2\tilde{B}(J+1)$. Die P-Linien lägen bei
$\tilde{\nu}_0-2\tilde{B}J$, und jeder Kamm hätte den Abstand $2\tilde{B}$ eines reinen
Rotationsspektrums.
```
Reason: "und die P-Linien bei" gaps the verb across a "denn" clause and first reads as part of it; a verbless tail follows.

**F125** · Where: ch22_04.tex:73–74 · Severity: suggestion · Pattern: B
Now:
```tex
das Produkt aus der Zahl der
Zustände des Niveaus, $2J+1$, und seinem Boltzmann-Faktor.
```
Proposed:
```tex
das Produkt aus der Zahl $2J+1$ der
Zustände des Niveaus und seinem Boltzmann-Faktor.
```
Reason: §3c: the formula names "der Zahl" and stands after the genitive.

**F126** · Where: ch22_04.tex:112–113 · Severity: suggestion · Pattern: B
Now:
```tex
Beide Zweige enthalten den letzten Term, $(\tilde{B}_1-\tilde{B}_0)J^2$, der negativ ist und mit $J$
wächst.
```
Proposed:
```tex
Beide Zweige enthalten den letzten Term $(\tilde{B}_1-\tilde{B}_0)J^2$; er ist negativ und
wächst mit $J$.
```
Reason: Formula apposition followed by a relative clause on it.

**F127** · Where: ch22_04.tex:147 · Severity: suggestion · Pattern: B
Now:
```tex
also im Verhältnis \val{s224-abratio} zu 1, dem Verhältnis der Höhen in jedem Paar.
```
Proposed:
```tex
also im Verhältnis \val{s224-abratio} zu 1; im selben Verhältnis stehen die Höhen in jedem Paar.
```
Reason: Trailing dative apposition with "Verhältnis" twice.

**F128** · Where: ch22_04.tex:191–194 · Severity: should-fix · Pattern: E
Now:
```tex
Gesucht sind aus den ersten Linien der Grundschwingungsbande von $\mathrm{H}\isotope{35}{Cl}$ in
Tabelle~\ref{tab-ch22-ban-lines}, die aus den gemessenen Konstanten berechnet sind, die Werte
$\tilde{B}_0$ und $\tilde{B}_1$ über Kombinationsdifferenzen und danach die Bindungslängen $r_0$ und
$r_1$ des Moleküls in seinen beiden Schwingungsniveaus.
```
Proposed:
```tex
Die ersten Linien der Grundschwingungsbande von $\mathrm{H}\isotope{35}{Cl}$ in
Tabelle~\ref{tab-ch22-ban-lines} sind aus den gemessenen Konstanten berechnet. Gesucht sind aus ihnen
über Kombinationsdifferenzen die Werte $\tilde{B}_0$ und $\tilde{B}_1$ und danach die Bindungslängen $r_0$ und
$r_1$ des Moleküls in seinen beiden Schwingungsniveaus.
```
Reason: Twenty words, including a relative clause, stand between "Gesucht sind" and its subject.

**F129** · Where: ch22_04.tex:209–210 · Severity: suggestion · Pattern: C
Now:
```tex
und $\tilde{B}_0$ stimmt mit dem Wert in der Tabelle aus Abschnitt~\ref{sec-ch22-rotation}
überein, der aus denselben gemessenen Konstanten stammt.
```
Proposed:
```tex
und $\tilde{B}_0$ stimmt mit dem Wert in der Tabelle aus Abschnitt~\ref{sec-ch22-rotation}
überein; beide stammen aus denselben gemessenen Konstanten.
```
Reason: "der" after the verb particle can point to "Wert" or "Abschnitt".

**F130** · Where: ch22_04.tex:217–218 · Severity: should-fix · Pattern: C
Now:
```tex
gegenüber den $\val{s224-b1-reg}\ \mathrm{cm^{-1}}$, die die
gemessenen Konstanten für $v=1$ ergeben.
```
Proposed:
```tex
gegenüber den $\val{s224-b1-reg}\ \mathrm{cm^{-1}}$, die sich aus den
gemessenen Konstanten für $v=1$ ergeben.
```
Reason: "die die": both plural, so values and constants can swap as subject.

**F131** · Where: ch22_04.tex:261–262 · Severity: suggestion · Pattern: B
Now:
```tex
Er sendet dann Licht derselben Frequenz in alle
Richtungen aus, die Rayleigh-Streuung aus Abschnitt~\ref{sec-ch22-light}.
```
Proposed:
```tex
Er sendet dann Licht derselben Frequenz in alle
Richtungen aus; das ist die Rayleigh-Streuung aus Abschnitt~\ref{sec-ch22-light}.
```
Reason: Trailing apposition after the verb particle.

**F132** · Where: ch22_04.tex:292–294 · Severity: should-fix · Pattern: C
Now:
```tex
Für einen grünen Laser bei \SI{\val{s224-lam-g}}{\nano\metre},
eine verbreitete Wahl mit der Wellenzahl \val{s224-nu-g}~$\mathrm{cm^{-1}}$, begünstigt er die
Anti-Stokes-Linie um etwa den Faktor \val{s224-n2-ff}, was das Besetzungsverhältnis kaum ausgleicht.
```
Proposed:
```tex
Für einen grünen Laser bei \SI{\val{s224-lam-g}}{\nano\metre}
(eine verbreitete Wahl mit der Wellenzahl \val{s224-nu-g}~$\mathrm{cm^{-1}}$) begünstigt dieser Frequenzfaktor die
Anti-Stokes-Linie um etwa den Faktor \val{s224-n2-ff}; das gleicht das Besetzungsverhältnis kaum aus.
```
Reason: "er" now points to the nearer "Laser", not to the factor of the previous sentence.

**F133** · Where: ch22_04.tex:303–304 · Severity: should-fix · Pattern: B
Now:
```tex
in beiden Fällen um
die Grundschwingung von $\mathrm{O_2}$ verschoben, $\val{s224-o2-fund}\ \mathrm{cm^{-1}}$.
```
Proposed:
```tex
in beiden Fällen um
die Grundschwingung $\val{s224-o2-fund}\ \mathrm{cm^{-1}}$ von $\mathrm{O_2}$ verschoben.
```
Reason: OS's P4 pattern: the value names "die Grundschwingung" and stands after the participle.

**F134** · Where: ch22_04.tex:305–306 · Severity: should-fix · Pattern: C
Now:
```tex
bei Wellenlängen, die die eigenen Niveaus des
Moleküls festlegen, gleich welcher Laser.
```
Proposed:
```tex
bei Wellenlängen, die durch die eigenen Niveaus des
Moleküls festgelegt sind, gleich welcher Laser.
```
Reason: "die die": both plural, so wavelengths and levels can swap as subject.

**F135** · Where: ch22_04.tex:306–308 · Severity: should-fix · Pattern: C
Now:
```tex
Eine Raman-Linie ist demnach kein Licht, das das Molekül
speichert und wieder aussendet, sondern Licht, dessen Wellenzahl das Molekül um eine seiner eigenen
Stufen verschiebt.
```
Proposed:
```tex
Eine Raman-Linie ist demnach kein Licht, das vom Molekül
gespeichert und wieder ausgesandt wird, sondern Licht, dessen Wellenzahl vom Molekül um eine seiner eigenen
Stufen verschoben wird.
```
Reason: In both relative clauses subject and object can swap ("das das Molekül", "dessen Wellenzahl das Molekül … verschiebt").

**F136** · Where: ch22_04.tex:315–316 · Severity: suggestion · Pattern: C
Now:
```tex
die
Polarisierbarkeit, die ein festes Feld vorfindet,
```
Proposed:
```tex
die
Polarisierbarkeit, auf die ein festes Feld trifft,
```
Reason: Subject and object of "vorfindet" can swap.

**F137** · Where: ch22_04.tex:324–325 · Severity: should-fix · Pattern: B
Now:
```tex
ändert sich die Rotationsquantenzahl demnach um zwei, $\Delta J=\pm2$, oder gar nicht,
$\Delta J=0$, was die Rayleigh-Linie ergibt.
```
Proposed:
```tex
ändert sich die Rotationsquantenzahl demnach um zwei ($\Delta J=\pm2$) oder gar nicht
($\Delta J=0$); der zweite Fall ergibt die Rayleigh-Linie.
```
Reason: Two comma appositions, and "was" seems to refer to the whole rule.

**F138** · Where: ch22_04.tex:357–359 · Severity: suggestion · Pattern: D
Now:
```tex
so nehmen wir die
Stokes-Linien von $J=0$ und $J=\val{s224-n2-jread}$, bei Raman-Verschiebungen von $\val{s224-n2-s0}$
und $\val{s224-n2-s10}\ \mathrm{cm^{-1}}$.
```
Proposed:
```tex
so wählen wir die
Stokes-Linien von $J=0$ und $J=\val{s224-n2-jread}$ mit den Raman-Verschiebungen $\val{s224-n2-s0}$
und $\val{s224-n2-s10}\ \mathrm{cm^{-1}}$.
```
Reason: "nehmen wir" renders "we take"; the values trail with "bei".

**F139** · Where: ch22_04.tex:385–386 · Severity: suggestion · Pattern: A
Now:
```tex
Die Polarisierbarkeit verknüpft zwei Komponenten des Feldes, und in der Sprache der
Symmetrie macht dies eine Schwingung Raman-aktiv, wenn
```
Proposed:
```tex
Die Polarisierbarkeit verknüpft zwei Komponenten des Feldes. In der Sprache der
Symmetrie ist eine Schwingung deshalb Raman-aktiv, wenn
```
Reason: ", und … macht dies" renders "and … this makes".

**F140** · Where: ch22_04.tex:395–399 · Severity: should-fix · Pattern: A
Now:
```tex
Kerne tragen einen Spin, wie
Elektronen (Abschnitt~\ref{sec-ch17-spin}), und ein $\isotope{14}{N}$-Kern hat die Spinquantenzahl
\val{s224-spin-n} mit \val{s224-ns-per-w} Spinzuständen, deren Projektionen auf eine Achse in
Einheiten von $\hbar$ die Werte $+1$, 0 und $-1$ haben, wie bei jedem Drehimpuls mit der Quantenzahl
\val{s224-spin-n} (Abschnitt~\ref{sec-ch16-angmom}).
```
Proposed:
```tex
Kerne tragen wie
Elektronen (Abschnitt~\ref{sec-ch17-spin}) einen Spin. Ein $\isotope{14}{N}$-Kern hat die Spinquantenzahl
\val{s224-spin-n} mit \val{s224-ns-per-w} Spinzuständen; wie bei jedem Drehimpuls mit der Quantenzahl
\val{s224-spin-n} (Abschnitt~\ref{sec-ch16-angmom}) haben ihre Projektionen auf eine Achse in
Einheiten von $\hbar$ die Werte $+1$, 0 und $-1$.
```
Reason: Trailing "wie Elektronen", ", und", a relative clause and a second "wie" tail in one 50-word sentence.

**F141** · Where: ch22_04.tex:400–401 · Severity: suggestion · Pattern: C
Now:
```tex
und die Gewichte der Niveaus, die sich
daraus ergeben, heißen \term{Kernspinstatistik}.
```
Proposed:
```tex
und die daraus folgenden Gewichte
der Niveaus heißen \term{Kernspinstatistik}.
```
Reason: "die" can point to "Gewichte" or "Niveaus".

**F142** · Where: ch22_04.tex:410–411 · Severity: suggestion · Pattern: C
Now:
```tex
die ihr Vorzeichen behält,
wenn man sie vertauscht
```
Proposed:
```tex
die ihr Vorzeichen behält,
wenn man die Teilchen vertauscht
```
Reason: "sie" can be read as the wavefunction.

### ch22_04_practice.tex

**F143** · Where: ch22_04_practice.tex:13–15 · Severity: suggestion · Pattern: E
Now:
```tex
(a) Bestimmen Sie aus den Linien $\operatorname{R}(1)$ und
$\operatorname{P}(1)$ dieses Moleküls in Tabelle~\ref{tab-ch22-ban-lines}, die aus den gemessenen
Konstanten berechnet sind, seine Rotationskonstante $\tilde{B}_1$ über eine Kombinationsdifferenz.
```
Proposed:
```tex
(a) Bestimmen Sie über eine Kombinationsdifferenz aus den Linien $\operatorname{R}(1)$ und
$\operatorname{P}(1)$ dieses Moleküls seine Rotationskonstante $\tilde{B}_1$; die Linien in
Tabelle~\ref{tab-ch22-ban-lines} sind aus den gemessenen Konstanten berechnet.
```
Reason: A relative clause separates source and object; the method trails at the end.

**F144** · Where: ch22_04_practice.tex:34–35 · Severity: should-fix · Pattern: C
Now:
```tex
weist das Licht nach, das Stickstoff mit seiner Schwingungs-Raman-Verschiebung,
$\val{s224-n2-fund}\ \mathrm{cm^{-1}}$, zurückstreut.
```
Proposed:
```tex
weist das Licht nach, das von Stickstoff mit seiner Schwingungs-Raman-Verschiebung von
$\val{s224-n2-fund}\ \mathrm{cm^{-1}}$ zurückgestreut wird.
```
Reason: "das Stickstoff … zurückstreut": without an article, subject and object can swap; plus a value apposition.

**F145** · Where: ch22_04_practice.tex:63 · Severity: suggestion · Pattern: C
Now:
```tex
als Thermometer dienen, das das Gas nie berührt.
```
Proposed:
```tex
als Thermometer dienen, ohne das Gas je zu berühren.
```
Reason: "das das Gas": subject and object can swap.

**F146** · Where: ch22_04_practice.tex:63–65 · Severity: should-fix · Pattern: E
Now:
```tex
Nehmen Sie an, dass das
Intensitätsverhältnis der Anti-Stokes- zur Stokes-Linie, nachdem der Faktor der gestreuten Frequenz
herausgerechnet ist, \val{s224-c2-ratio} beträgt, ein zur Veranschaulichung gewählter Wert.
```
Proposed:
```tex
Nehmen Sie an, dass das
Intensitätsverhältnis der Anti-Stokes- zur Stokes-Linie \val{s224-c2-ratio} beträgt, nachdem der Faktor der gestreuten Frequenz
herausgerechnet ist (ein zur Veranschaulichung gewählter Wert).
```
Reason: A temporal clause splits subject and verb, and a nominative apposition trails.

**F147** · Where: ch22_04_practice.tex:67–68 · Severity: should-fix · Pattern: C
Now:
```tex
das Besetzungsverhältnis, das das korrigierte
Intensitätsverhältnis misst.
```
Proposed:
```tex
das Besetzungsverhältnis, gemessen über das korrigierte
Intensitätsverhältnis.
```
Reason: "das das": both neuter, so the two ratios can swap as subject.

**F148** · Where: ch22_04_practice.tex:68–69 · Severity: suggestion · Pattern: B
Now:
```tex
(b) Berechnen Sie $T$ mit der Raman-Verschiebung von $\mathrm{N_2}$ aus
\ref{prc-ch22-ban-lidar}, $\val{s224-n2-fund}\ \mathrm{cm^{-1}}$, und
```
Proposed:
```tex
(b) Berechnen Sie $T$ mit der Raman-Verschiebung $\val{s224-n2-fund}\ \mathrm{cm^{-1}}$ von $\mathrm{N_2}$ aus
\ref{prc-ch22-ban-lidar} und
```
Reason: §3c: the value names "der Raman-Verschiebung" and stands after a reference.

**F149** · Where: ch22_04_practice.tex:81–82 · Severity: suggestion · Pattern: E
Now:
```tex
und bestimmen Sie, welche Niveaus, die mit geradem oder die mit ungeradem $J$, das größere
Gewicht haben und in welchem Verhältnis.}
```
Proposed:
```tex
und bestimmen Sie, welche Niveaus das größere Gewicht haben (die mit geradem oder die mit
ungeradem $J$) und in welchem Verhältnis.}
```
Reason: Apposition between "welche Niveaus" and its verb.

### ch22_05.tex

**F150** · Where: ch22_05.tex:7 · Severity: suggestion · Pattern: D
Now:
```tex
können, und warum $\mathrm{CO_2}$ den Planeten erwärmt.}
```
Proposed:
```tex
können, und sie erklärt, warum $\mathrm{CO_2}$ den Planeten erwärmt.}
```
Reason: "entscheidet …, warum" renders "decides … why"; a symmetry explains why.

**F151** · Where: ch22_05.tex:12–13 · Severity: suggestion · Pattern: B
Now:
```tex
lässt diese Valenzschwingung das Molekül so symmetrisch wie
zuvor, in keinem Augenblick mit Dipolmoment.
```
Proposed:
```tex
lässt diese Valenzschwingung das Molekül so symmetrisch wie
zuvor; in keinem Augenblick hat es ein Dipolmoment.
```
Reason: Verbless trailing tail.

**F152** · Where: ch22_05.tex:23–24 · Severity: suggestion · Pattern: A
Now:
```tex
und streut Raman-Licht, wenn es die Polarisierbarkeit ändert, und seine Symmetrie entscheidet
beides.
```
Proposed:
```tex
und streut Raman-Licht, wenn es die Polarisierbarkeit ändert. Über beides entscheidet
seine Symmetrie.
```
Reason: Third ", und" in one sentence.

**F153** · Where: ch22_05.tex:27–28 · Severity: suggestion · Pattern: D
Now:
```tex
und dieses Zusammentreffen ist die Spektroskopie hinter dem
Treibhauseffekt.
```
Proposed:
```tex
und dieses Zusammentreffen ist der spektroskopische Kern des
Treibhauseffekts.
```
Reason: "die Spektroskopie hinter dem Treibhauseffekt" renders "the spectroscopy behind".

**F154** · Where: ch22_05.tex:35–36 · Severity: suggestion · Pattern: B
Now:
```tex
verwendet denselben Namen für
etwas anderes, die intensiven Variablen,
```
Proposed:
```tex
verwendet denselben Namen für
etwas anderes: die intensiven Variablen,
```
Reason: Apposition after "etwas anderes"; a colon announces it.

**F155** · Where: ch22_05.tex:37–39 · Severity: should-fix · Pattern: A
Now:
```tex
verschieben drei der $3N$
das ganze Molekül und drei drehen es, was keine Bindungslänge und keinen Winkel ändert, und die
übrigen sind die Normalschwingungen des Moleküls.
```
Proposed:
```tex
verschieben drei der $3N$
das ganze Molekül, und drei drehen es; beides ändert keine Bindungslänge und keinen Winkel. Die
übrigen sind die Normalschwingungen des Moleküls.
```
Reason: "…, was …, und die übrigen sind": the main point (the normal modes) comes last in a chain.

**F156** · Where: ch22_05.tex:64–66 · Severity: suggestion · Pattern: C
Now:
```tex
Die drei Normalschwingungen des Wassers stehen in der linken Spalte von
Abbildung~\ref{fig-ch22-nor-modes}, gezeichnet aus Auslenkungen der Atome, die mit Psi4 auf dem
Niveau B3LYP/$\mathord{\text{cc-pVTZ}}$ aus Abschnitt~\ref{sec-ch20-correlation} berechnet sind.
```
Proposed:
```tex
Die drei Normalschwingungen des Wassers stehen in der linken Spalte von
Abbildung~\ref{fig-ch22-nor-modes}. Gezeichnet sind die mit Psi4 auf dem
Niveau B3LYP/$\mathord{\text{cc-pVTZ}}$ aus Abschnitt~\ref{sec-ch20-correlation} berechneten Auslenkungen der Atome.
```
Reason: Participle tail after the figure reference, and "die" can point to "Auslenkungen" or "Atome".

**F157** · Where: ch22_05.tex:71–72 · Severity: suggestion · Pattern: B
Now:
```tex
Wir behalten die Nummern der Spektroskopiker aus Abschnitt~\ref{sec-ch20-correlation} bei,
$\tilde{\nu}_1$ für
```
Proposed:
```tex
Wir behalten die Nummern der Spektroskopiker aus Abschnitt~\ref{sec-ch20-correlation} bei:
$\tilde{\nu}_1$ für
```
Reason: The list after the verb particle needs a colon to be read as the content of "Nummern".

**F158** · Where: ch22_05.tex:110–111 · Severity: suggestion · Pattern: C
Now:
```tex
es hat also $3N-5=\val{s225-n-co2}$ Normalschwingungen, die die rechte
Spalte von Abbildung~\ref{fig-ch22-nor-modes} zeigt.
```
Proposed:
```tex
es hat also $3N-5=\val{s225-n-co2}$ Normalschwingungen; die rechte
Spalte von Abbildung~\ref{fig-ch22-nor-modes} zeigt sie.
```
Reason: "die die" (OS, P3).

**F159** · Where: ch22_05.tex:115–116 · Severity: suggestion · Pattern: B
Now:
```tex
weit, wie sich jedes Sauerstoffatom in die Gegenrichtung bewegt, im Verhältnis der doppelten
Sauerstoffmasse zur Kohlenstoffmasse, das den Schwerpunkt festhält.
```
Proposed:
```tex
weit, wie sich jedes Sauerstoffatom in die Gegenrichtung bewegt. Dieses Verhältnis der doppelten
Sauerstoffmasse zur Kohlenstoffmasse hält den Schwerpunkt fest.
```
Reason: Prepositional tail with a relative clause after the comparison.

**F160** · Where: ch22_05.tex:130–131 · Severity: suggestion · Pattern: B
Now:
```tex
die Schwingung ist also g, die Bezeichnung aus
Abschnitt~\ref{sec-ch19-diatomics} für ein Muster, das bei der Inversion gerade ist.
```
Proposed:
```tex
die Schwingung ist also g (die Bezeichnung aus
Abschnitt~\ref{sec-ch19-diatomics} für ein Muster, das bei der Inversion gerade ist).
```
Reason: Trailing apposition after a one-letter predicate.

**F161** · Where: ch22_05.tex:150–152 · Severity: suggestion · Pattern: F
Now:
```tex
erlaubt, wenn ihre Schwingung zum Symmetrietyp einer der Koordinaten $x$, $y$ oder $z$ gehört, weil
die Symmetrie dann zulässt, dass das Übergangsdipolmoment von null verschieden ist. Im Raman-Spektrum
ist sie erlaubt, wenn ihre Schwingung zum Symmetrietyp
```
Proposed:
```tex
erlaubt, wenn die zugehörige Normalschwingung zum Symmetrietyp einer der Koordinaten $x$, $y$ oder $z$ gehört, weil
die Symmetrie dann zulässt, dass das Übergangsdipolmoment von null verschieden ist. Im Raman-Spektrum
ist sie erlaubt, wenn die zugehörige Normalschwingung zum Symmetrietyp
```
Reason: "Grundschwingung … ihre Schwingung" repeats the stem; the English distinguishes the transition from its mode.

**F162** · Where: ch22_05.tex:183–184 · Severity: should-fix · Pattern: B
Now:
```tex
nahe beim Doppelten der Wellenzahl der Deformationsschwingung liegt,
$2\times\SI{\val{s225-co2-2}}{\per\centi\metre}=\SI{\val{s225-2bend}}{\per\centi\metre}$, sodass die
```
Proposed:
```tex
nahe beim Doppelten der Wellenzahl der Deformationsschwingung
($2\times\SI{\val{s225-co2-2}}{\per\centi\metre}=\SI{\val{s225-2bend}}{\per\centi\metre}$) liegt, sodass die
```
Reason: §3c: the formula identifies "dem Doppelten" but stands after the verb.

**F163** · Where: ch22_05.tex:240 · Severity: should-fix · Pattern: B
Now:
```tex
nur \val{s225-mu-oh-pct}\,\% unter der Masse des Wasserstoffatoms, $\val{s225-mh}\ \mathrm{u}$.
```
Proposed:
```tex
nur \val{s225-mu-oh-pct}\,\% unter der Masse $\val{s225-mh}\ \mathrm{u}$ des Wasserstoffatoms.
```
Reason: OS's P4 pattern: the value names "der Masse" and stands after the genitive.

**F164** · Where: ch22_05.tex:270–272 · Severity: suggestion · Pattern: B
Now:
```tex
Eine Gruppenfrequenz ist eher ein Bereich als eine einzelne Zahl, breiter,
als die wenigen Moleküle der Tabelle~\ref{tab-ch22-nor-groups} zeigen, und die Lage innerhalb des
Bereichs gibt Hinweise auf die Nachbarn.
```
Proposed:
```tex
Eine Gruppenfrequenz ist eher ein Bereich als eine einzelne Zahl, und dieser Bereich ist breiter,
als die wenigen Moleküle der Tabelle~\ref{tab-ch22-nor-groups} zeigen; die Lage innerhalb des
Bereichs gibt Hinweise auf die Nachbarn.
```
Reason: Verbless comparative tail, then ", und".

**F165** · Where: ch22_05.tex:282–285 · Severity: should-fix · Pattern: G
Now:
```tex
Die höchsten Banden werden dann den nächstgelegenen
Gruppenfrequenzen aus Tabelle~\ref{tab-ch22-nor-groups} zugeordnet, unter Berücksichtigung der kleinen
Verschiebungen, die benachbarte Gruppen verursachen, und die vielen Banden bei niedrigen Wellenzahlen
bleiben unzugeordnet.
```
Proposed:
```tex
Die höchsten Banden werden dann den nächstgelegenen
Gruppenfrequenzen aus Tabelle~\ref{tab-ch22-nor-groups} zugeordnet; dabei sind die kleinen
Verschiebungen durch benachbarte Gruppen zu berücksichtigen. Die vielen Banden bei niedrigen Wellenzahlen
bleiben unzugeordnet.
```
Reason: Nominal "unter Berücksichtigung" tail, a relative clause whose subject and object can swap, then ", und".

**F166** · Where: ch22_05.tex:296–297 · Severity: suggestion · Pattern: B
Now:
```tex
ist die C=O-Valenzschwingung,
\SI{\val{s225-ex-co-d1}}{\per\centi\metre} über der des Formaldehyds und
```
Proposed:
```tex
ist die C=O-Valenzschwingung; sie liegt
\SI{\val{s225-ex-co-d1}}{\per\centi\metre} über der des Formaldehyds und
```
Reason: Verbless tail with two values.

**F167** · Where: ch22_05.tex:326 · Severity: suggestion · Pattern: D
Now:
```tex
Die beiden C=O-Bindungen des Kohlenstoffdioxids geben keine zwei Banden
```
Proposed:
```tex
Die beiden C=O-Bindungen des Kohlenstoffdioxids liefern keine zwei Banden
```
Reason: "geben" renders "give".

**F168** · Where: ch22_05.tex:338–340 · Severity: should-fix · Pattern: B
Now:
```tex
Wasserdampf absorbiert unter
anderem in der Bande seiner Deformationsschwingung, \SI{\val{s225-h2o-2}}{\per\centi\metre}, und
Methan,
```
Proposed:
```tex
Wasserdampf absorbiert unter
anderem in der Bande seiner Deformationsschwingung bei \SI{\val{s225-h2o-2}}{\per\centi\metre};
Methan,
```
Reason: "Deformationsschwingung, [value], und Methan" first reads as a list of what water absorbs.

**F169** · Where: ch22_05.tex:344–346 · Severity: suggestion · Pattern: A
Now:
```tex
strahlt nahezu
wie ein schwarzer Körper, und ihre Emission pro Wellenzahleinheit hat ihr Maximum im Infraroten,
nahe \SI{\val{s225-pk-wn}}{\per\centi\metre}, bei einer Wellenlänge von
```
Proposed:
```tex
strahlt nahezu
wie ein schwarzer Körper. Ihre Emission pro Wellenzahleinheit hat ihr Maximum im Infraroten
nahe \SI{\val{s225-pk-wn}}{\per\centi\metre}, also bei einer Wellenlänge von
```
Reason: ", und" chain ending in two appositions.

**F170** · Where: ch22_05.tex:348–349 · Severity: suggestion · Pattern: C
Now:
```tex
Pro Wellenzahleinheit ist die Leistung, die
die Oberfläche abstrahlt, proportional zu
```
Proposed:
```tex
Pro Wellenzahleinheit ist die von der Oberfläche
abgestrahlte Leistung proportional zu
```
Reason: "die die Oberfläche": subject and object can swap.

**F171** · Where: ch22_05.tex:363–364 · Severity: should-fix · Pattern: C
Now:
```tex
Bei der antisymmetrischen Valenzschwingung,
\SI{\val{s225-co2-3}}{\per\centi\metre}, strahlt sie nur \val{s225-as-frac}\,\% ab.
```
Proposed:
```tex
Bei der antisymmetrischen Valenzschwingung
(\SI{\val{s225-co2-3}}{\per\centi\metre}) strahlt die Oberfläche nur \val{s225-as-frac}\,\% ab.
```
Reason: "sie" first points to the subject of the previous sentence, the bending mode.

**F172** · Where: ch22_05.tex:384–385 · Severity: should-fix · Pattern: A
Now:
```tex
wo nur noch wenig Luft darüber liegt, die es
absorbieren könnte, und diese Luft ist kalt,
```
Proposed:
```tex
wo nur noch wenig Luft darüber liegt, die es
absorbieren könnte. Diese Luft ist kalt,
```
Reason: Main clause chained after a "wo" and a relative clause; the reader expects the "und" to continue the relative clause.

**F173** · Where: ch22_05.tex:398 · Severity: should-fix · Pattern: B
Now:
```tex
Anstiegs wird als effektiver Strahlungsantrieb angegeben, die zusätzliche Leistung pro Quadratmeter,
```
Proposed:
```tex
Anstiegs wird als effektiver Strahlungsantrieb angegeben; das ist die zusätzliche Leistung pro Quadratmeter,
```
Reason: The definition of the new term trails after the verb as a nominative apposition.

**F174** · Where: ch22_05.tex:401–402 · Severity: suggestion · Pattern: C
Now:
```tex
etwa \val{s225-ip-share}\,\% der
\SI{\val{s225-ip-sun}}{\watt\per\square\metre} Sonnenlicht, die die Erde im Mittel absorbiert.
```
Proposed:
```tex
etwa \val{s225-ip-share}\,\% der von der Erde im Mittel absorbierten
\SI{\val{s225-ip-sun}}{\watt\per\square\metre} Sonnenlicht.
```
Reason: "die die Erde": subject and object can swap.

**F175** · Where: ch22_05.tex:403 · Severity: suggestion · Pattern: F
Now:
```tex
Anteil wirkt klein, doch er wirkt im Mittel
```
Proposed:
```tex
Anteil scheint klein, doch er wirkt im Mittel
```
Reason: "wirkt … wirkt" in one sentence (OS, P5).

### ch22_05_practice.tex

**F176** · Where: ch22_05_practice.tex:12–13 · Severity: suggestion · Pattern: B
Now:
```tex
Carbonylsulfid, OCS, ist linear wie Kohlenstoffdioxid, mit dem
Kohlenstoffatom in der Mitte, aber seine beiden Enden sind verschieden.
```
Proposed:
```tex
Carbonylsulfid (OCS) ist wie Kohlenstoffdioxid linear und hat das
Kohlenstoffatom in der Mitte, aber seine beiden Enden sind verschieden.
```
Reason: "mit"-tail after the predicate.

**F177** · Where: ch22_05_practice.tex:23–26 · Severity: should-fix · Pattern: B
Now:
```tex
Schätzen Sie mit den reduzierten Massen aus dem Text, $\val{s225-mu-oh}\ \mathrm{u}$ für \mbox{O--H}
und $\val{s225-mu-od}\ \mathrm{u}$ für \mbox{O--D}, die beiden Valenzgrundschwingungen von
$\mathrm{D_2O}$ aus denen des Wassers ab, \val{s225-h2o-1} und
\SI{\val{s225-h2o-3}}{\per\centi\metre}.
```
Proposed:
```tex
Schätzen Sie mit den reduzierten Massen aus dem Text ($\val{s225-mu-oh}\ \mathrm{u}$ für \mbox{O--H}
und $\val{s225-mu-od}\ \mathrm{u}$ für \mbox{O--D}) die beiden Valenzgrundschwingungen von
$\mathrm{D_2O}$ aus denen des Wassers (\val{s225-h2o-1} und
\SI{\val{s225-h2o-3}}{\per\centi\metre}) ab.
```
Reason: The water values trail after the particle "ab" (§3c), and a second apposition sits in the midfield.

**F178** · Where: ch22_05_practice.tex:37–38 · Severity: suggestion · Pattern: B
Now:
```tex
Valenzschwingungen Infrarotlicht (Abschnitt~\ref{sec-ch22-vibration}), mit Grundschwingungen bei
\val{s225-p5g-co} und \SI{\val{s225-p5g-hcl}}{\per\centi\metre}.
```
Proposed:
```tex
Valenzschwingungen Infrarotlicht (Abschnitt~\ref{sec-ch22-vibration}); ihre Grundschwingungen liegen bei
\val{s225-p5g-co} und \SI{\val{s225-p5g-hcl}}{\per\centi\metre}.
```
Reason: "mit"-tail with two values after the reference.

**F179** · Where: ch22_05_practice.tex:44–46 · Severity: suggestion · Pattern: B
Now:
```tex
mit dem Wienschen Verschiebungsgesetz, $b=\val{s225-p5-b}\ \mathrm{mm\,K}$, und
pro Wellenzahleinheit aus $\tilde{\nu}_\mathrm{max}=\val{s225-x3}\,k_\mathrm{B}T/(hc)$, mit
$hc/k_\mathrm{B}=\val{s225-c2rad}\ \mathrm{cm\,K}$.
```
Proposed:
```tex
mit dem Wienschen Verschiebungsgesetz ($b=\val{s225-p5-b}\ \mathrm{mm\,K}$) und
pro Wellenzahleinheit aus $\tilde{\nu}_\mathrm{max}=\val{s225-x3}\,k_\mathrm{B}T/(hc)$ mit
$hc/k_\mathrm{B}=\val{s225-c2rad}\ \mathrm{cm\,K}$.
```
Reason: Comma appositions and a comma "mit" tail make the two methods hard to separate.

**F180** · Where: ch22_05_practice.tex:52–56 · Severity: suggestion · Pattern: B
Now:
```tex
(a) Bestimmen Sie bei der antisymmetrischen
Valenzschwingung des Kohlenstoffdioxids, \SI{\val{s225-co2-3}}{\per\centi\metre}, das Verhältnis der
Emission eines schwarzen Körpers bei \SI{\val{s225-Thigh}}{\kelvin} zu der eines schwarzen Körpers
bei \SI{\val{s225-Tsurf}}{\kelvin}, und vergleichen Sie es mit dem Verhältnis \val{s225-ratio-bend}
bei der Deformationsschwingung, \SI{\val{s225-co2-2}}{\per\centi\metre}.
```
Proposed:
```tex
(a) Bestimmen Sie bei der antisymmetrischen
Valenzschwingung des Kohlenstoffdioxids (\SI{\val{s225-co2-3}}{\per\centi\metre}) das Verhältnis der
Emission eines schwarzen Körpers bei \SI{\val{s225-Thigh}}{\kelvin} zu der eines schwarzen Körpers
bei \SI{\val{s225-Tsurf}}{\kelvin}, und vergleichen Sie es mit dem Verhältnis \val{s225-ratio-bend}
bei der Deformationsschwingung (\SI{\val{s225-co2-2}}{\per\centi\metre}).
```
Reason: Wavenumber appositions after the genitive and at the end of the item; parentheses mark them as labels.

**F181** · Where: ch22_05_practice.tex:60 · Severity: suggestion · Pattern: D
Now:
```tex
die Wirkung des Kohlenstoffdioxids auf das Infrarotlicht trägt, das die Erde verlässt.}
```
Proposed:
```tex
die Wirkung des Kohlenstoffdioxids auf das Infrarotlicht ausmacht, das die Erde verlässt.}
```
Reason: "trägt" renders "carries the effect".

### ch22_05_solutions.tex

**F182** · Where: ch22_05_solutions.tex:26–28 · Severity: suggestion · Pattern: C
Now:
```tex
Die symmetrische Valenzschwingung, nahe \SI{\val{s225-co2-1}}{\per\centi\metre} und als
das Paar von Raman-Banden aus Abschnitt~\ref{sec-ch22-normalmodes} zu sehen, ist nur im
Raman-Spektrum erlaubt,
```
Proposed:
```tex
Die symmetrische Valenzschwingung nahe \SI{\val{s225-co2-1}}{\per\centi\metre} ist nur im
Raman-Spektrum erlaubt (dort erscheint sie als das Paar von Raman-Banden aus
Abschnitt~\ref{sec-ch22-normalmodes}),
```
Reason: A 17-word insertion between subject and verb.

**F183** · Where: ch22_05_solutions.tex:62–64 · Severity: suggestion · Pattern: B
Now:
```tex
sind \mbox{C--H}-Valenzschwingungen, tiefer als die der
Kohlenwasserstoffe in der Tabelle, eine Erinnerung daran, dass sich eine Gruppenbande mit ihren
Nachbarn verschiebt.
```
Proposed:
```tex
sind \mbox{C--H}-Valenzschwingungen. Sie liegen tiefer als die der
Kohlenwasserstoffe in der Tabelle und erinnern daran, dass sich eine Gruppenbande mit ihren
Nachbarn verschiebt.
```
Reason: Two trailing appositions after the predicate.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 9 | 15 | 24 |
| B trailing appositions, formulas or values misplaced (§3c) | 21 | 49 | 70 |
| C nested relatives, participle chains, ambiguous relative pronouns | 17 | 25 | 42 |
| D calques | 0 | 12 | 12 |
| E English information order | 4 | 19 | 23 |
| F same stem twice | 0 | 3 | 3 |
| G nominal style | 3 | 6 | 9 |
| **Total** | **54** | **129** | **183** |

Paragraphs: 287 units (prose blocks of the five sections and the opener, captions, tables and boxes as
blocks, and each practice item and solution counted once; counted by script). 48 contain at least one
should-fix: **16.7 %**. With suggestions, 135 units (47.0 %) carry a flag.

Not flagged on purpose: short "die die" and "das das" relatives whose verb number settles the reading at once; symbols
and values set off by commas directly after their own noun where the sentence still reads smoothly (flagged only when
they stand after a genitive, a verb or a reference, §3c); verbless caption and table-note style; the infinitive steps of
"Vorgehen"; "Ausmultiplizieren von … ergibt" and "Logarithmieren … ergibt" where stil_de §3a allows them; the transitive
"überwiegt … den Boltzmann-Faktor" (22.2 misconception), which is standard German; locked terms; the book's
"wir"/"Sie" register; "US-Standardatmosphäre" (a proper name, and a P1 question rather than a fluency one); and the many
sentences that are merely phrased differently from how I would phrase them.

## Verdict

Chapter 22 is correct, terminologically clean German, and its derivations, worked examples and most solutions read
naturally. To a German professor of physical chemistry it still reads like a careful translation in about one paragraph
in six: values, formulas and labels trail after the verb or after the wrong noun (§3c, P4), and ", und" chains carry a
second or third statement. New against the Chapter 10 pilot is a cluster of relative clauses whose pronoun can be read
as subject or object ("die die", "das das", "deren Lage eine Symmetrieachse festlegt"); meaning settles most of them,
but a reader stumbles, and the proposals resolve each without leaving a new ambiguous pronoun. The stiffness clusters in
the number-carrying prose of 22.1–22.3 and in the longer practice statements.

## For OS

1. **F83** (22.3, "Abschätzung der Steifigkeit der Bindung, die Abschnitt … umgerechnet hat"). The English relative
   ("the stiffness of the bond, which Section 15 turned into a force constant") is itself open between "estimate" and
   "stiffness". The proposal takes "stiffness" (the force constant is the stiffness); please confirm.

The other proposals change structure only; each was compared with the German original, and every one that moves a
condition, a reference or a value, or replaces a word, was also checked against `book/src/ch22_*.tex`. All keep every
statement, condition, sign and number.
Words added for clarity only: "also" (F82, F169), "auch" (F42, F81), "damit" (F56, F60, F98),
"dagegen" (F99, F105), "der Reihe nach" (F117), "die Größen" (F70, so that a reference number and a formula
do not stand side by side, stil_de §3a). F30 replaces "Streuung" (scattering, in a section on light scattering) with
the locked term "Unschärfe" for "spread"; F132 names "dieser Frequenzfaktor" because "er" would point to the laser.
