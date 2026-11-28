# Fluency flags, Chapter 6 (German edition)

- Checker: German fluency checker (`translations/de/agents/checker_fluency_de.md`, draft 0.2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Rules read in full: CLAUDE.md, `translations/de/agents/checker_fluency_de.md`, `translations/de/spec/stil_de.md`,
  `translations/de/checks/os_comments_2026-11-23.md`, `translations/de/checks/ch10/fluency_sample_os.md`;
  `translations/de/spec/termbase_de_book.md` (sections A, B with the Chapter 6 rows, F, G, H, I)
- Files read (German first, English only afterward to confirm meaning): `translations/de/src/ch06_opener.tex`,
  `ch06_01.tex` … `ch06_04.tex`, `ch06_01_practice.tex` … `ch06_04_practice.tex`, `ch06_01_solutions.tex` …
  `ch06_04_solutions.tex`; English counterparts in `book/src/ch06_*.tex`
- Format: **Now** and **Proposed** are code blocks; line breaks inside them are the file's own line breaks, so each
  **Now** is an exact, unique substring of its file (checked by script). Every macro, `\val`, `\SI`, `\ref`, `\term`
  and math is kept; no number is typed.
- Patterns: (A) ", und" chains; (B) trailing appositions and formulas or values after the verb or after the wrong
  noun (§3c); (C) nested relative clauses, participle chains, ambiguous pronouns; (D) calques; (E) English
  information order; (F) the same stem twice; (G) nominal style.
- Pronoun rule (v0.2): no proposal leaves a relative or personal pronoun that can point to two nouns or be read as
  subject and object. Where the current text has such a pronoun, the flag says so.

## Flags

### ch06_01.tex

**F1** · Where: ch06_01.tex:8–9 · Severity: suggestion · Pattern: A
Now:
```tex
siedet bei \SI{\val{s61-w-Tb}}{\kelvin}, während ein Block Trockeneis bei demselben Druck nie
schmilzt, sondern bei \SI{\val{s61-c-Tdry}}{\kelvin} unmittelbar in Dampf übergeht.
```
Proposed:
```tex
siedet bei \SI{\val{s61-w-Tb}}{\kelvin}. Ein Block Trockeneis dagegen schmilzt bei demselben Druck
nie, sondern geht bei \SI{\val{s61-c-Tdry}}{\kelvin} unmittelbar in Dampf über.
```
Reason: three facts in one opening sentence; the contrast reads better as its own sentence.

**F2** · Where: ch06_01.tex:25–26 · Severity: should-fix · Pattern: A
Now:
```tex
enthält zwei Phasen, festes und flüssiges Wasser, getrennt durch eine scharfe Grenzfläche, während die
Luft darüber eine einzige Gasphase ist, obwohl sie ein Gemisch ist.
```
Proposed:
```tex
enthält zwei Phasen, festes und flüssiges Wasser, getrennt durch eine scharfe Grenzfläche. Die
Luft darüber ist dagegen eine einzige Gasphase, obwohl sie ein Gemisch ist.
```
Reason: apposition, participle, "während" and "obwohl" stacked in one sentence.

**F3** · Where: ch06_01.tex:29–31 · Severity: should-fix · Pattern: C
Now:
```tex
Gewöhnliches Eis ist die hexagonale Form Eis Ih, die nahe ihrer Schmelzkurve
oberhalb von etwa \SI{\val{s61-w-p13}}{\mega\pascal} dem dichteren Eis III weicht und bei noch
höheren Drücken Eis V und Eis VI.
```
Proposed:
```tex
Gewöhnliches Eis ist die hexagonale Form Eis Ih. Nahe ihrer Schmelzkurve
weicht sie oberhalb von etwa \SI{\val{s61-w-p13}}{\mega\pascal} dem dichteren Eis III, bei noch
höheren Drücken Eis V und Eis VI.
```
Reason: the relative clause carries the main statement, and the elliptic "und … Eis V und Eis VI" reads as a
nominative.

**F4** · Where: ch06_01.tex:32–33 · Severity: suggestion · Pattern: C
Now:
```tex
ebene Schichten aus Sechsecken, die lose aufeinander gestapelt
sind, während
```
Proposed:
```tex
ebene, lose aufeinander gestapelte Schichten aus Sechsecken,
während
```
Reason: "die" can point to "Schichten" or "Sechsecken".

**F5** · Where: ch06_01.tex:57–58 · Severity: suggestion · Pattern: B
Now:
```tex
hat drei Hauptbereiche, die
Stabilitätsbereiche von Eis, flüssigem Wasser und Wasserdampf, getrennt durch drei Linien.
```
Proposed:
```tex
hat drei Hauptbereiche, in denen
Eis, flüssiges Wasser und Wasserdampf stabil sind, und zwischen ihnen drei Linien.
```
Reason: trailing apposition plus trailing participle, English sentence shape.

**F6** · Where: ch06_01.tex:60–62 · Severity: should-fix · Pattern: G
Now:
```tex
Bewegt man sich
innerhalb eines Bereichs, so ändern sich nur Temperatur und Druck einer einzigen Phase, während das Überschreiten einer Phasengrenzlinie, etwa
durch Erwärmen bei konstantem Druck, einen Phasenübergang herbeiführt.
```
Proposed:
```tex
Bewegt man sich
innerhalb eines Bereichs, so ändern sich nur Temperatur und Druck einer einzigen Phase. Überschreitet man dagegen eine Phasengrenzlinie, etwa
durch Erwärmen bei konstantem Druck, so findet ein Phasenübergang statt.
```
Reason: "das Überschreiten … herbeiführt" is nominal; a parallel verb clause reads naturally.

**F7** · Where: ch06_01.tex:81–83 · Severity: suggestion · Pattern: D
Now:
```tex
$\val{s61-e3-pc-mant-r}\times10^{\val{s61-e3-pc-exp}}$~Pa, über einen Faktor von etwa
\num{\val{s61-w-pratio}}, und auf einer linearen Achse wäre ihre untere Hälfte am unteren Rand
zusammengedrängt.
```
Proposed:
```tex
$\val{s61-e3-pc-mant-r}\times10^{\val{s61-e3-pc-exp}}$~Pa und überspannt damit etwa den Faktor
\num{\val{s61-w-pratio}}. Auf einer linearen Achse wäre ihre untere Hälfte am unteren Rand
zusammengedrängt.
```
Reason: "über einen Faktor von" renders "over a factor of" (term base G: "Faktor zehn", not "Faktor von").

**F8** · Where: ch06_01.tex:94–96 · Severity: should-fix · Pattern: B
Now:
```tex
Eine Gerade auf einer solchen Achse ist eine
Exponentialfunktion, und eine Kurve, die fast exponentiell steigt, wie ein Dampfdruck, sieht hier
deshalb viel gerader aus als auf einer linearen Achse.
```
Proposed:
```tex
Eine Gerade auf einer solchen Achse ist eine
Exponentialfunktion. Eine Kurve, die wie ein Dampfdruck fast exponentiell steigt, sieht hier
deshalb viel gerader aus als auf einer linearen Achse.
```
Reason: ", wie ein Dampfdruck," dangles between relative clause and verb.

**F9** · Where: ch06_01.tex:100–101 · Severity: should-fix · Pattern: B
Now:
```tex
ist der \term{Dampfdruck} der Flüssigkeit,
$p^*(T)$, also der Druck des Dampfes
```
Proposed:
```tex
ist der \term{Dampfdruck} $p^*(T)$ der
Flüssigkeit, also der Druck des Dampfes
```
Reason: the symbol names the vapor pressure and belongs right after it (§3c, OS's "dem Umfang 2πr eines Rings").

**F10** · Where: ch06_01.tex:101–104 · Severity: should-fix · Pattern: A
Now:
```tex
Wasser in
einem verschlossenen Kolben bei Raumtemperatur, \SI{\val{s61-Troom}}{\kelvin}, verdampft, bis sein
Dampf \SI{\val{s61-w-p298-kPa}}{\kilo\pascal} erreicht, und der Druck bleibt dann bei diesem Wert,
solange noch Flüssigkeit vorhanden ist.
```
Proposed:
```tex
Wasser in
einem verschlossenen Kolben bei Raumtemperatur (\SI{\val{s61-Troom}}{\kelvin}) verdampft, bis sein
Dampf \SI{\val{s61-w-p298-kPa}}{\kilo\pascal} erreicht. Danach bleibt der Druck bei diesem Wert,
solange noch Flüssigkeit vorhanden ist.
```
Reason: "Raumtemperatur, 298 K, verdampft" makes the reader stumble; the chain then runs on with ", und".

**F11** · Where: ch06_01.tex:106 · Severity: suggestion · Pattern: B
Now:
```tex
für Eis gibt ihn die untere Linie des Diagramms an, die Sublimationskurve.
```
Proposed:
```tex
für Eis gibt ihn die untere Linie des Diagramms an (die Sublimationskurve).
```
Reason: trailing ", die …" apposition after the verb, the pattern of OS's Rydberg example.

**F12** · Where: ch06_01.tex:121–123 · Severity: suggestion · Pattern: B
Now:
```tex
Unter \val{s61-atm}~atm heißt er
\term{Normalsiedepunkt}, für Wasser \SI{\val{s61-w-Tb}}{\kelvin}, und unter \val{s61-bar}~bar
\term{Standardsiedepunkt}, für Wasser \SI{\val{s61-w-Tbstd}}{\kelvin}.
```
Proposed:
```tex
Unter \val{s61-atm}~atm heißt er
\term{Normalsiedepunkt} (für Wasser \SI{\val{s61-w-Tb}}{\kelvin}), unter \val{s61-bar}~bar
\term{Standardsiedepunkt} (für Wasser \SI{\val{s61-w-Tbstd}}{\kelvin}).
```
Reason: the comma-separated values read as items of a list; parentheses mark them as asides.

**F13** · Where: ch06_01.tex:126–128 · Severity: suggestion · Pattern: F
Now:
```tex
Unterhalb des Siedepunkts verliert eine offene Schale mit Wasser trotzdem Wasser, aber nur durch
Verdunsten an ihrer Oberfläche, das so lange anhält, wie der Partialdruck des Wassers in der Luft
unter $p^*$ bleibt.
```
Proposed:
```tex
Unterhalb des Siedepunkts verdunstet aus einer offenen Schale trotzdem Wasser, aber nur an der
Oberfläche und nur so lange, wie der Partialdruck des Wassers in der Luft
unter $p^*$ bleibt.
```
Reason: "Schale mit Wasser verliert … Wasser" repeats the word; "durch Verdunsten …, das … anhält" is nominal.

**F14** · Where: ch06_01.tex:157–159 · Severity: suggestion · Pattern: D
Now:
```tex
Die Neigung rührt von der geringeren Dichte des Eises im Vergleich zu flüssigem Wasser
her (Abschnitt~\ref{sec-ch06-criterion}), und Abschnitt~\ref{sec-ch06-boundaries} gibt ihre Steigung
an.
```
Proposed:
```tex
Die Neigung rührt daher, dass Eis weniger dicht ist als flüssiges Wasser
(Abschnitt~\ref{sec-ch06-criterion}); ihre Steigung gibt Abschnitt~\ref{sec-ch06-boundaries}
an.
```
Reason: "im Vergleich zu" calque inside a separable-verb bracket ("rührt … her").

**F15** · Where: ch06_01.tex:168–170 · Severity: suggestion · Pattern: B
Now:
```tex
treffen sich im \term{Tripelpunkt} bei
\SI{\val{s61-w-Tt}}{\kelvin} und \SI{\val{s61-w-pt}}{\pascal}, der einzigen Bedingung, unter der Eis,
flüssiges Wasser und Wasserdampf koexistieren.
```
Proposed:
```tex
treffen sich im \term{Tripelpunkt} bei
\SI{\val{s61-w-Tt}}{\kelvin} und \SI{\val{s61-w-pt}}{\pascal}. Nur unter dieser Bedingung koexistieren Eis,
flüssiges Wasser und Wasserdampf.
```
Reason: trailing dative apposition ", der einzigen Bedingung, unter der …".

**F16** · Where: ch06_01.tex:176–179 · Severity: should-fix · Pattern: D
Now:
```tex
Eine einzelne Phase füllt einen
Bereich, zwei Phasen aber koexistieren nur, wenn ihre Temperatur und ihr Druck eine Bedingung erfüllen,
nämlich gleiche chemische Potentiale; sie liegen daher auf einer Linie, auf der die Wahl der
Temperatur den Druck festlegt.
```
Proposed:
```tex
Eine einzelne Phase füllt einen
Bereich. Zwei Phasen koexistieren aber nur, wenn ihre Temperatur und ihr Druck eine Bedingung erfüllen:
Ihre chemischen Potentiale müssen gleich sein. Solche Zustände liegen daher auf einer Linie, auf der die Wahl der
Temperatur den Druck festlegt.
```
Reason: temperature and pressure cannot "fulfil equal chemical potentials" (calque of "meet one condition, equal
chemical potentials"); "sie liegen" has no clear antecedent.

**F17** · Where: ch06_01.tex:220–221 · Severity: should-fix · Pattern: B
Now:
```tex
zum Erstarren bringen, das
Gegenteil dessen, was beim Wasser geschieht.
```
Proposed:
```tex
zum Erstarren bringen; beim
Wasser geschieht das Gegenteil.
```
Reason: trailing apposition ", das Gegenteil dessen, was …" (English "the reverse of what …").

**F18** · Where: ch06_01.tex:225–226 · Severity: should-fix · Pattern: B
Now:
```tex
Eine Stahlflasche mit Kohlenstoffdioxid bei Raumtemperatur, \SI{\val{s61-cyl-T}}{\kelvin}
(\SI{\val{s61-cyl-T-C}}{\celsius}), enthält unten Flüssigkeit und darüber Dampf;
```
Proposed:
```tex
Eine Stahlflasche mit Kohlenstoffdioxid enthält bei Raumtemperatur (\SI{\val{s61-cyl-T}}{\kelvin},
\SI{\val{s61-cyl-T-C}}{\celsius}) unten Flüssigkeit und darüber Dampf;
```
Reason: two values between subject and verb; the reader waits too long for "enthält".

**F19** · Where: ch06_01.tex:230–232 · Severity: suggestion · Pattern: A
Now:
```tex
Der Druck
einer solchen Flasche verrät nicht, wie voll sie ist, und Beispiel~\ref{ex-ch06-pha-cylinder} zeigt,
wie sich der Inhalt auf die beiden Phasen verteilt.
```
Proposed:
```tex
Der Druck
einer solchen Flasche verrät nicht, wie voll sie ist. Wie sich der Inhalt auf die beiden Phasen
verteilt, zeigt Beispiel~\ref{ex-ch06-pha-cylinder}.
```
Reason: two unrelated statements joined by ", und".

**F20** · Where: ch06_01.tex:298–300 · Severity: suggestion · Pattern: G
Now:
```tex
Erwärmen bei \SI{\val{s61-path-phi}}{\bar} auf
\SI{\val{s61-iso-T}}{\kelvin} führt es bei einem Druck oberhalb des kritischen Drucks über die
kritische Temperatur hinaus, sodass es in Abbildung~\ref{fig-ch06-pha-co2} keine Linie kreuzt.
```
Proposed:
```tex
Erwärmen wir es bei \SI{\val{s61-path-phi}}{\bar} auf
\SI{\val{s61-iso-T}}{\kelvin}, so überschreitet es die kritische Temperatur bei einem Druck oberhalb des
kritischen Drucks und kreuzt in Abbildung~\ref{fig-ch06-pha-co2} keine Linie.
```
Reason: nominal subject "Erwärmen … führt es … hinaus"; the "wir" of the path description reads naturally.

**F21** · Where: ch06_01.tex:301–303 · Severity: should-fix · Pattern: G
Now:
```tex
Senken des Drucks bei \SI{\val{s61-iso-T}}{\kelvin} auf \SI{\val{s61-path-plo}}{\bar} und
anschließendes Abkühlen bei diesem Druck zurück auf \SI{\val{s61-path-T}}{\kelvin} bringen es in den
Bereich des Gases, wieder ohne eine Linie zu kreuzen.
```
Proposed:
```tex
Senken wir dann bei \SI{\val{s61-iso-T}}{\kelvin} den Druck auf \SI{\val{s61-path-plo}}{\bar} und
kühlen bei diesem Druck zurück auf \SI{\val{s61-path-T}}{\kelvin} ab, so gelangt es in den
Bereich des Gases, wieder ohne eine Linie zu kreuzen.
```
Reason: two nominalized verbs as a 20-word subject before the verb.

**F22** · Where: ch06_01.tex:303–307 · Severity: should-fix · Pattern: B
Now:
```tex
An keiner Stelle dieses Weges erscheint ein Meniskus
oder bildet sich eine Blase, und die Dichte fällt stetig, von \SI{\val{s61-tab-rho100}}{\mole\per\litre}
bei \SI{\val{s61-path-phi}}{\bar} auf \SI{\val{s61-tab-rho25}}{\mole\per\litre} bei
\SI{\val{s61-path-plo}}{\bar}, entlang der Isotherme bei \SI{\val{s61-iso-T}}{\kelvin}
(Tabelle~\ref{tab-ch06-pha-sc}).
```
Proposed:
```tex
An keiner Stelle dieses Weges erscheint ein Meniskus
oder bildet sich eine Blase. Entlang der Isotherme bei \SI{\val{s61-iso-T}}{\kelvin} fällt die Dichte stetig
von \SI{\val{s61-tab-rho100}}{\mole\per\litre} bei \SI{\val{s61-path-phi}}{\bar} auf
\SI{\val{s61-tab-rho25}}{\mole\per\litre} bei \SI{\val{s61-path-plo}}{\bar}
(Tabelle~\ref{tab-ch06-pha-sc}).
```
Reason: the condition "entlang der Isotherme" trails after four values; German puts the frame first.

**F23** · Where: ch06_01.tex:311 · Severity: suggestion · Pattern: D
Now:
```tex
In den beiden Arten von Diagramm sehen
```
Proposed:
```tex
In den beiden Diagrammarten sehen
```
Reason: "Arten von Diagramm" renders "kinds of diagram".

**F24** · Where: ch06_01.tex:321–323 · Severity: suggestion · Pattern: A
Now:
```tex
Beide Diagramme beschriften diesen Bereich; die gepunkteten Linien, die
ihn abgrenzen, sind dabei nur Hilfslinien bei $T_\mathrm{c}$ und $p_\mathrm{c}$, keine
Phasengrenzlinien, und ein Fluid, das sie überschreitet, ändert sich stetig.
```
Proposed:
```tex
Beide Diagramme beschriften diesen Bereich. Die gepunkteten Linien, die
ihn abgrenzen, sind dabei nur Hilfslinien bei $T_\mathrm{c}$ und $p_\mathrm{c}$, keine
Phasengrenzlinien; ein Fluid, das sie überschreitet, ändert sich stetig.
```
Reason: three clauses on one semicolon-and-comma chain.

**F25** · Where: ch06_01.tex:326–328 · Severity: should-fix · Pattern: B
Now:
```tex
Stoffmengendichte von \SI{\val{s61-tab-rho200}}{\mole\per\litre}, also \val{s61-sc-ratio}-mal so groß wie
bei \SI{\val{s61-tab-p1}}{\bar} und fast gleich der Dichte der Flüssigkeit, die bei
\SI{\val{s61-path-T}}{\kelvin} mit ihrem Dampf koexistiert, \SI{\val{s61-liq290}}{\mole\per\litre}.
```
Proposed:
```tex
Stoffmengendichte von \SI{\val{s61-tab-rho200}}{\mole\per\litre}, \val{s61-sc-ratio}-mal so hoch wie
bei \SI{\val{s61-tab-p1}}{\bar}. Das ist fast die Dichte \SI{\val{s61-liq290}}{\mole\per\litre} der bei
\SI{\val{s61-path-T}}{\kelvin} mit ihrem Dampf koexistierenden Flüssigkeit.
```
Reason: the value sits after the verb of the relative clause, far from "Dichte" (P4); the rewrite also avoids a
"die" that could point to "Dichte" or "Flüssigkeit".

**F26** · Where: ch06_01.tex:363–364 · Severity: suggestion · Pattern: E
Now:
```tex
wird über \SI{\val{s61-w-Tc}}{\kelvin} erhitzt, bei einem Druck
oberhalb von \SI{\val{s61-w-pc}}{\bar}, und geht so
```
Proposed:
```tex
wird bei einem Druck oberhalb von \SI{\val{s61-w-pc}}{\bar} über
\SI{\val{s61-w-Tc}}{\kelvin} erhitzt und geht so
```
Reason: the condition is tacked on after the verb in English order.

**F27** · Where: ch06_01.tex:388–390 · Severity: suggestion · Pattern: D
Now:
```tex
Im Diamant sind die Atome dichter gepackt, mit einem molaren Volumen von
\SI{\val{s61-dia-Vm}}{\centi\metre\cubed\per\mole} gegenüber
\SI{\val{s61-gra-Vm}}{\centi\metre\cubed\per\mole} für Graphit.
```
Proposed:
```tex
Im Diamant sind die Atome dichter gepackt: Sein molares Volumen beträgt
\SI{\val{s61-dia-Vm}}{\centi\metre\cubed\per\mole}, das des Graphits
\SI{\val{s61-gra-Vm}}{\centi\metre\cubed\per\mole}.
```
Reason: ", mit einem molaren Volumen von …" is the English "with" tail.

**F28** · Where: ch06_01.tex:399–401 · Severity: should-fix · Pattern: E
Now:
```tex
Die Abschätzung aus Abschnitt~\ref{sec-ch05-gtp}, nämlich \SI{\val{s61-c53-p}}{\giga\pascal} bei
\SI{\val{s61-T298}}{\kelvin} mit konstant angenommener Volumenänderung der Umwandlung, stimmt gut mit
der Linie überein.
```
Proposed:
```tex
Die Abschätzung aus Abschnitt~\ref{sec-ch05-gtp} nimmt die Volumenänderung der Umwandlung als
konstant an und ergibt \SI{\val{s61-c53-p}}{\giga\pascal} bei \SI{\val{s61-T298}}{\kelvin}; das stimmt gut mit
der Linie überein.
```
Reason: a 15-word insertion with two values between subject and verb.

**F29** · Where: ch06_01.tex:409–411 (caption) · Severity: suggestion · Pattern: C
Now:
```tex
Die offene Raute markiert die einfachere Abschätzung aus
  Abschnitt~\ref{sec-ch05-gtp} bei \SI{\val{s61-T298}}{\kelvin}, die die Volumenänderung als konstant
  annimmt.
```
Proposed:
```tex
Die offene Raute markiert die einfachere Abschätzung aus
  Abschnitt~\ref{sec-ch05-gtp} bei \SI{\val{s61-T298}}{\kelvin} mit konstant angenommener
  Volumenänderung.
```
Reason: "die die" (OS's P3 pattern); the text above uses the same short phrase.

**F30** · Where: ch06_01.tex:413–415 (caption) · Severity: should-fix · Pattern: D
Now:
```tex
Das schattierte Rechteck markiert
  diesen Tripelpunkt durch den Temperaturbereich späterer Experimente und den Druck der ersten
  Abschätzung mit ihrer Unsicherheit.
```
Proposed:
```tex
Das schattierte Rechteck grenzt
  diesen Tripelpunkt ein: in der Temperatur durch den Bereich späterer Experimente, im Druck durch die
  erste Abschätzung mit ihrer Unsicherheit.
```
Reason: "markiert … durch" renders "marks … by"; the reader cannot tell which side of the box means what.

**F31** · Where: ch06_01.tex:423–425 · Severity: suggestion · Pattern: B
Now:
```tex
den die ersten Experimente bei
\SI{\val{s61-gdl-p}}{\giga\pascal} ansetzten, mit einer Unsicherheit von etwa
\SI{\val{s61-gdl-punc}}{\giga\pascal}.
```
Proposed:
```tex
den die ersten Experimente bei
\SI{\val{s61-gdl-p}}{\giga\pascal} ansetzten, auf etwa \SI{\val{s61-gdl-punc}}{\giga\pascal}
genau.
```
Reason: ", mit einer Unsicherheit von" trails after the verb of the relative clause.

**F32** · Where: ch06_01.tex:426 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s61-gdl-Tmax}}{\kelvin} an, über der ersten Abschätzung von
```
Proposed:
```tex
\SI{\val{s61-gdl-Tmax}}{\kelvin} an, also höher als die erste Abschätzung von
```
Reason: the bare trailing "über der ersten Abschätzung" reads as a place, not a comparison.

### ch06_01_practice.tex

**F33** · Where: ch06_01_practice.tex:4–6 · Severity: should-fix · Pattern: E
Now:
```tex
\practiceitem{prc-ch06-pha-states}{Bestimmen Sie mit Abbildung~\ref{fig-ch06-pha-water} und den
Dampfdrücken des Wassers, \SI{\val{s61-e1-pv300}}{\bar} bei \SI{\val{s61-e1-T1}}{\kelvin} und
\SI{\val{s61-e1-pv400}}{\bar} bei \SI{\val{s61-e1-T3}}{\kelvin}, die stabile Phase des Wassers bei
```
Proposed:
```tex
\practiceitem{prc-ch06-pha-states}{Der Dampfdruck des Wassers beträgt \SI{\val{s61-e1-pv300}}{\bar}
bei \SI{\val{s61-e1-T1}}{\kelvin} und \SI{\val{s61-e1-pv400}}{\bar} bei \SI{\val{s61-e1-T3}}{\kelvin}.
Bestimmen Sie damit und mit Abbildung~\ref{fig-ch06-pha-water} die stabile Phase des Wassers bei
```
Reason: four values in an apposition between "Bestimmen Sie" and its object; the data first, then the task.

**F34** · Where: ch06_01_practice.tex:70–71 · Severity: suggestion · Pattern: B
Now:
```tex
während das Rohr über die kritische Temperatur, \SI{\val{s61-c-Tc}}{\kelvin}, hinweg
erwärmt wird.
```
Proposed:
```tex
während das Rohr über die kritische Temperatur (\SI{\val{s61-c-Tc}}{\kelvin}) hinweg
erwärmt wird.
```
Reason: an apposition inside the bracket "über … hinweg" interrupts it.

### ch06_01_solutions.tex

**F35** · Where: ch06_01_solutions.tex:11–12 · Severity: should-fix · Pattern: B
Now:
```tex
weil Temperatur und Druck beide die
kritischen Werte übersteigen, \SI{\val{s61-w-Tc}}{\kelvin} und \SI{\val{s61-w-pc}}{\bar}.
```
Proposed:
```tex
weil Temperatur und Druck beide über den
kritischen Werten \SI{\val{s61-w-Tc}}{\kelvin} und \SI{\val{s61-w-pc}}{\bar} liegen.
```
Reason: the values trail after the verb (P4).

**F36** · Where: ch06_01_solutions.tex:21–22 · Severity: suggestion · Pattern: B
Now:
```tex
würde drei Bedingungen an nur zwei Variablen stellen,
Temperatur und Druck;
```
Proposed:
```tex
würde drei Bedingungen an nur zwei Variablen, Temperatur
und Druck, stellen;
```
Reason: the apposition belongs next to "Variablen", not after the verb.

**F37** · Where: ch06_01_solutions.tex:113–115 · Severity: suggestion · Pattern: C
Now:
```tex
(a) Wie in Beispiel~\ref{ex-ch06-pha-cylinder} ergeben die Stoffmengen
pro Liter in der Flüssigkeit, die den Anteil $x$ des Rohrs füllt, und im Dampf zusammen die mittlere
Stoffmengendichte.
```
Proposed:
```tex
(a) Die Flüssigkeit fülle den Anteil $x$ des Rohrs. Wie in Beispiel~\ref{ex-ch06-pha-cylinder} ergeben
dann die Stoffmengen pro Liter in Flüssigkeit und Dampf zusammen die mittlere
Stoffmengendichte.
```
Reason: the relative clause splits "in der Flüssigkeit … und im Dampf".

**F38** · Where: ch06_01_solutions.tex:127–130 · Severity: should-fix · Pattern: E
Now:
```tex
Beim Erwärmen wird der Dampf
dichter, und sobald seine Dichte den Mittelwert von \SI{\val{s61-p3-low}}{\mole\per\litre} erreicht,
zwischen \val{s61-p3-Tgone-lo} und \SI{\val{s61-p3-Tgone-hi}}{\kelvin}, ist die letzte Flüssigkeit
verdampft;
```
Proposed:
```tex
Beim Erwärmen wird der Dampf
dichter. Zwischen \val{s61-p3-Tgone-lo} und \SI{\val{s61-p3-Tgone-hi}}{\kelvin} erreicht seine Dichte den
Mittelwert von \SI{\val{s61-p3-low}}{\mole\per\litre}; dann ist die letzte Flüssigkeit
verdampft;
```
Reason: the temperature range is wedged between subordinate and main clause.

### ch06_02.tex

**F39** · Where: ch06_02.tex:5–6 (key idea) · Severity: should-fix · Pattern: E
Now:
```tex
koexistieren nur dort, wo ihre chemischen Potentiale gleich sind; wo das der Fall ist, entscheiden die
Steigungen $-S_\mathrm{m}$ und $\Vm$.}
```
Proposed:
```tex
koexistieren nur dort, wo ihre chemischen Potentiale gleich sind; die Steigungen $-S_\mathrm{m}$
und $\Vm$ bestimmen, wo das der Fall ist.}
```
Reason: as placed, "wo das der Fall ist, entscheiden die Steigungen" reads "at those places the slopes decide",
not "the slopes decide where that happens".

**F40** · Where: ch06_02.tex:37–38 · Severity: suggestion · Pattern: B
Now:
```tex
in die Phase mit dem niedrigsten chemischen Potential über, die
stabile Phase.
```
Proposed:
```tex
in die stabile Phase über, also in die Phase mit dem
niedrigsten chemischen Potential.
```
Reason: trailing apposition after the verb particle.

**F41** · Where: ch06_02.tex:38–39 · Severity: suggestion · Pattern: E
Now:
```tex
Zwei Phasen koexistieren nur bei den Temperaturen und Drücken im Gleichgewicht, die
Gl.~\ref{eq-ch06-coe-equal} erfüllen.
```
Proposed:
```tex
Im Gleichgewicht koexistieren zwei Phasen nur bei den Temperaturen und Drücken, die
Gl.~\ref{eq-ch06-coe-equal} erfüllen.
```
Reason: "Drücken im Gleichgewicht, die" first reads as "pressures in equilibrium".

**F42** · Where: ch06_02.tex:46–47 · Severity: suggestion · Pattern: B
Now:
```tex
fügt eine dritte Bedingung hinzu, die für den
Stoffaustausch.
```
Proposed:
```tex
fügt als dritte die Bedingung für den
Stoffaustausch hinzu.
```
Reason: trailing apposition ", die für den Stoffaustausch" after the verb.

**F43** · Where: ch06_02.tex:93–94 · Severity: should-fix · Pattern: B
Now:
```tex
am Siedepunkt, eine Änderung, die sich über
\SI{\val{s62-window}}{\kelvin} verteilt.
```
Proposed:
```tex
am Siedepunkt; diese Änderung verteilt sich über
\SI{\val{s62-window}}{\kelvin}.
```
Reason: ", eine Änderung, die …" is OS's P3 pattern (", ein Wert, der …").

**F44** · Where: ch06_02.tex:105 · Severity: suggestion · Pattern: D
Now:
```tex
Teilbild (b) wiederholt das Muster einen Übergang höher,
```
Proposed:
```tex
Teilbild (b) zeigt dasselbe Muster am nächsthöheren Übergang,
```
Reason: "einen Übergang höher" renders "one transition higher".

**F45** · Where: ch06_02.tex:115–116 (caption) · Severity: suggestion · Pattern: A
Now:
```tex
berechnet wie in Abbildung~\ref{fig-ch06-coe-mut},
  wobei jede Linie über den Bereich hinaus fortgesetzt ist, in dem ihre Phase stabil ist.
```
Proposed:
```tex
berechnet wie in Abbildung~\ref{fig-ch06-coe-mut}.
  Jede Linie ist über den Bereich hinaus fortgesetzt, in dem ihre Phase stabil ist.
```
Reason: a 50-word caption sentence; the "wobei" clause is a separate fact.

**F46** · Where: ch06_02.tex:182–184 · Severity: suggestion · Pattern: F
Now:
```tex
Nach dem
chemischen Potential des idealen Gases aus Abschnitt~\ref{sec-ch05-fugacity} nimmt das chemische
Potential eines Dampfes
```
Proposed:
```tex
Nach der
Formel für das ideale Gas aus Abschnitt~\ref{sec-ch05-fugacity} nimmt das chemische
Potential eines Dampfes
```
Reason: "chemisches Potential" twice in one clause.

**F47** · Where: ch06_02.tex:204–207 (misconception) · Severity: should-fix · Pattern: E
Now:
```tex
Nach der
Abschätzung mit Geraden aus Beispiel~\ref{ex-ch06-coe-cool} liegt die Flüssigkeit bei einer
Temperatur \SI{\val{s62-ex-dT}}{\kelvin} über dem Schmelzpunkt um \SI{\val{s62-mc-gap}}{\joule\per\mole} unter
dem Eis, obwohl
```
Proposed:
```tex
Ist es
\SI{\val{s62-ex-dT}}{\kelvin} wärmer als am Schmelzpunkt, so liegt die Flüssigkeit nach der Abschätzung mit Geraden
aus Beispiel~\ref{ex-ch06-coe-cool} um \SI{\val{s62-mc-gap}}{\joule\per\mole} unter
dem Eis, obwohl
```
Reason: "bei … über … um … unter" piles four prepositions on two values; the condition goes first.

**F48** · Where: ch06_02.tex:263–264 · Severity: should-fix · Pattern: B
Now:
```tex
etwa das \val{s62-vratio}-Fache der
\SI{\val{s62-Vlb}}{\centi\metre\cubed\per\mole} der Flüssigkeit.
```
Proposed:
```tex
etwa das \val{s62-vratio}-Fache des Werts
\SI{\val{s62-Vlb}}{\centi\metre\cubed\per\mole} für die Flüssigkeit.
```
Reason: "das …-Fache der 18,8 cm³ mol⁻¹ der Flüssigkeit" makes the reader parse a value as a noun with two
genitives.

**F49** · Where: ch06_02.tex:265–268 · Severity: should-fix · Pattern: B
Now:
```tex
Es folgt
stattdessen dem Ergebnis für das ideale Gas aus Abschnitt~\ref{sec-ch05-fugacity},
$\mu_\mathrm{B}=\mu_\mathrm{B}^\circ+RT\ln(p/p^\circ)$, dessen Steigung $RT/p$ (die Ableitung von
$\ln p$ ist $1/p$) das molare Volumen eines idealen Gases ist.
```
Proposed:
```tex
Es folgt
stattdessen dem Ergebnis $\mu_\mathrm{B}=\mu_\mathrm{B}^\circ+RT\ln(p/p^\circ)$ für das ideale Gas aus
Abschnitt~\ref{sec-ch05-fugacity}. Die Steigung $RT/p$ dieses Ausdrucks (die Ableitung von
$\ln p$ ist $1/p$) ist das molare Volumen eines idealen Gases.
```
Reason: the formula stands after the section reference, not after "Ergebnis"; "dessen" then hangs on the formula.

**F50** · Where: ch06_02.tex:277 · Severity: suggestion · Pattern: A
Now:
```tex
mit dem Schmelzpunkt unten und dem Siedepunkt oben, und der Druck weitet oder verengt dieses Fenster.
```
Proposed:
```tex
mit dem Schmelzpunkt unten und dem Siedepunkt oben. Der Druck weitet oder verengt dieses Fenster.
```
Reason: a new statement appended with ", und".

**F51** · Where: ch06_02.tex:286–290 · Severity: suggestion · Pattern: E
Now:
```tex
Bei
\SI{\val{s62-plow}}{\pascal} liegt das chemische Potential des Dampfes bei
\SI{\val{s62-Ttp}}{\kelvin} um \SI{\val{s62-low-dg}}{\kilo\joule\per\mole} unter seinem Wert am
Tripelpunkt, während sich die von Eis und Flüssigkeit um etwa \SI{\val{s62-low-ds}}{\joule\per\mole}
ändern.
```
Proposed:
```tex
Bei
\SI{\val{s62-plow}}{\pascal} und \SI{\val{s62-Ttp}}{\kelvin} liegt das chemische Potential des Dampfes um
\SI{\val{s62-low-dg}}{\kilo\joule\per\mole} unter seinem Wert am Tripelpunkt; die chemischen Potentiale
von Eis und Flüssigkeit ändern sich dagegen um etwa \SI{\val{s62-low-ds}}{\joule\per\mole}.
```
Reason: "bei 1 Pa … bei 273 K um 4,9 kJ" strings three values; conditions together first.

**F52** · Where: ch06_02.tex:336–337 · Severity: suggestion · Pattern: A
Now:
```tex
wobei das Minuszeichen in die zweite Klammer gezogen
ist, und dieselben Schritte ergeben für jeden Übergang
```
Proposed:
```tex
wobei das Minuszeichen in die zweite Klammer gezogen
ist. Dieselben Schritte ergeben für jeden Übergang
```
Reason: ", und" after a "wobei" clause joins two steps of the derivation.

**F53** · Where: ch06_02.tex:365–366 · Severity: suggestion · Pattern: D
Now:
```tex
wie schon
Abschnitt~\ref{sec-ch04-entropy} bemerkt hat, als er die Entropie solchen Wassers verfolgte.
```
Proposed:
```tex
wie schon
Abschnitt~\ref{sec-ch04-entropy} bei der Entropie solchen Wassers bemerkt hat.
```
Reason: "als er … verfolgte" personifies the section, a calque of "when it followed".

**F54** · Where: ch06_02.tex:367–368 · Severity: should-fix · Pattern: B
Now:
```tex
Unterkühltes Wasser hat bei gleicher Temperatur und gleichem Druck ein höheres chemisches Potential
als Eis, um etwa $\Delta_\mathrm{fus}S$ mal die Unterkühlung, und doch bleibt es bestehen.
```
Proposed:
```tex
Bei gleicher Temperatur und gleichem Druck liegt das chemische Potential von unterkühltem Wasser
um etwa $\Delta_\mathrm{fus}S$ mal die Unterkühlung über dem des Eises, und doch bleibt das Wasser bestehen.
```
Reason: the amount ", um etwa …" trails after the comparison; "es" could point to "Potential" or "Wasser".

### ch06_02_practice.tex

**F55** · Where: ch06_02_practice.tex:48–51 · Severity: should-fix · Pattern: B
Now:
```tex
Nehmen Sie die molaren Wärmekapazitäten
von Eis und flüssigem Wasser als konstant an, mit ihren Werten am Schmelzpunkt,
\SI{\val{s62-p1-cps}}{\joule\per\kelvin\per\mole} und
\SI{\val{s62-p1-cpl}}{\joule\per\kelvin\per\mole}.
```
Proposed:
```tex
Nehmen Sie die molaren Wärmekapazitäten
von Eis und flüssigem Wasser mit ihren Werten am Schmelzpunkt,
\SI{\val{s62-p1-cps}}{\joule\per\kelvin\per\mole} und
\SI{\val{s62-p1-cpl}}{\joule\per\kelvin\per\mole}, als konstant an.
```
Reason: values after the verb particle "an" (P4).

**F56** · Where: ch06_02_practice.tex:78–80 · Severity: suggestion · Pattern: B
Now:
```tex
Wenden Sie Gl.~\ref{eq-ch06-coe-equal} auf die Flüssigkeit und ihren
Dampf sowie auf Eis und seinen Dampf an, mit dem chemischen Potential des idealen Gases aus
Abschnitt~\ref{sec-ch05-fugacity}, und zeigen Sie so, dass
```
Proposed:
```tex
Wenden Sie Gl.~\ref{eq-ch06-coe-equal} mit dem chemischen Potential des idealen Gases aus
Abschnitt~\ref{sec-ch05-fugacity} auf die Flüssigkeit und ihren Dampf sowie auf Eis und seinen
Dampf an, und zeigen Sie so, dass
```
Reason: the tool ("mit …") trails after the verb particle.

### ch06_02_solutions.tex

**F57** · Where: ch06_02_solutions.tex:117–118 · Severity: suggestion · Pattern: A
Now:
```tex
${}\approx\SI{\val{s62-p2-dmu}}{\joule\per\mole}$, während der Dampf
\SI{\val{s62-p2-dg}}{\kilo\joule\per\mole} unter beiden liegt.
```
Proposed:
```tex
${}\approx\SI{\val{s62-p2-dmu}}{\joule\per\mole}$. Der Dampf liegt dagegen
\SI{\val{s62-p2-dg}}{\kilo\joule\per\mole} unter beiden.
```
Reason: a 50-word sentence with a formula apposition; the contrast reads better on its own.

**F58** · Where: ch06_02_solutions.tex:144–146 · Severity: should-fix · Pattern: B
Now:
```tex
Der Dampf um die Tröpfchen hat den Druck
$p^*(\mathrm{l})$, über dem Dampfdruck des Eises, $p^*(\mathrm{s})$; er kondensiert daher an den
Eiskristallen,
```
Proposed:
```tex
Der Dampf um die Tröpfchen hat den Druck
$p^*(\mathrm{l})$; das ist mehr als der Dampfdruck $p^*(\mathrm{s})$ des Eises. Der Dampf kondensiert daher an den
Eiskristallen,
```
Reason: ", über dem Dampfdruck des Eises," hangs without a verb, and "er" can point to "Dampf" or "Druck".

### ch06_03.tex

**F59** · Where: ch06_03.tex:10–12 · Severity: should-fix · Pattern: C
Now:
```tex
Beide Zahlen folgen aus einer
einzigen Gleichung, der Clapeyron-Gleichung, die die Steigung jeder Linie eines Phasendiagramms aus
zwei Messgrößen liefert, der Enthalpie und dem Volumen des Übergangs.
```
Proposed:
```tex
Beide Zahlen folgen aus einer
einzigen Gleichung, der Clapeyron-Gleichung. Sie liefert die Steigung jeder Linie eines Phasendiagramms aus
zwei Messgrößen: der Enthalpie und dem Volumen des Übergangs.
```
Reason: "die die" plus a trailing apposition after the verb (OS's P3 pattern).

**F60** · Where: ch06_03.tex:25–27 · Severity: suggestion · Pattern: A
Now:
```tex
Jede Phase reagiert auf diese Änderung auf ihre eigene Weise, über
ihr molares Volumen und ihre molare Entropie, und die Bedingung, dass beide um denselben Betrag
reagieren, legt die Steigung fest.
```
Proposed:
```tex
Jede Phase reagiert darauf auf ihre eigene Weise, über
ihr molares Volumen und ihre molare Entropie. Die Bedingung, dass beide um denselben Betrag
reagieren, legt die Steigung fest.
```
Reason: "auf … auf" and a second statement joined by ", und".

**F61** · Where: ch06_03.tex:60–61 · Severity: suggestion · Pattern: B
Now:
```tex
(Gl.~\ref{eq-ch04-ent-trs}), mit $T$ als der
Temperatur in diesem Punkt der Linie.
```
Proposed:
```tex
(Gl.~\ref{eq-ch04-ent-trs}), wobei $T$ die
Temperatur in diesem Punkt der Linie ist.
```
Reason: ", mit T als der Temperatur" is the English "with T the temperature" tail.

**F62** · Where: ch06_03.tex:87–88 · Severity: should-fix · Pattern: C
Now:
```tex
die Druckänderung, die ein Kelvin Erwärmung ausgleicht, ist also die gewonnene
Entropie pro gewonnenem Volumen.
```
Proposed:
```tex
die Druckänderung, mit der sich ein Kelvin Erwärmung ausgleichen lässt, ist also die gewonnene
Entropie pro gewonnenem Volumen.
```
Reason: "die ein Kelvin Erwärmung ausgleicht" can be read with "die" as subject or object.

**F63** · Where: ch06_03.tex:92–93 · Severity: suggestion · Pattern: D
Now:
```tex
bestimmt, angefangen
mit ihrem Vorzeichen.
```
Proposed:
```tex
bestimmt; wir beginnen
mit ihrem Vorzeichen.
```
Reason: ", angefangen mit" renders "beginning with".

**F64** · Where: ch06_03.tex:102–104 · Severity: suggestion · Pattern: A
Now:
```tex
legt
die Steigung nicht mehr fest, und die Steigung im kritischen Punkt ist der endliche Grenzwert, dem
sich die Steigung der Dampfdruckkurve von unten nähert.
```
Proposed:
```tex
legt
die Steigung nicht mehr fest. Die Steigung im kritischen Punkt ist der endliche Grenzwert, dem
sich die Steigung der Dampfdruckkurve von unten nähert.
```
Reason: third clause of a semicolon chain; the answer deserves its own sentence.

**F65** · Where: ch06_03.tex:131–132 · Severity: should-fix · Pattern: A
Now:
```tex
wenn man sich dem Übergang von einer der beiden Seiten nähert, und die
Wärmekapazität eines Fluids wächst an seinem kritischen Punkt über alle Grenzen.
```
Proposed:
```tex
wenn man sich dem Übergang von einer der beiden Seiten nähert. Die
Wärmekapazität eines Fluids wächst an seinem kritischen Punkt über alle Grenzen.
```
Reason: a 55-word sentence; the second example is a separate fact.

**F66** · Where: ch06_03.tex:132–134 · Severity: suggestion · Pattern: E
Now:
```tex
Solche Übergänge
heißen heute, zusammen mit dem Curie-Punkt, an dem Eisen seinen Ferromagnetismus verliert,
\term{kontinuierliche Phasenübergänge}.
```
Proposed:
```tex
Solche Übergänge
heißen heute \term{kontinuierliche Phasenübergänge}, ebenso der Curie-Punkt, an dem Eisen seinen
Ferromagnetismus verliert.
```
Reason: a relative clause inside the bracket "heißen … Phasenübergänge" delays the new term.

**F67** · Where: ch06_03.tex:144–145 · Severity: should-fix · Pattern: B
Now:
```tex
in guter Übereinstimmung mit der Steigung der
gemessenen Schmelzkurve, \SI{\val{s63-iapws-mslope-MPa}}{\mega\pascal} pro Kelvin.
```
Proposed:
```tex
in guter Übereinstimmung mit der Steigung von
\SI{\val{s63-iapws-mslope-MPa}}{\mega\pascal} pro Kelvin, die sich aus der gemessenen Schmelzkurve ergibt.
```
Reason: the value follows "Schmelzkurve" but names its slope (P4).

**F68** · Where: ch06_03.tex:178–179 · Severity: suggestion · Pattern: B
Now:
```tex
und erreicht \SI{\val{s63-tm-T}}{\kelvin}, den Wert, den die gemessene
Schmelzkurve bei \SI{\val{s63-atm-bar}}{\bar} ergibt.
```
Proposed:
```tex
und erreicht \SI{\val{s63-tm-T}}{\kelvin}; denselben Wert ergibt die gemessene
Schmelzkurve bei \SI{\val{s63-atm-bar}}{\bar}.
```
Reason: trailing ", den Wert, den …" apposition.

**F69** · Where: ch06_03.tex:182–183 · Severity: suggestion · Pattern: E
Now:
```tex
$\Delta_\mathrm{fus}V>0$, und seine Schmelzkurve steigt um \SI{\val{s63-co2-mslope}}{\bar} pro
Kelvin an seinem Tripelpunkt bei \SI{\val{s63-co2-Tt}}{\kelvin}.
```
Proposed:
```tex
$\Delta_\mathrm{fus}V>0$, und an seinem Tripelpunkt bei \SI{\val{s63-co2-Tt}}{\kelvin} steigt seine
Schmelzkurve um \SI{\val{s63-co2-mslope}}{\bar} pro Kelvin.
```
Reason: "pro Kelvin an seinem Tripelpunkt bei 216,6 K" runs two units and a place together; place first.

**F70** · Where: ch06_03.tex:187–188 · Severity: should-fix · Pattern: B
Now:
```tex
Die Sublimationskurve ist deshalb im Verhältnis der Enthalpien
steiler als die Dampfdruckkurve, um den Faktor \val{s63-tab-Hratio}.
```
Proposed:
```tex
Die Sublimationskurve ist deshalb um das Verhältnis der Enthalpien,
den Faktor \val{s63-tab-Hratio}, steiler als die Dampfdruckkurve.
```
Reason: the factor trails after the comparison (§3c).

**F71** · Where: ch06_03.tex:191–194 · Severity: suggestion · Pattern: B
Now:
```tex
Die
Steigung der Sublimationskurve in Tabelle~\ref{tab-ch06-bnd-slopes},
\SI{\val{s63-tab-sub-slope}}{\pascal\per\kelvin}, stimmt mit der Steigung der gemessenen
Sublimationskurve, \SI{\val{s63-iapws-sslope}}{\pascal\per\kelvin}, überein.
```
Proposed:
```tex
Die
Steigung \SI{\val{s63-tab-sub-slope}}{\pascal\per\kelvin} der Sublimationskurve in
Tabelle~\ref{tab-ch06-bnd-slopes} stimmt mit der Steigung
\SI{\val{s63-iapws-sslope}}{\pascal\per\kelvin} der gemessenen Sublimationskurve überein.
```
Reason: each value follows "Sublimationskurve" but names the slope (§3c model "dem Umfang 2πr eines Rings").

**F72** · Where: ch06_03.tex:205–207 · Severity: should-fix · Pattern: B
Now:
```tex
Zweitens wird der Dampf als ideales Gas
behandelt, $V_\mathrm{m}(\mathrm{g})=RT/p^*$ (Gl.~\ref{eq-ch01-ide-vm}), was
\SI{\val{s63-bp-Vid}}{\litre\per\mole} ergibt, \val{s63-bp-idpct}\,\% über dem wahren Wert.
```
Proposed:
```tex
Zweitens wird der Dampf als ideales Gas mit
$V_\mathrm{m}(\mathrm{g})=RT/p^*$ behandelt (Gl.~\ref{eq-ch01-ide-vm}). Das ergibt
\SI{\val{s63-bp-Vid}}{\litre\per\mole}, \val{s63-bp-idpct}\,\% mehr als der wahre Wert.
```
Reason: formula after the verb, then "was …" and a value apposition: three tails in a row.

**F73** · Where: ch06_03.tex:214–217 · Severity: should-fix · Pattern: B
Now:
```tex
Danach sinkt sie noch stärker, während
Flüssigkeit und Dampf einander ähnlich werden, bis auf \SI{\val{s63-h645-H}}{\kilo\joule\per\mole}
bei \SI{\val{s63-h645-T}}{\kelvin}, nahe dem kritischen Punkt bei \SI{\val{s63-Tc}}{\kelvin}, an dem
sie verschwindet.
```
Proposed:
```tex
Danach sinkt sie noch stärker, während
Flüssigkeit und Dampf einander ähnlich werden: Bei \SI{\val{s63-h645-T}}{\kelvin}, nahe dem kritischen
Punkt, beträgt sie noch \SI{\val{s63-h645-H}}{\kilo\joule\per\mole}; im kritischen Punkt bei
\SI{\val{s63-Tc}}{\kelvin} verschwindet sie.
```
Reason: four trailing phrases after the verb; "an dem sie verschwindet" can attach to either point.

**F74** · Where: ch06_03.tex:229–230 · Severity: should-fix · Pattern: B
Now:
```tex
Clapeyron-Steigung von \SI{\val{s63-bp-cslope}}{\bar} pro Kelvin, ein Fehler, der für die meisten
Zwecke klein genug ist.
```
Proposed:
```tex
Clapeyron-Steigung von \SI{\val{s63-bp-cslope}}{\bar} pro Kelvin; dieser Fehler ist für die meisten
Zwecke klein genug.
```
Reason: ", ein Fehler, der …" is OS's P3 pattern.

**F75** · Where: ch06_03.tex:245–248 · Severity: suggestion · Pattern: B
Now:
```tex
Dieselbe
Gleichung, mit $\Delta_\mathrm{sub}H$ anstelle von $\Delta_\mathrm{vap}H$, gilt für den
\term{Sublimationsdruck}, den Dampfdruck eines Feststoffs, also den Druck des Dampfes, der mit dem
Feststoff im Gleichgewicht steht.
```
Proposed:
```tex
Mit
$\Delta_\mathrm{sub}H$ anstelle von $\Delta_\mathrm{vap}H$ gilt dieselbe Gleichung für den
\term{Sublimationsdruck}, also den Dampfdruck eines Feststoffs: den Druck des Dampfes, der mit dem
Feststoff im Gleichgewicht steht.
```
Reason: insertion between subject and verb, then two stacked appositions.

**F76** · Where: ch06_03.tex:256–257 · Severity: suggestion · Pattern: B
Now:
```tex
rechts von $T_1$ bis $T_2$, mit $\Delta_\mathrm{vap}H/R$ vor dem Integral, weil es sich nach der
dritten Näherung mit der Temperatur nicht ändert.
```
Proposed:
```tex
rechts von $T_1$ bis $T_2$. Den Faktor $\Delta_\mathrm{vap}H/R$ ziehen wir vor das Integral, weil er sich nach der
dritten Näherung mit der Temperatur nicht ändert.
```
Reason: ", mit … vor dem Integral" is an English "with" tail on a long sentence.

**F77** · Where: ch06_03.tex:291–292 · Severity: should-fix · Pattern: C
Now:
```tex
allerdings gleicht die Abweichung des Dampfes vom idealen Verhalten, die die Kurve steiler macht,
einen großen Teil dieses Abfalls wieder aus.
```
Proposed:
```tex
allerdings macht die Abweichung des Dampfes vom idealen Verhalten die Kurve steiler und gleicht so
einen großen Teil dieses Abfalls wieder aus.
```
Reason: "die die" inside a separable-verb bracket ("gleicht … aus").

**F78** · Where: ch06_03.tex:310–312 · Severity: should-fix · Pattern: B
Now:
```tex
entspricht,
einem Wert zwischen denen an den beiden Enden des Bereichs,
\SI{\val{s63-fit-Hlo}}{\kilo\joule\per\mole} und \SI{\val{s63-fit-Hhi}}{\kilo\joule\per\mole}.
```
Proposed:
```tex
entspricht.
Dieser Wert liegt zwischen \SI{\val{s63-fit-Hlo}}{\kilo\joule\per\mole} und
\SI{\val{s63-fit-Hhi}}{\kilo\joule\per\mole}, den Werten an den beiden Enden des Bereichs.
```
Reason: a dative apposition after the verb, followed by a second apposition with the values.

**F79** · Where: ch06_03.tex:313–314 · Severity: suggestion · Pattern: G
Now:
```tex
Dampfdrücke, die bei einigen Temperaturen gemessen wurden, auf diese Weise aufzutragen, ist ein
Standardverfahren, um die Verdampfungsenthalpie einer neuen Flüssigkeit zu bestimmen.
```
Proposed:
```tex
Die Verdampfungsenthalpie einer neuen Flüssigkeit bestimmt man üblicherweise so: Man misst ihren
Dampfdruck bei einigen Temperaturen und trägt die Werte auf diese Weise auf.
```
Reason: an infinitive group with a relative clause as subject; the verb comes after 13 words.

**F80** · Where: ch06_03.tex:314–316 · Severity: should-fix · Pattern: C
Now:
```tex
Weil die
Auftragung den Dampf als ideal behandelt, fällt die Enthalpie, die sie liefert, etwas zu hoch aus, für
Wasser in diesem Bereich um \val{s63-fit-bias}\,\%.
```
Proposed:
```tex
Weil die
Auftragung den Dampf als ideal behandelt, liefert sie eine etwas zu hohe Enthalpie; für
Wasser in diesem Bereich beträgt die Abweichung \val{s63-fit-bias}\,\%.
```
Reason: "die sie liefert" can be read with either pronoun as subject; the amount trails after the verb.

**F81** · Where: ch06_03.tex:320–322 · Severity: suggestion · Pattern: E
Now:
```tex
Festes Kohlenstoffdioxid hat einen Sublimationsdruck von
\SI{\val{s63-co2-pt}}{\bar} an seinem Tripelpunkt bei \SI{\val{s63-co2-Tt}}{\kelvin}, und
$\Delta_\mathrm{sub}H=\SI{\val{s63-di-H}}{\kilo\joule\per\mole}$.
```
Proposed:
```tex
An seinem Tripelpunkt bei \SI{\val{s63-co2-Tt}}{\kelvin} hat festes
Kohlenstoffdioxid einen Sublimationsdruck von \SI{\val{s63-co2-pt}}{\bar}, und es gilt
$\Delta_\mathrm{sub}H=\SI{\val{s63-di-H}}{\kilo\joule\per\mole}$.
```
Reason: two values in a row ("5,18 bar an seinem Tripelpunkt bei 216,6 K"); the bare formula after ", und" has no
verb.

**F82** · Where: ch06_03.tex:333–335 · Severity: should-fix · Pattern: G
Now:
```tex
Der Luftdruck sinkt mit der Höhe, und
Multiplizieren beider Seiten von Gl.~\ref{eq-ch06-bnd-ccint} mit $-R/\Delta_\mathrm{vap}H$ und
Addieren von $1/T_1$ ergibt den neuen Siedepunkt,
```
Proposed:
```tex
Der Luftdruck sinkt mit der Höhe.
Multiplizieren wir beide Seiten von Gl.~\ref{eq-ch06-bnd-ccint} mit $-R/\Delta_\mathrm{vap}H$ und
addieren $1/T_1$, so ergibt sich der neue Siedepunkt,
```
Reason: a fact and a two-step nominal operation joined by ", und".

**F83** · Where: ch06_03.tex:339–340 · Severity: suggestion · Pattern: B
Now:
```tex
wobei der Normalsiedepunkt als $T_1$ dient, mit $p^*(T_1)=\SI{\val{s63-atm-bar}}{\bar}$, und
$p^*(T_2)$ der Luftdruck ist.
```
Proposed:
```tex
wobei der Normalsiedepunkt mit $p^*(T_1)=\SI{\val{s63-atm-bar}}{\bar}$ als $T_1$ dient und
$p^*(T_2)$ der Luftdruck ist.
```
Reason: the inserted ", mit …," splits the two parallel "wobei" statements.

**F84** · Where: ch06_03.tex:350–351 (Vorgehen) · Severity: suggestion · Pattern: B
Now:
```tex
Vom Normalsiedepunkt ausgehen,
$T_1=\SI{\val{s63-bp-T}}{\kelvin}$ und $p^*(T_1)=\SI{\val{s63-atm-bar}}{\bar}$, dort
```
Proposed:
```tex
Vom Normalsiedepunkt mit
$T_1=\SI{\val{s63-bp-T}}{\kelvin}$ und $p^*(T_1)=\SI{\val{s63-atm-bar}}{\bar}$ ausgehen, dort
```
Reason: the formulas trail after the infinitive.

**F85** · Where: ch06_03.tex:384–385 · Severity: should-fix · Pattern: B
Now:
```tex
und siedendes Wasser in La Paz ist \SI{\val{s63-we-drop}}{\kelvin} kälter, im
Mittel ein Abfall um \SI{\val{s63-we-perkm}}{\kelvin} pro Kilometer Höhe.
```
Proposed:
```tex
und siedendes Wasser in La Paz ist \SI{\val{s63-we-drop}}{\kelvin} kälter. Das entspricht im
Mittel einem Abfall um \SI{\val{s63-we-perkm}}{\kelvin} pro Kilometer Höhe.
```
Reason: trailing nominative apposition without a verb.

**F86** · Where: ch06_03.tex:406–407 (Aus der Praxis) · Severity: suggestion · Pattern: B
Now:
```tex
nur \SI{\val{s63-cd-p}}{\pascal} beträgt, um den
Faktor \val{s63-fd-ratio} kleiner als am Produkt.
```
Proposed:
```tex
nur \SI{\val{s63-cd-p}}{\pascal} beträgt, also um den
Faktor \val{s63-fd-ratio} weniger als am Produkt.
```
Reason: the bare trailing comparison needs a connective.

**F87** · Where: ch06_03.tex:415–417 · Severity: suggestion · Pattern: A
Now:
```tex
$\Delta_\mathrm{fus}H$ ändern sich entlang der Linie daher nur langsam, und die Steigung aus
Tabelle~\ref{tab-ch06-bnd-slopes} gilt bis auf wenige Prozent bis hinauf zum Druck unter einem dicken
Eisschild, wie der Vergleich mit der gemessenen Schmelzkurve weiter unten zeigt.
```
Proposed:
```tex
$\Delta_\mathrm{fus}H$ ändern sich entlang der Linie daher nur langsam. Die Steigung aus
Tabelle~\ref{tab-ch06-bnd-slopes} gilt bis auf wenige Prozent bis hinauf zum Druck unter einem dicken
Eisschild; das zeigt der Vergleich mit der gemessenen Schmelzkurve weiter unten.
```
Reason: a 45-word chain with a trailing "wie …" clause.

**F88** · Where: ch06_03.tex:419–421 · Severity: suggestion · Pattern: A
Now:
```tex
dass der Druck seinen
Schmelzpunkt nur wenig verschiebt, und eine verbreitete Erklärung des Eislaufens hält den Zahlen
nicht stand.
```
Proposed:
```tex
dass der Druck seinen
Schmelzpunkt nur wenig verschiebt. Eine verbreitete Erklärung des Eislaufens hält den Zahlen
nicht stand.
```
Reason: the main clause after ", und" reads as part of the "dass" clause.

**F89** · Where: ch06_03.tex:425–427 (misconception) · Severity: suggestion · Pattern: C
Now:
```tex
Nehmen wir als typische runde Werte eine Person von
\SI{\val{s63-sk-m}}{\kilo\gram} auf einer Kufe an, deren Kontaktfläche mit dem Eis
\SI{\val{s63-sk-A}}{\centi\metre\squared} beträgt.
```
Proposed:
```tex
Nehmen wir als typische runde Werte eine Person von
\SI{\val{s63-sk-m}}{\kilo\gram} an, die auf einer Kufe mit einer Kontaktfläche von
\SI{\val{s63-sk-A}}{\centi\metre\squared} auf dem Eis steht.
```
Reason: "deren" can point to "Person" or "Kufe".

**F90** · Where: ch06_03.tex:427–429 (misconception) · Severity: should-fix · Pattern: E
Now:
```tex
Ihr Gewicht drückt auf dieser Fläche mit
\SI{\val{s63-sk-p-MPa}}{\mega\pascal} (\SI{\val{s63-sk-p-bar}}{\bar}) über dem Atmosphärendruck auf
das Eis.
```
Proposed:
```tex
Ihr Gewicht erhöht den Druck auf das Eis unter dieser Fläche um
\SI{\val{s63-sk-p-MPa}}{\mega\pascal} (\SI{\val{s63-sk-p-bar}}{\bar}) über den
Atmosphärendruck hinaus.
```
Reason: "drückt … mit 13 MPa über dem Atmosphärendruck auf das Eis" mixes force and pressure in English order.

**F91** · Where: ch06_03.tex:432–434 (misconception) · Severity: should-fix · Pattern: C
Now:
```tex
erreicht die gemessene Schmelzkurve des Eises, die bei solchen
Drücken gekrümmt ist, die Temperatur des Eises erst bei \SI{\val{s63-pond-p}}{\mega\pascal}, was dem
Gewicht von \SI{\val{s63-pond-m}}{\kilo\gram} auf derselben Kufe entspricht.
```
Proposed:
```tex
erreicht die gemessene Schmelzkurve des Eises (bei solchen
Drücken ist sie gekrümmt) die Temperatur des Eises erst bei \SI{\val{s63-pond-p}}{\mega\pascal}. Dieser Druck entspricht dem
Gewicht von \SI{\val{s63-pond-m}}{\kilo\gram} auf derselben Kufe.
```
Reason: "…, die bei solchen Drücken gekrümmt ist, die Temperatur" sets two "die" side by side; a "was" tail follows.

**F92** · Where: ch06_03.tex:445–446 · Severity: suggestion · Pattern: F
Now:
```tex
so braucht das
entstehende Eis mehr Platz als das Wasser, aus dem es entstanden ist,
```
Proposed:
```tex
so braucht das
Eis mehr Platz als das Wasser, aus dem es entsteht,
```
Reason: "entstehende … entstanden" repeats the stem.

**F93** · Where: ch06_03.tex:463–464 · Severity: should-fix · Pattern: B
Now:
```tex
\SI{\val{s63-gl-p-MPa}}{\mega\pascal}, eine leichte Überschätzung, weil der Schnee nahe der
Oberfläche weniger dicht ist als Eis.
```
Proposed:
```tex
\SI{\val{s63-gl-p-MPa}}{\mega\pascal}. Das ist eine leichte Überschätzung, weil der Schnee nahe der
Oberfläche weniger dicht ist als Eis.
```
Reason: ", eine leichte Überschätzung, weil …" is OS's P3 pattern.

**F94** · Where: ch06_03.tex:466–467 · Severity: suggestion · Pattern: C
Now:
```tex
Überall dort, wo Wärme, die aus dem Gestein aufsteigt, den
Grund des Eises auf diese Temperatur erwärmt,
```
Proposed:
```tex
Überall dort, wo aus dem Gestein aufsteigende Wärme den
Grund des Eises auf diese Temperatur erwärmt,
```
Reason: a relative clause nested in a "wo" clause before the main clause.

**F95** · Where: ch06_03.tex:472–473 · Severity: should-fix · Pattern: E
Now:
```tex
dort entscheiden die \SI{\val{s63-gl-dT}}{\kelvin}, um die das Gewicht des Eises
diesen Punkt senkt, darüber, ob das Eis am Gestein festgefroren oder nass ist.
```
Proposed:
```tex
dort entscheidet die Absenkung um \SI{\val{s63-gl-dT}}{\kelvin} durch das Gewicht des Eises,
ob das Eis am Gestein festgefroren oder nass ist.
```
Reason: a value as plural subject ("die 1,6 K … entscheiden") with a relative clause inside the bracket.

### ch06_03_practice.tex

**F96** · Where: ch06_03_practice.tex:24–26 · Severity: should-fix · Pattern: B
Now:
```tex
Schätzen Sie seine Verdampfungsenthalpie mit der Troutonschen
Regel ab, $\Delta_\mathrm{vap}S\approx\SI{\val{s63-e4-tr}}{\joule\per\kelvin\per\mole}$
(Abschnitt~\ref{sec-ch04-entropy}).
```
Proposed:
```tex
Schätzen Sie seine Verdampfungsenthalpie mit der Troutonschen
Regel $\Delta_\mathrm{vap}S\approx\SI{\val{s63-e4-tr}}{\joule\per\kelvin\per\mole}$
(Abschnitt~\ref{sec-ch04-entropy}) ab.
```
Reason: the rule's formula trails after the verb particle (P4).

**F97** · Where: ch06_03_practice.tex:33–34 · Severity: suggestion · Pattern: B
Now:
```tex
Das dickste Eis der Antarktis, in einem subglazialen Canyon, ist
\SI{\val{s63-e5-h}}{\metre} dick.
```
Proposed:
```tex
Das dickste Eis der Antarktis liegt in einem subglazialen Canyon und ist
\SI{\val{s63-e5-h}}{\metre} dick.
```
Reason: a verbless place apposition between subject and verb.

**F98** · Where: ch06_03_practice.tex:36–38 · Severity: suggestion · Pattern: B
Now:
```tex
Bestimmen Sie dann den Schmelzpunkt des Eises dort aus einer Schmelzkurve, die
um \SI{\val{s63-mslope-MPa}}{\mega\pascal} pro Kelvin fällt, ausgehend von
\SI{\val{s63-Tmelt-atm}}{\kelvin}.
```
Proposed:
```tex
Bestimmen Sie dann, ausgehend von \SI{\val{s63-Tmelt-atm}}{\kelvin}, den Schmelzpunkt des Eises dort aus einer Schmelzkurve, die
um \SI{\val{s63-mslope-MPa}}{\mega\pascal} pro Kelvin fällt.
```
Reason: ", ausgehend von …" trails after the relative clause and seems to belong to "fällt".

**F99** · Where: ch06_03_practice.tex:47–48 · Severity: suggestion · Pattern: D
Now:
```tex
vorhergesagt werden, wo die
Messwerte \SI{\val{s63-p1-pa-meas}}{\bar} und \SI{\val{s63-p1-pb-meas}}{\bar} betragen.
```
Proposed:
```tex
vorhergesagt werden; die
Messwerte betragen dort \SI{\val{s63-p1-pa-meas}}{\bar} und \SI{\val{s63-p1-pb-meas}}{\bar}.
```
Reason: "wo" after two temperatures renders "where" literally.

### ch06_03_solutions.tex

**F100** · Where: ch06_03_solutions.tex:72–73 · Severity: suggestion · Pattern: B
Now:
```tex
(\val{s63-e6-F}\,\textdegree F),
im Rahmen der angegebenen Genauigkeit derselbe Wert.
```
Proposed:
```tex
(\val{s63-e6-F}\,\textdegree F);
im Rahmen der angegebenen Genauigkeit ist das derselbe Wert.
```
Reason: verbless trailing apposition.

### ch06_04.tex

**F101** · Where: ch06_04.tex:32–33 · Severity: suggestion · Pattern: B
Now:
```tex
zu vergrößern, eine Arbeit anderer Art als die Volumenarbeit aus
Abschnitt~\ref{sec-ch02-work}.
```
Proposed:
```tex
zu vergrößern. Diese Arbeit ist von anderer Art als die Volumenarbeit aus
Abschnitt~\ref{sec-ch02-work}.
```
Reason: trailing ", eine Arbeit …" apposition (P3).

**F102** · Where: ch06_04.tex:37–39 · Severity: suggestion · Pattern: B
Now:
```tex
mit der Kraft
$\gamma$, entlang der Oberfläche gerichtet, und ein Film, der zwei Oberflächen hat, zieht mit
$2\gamma$.
```
Proposed:
```tex
mit der Kraft
$\gamma$ entlang der Oberfläche, und ein Film mit zwei Oberflächen zieht mit
$2\gamma$.
```
Reason: trailing participle and a relative clause where a short phrase serves.

**F103** · Where: ch06_04.tex:42–43 · Severity: suggestion · Pattern: F
Now:
```tex
Die Oberflächenspannung misst, wie stark die Moleküle einer Flüssigkeit einander festhalten, wie die
fünf Flüssigkeiten in Tabelle~\ref{tab-ch06-srf-gamma} zeigen.
```
Proposed:
```tex
Die Oberflächenspannung misst, wie stark die Moleküle einer Flüssigkeit einander festhalten; das zeigen die
fünf Flüssigkeiten in Tabelle~\ref{tab-ch06-srf-gamma}.
```
Reason: "wie stark …, wie die …" uses "wie" twice in two senses.

**F104** · Where: ch06_04.tex:79–80 · Severity: suggestion · Pattern: B
Now:
```tex
\SI{\val{s64-gw-373}}{\milli\newton\per\metre} bei \SI{\val{s64-T-373}}{\kelvin}, nahe
Raumtemperatur um etwa \SI{\val{s64-gw-slope}}{\milli\newton\per\metre} pro Kelvin.
```
Proposed:
```tex
\SI{\val{s64-gw-373}}{\milli\newton\per\metre} bei \SI{\val{s64-T-373}}{\kelvin}; nahe
Raumtemperatur beträgt die Abnahme etwa \SI{\val{s64-gw-slope}}{\milli\newton\per\metre} pro Kelvin.
```
Reason: a verbless rate tacked on after the "von … auf …" values.

**F105** · Where: ch06_04.tex:108–109 (derivation) · Severity: should-fix · Pattern: E
Now:
```tex
Wir nehmen einen kugelförmigen Tropfen mit dem Radius $r$ an, der bei konstanter Temperatur mit
seiner Umgebung im Gleichgewicht steht, und eine Oberflächenspannung, die nicht von $r$ abhängt.
```
Proposed:
```tex
Ein kugelförmiger Tropfen mit dem Radius $r$ stehe bei konstanter Temperatur mit
seiner Umgebung im Gleichgewicht, und seine Oberflächenspannung hänge nicht von $r$ ab.
```
Reason: the second object "und eine Oberflächenspannung" arrives after the verb particle "an" has closed the
clause; it matches the following "Der Radius wachse".

**F106** · Where: ch06_04.tex:143–144 · Severity: suggestion · Pattern: E
Now:
```tex
Er wächst, wenn der Tropfen schrumpft,
umgekehrt proportional zum Radius.
```
Proposed:
```tex
Er wächst umgekehrt proportional zum Radius,
wenn der Tropfen schrumpft.
```
Reason: the manner phrase trails after the "wenn" clause.

**F107** · Where: ch06_04.tex:161–163 (misconception) · Severity: suggestion · Pattern: C
Now:
```tex
Zwei Seifenblasen mit den
Radien \SI{\val{s64-soap-r1}}{\centi\metre} und \SI{\val{s64-soap-r2}}{\centi\metre}, durch ein Rohr
verbunden, werden nicht gleich groß,
```
Proposed:
```tex
Verbindet man zwei Seifenblasen mit den
Radien \SI{\val{s64-soap-r1}}{\centi\metre} und \SI{\val{s64-soap-r2}}{\centi\metre} durch ein Rohr, so
werden sie nicht gleich groß,
```
Reason: a participle group between subject and verb.

**F108** · Where: ch06_04.tex:174–175 · Severity: suggestion · Pattern: C
Now:
```tex
Der Winkel zwischen der Wand und der Flüssigkeitsoberfläche an der Stelle, an der beide
sich treffen, durch die Flüssigkeit gemessen, ist der \term{Kontaktwinkel} $\theta$ (Randwinkel).
```
Proposed:
```tex
Der \term{Kontaktwinkel} $\theta$ (Randwinkel) ist der Winkel zwischen der Wand und der
Flüssigkeitsoberfläche an der Stelle, an der beide sich treffen, gemessen durch die Flüssigkeit.
```
Reason: a 20-word subject with a relative clause and a participle before the verb.

**F109** · Where: ch06_04.tex:203–205 · Severity: should-fix · Pattern: C
Now:
```tex
steht der Radius dieser Kugel
senkrecht auf dem Meniskus; er bildet daher mit der Waagerechten denselben Winkel $\theta$, und seine
waagerechte Kathete reicht von der Wand bis zur Achse der Röhre, eine Länge $r$.
```
Proposed:
```tex
steht der Radius dieser Kugel
senkrecht auf dem Meniskus. Der Kugelradius bildet daher mit der Waagerechten denselben Winkel $\theta$, und seine
waagerechte Kathete reicht über die Länge $r$ von der Wand bis zur Achse der Röhre.
```
Reason: "er" can point to "Radius" or "Meniskus"; ", eine Länge r" trails after the verb.

**F110** · Where: ch06_04.tex:207–209 · Severity: suggestion · Pattern: A
Now:
```tex
Bei Wasser
ist der Meniskus konkav, zur Luft hin hohl, und der höhere Druck liegt stets auf der hohlen Seite einer
gekrümmten Oberfläche, so wie er im Inneren eines Tropfens liegt.
```
Proposed:
```tex
Bei Wasser
ist der Meniskus konkav, also zur Luft hin hohl. Der höhere Druck liegt stets auf der hohlen Seite einer
gekrümmten Oberfläche, so wie im Inneren eines Tropfens.
```
Reason: a specific fact and a general rule joined by ", und"; "er" can point to "Meniskus" or "Druck".

**F111** · Where: ch06_04.tex:211–213 · Severity: suggestion · Pattern: F
Now:
```tex
Mit dem Radius $r/\cos\theta$ in Gl.~\ref{eq-ch06-srf-laplace} steht das Wasser direkt unter dem
Meniskus unter einem Druck, der um $2\gamma/(r/\cos\theta)=2\gamma\cos\theta/r$ niedriger ist als der
der Luft darüber.
```
Proposed:
```tex
Mit dem Radius $r/\cos\theta$ in Gl.~\ref{eq-ch06-srf-laplace} ist der Druck im Wasser direkt unter dem
Meniskus um $2\gamma/(r/\cos\theta)=2\gamma\cos\theta/r$ niedriger als der
der Luft darüber.
```
Reason: "unter dem Meniskus unter einem Druck" uses "unter" twice in two senses.

**F112** · Where: ch06_04.tex:224 · Severity: suggestion · Pattern: E
Now:
```tex
Die Steighöhe wächst, wenn die Röhre enger wird, umgekehrt proportional zu ihrem Radius, und sie ist
```
Proposed:
```tex
Die Steighöhe wächst umgekehrt proportional zum Radius, wenn die Röhre enger wird, und sie ist
```
Reason: the manner phrase trails after the "wenn" clause (as F106).

**F113** · Where: ch06_04.tex:228–229 · Severity: suggestion · Pattern: B
Now:
```tex
hinuntergedrückt, unter einem Meniskus, der sich wie die Kuppe eines Tropfens nach oben
wölbt.
```
Proposed:
```tex
hinuntergedrückt; ihr Meniskus wölbt sich dann wie die Kuppe eines Tropfens nach
oben.
```
Reason: trailing prepositional phrase with a relative clause after the verb.

**F114** · Where: ch06_04.tex:230–233 · Severity: should-fix · Pattern: B
Now:
```tex
Der Laplace-Druck des Meniskus, etwa $\gamma/r$, muss dann
groß sein gegen den hydrostatischen Druck über seine eigene Höhe, etwa $\rho gr$, und beide sind gleich
bei $r=\sqrt{\gamma/(\rho g)}$, für Wasser bei \SI{\val{s64-T}}{\kelvin} also bei
\SI{\val{s64-caplen}}{\milli\metre}.
```
Proposed:
```tex
Der Laplace-Druck des Meniskus (etwa $\gamma/r$) muss dann
groß sein gegen den hydrostatischen Druck über seine eigene Höhe (etwa $\rho gr$). Gleich groß sind beide
bei $r=\sqrt{\gamma/(\rho g)}$, für Wasser bei \SI{\val{s64-T}}{\kelvin} also bei
\SI{\val{s64-caplen}}{\milli\metre}.
```
Reason: two formula appositions and two results in one chain.

**F115** · Where: ch06_04.tex:242–244 (example, Vorgehen) · Severity: should-fix · Pattern: B
Now:
```tex
Die Dichte von
Wasser beträgt \SI{\val{s64-rhow}}{\kilo\gram\per\cubic\metre}, die von Quecksilber, seine molare
Masse geteilt durch sein molares Volumen, \SI{\val{s64-rhohg}}{\kilo\gram\per\cubic\metre};
```
Proposed:
```tex
Die Dichte von
Wasser beträgt \SI{\val{s64-rhow}}{\kilo\gram\per\cubic\metre}, die von Quecksilber
\SI{\val{s64-rhohg}}{\kilo\gram\per\cubic\metre} (seine molare Masse geteilt durch sein molares Volumen);
```
Reason: a formula-like apposition inside an elliptic clause separates subject and value.

**F116** · Where: ch06_04.tex:260–261 (example, Lösung) · Severity: should-fix · Pattern: C
Now:
```tex
hält seine hohe Dichte die
Kapillardepression klein,
```
Proposed:
```tex
hält die hohe Dichte des Quecksilbers die
Kapillardepression klein,
```
Reason: "seine" can point to "Quecksilber" or "Wasser", both neuter and both just named.

**F117** · Where: ch06_04.tex:281–283 · Severity: suggestion · Pattern: B
Now:
```tex
Für den Dampf verwenden wir das chemische Potential eines idealen Gases,
$\mu_\mathrm{B}(\mathrm{g})=\mu_\mathrm{B}^\circ+RT\ln(p/p^\circ)$, aus
Abschnitt~\ref{sec-ch05-fugacity}.
```
Proposed:
```tex
Für den Dampf verwenden wir das chemische Potential eines idealen Gases aus
Abschnitt~\ref{sec-ch05-fugacity},
$\mu_\mathrm{B}(\mathrm{g})=\mu_\mathrm{B}^\circ+RT\ln(p/p^\circ)$.
```
Reason: the formula splits "Potential … aus Abschnitt".

**F118** · Where: ch06_04.tex:297 · Severity: suggestion · Pattern: A
Now:
```tex
$V_\mathrm{m}(\mathrm{g})\Delta p$, und bei \SI{\val{s64-T}}{\kelvin} beträgt das Verhältnis
```
Proposed:
```tex
$V_\mathrm{m}(\mathrm{g})\Delta p$. Bei \SI{\val{s64-T}}{\kelvin} beträgt das Verhältnis
```
Reason: the decisive number is a new statement, not a continuation.

**F119** · Where: ch06_04.tex:305–306 · Severity: suggestion · Pattern: B
Now:
```tex
Der Logarithmus $\ln(p/p^*)$ ist diese Länge, geteilt
durch den Radius des Tropfens, eine reine Zahl, wie es sein muss.
```
Proposed:
```tex
Der Logarithmus $\ln(p/p^*)$ ist diese Länge, geteilt
durch den Radius des Tropfens, und damit, wie es sein muss, eine reine Zahl.
```
Reason: the second predicate ", eine reine Zahl," reads as an apposition to "Tropfens".

**F120** · Where: ch06_04.tex:324–326 · Severity: should-fix · Pattern: B
Now:
```tex
Die Bildung einer neuen Phase beginnt mit
einem ersten kleinen Stück von ihr, einem Schritt, der \term{Keimbildung} (Nukleation; engl.
\engl{\textit{nucleation}}) heißt, und dieser Schritt stößt daher auf eine Barriere.
```
Proposed:
```tex
Die Bildung einer neuen Phase beginnt mit
einem ersten kleinen Stück von ihr. Dieser Schritt heißt \term{Keimbildung} (Nukleation; engl.
\engl{\textit{nucleation}}), und er stößt daher auf eine Barriere.
```
Reason: ", einem Schritt, der … heißt" is OS's P3 apposition pattern, and the new term arrives mid-chain.

**F121** · Where: ch06_04.tex:332–333 · Severity: should-fix · Pattern: B
Now:
```tex
$[\mu_\mathrm{B}(\mathrm{l})-\mu_\mathrm{B}(\mathrm{g})]\,\mathrm{d}n=-RT\ln(p/p^*)\,\mathrm{d}n$,
eine Abnahme, weil
```
Proposed:
```tex
$[\mu_\mathrm{B}(\mathrm{l})-\mu_\mathrm{B}(\mathrm{g})]\,\mathrm{d}n=-RT\ln(p/p^*)\,\mathrm{d}n$.
Das ist eine Abnahme, weil
```
Reason: ", eine Abnahme, weil …" after a long formula (P3).

**F122** · Where: ch06_04.tex:413–414 · Severity: suggestion · Pattern: B
Now:
```tex
den Außendruck und den Laplace-Druck zusammen, $p_\mathrm{ex}+2\gamma/r$, zurückdrängen, bevor die
Blase wachsen kann.
```
Proposed:
```tex
Außendruck und Laplace-Druck zusammen ($p_\mathrm{ex}+2\gamma/r$) zurückdrängen, bevor die
Blase wachsen kann.
```
Reason: the formula apposition splits the verb bracket "muss … zurückdrängen".

### ch06_04_practice.tex

**F123** · Where: ch06_04_practice.tex:14–16 · Severity: suggestion · Pattern: C
Now:
```tex
Zwei Seifenblasen mit den
Radien \SI{\val{s64-e2-r1}}{\centi\metre} und \SI{\val{s64-e2-r2}}{\centi\metre}, aus derselben
Lösung geblasen, werden durch ein Rohr verbunden,
```
Proposed:
```tex
Zwei Seifenblasen aus derselben Lösung mit den
Radien \SI{\val{s64-e2-r1}}{\centi\metre} und \SI{\val{s64-e2-r2}}{\centi\metre} werden durch ein
Rohr verbunden,
```
Reason: a participle group between subject and verb.

**F124** · Where: ch06_04_practice.tex:40–42 · Severity: suggestion · Pattern: A
Now:
```tex
sodass
es diesen Anteil der Energie kostet, das Molekül an die Oberfläche zu bringen, und die Oberfläche
enthalte
```
Proposed:
```tex
sodass
es diesen Anteil der Energie kostet, das Molekül an die Oberfläche zu bringen. Nehmen Sie ferner an, die Oberfläche
enthalte
```
Reason: the second assumption hangs on the "sodass" clause after ", und"; a 55-word sentence.

**F125** · Where: ch06_04_practice.tex:47–50 · Severity: suggestion · Pattern: E
Now:
```tex
Berechnen Sie für die Bildung eines Wassertropfens aus Dampf bei
\SI{\val{s64-T}}{\kelvin} den kritischen Keimradius und die Höhe der Barriere der freien Enthalpie, in
Joule und in Einheiten von $k_\mathrm{B}T$, bei den Übersättigungen $p/p^*=\val{s64-p1-Sa}$ und
$p/p^*=\val{s64-p1-Sb}$.
```
Proposed:
```tex
Ein Wassertropfen bilde sich bei \SI{\val{s64-T}}{\kelvin} aus Dampf mit der
Übersättigung $p/p^*=\val{s64-p1-Sa}$ oder $p/p^*=\val{s64-p1-Sb}$. Berechnen Sie für beide Fälle den
kritischen Keimradius und die Höhe der Barriere der freien Enthalpie in Joule und in Einheiten von
$k_\mathrm{B}T$.
```
Reason: the conditions trail after the objects; data first, then the task.

### ch06_04_solutions.tex

**F126** · Where: ch06_04_solutions.tex:47–48 · Severity: should-fix · Pattern: B
Now:
```tex
steht \SI{\val{s64-e4-h}}{\milli\metre} unter dem Spiegel außerhalb, ein Wert mit etwa zwei
signifikanten Stellen, weil der Kontaktwinkel nur ungefähr bekannt ist.
```
Proposed:
```tex
steht \SI{\val{s64-e4-h}}{\milli\metre} unter dem Spiegel außerhalb. Der Wert hat etwa zwei
signifikante Stellen, weil der Kontaktwinkel nur ungefähr bekannt ist.
```
Reason: ", ein Wert mit …, weil …" is OS's P3 pattern.

**F127** · Where: ch06_04_solutions.tex:76–77 · Severity: suggestion · Pattern: B
Now:
```tex
${}\times\val{s64-e7-area}\ \mathrm{m^{-2}}$, etwa \SI{\val{s64-e7-gest}}{\milli\newton\per\metre},
das \val{s64-e7-ratio}-Fache des gemessenen Werts von \SI{\val{s64-gw}}{\milli\newton\per\metre}.
```
Proposed:
```tex
${}\times\val{s64-e7-area}\ \mathrm{m^{-2}}$, also etwa \SI{\val{s64-e7-gest}}{\milli\newton\per\metre}.
Das ist das \val{s64-e7-ratio}-Fache des gemessenen Werts von \SI{\val{s64-gw}}{\milli\newton\per\metre}.
```
Reason: two appositions with values stacked after a formula.

**F128** · Where: ch06_04_solutions.tex:93 · Severity: suggestion · Pattern: C
Now:
```tex
die wenige Moleküle durch die Wärmebewegung erhalten;
```
Proposed:
```tex
mit denen die Wärmebewegung wenige Moleküle versorgt;
```
Reason: in "Energien …, die wenige Moleküle … erhalten" either noun can be read as the subject.

## Counts

By pattern (should-fix / suggestion / total):

| Pattern | should-fix | suggestion | total |
| --- | --- | --- | --- |
| A ", und" chains | 3 | 14 | 17 |
| B trailing appositions, formulas or values misplaced (§3c) | 27 | 30 | 57 |
| C nested relatives, participle chains, ambiguous pronouns | 8 | 9 | 17 |
| D calques | 2 | 8 | 10 |
| E English information order | 8 | 9 | 17 |
| F same stem twice | 0 | 5 | 5 |
| G nominal style | 3 | 2 | 5 |
| **Total** | **51** | **77** | **128** |

Paragraphs: 222 units (prose blocks of the four sections and the opener, captions, boxes, and each practice item
and solution counted once; counted by script). 44 contain at least one should-fix: **19.8 %**. With suggestions,
96 units (43.2 %) carry a flag.

Not flagged on purpose: appositions that stand directly after their noun and read normally ("Die kritische Dichte
des Wassers, 5,4 mol L⁻¹, beträgt …", allowed by §3c), short "die die"-free relatives, the terse caption style
("gestrichelt, der Oberflächenterm; …"), formulas that form the result of a sentence, the book's "wir"/"Sie"
register, the derivations and worked examples (they read naturally), locked terms, and the many sentences I would
merely phrase differently. Outside my remit but seen in passing: P1 units remain in 6.3 (psi and °F in the "Jetzt
Sie" of the La Paz example, in the practice item on pressure canners and its solution), and the term base locks "steel cylinder" as "Stahlzylinder"
while 6.1 writes "Stahlflasche" and "Gasflasche" (the usual German words); both belong to the language checker.

## Verdict

Chapter 6 is correct, terminologically clean German that a professor of physical chemistry would read without
misunderstanding, but in roughly one paragraph in five it still reads like a careful translation. As in Chapter 10,
the dominant fault is English placement of appositions, values and formulas after the verb or after the wrong noun
(§3c, P4, and OS's ", ein Wert, der …" pattern), followed by long ", und" chains and a handful of pronouns that
can point two ways. The stiffness clusters in the number-carrying prose of 6.1 and 6.3 and in the surface section
6.4; the derivations, the worked examples and most solutions read naturally.

## For OS

1. 6.4, "Aus der Praxis: Siedesteine und Siedeverzug" (ch06_04.tex:427–430): "wächst, sobald der Dampfdruck
   höchstens \SI{\val{s64-ip-pb}}{\bar} erreicht (die eingeschlossene Luft hilft dabei)". The German follows the English ("reaches at
   most …"), and "sobald … höchstens … erreicht" is odd in both languages: a threshold is reached, not reached "at
   most". No rewrite proposed; if the intended statement is "the threshold is at most this value, because the air
   helps", the English should say so first (English 2.1).

Every proposal above was checked against `book/src/ch06_*.tex` and keeps all statements, conditions, signs and
numbers. Some add a connective that the English carries by word order or punctuation: "dagegen" (F1, F2, F6, F51, F57),
"also" (F32, F40, F86, F110, F127) and "dann" (F21, F37, F38, F113).
